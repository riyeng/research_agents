"""Print the frozen source packet, create review diffs, or verify a pilot round."""

import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
sys.path.insert(0, str(PROJECT / "output_comparison_app"))
from build_opus55_proposals import sections, words
from revision_history import revision_token


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked_file(path, expected):
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f"Frozen input changed: {path}")
    return data.decode("utf-8").replace("\r\n", "\n")


def sources(paper):
    manifest = json.loads((ROOT / "inputs.json").read_text())
    for name, digest in manifest["prompts"].items():
        checked_file(ROOT / name, digest)
    record = (manifest["pilot"] if paper in manifest["pilot"] else manifest["references"])[paper]
    generalist, report = [
        checked_file(PROJECT / record[key]["path"], record[key]["sha256"])
        for key in ("generalist", "report")
    ]
    editor, boundary, _ = report.partition("\n## PRE assessments\n")
    if not boundary:
        raise ValueError("Editor report boundary missing")
    letters = [body for heading, body in sections(editor) if heading == "Author letter"]
    if len(letters) != 1 or sha(letters[0].encode()) != record["letter_sha256"]:
        raise ValueError("Author letter missing or changed")
    return generalist.strip(), editor.strip(), letters[0]


def changes(before, after, original, candidate):
    return "\n".join(difflib.unified_diff(
        before.splitlines(), after.splitlines(), fromfile=original, tofile=candidate,
        lineterm="",
    )) + "\n"


def process(paper, iteration, verify):
    generalist, _, letter = sources(paper)
    folder = ROOT / "papers" / paper
    current = folder / f"round_{iteration:02d}"
    previous = folder / f"round_{iteration - 1:02d}"
    counts = {}
    files = ["observations.md", "cuts.md"]
    if verify:
        files.append("review.md")
    for name in files:
        if not (current / name).read_text().strip():
            raise ValueError(f"Empty {current / name}")
    diffs = {}
    for side, source in (("generalist", generalist), ("mad", letter)):
        filename = f"{side}.md"
        text = (current / filename).read_text().strip()
        for heading in ("**Overall assessment**", "**Principal requests**"):
            if text.splitlines().count(heading) != 1:
                raise ValueError(f"Check {heading} in {current / filename}")
        counts[side] = {"app": words(text), "whitespace": len(text.split())}
        diffs[f"{side}.diff"] = changes(source, text, f"source/{filename}", f"{current.name}/{filename}")
        if iteration > 1:
            old = (previous / filename).read_text().strip()
            diffs[f"{side}.revision.diff"] = changes(old, text, f"{previous.name}/{filename}", f"{current.name}/{filename}")
    counts["gap"] = abs(counts["generalist"]["app"] - counts["mad"]["app"])
    for name, diff in diffs.items():
        path = current / name
        if verify or path.exists():
            if path.read_text() != diff:
                raise ValueError(f"Diff mismatch: {path}")
        else:
            path.write_text(diff)
    if verify:
        decision = (current / "review.md").read_text().splitlines()[0].strip()
        if decision not in ("ACCEPT", "REVISE", "ESCALATE"):
            raise ValueError(f"Missing decision in {current}")
        counts["decision"] = decision
    if verify and (current / "fidelity.md").exists():
        if (current / "fidelity.md").read_text().splitlines()[0] != "REVISE":
            raise ValueError(f"Check additional fidelity decision in {current}")
        counts["additional_fidelity_check"] = "REVISE"
    print(paper, current.name, json.dumps(counts))
    return counts


def wording_reuse(source, draft):
    """Percent of six-word windows in the draft appearing verbatim in its own source."""
    def windows(text):
        tokens = re.findall(r"[\w'-]+", text.casefold())
        return [tuple(tokens[i:i + 6]) for i in range(len(tokens) - 5)]

    original = set(windows(source))
    edited = windows(draft)
    return round(100 * sum(window in original for window in edited) / len(edited), 1)


def audit():
    manifest = json.loads((ROOT / "inputs.json").read_text())
    results = {"inputs_sha256": sha((ROOT / "inputs.json").read_bytes()), "references": {}, "pilot": {}}
    for paper, record in manifest["references"].items():
        generalist, _, letter = sources(paper)
        snapshot = json.loads((ROOT / "references" / f"{paper}.json").read_text())
        content = snapshot["content"]
        if revision_token(content) != record["target_sha256"] or snapshot["sha256"] != record["target_sha256"]:
            raise ValueError(f"Reference changed: {paper}")
        results["references"][paper] = {
            "wording_reuse_percent": [wording_reuse(generalist, content["left"]), wording_reuse(letter, content["right"])]
        }
    for paper in manifest["pilot"]:
        generalist, _, letter = sources(paper)
        rounds = sorted((ROOT / "papers" / paper).glob("round_*"))
        entries = []
        for number, folder in enumerate(rounds, start=1):
            if folder.name != f"round_{number:02d}" or (entries and entries[-1]["outcome"] != "REVISE"):
                raise ValueError(f"Unexpected review sequence for {paper}")
            entry = process(paper, number, verify=True)
            entry["outcome"] = entry.get("additional_fidelity_check", entry["decision"])
            entry["wording_reuse_percent"] = [
                wording_reuse(generalist, (folder / "generalist.md").read_text()),
                wording_reuse(letter, (folder / "mad.md").read_text()),
            ]
            entry["sha256"] = {
                f.name: sha(f.read_bytes()) for f in sorted(folder.iterdir()) if f.suffix in (".md", ".diff")
            }
            entries.append(entry)
        if not entries or entries[-1]["outcome"] == "REVISE":
            raise ValueError(f"Review incomplete for {paper}")
        results["pilot"][paper] = entries
    return json.dumps(results, indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("sources", "diff", "verify", "audit"))
    parser.add_argument("paper", nargs="?")
    parser.add_argument("iteration", type=int, nargs="?", default=1)
    args = parser.parse_args()
    if args.action == "audit":
        result = audit()
        output = ROOT / "results.json"
        if not output.exists():
            output.write_text(result)
        elif output.read_text() != result:
            raise ValueError("Audit differs from recorded results")
    elif not args.paper:
        parser.error("paper ID required")
    elif args.action == "sources":
        generalist, editor, letter = sources(args.paper)
        print("G · Complete Generalist review\n\n" + generalist)
        print("\nM · Complete MAD editor report, including L under ## Author letter\n\n" + editor)
    else:
        process(args.paper, args.iteration, args.action == "verify")
