# Preserved execution limitation

After FIRST_REPORT_005 was frozen and exact input copies were made, `node .../R005/RUN_REBUILD_005.js residual` exited 1 with `Error: spawn EPERM` at its child-process launch. The unchanged residual evaluator did not start. No residual row, complete array or new final bound was generated. The full actual exec return is preserved in RESIDUAL_LAUNCH_FAILURE_005.json. The empty wrapper-created raw log is retained; it is not a successful computation log.

The rejection occurred synchronously before the wrapper could install its child close/error callbacks. Consequently no per-child RETURN file was generated; the outer actual exec return is the authoritative failure evidence. No alternate launcher, direct-evaluator retry, shell workaround, worker-thread/in-process substitution, permission escalation or installation is used. The approved initial Node setup did succeed, but that does not imply child-process permission or a successful certificate rebuild.

This limitation is distinct from a mathematical counterexample. The proof, supplied execution evidence and code can still be audited; a fresh complete residual replay and fresh full range/final-budget rebuild remain explicitly incomplete. Independent elementary diagnostics of separate mathematical claims, if performed, will not be described as that missing replay.
