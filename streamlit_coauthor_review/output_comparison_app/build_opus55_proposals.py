"""Build fresh Opus 5.5 comparisons without touching archived proposals or PRE/POST.

Existing extract-only heuristics, version 1; generated stimuli require manual review.
"""

from pathlib import Path
import re
import json
import hashlib

def sections(text, level=2):
    marker = "#" * level + " "
    matches = re.finditer(rf"^{marker}([^\n]+)\n(.*?)(?=^{marker}|\Z)", text, re.M | re.S)
    return [(m[1].strip(), m[2].strip().removesuffix("\n\n---").rstrip()) for m in matches]

def paragraphs(body):
    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip() and p.strip() != "---"]

def paragraph_prefix(paras, limit):
    if limit is None:
        return paras
    stop = min(limit, len(paras))
    while 0 < stop < len(paras) and re.search(r":(?:\*\*)?$|^\*\*[^\n]+\*\*$", paras[stop - 1]):
        stop += 1
    return paras[:stop]

def words(text):
    return len(re.findall(r"\b[\w'-]+\b", text))

def inline_subheadings(text):
    """Keep source subheading words with the quieter styling of the edited pilots."""
    return re.sub(r"^#{2,6} (.+)$", r"**\1**", text, flags=re.M)

def format_request_list(text):
    """Keep bullet details and continuation paragraphs with their numbered request."""
    lines = []
    in_request = False
    for line in text.splitlines():
        item = re.match(r"^(?:\((\d+)\)|(\d+)[.)])\s+(\S.*)$", line)
        if item:
            number = item[1] or item[2]
            if lines and lines[-1]:
                lines.append("")
            lines.append(f"{number}. {item[3]}")
            in_request = True
        elif not line.strip():
            lines.append("")
        elif line.startswith(("**", "###", "I believe ", "I look forward ")):
            lines.append(line)
            in_request = False
        elif in_request and not line.startswith("   "):
            lines.append("   " + line.lstrip())
        else:
            lines.append(line)
    return "\n".join(lines)

def format_primary(assessment, requests, notes=""):
    blocks = ["**Overall assessment**", assessment]
    if notes:
        blocks += ["**Specific notes**", notes]
    if requests:
        blocks += ["**Principal requests**", format_request_list(requests)]
    return "\n\n".join(inline_subheadings(block) for block in blocks if block)

def split_generalist_recommendation(text):
    marker = re.search(
        r"^(?:#{3,6} +[^\n]*(?:revision|request|recommendation)|"
        r"\*\*(?:essential|principal|priority|required)[^\n]*\*\*|"
        r"\s*(?:1[.)]|\(1\)) +\S)",
        text, flags=re.M | re.I,
    )
    if marker:
        return text[:marker.start()].strip(), text[marker.start():].strip()
    return "", text

PRIMARY_HEADINGS = re.compile(
    r"(?=^#{3,4} |^\*\*(?:Overall assessment|Specific notes|Principal requests|"
    r"Summary of principal requests|Recommendation)\*\*)", re.M
)

def trim_primary(text, limit, floor):
    """Trim complete passages from the end of lower-priority sections first."""
    groups = []
    for part in PRIMARY_HEADINGS.split(text):
        if not part.strip():
            continue
        part = part.strip()
        header = ""
        if PRIMARY_HEADINGS.match(part):
            header, _, part = part.partition("\n")
        units = []
        pending = []
        optional = False
        for block in re.split(r"\n\s*\n|\n(?=(?:\d+[.)]|\(\d+\)|[-*])\s)", part.strip()):
            block = block.strip()
            if not block:
                continue
            pending.append(block)
            if re.match(r"^\*\*(?:desirable|optional|secondary)", block, re.I):
                optional = True
            if not re.search(r":(?:\*\*)?$", block):
                units.append(("\n\n".join(pending), optional))
                pending = []
        if pending:
            units.append(("\n\n".join(pending), optional))
        groups.append((header, units))

    def render():
        return "\n\n".join(
            "\n\n".join(([header] if header else []) + [text for text, _ in units])
            for header, units in groups if units or (header.startswith("**Recommendation**") and "—" in header)
        )

    def importance(header, unit, index, optional):
        if optional:
            return 0
        if re.search(r"\brecommendation\b", header, re.I) or re.match(r"^My recommendation", unit):
            return 20
        if re.search(r"assessment", header, re.I):
            score = 11
        elif re.search(r"principal|(?:specific|priority|constructive) (?:requests|suggestions)|"
                     r"priorities for revision|required revisions", header, re.I):
            score = 9
        elif re.search(r"originality|summary", header, re.I):
            score = 6
        elif re.search(r"specific notes|conceptual|identification|concerns", header, re.I):
            score = 4
        else:
            score = 3
        return score + (5 if index == 0 else 0)

    while words(render()) > limit:
        size = words(render())
        options = [
            (importance(header, units[-1][0], len(units) - 1, units[-1][1]), -words(units[-1][0]), i)
            for i, (header, units) in enumerate(groups) if units
        ]
        if not options:
            break
        within_floor = [choice for choice in options if size + choice[1] >= floor]
        _, _, i = min(within_floor or options)
        groups[i][1].pop()

    return render()

