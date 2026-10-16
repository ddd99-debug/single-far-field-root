# R003/A: actual-source growth, fractional sheet means, and the principal-band escape exclusion

RH_MODE=RETHLAS_ONLY. Author derivation, pending fresh independent review. This is a bounded follow-up to the frozen `BOUNDARY_MEASURE_001.md`; that file is unchanged. The original full uniqueness problem remains unresolved. All statements below concern the SAME normalized actual common zero component from R002/M004, not a freely chosen analytic curve or freely chosen layer density.

## 1. Hypotheses, notation, and exact dependency boundary

Assume the hypothetical strictly nested pair in the original problem. Write D for the inner material, Gamma for its smooth Jordan boundary, G=C minus cl(D), and G* for its conjugate. Fix a0 in D and 0<rho<dist(a0,Gamma). The actual density is q=partial_nu U on Gamma. It is smooth, and its conjugate is the actual density of the reflected phase U#; no independent incoming scattering experiment is assumed.

R002/M_GLOBAL_LOG_LIFT_004 supplies the connected proper normalization S of the irreducible common zero component carrying the actual outer-wall germ. On S the coordinate maps lie in G x G*, and there is one actual holomorphic function R such that

    Z=z-a0, W=w-conj(a0), P=ZW,
    exp(R)=P,
    U=U#=0.

The branch is R=log|Z|^2 on the physical starting outer oval. Let c=2 log(rho) and A=R-c. Then

    Re A=log(|ZW|/rho^2)>0.

In fact Re A >= delta:=2 log(dist(a0,Gamma)/rho)>0. No properness of either coordinate map, finite degree, punctured-end classification, analytic inner wall, or prescribed end shape is assumed.

The first package constructs harmonic measures omega_n at a fixed real starting point s0 on a compact smooth exhaustion S_n, and a subsequential probability measure mu after the compactifying map

    eta=(rho/Z, rho/W, 1/(1+A)).

That package proves that mu is supported on finite characteristic source-boundary arrivals with finite actual R and both original zero equations. We use precisely that same exhaustion subsequence and measure. The source-growth calculations in Sections 3--7 are pointwise on S and do not depend on the measure theorem.

Dependencies read in full: R002 M004; I/GLOBAL_PRODUCT_SOURCE_GROWTH_002; L/ISOLATED_END_ADDENDUM and FIRST_REPORT; M_DIAGONAL_CORNER_BARRIER_008; N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001. This note does not use or simplify a characteristic jump formula. Its only new external special-function import is stated with its proof boundary in Section 5.

## 2. Fractional actual-sheet moments and exact complex means

### Statement

For every 0<p<1,

    sup_n integral |A|^p d omega_n
      <= sec(pi p/2) Re(A(s0)^p).                         (2.1)

The same inequality holds for the limiting arrival measure mu. For every 0<sigma<1,

    integral A_b^sigma d mu = A(s0)^sigma,                (2.2)
    integral log(1+A_b) d mu = log(1+A(s0)).              (2.3)

Powers and logarithms use the branch on the right half-plane. The subscript b denotes the finite arriving value. In particular all actual integer sheet variables defined below have p-moments for p<1. This assertion does NOT give their first or second absolute moments.

### Proof

Since arg A lies between -pi/2 and pi/2, A^p is holomorphic and

    Re(A^p)=|A|^p cos(p arg A)
       >= cos(pi p/2)|A|^p>0.

The positive harmonic function Re(A^p) has harmonic-measure mean Re(A(s0)^p) on every S_n. This proves (2.1). In the compactifying coordinate h=1/(1+A), the function |A|^p=|1/h-1|^p is continuous away from h=0 and tends to infinity there. Its extension by infinity at h=0 is lower semicontinuous. The limiting inequality follows by the nonnegative lower-semicontinuous integral inequality for weak probability limits, or equivalently by bounded continuous truncations and monotone convergence. The first package already proves mu(h=0)=0.

