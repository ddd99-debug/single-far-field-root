# Five numerical consequences in Lean

This is new work dated 25 December 2026. It addresses the finite data used in [Appendix A](../paper/appendices/infinite_inverse.tex) and [E.1](../paper/appendices/certificate.tex). It uses Lean 4.29.1 and the bundled Std library only. Use an installed matching toolchain. No Lake project or package download is required.

~~~sh
python -B verification/check.py
python -B formal/bind.py
cd formal
lean -j1 FiniteData.lean
~~~

[The binding script](bind.py) reads the supplied decimal strings as exact rationals and regenerates the statements in memory. It fails if [the Lean source](FiniteData.lean) differs. The Lean kernel then checks integer inequalities after clearing positive denominators. The Python translation and interval programs remain outside the kernel.

| Declaration | Exact interpretation |
| --- | --- |
| `inverseData` | For the reported upper bounds $q,p$ on the parameter cell, $q<0.288140$, $p<5.623$, $q<1$ and $p/(1-q)<7.9$. Here $q$ denotes the preconditioned residual bound. |
| `residualScale` | The analogous cross-multiplied estimate for any smaller nonnegative upper bounds represented in millionths. |
| `zero`, `left`, `right` | The two endpoints of each determinant enclosure are ordered and strictly inside the three integer intervals of Proposition E.1. |

[The axiom printout](axioms.txt) shows no axioms for the four closed numerical results. The general natural-number lemma uses `propext` and `Quot.sound`. There are no admitted goals, custom axioms or native evaluation shortcuts. These declarations cannot establish invertibility of an operator without the analytic estimates relating it to these bounds.

## Earlier formal work

A discovery snapshot at `7a0e1423a4ee468bb715884724e70793f1a06f0c` includes an exponential-polynomial argument. It requires a nonzero frequency and nonzero last coefficient for nonvanishing. Extension from an open set requires nonemptiness. A separate flat-gap file uses a homogeneous leading term, a small remainder and a tangent condition. Neither result supplies the local analytic selection or torus feedback step.

Four archived source and axiom-print files were inspected for declarations and placeholders. No custom axiom or admission was found in their active statements. The exponential-polynomial project pins Lean 4.33.1 and mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. A bounded recovery located both upstream revisions. The Windows toolchain download remained incomplete. The earlier sources are outside this build and have no new kernel verdict.
