# Explicit correction to the rotated-product estimate

This is an E1 correction to frozen proof SHA-256 `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`, 241988 bytes, 2034 lines, at commit `b4967d7ef36138eab49376563c45348ac0b0be41`. The frozen bytes have not been edited. The minimal version changes original line 1364 and adds a displayed domain conversion before original line 1370. It retains every other original line and their order. Original bytes use LF; line numbers were computed from these bytes, not copied from a report.

## Original location and inaccurate sentence

The enclosing headings are “Complete uniform-scale nonlinear argument J” (1347), “Closing the local auxiliary two-wall continuation by an analytic iteration” (1349), and “1. A uniform geometry neighborhood at the terminal angular weight” (1353). The next subsection, “2. Putting the real normal correction in the common conformal chart”, begins at 1378. J1 is at 1362–1363 and J2 at 1369.

Original line 1364, verbatim:

> The difference from the spherical expression has H^(1/2)->H^(-1/2) norm O(epsilon) when ||Phi-bw||_(r+3,H)<=epsilon. Coefficientwise the left side is the r-th rotation derivative of the actual output, by covariance and holomorphic continuation as in N.

Attached to the whole differentiated product, the first sentence is false for r>0. It is not recast here as a proved smoothing estimate.

## Exact admissible scaling countertest

Take the common meridian map `Phi(w)=b(1+epsilon)w`, keeping Q fixed. For any fixed allowed annulus its twelve-derivative distance from bw tends to zero with epsilon. Both walls are real concentric spheres of radii `B=b(1+epsilon)` and `BQ`; all positivity, separation, axis and embedding requirements remain valid for sufficiently small nonzero epsilon. Thus the test is a legal common scaling, not an arbitrary high-frequency perturbation outside the geometry norm.

The reference-measure exterior conormal eigenvalue is

`lambda_l(B)=B^2 k H_l'(kB)/H_l(kB)`.

The frozen differentiated radial series gives, uniformly for B in a fixed positive compact interval,

`lambda_l(B)-lambda_l(b)=-b epsilon(l+1)+O(epsilon/(l+1))`.

For a normalized zonal harmonic at z=0, the r-th rotation derivative of the product is this scalar times `L_y^r Y_l0`. The generator spectral measure has

`||L_y Y_l0||_2^2=l(l+1)/2`,

and Jensen's inequality gives `||L_y^r Y_l0||_2^2 >= [l(l+1)/2]^r`; the upper bound is `l^(2r)`. Dividing the output H^(-1/2) norm by the input H^(1/2) norm therefore leaves a quantity of order `|epsilon| l^r`. It is unbounded for every r>0. For r=0 this test is consistent with the actual order-one Sobolev estimate. This is an exact asymptotic countertest derived from the complete radial series, not a numerical residual. No new experiment is claimed.

## Correct statement and complete domain accounting

Write `A(z)=Lambda_(X_z)-Lambda_b`, `f_z=f composed with R_z`, and `g=(Lambda_X-Lambda_b)f`. For zonal polynomials, physical covariance followed by coefficientwise holomorphic continuation gives `g_z=A(z)f_z`. With the original finite geometry control, each **operator derivative** satisfies

`||partial_z^q A(z)||_[H^(1/2)->H^(-1/2)] <= C_r epsilon`, `0<=q<=r`.

The whole product instead satisfies

`||partial_z^r g_z||_H^(-1/2) <= C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2)`.

This is the full Leibniz sum, including every differentiated input. The zeroth-order estimate is retained. For `tau` in the stipulated compact positive interval, the exact rotation moments obey

`M_(l,j)(tau) <= C_j exp(2tau l)(l+1)^(2j-1/2)`,

`M_(l,0)(tau)+M_(l,r)(tau) >= c_r exp(2tau l)(l+1)^(2r-1/2)`.