Fix sigma<p<1. The bound

    integral_{|A|>M} |A|^sigma d omega_n
       <= M^(sigma-p) integral |A|^p d omega_n

is uniform and tends to zero. On the remaining compact part of the eta-image, A^sigma is bounded continuous. Both its real and imaginary parts have exact harmonic means A(s0)^sigma on S_n. Truncation, weak convergence, and the displayed uniform-integrability estimate prove (2.2). This also proves it for every sigma<1 by choosing a larger p<1.

For (2.3), log(1+A) is holomorphic with imaginary part bounded by pi/2, and

    |log(1+A)| <= C + log(1+|A|).

The p-moment makes this family uniformly integrable: for large M, the ratio [C+log(1+t)]/t^p tends to zero uniformly for t>M. The same truncation argument passes its exact complex harmonic mean. The strictly positive lower bound on Re A also allows the analogous mean for log A; only (2.3) is needed here.

For any fixed convention Arg P in (-pi,pi], define

    N=(R-Log P)/(2 pi i) in Z,
    Log P=log|P|+i Arg P.                                (2.4)

This is the integer of the ACTUAL logarithmic sheet, defined pointwise; it need not be continuous across the principal cut. Its magnitude satisfies

    |N| <= (|Im R|+pi)/(2 pi) <= C(1+|A|),

so (2.1) gives uniformly bounded p-moments of N on all exhaustion boundaries and on mu. No choice of N has been made to simplify a zero equation.

### Sharp limitation of this half-plane argument

On the unit disk, A(t)=(1+t)/(1-t) has positive real part. For almost every boundary point t=e^(i theta), its modulus is |cot(theta/2)|. The boundary p-moment is finite exactly when p<1. Thus a half-plane constraint alone cannot supply a first absolute moment. This is an exact stress test of the moment implication, not an example of an actual scattering surface. It is especially insufficient for a quadratic polynomial in N.

## 3. Full source kernels and a uniform all-sheet growth bound

For b=a-a0, set t_a=(Z-b)(W-conj(b)), and retain the source-normalized logarithms

    ell_a(z)=log((z-a)/(z-a0)),
    ell_a*(w)=log((w-conj(a))/(w-conj(a0))),

each normalized to zero at its own infinity. The entire functions from R002/I are

    J(t)=sum_{j>=0} (-k^2 t/4)^j/(j!)^2,
    E(t)=[i/4-(log(k/2)+gamma)/(2 pi)] J(t)
      -(1/(2 pi)) sum_{j>=1} (-1)^(j+1) H_j (k^2 t/4)^j/(j!)^2.

The reflected regular part is E#(t)=E(t)-(i/2)J(t). On the ACTUAL sheet the kernels are exactly

    Phi_a=E(t_a)-J(t_a)[R+ell_a+ell_a*]/(4 pi),
    Phi#_a=E#(t_a)-J(t_a)[R+ell_a+ell_a*]/(4 pi).        (3.1)

The common zero equations are

    p=integral_Gamma Phi_a q(a) ds_a,
    p^(-1)=integral_Gamma Phi#_a conj(q(a)) ds_a,
    p=exp(xi), xi=(ik/2)[exp(-i alpha)z+exp(i alpha)w]. (3.2)

Thus the full regular source terms and actual sheet R remain present.

Let B=max_Gamma |b| and Q=(|Z|+B)(|W|+B). The elementary series majorants give

    |J(t)| <= exp(k sqrt(|t|)),
    |E(t)|+|E#(t)| <= C(1+sqrt(|t|)) exp(k sqrt(|t|)).

Indeed the unsigned J series is I_0(k sqrt(|t|)) <= exp(k sqrt(|t|)); H_j<=j+1, and the j-weighted majorant is bounded by a constant times sqrt(|t|) exp(k sqrt(|t|)). These estimates retain the entire harmonic-number correction.