def balance_primary(left, right):
    if abs(words(left) - words(right)) <= 100:
        return left, right
    if words(left) > words(right):
        left = trim_primary(left, words(right) + 85, words(right) - 95)
    else:
        right = trim_primary(right, words(left) + 85, words(left) - 95)
    if min(words(left), words(right)) == 0 or abs(words(left) - words(right)) > 100:
        raise ValueError(f"Primary comparison needs editorial balancing ({words(left)} / {words(right)})")
    return left, right

def generalist_excerpt(text, peer_length):
    parts = sections(text)
    names = [re.sub(r"^\d+[.)]\s+", "", title) for title, _ in parts]

    def find(pattern):
        return next((i for i, name in enumerate(names) if re.search(pattern, name, re.I)), None)

    summary = find(r"^summary(?: of (?:the )?paper)?$")
    assessment = find(r"^(?:overall assessment|assessment(?: of .*)?|overall evaluation)$")
    originality = find(r"\boriginality\b")
    requests = find(
        r"\b(?:principal requests|principal recommendations|requested revisions|required revisions|"
        r"summary of requests|specific requests|priority requests|priority list|"
        r"constructive suggestions|specific suggestions|suggested priorities for revision)\b"
    )
    if requests is None:
        requests = find(r"^(?:major concerns|major comments|summary recommendation|overall recommendation|recommendation)\b")
    recommendation = find(r"^(?:summary |overall )?recommendation$")

    chosen = {}
    for index, limit in [(summary, 2), (assessment, 3), (originality, 2), (requests, None), (recommendation, None)]:
        if index is not None and index not in chosen:
            chosen[index] = paragraph_prefix(paragraphs(parts[index][1]), limit)

    # Include complete supporting paragraphs in source order where there is room
    # for more context. An explicit priority section stays intact.
    target = max(760, peer_length - 85)
    substantive = re.compile(
        r"conceptual|theor|identifi|empirical|inference|estimation|results|robustness|"
        r"data|measurement|validity|main concern|major concern|model", re.I
    )
    for index, (name, (_, body)) in enumerate(zip(names, parts)):
        if index in chosen or not substantive.search(name):
            continue
        size = sum(words(p) for content in chosen.values() for p in content)
        if size >= target:
            break
        paras = paragraphs(body)
        if not paras:
            continue
        chunk = paragraph_prefix(paras, 1)
        if re.match(r"^\*\*Strengths", chunk[0]) and len(paras) >= 3:
            chunk += paras[1:3] if re.match(r"^\*\*(?:Concerns|Weaknesses)", paras[1]) else []
        if size + sum(words(p) for p in chunk) <= target + 125:
            chosen[index] = chunk

    if not chosen:
        raise ValueError("No matching Generalist sections")
    assessment_items, specific_notes = [], []
    priority_text = ""
    for index, content in sorted(chosen.items()):
        body = "\n\n".join(content)
        if index == requests:
            if re.search(r"recommendation", names[index], re.I):
                recommendation_text, body = split_generalist_recommendation(body)
                if recommendation_text:
                    assessment_items.append(recommendation_text)
            priority_text = body
        elif index in {summary, assessment, originality, recommendation}:
            assessment_items.append(body)
        else:
            specific_notes.append(f"**{names[index]}**\n\n{body}")
    header = text.partition("\n## ")[0]
    decision = re.search(r"^\*\*(?:Overall )?Recommendation:\*\*.+$", header, re.M | re.I)
    if decision and decision[0] not in "\n\n".join(assessment_items + [priority_text]):
        assessment_items.append(decision[0])
    excerpt = format_primary("\n\n".join(assessment_items), priority_text, "\n\n".join(specific_notes))
    return excerpt, [parts[i][0] for i in sorted(chosen)]

def final_mad_excerpt(parts):
    letter = re.sub(r"\b[Ww]e\b", "I", parts["Author letter"])
    marker = re.search(r"^(?:1[.)]|\(1\))\s+\S", letter, re.M)
    if not marker:
        marker = re.search(r"^(?:First,|The main request is |The main concern is |"
                           r"The most important point is |Our main concern is )",
                           letter, re.M)
    if not marker or marker.start() == 0:
        raise ValueError("Could not locate the first request in the MAD author letter")
    return format_primary(letter[:marker.start()].strip(), letter[marker.start():].strip())