The input Sobolev factor `(l+1)` therefore produces the squared weight `exp(2tau l)(l+1)^(2r+1/2)`, while the output factor `(l+1)^(-1)` produces `exp(2tau l)(l+1)^(2r-3/2)`. Consequently the valid same-width estimate is

`||(Lambda_X-Lambda_b)f||_A_tau^(r-3/4) <= C_r epsilon ||f||_A_tau^(r+1/4)`.

Polynomial density and the already stated smaller-width/Fatou passage identify the operator and endpoint norm. The manuscript gives this as Lemma `an:leibniz`; it includes the Laplace-integral lower bound rather than citing the audit's favorable classification.

## Existing proof and downstream call map

All ranges below are actual frozen line ranges.

| Frozen location | Existing argument or use | Correct input/output obligation |
|---|---|---|
| 1039–1068 | Pulled-back variational inverse and reference conormal | H^(1/2) → H^(-1/2); small coefficient difference |
| 1070–1090 | Covariance, exact rotation norm, initial quarter-order estimate | A_tau^(1/4) → A_tau^(-3/4) |
| 1355–1361 | Twelve-derivative neighborhood and direct inverse differentiation | Uniform coefficient derivatives, with fixed pole disks |
| 1362–1369 | Full Leibniz formula and rotation moments | A_tau^(r+1/4) → A_tau^(r-3/4), retaining differentiated input |
| 1370 | Analytic multiplier analogue | Same input regularity on both sides; no width reduction |
| 1372 | Actual uses r=0 and r=4 in Green propagation | p=1/4 and p+4=17/4; one radial derivative gives p+3=13/4 |
| 1374–1376 | Normal multipliers, filled ellipse, uniform inverse and endpoint limit | Rotated H^(7/2) → C^2, fixed positive sigma; uniform constants |
| 1380–1394 | Whole-circle real normal realization and transport | Uses the already bounded normal multipliers; Xi twelve derivatives on H−3delta |
| 1398–1418 | Complex-Q continuation and Taylor remainder | Same uniform operator bounds in a fixed conjugated space; explicit smaller output width |
| 1422–1436 | Actual iteration and limit | Uniform p/p+4 bounds, summable increments, positive limiting annulus |
| 1493–1501 | Uniform cylinder, pole disks, modulus normalization | Same r=0,4 neighborhood; no all-r claim |
| 1509–1538 | Cylinder iteration and coefficient expansion | Reuses uniform projected inverse and quadratic update |
| 1619–1638 | General local-input section | X_L directly bounds all needed input derivatives on a fixed complex compact |

The preceding source theorem's finite-dimensional recovery of incidence from exterior Cauchy data (703–709) is not extended to arbitrary local input. The section instead bounds its input traces directly by X_L and bounds outgoing output by the exterior inverse. The distinction is retained explicitly.

## Editorial assessment and provenance limits

The editor reread the full frozen proof and the C094 B/E reports, P1–P8, and B's crosscheck. The needed higher input space is already J2; all downstream calls use r=0 or r=4 and the input regularity explicitly supplied there. On that inspected dependency chain this correction adds no physical hypothesis, inverse, analytic width, or carrying estimate absent from the frozen derivation. It therefore remains E1, an explicit correction of an overstrong sentence and expansion of its adjacent proof, rather than M1. This is an author-side editorial assessment for the new revision; the independent revision review must check it. No new fresh verdict or external expert acceptance is claimed.

C094 sources: `J1364_EXPOSITION_SCOPE.md`; `reviews/E_TERMINAL/POST_FIRST_COMPARISON.md`, P1–P8; `reviews/B_SECTION/FIRST_REPORT.md`, Sections 6–8; and `reviews/B_SECTION/POST_FIRST_CROSSCHECK.md`. These are provenance for the correction, not mathematical premises in the formal proof. The scaling countertest remains preserved. If a later review locates a use of the false undifferentiated-input estimate, that finding must be frozen as `NEW_BEARING_ISSUE`; this note does not authorize silently strengthening the proof.
