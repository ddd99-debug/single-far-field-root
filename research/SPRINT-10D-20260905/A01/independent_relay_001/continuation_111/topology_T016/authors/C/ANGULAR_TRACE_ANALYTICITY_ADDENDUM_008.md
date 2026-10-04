# Complete response columns in one fixed positive angular width

C111 AUTHOR C; local addendum to derivative005 and residual006, both reread in full for this task. This is an author proof, not a nonauthor verdict. No new trial, discovery branch or role is used.

## Statement and exact dependencies

Let h=(t,u,chi) range over a sufficiently small neighborhood of either selected seed phase in the SAME C105 section. Let A(h), B(h) be its recovered, centered materials, and z(h) the true axial barycenter of its UNcentered inner material. On a fixed smaller complex parameter neighborhood and for some fixed angular widths 0<tau<h0, the complete pulled-back responses

    Gamma_j(h)=Tr_B U_A[Q_j,z], j=1,2,
    U_A[q]=q+P_A[-q|A],

are bounded holomorphic maps into Y=A_tau^s for every chosen finite s (in particular s=1/4). Here, in the normalized zonal spherical harmonic basis,

    ||f||_Y^2=sum_(l>=0) exp(2 tau l)(l+1)^(2s)|f_l|^2.

One fixed tau works for all parameter derivatives on a smaller parameter polydisk. For suitable finite B_s and polyradius r,

    ||partial_h^alpha Gamma_j||_Y <= B_s alpha! r^(-alpha).       (A1)

The claim includes the two physical poles and all angular degrees. It uses positive A–B clearance and the complete outgoing solver, not an upgrade of H1 parameter analyticity to spatial analyticity.

Dependencies at their actual used scope: C105_PROOF.md, Part I (seed, meridian chart and norms), Parts III–IV (common complex domain of the old section), Part V Lemma5 (radial recovery and true center); C095_analytic_foundations.tex, an:cfie (the full combined-field inverse, whose proof is given at lines75–145); and corrected CENTER_FRAME_MATH_REPAIR_007.md for the centered differential convention. All are frozen in inputs/c111/C110/topology_T015/review_packet002. The new determinant certificate is needed only for the final parameter-inverse consequence below, not for this lemma.

## Exact sources, positions and charts

Retain k=1, v=1/10, zeta=u+i v, and

    T*=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+T*), b=a+2pi,
    H_l=j_l+i y_l, E_l=H_l(b)/H_l(a),
    gamma=-a^-2, alpha=-(ab)^-1,
    Delta_j=j_j(b)-E_j j_j(a).

Writing J_l(x)=j_l(|x|)P_l(x3/|x|) for its ENTIRE solid-mode series, the exact old inputs are

    q0=e^(i chi)[-i H0(a)J0-i zeta H3(a)J3],
    Q_j=e^(i chi)gamma zeta J_j/(alpha v Delta_j),
    Q_j,z(x)=exp(-i z) Q_j(x+z e3).

Delta_1 and Delta_2 are nonzero by the original exact radial identities (their phi numerators are (b-a)/(a^2 b^2) and 3(b-a)(3+ab)/(a^3 b^3)). Thus all these inputs and their parameter derivatives are uniformly bounded on the fixed larger complex input compact. Their expansion center is EXACTLY -z e3 after centering; the inputs have no singularity there. The seed outgoing modes H0,H3, when that separate generating expression is used, have their center -z e3 strictly inside A by the retained inner-radius margin. The layer representation below introduces no replacement point source: its density is supported on the actual complete A boundary.

The uncentered meridian chart is precisely

    Z_r=[Phi(r exp(i theta))+Phi(r exp(-i theta))]/2,
    M_r=[Phi(r exp(i theta))-Phi(r exp(-i theta))]/(2 i r sin theta),
    Xhat_r(omega)=(r M_r omega1,r M_r omega2,Z_r), omega3=cos theta.

