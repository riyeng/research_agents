Generalist baseline, prompt B, rerun on Opus 5.5 (2026-12-14)

papers/<doc_id>/review.md   the referee report for each of the 50 benchmark papers
papers/<doc_id>/result.json model, reasoning effort, tokens, timing and status of that call
run_summary.csv             one row per paper

Prompt B is the free-text "realistic generalist": one call, no schema, no verdict. The system
prompt and user template are word for word the same as in the earlier generalist run.
What changed from the earlier run (Opus 5, reasoning off, 44 of the 50 papers matched):
  * model us.anthropic.claude-opus-5-5-api3, reasoning effort high, no temperature;
  * the same 50 papers and the exact manuscript text the review panel read.
All 50 completed on the first attempt (median 3,437 words). For 9 papers the gateway reports
0 reasoning tokens but counts the thinking as text tokens (output tokens far exceed the report
length), so all 50 reasoned.
