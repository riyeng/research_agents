# Coauthor review app

This is the copy deployed to https://researchagents-co-econ.streamlit.app/.

## Run locally

```sh
cd /Users/rithikaiyengar/Downloads/co_econ/research_agents/streamlit_coauthor_review
./run_app.sh
```

Open http://localhost:8501. Install dependencies if needed with `python3 -m pip install -r output_comparison_app/requirements.txt`.

## Current files

| Path | Purpose |
| --- | --- |
| `output_comparison_app/app.py` | Streamlit entrypoint used by the hosted app |
| `output_comparison_app/prepost_features.py` | Sampling and text assembly for the concise PRE/POST preview |
| `output_comparison_app/prepost_persona_assignments.json` | Fixed per-paper persona choices |
| `output_comparison_app/build_opus55_proposals.py` | Rebuild automatic Opus 5.5 starting proposals |
| `generalist_promptB_opus55/` | Raw Opus 5.5 generalist reports for 50 papers |
| `benchmark-11-09/` | Raw MAD reports |
| `output_comparison_app/comparison_first_pass_opus55/` | New generated Generalist–MAD starting excerpts |
| `output_comparison_app/comparison_proposals_opus55/` | Local saved Opus 5.5 proposals, created on first local save |
| `output_comparison_app/comparison_first_pass/` | Existing PRE/POST excerpts |
| `output_comparison_app/proposal_archives/pre_opus55/` | Prior displayed Generalist–MAD proposals for prompt development |
| `archive/` | Previous Opus 5 run and obsolete Generalist–MAD edit files |

[Persistent storage setup and backend editing](output_comparison_app/PERSISTENT_STORAGE.md) · [Revision history](output_comparison_app/REVISION_HISTORY.md) · [PRE/POST survey preview](output_comparison_app/PREPOST_SURVEY.md)

Persistent data lives on the separate `comparison-data` branch after the storage secrets are configured. Without secrets, local saves stay on this Mac. Configure the same secrets in `research_agents/.streamlit/secrets.toml` to share local and hosted saves. The PRE/POST helpfulness controls currently preview questions; respondent answers are not collected yet.
