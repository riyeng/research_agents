# Review condensation prompt development

## Research objective

Produce author-facing Generalist vs. MAD reviews that paper authors can compare on defensible grounds. Preserve the quality, depth, priorities, judgments and original writing style of each system. Apply the same editorial standards to both. The experimental outcome should reflect the underlying reviewing systems with minimal influence from condensation.

## Agreed input and transformation

- Generalist input: the complete raw Opus 5.5 prompt B report. Skip the deterministic excerpt and heading-outline extraction in the existing app. The full report often contains explicit priorities in the overall assessment or conclusion and supporting reasoning in separate sections.
- MAD input: the complete editor author letter extracted from the original MAD report. The author letter is a structured output of the system and already contains its own synthesis and prioritization. Retain this work.
- Use a targeted condensation prompt applying the same editorial criteria and source-specific prioritization to both inputs. A pre-edit comparison records distinctive content for preservation. The prompt should learn these criteria from the manual examples and their source passages. It should preserve original wording where feasible and make only the editorial changes needed for coherent shorter reviews.
- Use a common author-facing structure: overall assessment, principal requests, minor requests where substantive, and a conclusion. Use similar presentation conventions and minimal consistent reviewer-voice adjustments.
- Aim for about 600 words; 700 is an upper guideline. Prefer shorter reviews when substantive content survives. Keep lengths reasonably close within a pair without adding filler to an already concise review.

## Review differences before condensation

The five reference pairs were created through collaborative manual and assistant-assisted editing. The assistant compared the complete Generalist report, the saved text and the original MAD editor author letter, and consulted the editor rationale where relevant. The persona-level debate transcript was not systematically reviewed in every example. Content proportions were judged qualitatively.

For the reproducible procedure, use the following ordered steps.

1. Read the complete Generalist report and MAD editor report, identifying the author letter. Identify each review's own main claims, priorities, supporting evidence, strengths, criticisms, requested fixes, qualifications, and overall assessment. Use the editor rationale for context about MAD's priorities.
2. Before editing either text, record a concise source-grounded comparison of their shared concerns and distinctive contributions. Include differences in specificity, mathematical reasoning, recommended remedies, uncertainty and judgment. Note source passages for consequential differences. For instance, in FEDS 2019-016, the Generalist questions the extreme-tail null and proposes a break-even variance-inflation analysis, whereas MAD considers the headline bound robust to ordinary finite-sample tail thickening. Both positions should remain recognizable.
3. Use the complete Generalist report as the editable Generalist source and the complete MAD author letter as the editable MAD source. The final MAD text must stay faithful to content in that letter.
4. Edit the MAD author letter with the shared condensation criteria. Preserve its existing synthesis, priorities and voice. Remove redundancy and cosmetic details, and shorten as needed. Use the resulting length and broad structure as a reference for the pair.
5. Condense the Generalist report using its own explicit priority ordering. Maintain the author's original style, important reasoning and concrete fixes. Use the MAD length and common format to guide comparability. Consider the relative space each review devotes to summary and exposition, strengths, substantive weaknesses, justification and proposed fixes. Preserve each system's characteristic balance. Treat those proportions as qualitative checks; exact quotas or forced equal ratios would distort naturally different reviews.
6. Send the proposed pair to a separate review agent, together with the original editable sources, the MAD editor report, the pre-edit observations, the source-to-candidate diffs, and the shared editorial criteria. The review agent should independently compare the edits with each review's own source and identify consequential omissions, additions, changes in emphasis or certainty, weakened reasoning, stylistic drift, or unequal editorial treatment. Review comparable length, structure, and the opportunity to express substantive reasoning. Return concrete source-grounded findings and an accept or revise decision. If revision is needed, the editing agent should revisit steps 1–5 as appropriate, including correcting the initial observations if the independent review identifies a missed distinction. Produce a new candidate and diff, and send them back for independent review. Repeat until the review agent accepts both texts on the stated fidelity and comparability criteria. Preserve each candidate, diff, review finding, and revision reason. If disagreements persist, flag the specific unresolved issue for human adjudication before accepting the pair. Use the observations as an audit of preservation, and select content according to each source reviewer's own priorities.

The comparison observations should be stored as a research audit alongside the candidates. Authors will see the condensed reviews.

## Prioritization and fidelity rules

1. Read the original overall assessment, detailed comments, and conclusion before selecting content. Follow the source reviewer's explicit priorities and emphasis.
2. Preserve a substantive criticism together with its reasoning, representative supporting evidence, and actionable recommendations. Remove entire lower-priority criticisms before reducing central criticisms to unsupported assertions.
3. Combine overlapping passages. Remove repetition between summaries, headline requests, detailed criticism, and concluding revision lists.
4. Give priority to issues affecting the contribution, theory, identification, empirical validity, interpretation, or policy conclusions. Exclude purely editorial corrections. Retain numerical, mathematical, or specification corrections with substantive implications, including proof gaps and sharpness claims.
5. Preserve the reviewer's level of certainty, qualifications, and original judgment. Preserve distinctive recommendations and insights, even when they differ across the two reviews. Keep quantitative examples when they explain the criticism.
6. Keep the original argumentative style and phrasing as far as possible. A short, coherent author letter may require very little editing. Apply the same standards of substantive completeness to a longer referee report.
7. Check the condensed text against its own source. Verify every claim and recommendation, assess how well the source priorities survive, and eliminate unsupported additions and unfinished placeholders.

