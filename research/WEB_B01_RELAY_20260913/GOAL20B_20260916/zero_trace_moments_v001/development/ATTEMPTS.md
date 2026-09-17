# Recorded attempts and limits

All files here describe this round's actual exploratory execution, not independent audit.

- `center_only_preliminary_stdout.txt`: an actual center-only run before stationary-RHS tracking was added. Its accepted center bounds were not used as a substitute for the missing RHS channel.
- `rhs_trial_gate_stdout.txt` and `rhs_trial_gate_stderr.txt`: the actual run that stopped at a proposed1e-9 stationary-RHS allocation. The computed bound is about1.235334375e-8, so that trial did not pass.
- The final program preserves this failure as `rhs_trial_allocation=1e-9` and `rhs_trial_allocation_met=false`, while separately reporting the69 strict domain/high/matrix-channel gates that passed. It does not change the failed threshold to report acceptance.
- Early exploratory scalar estimates suggested that taking absolute values before the source-column cancellation was too coarse. They were not used as physical lower bounds. The accepted implementation instead keeps the exact P3^2 polynomial row combination and the full layer-moment bounds.
- Final raw row polynomials are serialized by exact common denominators to avoid repeating very long fraction fields. This does not truncate any coefficient. The two final successful computations used this same format and were compared byte for byte.

No failed run produced an accepted full Schur/zero certificate. No density, root, background field or physical geometry was refitted. Unpreserved exploratory scripts are not represented as recoverable acceptance evidence.
