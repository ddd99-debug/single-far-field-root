# B11 bounded symbolic evidence

Question fixed after the written derivation: do the W5 polynomial PDE
and both wall values, all F4 projected terms and wall difference, and
the degree6/7/8 full wall templates and inverse/projection formulas agree
with the general finite recurrence? This is an algebra check, not a
physical example, source prescription or verification of the theorem.

Script: computation/B11_literal_fullrow_check.py.
Result: computation/B11_literal_fullrow_check.json.
Execution: `pharos compute computation/B11_literal_fullrow_check.py`
from the project directory, default tier. All 20 exact checks passed.
No heavy tier, bare mathematical interpreter, numerical probing or
physical construction was used. The script/output stay in the project's
capped computation directory.

The first launch used the worker directory, so the wrapper rejected the
relative path before running the computation. The second launch used
the project directory and completed successfully. This path-resolution
exception is operational, not a failed algebra check; it used the same
script, without a mathematical modification between attempts.

Checks performed:

- The entire W5 PDE with all four angular coefficients.
- Both W5 ray values and both normal derivatives used by F4.
- The separate, complete Q0/Q1/Q2 projections entering F4.
- Both full wall substitutions at each target degree6,7,8, with generic
  independent coefficients of every contributing polynomial.
- The complete F4 wall difference after actual lower substitution.
- The two harmonic-free inverse formulas for arbitrary quartic/quintic
  sources and the whole Pi8 projection via an arbitrary octic Laplacian.
- Both entries of the third v-derivative reduction row.

The F6 coefficient functions were not printed as an enormous expanded
list, nor is such an expansion claimed to have been checked separately.
The written proof supplies their finite explicit construction from all
Q0--Q4 terms, the verified-on-paper inverse and wall formulas, and the
Pi8 coefficient weights. The check of each generic template supplements
that proof. Acceptance and correctness remain for native whole review.
