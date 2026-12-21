# Concise PRE/POST survey preview

The Proposed PRE/POST tab displays three features: aggregated novelty, insight, and verdict (including its rationale). One persona is sampled independently per paper and feature, with replacement. PRE and POST always use the same sampled persona. Aggregated novelty concatenates that persona's methodological, empirical, theoretical, and policy explanations without rewriting them.

Assignments are frozen in prepost_persona_assignments.json using the reproducible prepost-feature-sample-v1 rule. They do not change on rerun or when another viewer opens the paper. If edited text removes a selected persona or field, the preview reports missing features instead of silently resampling. Original PRE/POST content is unchanged and remains in the full-comparison expander and edit view.

Each feature asks: "Which explanation do you find most helpful?" The radio controls are a preview only; respondent answers are not submitted or collected yet. Respondent IDs, randomized treatment order, and response collection are future survey-design decisions.
