# R007 C002 — actual-source projection at the coalescing transverse modes

RH_MODE = RETHLAS_ONLY. Same native role C and problem cb2d/CB2D-R001-20261016.
AUTHOR_DERIVATION_PENDING_NONAUTHOR_REVIEW. Written after freezing CHALLENGE_FIRST_REPORT_002.md and its SHA256. This is not independent acceptance of C's new work.

## 1. Question, result, and precise distinction from the other routes

The tested mechanism is this: at longitudinal Fourier frequency +k or -k in the ORIGINAL incident direction, the two transverse Helmholtz modes coalesce. Compact support then needs two moments, not merely the usual nonzero-frequency radiation cancellation. Could the extra moment exclude the actual two-wall source difference?

The calculation below establishes the required mapping before using it, including tangencies and flat source segments. It finds that the second moment condition is exactly the first observed angular derivative of the equal far fields. Thus coalescence supplies no new exclusion. The retained compact field, including hidden fluid in a nonnested pair, is reconstructed by a nonzero inhomogeneous transverse equation. The first unproved line of this attempted closure is that the actual source constraint supplies an additional transverse-moment or sign condition beyond these already measured characteristic identities.

This is different from A_002's local-source-regularity direction: no source-base analytic continuation, graph inverse, analytic wall or Goursat contact criterion is assumed. A_002 itself is not a proof dependency and has not been read. It is also different from C001's ordered-range division: there is no deformation path, scattering generator, inverse infinitely smoothing Gram operator, finite-dimensional resonance reduction, or angular atom regularization claim. The only field is the original single-plane scattering pair.

A targeted memory search found the older R002 N2 complex-source moment cancellation and its uncontrolled longitudinal shell integral. Therefore the vanishing of all complex on-shell moments is NOT claimed new. The specific additional test here is whether the coalescing transverse modes add a constraint at +/-k, with a distributionally justified projected-wall map and a complete compact inverse. The answer is negative by the exact calculation, rather than by an invented source example.

No class of actual pairs is excluded. No physical or abstract counterexample is constructed.

## 2. Original fields and the legitimate compact source map

Let D1,D2 be the two original obstacles, with complete smooth Jordan walls Gamma_j, original k>0, direction d, and p(x)=exp(ik d.x) with coefficient one. Let U_j=p+s_j, q_j=partial_nu_j U_j, and only s_j be outgoing. Assume the original equal far fields for the purpose of testing incompatibility. Rellich makes U1=U2 in the unbounded common fluid.

Define W_j to be U_j on its original fluid and zero on D_j. Zero Dirichlet trace makes W_j locally H1. For every compact smooth test psi, integration by parts on the fluid, whose normal at the wall is -nu_j, gives

\[
(\Delta+k^2)W_j=\sigma_j,\qquad
\sigma_j=q_j\,ds_{\Gamma_j}.                              \tag{2.1}
\]

There is no derivative of a delta because the Dirichlet trace is zero. The sign follows from -psi partial_n U_j=+psi q_j on the fluid boundary. Both real and imaginary parts are included.

The difference

\[
h=W_1-W_2,\qquad \sigma=\sigma_1-\sigma_2
\]

is compactly supported and belongs to H1(R2), since it vanishes outside a sufficiently large circle. It satisfies

\[
(\Delta+k^2)h=\sigma.                                    \tag{2.2}
\]

For a nested pair choose 1=-, 2=+. Then h=U_- throughout the FULL annulus D_+\cl(D_-), and is zero elsewhere. No annular eigenspace has been projected out or inverted. For a nonnested pair h retains U1-U2 on EVERY bounded common-fluid component, U1 where only fluid 1 is present, and -U2 where only fluid 2 is present. Hidden fluid is not declared zero or identified across the two fields. This definition requires no finite hidden-intersection graph.

This map is consistent with the complete original layer formula on the physical branch:

