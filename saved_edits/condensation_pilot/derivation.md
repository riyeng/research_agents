# How the five edited pairs informed v1

The development set consists of the five collaborative edits saved at comparison-data commit `ef6b417`. Each JSON in [references](references/) preserves the exact saved content, with Generalist on the left and MAD on the right. [inputs.json](inputs.json) identifies both raw files, the exact letter and the saved-content fingerprint. The starting excerpts in the app are recorded for history only. The editors receive the complete Generalist and the MAD editor report through the revision path, including the full letter. The underlying persona assessments and issue records are outside that report.

## Which patterns to reproduce

| Reference | Generalist, raw → edited | MAD letter, raw → edited | What the edit did |
|---|---:|---:|---|
| FEDS 2019-002 | 3,322 → 616 | 760 → 665 | The Generalist's conclusion supplies the priorities. Section 3.7 gives the Blue Chip sequence 0.59, 0.84 and 1.00 and the power problem. One example carries the interpretation. The letter keeps a different example and loses its local corrections block. |
| FEDS 2019-006 | 3,101 → 672 | 854 → 687 | The five Generalist requests track the five priorities in §5. The argument about the sign of the profit derivative near zero survives. The letter retains its quantile-dominance test and eight requests. Request counts can differ. |
| FEDS 2019-008 | 3,104 → 632 | 801 → 687 | Generalist §7 starts with validation, while the letter starts with inference. The Generalist brings the workplace versus residence mismatch from §4 into the decomposition discussion. The letter keeps the magnitude of the vintage gap. |
| IFDP 2019-1264 | 4,527 → 617 | 678 → 598 | Generalist §7 groups the revision around measurement, identification and overreach. The edit leads with contribution bases from §3.3, where the source calls this the most serious measurement issue. The experience identity from §4.4 explains the identification failure. The letter keeps its own ordering and specific robustness checks. |
| FEDS 2019-016 | 2,857 → 576 | 549 → 550 | Generalist §§3.3–3.5 motivate a break-even tail calculation and a feasible share of false discoveries. The letter finds ordinary tail thickening insufficient to overturn the bound. Preserve the disagreement. The short letter needs almost no compression. |

Word counts use the Streamlit rule including headings. Earlier working notes used whitespace splitting. The Generalist edits retain 14–22% of the raw word count, and the letters retain 80–100% after rounding. All ten use **Overall assessment** and **Principal requests**. One has a separate **Conclusion** heading. None needs a separate minor section. These are observations about five examples, so v1 gives the editor discretion over numbering, closings and genuinely substantive minor material.

## What to check on unseen papers

The examples suggest starting with each reviewer's own priority list and keeping its original argument for each central request. The pre-edit record makes it possible to check for an asymmetry introduced by cutting the Generalist much more deeply. The independent reviewer should be able to trace both a criticism and its force to an editable source passage. The comparison should also preserve positive assessments and specific remedies even where the other reviewer made a different choice.

As a descriptive check on voice, [pilot.py](pilot.py) counts the proportion of consecutive six-word windows in a finished text that occur verbatim in its own source after case folding and tokenization. The reference range is 27–44% for Generalist and 80–94% for MAD. This measures reuse of phrasing. It cannot tell whether a change in wording alters an argument. The reviewer assesses that separately. Neither range is a target or an acceptance rule.

The two prompts were fixed before generating the five trial pairs. No reference text or suggested answer is included in a trial packet. Revision rounds apply the same instructions to the same paper. Any prompt changes following human evaluation belong in a separate version.