The normalized source logarithms have the uniform integrated bounds

    sup_{z in G} integral_Gamma |ell_a(z)| |q(a)| ds_a < infinity,
    sup_{w in G*} integral_Gamma |ell_a*(w)| |q(a)| ds_a < infinity. (3.3)

Here is the relevant local justification, rather than a pointwise bound falsely imposed at the wall. On a bounded exterior collar, cover the smooth compact Gamma by finitely many graph charts. Near the source diagonal the real part of ell_a is log|z-a|-log|Z|, and |Z| is bounded away from zero. Tubular coordinates give uniform integrability of |log sqrt(delta_z^2+s^2)| in the local arclength parameter s. The imaginary part of the normalized logarithm is bounded in these local charts: a chosen local log(z-a) differs from the global zero-at-infinity branch by a locally constant multiple of 2 pi i; away from the diagonal the source-and-field parameter set is compact and the normalized logarithm is smooth. A finite chart cover bounds these constants. At infinity ell_a(z)=O(1/|Z|), uniformly in a. The argument for the starred logarithm is identical. Smooth q is bounded. This proves (3.3), including approach to an arbitrary smooth nonanalytic wall.

Since |t_a|<=Q, (3.1)--(3.3) yield, for a constant depending only on the fixed actual source data,

    |p|, |p|^(-1)
       <= C(1+sqrt Q)(1+|R|) exp(k sqrt Q).             (3.4)

Using BOTH equations, and increasing C to at least one,

    |Re xi| <= log C + log(1+sqrt Q)
                        +log(1+|R|)+k sqrt Q.           (3.5)

There is no missing sheet factor in (3.4) or (3.5).

## 4. One characteristic coordinate large, the other bounded

If |W| is bounded and w stays in the exterior or its finite source boundary, then Q<=C_K(1+|Z|). Consequently

    |Re[(ik/2) exp(-i alpha) z]|
       <= C_K sqrt(1+|Z|)+C_K log(2+|Z|)
                         +log(1+|R|).                 (4.1)

The bounded w contribution has been absorbed into C_K. The reflected statement holds with z and w interchanged. This improves the fixed-sheet statement in R002/I by keeping the actual unrestricted R explicitly and by permitting finite approach of the bounded coordinate to its source wall, using (3.3).

The logarithmic terms in (4.1) have integrable bounds on the exhaustion: |W|>=dist(a0,Gamma), and Re R=log|Z|+log|W|, so a uniform first moment of Re A controls log(2+|Z|) when W is bounded; Section 2 controls log(1+|R|). The first unpaid inequality for turning (4.1) into an original plane-wave or source moment is

    sup_n integral_{|W|<=K} sqrt(|Z|) d omega_n < infinity. (4.2)

Neither the sheet fractional moments nor the two one-sided exponential inequalities prove (4.2). Formula (4.1) confines a large z to an expanding parabolic-width neighborhood of the zero-growth line of the prescribed phase. It is not a bound on |z|. Even for a single complex number, z along that zero-growth line makes the left side zero while |z| is arbitrarily large. This observation only tests the attempted inequality; it does not assert existence of such actual common zeros.

## 5. External Hankel estimate: exact statement, proof read, and applicability

Source: Gergo Nemes, *Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions*, arXiv:1606.07961v2 (2017), Acta Applicandae Mathematicae 150, 141--177, DOI 10.1007/s10440-017-0099-0. paper_id=arXiv:1606.07961; theorem_id=Theorem 1.5, estimate (1.26), together with Appendix A equations (A.1)--(A.2) and the contour estimate in Appendix B preceding Proposition B.2.

The exact part of Theorem 1.5 used is: for an integer m>=0, real nu with |nu|<m+1/2, and a complex argument zeta with |arg zeta|<3 pi/2, the remainder in

    K_nu(zeta)=sqrt(pi/(2 zeta)) exp(-zeta)
       [sum_{j=0}^{m-1} a_j(nu)/zeta^j + R_m^K(zeta,nu)]