## Manual examples and observations

Saved proposals and revision histories are on the GitHub comparison-data branch under saved_edits/documents/comparison_proposals_opus55/<paper>/generalist_mad.json. Manual and assistant-assisted revisions remain in that history. Word counts here use whitespace-separated tokens.

| Paper | Current reference words (Generalist / MAD) | Lessons for prompt development |
|---|---:|---|
| FEDS 2019-002 | 607 / 654 | The Generalist's raw assessment and conclusion identify the formal framework, fidelity specification, regime split, inference, and calibration of claims as central. Preserve a representative numerical example from the multiple examples, its interpretation and proposed tests. Remove cosmetic minor comments from both reviews. |
| FEDS 2019-006 | 664 / 675 | Remove the repeated revision checklist. Preserve the theoretical argument behind the reserve-price critique, the validity and sharpness of bounds, and actionable inference recommendations. Keep the Generalist's explicit external-validity concern and the MAD letter's empirical quantile-dominance test and sensitivity analysis. Mathematical proof issues can be central substantive feedback. |
| FEDS 2019-008 | 620 / 691 | Follow the Generalist's explicitly ordered revision priorities. Shorten literature-positioning detail and scenario mechanics. Preserve out-of-sample identification, projection uncertainty, decomposition, the starting-equity issue, feedback from defaults to shocks, the residence versus workplace income mismatch, and the distinction between delinquency and financial stability. Retain the numerical scale of the headline difference in MAD. |
| IFDP 2019-1264 | 611 / 604 | The Generalist's longest raw report repeats its key concerns across summary, detailed comments and conclusion. Its final assessment supplies a clear priority order: measurement, identification, policy overreach. Prioritize contribution-base earnings, retrospective survivorship, benefit-based unemployment measurement, regional identification of cyclical effects, experience collinearity and outcome-based career groups, and unsupported policy claims. Retain remedies and specific numerical evidence. Omit less central literature, nationality and sampling-year details. The MAD letter is already concise and the user's consolidation is retained. |
| FEDS 2019-016 | 567 / 535 | Preserve mathematical reasoning and differences in reviewer judgments. The Generalist emphasizes sensitivity of the Gaussian extreme tail, proposes a break-even variance-inflation exercise, discusses continuous optimization and redundant factors, and proposes a threshold or mixture bound on the feasible false-discovery share. MAD considers ordinary finite-sample tail thickening insufficient to overturn the result. Retain the lower-bound interpretation and substantive numerical inconsistencies; keep an already concise MAD letter with minimal edits. |

The current reference versions are saved in persistent storage. Relevant data-branch commits include 33e61b7 (FEDS 2019-002), e075d79 (FEDS 2019-006), 10aa77a (FEDS 2019-008), 555c9de (IFDP 2019-1264), and the FEDS 2019-016 update following 13a459a. Recheck the latest versions before using them in prompt development.

## Model and annotation plan

Five jointly edited reference pairs are adequate for initial prompt development across the observed review styles. They are development examples. Evaluate generalization on five additional, previously unseen pairs before scaling. Predefine the fidelity criteria and record the source priorities before reviewing generated candidates where practical. Add further hand annotations if these tests expose recurring omissions, distortion of judgments or differences in editorial treatment. Full manual rewriting of the remaining corpus should depend on the observed failure rate.

Recommended starting configuration, to be validated on the development and held-out pairs:

- Use a high-reasoning frontier model for prompt synthesis and the initial editing pilot. GPT-6.3 Astra at high reasoning is the proposed first candidate. An editor from a different model family than the Opus-generated reviews is a sensible starting choice.
- Use the same editing model, settings, shared criteria and procedure for both systems and all papers. Freeze the selected model and prompt after validation. Given the modest corpus size, prioritize fidelity over token cost; test GPT-6.2 Sol at high reasoning as a lower-cost alternative only if it preserves the same substantive qualities.
- Use a separate review agent to check the generated pair and diffs against the original sources and pre-edit observations. Loop through the editing and independent review steps until acceptance or human adjudication. Keep each candidate, diff, review finding and decision with the model identifiers, reasoning efforts, prompt versions and source/output hashes.

Model candidates are provisional. Their relative editing fidelity has not yet been measured on these papers. See the [OpenAI model catalog](https://developers.openai.com/api/docs/models) for specifications.

## Next steps

- Five manual examples are now available. Recheck the current saved versions before freezing the references for prompt development.
- Derive the first reproducible prompt from the raw inputs, manual edits and these observations. Keep prompt versions, generated candidates, input and output hashes, model settings, and manual references.
- Test on five unseen papers. Diff against source and manually assess priority coverage, factual fidelity, reasoning, actionable specificity, tone, structure and length. Iterate on systematic failures before freezing the procedure and applying it across the 49 matched papers.
- Develop the MAD pre/post condensation separately using the same principles of comparable and faithful author-facing stimuli.
