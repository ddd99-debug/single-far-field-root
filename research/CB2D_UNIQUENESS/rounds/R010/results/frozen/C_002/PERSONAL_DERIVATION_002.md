# R010 C002 — full annular kernel, original source, and the surviving two-wall residual

Terminal verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. Grade D; author calculation, not independently accepted.

Same problem_id `cb2d/CB2D-R001-20261016`; activation `CB2D-R010-20261019T074408Z-a723e674`; T0=2026-10-19T07:44:08Z; HARD_END=2026-10-19T13:44:08Z. No clock reset. Requested gpt-6-astra/ultra; actual backend weights UNKNOWN. This continues the original C context and uses the supplied fixed files, not a blind context.

## 0. Scope, new input, and historical deduplication

The frozen 001 files are unchanged. The supplied R009 PROOF_INVENTORY is now read in full; its bound SHA256 is `c2583e571df24f265c26ae2dfb53ccf4e7448d8890061bd2b6cff92a24f0d98a`. The supplied SOURCE_PHASE_DEDUP note is read in full. R009 B001 section 3, lines 177–294, is read in full, including its first- and second-order outgoing derivative calculations and full Cauchy propagation debt. Its accompanying WORKING_CALCULATIONS is read in full. The rest of B001 is indexed only. In particular the longitudinal strict phase-flux sign of C001 is an algebraic combination of the old R009 and R001 formulas, not a new I result. This clarification is recorded here without editing 001.

This stage uses a different input: the ENTIRE Dirichlet eigenspace of the actual annulus, its two normal traces, and the full pointwise source identity in the original materials. We calculate the exact finite matrix, its complete nullspace, the plane-wave forcing, the all-channel enclosing-circle source, and the residual left after every projected equation is solved. We do not repeat the conjugation involution, differentiated-wall flux budget, positive resolvent, physical-support indicator or frozen reflection-correction route.

The calculation is analytic and conditional on geometry; no obstacle pair, density, illumination or scattering experiment is optimized or numerically matched. Coefficients introduced below are coordinates of the retained annular kernel, not freely selectable physical loads. A projected layer expression is not called an actual source unless the complete pointwise matching is proved.

## 1. Exact physical branch and full spectral coordinates

Keep the original fixed k>0, d in S^1 and p(x)=exp(ik d·x), with coefficient one. For the strict N2 branch let closure(D_-) be compactly contained in D_+. Both materials obey the original smooth Jordan and connected-exterior assumptions. Set

    A=D_+\closure(D_-),   n_A=-nu_- on Gamma_-,   n_A=nu_+ on Gamma_+.

Under a hypothetical equal-data pair, U=U_-|A is a nonzero Dirichlet eigenfield at k^2, and its material-normal traces are q_- and q_+. Equality with U_+ is used only in the common unbounded exterior G_+. The smooth physical U_- exists across Gamma_+, so the outer normal trace of its annular restriction is genuinely q_+.

Let E_A be the FULL real kernel of -Delta_A^D-k^2. It is finite dimensional by the compact embedding H_0^1(A) into L^2(A), and its elements are smooth up to both smooth boundaries by elliptic regularity. These are standard bounded smooth-domain facts; finite dimensionality is not used to reject a Dirac incident column. Write m=dim E_A and choose a real L^2(A)-orthonormal basis phi_1,...,phi_m. No vector of this kernel is discarded. The case m=0 is already incompatible with a nonzero actual annular field and is not a new exclusion.

Define the real smooth traces

    alpha_l=partial_(nu_-)phi_l on Gamma_-,
    beta_l =partial_(nu_+)phi_l on Gamma_+.

For c in C^m write phi_c=sum_l c_l phi_l, alpha_c=sum_l c_l alpha_l, beta_c=sum_l c_l beta_l. In a physical equal-data pair there is a particular c with U=phi_c and (q_-,q_+)=(alpha_c,beta_c). We retain every complex coefficient, both real phases, and every possible annular or material resonance.

