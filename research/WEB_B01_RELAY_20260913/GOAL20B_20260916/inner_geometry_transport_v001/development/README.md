# Development scope, not accepted proof

The preliminary checker incorrectly required an older rounded source-discrepancy expression to bound the
fresh subtraction of the actual512-bit source interval and the exact stored100-digit centre. The u gap was
covered; the two z gaps differed by about4.08e-124 and3.54e-124 beyond those old expression bounds. That check
stopped before any certificate was written. Its actual source and stderr are retained here.

The accepted code instead uses the directly computed interval-minus-centre discrepancy, records the older
comparison and does not require an unsupported rounded-identity relation. No source, geometric input, old
file or acceptance threshold was changed. This is not a finding of a physical source inconsistency.

The surviving exploratory diagnostics use NumPy/double arithmetic and are NOT acceptance inputs. In their
root diagnostic, the coarse `exp(b*H)` plane-wave bound failed to give a useful source estimate. The accepted
proof uses the complete Cauchy-Chebyshev bound for the entire incident plane wave on E_10, then the A_9.92
product bound for `exp(i*h*mu)`. That keeps the geometric unknown on its original domain.

An attempted container interactive session was unavailable before any associated command executed; subsequent
accepted programs were foreground executions. No background service or publication procedure was started.
