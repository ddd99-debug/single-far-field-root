# C111 author B: actual quadratic pairing and its unresolved transverse value

AUTHOR_RESEARCH / HISTORY_AWARE / RETHLAS_ONLY. Requested gpt-6-astra/ultra; actual backend UNKNOWN. This is a bounded author sidecar, not a review, independent acceptance or a second lead. It uses the complete corrected C110 object. All ranks below are explicitly conditional unless stated otherwise. No M1/M2/M3 or original-plane endpoint is asserted.

## 1. Exact object and dependencies

Use C110 B003's exact a,b,gamma,alpha,beta,v=1/10,u in [2/25,9/100], zeta=u+iv, the unnormalized Legendre basis, the full P3 multiplication matrix M and full outgoing E_l=H_l(b)/H_l(a). To distinguish two betas, this note sometimes writes beta_s for the seed constant beta=-1/(b²E3), and beta_* for the projected quadratic derivative.

    a0=gamma(1+zeta P3), b0=alpha+beta_s zeta P3,
    T=Dstar^-1 P_high A, L=P12 A,
    lambda(r)=P12 r-L T^-1 Dstar^-1 P_high r.

Thus lambda(Aw)=0 for EVERY admissible real w, lambda(Pj)=e_j for j=1,2, and lambda(P0)=0. The extension to complex r is complex-linear, using the same real coefficients. All high rows, backward coupling and original full plane mismatch f are retained. Define the real-linear whole-boundary core

    K(Y)=-(1/gamma) Im lambda(b0# Y).

For real wall speeds h,k,

    L0(h,k)=-E(a0 h)+b0 k,
    K(L0(h,k))=0, K(exp(-i chi)f)=C(u)e,
    e=(cos chi,sin chi), J e=(-sin chi,cos chi).

Here C=L T^-1 V-R is the actual seed core. This is not the raw source matrix R. The formula for K follows directly from A w=gamma^-1 Im[b0# E(a0 w)].

Dependencies actually used: complete C095 infinite_inverse.tex (seed, all-degree resonances, full ell-infinity inverse, full forcing tail and entire velocities), certificate.tex and its literal CERT.json; the C105 common-domain parameter analyticity and physical recovery/core formulas; C110 B003–006 and C003–004; and CENTER_FRAME_MATH_REPAIR_007. These are mathematical formulas/proofs, not verdict premises. Precise read scope and hashes are recorded separately.

## 2. Full physical coefficient before any simplification

Suppose (u,chi) is an actual compatible seed: C(u)e=0. This assumption does not imply rank one. The unique full high solve gives real h, and the true outer speed is

    k=-[exp(-i chi)f-E(a0 h)]/b0.

This quotient is real on the real sphere and entire in angle by the exact compatibility and coprime b0,b0# cancellation proved in C095. It is not a division justified for an arbitrary approximate h. Let V=exp(-i chi)W_p, where W_p is the actual plane response with the actual differentiated inner trace. Its two complete radial derivatives are

    Vr(a)=s_A-T_A(a0 h), Vr(b)=s_B-T_B(a0 h),
    (T_A)_l=H_l'(a)/H_l(a), (T_B)_l=H_l'(b)/H_l(a),
    (s_A)_l=exp(-i chi)(2l+1)i^l[-i/(a²H_l(a))],
    (s_B)_l=exp(-i chi)(2l+1)i^l[j_l'(b)-T_B,l j_l(a)].

C110 C004's same-section amplitude cancellation is used at this compatible tangent, not as removal of q0 from the nonlinear incidence. The complete remaining second-wall source is

    Rtilde=2k Vr(b)-(2/b)b0 k²
             -E[2h Vr(a)-(2/a)a0 h²].

For a real row n, its actual projected derivative is

    beta_*=n.d_t=-(1/(2gamma)) Im lambda_n(b0# Rtilde).       (2.1)

The actual incidence remains (1-t)q_z+t p. There is one first field, two actual Cauchy datasets, and the full outgoing response.

## 3. Exact full-cokernel curvature cancellation

The two curvature terms in (2.1) vanish separately AFTER the full cokernel is applied:

    Im lambda_n(b0# b0 k²)=0,
    Im lambda_n(b0# E(a0 h²))=gamma lambda_n(A(h²))=0.        (3.1)

Proof: k² is real and b0#b0 is real on the real sphere, so its coefficients and its pairing with the real lambda_n are real. For the second equality use the definition of A and lambda A=0. The entire velocity theorem ensures h² is an admissible input to the full operator; this is not a formal application on an uncontrolled sequence. Hence

    beta_*=-(1/gamma) Im lambda_n(
                    b0#[k Vr(b)-E(h Vr(a))]).               (3.2)

Equivalently, the curvature load equals L0(-(2/a)h²,-(2/b)k²), so it is in the exact real shape range. This equality explains the cancellation without a finite low-row approximation.

The physical quadratic wall equation, source acceleration and barycenter still contain curvature. Equation (3.1) is an evaluated cancellation in its complete two-row projection; it is NOT permission to delete curvature from the physical problem. The raw low projection P12 would not have this cancellation in general. It critically uses the full T^-1 part of lambda. This is a useful reduction, not a nonzero value of beta_* and not M1.

## 4. Exact resonant-source decomposition of the remaining pairing

At the seed, the same actual plane response has the exact radial representation in EVERY degree

    V_l(r)=exp(-i chi)(2l+1)i^(l+1) phi_l(r)/H_l(a)
                    -(a0 h)_l H_l(r)/H_l(a),
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).

Indeed j_l(r)-j_l(a)H_l(r)/H_l(a)=i phi_l(r)/H_l(a), directly by Hankel division. The resonant terms l=0,3 have coefficients

    kappa0=exp(-i chi)i/H0(a),
    kappa3=exp(-i chi)7/H3(a).

Put V°=V-kappa0 phi0-kappa3 phi3 P3 and define beta° by (3.2) with V° and the SAME h,k,n,lambda. This is an algebraic decomposition of the actual coefficient. V° is NOT substituted for the original physical field. Its incident has the degree-0 and degree-3 regular plane components removed, so using it alone would change the original source. Both these components were invisible to the seed mismatch f0=f3=0, but they are visible at second order.

For the following identity require nC=0. This holds for the specified n at a rank-one compatible root. Let

    delta_zeta=kappa3-zeta kappa0, rho=Re delta_zeta, nu=Im delta_zeta.

The EXACT recombination is

    beta_*=beta°+rho n.C_u e+nu n.C_v e.                    (4.1)

C_v is a diagnostic derivative of the SAME complete family at v=1/10; v is not a permitted new physical control.

Proof of (4.1): write the subtracted shell field as kappa0 U0_normalized+delta_zeta phi3 P3. Its derivative-product contribution to (3.2) is

    K_n[kappa0 L0(h,k)+delta_zeta L_u(h,k)],
    L_u(h,k)=beta_s P3 k-E(gamma P3 h).

Since L0(h,k)=-exp(-i chi)f, both real and imaginary multiples of its K_n projection vanish when nC=0. For the other term,

    K(L_u(h,k))=C_u e, K(i L_u(h,k))=C_v e.                (4.2)

To check these identities without presuming a compatible root curve, extend the full high solution h(u,v) locally and use the REAL recovery

    R_zeta F=Re F-(u/v)Im F,
    k(u,v)=-R_zeta[exp(-i chi)f-E(a0h)]/alpha.

It equals the physical k at the compatible base point. The whole residual has K equal to C(u,v)e. Differentiate at its whole-function zero: projection derivatives multiply zero; the h_u,k_u (or h_v,k_v) terms lie in the range of L0 and are annihilated. Only L_u (or iL_u) remains. Local differentiability follows from the full polynomial pencil and its actual bounded inverse; no zero set continuation is assumed. This proves (4.2) and (4.1).

Explicitly the derivative in the frozen-v diagnostic is

    A_v=alpha er M-beta_s M er+2v beta_s M ei M,
    r_v=-gamma^-1 beta_s M Re(exp(-i chi)f),
    h_v=T^-1 Dstar^-1 P_high(r_v-A_v h),
    C_v e=P12(A_v h+A h_v-r_v).                            (4.3)

Dstar is frozen while taking this derivative. Formula (4.3) retains the complete inverse, the full source and both low rows. No value/sign of C_v e has been computed here.

## 5. A signed actual source coefficient, and why it does not certify beta

Use the exact degree-three Hankel polynomial

    S3(a)=1+6i/a-15/a²-15i/a³,
    D(a)=a^6+6a^4+45a²+225>0.

Then

    kappa0=-a exp[-i(chi+a)],
    kappa3/kappa0=-7/S3(a)=r_R+i r_I,
    r_R=7a^4(15-a²)/D(a),
    r_I=-21a³(5-2a²)/D(a)<0.

This is an actual correlation of the original plane's two resonant source components. With theta=chi+a set

    P=u-r_R, Q=v-r_I,
    delta_zeta=a exp(-i theta)(P+iQ),
    rho=a(P cos theta+Q sin theta),
    nu=a(Q cos theta-P sin theta).                         (5.1)

The tiny exact rational calculation using ONLY .7<a<.71 gives, uniformly on the authorized u interval,

    -.03<P<0, Q>1/5.

Its exact rational enclosures and all intermediate formulas are in tiny_exact_checks_001.js and TINY_EXACT_OUTPUT_001.json. There is no scattering solve, root location, interval subdivision or floating arithmetic. For example nu>0 whenever cos(theta)>=3/20, but no compatible-root phase in this sector has been certified. Changing chi by pi reverses nu, rho and C_v e together, consistent with the actual phase-even quadratic coefficient.

At a CONDITIONAL rank-one root, set s=C J e !=0 and n=(s2,-s1)/|s|. With F(u,v)=det C(u,v), exact differentiation gives

    n.C_u e=F_u/|s|, n.C_v e=F_v/|s|,
    beta_*=beta°+(rho F_u+nu F_v)/|s|.                     (5.2)

Thus at a multiple root in the allowed u direction,

    beta_*=beta°+nu F_v/|s|.                               (5.3)

This is the concrete unresolved signed combination from this attack. It exposes a real frozen-v contribution missed by removing the original plane's resonant components. The known sign of Q does not give the sign of nu at an unknown root; even a known sign of nu would not determine F_v or exclude cancellation with beta°. Claiming beta_*!=0 from (5.1), or introducing v as a repair control, would be unsupported. This diagnostic is not the requested M1 coefficient result.

## 6. Why polynomial/parity adjoints cannot finish the remaining pairing

For angular reflection P_ref, P_ref M P_ref=-M and P_ref A(u,v)P_ref=A(-u,-v). The exact coefficient

    A_(3,0)=v E0(alpha²-beta_s²)/beta_s < -639559/8000000 <0

already mixes parity. The original outgoing mismatch fails reflection-conjugation symmetry in degree one: (f-conjugate(f(-mu)))_1=6(Im E1)j1(a)<0. These are the preserved M0 countertests, not rank evidence.

There is also an exact obstruction to replacing the full lambda_n by a nonconstant polynomial angular test. In the Legendre bilinear pairing the FORMAL polynomial transpose is

    A^dagger=alpha ei+v(alpha M er-beta_s er M)
              +u(alpha M ei+beta_s ei M)+(u²+v²)beta_s M ei M.

If a polynomial psi has largest degree N>=1, its degree N+6 coefficient in A^dagger psi is exactly

    beta_s(u²+v²) (ei)_(N+3)
           M_(N+6,N+3) M_(N+3,N) psi_N !=0.                (6.1)

All other terms have shift at most three. By the full radial resonance proof, ei_l>0 for l>=4: degrees4–6 have phi_l(b)<0 in the directed finite data; for l>=7 the positive radial energy precludes any later zero of the solution starting with phi_l'(a)<0. The two multiplier coefficients are positive. For psi=P1 and P2, their exact factors are respectively

    (100/429) beta_s(u²+v²) ei4,
    (80/429) beta_s(u²+v²) ei5.

Constants are annihilated because alpha E0=beta_s E3 and ei0=ei3=0. Consequently constants are the ONLY finite polynomial annihilators. A nonzero lambda_n has lambda_n(P0)=0 and nonzero low normalization, so it cannot have finite support. This is a finite algebraic transpose calculation, not an ell2 inverse argument or an identification of the ell-infinity dual with ell2. A finite-supported approximation to the normalized high dual must use its true l1 norm and retain ALL band outputs of psi T.

In particular a raw P1/P2 quadratic test cannot inherit the cancellation (3.1). The full feedback is indispensable even when the final target is one scalar.

## 7. Analytic, center, source and physical cost boundaries

All identities above are evaluated in the uncentered representative of the SAME C105 section. Its exact synchronized transformation leaves c_sec and d invariant. Reconstructing centered physical data uses only repair007:

    ell_c(h)=Vol(A)^-1 integral_(partial A) x3 h dS,
    s=ell_c(h), X_A=h-s tau_A, X_B=k-s tau_B,
    z'=s, f_true=f0+s DI, D=partial3-i.

The uncentered functional uses y3-z. Second moments, both Laurent means, Qdot, normal-graph acceleration and the full mixed source transformation are those of repair007 C4–C8; curvature cancellation in the projected scalar does not change them.

At the actual compatible seed, h,k and both derivative traces have the proved entire angular bounds. Products in (3.2) are thus in every fixed sufficiently small paid analytic output space. Since Dstar has geometric rather than factorial decay, the normalized high sequence of b0#[k Vr(b)-E(h Vr(a))] is bounded. The complete ell-infinity T^-1 and finite low rows therefore define its lambda pairing without assuming a pointwise convergent adjoint function. This verifies that the signed number being sought is well-defined. It does not bound it away from zero.

C105 supplies local analytic remainders and full outgoing/geometry recovery on its OWN common parameter domain, with source, area, poles and strict nesting retained. No explicit nonzero beta_* or simple F_u, no root-specific lower singular-value bound, and no complete transverse residual-to-solution estimate have been established here. Therefore no new quantitative remainder, zero-control inverse cost or protected step can be asserted. Conditional blow-up estimates are not counted as a result.

In particular one cannot transfer the t factor in G=G_seed+t W_G to the source or complete scattered field: their seed terms depend on u,chi. Nor may an unproved scalar core correction absorb the full high/PDE residual. No positive-t branch is identified with S_base and no new branch is selected by this note.

## 8. First open arrow and status

For this second-order sidecar, conditional on an actual rank-one compatible seed being supplied, the first open arrow is a signed, full-tail evaluation of (3.2), equivalently the recombined (5.2), proving its nonzero value when the determinant root is not simple. At present neither beta° nor F_v at such a root has been bounded; the exact coefficient (5.1) cannot replace those missing values. Rank-one existence itself remains a separate unproved prerequisite, not an assumption promoted to a result.

No physical nonexistence, no failure of the original CB/SC target and no actual vanishing of beta_* follows. The failed arrows are the parity/polynomial shortcut and the attempted sign inference from the resonant source alone. Review/proof service: NOT_SUBMITTED. Formalization: NOT_FORMALIZED. Terminal contribution: NO_NEW_TERMINAL_BRIDGE. Terminal verdict: CHECKPOINT.