For either wall, S_± is the complete outgoing single-layer operator with Phi=(i/4)H_0^(1) and (Delta+k^2)Phi=-delta. There is no logarithmic truncation or omitted regular source remainder.

## 2. The complete annular source formula

Extend phi_l by zero off A. Its zero trace gives an H^1 compact extension and, with the actual two normal signs,

    (Delta+k^2)tilde(phi_l)=alpha_l delta_(Gamma_-)-beta_l delta_(Gamma_+).

Hence the FULL outgoing representation is

    tilde(phi_l)=S_+ beta_l-S_- alpha_l.                                      (1)

One can obtain (1) either by Green's formula on A, or by subtracting the two sides: the difference is a globally homogeneous outgoing Helmholtz field, and therefore zero. The extension is zero outside A, so it is itself outgoing. No continuation of phi_l through an arbitrary smooth wall was assumed.

Consequences valid for EVERY vector of E_A are

    S_+ beta_l=S_- alpha_l in D_- and in G_+,
    S_+ beta_l=S_- alpha_l on both complete walls,
    S_+ beta_l-S_- alpha_l=phi_l in A.                                       (2)

The equality in G_+ also equates the complete outgoing far fields

    F_l(theta):=-integral_(Gamma_+) exp(-ik theta·y)beta_l(y)ds_y
               =-integral_(Gamma_-) exp(-ik theta·y)alpha_l(y)ds_y.            (3)

These F_l are mathematical source transforms of the actual kernel traces, not measured far fields of auxiliary physical illuminations. Their use does not select a new p.

In the original equal-data pair the additional, much stronger condition is

    f_c:=S_+ beta_c = p throughout D_+.                                     (4)

Then (2) gives S_-alpha_c=p throughout D_- and U=p-S_-alpha_c=phi_c on A. Equation (4) is the full original interior source realization; replacing it just by finitely many pairings is the proposed step we test.

## 3. Compute the matrix from BOTH complete walls

Use bilinear source pairings to define

    H_lm=integral_(Gamma_+) beta_l S_+beta_m ds,
    b_l =integral_(Gamma_+) beta_l p ds.                                     (5)

Since the basis traces are real, the matrix H is complex symmetric. More importantly, ALL four complete wall pairings are exactly the same matrix:

    integral_(Gamma_+) beta_l S_+beta_m
     =integral_(Gamma_+) beta_l S_-alpha_m
     =integral_(Gamma_-) alpha_l S_+beta_m
     =integral_(Gamma_-) alpha_l S_-alpha_m
     =H_lm.                                                                (6)

The first and last replacements follow from (2). For the middle equality apply Green's second identity on A to phi_l and S_+beta_m, which is homogeneous in A and smooth from its interior side up to Gamma_+. Since phi_l vanishes on both walls, the boundary terms are precisely the difference of the displayed outer and inner integrals. The same calculation with the ORIGINAL p gives

    b_l=integral_(Gamma_-) alpha_l p ds=-F_l(-d).                              (7)

Thus writing the two walls as a 2m-by-2m source block does not add independent equations: its four blocks are H, while its two plane-forcing blocks are b. The antisymmetric annular-source directions have not been removed; they are precisely what (1) expresses.

Write H=K+iB, with K and B real symmetric. From Im Phi=J_0/4 and

    J_0(k|x-y|)=(2pi)^(-1)integral_(S^1) exp(ik theta·(x-y))dtheta,

we get the exact positive semidefinite matrix

    B_lm=1/(8pi) integral_(S^1) overline(F_l(theta))F_m(theta)dtheta.           (8)

Because beta_l and beta_m are real, this angular integral is real: changing theta to -theta conjugates the integrand. For arbitrary complex c,

    c* B c=1/(8pi) integral |F_c|^2,   F_c=sum_l c_l F_l.                     (9)

