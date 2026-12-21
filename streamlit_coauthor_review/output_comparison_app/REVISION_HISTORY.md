# Comparison sources and revision history

The raw Generalist view uses `../generalist_promptB_opus55/papers`: Opus 5.5, prompt B, high reasoning. All 50 reports are included; 49 match MAD. Generalist includes feds-2019-063; MAD instead includes feds-2019-009. Include unmatched papers to also see the MAD-only paper. Source hashes are in source_manifest.json.

Existing manual consolidations, proposals, drafts, and PRE/POST excerpts were preserved. They predate this source switch and must be revalidated before using them as Opus 5.5 consolidation targets. No historical edit timestamps were inferred.

revision_history/ stores content snapshots, timestamps of recording, reasons, and parent links. App draft/proposal saves record the old and new contents. For backend changes, run this command BOTH before and after editing from this app directory, with an informative reason:

```sh
python3 revision_history.py --reason "Before backend edit: describe change"
# edit the excerpts
python3 revision_history.py --reason "After backend edit: describe change"
```

Commit the changed files and history together. Backend changes must be recorded before deployment; edits outside this workflow cannot be reconstructed retrospectively. Each app copy maintains its own history. Widget keys reflect saved content, so backend changes refresh the editors on rerun.

Streamlit Community Cloud writes are ephemeral and are not automatically committed to GitHub. For durable shared edits across restarts or concurrent editors, use persistent external storage; these snapshots alone do not provide that. Preserve/download live edits before a redeploy.

For prompt development, retain the manual baseline, generate candidates separately, and compare by paper and comparison type. Keep prompt version, model/settings, raw-source hashes, and generated outputs together. Use held-out papers to check that improvements generalize.

## Persistent-storage migration and Opus 5.5 reset

The Generalist–MAD Proposed tab now starts from fresh Opus 5.5 excerpts, with the prior displayed proposals in `proposal_archives/pre_opus55/`. PRE/POST is unchanged. After persistent storage is activated, follow [PERSISTENT_STORAGE.md](PERSISTENT_STORAGE.md) for backend edits; local before/after snapshots alone do not update the hosted data branch.
