# Hosted saves and revisions

The app supports durable saves to the `comparison-data` branch of `riyeng/research_agents`. Source code stays on `main`, so a save does not redeploy Streamlit. Save operations write the content and its revision history in one GitHub commit. Conflicting saves are rejected; failed saves never fall back to temporary storage.

## Activate the connection

1. Create a GitHub fine-grained personal access token for **riyeng**, selecting only **research_agents**, with **Repository permissions → Contents: Read and write**. Choose an expiry and renew the secret before it expires. Token settings: https://github.com/settings/personal-access-tokens/new
2. Open the hosted app → **Manage app → Settings → Secrets** and add:

```toml
[persistent_storage]
repository = "riyeng/research_agents"
branch = "comparison-data"
token = "YOUR_FINE_GRAINED_GITHUB_TOKEN"
editor_password = "YOUR_CHOSEN_EDITING_PASSWORD"
```

Keep both secrets out of GitHub and chat. Save the settings. Readers can view the app; enter the editing password in the sidebar to enable saves. The sidebar confirms when GitHub storage is selected. An actual save/reload is still required to verify the live credentials.

Streamlit secrets documentation: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management
GitHub Contents API: https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents

## What is stored

- `saved_edits/baseline.json` on the data branch contains the initial saved drafts, proposals, first-pass excerpts, notes, and available revision history. It is immutable migration context.
- `saved_edits/documents/<relative JSON path>` contains later edits, source metadata, and complete content snapshots with timestamps, change reasons, and parent content hashes.
- Old Opus 5 comparisons use their original keys. New Generalist–MAD proposals use `comparison_proposals_opus55/<paper>/generalist_mad.json`; their generated starting text is in `comparison_first_pass_opus55/`.
- PRE/POST proposals, first-pass excerpts, and working drafts retain their original paths and contents.
- `proposal_archives/pre_opus55/` on the source branch preserves the previous displayed Generalist–MAD proposals, including pilot seeds and prior saved/first-pass text, for prompt reverse engineering.

The data branch is the source of truth after activation. The local JSON files on the deployment branch remain migration/reference inputs; redeploying them does not override persistent edits. Archive timestamps are recording times, not inferred historical edit times.

## Backend edits after activation

Use a versioned checkout rather than editing a deployment JSON file and expecting it to override remote data. Set `COMPARISON_GITHUB_TOKEN` securely in your local environment, then run from this directory:

```sh
python3 storage_admin.py checkout comparison_proposals_opus55/feds-2019-002/generalist_mad.json --output /tmp/proposal-edit.json
# Edit only the content field in /tmp/proposal-edit.json.
python3 storage_admin.py publish /tmp/proposal-edit.json --reason "Explain the backend consolidation edit"
```

Publish checks the checkout version and refuses concurrent updates. It records the prior content and change reason in the same document as the new content. Keep `source_metadata` accurate if you deliberately change the underlying inputs. The editor password applies to browser writes; backend CLI writes require the GitHub token.

For a full backup, fetch/clone the `comparison-data` branch; its history contains every successful persistent save. The app's **Download local edits backup** button exports the running server's local files only. Before activation or redeployment, export any temporary server-only edits that have not reached persistent storage.

## Local development and fresh candidates

Without persistent-storage secrets, the app uses local files and clearly labels saves as local. Local backend edits can still be recorded with `revision_history.py` before and after the change.

`python3 build_opus55_proposals.py` reproducibly rebuilds automatic Opus 5.5 starting excerpts, without touching manual overrides, archives, or PRE/POST. These are candidates requiring editorial review, not a learned consolidation prompt. After activation, publishing a changed candidate also requires a deliberate data-branch update through the backend workflow above; redeploying alone will not overwrite the saved baseline.

## Use the same storage from the local app

Start Streamlit from `research_agents/` and put the same secrets block in `research_agents/.streamlit/secrets.toml` (this directory is Git-ignored). Once configured, local and hosted saves share the same data branch. Until then, local saves stay on this Mac and are not automatically uploaded when secrets are later enabled; publish any such edits with the versioned backend workflow before switching.