The real part K retains the full -Y_0/4 kernel; it is not assumed positive. The use of B in (8) has not replaced the full matrix H by its imaginary part.

For completeness, in terms of the exact real source operators scriptK_+=Re S_+, scriptB_+=Im S_+, write c=a+i h with real vectors a,h. The full condition (4) consists of

    scriptK_+ beta_a-scriptB_+ beta_h=cos(kd·x),
    scriptB_+ beta_a+scriptK_+ beta_h=sin(kd·x),       all x in D_+.            (10)

Their finite projections are K a-B h=Re b and B a+K h=Im b. Those projections are not the full equations (10).

## 4. Identify, rather than delete, EVERY null direction

Let N=ker B in C^m. Since B is real symmetric, N is the complexification of a real subspace. We claim

    ker H=ker B=N, and K N=0.                                                (11)

If Hc=0, then 0=Im(c*Hc)=c*Bc, so Bc=0. Conversely, if c in N, (9) gives F_c=0. Outgoing uniqueness in the connected G_+ gives S_+beta_c=0 there. By (2), S_-alpha_c is also zero on G_+, an open subset of the CONNECTED original G_-. Interior unique continuation therefore gives

    S_-alpha_c=0 throughout G_-.                                            (12)

The traces in (2) imply S_+beta_c=0 on both Gamma_+ and Gamma_-. Consequently every component of Hc is zero. Taking the real and imaginary parts with a real basis for N gives K N=B N=0, and establishes (11) for complex c as well.

This nullspace has an exact resonance interpretation. For n in N, f_n=S_+beta_n on D_+ is a Dirichlet eigenfunction of the ORIGINAL outer material, is smooth through Gamma_-, vanishes on Gamma_-, and restricts to phi_n in A. Conversely, if w solves

    (Delta+k^2)w=0 in D_+,  w=0 on Gamma_+,  w|Gamma_-=0,

then phi=w|A lies in E_A, its interior Green representation gives S_+partial_(nu_+)w=w in D_+ and zero in G_+, and its coefficient vector lies in N. This is a one-to-one identification: if w|A=0, unique continuation in D_+ gives w=0. A nonzero such w also restricts to a nonzero Dirichlet eigenfunction in D_-; otherwise it would vanish in an open subset of D_+.

Thus N keeps exactly the common material resonances of this form. It can be nonzero. No inverse of H on the full kernel, no nonresonance of D_- or D_+, and no analytic-wall extension of arbitrary phi_l is assumed.

## 5. Execute the proposed source incompatibility test

The proposed first contradiction was: the fixed unit-plane right side might fail the Fredholm compatibility conditions for the full annular source matrix. In exact quantifiers, this would require b not in ran H for the actual annulus (or a proved subclass of actual annuli).

The calculation gives the opposite universal compatibility:

    b is orthogonal to N, hence b is in ran H.                               (13)

Indeed, for every real n in N, equation (7) gives n^T b=-F_n(-d)=0. Complexification gives n*b=0 for all n in N. Both K and B preserve N-perp, H has zero kernel on N-perp, and finite dimensionality now shows that its restriction there is invertible. This is an inverse on a proven complementary block, with N still retained.

Define the explicitly determined vector

    c0=(H|_(N-perp))^(-1)b,    c0 in N-perp.                                 (14)

Every solution of the projected equation Hc=b is

    c=c0+n,  n in N.                                                        (15)

This shows that the first proposed incompatibility step cannot work. It is not a counterexample material pair; (13) is an exact identity for every smooth nested annulus and the same preselected plane whenever these matrices are formed. The input p is used concretely in b_l=-F_l(-d), not just in notation.

### 5.1 Positivity also gives compatibility, not a contradiction

For the coefficient vector in (14), all signed angular source channels satisfy the precise optical equality

    Im F_(c0)(d)=1/(8pi) integral |F_(c0)|^2.                                (16)

