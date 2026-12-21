"""Export/import edits with revision checks; credentials come from the environment."""
from pathlib import Path
import argparse
import json
import os

from durable_storage import GithubStore, LocalStore, Document, StorageError, make_revision

APP = Path(__file__).resolve().parent
FOLDERS = ("comparison_drafts", "comparison_drafts_opus55", "comparison_proposals",
           "comparison_proposals_opus55", "comparison_first_pass", "comparison_first_pass_opus55")


def build_baseline(app):
    local = LocalStore(app)
    documents = {}
    for folder in FOLDERS:
        for path in sorted((app / folder).glob("*/*.json")):
            key = str(path.relative_to(app))
            doc = local.read(key)
            if not doc.history or doc.history[-1]["sha256"] != __import__("revision_history").revision_token(doc.content):
                doc.history.append(make_revision(doc.content, "Baseline migration; original edit time unknown"))
            documents[key] = {"content": doc.content, "history": doc.history}
    notes_path = app / "comparison_notes.json"
    if notes_path.exists():
        for paper, content in json.loads(notes_path.read_text(encoding="utf-8")).items():
            documents[f"comparison_notes/{paper}.json"] = {"content": content, "history": [make_revision(content, "Baseline migration; original edit time unknown")]}
    return {"schema_version": 1, "documents": documents}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    seed = commands.add_parser("baseline", help="Create an initial data-branch seed from current local edits")
    seed.add_argument("--output", type=Path, required=True)
    checkout = commands.add_parser("checkout", help="Export a document with its expected revision")
    checkout.add_argument("key")
    checkout.add_argument("--output", type=Path, required=True)
    publish = commands.add_parser("publish", help="Publish an edited checkout, refusing concurrent changes")
    publish.add_argument("file", type=Path)
    publish.add_argument("--reason", required=True)
    args = parser.parse_args()
    if args.command == "baseline":
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(build_baseline(APP), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Baseline exported; existing remote content has not been changed.")
        return
    store = GithubStore(os.environ.get("COMPARISON_GITHUB_TOKEN", ""),
                        os.environ.get("COMPARISON_GITHUB_REPOSITORY", "riyeng/research_agents"),
                        os.environ.get("COMPARISON_DATA_BRANCH", "comparison-data"))
    if args.command == "checkout":
        doc = store.read(args.key)
        args.output.write_text(json.dumps({"key": args.key, "version": doc.version, "content": doc.content, "history": doc.history}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Checked out with expected revision; edit only the content field.")
    else:
        exported = json.loads(args.file.read_text(encoding="utf-8"))
        key = exported["key"]
        current = store.read(key)
        if current.version != exported["version"]:
            raise StorageError("Remote content changed after checkout. Check out the latest version and merge your edits.")
        result = store.write(key, exported["content"], current, args.reason)
        exported.update(version=result.version, history=result.history)
        args.file.write_text(json.dumps(exported, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("Published with revision history.")


if __name__ == "__main__":
    try:
        main()
    except StorageError as error:
        raise SystemExit(str(error))
