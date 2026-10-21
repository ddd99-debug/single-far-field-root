# Same-author running computation handoff

CHECKPOINT

The single frozen J5 surface job is PID **49588**, creation time
**134370313343703455** (Windows 100 ns units), exec session **54324**.
It was launched at 2026-10-21T04:42:14 UTC by
`serial_full_after_goal_002.py`. The actual tool return and process identity
are in `SERIAL_COMPUTATION_LAUNCH_003.json`. At the last explicit live check,
04:43:43 UTC, the same process was running and four of 192 stripes were saved.
This is a historical progress observation, not a claim about later progress.

Do not launch another copy. The completed benchmark stripe is reused; the
other 191 stripes are evaluated once, serially. The frozen evaluator, exact
field, frequency order, geometry, point certificate and anchor remain unchanged.
The running wrapper performs the exact full-box combination and author package
assembly only after all stripes have completed. An observation timeout or
an author turn return is not a computation failure or Goal completion.

The exact next mathematical dependency is:

    all 192 unique stripes and continuous error bounds
      -> full-box G,T
      -> positive exact 4/5-(35/2)G-(5/4)T
      -> complete fixed-chain author candidate.

No full-box success is claimed before that chain executes. The existing
anchor subbox margin 469/1000 is retained as an author candidate, not full A157
and not independently accepted.

After this owned process returns successfully, confirm the final
`COMPUTATION_FINISHED` record. The wrapper writes that record after creating
its initial manifest. Thus run the separate
`refresh_completed_manifest_001.py` with the same bundled Python to preserve
the earlier manifest and include the settled final log. The optional
`--check` argument performs only read-only readiness validation. This helper
does not evaluate mathematics or change the running evaluator. Its readiness
guard refuses premature refresh; its complete-state guard checks the frozen
certificate bindings and author CHECKPOINT state. Root should then freeze
the candidate for the separate nonauthor native review and perform its own
publication, readback, process settlement and Goal closeout requirements.

No deadline or hour-based route switch remains. The outside-workspace marker
refusal in `AUTHOR_PIPELINE_FAILURE_001.txt` and the earlier ProcessPool denial
remain preserved. Neither operation is retried. No Goal, permission, shared
configuration, control state or Git change is made by this handoff.