def single_reviewer_voice(text):
    """Convert references to the reviewing group in the author-facing MAD excerpt."""
    phrases = {
        "The reviewers also agree, and I concur,": "I also agree",
        "Referees who summed the Table 7 coefficients into group-by-year levels found": (
            "Summing the Table 7 coefficients into group-by-year levels, I found"
        ),
        "Note that the reviewers' debate concluded that": "I concluded that",
        "The debate also established that": "I also established that",
        "During review, the referees confirmed": "I confirmed",
        "A reviewer raised this point late and it has not been tested in debate": (
            "I raised this point late and have not tested it"
        ),
        "Reviewers' back-calculations": "My back-calculations",
        "for the reviewers to verify": "for me to verify",
        "They highlight the quantile-space characterisation": "I highlight the quantile-space characterisation",
        "They also value the reinterpretation": "I also value the reinterpretation",
        "They nevertheless judge that": "I nevertheless judge that",
        "They also value the loan-category disaggregation": "I also value the loan-category disaggregation",
        "They also recognise that the DynareOBC": "I also recognise that the DynareOBC",
        "They find that (19), (24) and (25)": "I find that (19), (24) and (25)",
        "They also agree that the size of the 2.3% headline": "I also agree that the size of the 2.3% headline",
        "They also value the fixed 12-quarter revision window": "I also value the fixed 12-quarter revision window",
        "They also agree that several headline interpretations": "I also agree that several headline interpretations",
        "They found the U.S.-focused exposure inventory": "I found the U.S.-focused exposure inventory",
        "They also found the regional ranking of spillovers": "I also found the regional ranking of spillovers",
        "They also found the descriptive facts": "I also found the descriptive facts",
        "They did not agree that the remaining quarterly path": "I did not agree that the remaining quarterly path",
        "They also find the qualitative result credible": "I also find the qualitative result credible",
    }
    for original, replacement in phrases.items():
        text = text.replace(original, replacement)
    text = re.sub(
        r"\b(?:(?:the|all(?: three)?|two|three) (?:reviewers|referees)(?: and I)?|"
        r"one (?:reviewer|referee)|(?:reviewers|referees))\b"
        r"(?: independently)?(?= (?:accept|agree|appreciated|argue|believe|checked|concluded|"
        r"derived|estimate|found|identified|note|noted|point|recommend|regard|report|"
        r"re-derived|see|value|were)\b| agreed\b| valued\b| also\b| argues\b)",
        "I",
        text,
        flags=re.I,
    )
    text = re.sub(r"\b[Ww]e\b", "I", text)
    verb_agreement = {"are": "am", "were": "was", "argues": "argue"}
    text = re.sub(r"\bI (are|were|argues)\b", lambda match: f"I {verb_agreement[match[1]]}", text)
    return re.sub(r"\bour\b", lambda match: "My" if match[0][0].isupper() else "my", text, flags=re.I)

def expanded_generalist(text, peer_length):
    """Keep the earlier selection plus the complete source heading outline and minor comments."""
    excerpt, names = generalist_excerpt(text, peer_length)
    # Preserve heading text in source order, including nested issue headings.
    outline = []
    minor_level = None
    for line in text.splitlines():
        heading = re.match(r"^(#{2,6}) (.+)$", line)
        if heading:
            level, title = len(heading[1]), heading[2]
            if minor_level is not None and level <= minor_level:
                minor_level = None
            if re.search(r"\bminor\s+(?:comments?|points?|issues?|concerns?|remarks?|suggestions?)\b", title, re.I):
                minor_level = level
            outline.append(line)
        elif minor_level is not None:
            outline.append(line)
    return excerpt + "\n\n---\n\n## Source section headings and minor comments\n\n" + "\n".join(outline), names


def main():
    app = Path(__file__).resolve().parent
    output = app / "comparison_first_pass_opus55"
    baseline = app / "proposal_archives/opus55_extract_v1"
    for review in sorted((app.parent / "generalist_promptB_opus55/papers").glob("*/review.md")):
        paper = review.parent.name
        relative = Path(paper) / "generalist_mad.json"
        previous = json.loads((baseline / relative).read_text(encoding="utf-8"))
        left, names = expanded_generalist(review.read_text(encoding="utf-8"), words(previous["right"]) or 850)
        payload = {**previous, "left": left}
        payload["source_metadata"] = {**previous["source_metadata"], "builder": "build_opus55_proposals.py; expanded extraction v2"}
        payload["source_note"] = "Generalist: Opus 5.5, prompt B, high reasoning. Selected passages: " + "; ".join(names) + ". All source headings and minor comments appended. MAD excerpt retained from v1."
        payload["editorial_flags"] = "Expanded starting text for manual trimming. Length balancing is deferred until manual review."
        dest = output / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