The centered outer chart is X_B=Xhat_1-z e3, and the centered inner surface is Xhat_Q-z e3, converted by the old analytic radial diffeomorphism to X_A(omega)=rho_A(omega3)omega. This chart change is a parametrization only. z is recovered from the exact uncentered volume moment, not an independent control. The quotient defining M_r is removable at theta=0,pi: the numerator is odd in the local theta coordinate, and its quotient by sin theta is even and analytic. Z_r is even there. Hence these formulas define analytic functions of mu=cos theta on neighborhoods of BOTH endpoints and analytic embeddings on the complex sphere near S2. Their retained widths, C2 bounds, and parameter neighborhoods are uniform after one fixed shrinking.

## Proof by the separated complete kernel

1. On real parameters the old nested geometries have a uniform positive Euclidean gap Delta, positive radii and bounded diameter. The same is true throughout a smaller closed real parameter box. The radial inner graphs remain in the C2 neighborhood of the sphere a used in an:cfie. Put

    N_A=rho_A^2 omega-rho_A grad_S rho_A,
    J_A=sqrt(N_A dot N_A),
    T_A=1/2 I+K_A-i S_A,
    phi_j=-T_A^-1 (Q_j,z composed with X_A).

N_A includes the actual surface measure: N_A=J_A nu_A. Dot products and square roots are their holomorphic continuations, with the positive real branches. The old full inverse gives holomorphic phi_j in L2(S2) with uniform norm bounds. To recall the complete justification, at the sphere the exact trace eigenvalues are i a^2 H_l(a)[j_l'(a)-i j_l(a)], all nonzero and tending to 1/2. For a nearby complex radial graph the proof bounds the kernel difference by C epsilon/|omega-omega'|, whose two integral suprema are bounded; therefore ||T_A-T_a||<=C epsilon. A full operator Neumann series yields the uniform inverse. This is not a finite harmonic inverse.

2. For a real exterior point x the exact scattered field is

    w_j(x)=integral_S2 [N_A(omega) dot grad_y G+(x,y)
                       -i J_A(omega) G+(x,y)] phi_j(omega) dOmega,
    y=X_A(omega),
    G+(x,y)=exp(i sqrt((x-y) dot (x-y))) /
             [4 pi sqrt((x-y) dot (x-y))].                    (A2)

The combined-field jump gives inner trace -Q_j,z; the entire bounded source surface gives radiation. Whole exterior uniqueness identifies (A2) with P_A[-Q_j,z|A], hence also with the old full variational/outgoing-DtN solve. Only w_j is outgoing. Evaluating at B is always in A's actual fluid.

3. The positive gap supplies a COMMON nonsingular complex kernel neighborhood. Let D bound the real distances |X_B-X_A|. If complex parameter and outer angular displacements change their difference by at most epsilon, then

    |(X_B-X_A)^2-(X_B_real-X_A_real)^2|
                  <=2D epsilon+epsilon^2.

Choose epsilon with this upper bound <Delta^2/2. Uniform continuity of the recovered analytic charts supplies a fixed positive complex angular tube and a fixed smaller parameter neighborhood attaining it. The squared distance then has real part >Delta^2/2; a single principal square-root branch works everywhere. The kernel in (A2), its y derivative, and every chosen finite spatial derivative are uniformly bounded and holomorphic there. Integration against the uniformly bounded L2 density is a bounded operator into the supremum norm on a slightly smaller complex tube (Cauchy–Schwarz on the finite reference sphere). The kernels, density and exact source are jointly holomorphic in the parameters, so Gamma_j=Q_j,z(X_B)+w_j(X_B) is a bounded holomorphic function there. Actual normals and actual area have remained inside N_A,J_A; no seed density is substituted.

4. There is no polar hole in that tube. Compose with omega(theta)=(sin theta,0,cos theta). For a fixed small h0>0 the whole strip |Im theta|<=h0 lies in the tube. The response is 2pi-periodic and even: rotation by pi around e3 takes omega(theta) to omega(-theta), and axial covariance of the exact source, boundary and uniquely solved density makes their traces equal. These identities extend to complex parameters and theta. Equivalently its Laurent function of w=exp(i theta) is invariant under w->1/w. It therefore descends to a holomorphic function of mu=(w+w^-1)/2 on a Bernstein ellipse, including mu=+1,-1: near either pole its even analytic expansion in theta (or theta-pi) is a convergent expansion in mu-1 (or mu+1). Shrink h0 once to take a closed ellipse with a bound B. This proves the required polar regularity directly, without dividing a physical normal by sin theta.

5. To pass from this bound to the claimed COMPLETE coefficient norm, the bounded Laurent/Chebyshev expansion gives a degree-(l-1) polynomial p_(l-1) with sup_[-1,1]|Gamma_j-p_(l-1)|<=C B exp(-h0 l). Orthogonality of the normalized spherical harmonic Y_l0 to that polynomial and Cauchy–Schwarz imply

    |(Gamma_j)_l|<=sqrt(4pi) C B exp(-h0 l).

Consequently the full defining sum for A_tau^s converges uniformly for every tau<h0 and chosen finite s. The same estimate for differences is a bounded linear embedding of the holomorphic ellipse space into A_tau^s. Banach-valued Cauchy formulas on a smaller parameter polydisk prove (A1) at this SAME tau, including the first and second derivatives needed for the full residual product remainder. No endpoint-width conormal assertion, finite cutoff or l2 seed dual is used. This completes the lemma.

## Parameter/source derivatives and use in residual006

At fixed centered spatial x the true differential is

    dot Q_j,z=(dot u/zeta+i dot chi)Q_j,z
                         +dot z (partial_3-i)Q_j,z.          (A3)

For its inner composed datum f_j, dot f_j=dot Q_j,z(X_A)+grad Q_j,z(X_A) dot X_A. Differentiating the ACTUAL inverse gives

    dot phi_j=-T_A^-1 (dot T_A phi_j+dot f_j).

Differentiating (A2) includes dot X_A, dot X_B, dot N_A, dot J_A and dot phi_j. Thus (A1) bounds the whole parameter derivative, not merely its incident part. Source translation appears ONCE in (A3); chart translation remains in the actual embedding derivative. The true moment differential is V_A^-1 integral_(uncentered A) (y3-z) h dS, or V_A^-1 integral_(centered A) x3 h dS in the corrected convention. Higher mixed derivatives follow by the same holomorphic maps. The area and polar factors are retained throughout.

At t=0 the exact seed columns are Gamma_j=e^(i chi)gamma zeta P_j/(alpha v). Their two real coefficients have a strictly positive minimum norm in this Y. The lemma makes their perturbation continuous in the SAME Y, furnishing residual006's m_Q,M_Q and finite first/second derivative bounds for -t Gamma d. This fills the precise positive-width justification; it gives no inverse for arbitrary physical residuals.

For the final finite-dimensional cost convention use Euclidean vectors and induced operator norm, with the SAFE bound M=0.1 for the seed inverse. Indeed derivative005 gives ||J_*^-1||_infinity<1/50; in dimension two ||J_*^-1||_2<=sqrt(2)||J_*^-1||_infinity<0.1, for both phase charts. Shrink the actual parameter box until ||D_lambda d-J_*||_2<=1/(2M)=5. Then ||D_lambda d^-1||_2<=2M=0.2, and the old-section finite correction satisfies

    |delta lambda|_2 <=0.2 |d|_2
                     <=(0.2/m_Q) ||R_phys||_Y/t.

The geometry cost retains its extra factor t; the source and complete field costs do not. In residual006's wording, p is the coefficient-one reference plane and its actual auxiliary contribution is t p. The incidence remains (1-t)q_z+t p for t<1. No original-plane endpoint is asserted.

## Scope, first open arrow and reproduction

The proof is local on the actual old section and requires one existential fixed shrinking of its already positive geometry, input, angular and parameter margins. It supplies no numerical angular width or parameter radius and no enlarged protected region. The first open mathematical arrow remains a protected zero-control region beyond OLD SECTION with paid complete costs. Required nonauthor and exact-object gates are lead-owned and are not replaced by this author lemma.

Reproduce by the frozen CFIE eigenvalue/kernel perturbation proof, the actual C105 chart/common-domain recovery, the distance inequality in step3 and the complete coefficient estimate in step5. No additional experiment is required.

Terminal verdict: CHECKPOINT.