\[
W_j=p-S_jq_j,\qquad
h=S_2q_2-S_1q_1=-\Phi_k*\sigma,\quad
(\Delta+k^2)\Phi_k=-\delta.                              \tag{2.3}
\]

One way to establish the globally valid first identity, including the interior, is to apply (2.1): W_j-p and -Phi*sigma_j have the same distributional source and the same outgoing character outside a large circle. Their difference is an entire homogeneous Helmholtz solution which is outgoing, hence zero. Equivalently the full physical interior source identity S_jq_j=p gives it directly. Neither argument uses invertibility of an interior Dirichlet problem at a resonant k.

The original source formula contains every term
K_a=E((z-a)(w-bar a))-J((z-a)(w-bar a))Log_a/(4pi).
Equation (2.3) uses that COMPLETE kernel on the physical branch. For the companion it uses E^c=E-iJ/2 and the actual bar q_j. It is not a leading logarithm replacement.

Equality of the far fields gives H1=H2 for the entire J source coefficients, so the two complete sources agree on their genuine common exterior lift, including any matched whole-wall deck correction. It does not identify source-arc integrals across different walls. All partial source-cut endpoints and actual integer changes of a complex continuation remain those of the unchanged originals. The physical Fourier map below neither continues a mixed source contact nor cancels those partial arc terms. It uses (2.1)-(2.3) on the real plane only, where each physical generator has coordinate windings (1,-1).

In particular the common incident field is canceled only AFTER compactness of h and the global distributional identities are established. The separate integrals of e^{-ikt}W_j along an infinite line would not converge: their common incident part becomes the constant 1.

## 3. Projected actual sources without illegitimate wall division

Set e=Jd, x=t d+y e. Choose T,Y so that h and both source measures have support in |t|<=T, |y|<=Y. For each complex longitudinal frequency zeta define

\[
H_\zeta(y)=\int_{\mathbb R}e^{-i\zeta t}h(t,y)\,dt,        \tag{3.1}
\]
\[
\langle\rho_\zeta,\psi\rangle
=\int e^{-i\zeta\,d.x}\psi(e.x)\,d\sigma(x).              \tag{3.2}
\]

These are well-defined: h is compactly supported L2, so H_zeta is an H1 function of y, by Cauchy-Schwarz over a finite t interval, and has compact support. Rho_zeta is a finite complex measure supported in [-Y,Y]. Their dependence on zeta is entire in the respective distribution spaces; every derivative inserts a bounded power of -it on the fixed compact support. No infinite-line transform of a nondecaying individual incident field is used.

For a regular y value at which the original walls meet the line transversely, the pushforward measure has density

\[
\rho_\zeta(y)=
\sum_{a\in\Gamma_1:\,e.a=y}
  \frac{e^{-i\zeta\,d.a}q_1(a)}{|d.\nu_1(a)|}
-\sum_{a\in\Gamma_2:\,e.a=y}
  \frac{e^{-i\zeta\,d.a}q_2(a)}{|d.\nu_2(a)|}.             \tag{3.3}
\]

Indeed for a positive wall tangent tau=Jnu,
d(e.gamma(s))/ds=e.tau=d.nu. The absolute Jacobian is essential; the sign between the two walls is the sign in sigma, not the sign of d.nu.

Formula (3.3) is NOT used at projection-critical points. A smooth wall can have d.nu=0, arbitrarily degenerate tangencies, or segments with constant y. Such a segment can contribute an atom to rho_zeta. Definition (3.2) includes all of these without division or deletion. It also includes every full wall portion, exposed or hidden.

Transform (2.2) in t distributionally. Twice integrating the compact h against exp(-i zeta t) gives -zeta^2 H_zeta, so

\[
H_\zeta''+(k^2-\zeta^2)H_\zeta=\rho_\zeta .              \tag{3.4}
\]

This is an inhomogeneous equation with the actual source difference. It is not a homogeneous resonance equation for H_zeta. The conjugate phase obeys the same equation with

