# R_002 targeted nonauthor reconstruction of C_001

Terminal verdict: CHECKPOINT. The scoped C_001 endpoint inequality passes this review. This is one targeted nonauthor reconstruction, not a whole-target review, a formal proof, a service verdict, or two independent reviews. The round continues under its original deadline, 2026-10-21T01:14:23Z.

RH_MODE=AUDIT_RH. Visibility is the supplied local task packet, frozen C_001 and, after the independent first report, COORDINATOR_001. R_001 spectral and remainder results remain author-only and are not used here. No canonical claim state was changed.

## 1. Exact reviewed statement and bounds

For the original pre-fixed k>0 and d, choose a rotation O with Oe1=d and set physical D_j=k^(-1)O D_j^normalized. In normalized coordinates let S(x1,x2)=(x1,-x2), and define the two radial materials by

\[
r_j(t)=3.5+0.35\sin(3t)+\sum_{\ell=1}^9 x_{j\ell}\phi_\ell(t),
\]

with basis (cos t,cos 2t,cos 3t,cos 4t,cos 5t,sin t,sin 2t,sin 4t,sin 5t), x_0=0 and the exact rational vector

\[
x_1=(0,-0.03453091,0,0,0,0.13648243,0.28012191,0.19824588,0.05061887).
\]

Write E_j=F_{D_j}-F_{S D_j}, with the reflection conjugated by O in physical coordinates. The supported exact-decimal inequalities are

\[
9.5289<\|E_0\|_{L^2(S^1,d\theta)}<9.6659,
\qquad
0.3768<\|E_1\|_{L^2(S^1,d\theta)}<3.4120,
\qquad
\frac{\|E_1\|_2}{\|E_0\|_2}<0.359.
\tag{R2.1}
\]

The stronger machine enclosures are in replay_C001/replay_output_002.json: initial [9.528944841311642,9.665831896645189], endpoint [0.37686216240205,3.411968247104316], and ratio upper 0.3580635950700566. Here the JSON numbers denote their binary64 values, rather than a claim that each printed shortest decimal has the same directed rounding as an exact decimal. The weaker strict decimal bounds (R2.1) were checked separately by exact BigInt comparisons.

For the endpoint and the straight interpolation from x_0 to x_1,

\[
\operatorname{reach}(\Gamma)>0.1263/k,
\quad d_H(\overline D,\overline{S D})>0.1059/k,
\quad \overline{B_{2.4/k}}\subset D\subset B_{4.55/k}.
\tag{R2.2}
\]

The protected core has wall distance at least 0.05/k. These are genuine original materials with complete analytic Jordan walls. The full complex original response, including all uncomputed actual modes, is bounded in (R2.1). No source coefficient is identified with the actual q_D.

## 2. Review order and evidence separation

FIRST_REPORT_002.md was frozen at 2026-10-20T19:56:59.6303443Z, SHA256 ecad871278fbaec7a5fa8e04ce71b3a93a9010e34d24678338e9567d7801202e, before any coordinator document was opened. It records the independently reconstructed physical bridge, geometry, code audit and the then-pending execution checks. It is unchanged. There was no first-report mathematical failure to repair, and no author feedback was used before the freeze.

After the freeze, the coordinator forward-error, geometry and mirror notes and read addendum were read. Their labels remain AUTHOR_ONLY. The forward bound is algebraically the same as C's; the reach argument is the same global chord argument. The coordinator's different gauge proof gives a weaker Hausdorff lower bound. It is not needed for C's stronger bound. The mirror-angle note is outside this endpoint review and is not a carrying exclusion. Its cited historical dependency and the multiplier paper were not newly reviewed in full here.

The C final source/input/output and main proof match their frozen manifest. The pre-audit source and 4096-cell output are noncarrying; their reported earlier arithmetic defects are not silently replaced or accepted. Discovery optimizer outputs, finite-difference derivatives, the shell mechanism and the proposed next-step script are also noncarrying.

## 3. Physical bridge reconstructed

Normalization y=kO^Tx preserves the coefficient-one incidence and rotates the far-field argument without changing its L2 norm. S fixes exp(iy1). The reflected total field U_D(Sy) solves the complete forward problem for SD and therefore equals U_SD. This uses one physical incidence.

The trial V has exactly the finite outgoing part

\[
V=e^{ir\cos t}+\sum_{n=-26}^{26}a_nH_{|n|}^{(1)}(r)e^{int},
\qquad a_n=c_n/H_{|n|}^{(1)}(3.5).
\]

The exact c_n are the supplied 15-place rational real and imaginary components. Their only singularity is at the protected origin. The plane term is never truncated. For fixed integer order, Hankel asymptotics give

