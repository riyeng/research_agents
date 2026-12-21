"""Storage correctness: persistence, lineage, conflicts, and safe failure."""
from pathlib import Path
from tempfile import TemporaryDirectory
import base64
import copy
import json
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from durable_storage import GithubStore, LocalStore, StorageError, ConflictError, make_revision

KEY = "comparison_proposals_opus55/feds-2019-002/generalist_mad.json"
ORIGINAL = {"left": "Opus 5.5 starting proposal", "right": "MAD", "source_metadata": {"model": "Opus 5.5"}}


class FakeGithub(GithubStore):
    def __init__(self, state):
        super().__init__("test-secret", "owner/repo")
        self.state = state
        self.fail = False

    def _request(self, method, path, payload=None, raw=False):
        if self.fail:
            raise StorageError("Persistent storage is unavailable.")
        if method == "GET":
            entry = self.state.get(path)
            if entry is None:
                return None
            if raw:
                return json.loads(base64.b64decode(entry["content"]))
            return copy.deepcopy(entry)
        current = self.state.get(path)
        if (current and payload.get("sha") != current["sha"]) or (not current and payload.get("sha")):
            raise ConflictError("Concurrent update")
        sha = str(int(current["sha"]) + 1) if current else "1"
        self.state[path] = {"sha": sha, "content": payload["content"]}
        return {"content": {"sha": sha}}


def seed():
    baseline = {"documents": {KEY: {"content": ORIGINAL, "history": [make_revision(ORIGINAL, "Migration baseline")]}}}
    return {"saved_edits/baseline.json": {"sha": "seed", "content": base64.b64encode(json.dumps(baseline).encode()).decode()}}


class StorageTests(unittest.TestCase):
    def test_save_survives_restart_and_preserves_initial_history(self):
        state = seed()
        first = FakeGithub(state)
        original = first.read(KEY)
        edited = {**ORIGINAL, "left": "Revised generalist"}
        saved = first.write(KEY, edited, original, "Manual consolidation")
        restarted = FakeGithub(state).read(KEY)
        self.assertEqual(restarted.content, edited)
        self.assertEqual(restarted.version, saved.version)
        self.assertEqual(restarted.history[0]["content"], ORIGINAL)
        self.assertEqual(restarted.history[-1]["parent"], restarted.history[-2]["sha256"])

    def test_concurrent_first_save_cannot_overwrite(self):
        state = seed()
        one, two = FakeGithub(state), FakeGithub(state)
        first, stale = one.read(KEY), two.read(KEY)
        one.write(KEY, {"left": "First editor"}, first, "First save")
        with self.assertRaises(ConflictError):
            two.write(KEY, {"left": "Stale editor"}, stale, "Stale save")
        self.assertEqual(two.read(KEY).content["left"], "First editor")

    def test_backend_edit_conflicts_with_stale_browser(self):
        state = seed()
        backend, browser = FakeGithub(state), FakeGithub(state)
        backend.write(KEY, ORIGINAL, backend.read(KEY), "Initial save")
        stale = browser.read(KEY)
        backend.write(KEY, {**ORIGINAL, "left": "Backend change"}, backend.read(KEY), "Backend edit")
        with self.assertRaises(ConflictError):
            browser.write(KEY, {"left": "Old browser"}, stale, "Save")
        self.assertEqual(browser.read(KEY).content["left"], "Backend change")

    def test_failed_remote_save_does_not_report_success_or_change_data(self):
        state = seed()
        store = FakeGithub(state)
        opened = store.read(KEY)
        before = copy.deepcopy(state)
        store.fail = True
        with self.assertRaises(StorageError):
            store.write(KEY, {"left": "unsaved"}, opened, "Failed save")
        self.assertEqual(state, before)

    def test_no_duplicate_content_revision(self):
        store = FakeGithub(seed())
        opened = store.read(KEY)
        saved = store.write(KEY, ORIGINAL, opened, "No content change")
        self.assertEqual(len(saved.history), 1)

    def test_missing_baseline_is_error_instead_of_silent_empty_data(self):
        with self.assertRaises(StorageError):
            FakeGithub({}).read(KEY)

    def test_local_saves_preserve_backend_edited_content_and_detect_conflicts(self):
        with TemporaryDirectory() as temp:
            store = LocalStore(temp)
            path = Path(temp) / KEY
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps(ORIGINAL))
            opened = store.read(KEY)
            first = store.write(KEY, {"left": "manual"}, opened, "App save")
            path.write_text(json.dumps({"left": "backend"}))
            with self.assertRaises(ConflictError):
                store.write(KEY, {"left": "stale"}, first, "Save")
            store.write(KEY, {"left": "next"}, store.read(KEY), "Next save")
            history = store.read(KEY).history
            self.assertEqual([entry["content"]["left"] for entry in history], [ORIGINAL["left"], "manual", "backend", "next"])

    def test_large_github_document_uses_authenticated_raw_endpoint(self):
        store = GithubStore("test", "owner/repo")
        envelope = {"content": ORIGINAL, "history": []}
        with patch.object(store, "_request", return_value=envelope) as request:
            self.assertEqual(store._decode({"encoding": "none"}, "saved_edits/baseline.json"), envelope)
            request.assert_called_once_with("GET", "saved_edits/baseline.json", raw=True)

    def test_deployment_branch_is_rejected(self):
        with self.assertRaises(StorageError):
            GithubStore("test", "owner/repo", "main")


if __name__ == "__main__":
    unittest.main()