\[
H_\zeta^\#=\overline{H_{-\bar\zeta}},\qquad
\rho_\zeta^\#=\overline{\rho_{-\bar\zeta}}.               \tag{3.5}
\]

Thus at +k its conjugate datum is the conjugate of the -k projection. It is not obtained by conjugating the +k value while leaving its parameter unchanged.

## 4. The complete transverse inverse and both end conditions

Define an entire function of zeta by

\[
S_\zeta(r)=\sum_{n\ge0}
 \frac{(-1)^n(k^2-\zeta^2)^n r^{2n+1}}{(2n+1)!}.         \tag{4.1}
\]

For beta^2=k^2-zeta^2 it equals sin(beta r)/beta, with limiting value r at beta=0. It satisfies S(0)=0, S'(0)=1 and S''+(k^2-zeta^2)S=0. The causal fundamental solution 1_{r>=0}S_zeta(r) has distributional operator equal to delta, including any atoms of rho.

Since H_zeta vanishes to the left of the source support, uniqueness for the scalar Cauchy equation gives

\[
H_\zeta(y)=\int_{s\le y}S_\zeta(y-s)\,d\rho_\zeta(s).
                                                                  \tag{4.2}
\]

For clarity, uniqueness here does not discard an annular kernel. The difference of two solutions of (3.4) with the same measure right side and zero left Cauchy data satisfies a constant-coefficient homogeneous ODE. It is smooth, and its two Cauchy data are zero, so it vanishes. The forcing rho may be nonzero, and the resulting H may be nonzero. The entire physical h is still present.

For beta != 0 and y>Y, the right side of (4.2) equals

\[
\frac{\sin(\beta y)}{\beta}C_\zeta
-\frac{\cos(\beta y)}{\beta}D_\zeta,\quad
C_\zeta=\int\cos(\beta s)d\rho_\zeta(s),\quad
D_\zeta=\int\sin(\beta s)d\rho_\zeta(s).                  \tag{4.3}
\]

It vanishes on the entire right ray exactly when C_zeta=D_zeta=0. These are two end conditions. They are equivalent to

\[
\widehat\sigma(\zeta,\beta)=
\widehat\sigma(\zeta,-\beta)=0,\quad
\widehat\sigma(\zeta,\beta)=\int e^{-i(\zeta t+\beta y)}d\sigma .
                                                                  \tag{4.4}
\]

At zeta=+k or -k, beta=0 and the two oscillatory modes become 1,y. Formula (4.2) becomes

\[
H_{\pm k}(y)=\int_{s\le y}(y-s)d\rho_{\pm k}(s).
                                                                  \tag{4.5}
\]

For y>Y it is y M_0^\pm-M_1^\pm, where

\[
M_0^\pm=\int d\rho_{\pm k},\qquad
M_1^\pm=\int s\,d\rho_{\pm k}.                           \tag{4.6}
\]

Hence compactness requires BOTH M0=0 and M1=0. Keeping only M0 would leave a generally nonzero constant tail. This is the candidate extra constraint tested by the route.

The inverse formula retains the left and right Cauchy endpoints. It makes no assumption that each component of a horizontal line in the fluid can be joined through a material region. The whole compact h and full pushforward measure are used. All zero-set contours and signed phase circulations of the original h are left intact; the transform averages their contributions with their actual complex signs and supplies no phase positivity.

## 5. The coalescing condition is already an observed angular derivative

The original far-field normalization is

\[
F_j(\theta)=-\int_{\Gamma_j}e^{-ik\theta.a}q_j(a)\,ds_a .
\]

Parametrize the OBSERVATION circle relative to the same original incident d by
theta(alpha)=cos(alpha)d+sin(alpha)e. No incident direction is changed.
The equal measured far fields give

\[
f(\alpha):=\widehat\sigma(k\cos\alpha,k\sin\alpha)=0
\quad\hbox{for every real alpha}.                       \tag{5.1}
\]

