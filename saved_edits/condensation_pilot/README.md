# Generalist and MAD condensation pilot

The five pairs below are proposals for human evaluation. In [Streamlit](https://researchagents-co-econ.streamlit.app/), search the ID and select **Proposed: Generalist vs. MAD**. Read the two reviews before opening the audit if you want an unaided first impression. The full outputs are in the first tab. The app's **Sources and editing checks** expander describes its original automatic starting excerpts. The source record for the pilot is [inputs.json](inputs.json).

| Paper | Generalist | MAD | Gap | Candidate rounds | Review |
|---|---:|---:|---:|---:|---|
| FEDS 2019-028 · Likelihood evaluation | [606](papers/feds-2019-028/round_04/generalist.md) | [509](papers/feds-2019-028/round_04/mad.md) | 97 | 4 | [Decision](papers/feds-2019-028/round_04/review.md) |
| FEDS 2020-028 · Financial imbalances | [700](papers/feds-2020-028/round_02/generalist.md) | [698](papers/feds-2020-028/round_02/mad.md) | 2 | 2 | [Decision](papers/feds-2020-028/round_02/review.md) |
| FEDS 2020-033 · Coal Country hospitals | [699](papers/feds-2020-033/round_02/generalist.md) | [661](papers/feds-2020-033/round_02/mad.md) | 38 | 2 | [Decision](papers/feds-2020-033/round_02/review.md) |
| IFDP 2020-1274 · Belt and Road trade costs | [545](papers/ifdp-2020-1274/round_02/generalist.md) | [446](papers/ifdp-2020-1274/round_02/mad.md) | 99 | 2 | [Decision](papers/ifdp-2020-1274/round_02/review.md) |
| IFDP 2019-1257 · Fiscal stimulus | [698](papers/ifdp-2019-1257/round_02/generalist.md) | [694](papers/ifdp-2019-1257/round_02/mad.md) | 4 | 2 | [Decision](papers/ifdp-2019-1257/round_02/review.md) |

Word counts include headings and match the app. The average absolute gap is 48 words. The three longer pairs cluster at the upper guideline. In the two short-letter cases the Generalist gets nearly 100 more words. Those cases are particularly informative about how much imbalance is acceptable in exchange for keeping an argument intact.

## What happened in the test

The [editor prompt](v1/editor.md) and [independent review prompt](v1/reviewer.md) were derived from [five collaborative examples](derivation.md) and held fixed across the trial. None of the five trial IDs had a saved Opus 5.5 proposal at the start. The sample spans theoretical, empirical and computational work, including a very short letter and a long referee report. It is a purposive pilot with no human targets on these papers.

The first independent review called for Generalist revisions on four of five pairs. All five MAD letters passed that initial check. A second editorial check of source phrasing and reasoning reopened the fifth pair and added comments on the other four. These paper-specific interventions are recorded in each first round's `fidelity.md`. The final candidates measure the whole review process, including those interventions. The first drafts remain the evidence for what v1 produced unaided.

| Paper | What the revision had to recover |
|---|---|
| FEDS 2019-028 | The Generalist accepts the 40 versus 2 log point comparison as evidence about curvature. MAD objects that the peak shifted. The two also differ on initialization. A later check restored the benchmark qualification and the untested status of the regime explanation. |
| FEDS 2020-028 | The target is the nonfinancial leverage subindex. One-sided filtering can still use final-vintage data. The revisions distinguish suggested tests from requirements and restore the mechanism by which a credit shock can reverse the causal interpretation. |
| FEDS 2020-033 | An insignificant estimate and a zero effect would imply different things. The edit also recovers why the natural comparison counties may be partly treated, the request for county controls and the outcome behind the household calculation. |
| IFDP 2020-1274 | The Generalist is uncertain how the world and BRI means were weighted. The draft had shifted that uncertainty to the consequences of simple averaging. The revision restores the distinction and the economic argument about freight costs. |
| IFDP 2019-1257 | The Generalist questions an equality in Proposition 2. MAD calls the proposition correct but mechanical. The two give different accounts of the shape of Ω. The restored reasoning lets authors evaluate those judgments. |

**Source discrepancy for human review.** In FEDS 2019-028, Generalist §3.7 calls 3.96 and 1.59 bias figures. The MAD rationale describes them as modes and acknowledges indirect evidence. The letter itself omits the figures. The proposal preserves the Generalist's label as written. The pilot assesses source fidelity and leaves the underlying calculation to the paper's authors.

## Wording and length

The reference edits retained more verbatim text. Median percentages of six-word windows found in each text's own source were as follows.

| Stage | Generalist | MAD letter |
|---|---:|---:|
| Five collaborative examples | 35.6% | 90.9% |
| First drafts on the five unseen papers | 11.8% | 57.8% |
| Revised pilot drafts | 24.2% | 77.6% |

The two pilot rows use the same papers. The reference row uses different papers and offers a descriptive comparison. Wording overlap is sensitive to even small substitutions. The editorial review found instances where paraphrasing also erased the connection between a criticism and its remedy. In a future version, the first editing pass could start with intact source sentences for central arguments and delete whole secondary points before rewriting. A short letter could keep its paragraph structure by default. These refinements await human evaluation.

## Reproducing and auditing the pilot

The run used GPT-6.3 Astra at high reasoning in Codex, one fresh editor and one separate reviewer per paper. Both roles used the same model. Each returned to its paper for subsequent rounds. An additional coordinating editor assessed the first drafts against the sources. The judgments are model reviews. Human and author ratings are still pending.

To reproduce the procedure, use this folder under `streamlit_coauthor_review` at the source revision recorded in [inputs.json](inputs.json). A backup on the data branch belongs back in this location beside the original source folders. The script uses Python and the app's existing source parser and word counter. Model calls run through the editor and reviewer sessions. The script prepares the materials and checks the artifacts.

1. In a fresh editor context, provide [editor.md](v1/editor.md) and the complete output of `python3 pilot.py sources feds-2019-028`, substituting the selected ID. Use an isolated copy for a fresh run. Supply an empty round folder. Save observations before either candidate, then MAD, Generalist and the record of cuts.
2. Run `python3 pilot.py diff feds-2019-028 1`. Give a separate reviewer the same sources, both prompts, the observations, both candidates, cuts and diffs. Save the decision and source-grounded findings in `review.md`. Each numbered round holds the full drafts. A blank revision diff means the text was carried over.
3. To replicate the additional check, compare retained sentences, reasoning, qualifications and differences in voice with both originals. The actual interventions for this run are in the first round of each paper. For any requested revision, use a new numbered folder and repeat both roles, checking the previous findings against the revised texts.
4. Run `python3 pilot.py verify feds-2019-028 4` for a particular finished round or `python3 pilot.py audit` for the recorded pilot. [results.json](results.json) stores word counts by both conventions, wording reuse, decisions and SHA-256 fingerprints. Source diffs use the full Generalist and the extracted MAD letter, with outer whitespace stripped. Model generations can vary on rerun.

The app history records the original displayed proposal and the candidate made available for editing. Intermediate model drafts are in the audit folders. A later user save can therefore be compared directly to the exact version reviewed here.
