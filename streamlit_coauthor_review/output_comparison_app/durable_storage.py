"""GitHub-backed JSON documents with atomic saves and revision history.

The data branch is separate from the Streamlit deployment branch. No token is
stored in documents or error messages. A failed remote save never falls back to
an ephemeral local write.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from tempfile import NamedTemporaryFile
import uuid
import base64
import copy
import json

from revision_history import revision_token


class StorageError(OSError):
    pass


class ConflictError(StorageError):
    pass


@dataclass
class Document:
    content: dict
    version: str | None
    history: list


def make_revision(content, reason, parent=None):
    digest = revision_token(content)
    return {"sha256": digest, "parent": parent,
            "recorded_at": datetime.now(timezone.utc).isoformat(),
            "reason": reason, "content": copy.deepcopy(content)}


def updated_history(document, content, reason):
    history = copy.deepcopy(document.history)
    if document.content and (not history or history[-1]["sha256"] != revision_token(document.content)):
        history.append(make_revision(document.content, "Imported prior saved content", history[-1]["sha256"] if history else None))
    if not history or history[-1]["sha256"] != revision_token(content):
        history.append(make_revision(content, reason, history[-1]["sha256"] if history else None))
    return history


class LocalStore:
    persistent = False

    def __init__(self, app):
        self.app = Path(app).resolve()

    def read(self, key):
        path = self.app / key
        try:
            content = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            content = {}
        except (OSError, ValueError) as exc:
            raise StorageError("Could not read saved content.") from exc
        history = []
        folder = self.app / "revision_history" / Path(key).parent / Path(key).stem
        for entry in sorted(folder.glob("*.json")):
            history.append(json.loads(entry.read_text(encoding="utf-8")))
        return Document(content, revision_token(content), history)

    def write(self, key, content, expected, reason):
        current = self.read(key)
        if current.version != expected.version:
            raise ConflictError("This item changed since you opened it. Reload before saving; your text has not been overwritten.")
        history = updated_history(expected, content, reason)
        path = self.app / key
        path.parent.mkdir(parents=True, exist_ok=True)
        folder = self.app / "revision_history" / Path(key).parent / Path(key).stem
        folder.mkdir(parents=True, exist_ok=True)
        # Record any backend-edited current content before replacing the file.
        for entry in history[len(current.history):]:
            entries = sorted(folder.glob("*.json"))
            name = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ") + "_" + uuid.uuid4().hex + ".json"
            record = {**entry, "path": key, "parent": entries[-1].name if entries else None}
            with (folder / name).open("x", encoding="utf-8") as handle:
                json.dump(record, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
        with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as handle:
            pending = Path(handle.name)
            try:
                json.dump(content, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
                handle.close()
                pending.replace(path)
            finally:
                pending.unlink(missing_ok=True)
        return self.read(key)



class GithubStore:
    persistent = True

    def __init__(self, token, repository, branch="comparison-data", prefix="saved_edits"):
        if not token or not repository or branch in ("main", "master"):
            raise StorageError("Configure a token, repository, and separate data branch in Streamlit Secrets.")
        self.token = token
        self.repository = repository
        self.branch = branch
        self.prefix = prefix.strip("/")
        self._baseline = None

    def _request(self, method, path, payload=None, raw=False):
        url = "https://api.github.com/repos/" + self.repository + "/contents/" + quote(path, safe="/")
        if method == "GET":
            url += "?ref=" + quote(self.branch, safe="")
        headers = {"Authorization": "Bearer " + self.token,
                   "Accept": "application/vnd.github.raw+json" if raw else "application/vnd.github+json",
                   "Content-Type": "application/json",
                   "X-GitHub-Api-Version": "2022-11-28"}
        data = json.dumps(payload).encode() if payload is not None else None
        try:
            with urlopen(Request(url, data=data, headers=headers, method=method), timeout=25) as response:
                return json.load(response)
        except HTTPError as exc:
            if exc.code == 404 and method == "GET":
                return None
            if exc.code in (409, 422) and method == "PUT":
                raise ConflictError("This item changed since you opened it. Reload before saving; your text has not been overwritten.") from None
            raise StorageError(f"Persistent storage request failed (HTTP {exc.code}). Check the repository, branch, and token permissions. Nothing was saved locally.") from None
        except (URLError, TimeoutError, OSError, ValueError):
            raise StorageError("Persistent storage is unavailable. Please retry; the save was not confirmed.") from None

    def _decode(self, remote, path):
        try:
            if remote.get("encoding") == "none":
                return self._request("GET", path, raw=True)
            return json.loads(base64.b64decode(remote["content"]))
        except (KeyError, ValueError, TypeError):
            raise StorageError("Saved content could not be read. Check the data branch; nothing was overwritten.") from None

    def baseline(self):
        if self._baseline is None:
            remote = self._request("GET", self.prefix + "/baseline.json")
            if remote is None:
                raise StorageError("Persistent storage baseline is missing. Check the data branch and token access.")
            self._baseline = self._decode(remote, self.prefix + "/baseline.json")["documents"]
        return self._baseline

    def read(self, key):
        remote = self._request("GET", self.prefix + "/documents/" + key)
        if remote is None:
            saved = self.baseline().get(key, {"content": {}, "history": []})
            return Document(copy.deepcopy(saved["content"]), None, copy.deepcopy(saved.get("history", [])))
        saved = self._decode(remote, self.prefix + "/documents/" + key)
        return Document(saved["content"], remote["sha"], saved["history"])

    def write(self, key, content, expected, reason):
        history = updated_history(expected, content, reason)
        envelope = {"schema_version": 1, "path": key, "content": content, "history": history}
        encoded = base64.b64encode((json.dumps(envelope, ensure_ascii=False, indent=2) + "\n").encode()).decode()
        payload = {"message": reason + ": " + key, "branch": self.branch, "content": encoded}
        if expected.version:
            payload["sha"] = expected.version
        remote = self._request("PUT", self.prefix + "/documents/" + key, payload)
        return Document(copy.deepcopy(content), remote["content"]["sha"], history)
