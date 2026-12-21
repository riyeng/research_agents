"""Stable per-feature persona sampling for a concise PRE/POST survey preview."""
import random
import re

FEATURES = ("Aggregated novelty", "Insight", "Verdict")
NOVELTY_FIELDS = ("Methodological novelty", "Empirical novelty", "Theoretical novelty", "Policy novelty")
SAMPLING_VERSION = "prepost-feature-sample-v1"


def perspective_fields(markdown):
    cards = {}
    for card in re.finditer(r"^#### (Perspective \d+)\n(.*?)(?=^#### |\Z)", markdown, re.M | re.S):
        title, content = card.groups()
        parts = re.split(r"^\*\*([^*\n]+)\*\*\s*$", content, flags=re.M)
        fields = dict(zip(parts[1::2], (part.strip() for part in parts[2::2])))
        if parts[0].strip():
            fields.setdefault("Verdict rationale", parts[0].strip())
        novelty = fields.pop("Novelty by dimension", "")
        for match in re.finditer(r"^- \*\*(Methodological|Empirical|Theoretical|Policy)\*\*\s+(.+?)(?=\n- \*\*(?:Methodological|Empirical|Theoretical|Policy)\*\*|\Z)", novelty, re.M | re.S):
            fields[f"{match[1]} novelty"] = match[2].strip()
        cards[title] = fields
    return cards


def feature_text(fields, feature):
    if feature == "Aggregated novelty":
        if not all(fields.get(name) for name in NOVELTY_FIELDS):
            return ""
        return "\n\n".join(f"**{name.removesuffix(' novelty')}**\n\n{fields[name]}" for name in NOVELTY_FIELDS)
    if feature == "Insight":
        return fields.get("Insight", "")
    verdict, rationale = fields.get("Verdict", ""), fields.get("Verdict rationale", "")
    return f"**{verdict}**\n\n{rationale}" if verdict and rationale else ""


def sample_personas(paper_id, before, after):
    """Sample independently with replacement, holding each PRE/POST persona fixed."""
    generator = random.Random(f"{SAMPLING_VERSION}:{paper_id}")
    shared = sorted(set(before) & set(after))
    selection = {}
    for feature in FEATURES:
        candidates = [role for role in shared if feature_text(before[role], feature) and feature_text(after[role], feature)]
        if candidates:
            selection[feature] = generator.choice(candidates)
    return selection


def comparison_cards(left, right, selection):
    before, after = perspective_fields(left), perspective_fields(right)
    cards = []
    for feature in FEATURES:
        persona = selection.get(feature)
        if persona not in before or persona not in after:
            continue
        pre, post = feature_text(before[persona], feature), feature_text(after[persona], feature)
        if pre and post:
            cards.append({"feature": feature, "persona": persona, "pre": pre, "post": post})
    return cards