The source is compact, so this composition is an entire function of complex alpha, with differentiation under the finite source measure justified by uniform compact-support bounds. Its real-axis vanishing implies its complex vanishing. Thus (4.4) is already paid at all complex characteristic points: given zeta, roots of
u^2-2(zeta/k)u+1=0 are nonzero and yield the two beta branches through the usual complex sine/cosine parametrization. This is the old full on-shell cancellation, not a new result.

At alpha=0,

\[
f(0)=M_0^+,\qquad
f'(0)=k\,\partial_\beta\widehat\sigma(k,0)
=-ik M_1^+.                                            \tag{5.2}
\]

At alpha=pi the corresponding identities are
f(pi)=M0^- and f'(pi)=+ik M1^-.
Therefore the alleged additional coalescing-mode condition M1=0 is exactly the FIRST measured angular derivative, already zero under the premise. It is not an additional illumination, a frequency derivative, or a transverse-source regularity theorem.

This is the first mechanism's exact failure. In particular it is false reasoning to retain the +k double-root requirement and regard it as independent of the full observation dependence in F. Nothing singular has been left unpaid at that double root.

The complete Fourier identity follows directly from (2.2):

\[
\widehat\sigma(\zeta,\beta)
=(k^2-\zeta^2-\beta^2)\widehat h(\zeta,\beta),\qquad
\widehat h=\int e^{-i(\zeta t+\beta y)}h(t,y)\,dt\,dy .
                                                                  \tag{5.3}
\]

Both sides are entire because their physical distributions are compact. This is exact divisibility of the actual source difference, not division by a nonvanishing elliptic symbol on the characteristic set. Its quotient can be nonzero.

One can see explicitly why taking more angular derivatives does not extract that quotient. At (k,0),

\[
\partial_\zeta\widehat\sigma=-2k\widehat h,\qquad
\partial_\beta^2\widehat\sigma=-2\widehat h,
\]
\[
f''(0)=-k\partial_\zeta\widehat\sigma(k,0)
       +k^2\partial_\beta^2\widehat\sigma(k,0)=0 .        \tag{5.4}
\]

The two nonzero quotient contributions cancel. In physical moments,

\[
\int y^2 e^{-ikt}d\sigma=2\int H_k(y)\,dy ,
\]

which is a complex field integral, not a positive norm and not forced to vanish by f''=0. All higher derivatives tangent to the characteristic curve likewise differentiate a product which vanishes identically there. They do not give the normal derivative of the product. The retained quotient is precisely the compact actual h, not an arbitrary auxiliary source supplied to create a counterexample.

## 6. Original incident atom, both phases, and the second attempted inference

A second possible use of the same coalescence is to transform the two individual physical fields and claim that their unit plane term creates an uncancelable threshold singularity. That claim fails at a definite mapping step.

For the longitudinal Fourier convention used here, the individual incident plane p=exp(ikt) has transform 2pi delta(zeta-k), independent of y. It is a distribution in zeta, not a function that may be evaluated at zeta=k or divided by k^2-zeta^2. The separate improper integral of p against exp(-ikt) is divergent. Any pointwise threshold argument on each W_j requires a distributional radiation prescription first.

By contrast, after equality at infinity and the global source map have been established, h=W1-W2 has an ordinary entire partial transform (3.1). The two coefficient-one incident distributions cancel exactly. Treating one as a positive residual after subtraction would change the original equal-source problem. The actual q_j contributions remain in rho; they have not become arbitrary densities.

At the level of the transverse kernel away from beta=0, the outgoing fundamental solution for
partial_y^2+beta^2, normalized to source -delta, is
i exp(i beta|y|)/(2 beta): its first derivative jumps by -1.
Thus the complete difference field has the formal outgoing representation
-i/(2 beta) integral exp(i beta|y-s|)d rho_zeta(s), whenever this boundary-value representation is interpreted on its legitimate branch. At beta=0 the term proportional to M0/beta disappears because M0=0, and the finite kernel is
(1/2) integral |y-s|d rho_k(s).
With M0=M1=0 this is exactly (4.5), since

