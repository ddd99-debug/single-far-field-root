# Actual root computation record

The first `second_order_probe.py` invocation used the existing Rethlas
generation Python. It exited 1 with `ModuleNotFoundError: No module named
'numpy'`. No package was installed and no environment changed.

The unchanged program was then executed with the already present bundled
Python at C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/
dependencies/python/python.exe. It exited 0 and wrote the full JSON.
The normalized m=-1/3 finite matrices were nonsingular for all tried
cutoffs 16,24,32,48,64,96,129. Their two inverse infinity norms stabilized
near 4.76012 and 3.08185. This is floating exploration, not an infinite
inverse proof. The annular imaginary-flux residual decreased from about
0.0190 at cutoff 16 to 5.58e-8 at 24 and about 1.24e-10 at 48. The latter
floating residual is not a certified error bound.

The separate `actual_forcing_arb_probe.py` executed with the existing
Rethlas generation Python and python-flint at 768-bit precision. It exited
0. It reads the exact recorded root boxes, solves finite first-order
blocks at cutoffs 48,64,80, and integrates the actual quadratic forcing
using polynomial arithmetic in Arb/Acb. The j_l series is truncated with
an explicit geometric remainder bound. No floating probe value is used.

The output contains interval evaluations for those FINITE first-order
solutions. It does not bound their difference from the infinite solution.
Thus it is not a certificate for a second-order infinite solution or its
nonexistence. Forced inner-normalized real m=1 coefficients have the
following approximate values, stable across these finite cutoffs:

| degree | forced coefficient |
| --- | ---: |
| 12 | -9.8994e4 |
| 20 | 3.5751e14 |
| 28 | 4.0863e23 |
| 32 | -5.4128e29 |
| 40 | -1.2624862e41 |

The exact output records all degrees 2 through 40, both forcing traces,
and the nonzero imaginary tau denominator. This is a strong reason to
investigate the full outgoing range at second order. Finitely many large
coefficients alone do not contradict smoothness, and the observed growth
has not been proved asymptotic. In particular this is neither a verified
obstruction theorem nor an original physical counterexample.

The live independent worker is studying the actual range/Green conditions
and the asymptotic cancellation question. All first-order author proofs
remain frozen. Original Goal UNRESOLVED / ACTIVE.
