# Actual non-accepted attempts

The first draft used descending Horner evaluation of a normalized finite Hankel polynomial with a fixed absolute 512-bit dyadic grid.
Very small leading coefficients were enclosed by the positive grid unit; multiplying that enclosure by successive powers of b made
high-degree output intervals grossly overwide. The strict outer-channel gate raised `ArithmeticError`; no final certificate was accepted.
`first_attempt_code.py.txt`, `first_attempt_stdout.txt`, and `first_attempt_stderr.txt` retain that attempt.

A diagnostic copy recorded detailed intermediate arrays under a temporary working path to locate the widening. Those diagnostic arrays
are not mathematical inputs or accepted evidence and are not distributed as a second certificate. The final implementation evaluates
ascending-power terms, retaining exact coefficients and outward interval operations. The proof object, input hashes, contours and thresholds
are unchanged.

A later foreground replay command ended before the second complete output. Its actual partial stdout is `interrupted_replay_stdout.txt`.
The final run2 was executed again from the same frozen dependencies to completion; only that completed result is in REPLAY.json.
No independent agent, old mathematical solver, local RH, new matrix fit or publication operation was used.