\[
\int |y-s|d\rho(s)
=2\int_{s\le y}(y-s)d\rho(s)-yM_0+M_1 .
\]

Formula (4.2), rather than a singular outgoing division, was used for the proof, so this consistency check assumes no unproved distribution product at beta=0.

The companion projection is overline(rho_-k), as in (3.5). A pairing of the +k and companion +k values is consequently a cross pairing with the -k data. It does not automatically produce |rho_k|^2 or |H_k|^2. Even the global positive optical quantity of each wall has equal value under the equal far fields; subtracting the two does not produce a positive source defect. No q/bar q phase, whole-wall source, endpoint, or resonance term has been removed in reaching this failure.

## 7. What the derivation establishes and what would be needed next

Established at author level:

1. A full-wall finite-measure pushforward for the actual compact source difference, valid also at tangencies and constant-projection wall segments, with all hidden-fluid components retained.
2. The exact compact transverse Cauchy inverse, including both end conditions and its entire coalescing-mode limit.
3. Identification of the extra double-root moment with the first angular derivative of the ORIGINAL measured far field.
4. An explicit second-derivative cancellation showing why characteristic data do not determine a normal Fourier quotient.
5. Identification of the invalid individual-field threshold operation: the original unit plane contributes a delta, and its separate threshold evaluation is not a defined integral.

This is a failed direct source-exclusion attempt with a precise obstruction. It is more specific than simply restating that on-shell moments vanish, but it is not an additional exclusion theorem or a solution of a new surrogate. The calculation diagnoses what a genuinely useful source input would have to control: the retained off-characteristic quotient h, or a signed source functional not already annihilated by (5.1), USING q_j as the actual response to the original p. Neither compactness nor the full measured angular jet provides that control.

No new abstract example is supplied to mask the absence of such a theorem. No inverse scattering operator, auxiliary physical wave, free density, parameter matching, finite-mode truncation, spectral kernel deletion, source-arc omission or modified angular measure is used. M's original normalized surface and measure are not replaced by the one-dimensional projection; this is an independent diagnostic of the actual physical pair. It does not remove any part of the positive-mu mixed witness.

The one first open arrow remains:
the complete original fixed-source system excludes the same-S positive-original-mu mixed witness (or, for the direct physical version, forbids a nonzero compact difference realized by the same original p and both full actual walls).
The displayed direct version is an equivalent physical target for this attempted route, not a proved reduction of all X2 to M.

## 8. Dependencies, searches, and reproduction

Bearing inputs are the original problem and source normalization; the full fixed-cut N2b source proof reused by verified hash; the R002 global full-source proof and interface proof read fully during this stage; and the complete original source-radiation normalization body R001 ROOT_FULL_SOURCE_RADIATION_001.md, read fully. Only its source normalization is used, not its entire strict Gram argument as a uniqueness premise. Every new formula above is derived directly from compact distributional integration by parts and the convergent sine series.

The memory hit for R002 FIXED_SOURCE_GLOBAL_CALCULATION is used to identify prior work and avoid a novelty claim. That full file is not supplied in the local reference catalog and is not read outside the workspace; no theorem in it is imported. The on-shell identity needed here is rederived in (5.3). Native theorem retrieval returned unrelated elasticity-corner, shearlet and time-dependent dispersion results. None has the original smooth sound-soft hypotheses and none is used. Their raw return is saved for reproducibility, not as proof evidence.

Reproduce (2.1) with the correct inner fluid normal; establish compact h before canceling its incident transforms; use (3.2), not (3.3), at projection-critical wall points; verify S(0)=0,S'(0)=1 in the complete series (4.1); impose both ray conditions; compute f'(0),f'(pi) and f''(0) directly; and retain the actual h in the quotient (5.3).

M: open. General N2: open. X2: open. Original CB2D: open.
This authored calculation requires another checker before promotion. No whole-problem verifier or Lean was called.

Terminal verdict: CHECKPOINT.