To check it, beta_l is real, so F_(c0)(d)=-b*c0. From Hc0=b,

    Im(c0*b)=c0*Bc0,
    Im[-b*c0]=Im(c0*b)=c0*Bc0.

Equation (9) finishes the computation. No physical status is conferred on the projected density by (16). The exact optical theorem can already hold at this finite projection stage, while the full wall residual below remains unpaid. Replacing (16) by a strict inequality of the opposite sign would be a false algebraic step, not new use of the original p.

If b=0, then c0=0 and any projected coefficient is nonradiating; the residual is p on both walls and no original pair follows. This is consistent with the old nonzero-original-far-field condition, not counted here as a new S or I exclusion.

## 6. The pointwise residual and its complete resonant completion

Define the TWO smooth boundary residuals

    r_+=p-S_+beta_(c0) on Gamma_+,
    r_-=p-S_+beta_(c0) on Gamma_-.                                          (17)

The second value is also p-S_-alpha_(c0) by (2). Neither residual is changed by adding n in N, since f_n vanishes on both walls. All the projected equations have already been tested and give only

    integral_(Gamma_+) beta_l r_+ ds=0,
    integral_(Gamma_-) alpha_l r_- ds=0,            l=1,...,m.               (18)

The second identity is not an extra condition: (6)-(7) make it identical to the first.

If only r_+=0 is known, w=p-S_+beta_(c0) may lie anywhere in the FULL original D_+ Dirichlet kernel, including modes with nonzero trace on Gamma_-. Such modes remain visible in r_- and are not discarded with N. Similarly an inner zero trace by itself does not remove the original D_- kernel. The common-kernel description in section 4 is not a nonresonance assumption on either material.

The exact reduction is

    exists c with S_+beta_c=p throughout D_+
          if and only if r_+=0 AND r_-=0 pointwise.                          (19)

Necessity follows from (14)-(15) and the zero traces of f_n. To prove sufficiency without deleting a material resonance, put

    w=p-S_+beta_(c0) in D_+.

If both residuals vanish, w is a homogeneous Helmholtz field in D_+, with zero traces on both original walls. Its restriction to A is a member phi_n of E_A. The interior Dirichlet Green representation of w on D_+ gives

    S_+beta_n=w in D_+,  S_+beta_n=0 in G_+.

Thus n belongs to N by (8)-(9), and c=c0+n satisfies (4). This is an exact resonant completion, not an arbitrary choice of an omitted mode.

It is unique. If f_c=0 throughout D_+, its zero boundary trace and outgoing uniqueness give S_+beta_c=0 on G_+ as well. The normal derivative jump then forces beta_c=0. Since phi_c has both value and normal derivative zero on Gamma_+, boundary zero extension followed by interior unique continuation in A gives phi_c=0 and c=0. Equivalently one may use the same local zero-Cauchy-data argument in a smooth collar. No analyticity of the boundary is needed.

Finally (19) really retains the physical class. If its two residuals vanish, the completed coefficients give

    U_-^test=p-S_-alpha_c in G_-,
    U_+^test=p-S_+beta_c in G_+.

These have the original p, outgoing scattered parts, and zero traces on their respective FULL original walls by (2) and (4). On A the first equals phi_c, and on G_+ they agree by (2). Exterior uniqueness identifies them with the original prescribed-plane solutions for those geometries. This is a proof of equivalence conditional on exact residual vanishing, not a search for such geometries, densities or auxiliary illuminations. In the hypothesized original pair it simply recovers the given U_± and q_±.

The specific missing implication is now visible: (18), even together with (16), has not established either nonvanishing or vanishing of the full residuals (17). Calling their common zero set impossible is the unpaid N2 assertion, not a new I conclusion.

## 7. All outer-circle modes: compute the apparent extra input