satisfies

    |R_m^K(zeta,nu)| <= |a_m(nu)|/|zeta|^m
       sup_{r>=1}|Lambda_{m+max(0,1/2-|nu|)}(2 zeta r)|,
    Lambda_p(v)=v^p exp(v) Gamma(1-p,v),

with analytic continuation in the indicated argument sector. We use m=1, nu=0, a_1(0)=-1/8, so the terminant order is 3/2. The source's symbols m, nu, and zeta are special-function parameters and are unrelated to the obstacle normal, actual sheet integer, or characteristic coordinates.

Full bearing proof read: extracted PDF lines 205--313 (definitions and remainder representation), 398--447 (theorem), 650--747 (remainder integral proof), 929--961 (positivity lemma proof), 1032--1115 (coefficient identity and complete proof of (1.26)), 1762--1826 (Hankel connection formulas), and 1934--2070 (terminant integral and contour estimates). Earlier expansion/context lines 60--205 and supporting lines 930--1040 were also read. Reading ranges and SHA256 are in runtime/A/READ_LEDGER.jsonl. The proof obtains (1.26) by positivity of the hypergeometric kernel in the integral remainder and the exact integral for a_m; this is applicable to real nu=0. No unproved optimized-contour lemma is imported.

For clarity, the needed uniform-sector consequence follows directly from the read contour proof. For p=3/2, initially

    Lambda_p(v)=1/Gamma(p) integral_0^infinity
                      t^(p-1) exp(-t)/(1+t/v) dt.

For |arg v|<=pi/2 this is bounded by one. For pi/2<|arg v|<=pi the elementary bound in Proposition B.1 is uniformly finite. For pi<=arg v<=5 pi/4, rotate the t-contour through the fixed angle 3 pi/8. The denominator then has a uniform positive lower angular bound because

    5 pi/8 <= arg v-3 pi/8 <= 7 pi/8,

and cos(3 pi/8)>0 makes the rotated gamma integral finite. Its bound is independent of |v|. The conjugate rotation handles negative arguments. The analytic continuation is the one used by the theorem. Hence Lambda_{3/2} is uniformly bounded on |arg v|<=5 pi/4. The remainder theorem gives R_1^K(zeta,0)=O(1/|zeta|) uniformly there.

Appendix A gives the exact connections between H_0^(1)(x), K_0(-ix) and between H_0^(2)(x), K_0(ix). Applying the preceding bound to zeta=plus or minus i x gives, uniformly for |arg x|<=3 pi/4 and large |x|,

    |H_0^(1)(x)| <= C |x|^(-1/2) exp(-Im x),
    |H_0^(2)(x)| <= C |x|^(-1/2) exp( Im x).             (5.1)

The common sector is strictly inside the domains of both expansions. This is an actual absolute estimate with a remainder bound, not a formal asymptotic cancellation. The native theorem search and web request/actual responses are saved as runtime/A/search_005_* and web_004_*; the PDF and extracted text are in runtime/A/downloads. The native results themselves were not imported.

## 6. Comparable double escape with the actual logarithmic sheet

Fix M>=1 and restrict to

    M^(-1)<=|Z/W|<=M,
    |P| large.

Use the convention in (2.4) and put

    T=exp((Log P)/2), tau=Z/T, W=T/tau.

Thus Re T>=0 and M^(-1/2)<=|tau|<=M^(1/2). For every actual source point, set

    eta_a=T exp((ell_a(z)+ell_a*(w))/2).

Uniformly in a and in the comparable-coordinate region,

    eta_a=T-(tau conj(b)+tau^(-1)b)/2+O_M(1/|T|),
    |eta_a-T|<=C_M, |eta_a| comparable to |T|.             (6.1)

