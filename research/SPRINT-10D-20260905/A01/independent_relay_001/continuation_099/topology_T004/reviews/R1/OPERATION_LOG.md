# R1 finite execution record

- Work was restricted to the frozen review packet for source reads and R1's own output directory for writes.
- The initially written Python read helper was invoked once. `python` returned exit code 1 with no output; no installation occurred. The helper was not used to support any claim.
- Node v24.21.0 was present. `audit_io.js verify` checked the expected manifest hash and every one of 152 listed byte/hash bindings. `audit_io.js read` logged hashes and line intervals. Direct `rg` searches located primary-paper sections; their exact content was then read through the bound read helper.
- Two large combined reads encountered display truncation. Follow-up reads restored the missing portions: current A final boundary/code and current B scoped statement, and prior T002 author-B proof lines 125–152. No new source or changed source version was substituted.
- Created fresh `reproduction001/code/` and `reproduction001/logs/`. Copied the frozen geometry script and optimization input byte-for-byte. Ran only the copied geometry script. The run exited 0; its output matches the frozen exact-geometry output byte-for-byte. Raw stdout is `reproduction001/RUN.log`, bindings are `reproduction001/BINDINGS.json`.
- `audit_checks.js` performed an independent decimal-path and gap comparison, inspected saved geometry controls, recomputed norms from the saved damped residual array, and recorded symbolic/algebraic countertests. It loads no MFS code, performs no physical solve and makes no continuum certification claim. Results are `ARITHMETIC_CHECKS.json`.
- `normalize_report.js` made a one-time inline-math formatting correction in R1's draft report and corrected R1's wording about complex Hankel denominators at positive real arguments. `FORMATTING_LOG.json` records affected inline expressions. These were edits to the unsubmitted R1 draft only, not frozen source repairs.
- The final closeout script aggregates source read bindings, reruns packet integrity checks, records R1-only request state, and hashes the review deliverables. It neither pauses nor changes any Goal and does not create `FINAL_READY.json`.

All execution calls returned. No persistent process/session, child agent, reviewer request, verifier request, queued search or pending user-input request is owned by R1. Root/other-role runtime is not queried or attested.
