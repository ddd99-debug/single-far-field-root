# Reproduction of this verifier run

Use a new writable verification workspace containing the frozen data/c158_submission_001/generation tree and the verifier_source scripts copied to its root. The scripts deliberately refuse to overwrite scratch trees; do not rerun them in the present finished workspace. Keep the generation layout intact. The original producer entry points can write beside themselves, so run them only through the supplied scratch-copy wrappers.

The recorded exact-only interpreter is C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe. The NumPy interpreter is C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe, with NumPy 2.3.5 observed. These runtime observations do not certify arithmetic conformance. The scripts record subprocess exit codes and raw logs. The numerical replay caps BLAS/OpenMP threads at two.

From the fresh workspace, execute in order (replace python with an appropriate absolute executable; the replay wrappers retain the observed interpreter paths):

```text
python audit_local.py init
python replay_exact.py
python replay_audits.py
python replay_audits_v2.py
python replay_selected_nodes.py
python audit_evidence_core.py
```

replay_exact.py reconstructs all six current saved physical objects without floating-node evaluation. replay_audits.py creates a distinct copy and runs 25 exact producers; the original Windows path limit was encountered for 18 jobs. replay_audits_v2.py retries only failed jobs in a shorter fresh layout, without changing their source, and compares entire JSON outputs. If the initial jobs all succeed in another environment, there are no failed jobs to retry.

replay_selected_nodes.py reevaluates the complete 1600 nodes in the three surface patches (0,-1,8,8), (0,1,15,15), (1,1,15,0) for each family, and all 256 nodes in point rectangles (0,0), (7,31), (4,16) for each family. It saves reconstructed maxima and coefficient matrices and compares exact binary64 encodings. Total scope: 28800 surface and 4608 point nodes, not all nodes.

audit_evidence_core.py independently reconstructs the supplied C157 numerical core, verifies available internal bindings and checks that frozen inputs match the original scratch copy. Its C157 raw final l1 reduction comparison accounts for the separately paid floating reduction in that older graph.

persist_review.py records the human/model mathematical review performed in this sole verifier context; rerunning it is not a new independent mathematical audit. finalize_audit.py validates the already written JSON and packages the report. Neither script invokes a model or changes canonical state.

The exact completed current physical objects refer to all 256 surface patches and 256 point rectangles per family. Reconstructing their saved data is distinct from recomputing all their floating nodes. Full all-node numerical reproduction remains possible from the supplied inspected producer graphs but was not performed in this audit.