Choose the SAME physical circle C_R(o) enclosing closure(D_+), and let d=(cos alpha,sin alpha). For r>R0 containing both walls, the exact angular expansion of the complete kernel is

    Phi(o+r theta(t),y)=(i/4) sum_(n in Z)
       H_n^(1)(kr) J_n(k|y-o|) exp[in(t-arg(y-o))].                          (20)

This formula can be obtained without a circle-obstacle scattering model: take the angular Fourier coefficients of (Delta+k^2)Phi=-delta_y. The radial coefficient is regular J_n below |y-o| and outgoing H_n^(1) above it. Its radial jump is -1/(2pi|y-o|); the Wronskian k(J_n H_n'-J_n'H_n)=2i/(pi|y-o|) fixes the coefficient to i/4. For r>R0 the series converges locally uniformly with its derivatives. The apparent angular expression at y=o has its regular solid-cylindrical-harmonic interpretation. Negative orders are retained.

For example, on a compact r>=R1>R0, the fixed-argument integer-order J/H estimates give a coefficient bound by a constant times (R0/R1)^|n|/(1+|n|); any fixed number of derivatives only adds polynomial factors in |n|. This proves the required convergence before source integration. It is an upper convergence bound, not a physical-support lower indicator.

Define the full source moments

    M_(n,l)^+=integral_(Gamma_+) J_n(k|y-o|)exp[-in arg(y-o)]beta_l ds,
    M_(n,l)^-=integral_(Gamma_-) J_n(k|y-o|)exp[-in arg(y-o)]alpha_l ds.

By (1), their exterior outgoing series agree, hence M_(n,l)^+=M_(n,l)^- for EVERY n. Denote this common number by M_(n,l), and set M_n(c)=sum_l c_l M_(n,l). There is no finite-mode truncation.

For the exact layer expression X_c=p-S_-alpha_c on G_-, the n-th circle coefficient is

    [X_c]_n(r)=a_n J_n(kr)-(i/4)M_n(c)H_n^(1)(kr),
    a_n=exp(ikd·o)i^n exp(-in alpha).                                       (21)

These a_n have modulus one. They are the coefficients of the ORIGINAL incident plane, not of a freely selected incoming amplitude. For real kR>0 all H_n^(1)(kR) are nonzero by the J/Y Wronskian.

More precisely J_n=(H_n^(1)+H_n^(2))/2, so the complete incoming/outgoing Hankel coefficients in (21) are

    [X_c]_n=(a_n/2)H_n^(2)+(a_n/2-i M_n(c)/4)H_n^(1).                       (21a)

The incoming Hankel coefficient is a_n/2, of modulus 1/2; a_n is the regular J_n coefficient. No factor of two or signed angular order is suppressed. Now subtract the complete outgoing DtN channel

    Lambda_out,n=k H_n^(1)'(kR)/H_n^(1)(kR).

The entire outgoing M_n term cancels, yielding the exact nonzero source

    [(partial_r-Lambda_out)X_c]_n
          =-2i a_n/[pi R H_n^(1)(kR)],          every n in Z.                (22)

Thus ALL the nonzero fixed circle-source modes hold identically for every coefficient vector c in this representation. They do not add new equations to Hc=b. This is not a dimensional impossibility of a Dirac column: the incoming Hankel coefficients a_n/2 are supplied explicitly by the retained p, while each kernel vector contributes an infinite outgoing coefficient sequence M_(n,l).

The exact domain-matching debt must not be hidden. In A,

    X_c=phi_c+w_c,       w_c=p-S_+beta_c in D_+.                              (23)

For the projected coefficients c=c0+n, the outer wall value of X_c is r_+. For every c its normal derivative there is beta_c+partial_(nu_+)w_c. Even if r_+=0, w_c may be a nonzero original D_+ Dirichlet eigenfunction. One may not identify X_c with the annular Cauchy continuation of phi_c until this defect is paid. The completion in section 6 pays it exactly when BOTH residuals vanish. Adding a vector n in N leaves S_-alpha_n zero in G_- by (12), so it leaves X_c and all circle modes unchanged while correcting the annular eigenfield by phi_n. This is why dropping N would conceal the actual matching mechanism.