This follows by expanding ell_a=log(1-b/Z) and ell_a*=log(1-conj(b)/W), both with the specified zero-at-infinity branches. For large |T|, eta_a lies in |arg eta_a|<=3 pi/4. Its principal logarithm equals (Log P+ell_a+ell_a*)/2, even if eta_a^2 crosses the negative real axis. Therefore the ACTUAL source logarithm in (3.1) is

    R+ell_a+ell_a*=2 Log eta_a+2 pi i N.

Using the full regular parts E and E#, and J_0=(H_0^(1)+H_0^(2))/2, gives the EXACT identities

    Phi_a=(i/4)[(1-N)H_0^(1)(k eta_a)-N H_0^(2)(k eta_a)],
    Phi#_a=(-i/4)[N H_0^(1)(k eta_a)+(1+N)H_0^(2)(k eta_a)]. (6.2)

These are a recombination of the full kernels; no regular source term has been dropped.

For r=q or conj(q), define the actual source integrals

    I_+[r]=integral_Gamma H_0^(1)(k eta_a) r(a) ds_a,
    I_-[r]=integral_Gamma H_0^(2)(k eta_a) r(a) ds_a.

By (5.1), (6.1), and the finite L1 norm of the fixed actual q,

    |I_+[r]| <= C_M |T|^(-1/2) exp(-k Im T),
    |I_-[r]| <= C_M |T|^(-1/2) exp( k Im T).              (6.3)

The constants are independent of N. Equations (3.2) and (6.2) become

    p=(i/4)[(1-N)I_+[q]-N I_-[q]],
    p^(-1)=(-i/4)[N I_+[conj(q)]+(1+N)I_-[conj(q)]].     (6.4)

Multiplying both equations, with the incident coefficient exactly one, yields

    16 = N(1-N) I_+[q] I_+[conj(q)]
       +(1-N^2) I_+[q] I_-[conj(q)]
       -N^2 I_-[q] I_+[conj(q)]
       -N(1+N) I_-[q] I_-[conj(q)].                     (6.5)

In particular, a necessary inequality at every such common zero is

    |T| <= C_M [ |N(1-N)| exp(-2k Im T)
                 +|1-N^2|+N^2
                 +|N(1+N)| exp(2k Im T) ].              (6.6)

This is the requested exact two-phase source restriction in comparable double escape.

### Principal-band exclusion theorem

For each fixed M, there is a finite C_M' such that no point of the same actual S has all three properties

    M^(-1)<=|Z/W|<=M, |P|^(1/2)>C_M', N=0.

Proof: on N=0, (6.5) reduces exactly to

    16=I_+[q] I_-[conj(q)].

The opposite exponential weights cancel in (6.3), so the absolute value of the right-hand side is <=C_M/|T|. This is impossible for sufficiently large |T|. End regularity and the existence of any end at infinity are irrelevant to this pointwise exclusion. Both original phases and the coefficient-one normalization are essential to this proof.

The actual starting oval lies in N=0, but R can cross Im R=plus or minus pi on the same connected S. There is NO inference that the entire surface stays in that band.

For N=1, (6.6) gives |T|<=C_M(1+exp(2k Im T)); a sequence of such points with |T| tending to infinity must satisfy

    Im T >= (log|T|)/(2k)-C_M''.

For N=-1 the reflected restriction is -Im T >= (log|T|)/(2k)-C_M''. For general fixed nonzero N, escape requires an appropriate same-sign exponential contribution. The coefficients in (6.5), rather than absolute-value symmetry alone, retain which side occurs for N=plus or minus one.

## 7. What can and cannot be integrated

There is a further valid, restricted moment. On the comparable region where |Im T|<=B0, (6.6) implies

    |T| <= C_(M,B0)(1+N^2).

Consequently, for every 0<r<1/2,

    sup_n integral_{comparable, |Im T|<=B0} |T|^r d omega_n < infinity, (7.1)

by choosing 2r<p<1 in (2.1). The estimate includes the bounded-|T| part after increasing the constant. The same restricted moment follows for mu with suitable measurable-set conventions by the pointwise inequality and the limiting N-moment. No moving-coordinate boundary regularity is needed.

