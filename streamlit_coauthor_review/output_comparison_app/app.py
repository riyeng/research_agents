"""Side-by-side viewer for generalist and MAD benchmark reviews.

Run from the repository root:
    streamlit run output_comparison_app/app.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
import hmac

import streamlit as st

from revision_history import revision_token
from durable_storage import GithubStore, LocalStore, Document, StorageError, make_revision
from prepost_features import perspective_fields, comparison_cards


APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = APP_DIR.parent
GENERALIST_DIR = REPO_ROOT / "generalist_promptB_opus55/papers"
MAD_DIR = REPO_ROOT / "benchmark-11-09/runs/opus55_select_editor/papers"
NOTES_PATH = APP_DIR / "comparison_notes.json"
DRAFTS_DIR = APP_DIR / "comparison_drafts"
PROPOSALS_DIR = APP_DIR / "comparison_proposals"
FIRST_PASS_DIR = APP_DIR / "comparison_first_pass"
PROPOSAL_SOURCE = APP_DIR / "survey_comparison_draft.md"


def read_text(path: Path) -> str | None:
    """Read an optional UTF-8 artifact without making a missing file fatal."""
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None


def first_heading(markdown: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "Untitled review"


def manuscript_title(markdown: str) -> str:
    match = re.search(r"\*\*Manuscript:\*\*\s*[\"“](.+?)[\"”]", markdown)
    return match.group(1).strip() if match else first_heading(markdown)


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def proposal_seeds(markdown: str) -> dict[tuple[str, str], tuple[str, str]]:
    """Read the two sides of each pilot comparison from the Markdown draft."""
    proposals = {}
    for block in re.split(r"^## ", markdown, flags=re.MULTILINE):
        heading, _, content = block.partition("\n")
        match = re.fullmatch(
            r"Compare two (review systems|reviews from the same system) — FEDS (\d{4}-\d{3})",
            heading,
        )
        if not match:
            continue
        kind, paper_number = match.groups()
        draft_paper_id = f"feds-{paper_number}"
        if kind == "review systems":
            _, _, cards = content.partition("### Review A\n")
            left, separator, right = cards.partition("### Review B\n")
            if separator:
                proposals[draft_paper_id, "generalist_mad"] = (left.strip(), right.strip())
        else:
            cards = {label: [] for label in ("A", "B")}
            for perspective in re.finditer(
                r"^### (Perspective \d+)\n(.*?)(?=^### |\Z)",
                content,
                flags=re.MULTILINE | re.DOTALL,
            ):
                title, pair = perspective.groups()
                for match in re.finditer(
                    r"^#### Version ([AB])\n(.*?)(?=^#### |\Z)",
                    pair,
                    flags=re.MULTILINE | re.DOTALL,
                ):
                    label, excerpt = match.groups()
                    cards[label].append(f"#### {title}\n\n{excerpt.strip()}")
            if cards["A"] and len(cards["A"]) == len(cards["B"]):
                proposals[draft_paper_id, "pre_post"] = tuple(
                    "\n\n".join(cards[label]) for label in ("A", "B")
                )
    return proposals


def headings(markdown: str) -> list[str]:
    """Return level-two headings (the useful top-level reading units)."""
    return [line[3:].strip() for line in markdown.splitlines() if line.startswith("## ")]


def section(markdown: str, heading: str) -> str:
    """Return a level-two section, retaining its heading."""
    lines = markdown.splitlines()
    start = next((i for i, line in enumerate(lines) if line == f"## {heading}"), None)
    if start is None:
        return ""
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def filter_text(markdown: str, query: str) -> str:
    """Keep only paragraphs containing the query, with their nearest heading."""
    query = query.strip().lower()
    if not query:
        return markdown
    kept: list[str] = []
    current_heading = ""
    blocks = re.split(r"\n\s*\n", markdown)
    for block in blocks:
        if block.startswith("#"):
            current_heading = block
        if query in block.lower():
            if current_heading and (not kept or kept[-1] != current_heading):
                kept.append(current_heading)
            kept.append(block)
    return "\n\n".join(kept) or "_No matching passage._"


@st.cache_data(show_spinner=False)
def load_reviews() -> dict[str, dict[str, str | None]]:
    generalist = {
        path.parent.name: path
        for path in GENERALIST_DIR.glob("*/review.md")
    }
    mad = {path.parent.name: path for path in MAD_DIR.glob("*/report.md")}
    reviews: dict[str, dict[str, str | None]] = {}
    for paper_id in sorted(set(generalist) | set(mad)):
        generalist_text = read_text(generalist[paper_id]) if paper_id in generalist else None
        mad_text = read_text(mad[paper_id]) if paper_id in mad else None
        title = manuscript_title(generalist_text) if generalist_text else first_heading(mad_text or "")
        reviews[paper_id] = {
            "title": title,
            "generalist": generalist_text,
            "mad": mad_text,
        }
    return reviews


def document_key(path: Path) -> str:
    return str(path.resolve().relative_to(APP_DIR))


def load_document(key: str) -> dict:
    document = store.read(key)
    loaded_documents[key] = document
    return document.content


def load_notes() -> dict[str, dict[str, str]]:
    key = f"comparison_notes/{paper_id}.json"
    saved = load_document(key)
    if not saved:
        legacy = json.loads(read_text(NOTES_PATH) or "{}")
        saved = legacy.get(paper_id, {})
    return {paper_id: saved}


def save_notes(notes: dict[str, dict[str, str]]) -> None:
    if not can_edit:
        raise StorageError("Unlock editing before saving.")
    key = f"comparison_notes/{paper_id}.json"
    loaded_documents[key] = store.write(key, notes[paper_id], loaded_documents[key], "Save survey notes")


def load_draft(path: Path) -> dict[str, str]:
    return load_document(document_key(path))


def save_draft(path: Path, left: str, right: str, baseline: dict | None = None) -> None:
    if not can_edit:
        raise StorageError("Unlock editing before saving.")
    key = document_key(path)
    expected = loaded_documents[key]
    if not expected.content and baseline:
        expected = Document({}, expected.version, [make_revision(baseline, "Displayed starting proposal")])
    payload = {**(baseline or {}), **expected.content, "left": left, "right": right}
    loaded_documents[key] = store.write(key, payload, expected, "Save comparison excerpts")


def editing_snapshot(key: str, baseline: dict, session_key: str) -> Document:
    latest = loaded_documents[key]
    if session_key not in st.session_state:
        st.session_state[session_key] = latest
    opened = st.session_state[session_key]
    if latest.version != opened.version or revision_token(latest.content) != revision_token(opened.content):
        st.warning("A newer saved version is available. Your editing text is retained. Reload it or copy your changes before merging.")
    if st.button("Reload saved text", key=f"{session_key}_reload"):
        st.session_state[session_key] = latest
        st.rerun()
    return opened


def verdict(text: str | None) -> str:
    if not text:
        return "—"
    match = re.search(r"(?:Editor verdict|Overall recommendation|Verdict):\*{0,2}\s*([A-Z_]+)", text)
    return match.group(1).replace("_", " ") if match else "Free-text"


st.set_page_config(page_title="Review output comparison", page_icon="⚖️", layout="wide")
st.title("Review output comparison")
st.caption("Generalist: Opus 5.5 · prompt B · high reasoning | MAD: Opus 5.5 select editor • aligned by paper ID")
st.caption("Proposed Generalist–MAD excerpts use Opus 5.5. Previous manual proposals are archived; MAD PRE/POST edits are preserved.")

@st.cache_resource
def connect_persistent_storage(token, repository, branch):
    return GithubStore(token, repository, branch)


try:
    storage_config = dict(st.secrets.get("persistent_storage", {}))
except FileNotFoundError:
    storage_config = {}

try:
    if storage_config:
        if not storage_config.get("editor_password"):
            raise StorageError("Add an editor_password alongside the persistent storage credentials.")
        store = connect_persistent_storage(storage_config.get("token", ""), storage_config.get("repository", "riyeng/research_agents"), storage_config.get("branch", "comparison-data"))
    else:
        store = LocalStore(APP_DIR)
except StorageError as error:
    st.error(str(error))
    st.stop()

loaded_documents = {}
can_edit = not store.persistent
with st.sidebar:
    if store.persistent:
        st.caption("Saves and revision history are stored in GitHub.")
        password = st.text_input("Editing password", type="password")
        can_edit = hmac.compare_digest(password.encode(), str(storage_config["editor_password"]).encode())
        if password and not can_edit:
            st.error("Incorrect editing password.")
    else:
        st.warning("Saves are local to this running app. Persistent storage is not configured yet.")
    # Export the running server's local files before switching storage/redeploying.
    local_export = {}
    for folder in ("comparison_drafts", "comparison_drafts_opus55", "comparison_proposals", "comparison_proposals_opus55", "comparison_first_pass", "comparison_first_pass_opus55", "revision_history"):
        for path in sorted((APP_DIR / folder).rglob("*.json")):
            local_export[str(path.relative_to(APP_DIR))] = json.loads(path.read_text(encoding="utf-8"))
    if NOTES_PATH.exists():
        local_export[NOTES_PATH.name] = json.loads(NOTES_PATH.read_text(encoding="utf-8"))
    st.download_button("Download local edits backup", json.dumps(local_export, ensure_ascii=False, indent=2), file_name="comparison_local_edits_backup.json", mime="application/json", help="Includes this server's local files. Persistent edits can be exported from the data branch using storage_admin.py.")

if not GENERALIST_DIR.exists() or not MAD_DIR.exists():
    st.error("Expected run directories were not found. Run this app from within the co_econ repository.")
    st.stop()

reviews = load_reviews()
both = [paper_id for paper_id, item in reviews.items() if item["generalist"] and item["mad"]]
pre_post = [
    paper_id
    for paper_id, item in reviews.items()
    if "PRE assessments" in headings(item["mad"] or "")
    and "POST assessments" in headings(item["mad"] or "")
]
only_generalist = [paper_id for paper_id, item in reviews.items() if item["generalist"] and not item["mad"]]
only_mad = [paper_id for paper_id, item in reviews.items() if item["mad"] and not item["generalist"]]

with st.sidebar:
    st.header("Navigate")
    st.caption(
        f"{len(both)} Generalist–MAD pairs • {len(pre_post)} MAD PRE–POST pairs"
    )
    include_unmatched = st.checkbox("Include unmatched papers", value=False)
    choices = list(reviews) if include_unmatched else [p for p, review in reviews.items() if review["generalist"]]
    query = st.text_input("Find paper", placeholder="ID or title").strip()
    if query:
        needle = query.lower()
        choices = [p for p in choices if needle in p.lower() or needle in str(reviews[p]["title"]).lower()]
    if not choices:
        st.warning("No papers match that search.")
        st.stop()
    paper_options = tuple(choices)
    if (st.session_state.get("paper_options") != paper_options
            or st.session_state.get("paper_picker") not in choices):
        previous = st.session_state.get("active_paper")
        st.session_state["paper_picker"] = previous if previous in choices else choices[0]
        st.session_state["paper_options"] = paper_options
    paper_id = st.selectbox(
        "Paper", choices, key="paper_picker", format_func=lambda p: f"{p} — {reviews[p]['title']}"
    )
    st.session_state["active_paper"] = paper_id
    st.divider()
    view = st.radio("View", ["Full outputs", "Focus on text", "Top-level sections"], index=0)
    filter_query = ""
    if view == "Focus on text":
        filter_query = st.text_input("Keep passages containing", placeholder="e.g., pre-trend, novelty, mechanism")

item = reviews[paper_id]
st.subheader(str(item["title"]))
st.caption(paper_id)
try:
    notes = load_notes()
except (OSError, ValueError) as error:
    st.error(f"Could not load survey notes: {error}")
    st.stop()
existing = notes.get(paper_id, {})
notes_token = revision_token(existing)

with st.sidebar:
    st.divider()
    st.header("Survey notes")
    st.caption("These fields stay available while you read. They are saved separately for each comparison and paper.")
    with st.expander("Generalist vs. MAD", expanded=True):
        generalist_mad_ideas = st.text_area(
            "Comparable-format ideas",
            value=existing.get("generalist_mad_format_ideas", existing.get("format_ideas", "")),
            placeholder="What common fields or wording would make these outputs comparable?",
            height=180,
            key=f"{paper_id}_generalist_mad_ideas_{notes_token}",
        )
        generalist_mad_text = st.text_area(
            "Relevant excerpts and observations",
            value=existing.get(
                "generalist_mad_relevant_text",
                existing.get("relevant_text", existing.get("note", "")),
            ),
            placeholder="Paste key passages or differences to preserve.",
            height=180,
            key=f"{paper_id}_generalist_mad_text_{notes_token}",
        )
        if st.button("Save Generalist–MAD notes", key=f"{paper_id}_save_generalist_mad", disabled=not can_edit):
            notes[paper_id] = {
                **existing,
                "generalist_mad_format_ideas": generalist_mad_ideas,
                "generalist_mad_relevant_text": generalist_mad_text,
            }
            try:
                save_notes(notes)
            except OSError as error:
                st.error(str(error))
            else:
                st.success("Saved to GitHub." if store.persistent else "Saved locally.")
    with st.expander("MAD: pre- vs. post-debate"):
        pre_post_ideas = st.text_area(
            "Comparable-format ideas",
            value=existing.get("pre_post_format_ideas", ""),
            placeholder="What changed after cross-review, and how should the survey expose it?",
            height=180,
            key=f"{paper_id}_pre_post_ideas_{notes_token}",
        )
        pre_post_text = st.text_area(
            "Relevant excerpts and observations",
            value=existing.get("pre_post_relevant_text", ""),
            placeholder="Paste changed claims, dropped concerns, or useful refinements.",
            height=180,
            key=f"{paper_id}_pre_post_text_{notes_token}",
        )
        if st.button("Save PRE–POST notes", key=f"{paper_id}_save_pre_post", disabled=not can_edit):
            notes[paper_id] = {
                **existing,
                "pre_post_format_ideas": pre_post_ideas,
                "pre_post_relevant_text": pre_post_text,
            }
            try:
                save_notes(notes)
            except OSError as error:
                st.error(str(error))
            else:
                st.success("Saved to GitHub." if store.persistent else "Saved locally.")


def render_comparison(
    left_title: str,
    right_title: str,
    left_text: str,
    right_text: str,
    widget_prefix: str,
    draft_labels: tuple[str, str],
) -> None:
    metrics = st.columns(4)
    metrics[0].metric(f"{left_title} words", f"{word_count(left_text):,}")
    metrics[1].metric(f"{right_title} words", f"{word_count(right_text):,}")
    metrics[2].metric(f"{left_title} verdict", verdict(left_text))
    metrics[3].metric(f"{right_title} verdict", verdict(right_text))

    if view == "Focus on text":
        left_text = filter_text(left_text, filter_query)
        right_text = filter_text(right_text, filter_query)
    elif view == "Top-level sections":
        left_options = ["Entire output"] + headings(left_text)
        right_options = ["Entire output"] + headings(right_text)
        control_left, control_right = st.columns(2)
        with control_left:
            selected_left = st.selectbox(
                f"{left_title} section", left_options, key=f"{paper_id}_{widget_prefix}_left_section"
            )
        with control_right:
            selected_right = st.selectbox(
                f"{right_title} section", right_options, key=f"{paper_id}_{widget_prefix}_right_section"
            )
        if selected_left != "Entire output":
            left_text = section(left_text, selected_left)
        if selected_right != "Entire output":
            right_text = section(right_text, selected_right)

    show_drafts = st.toggle("Show working drafts", key=f"{widget_prefix}_show_drafts")
    columns = st.columns([1, 1, 2] if show_drafts else 2, gap="medium")
    left_source, right_source = columns[:2]
    with left_source:
        st.markdown(f"### {left_title}")
        st.caption(f"{len(left_text):,} characters in current view")
        with st.container(height=540):
            st.markdown(left_text)
    with right_source:
        st.markdown(f"### {right_title}")
        st.caption(f"{len(right_text):,} characters in current view")
        with st.container(height=540):
            st.markdown(right_text)

    if not show_drafts:
        return

    with columns[2]:
        st.markdown("### Working drafts")
        st.caption("Paste and rearrange passages. Save before switching papers or changing the view.")
        draft_directory = APP_DIR / "comparison_drafts_opus55" if widget_prefix == "generalist_mad" else DRAFTS_DIR
        draft_path = draft_directory / paper_id / f"{widget_prefix}.json"
        try:
            draft = load_draft(draft_path)
        except (OSError, json.JSONDecodeError) as error:
            st.error(f"Could not load the saved drafts: {error}")
            return

        draft_session_key = f"{paper_id}_{widget_prefix}_draft_snapshot"
        if message := st.session_state.pop(f"{draft_session_key}_saved", None):
            st.success(message)
        opened_draft = editing_snapshot(document_key(draft_path), draft, draft_session_key)
        draft = opened_draft.content
        draft_key = f"{paper_id}_{widget_prefix}_draft_{revision_token(draft)}_{opened_draft.version}"
        with st.form(draft_key, border=False):
            left_editor, right_editor = st.columns(2, gap="medium")
            with left_editor:
                left_draft = st.text_area(
                    draft_labels[0],
                    value=draft.get("left", ""),
                    placeholder="Paste and edit passages here.",
                    height=490,
                    key=f"{draft_key}_left",
                )
            with right_editor:
                right_draft = st.text_area(
                    draft_labels[1],
                    value=draft.get("right", ""),
                    placeholder="Paste and edit passages here.",
                    height=490,
                    key=f"{draft_key}_right",
                )
            submitted = st.form_submit_button("Save drafts", type="primary", disabled=not can_edit)
        if submitted:
            try:
                loaded_documents[document_key(draft_path)] = opened_draft
                save_draft(draft_path, left_draft, right_draft)
                st.session_state[draft_session_key] = loaded_documents[document_key(draft_path)]
            except OSError as error:
                st.error(f"Could not save the drafts: {error}")
            else:
                st.session_state[f"{draft_session_key}_saved"] = (
                    "Drafts saved to GitHub." if store.persistent else "Drafts saved locally."
                )
                st.rerun()


def render_perspective_tables(left: str, right: str) -> bool:
    before, after = perspective_fields(left), perspective_fields(right)
    if not before or before.keys() != after.keys():
        return False
    row_order = (
        "Verdict", "Verdict rationale",
        "Methodological novelty", "Empirical novelty", "Theoretical novelty", "Policy novelty",
        "Insight", "Repair scope",
    )

    def cell(value: str) -> str:
        return " ".join(value.split()).replace("|", r"\|") or "—"

    st.caption(f"PRE {word_count(left):,} words · POST {word_count(right):,} words")
    for title, fields in before.items():
        later = after[title]
        st.markdown(f"### {title}")
        rows = ["| Field | PRE | POST |", "| --- | --- | --- |"]
        for field in dict.fromkeys((*row_order, *fields, *later)):
            if field in fields or field in later:
                rows.append(f"| **{field}** | {cell(fields.get(field, ''))} | {cell(later.get(field, ''))} |")
        st.markdown("\n".join(rows))
    return True


def render_feature_survey(left: str, right: str) -> bool:
    assignments = json.loads((APP_DIR / "prepost_persona_assignments.json").read_text(encoding="utf-8"))
    selected = assignments["papers"].get(paper_id, {})
    cards = comparison_cards(left, right, selected)
    if not cards:
        st.info("A matched PRE/POST feature comparison is not available for this paper.")
        return False
    st.markdown("For a subset of the features our model evaluated your paper on, we show what different personas stated before and after the debate. For each pair, consider which explanation you find most helpful.")
    st.caption("One persona is sampled independently for each feature. The same persona is shown before and after the debate, and selections stay fixed across reloads.")
    st.caption("Question preview: selections are not submitted or collected yet.")
    for card in cards:
        st.markdown(f"### {card['feature']}")
        st.caption(card["persona"])
        for column, label, text in zip(st.columns(2, gap="large"), ("Before debate (PRE)", "After debate (POST)"), (card["pre"], card["post"])):
            with column:
                st.markdown(f"**{label}**")
                st.markdown(text)
        version = revision_token(card)
        st.radio("Which explanation do you find most helpful?", ("Before debate (PRE)", "After debate (POST)", "Both are equally helpful", "Neither is helpful"), index=None, key=f"{paper_id}_{card['feature']}_{version}_helpfulness")
        st.divider()
    if len(cards) < 3:
        st.info("Some sampled features are missing from the edited excerpts. The full comparison is available below.")
    return True


def render_proposal(
    comparison: str,
    labels: tuple[str, str],
    seed: tuple[str, str],
) -> None:
    current_generalist = comparison == "generalist_mad"
    proposal_directory = APP_DIR / "comparison_proposals_opus55" if current_generalist else PROPOSALS_DIR
    first_pass_directory = APP_DIR / "comparison_first_pass_opus55" if current_generalist else FIRST_PASS_DIR
    path = proposal_directory / paper_id / f"{comparison}.json"
    if current_generalist:
        seed = ("", "")
        st.caption("Generalist: Opus 5.5 · prompt B · high reasoning. Fresh automatic excerpts; review before use.")
        archived = APP_DIR / "proposal_archives/pre_opus55" / paper_id / "generalist_mad.json"
        if archived.exists():
            st.download_button("Download archived Opus 5 proposal", archived.read_bytes(), file_name=f"{paper_id}_previous_generalist_mad.json", mime="application/json", key=f"archive_{paper_id}")
    try:
        saved = load_draft(path)
        first_pass_path = first_pass_directory / paper_id / f"{comparison}.json"
        first_pass = json.loads(read_text(first_pass_path) or "{}") if current_generalist else load_draft(first_pass_path)
    except (OSError, json.JSONDecodeError) as error:
        st.error(f"Could not load the proposed excerpts: {error}")
        return
    left = saved.get("left", seed[0] or first_pass.get("left", ""))
    right = saved.get("right", seed[1] or first_pass.get("right", ""))
    gap = abs(word_count(left) - word_count(right))
    if left and right and gap > 100:
        st.warning(f"These excerpts differ by {gap:,} words. Aim for a gap of 100 words or fewer.")
    if saved:
        st.caption("Saved proposal")
    elif first_pass and not any(seed):
        st.caption("Expanded Opus 5.5 starting excerpts · manual trimming" if current_generalist else "First-pass excerpts for coauthor review")
    if first_pass and not any(seed):
        with st.expander("Sources and editing checks"):
            st.markdown(first_pass.get("source_note", ""))
            if first_pass.get("editorial_flags"):
                st.markdown(first_pass["editorial_flags"])
    key = f"{paper_id}_{comparison}_proposal_tab_{revision_token({'left': left, 'right': right})}"
    editing = st.toggle("Edit proposed excerpts", key=f"{paper_id}_{comparison}_edit")

    edit_session_key = f"{paper_id}_{comparison}_proposal_snapshot"
    if not editing:
        st.session_state.pop(edit_session_key, None)
    if message := st.session_state.pop(f"{edit_session_key}_saved", None):
        st.success(message)
    if editing:
        opened = editing_snapshot(document_key(path), {"left": left, "right": right}, edit_session_key)
        if opened.content:
            left, right = opened.content.get("left", left), opened.content.get("right", right)
        key = f"{paper_id}_{comparison}_proposal_tab_{revision_token(opened.content)}_{opened.version}"
        st.caption("Save before switching papers or returning to the preview.")
        if comparison == "pre_post":
            st.caption("Keep the Perspective headings and field labels to retain the table layout.")
        with st.form(key, border=False):
            left_col, right_col = st.columns(2, gap="large")
            with left_col:
                edited_left = st.text_area(
                    labels[0], value=left, height=580, key=f"{key}_left"
                )
            with right_col:
                edited_right = st.text_area(
                    labels[1], value=right, height=580, key=f"{key}_right"
                )
            if st.form_submit_button("Save proposed excerpts", type="primary", disabled=not can_edit):
                try:
                    loaded_documents[document_key(path)] = opened
                    save_draft(path, edited_left, edited_right, baseline={**first_pass, "left": left, "right": right})
                    st.session_state[edit_session_key] = loaded_documents[document_key(path)]
                except OSError as error:
                    st.error(f"Could not save the proposed excerpts: {error}")
                else:
                    st.session_state[f"{edit_session_key}_saved"] = (
                        f"Saved · {labels[0]} {word_count(edited_left):,} words · "
                        f"{labels[1]} {word_count(edited_right):,} words"
                        + (" · stored in GitHub" if store.persistent else " · local save")
                    )
                    st.rerun()
        return

    if not (left or right):
        if comparison == "generalist_mad" and not item["generalist"]:
            st.info("This paper has a MAD report and is awaiting a matching Generalist report.")
        else:
            st.info("Turn on Edit proposed excerpts to start a comparison for this paper.")
        return

    if comparison == "pre_post":
        rendered = render_feature_survey(left, right)
        with st.expander("Full PRE/POST comparison — all personas"):
            full_rendered = render_perspective_tables(left, right)
        if rendered or full_rendered:
            return

    for column, label, excerpt in zip(st.columns(2, gap="large"), labels, (left, right)):
        with column:
            st.markdown(f"### {label}")
            st.caption(f"{word_count(excerpt):,} words")
            with st.container(height=640):
                st.markdown(excerpt or "_No excerpt yet._")


seeds = proposal_seeds(read_text(PROPOSAL_SOURCE) or "")
generalist_mad_tab, proposed_primary_tab, pre_post_tab, proposed_pre_post_tab = st.tabs(
    [
        "Generalist vs. MAD",
        "Proposed: Generalist vs. MAD",
        "MAD: pre- vs. post-debate",
        "Proposed: PRE vs. POST",
    ]
)
with generalist_mad_tab:
    st.caption("Primary comparison: the Generalist review and the complete final MAD editor report.")
    render_comparison(
        "Generalist — Opus 5.5 · prompt B · high reasoning",
        "MAD — final editor report",
        item["generalist"] or "_No generalist review artifact for this paper._",
        item["mad"] or "_No MAD editor report artifact for this paper._",
        "generalist_mad",
        ("Draft — Generalist", "Draft — final MAD"),
    )
with pre_post_tab:
    st.caption("Mechanism comparison: the same MAD personas' assessments before and after cross-review.")
    report = item["mad"] or ""
    render_comparison(
        "MAD — before cross-review",
        "MAD — after cross-review",
        section(report, "PRE assessments") or "_No PRE assessment artifact for this paper._",
        section(report, "POST assessments") or "_No POST assessment artifact for this paper._",
        "pre_post",
        ("Draft — PRE", "Draft — POST"),
    )
with proposed_primary_tab:
    render_proposal(
        "generalist_mad",
        ("Generalist — Opus 5.5", "Final MAD — Opus 5.5"),
        seeds.get((paper_id, "generalist_mad"), ("", "")),
    )
with proposed_pre_post_tab:
    render_proposal(
        "pre_post",
        ("PRE", "POST"),
        seeds.get((paper_id, "pre_post"), ("", "")),
    )