The all-channel source condition is therefore retained in its proper location, and the full Cauchy matching condition is retained separately. Smooth q controls the outgoing layer coefficients; it does not turn the explicit regular incident coefficients a_n, or incoming Hankel coefficients a_n/2, into a smooth angular density.

### 7.1 Execute the full interior coefficient test as well

To avoid replacing (10) merely by a surface projection, choose a point a strictly INSIDE the original D_-. This is a mathematical expansion center, not a moved obstacle, a changed incident wave, or a change of the enclosing-circle center o. Let delta be smaller than dist(a,Gamma_-). For x=a+r theta(t), 0<=r<delta, the other radial ordering of the SAME full kernel gives

    f_c(x)=sum_(n in Z) T_n^a(c) J_n(kr)exp(int),
    T_(n,l)^a=(i/4) integral_(Gamma_+)
            H_n^(1)(k|y-a|)exp[-in arg(y-a)]beta_l(y)ds_y,
    T_n^a(c)=sum_l c_l T_(n,l)^a.                                           (24)

Equation (2) makes the same coefficient integral over Gamma_- with alpha_l equal to T_(n,l)^a. The equality holds for every signed order, and the full H_n, including its Y_n real-kernel content, is kept. Convergence on a smaller closed ball follows by the same geometric radial-ratio estimate as for (20).

The ORIGINAL plane in these coordinates has coefficients

    A_n^a=exp(ikd·a)i^n exp(-in alpha),      |A_n^a|=1.

Consequently the complete pointwise source condition is EXACTLY

    T_n^a(c)=A_n^a for ALL n in Z.                                          (25)

There is no division by J_n at a radius that could be its zero: the coefficients are compared as functions of r on an interval. J_n is not identically zero. Conversely equality of all coefficients gives f_c=p in a ball, and unique continuation in the connected D_+ gives (4) on its entirety. Thus (25) is a representation with its actual domain paid, not an assertion of global Herglotz regularity of f_c.

Substitute the already forced coefficient decomposition c=c0+n. The remaining full equations are

    T_ell^a(eta)=D_ell:=A_ell^a-T_ell^a(c0),    all ell in Z, eta in N.         (26)

No dimension argument decides whether the entire sequence D lies in this particular image.

We can make the resonant completion fully explicit. Let eta_1,...,eta_r be a real basis of N intersect R^m; these real vectors also form a complex basis of N. The map eta -> (T_ell^a(eta))_(ell in Z) is injective: a zero sequence implies f_eta=0 near a, then throughout D_+, and the jump/Cauchy argument of section 6 gives eta=0. Therefore there exist r signed orders ell_1,...,ell_r whose coefficient matrix

    C_st=T_(ell_s)^a(eta_t),       1<=s,t<=r,

is invertible. Choose any such fixed pivot set, and put

    z=C^(-1)(D_(ell_1),...,D_(ell_r))^T,
    epsilon_ell=D_ell-sum_(t=1)^r z_t T_ell^a(eta_t),    ell in Z.            (27)

For r=0 the sum is empty. The finite inverse in (27) retains all r resonance directions and uses original-plane coefficients, not free matching data. It determines the ONLY possible completion. It does not assert that the remaining epsilon_ell vanish. Conditions (4), (19), and 'epsilon_ell=0 for every signed order' are equivalent. This exhibits the exact residual after the suggested combination of interior values, full kernel and all circle modes, with no missing null modes.

The first attempted coefficient contradiction would have to prove that at least one explicitly defined epsilon_ell in (27) is nonzero for every original nested geometry. We have not proved this. Replacing the infinite test by the r pivot equations, asserting a lower growth bound on T_ell, or assuming a smooth whole-space incident density would introduce an unsupported step. The finite-dimensional construction alone does not exclude the given modulus-one plane sequence. Equations (24)-(27) are therefore reported as an exact equivalent residual, not as new I evidence.

