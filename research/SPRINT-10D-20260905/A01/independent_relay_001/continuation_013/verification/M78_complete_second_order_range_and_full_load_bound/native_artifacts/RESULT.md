# Independent proof verification

Terminal verdict: `PROVED` at the normalized six-item scope.

Verification JSON verdict: `correct`. No critical errors or gaps were found.

Run: `20260909T091155Z_c41ea51076f1`. `RH_MODE=AUDIT_RH`.
Allowed history: the current submitted statement and complete assembled proof,
new verifier-private artifacts, and primary literature. Every helper was
explicitly requested as `gpt-6-astra / ultra`; effective backend identity remains
`UNVERIFIED` in the absence of attestation.

## Statement and hypotheses

The verified result is the complete normalized second-order complex-dipole
calculation, comprising all six numbered conclusions. The radii are the exact
isolated roots in the submitted rational brackets. The first-order tangent is
the unique bounded solution of the specified infinite operator, with the exact
X,Y normalization. The incident path is `(1-epsilon)U0+epsilon exp(i x_z)`.
The unknown second-order field is a common outgoing Helmholtz solution smooth
on `r>=a`, and both radial accelerations are real and smooth. Conjugation of
entire coefficient functions means Schwarz reflection.

The proof establishes a boundary-jet reduction and criterion, together with
certified necessary bounds. It does not assert actual smooth second-order
solvability or its failure.

## Sequential proof and dependency audit

The root read and reconstructed the argument in its submitted order. The
independent analytic helper's complete ordered derivations are recorded in
[structure_audit.json](structure_audit.json); the independent arithmetic
helper's source and analytic-tail audit is in
[certificate_audit.json](certificate_audit.json). Neither agreement nor a
historical verifier label was used as mathematical evidence.

| Claimed conclusion | Checked proof and evidence |
| --- | --- |
| Full Taylor equation, interpolation shift, three sectors and real polar reconstruction | Direct composition through order epsilon squared gives the coefficient 2 on `f partial_r W`; the radial ODE gives `j1''=-2 kappa/R`. Both products and the physical incident residual are retained. Fourier reality gives exactly `Im B=d` and `A-s2 conjugate(C)=D`, with a global Cartesian reconstruction and a lossless azimuth projection. |
| Complete central dipole compatibility | The annular current of the entire first-order field has zero divergence. Its zero azimuth term is exactly the two-product integral I. The Wronskian gives `kappa_R y1(R)=-1/R^2`, hence `Re c1=-3 Phi/(4 pi)` with free imaginary part. No zero-flux assumption is used. |
| Entire outgoing realization of arbitrary entire side data | The all-degree angular identity, conjugated two-radius elimination and residual subtraction give the distinct side operator. Its new 64+64 blocks pass interval inversion. Every omitted row and both finite-to-tail couplings are covered by the written bound. The Neumann argument gives norm below 2000, and supergeometric decay recovers the low rows and both pole conditions. |
| Exact central range criterion | Both determinant signs in the two-radius inverse are correct. Exact low-degree balls and the energy contradiction for every degree at least 8 leave only degree 1 resonant. Spherical-Laplacian estimates prove necessity of rapid decrease, and angular/radial derivative bounds plus the outgoing Poisson solution prove sufficiency. |
| Bounds for the actual infinite load | The exact principal solve is distinguished from the infinite solution. The residual estimate, every weighted M_p bound, K/L/P errors including both incident pieces, both quadratic product errors, and both-radius coefficient inflation are valid. Fresh interval execution proves the strict thresholds, and harmonic orthogonality and the boundary equation give the conditional acceleration bound. |
| Proper nonclosed auxiliary range and finite huge realizations | The explicit entire zero-flux pair forces `Im c_l -> 1` and a nonsmooth trace. Its polynomial truncations converge locally uniformly as entire functions and are smoothly realizable. Arbitrarily large finite coefficients are also realizable. These auxiliary data are not identified with the physical quadratic load. |

The retained first-order construction was checked in full: root isolation,
B0 identity, conjugation and forcing, tail-coordinate reduction, all-index
Hankel bounds, finite-to-infinite inverse bridge, supergeometric solution,
outgoing realization, low residual recovery and polar velocities. The topology
addendum's fixed-collar H1 convergence, trace/DtN bounds and smooth far-field
kernels justify every fixed C^m remainder estimate. Scaling by `y=k Q^T x`
divides radii, velocities, accelerations and far-field amplitude by k, with
the observation direction rotated by `Q^T`.

