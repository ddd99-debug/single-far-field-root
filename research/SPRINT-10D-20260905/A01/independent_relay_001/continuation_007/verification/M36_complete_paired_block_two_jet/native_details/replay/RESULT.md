# Independent finite-certificate replay

Run: `20260908T195519Z_1ca4191f5375`.

`RH_MODE = AUDIT_RH`. History visibility: the supplied proof/code/certificate
packet only. This is an independent computational audit, not a promotion of
the original obstacle-uniqueness target or a final verdict on the full proof.

Terminal lane verdict: `CERTIFIED_NUMERIC`.

Both supplied sources were manually transcribed into this fresh replay
directory and run separately, without algorithmic or constant changes. Both
returned exit code zero and status `PASS` at 768 bits. No package was installed
or upgraded, no runtime was replaced, and no other workspace was changed.

## Executed environment and reproduction

Interpreter:
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.
Installed CPython version: `3.12.14`. Installed python-flint version: `0.7.1`.

From this directory, execute the installed interpreter on each of:

```text
certify_outer_m13.py --output outer_m13_certificate.replayed.json
certify_complex_dipole.py --output complex_dipole_certificate.replayed.json
audit_replay_details.py
```

The corresponding `.raw.log` files preserve the fresh standard output.
The two `.replayed.json` files contain all 128 inverse-row enclosures each.
The auditor supplement source, output, and raw log are also retained.

## Source-to-operator correspondence

The NEW program uses
`d[j]=(j-1)*(j-2)/(4*(2*j+1))` for `j>=3`, zero otherwise, and distinct
principal blocks `3,5,...,129` and `4,6,...,130`. Thus it checks precisely
the new normalized operator (9), not the first-order matrix. Each is a
64 by 64 Acb matrix. The lower, diagonal and upper entries are respectively

```text
-d[j-2]*delta[j-2]/e[j]
(e[j]+d[j]*delta[j]+d[j-2]*delta[j-2])/e[j]
-(1+d[j])*delta[j]/e[j]
```

where `e[j]=tau[j]-conjugate(tau[j-2])`. Every `e[j]` for `3<=j<=130`
is certified nonzero by the two loops. The missing first lower entry is
exactly zero because `d[1]=d[2]=0`.

The dependency program instead uses `j*(j-1)/(2*(2*j+1))` and the blocks
`2,4,...,128`, `3,5,...,129`; it certifies every `e[j]` for `2<=j<=129`.
The two programs are therefore correctly kept distinct.

The spherical Hankel initial values have real parts `sin(z)/z` and
`sin(z)/z^2-cos(z)/z`, and imaginary parts `-cos(z)/z` and
`-cos(z)/z^2-sin(z)/z`. These are `j+i y` with the stated outgoing sign.
The implemented three-term recurrence is exact and encloses its evaluations
on the entire real root balls. All construction and inversion arithmetic is
Arb/Acb; rational bisection endpoints and rational tail checks use `fmpq`.

## Root and inverse evidence

Both roots have exact rational bracket width `1/(1000*2^320)`. The initial
interval derivative signs and the final endpoint signs pass. The auditor
supplement also confirms that the actual nested Arb constructor used by the
source contains both exact final rational endpoints. The resulting balls
agree with the supplied displayed values.

All 128 saved NEW inverse-row enclosures are below 5, hence certainly below
the asserted 1000. Its two first-row sums are approximately 4.76012137354
and 3.08185213030. All 128 saved dependency inverse-row enclosures are below
8, hence below 1000; its corresponding first rows are approximately
7.86799792817 and 3.99587067559. These tighter summaries were checked from
the rigorous saved enclosures, not inferred from floating-point inversion.

## Complete tail/interface accounting

The common exact rational bound `30*130*H(128)` is enclosed by approximately
`4.41028987387e-273`, and is strictly below `10^-200`.

The new finite-to-tail upper entries are in rows 129 and 130. The bounds
`15*(1+j/4)*H(j)` are approximately `5.42291158036e-277` and
`5.17279638019e-280`, respectively, both strictly below the common bound.
The new omitted tail begins at row 131. Its first two full-row bounds are
approximately `4.27309123023e-276` and `4.07647237126e-279`. Full tail rows
include their downward entries into the finite blocks, so no interface
entry is omitted from this accounting.

For the first-order dependency, the omitted upper entries are in rows 128
and 129; their same-form bounds are approximately `5.59767560915e-274`
and `5.42291158036e-277`. Its tail begins at row 130, with row bound exactly
the common rational bound.

For every `j>=130`, the ratio of consecutive bounds `j*H(j-2)` is

```text
((j+1)/j)*64/((2*j-3)*(2*j-1)).
```

Each positive factor decreases with `j`, and at 130 the ratio is
`4192/4326595<1`. This proves the entire remaining row-bound sequence is
decreasing; the check is not a finite-tail extrapolation. The exponential
constants required for the analytic bounds pass at the smallest stated
index and improve with increasing index. The common exact rational bound
also passes `1000*bound<1/2`.

## Scope and findings

No computational error or finite/tail interface gap was found. The first
unproved implication within this computational lane is the analytic
derivation and reconstruction of the infinite boundary problem from the
finite certificate; those steps are explicitly assigned to the parent
mathematical audit. The numeric lane makes no assertion about actual
central `C_l` decay, a nonlinear family, or the original uniqueness problem.