## 8. Non-dominant challenge: quantified arrows and exact outcomes

1. Proposed projected exclusion: for every actual strict N2 annulus, b is outside ran H. Equations (11)-(14) show b is IN ran H for every nested geometry to which the construction applies, without assuming an equal-data pair. The proposed incompatibility is defeated by exact compatibility, not by a physical counterexample or an arbitrary matrix toy.
2. Proposed positivity closure: the positive radiation matrix B forces a contradiction when Hc=b. Equation (16) explicitly computes the compatible optical equality. B is semidefinite on the complete kernel and positive only on N-perp. No stronger positivity of K, interior derivative energy or source real part has been inserted.
3. Proposed all-mode dimensional closure: infinitely many nonzero fixed b_n[p] cannot come from a finite annular kernel. Equations (21)-(23) show where the original incoming plane sits and where Cauchy matching is still missing. A finite set of smooth source traces can have infinite outgoing Fourier sequences; the fixed plane term is present independently. No plane-Dirac impossibility is inferred from dimension or smoothness.
4. Actual remaining exclusion, with its full quantifiers: for every original legal strictly nested pair and the already fixed k,d, the construction (5)-(17) must have at least one of r_+,r_- nonzero. This has NOT been proved or disproved. It is equivalent to excluding the original nested same-data pair by (19), so giving it a residual name is not progress or a new I theorem.

No explicit same-data physical counterexample has been found or sought. No analytic-wall, convexity, nonresonance, simple-spectrum, extra illumination, stream-constant or hidden-field-equality premise is added. The strict nested setting has no hidden common-fluid component; nothing here removes such components from X2. No unseen A/B draft is audited.

## 9. Status, first open arrow, and reproduction

T=0, S=0, I=0. D consists of the exact four-block collapse, the complete nullspace identification and compatible projected forcing, the computed optical equality, the two pointwise residuals with unique resonant completion, and the all-circle-channel calculation locating the Cauchy defect. These are a worked representation and a failure diagnosis; they are not claimed to be historically new general inverse-scattering results.

Stage decision: close the proposed Fredholm/right-side incompatibility attempt at the exact compatibility (13), and retain (17), (24)-(27) for coordinator synthesis. Merely adding more instances of the same kernel pairing or more copies of the enclosing-circle source equations cannot change their computed dependence. No sign estimate or nonzero coefficient witness for the complete residual has been obtained. This decision does not declare all direct N2 methods impossible, and does not reopen reflection correction as the default route.

M remains OPEN and untouched; general N2 remains OPEN; full X2 remains OPEN; the original CB2D target remains OPEN. There is no whole-problem blueprint and no verification-service call. This is an author stage handoff, not the end of R010 or a Goal-pause receipt.

The single first open arrow is:

**For every original strictly nested geometry and the fixed unit plane, show that the two exact full-wall residuals (17) cannot both vanish, retaining the common material-resonance completion in (19).**

Reproduce by checking the signed extension (1), the complete-wall Green identity (6), the radiation factor 1/(8pi), the two directions of (11), the original-plane annihilation of N in (13), the exact optical calculation (16), both directions and uniqueness in (19), and the Bessel/Hankel coefficient and defect in (20)-(23). This uses elementary Green/layer identities, outgoing uniqueness and interior unique continuation, plus the bounded smooth-domain spectral/regularity foundations stated in section 1. No new external paper theorem is imported. The Bessel normalization and all-order Wronskian are the same elementary conventions already read in R001 starting identities and R009 C001, not a new external retrieval.

All working records are visible 002 files in results/R010_C. Prior denied memory/search actions and missing receipts are unchanged. No nested model/agent, verifier, Git, Goal, service, permission or shared-configuration operation is used. Self-checks of this derivation do not constitute independent review.
