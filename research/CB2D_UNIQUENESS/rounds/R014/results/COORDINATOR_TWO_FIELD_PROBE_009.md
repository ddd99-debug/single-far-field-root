# R014 coordinator 009 — actual two-field diagnostic on the fixed 1/4 trial

2026-10-20 UTC. AUTHOR / UNCERTIFIED NUMERICAL DIAGNOSTIC, not U/B/N.
This follows the real distinction made in C002's current proof and in the
completed MAIN/R equations. It does not modify coordinator006 or its script.

At the SAME original k=1,d=e1, unit plane, inner radius 1 and outer radius 4,
the correct trace-equivalent complete far-field Newton equation is

    −[H_n(4)/H_n(1)] (h q_1)_n + (g q_4)_n = −T_n,
    (q_4)_n = −2i i^n / [4π H_n(4)].

It differs from the earlier moving-trace system by using the actual q_4 in
place of b=∂rU_1(4). For an exact all-mode zero this is precisely the
two-actual-field far-field Newton equation, by injectivity of the outgoing
outer circle far-field map. A finite least-squares minimizer in trace norm
need not minimize the far-field-weighted norm; neither is an exact solution.

The separate script and preparation manifest retain the original coefficient
series, real cosine/sine controls, 50/70-digit coefficient check and output
mode 48/72 versus check 80. The SVD is float64, not interval arithmetic.
No source, plane wave, or material parameters were optimized.

| Maximum control mode | Checked trace residual | Sampled range of inner speed h |
|---|---:|---|
| 4 | 2.894 | −3.889 to 1.987 |
| 8 | 1.443 | −2198 to 2051 |
| 12 | 0.382 | −109727 to 104692 |
| 16 | 0.256 | −9.95 million to 10.11 million |

Initial trace norm is about 4.7353. The independently increased coefficient
precision agreed after float64 casting. The full numerical output records
rank, singular values, coefficients, sampled geometry, check-mode tail and
the corresponding finite-mode full-far-field norm. These are numerical
diagnostics only: no rigorous infinite-control lower bound, remainder
enclosure or nonlinear correction ball is established.

The computed unit steps leave the local positive graph neighborhood. This
particular trial has not become a usable separated near-root merely by
substituting the physically correct q_4. No impossibility of a different
trial or nonlinear method is inferred. C002's separately proved tiny-radius
full inverse is not contradicted; its parameters and operator estimates differ.

Next actual work should use a mathematically specified trial outside the
known small-size and near-diagonal spectral obstruction, or a different
whole-source mechanism. Increasing this diagnostic's truncation by itself
is not a terminal research plan.
