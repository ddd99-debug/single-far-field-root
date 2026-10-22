# Project monitor API-error counter investigation

At 17:26Z the project monitor newly reported api_errors=1 while both authors and the reserved verifier were active. Main investigated only this project's current author/verifier logs and the installed deployment health-check source, without launching an extra model or scanning another project's conversations/logs.

The installed pharos/orchestration/health.py lines 24–29 use the unanchored regular-expression alternative `quota`. The current N proof/source addendum contains the ordinary word `quotation` in the sentence `and the two bounded potential maps, not a quotation of an unstated`. This appears in workers/max/logs/round_3.log and the new verifier/runs/20261010T172623Z_a86f8bd5cf92/log.md. The monitor scans whole logs, including submitted proof text, so this substring is counted as an API failure. At 17:27Z the only distinct matched signature in the three current author/verifier logs was `quota`; adding word boundaries to that alternative yielded no API-error signature in those logs.

This is a false positive in the monitoring heuristic, not evidence of a model-backend outage. No shared deployment code was modified and no counter was rewritten. Actual actor activity and subsequent verifier returns remain the liveness evidence. Future readings must distinguish this count from real request failures.

The generic `pharos check-codex` implementation was inspected: its recent-log scan is unscoped and would include other projects. It was therefore not executed against this project's explicit scope boundary. Only its --help was run. No credentials were read and no new endpoint model request was launched.