This is not a global coordinate moment. Outside every such horizontal T-strip the unrestricted bound (6.6) contains exponentially growing same-sign products. A sufficient but currently unpaid inequality for averaging its right-hand side would be

    sup_n integral_{comparable} (1+N^2)
                        exp(2k |Im T|) d omega_n < infinity. (7.2)

The fractional N-moments do not imply the quadratic N moment in (7.2), and they do not control exp(2k |Im T|). Nor does the finite limiting mass at infinity control this uniform-integrability question. Even a uniform bound on Re R only controls log|T| because Re R=2 log|T|. The exact identity (6.5) allows cancellations between its four actual terms; it does not make the sum of their absolute values integrable.

For original source tests, (6.3) gives H=-[I_+[q]+I_-[q]]/2 in this region. Thus a sufficient growth bound for |H| is C |T|^(-1/2) exp(k |Im T|), whose integral is likewise not paid by the present estimates. The coordinate restriction (7.1) makes this bound harmless inside each fixed horizontal strip, but leaves the unbounded imaginary directions. In the one-coordinate regime, (4.2) remains the first missing estimate before even the weaker right-hand side of (4.1) can be integrated. These are precise failures of deductions from the available bounds, not claims that those integrals actually diverge on the physical S.

No bounded-type statement for the original incident exponential, full J-source transform, or separate Green-action cocycle pieces has been established. The holomorphic functions A^sigma and log(1+A) DO have exact limiting means; replacing them with an exponential of a characteristic coordinate is the unpaid step.

## 8. Failed attempts preserved and exact scope

1. Dropping the integer sheet term would make every double escape look like N=0 and yield a false global exclusion. Formula (6.2) identifies the omitted terms exactly.
2. Treating conjugated q as an independent outgoing experiment would replace the second kernel incorrectly. Its correct principal kernel is -i H_0^(2)/4; equation (6.2) records the same monodromy subtraction for both phases.
3. Estimating the product by an opposite-phase cancellation on N!=0 drops the first and fourth terms of (6.5). They are precisely the potentially growing terms.
4. Integrating (3.5) using only logarithmic or fractional sheet tightness would require (4.2) or a stronger global substitute; neither follows.
5. Integrating the separate source-action deck pieces would need at least the relevant quadratic N factor to be controlled. The sharp half-plane stress test explains why (2.1) alone stops below one.
6. The starting real oval does not keep N constant on all of S: a branch-cut crossing changes the pointwise principal-band index without changing the actual holomorphic R. No forbidden proper projection is used to suppress such crossings.

The new unconditional author claims, relative to the established actual-surface construction, are the fractional sheet means (2.1)--(2.3), the full all-sheet growth bound (3.5), the exact double-escape identity (6.5), the principal-band exclusion, and the restricted moment (7.1). They are not conditional on unproved arrival regularity. They remain AUTHOR_PROOF_PENDING_FRESH_REVIEW.

The first open arrow for this bounded follow-up is: **the actual two-phase source relations imply a global uniform-integrability bound for at least one undamped original-source test on the arrival measure**. Equations (4.2) and (7.2) display the missing estimates for the two attempted routes; (7.2) is sufficient, not asserted necessary. This note proves neither the original nested uniqueness statement nor the arbitrary-intersection case.

## 9. Reproducibility

Read the exact local dependencies listed in Section 1. Reproduce the series majorants from the displayed entire J and E; retain R in (3.1). Check the right-half-plane inequality before passing any unbounded mean. For comparable escape, expand both normalized source logarithms, derive (6.2) from the full kernels, and multiply (6.4) before applying any absolute-value bound. The exact coefficient polynomial in (6.5) can be checked by ordinary symbolic multiplication. The source PDF, extracted text, actual search requests/returns, reading hashes/ranges, and append-only native memory entry provide the source audit. There is no numerical claim and no physical counterexample construction.

Terminal verdict for the original task: CHECKPOINT.