\[
H_m^{(1)}(r)\sim\sqrt{2/(\pi r)}e^{i(r-m\pi/2-\pi/4)}.
\]

Dividing by the original far-field prefactor e^(i pi/4)/sqrt(8 pi r) gives -4i e^(-im pi/2), not a three-dimensional factor. Thus

\[
F_V(t)=-4i\sum a_ne^{-i|n|\pi/2}e^{int},
\quad \|F_V-F_V\circ S\|_2^2=32\pi\sum_{n=-26}^{26}|a_n-a_{-n}|^2.
\tag{R2.3}
\]

Both signs of n, both real phases and the zero mode are present; the zero mode cancels only by the exact reflection difference. The finite norm is integrated by Parseval, not observation nodes. The asymptotic and series conventions were cross-checked against [NIST DLMF 10.17.5](https://dlmf.nist.gov/10.17.E5), [10.2.2](https://dlmf.nist.gov/10.2.E2) and [10.8.1](https://dlmf.nist.gov/10.8.E1). These are standard identities, not new scattering conclusions.

Let w=V-U_D in the actual exterior, f=V|Gamma and q_w=partial_nu w. This w is exactly homogeneous and outgoing. It contains the entire unknown difference from the actual forward solution. Its normal derivative is q_w=partial_nu V-q_D; the computation bounds q_w and never assigns q_D.

For a=y.nu>=a_min>0 and |y|<=R the independently differentiated multiplier is

\[
J=2\Re[(y\cdot\nabla\bar w+\tfrac12\bar w)\nabla w]
-y(|\nabla w|^2-|w|^2)-2|y|\Im(\bar w\nabla w),
\quad \operatorname{div}J=|\nabla w-i e_r w|^2.
\]

The outer-circle flux is

\[
J\cdot e_r=r|w_r-iw|^2-r|\nabla_Tw|^2+\Re(\bar w w_r).
\]

Its integral tends to zero. One justification uses the smooth compact-boundary Green representation of w: the Hankel kernel and its first derivatives have uniform large-r expansions for source points on that compact wall. Consequently w=O(r^(-1/2)), w_r-iw=O(r^(-3/2)), grad_T w=O(r^(-3/2)) and Re(conj(w)w_r)=O(r^(-2)). This does not assume an actual Rayleigh expansion converges at the noncircular wall or interchange an uncontrolled mode tail.

The inner exterior normal is -nu, so integral_Gamma J.nu<=0. With b=y.tau the wall expression is

\[
a|q_w|^2-a|f_\tau|^2+a|f|^2
+2\Re[(b\bar f_\tau+(1/2+i|y|)\bar f)q_w].
\]

If f_j are the L2 norms of f and its tangential derivative, let

\[
B_*=R f_1+(1/2+R)f_0,
\quad Q_*={B_*+\sqrt{B_*^2+a_{min}R f_1^2}\over a_{min}}.
\]

Cauchy-Schwarz gives ||q_w||<=Q_*. This is exactly the code's C,B,Q formula after eliminating its square-root scaling. The imaginary Green identity, with the material-to-fluid normal, gives

\[
\|F_w\|_2^2=8\pi\Im\int_\Gamma\bar f q_w\,ds
\le8\pi f_0Q_*.
\tag{R2.4}
\]

In general k the outgoing flux is still ||F_w||^2/(8 pi), since the k from differentiation cancels the 1/k in the squared far-field prefactor. Reflection is an L2 isometry, so

\[
\left|\|E(D)\|_2-\|F_V-F_V\circ S\|_2\right|
\le2\sqrt{8\pi f_0Q_*}.
\tag{R2.5}
\]

The standard forward problem is not solved by an interior Dirichlet inverse. The supplied combined-field construction is consistent: for exterior trace I/2+K-i eta S, an exterior homogeneous zero forces interior trace -mu and normal derivative i eta times that trace. The imaginary energy identity for eta>0 eliminates the kernel. Thus interior resonances remain allowed. No q_D zero is divided out, and no nonlinear body term is silently dropped: w is an exact difference in the actual domain, not a pulled-back Taylor truncation.

The real chart is a restricted reflection family. A radial change delta r has real normal velocity delta r*r/sqrt(r^2+r'^2); the reflected member has its reflected real velocity. The members are linked, which is permissible for this construction. This does not assert the existence of two independently controllable shape inverses. The alternative second-zero-wall coefficient b, and its off-root distinction from q, do not enter this endpoint proof.

## 4. Full geometry reconstruction

Exact rational summation gives sum |x_1ell|=0.7, L=2.86186594 and K=8.98249954. The straight interpolation retains these upper bounds and the fixed sine coefficient. Radial positivity gives a globally embedded complete Jordan wall with connected exterior, and common-fluid connectivity follows directly from r>max(r(t),r(-t)). Hidden fluid is absent for this selected family; it is not discarded from the general problem.

For shortest angular difference delta<=pi, m<=r<=R and B=R+2L+K,

\[
|X(s)-X(t)|^2\ge4m^2\delta^2/\pi^2,
\quad 2|(X(s)-X(t))\cdot\nu(t)|\le B\delta^2.
\]

Taylor's integral formula proves the second bound because X'(t) is tangent. For |z|<4m^2/(pi^2 B), X(t) is the unique closest boundary point to X(t)+z nu(t). Every sufficiently close point has a closest point and is normal there; hence this proves global reach, including possible distant self-approach.

The odd radial difference has sine coefficient 0.7, so its positive maximum is at least sqrt(2)*0.35 by Parseval and oddness. If the closed-material Hausdorff distance Delta<m/2, a nearest point y to an outward radial point x is nonzero and their shortest angle is at most pi Delta/m. The radial Lipschitz bound then gives

\[
\sqrt2(0.35)\le\Delta(1+\pi L/m).
\]

Combining with the alternative Delta>=m/2 proves the stated global lower bound. Radial support and positive core margin prevent material disappearance, source exposure or escaping support. No limiting C-infinity endpoint is claimed; all current endpoints and interpolation walls are finite trigonometric, hence analytic.

## 5. Arithmetic and all between-node errors

The arithmetic model is ordinary correctly rounded IEEE binary64 basic operations on the recorded Node/V8 runtime. The code constructs adjacent representable neighbors with DataView. A predecessor/successor around each rounded basic operation encloses the exact result, including gradual underflow. Interval reciprocal rejects a zero-containing denominator. Actual square evaluations were checked against multiplication at every invocation. Square-root guesses are accepted only after outward product inequalities establish the lower and upper bounds; library square roots are therefore not unverified enclosure premises.

All 234 decimal parses in the run were checked using independent BigInt rational representations and direct binary64 decoding. The decimal integer numerators and denominators are exactly representable safe integers. Metadata floating optimizer states are unused. Negative-zero strings and exact zero coefficients cause harmless outward widening, not a missing term.

Machin's formula uses the alternating arctangent remainder. The logarithm uses z=(a-1)/(a+1) and sums 2 sum z^(2j+1)/(2j+1), with remainder bounded by 2|z|^99/[99(1-|z|^2)]. Range-selection integers are followed by checks; no library logarithm or trigonometric value is treated as an exact enclosure. Sin/cos use the next omitted term multiplied by two after reduction to |x|<=3.15. The next ratios are below 0.003. The harmonic-sum inequalities for gamma follow from comparing log(1+1/j) with the adjacent reciprocal integrals; the full width near 10^(-6) is propagated.

For integer n>=0 and z=x/2 the J terms are t_j=(-1)^j z^(n+2j)/(j!(n+j)!). The code retains j=0,...,48. For x<4.56,n<=27, subsequent absolute ratios are below q=0.003. Thus the omitted J tail is at most 2|t_49|, which the interval code encloses. For j=49+l,

\[
|H_j+H_{n+j}-2\gamma|\le127+2l,
\qquad
\sum_{l\ge0}(127+2l)q^l
={127\over1-q}+{2q\over(1-q)^2}<128.
\]

Therefore the Y regular tail is below 128|t_49|; the implemented 400 times the J-tail allowance is safely larger. The complete finite negative-power Y sum and logarithmic contribution are present. H_m'=mH_m/x-H_(m+1) has the correct order convention for negative angular indices, which still use m=|n|. The denominator H_m(3.5) is nonzero, and the computed complex division verifies a positive squared-modulus interval.

For every one of the 16384 cells per geometry, the true center angle belongs to its computed interval, and h>=pi/N covers the entire cell. Local r intervals use hL, and |r'| uses its center enclosure plus hK. The Bessel ODE bounds

\[
|H_m''|\le |H_m'|/r+(1+m^2/r^2)|H_m|.
\]

The full second derivative of each source term is bounded using H_m''r'^2+H_m'r''+2inH_m'r'-n^2H_m; the plane term includes both x'' and x'^2 for x=r cos t. Taylor's theorem then gives the complete-cell b_0,b_1 bounds stated in the first report. The sums use speed dt for f_0^2 and dt/speed for f_1^2, with speed>=r. Thus no sampled zero test, omitted phase, omitted plane-wave mode or unpaid interpolation error carries the estimate.

The instrumented execution checked all 65,538 Hankel call domains: minimum lower endpoint 2.619404063335091, maximum upper endpoint 4.342752594576028, maximum order 27. These lie inside the proved tail regime. It also checked all 7,700,982 sq calls against multiplication and all 234 decimal conversions. Instrumentation leaves the original numerical results unchanged.

## 6. Actual executions and independent inequality checks

The path-only replay ran from 19:58:39.033Z to 19:59:53.591Z, exit 0. The assertion replay ran from 19:58:41.766Z to 19:59:57.030Z, exit 0. Both used Node v24.21.0 / V8 13.6.233.17-node.53. Both numerical record arrays and final ratio exactly match the frozen C output; timestamps naturally differ. Both stderr logs are empty. The original status strings inside copied outputs are deliberately unedited.

The separate independent_postcheck_002.js imports no C interval primitive. Its BigInt comparisons check exact coefficient budgets, radial/derivative bounds, squared star-shaped and Hausdorff inequalities, reach, the positive quadratic root Q, the flux square bound, final interval padding, strict comparison, ratio rounding and the displayed exact decimals. All 34 predicates pass. These are 34 arithmetic predicates, not 34 mathematical results or independent reviewers.

The diagnostic components of the full bound are:

| Quantity, outward decimal upper bound | Initial | Endpoint |
|---|---:|---:|
| Full-wall ||f||_2 | 0.000245530 | 0.003340202 |
| Full-wall ||partial_tau f||_2 | 0.053311572 | 0.792002188 |
| Error normal derivative ||q_w||_2 | 0.189211097 | 6.856960052 |
| One full far-field error | 0.034170032 | 0.758703523 |

Implementation replay corroborates the audited implementation. The mathematical argument is the separate source/geometry/multiplier/tail reconstruction above; an exit code alone would not establish it. The reviewer-authored assertion and BigInt scripts are supplemental review evidence, not independently audited software or new independently accepted mathematical theorems. No mathematical repair of C's endpoint claim was required. The extra explicit details of the Y-tail and exterior-limit checks reconstruct steps already present in C, rather than introducing a new hypothesis or a replacement estimate.

## 7. Accepted, failed and unknown scope

Accepted in this targeted review: the concrete two-pair strict actual nonlinear decrease, positive endpoint discrepancy, whole-wall/all-mode physical error bridge, preserved original incidence, and the stated positive geometry margins. These are D-level scoped results.

No decisive failure was found in the frozen carrying endpoint claim. Minor prose term counts describe update counts rather than initial-plus-update counts; the implemented longer sums are safe. The old pre-audit arithmetic and discovery outputs are not newly accepted.

The inference from this decrease to an equal-data pair is false for this endpoint, since ||E_1||>0.3768. Convergence, existence of another equal-data member, a certified near-root, a uniform contraction and the validity of all intermediate discovery eta/beta values remain unproved. No complete general N2, X2, X0 or M branch is reviewed or established. U and B remain open. No finite-fiber argument or MAIN005 assertion is carrying.

Limited continuation is justified: a full original nonlinear comparison has survived an independent analytic/code reconstruction and a replay. The useful next attack is to make the next comparison informative. With the present endpoint enclosure, a subsequent upper bound would need to fall below the present lower bound 0.37686216240205 (interpreted as the recorded binary64 endpoint) to certify another decrease without sharpening this endpoint. A modest numerical decrease near 1.894 is not enough for that comparison. Either sharpen the complete f_1/between-node enclosure and the current actual interval, or produce a new sufficiently strong full endpoint; pay the same actual-field error again.

The large endpoint between-node derivative term is a concrete diagnostic: h times the reported maximum |f''| bound is about 2.15, close to the reported global |f'| upper bound 2.18. This suggests testing a sharper complete derivative enclosure, not assuming that the finite fit already controls the actual remainder. This suggestion is not an executed improved certificate.

Single first open arrow beyond the reviewed result: protected actual endpoint decrease -> a controlled continuation to an exact non-diagonal zero of the original complete complex far-field map. No such arrow is supplied here.

## 8. Reproducibility and preservation

The original C package and all R *_001 files are unchanged. replay_C001 contains exact copied input, a path-only source copy, the assertion copy, raw stdout/stderr, execution receipts and independent rational checks. Preparation and execution scripts refuse overwriting their evidence outputs. To repeat, copy these stage-002 replay sources and exact input into a fresh directory under the authorized results directory, run each certificate with argument 16384, and then run the independent postcheck with paths adapted to the same frozen C source. Do not rerun into the frozen directories.

No Goal, Git, shared service, configuration, permission, nested-role, forbidden memory/search or whole-target-verification action was used. DLMF web reads were public primary-source identity checks. The exact read scopes and hashes are recorded in READ_LEDGER_002.json; stage outputs are bound by CHECKSUMS_002.json.
