# Root observation-filter correction

At 2026-10-07 07:55:05Z, an unfiltered directory read and an explicit
PowerShell DateTime inspection established that the earlier incremental
filter was wrong. `[datetime]'2026-10-07T07:41:00Z'` parsed to local
15:41:00+08:00, while `LastWriteTimeUtc` held UTC clock ticks. Direct tick
comparison therefore hid newly written files.

The affected read-only inventories between approximately 07:42Z and 07:55Z
returned empty output. They are not evidence of no author activity. The
07:55Z complete inventory and subsequent full mathematical file reads show
ongoing actual derivations. Correct subsequent filters explicitly convert
the cutoff to UTC. No source file, model request, T0, Goal, controller,
configuration or process was reset or restarted.

Earlier outer commentary that no new complete proof had landed must be read
with this observation limitation. At correction time the newly read files
were still author/preparatory derivations, not independently accepted
terminal proofs. This is a tool-observation error, not a mathematical rejection.