## Primary foundations

The required native arXiv theorem searches were performed before web fallback;
their actual results and rejection of unrelated statements are retained in the
run's `reference_checks` memory channel.

- [Kirsch, Theorem 2.1 and complete proof](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf): printed pp.82-87 were read, and pp.83-87 were also rendered with installed Poppler and visually inspected. The C2 real-deformation, dimension-three outgoing Dirichlet setting applies. Its fixed-domain variational proof supports the stated linear extension to the smooth Herglotz base and varying incident field. No second-order existence theorem is imported.
- [DLMF 10.49.17-18](https://dlmf.nist.gov/10.49.E18) and [10.51](https://dlmf.nist.gov/10.51): factorial coefficients, real-radius positivity, initial functions and derivative recurrences match exactly. The root additionally reconstructed the complete positive Hankel-square identity from the terminating Hankel formula and the third-order ODE for `r^2 |h_l|^2`; the derivation is in `reference_checks`.
- [Bao-Ma-Lai-Li](https://arxiv.org/html/2501.03719v1) and [Hagemann-Hettlich](https://www.waves.kit.edu/downloads/CRC1173_Preprint_2020-11.pdf) were checked only for their expressly contextual role. The latter's Maxwell/perfect-conductor setting is distinct. No theorem from either is needed for the direct Taylor calculation or an existence conclusion.

The local retrieval script successfully saved Kirsch's 596291-byte PDF, then
received HTTP 403 for DLMF. DLMF was successfully read through the built-in web
tool, so this was an access limitation, not a missing foundation. The event is
preserved in `failed_checks` without being classified as a mathematical error.

## Independent computation

[INDEPENDENT_REPLAY_REPORT.json](replay/INDEPENDENT_REPLAY_REPORT.json) records
five actual zero-exit computations with exact command arrays and raw
stdout/stderr. Every first-order and side inverse row is certified separately;
all full-load mathematical certificate fields reproduce. The controlling source
checks `all(abs(v)<10**6 for v in S)`. The rejected `max` version and the supplied
historical polynomial-division failure remain retained and are not premises.

The complete tail bridge proves:

- `|z_200| > 10^320`;
- `|c_200| > 10^18`;
- for every full second-order solution, the normalized angular L2 norm of
  `g_a` is greater than `10^319`.

The enclosed dominant components are approximately `Re z_200=2.25309e321` and
`Im c_200=6.39791e18`. The assertions use full balls, not these decimal summaries.
[INDEPENDENT_PROJECTION.json](replay/INDEPENDENT_PROJECTION.json) additionally
checks both finite mode-200 projections by direct weighted monomial integration,
independently of the submitted triangular elimination. The analytic tail proof
is separately necessary and has been audited.

## Scope limitations and first open arrow

First unproved or false line within the six claimed conclusions: none found.

Exactly one first open arrow remains beyond this scoped theorem:

> Determine whether the actual forced central sequence z_l is rapidly decreasing,
> or prove an infinite subsequence violating rapid decrease.

A single huge finite coefficient does not settle that question. No nonlinear
persistence, continuation to epsilon=1, unrestricted uniqueness result or exact
fixed-plane equal-data obstacle pair is established. The plane has coefficient
one only at epsilon=1. No c011/M61/M77 or root hemisphere premise was imported.

## Reproducibility and preservation

All new outputs are confined to this isolated verification workspace. No
canonical state, frozen author directory, Git branch, B device, Goal, installed
environment or publication state was modified. No Lean claim is made.

The installed interpreter used was:
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.

To repeat the mathematics, create a fresh private directory and copy the exact
sources and required root-certificate layout from `replay/`. Execute the command
arrays in its replay report from that fresh directory. Use `-B`, fresh output
names, and only the existing interpreter. The source scripts intentionally
reject reused certificate destinations. Sources, exact root data, certificates,
independent checks and raw logs are retained under `replay/`.

`verification.json` is the final machine-readable verdict. `STATE_DELTA.json`
records only this audit result and proposes no canonical claim promotion.
The root manifest excludes itself and runtime-owned live logs, and includes
the completed run-specific memory channels without a checksum cycle.
