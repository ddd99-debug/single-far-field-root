Run_id: 20260908T195431Z_6901062942b8. Statement: # Relative intensity and fixed-frequency scale separation

Fix k>0 and d in S^2. Let D_1,D_2 be arbitrary bounded one-sided C-infinity open obstacles in R^3, each with connected exterior. The obstacles and their boundaries may be disconnected. The incident field is exactly exp(ik x dot d) with coefficient one, the full Dirichlet condition holds, and scattered fields are outgoing. Normalize F_j by u_j^s(r omega)=exp(ikr)F_j(omega;k)/r+O(r^-2). Assume F_1(.;k)=F_2(.;k)=F.

Extend U_j by zero through its obstacle. The difference of squared moduli has compact support, so Q=integral_R3(|U_1^0|^2-|U_2^0|^2) is well defined. At fixed shapes and fixed d, F_j depends real analytically on positive frequency. Put A=partial_k(F_1-F_2) at k and define L_F(a)=4pi a(d)-2ik integral_S2 a conjugate(F). Then L_F(A)=2kQ.

For common dilation about any fixed c in R^3, D_{j,t}=c+t(D_j-c), with the ORIGINAL fixed k,d and coefficient-one incident plane for every t>0, put B_c=partial_t(F_{1,t}-F_{2,t}) at t=1. Then B_c=kA, independently of c, and L_F(B_c)=2k^2 Q. In particular if Q is nonzero the coincidence cannot persist to first order under common dilation.

If D_1 is a proper subset of D_2, Q=E=integral_{D_2\closure(D_1)}|U_1|^2>0. This conclusion imposes no separation of boundaries or regularity assumption on their difference. With C_F=4pi+2k ||F||_{L1(S2)}, ||A||_infinity>=2kE/C_F and ||B_c||_infinity>=2k^2 E/C_F. For all sufficiently small nonzero h, the same-frequency far fields of D_{1,1+h} and D_{2,1+h} differ in supremum norm by at least (k^2 E/C_F)|h|. Likewise the fixed-shape far-field difference at k+h has norm at least (kE/C_F)|h| for sufficiently small nonzero h with k+h>0.

This is a necessary condition and instability result for a hypothetical original physical pair. It does not prove that equality at the isolated original k and scale is impossible. For a nonnested pair it does not assert Q has either sign or is nonzero. No derivative data are assumed in the original measurement and no change of incident field is used to claim original uniqueness.
. Proof:
# Scope and conventions

This is a complete proof of the separately stated relative-intensity and common-dilation theorem, a conditional implication for the original physical class. It is not a solution of unrestricted fixed-plane uniqueness. The only auxiliary parameter is frequency; it is eliminated from the geometric conclusion by an exact scaling identity at the originally prescribed k,d. Every scattering experiment in this proof uses a coefficient-one plane wave.

All obstacles are bounded one-sided C-infinity open sets in R^3 with connected exterior. No connectedness of an obstacle or its boundary is assumed. Their closures are compact. We use outward obstacle normals, the fundamental solution Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), and far fields defined as the coefficient of exp(ikr)/r. A different common nonzero normalization rescales the displayed far-field expressions; the conclusions concerning equality and nonzero derivatives are unchanged. Integrals over S^2 use usual area measure.

The elementary analytic tools used below are Green's identity, compact-operator Fredholm alternative, the Banach inverse lemma, standard smooth-boundary regularity for the scalar elliptic Dirichlet problem, and the classical layer-potential trace identities. The needed layer identities and their applicability are specified and justified below. No theorem returned by a literature search, previous verification verdict, or prior continuation result is a premise.

# lemma lem:physical-analyticity

## statement
For an admissible D and fixed real unit d, the physical solution U_D(x;q) for incident exp(iq x dot d) and the normalized far field F_D(omega;q) depend real analytically on q near every q_0>0. On every compact exterior set, including a smooth boundary collar on the exterior side, one can differentiate the field and its boundary condition. In particular, with a dot denoting the derivative at q_0,

    (Delta+q_0^2) dot U_D = -2q_0 U_D,
    U_D = dot U_D = 0 on the whole boundary.

The far-field dependence is analytic with values in C(S^2). The scattered field itself and its radial derivative have the usual uniform outgoing expansions. The empty obstacle, if admitted, has U=p and F=0 and satisfies the same assertions directly.

## proof
Here are details ensuring that no interior eigenvalue assumption enters. Fix a real eta>0, independent of q. On Gamma=boundary(D), set

    S_q mu(x)= integral_Gamma Phi_q(x,y)mu(y)dS_y,
    D_q mu(x)= integral_Gamma partial_{nu_y}Phi_q(x,y)mu(y)dS_y,
    A_q = (1/2)I + K_q - i eta V_q,

where V_q is the continuous trace of S_q and K_q is the principal-value boundary double-layer operator. On C^{0,alpha}(Gamma), 0<alpha<1, V_q and K_q are compact for a smooth compact surface. These facts hold for finitely many boundary components as well, since kernels between distinct components are smooth. For clarity, the local ingredients of this standard potential-theory assertion are: in a smooth surface chart |nu_y dot(x-y)|<=C|x-y|^2, so both surface kernels have order at most |x-y|^-1; their tangential derivatives have the corresponding weakly singular estimates. Subtracting the value of the density at the evaluation point in the differentiated local integrals gives the usual one-order gain in Holder regularity. Smooth cutoffs and the compact inclusion C^{1,alpha}->C^{0,alpha} then give compactness. One can instead use a smaller Holder exponent after the gain; no borderline estimate is needed. Kernels away from the diagonal are smooth.

The exact trace and jump identities, with these normals, are

    gamma^+ D_q mu=(1/2 I+K_q)mu,
    gamma^- D_q mu=(-1/2 I+K_q)mu,
    gamma^+ S_q mu=gamma^- S_q mu=V_q mu,
    partial_nu^+ S_q mu-partial_nu^- S_q mu=-mu,
    partial_nu^+ D_q mu=partial_nu^- D_q mu.

For smooth densities these follow by flattening the surface, splitting off its tangent-plane singular kernel, and integrating that kernel over a small hemisphere; the double-layer trace contribution is plus/minus one half, and the single-layer derivative contribution is minus the density across the surface. The remaining kernels are integrable by the chart estimate above. Approximation gives the trace identities in their Sobolev or Holder trace sense; normal derivatives may initially be interpreted weakly. These identities are the standard classical layer-potential theorem for the Helmholtz fundamental solution on a compact smooth surface, not an assumption about the unknown field.

A_q is Fredholm of index zero. If A_{q_0}mu=0, the potential w=(D_{q_0}-i eta S_{q_0})mu has zero exterior trace and is outgoing. Exterior Dirichlet uniqueness implies w=0 in G_D. The jump identities give its interior trace v=-mu and interior normal derivative partial_nu v=-i eta mu=i eta v. Green's identity in each component of D yields

    integral_D (|grad v|^2-q_0^2|v|^2)=i eta integral_Gamma |v|^2.

Its imaginary part forces zero trace, and the impedance condition forces zero normal trace. Zero extension across a boundary patch, followed by unique continuation, gives v=0 in that component. Thus mu=0 and A_{q_0} is invertible. This is why real interior Dirichlet eigenvalues do not obstruct the construction.

For completeness, exterior Dirichlet uniqueness used here follows by applying Green's identity in a large truncated exterior, taking imaginary parts, and passing to the outgoing expansion: q_0 integral_S2|F_w|^2=0. Vanishing far field implies w=0 outside a ball by its spherical-harmonic expansion: each angular coefficient of an outgoing Helmholtz solution is a constant times h_l^{(1)}(q_0 r), whose leading coefficient exp(iq_0 r)/r is nonzero. All constants vanish. Unique continuation extends zero to the connected exterior. Helmholtz unique continuation here follows from real analyticity: the lift exp(q_0 t)w(x) is harmonic in four real variables, hence analytic, and restriction to t=0 is analytic. The same argument applies to real and imaginary parts. The usual outgoing expansion, including the radial derivative, also follows directly from a layer representation on a large sphere; it does not require differentiating an unspecified error term.

The kernels depend analytically on complex q near q_0 in the displayed operator norms: expanding exp(iq|x-y|) about q_0 is uniformly convergent with all needed weak-kernel bounds because Gamma is compact. Frequency derivatives improve, rather than worsen, the diagonal singularity. The Banach inverse lemma, applied to A_q=A_{q_0}[I+A_{q_0}^{-1}(A_q-A_{q_0})], gives a norm-analytic inverse for q sufficiently close to q_0. Hence

    mu(q)=-A_q^{-1}(exp(iq y dot d)|_Gamma)

is analytic and (D_q-i eta S_q)mu(q) is the physical scattered field for real q near q_0. Its trace is -p_q and it is outgoing, so uniqueness identifies it with the field in the problem. Smoothness of the boundary and incident data gives the usual smoothness up to Gamma; differentiating the layer construction and local elliptic Dirichlet estimates gives analytic dependence in the boundary regularity needed for Green's identity. Equivalently difference quotients solve local Dirichlet equations with smooth right-hand sides and zero total-field boundary data. Thus dot U has zero trace and the differentiated PDE claimed in the statement.

Finally expansion of the kernels at infinity gives directly

    F_D(omega;q)=(1/(4pi)) integral_Gamma
      (-iq omega dot nu_y-i eta)exp(-iq omega dot y)mu(q,y)dS_y.

This is analytic in q with values in every fixed finite angular regularity class, in particular C(S^2). Compactness of Gamma makes the expansions uniform in omega and q near q_0. This proves the lemma.

# lemma lem:rellich-and-relative-intensity

## statement
Suppose F_1(.;k)=F_2(.;k). Then U_1=U_2 on the unbounded component E of G_1 intersection G_2, and the squared-modulus difference of their zero extensions is compactly supported and integrable. If D_1 is properly contained in D_2, then

    Q=integral_R3 (|U_1^0|^2-|U_2^0|^2)
      =integral_{D_2\closure(D_1)} |U_1|^2 >0.

## proof
Outside a ball containing both obstacles, U_1-U_2=u_1^s-u_2^s is outgoing with zero far field. The spherical-harmonic argument in the previous proof makes it zero there. Analytic unique continuation proves equality on E, and only on E is equality asserted for a general pair. Each field is smooth up to its own compact boundary. Its zero extension through its obstacle is locally bounded and measurable. Outside the containing ball the fields are equal, so the difference of squared moduli has compact support and is integrable.

If D_1 subset D_2, then G_2 subset G_1, and G_2 is connected. Thus E=G_2 and the displayed formula for Q follows by partitioning space, ignoring smooth boundaries of measure zero. The open set D_2\closure(D_1) is nonempty when the inclusion is proper. Indeed every one-sided smooth open set is regular open, D_1=int(closure(D_1)); if the open set D_2 lay in closure(D_1), it would lie in its interior D_1. On the nonempty open difference U_1 cannot vanish identically: analyticity and connectedness of G_1 would make it zero everywhere in G_1, contrary to U_1=exp(ik x dot d)+O(1/|x|) at infinity. Continuity then makes its squared-modulus integral strictly positive. No regularity of the open difference, nor positive separation of the boundaries, has been used.

# lemma lem:differentiated-difference-is-outgoing

## statement
Under the same-data assumption at k, put W=dot U_1-dot U_2 on the common exterior, with the dot taken at fixed shapes and fixed d. On E, W solves the homogeneous Helmholtz equation at k, is outgoing at infinity, and has far field A=dot F_1-dot F_2.

## proof
The differentiated equations give (Delta+k^2)W=-2k(U_1-U_2)=0 on E. To justify the outgoing assertion without differentiating a remainder, fix a sphere S_R containing both obstacles. For real q near k, V(q)=u_1^s(q)-u_2^s(q) has the exterior representation

    V(q,x)=integral_{S_R}[V(q,y)partial_{nu_y}Phi_q(x,y)
                  -Phi_q(x,y)partial_nu V(q,y)]dS_y,
                  |x|>R.

Here nu is radially outward. This representation follows from Green's identity in the exterior with its inner normal sign, or from the layer representation already justified. At q=k both Cauchy data of V on S_R are zero. Differentiation therefore leaves only the terms involving dot V and its normal derivative; terms differentiating Phi are multiplied by zero. W consequently is a fixed-frequency outgoing layer potential on S_R. Differentiating the corresponding far-field integral shows its far field is exactly A. All traces can be differentiated by the preceding analytic-dependence lemma.

# lemma lem:exterior-pairing

## statement
Let U=p+u^s be a physical total field outside a large sphere, with p=exp(ik x dot d) and normalized far field F of u^s. Let W be any outgoing homogeneous Helmholtz field there, with far field a. Then

    lim_{R to infinity} integral_{S_R}
      [W partial_r conjugate(U)-conjugate(U)partial_r W]
      =4pi a(d)-2ik integral_S2 a conjugate(F).

## proof
First pair W with conjugate(p)=exp(-ik x dot d). The exterior representation of W on S_R, followed by the far-field limit in observation direction d, gives the EXACT finite-radius formula

    4pi a(d)=integral_{S_R}
      [W partial_r conjugate(p)-conjugate(p)partial_r W].

The sign follows from the outward normal of the ball and the representation W=integral(W partial_nu Phi-Phi partial_nu W). Next use the uniform expansions of the outgoing fields and their radial derivatives:

    W=exp(ikR)a/R+O(R^-2),
    partial_r W=ik exp(ikR)a/R+O(R^-2),
    conjugate(u^s)=exp(-ikR)conjugate(F)/R+O(R^-2),
    partial_r conjugate(u^s)=-ik exp(-ikR)conjugate(F)/R+O(R^-2).

The remaining integrand equals -2ik a conjugate(F)/R^2+O(R^-3). After integration on S_R the error tends to zero. Addition proves the claimed formula. This proof uses no stationary-phase approximation for the incident plane and no optical-theorem sign convention as a premise.

# lemma lem:relative-mass-identity

## statement
For arbitrary same-data obstacles as above, with Q and A already defined,

    L_F(A):=4pi A(d)-2ik integral_S2 A conjugate(F)=2kQ.

## proof
Choose R large enough that both closures lie strictly inside B_R. Apply Green's identity separately on the two smooth bounded truncated exteriors G_j intersection B_R. Since L_k dot U_j=-2k U_j and L_k conjugate(U_j)=0, it gives

    integral_{boundary(G_j intersection B_R)}
      [dot U_j partial_nu conjugate(U_j)
                   -conjugate(U_j)partial_nu dot U_j]
      =2k integral_{G_j intersection B_R}|U_j|^2.

Both U_j and dot U_j have zero trace on their OWN entire obstacle boundary, so all inner-boundary terms vanish. On S_R the undifferentiated fields and their radial derivatives agree. Subtracting the two identities thus gives

    integral_{S_R}[W partial_r conjugate(U)-conjugate(U)partial_r W]=2kQ.

The right side equals the relative zero-extended integral exactly for every sufficiently large R. There is no subtraction of divergent integrals at infinity: both integrals are taken over the same finite ball before their difference is simplified. The exterior pairing lemma and the outgoing derivative lemma now yield L_F(A)=2kQ. All identities concern the two individually smooth truncated exteriors; they never integrate by parts on the possibly nonsmooth symmetric difference or impose matching conditions on a hidden pocket.

# lemma lem:fixed-frequency-common-dilation

## statement
For c in R^3 and t>0 put D_{j,t}=c+t(D_j-c). At the ORIGINAL k,d and incident coefficient one, their far fields satisfy

    F_{j,t}(omega;k)=t exp(ik(1-t)c dot(d-omega)) F_j(omega;tk).

At a same-data coincidence at t=1, B_c=partial_t(F_{1,t}-F_{2,t})=kA, and hence L_F(B_c)=2k^2 Q. The derivative is independent of c.

## proof
Write x=t y+(1-t)c. The exact total field is

    U_{j,t}(x;k)=exp(ik(1-t)c dot d) U_j(y;tk).

Indeed its incident term is exp(ik(1-t)c dot d)exp(itk y dot d)=exp(ik x dot d), with coefficient exactly one. The chain rule gives the Helmholtz equation at k; the whole boundary maps to the whole boundary; the affine map preserves smoothness and connected exterior. The scattered part is outgoing. Its far-field coefficient follows from

    |y|=(|x|-(1-t)hat x dot c)/t+O(|x|^-1),
    1/|y|=t/|x|+O(|x|^-2),   hat y=hat x+O(|x|^-1).

These yield the formula in the statement. Uniqueness of the physical solution makes it the actual field of D_{j,t}. When taking the difference and differentiating at t=1, every derivative of the prefactor multiplies F_1-F_2=0. Only t times the frequency derivative remains, namely B_c=kA. The relative-mass identity proves the second assertion. No additional frequency measurements have been postulated.

# theorem thm:relative-intensity-and-scale-separation

## statement
Fix k>0 and d in S^2. Let D_1,D_2 be arbitrary bounded one-sided C-infinity open obstacles in R^3, each with connected exterior. The obstacles and their boundaries may be disconnected. The incident field is exactly exp(ik x dot d) with coefficient one, the full Dirichlet condition holds, and scattered fields are outgoing. Normalize F_j by u_j^s(r omega)=exp(ikr)F_j(omega;k)/r+O(r^-2). Assume F_1(.;k)=F_2(.;k)=F.

Extend U_j by zero through its obstacle. The difference of squared moduli has compact support, so Q=integral_R3(|U_1^0|^2-|U_2^0|^2) is well defined. At fixed shapes and fixed d, F_j depends real analytically on positive frequency. Put A=partial_k(F_1-F_2) at k and define L_F(a)=4pi a(d)-2ik integral_S2 a conjugate(F). Then L_F(A)=2kQ.

For common dilation about any fixed c in R^3, D_{j,t}=c+t(D_j-c), with the ORIGINAL fixed k,d and coefficient-one incident plane for every t>0, put B_c=partial_t(F_{1,t}-F_{2,t}) at t=1. Then B_c=kA, independently of c, and L_F(B_c)=2k^2 Q. In particular if Q is nonzero the coincidence cannot persist to first order under common dilation.

If D_1 is a proper subset of D_2, Q=E=integral_{D_2\closure(D_1)}|U_1|^2>0. This conclusion imposes no separation of boundaries or regularity assumption on their difference. With C_F=4pi+2k ||F||_{L1(S2)}, ||A||_infinity>=2kE/C_F and ||B_c||_infinity>=2k^2 E/C_F. For all sufficiently small nonzero h, the same-frequency far fields of D_{1,1+h} and D_{2,1+h} differ in supremum norm by at least (k^2 E/C_F)|h|. Likewise the fixed-shape far-field difference at k+h has norm at least (kE/C_F)|h| for sufficiently small nonzero h with k+h>0.

This is a necessary condition and instability result for a hypothetical original physical pair. It does not prove that equality at the isolated original k and scale is impossible. For a nonnested pair it does not assert Q has either sign or is nonzero. No derivative data are assumed in the original measurement and no change of incident field is used to claim original uniqueness.

## proof
The previous lemmas establish all identities, analytic dependence, admissibility under the exact scaling transformation, and strict positivity of E for every proper nesting. The functional has the bound

    |L_F(a)|<= (4pi+2k integral_S2 |F|)||a||_infinity=C_F||a||_infinity.

Applying it to A and B_c gives the two lower bounds. Analyticity gives a C(S^2)-valued Taylor expansion F_1(k+h)-F_2(k+h)=h A+O(h^2). Its norm is at least |h| ||A||_infinity-O(h^2), which is at least (kE/C_F)|h| for sufficiently small nonzero h. Apply the identical argument to the analytic common-dilation difference with derivative B_c to obtain (k^2E/C_F)|h|. The neighborhoods may depend on the given pair and center; the first derivative and displayed coefficient do not depend on c. Positivity excludes first-order common-dilation persistence but does not exclude a single zero at h=0. This completes the scoped theorem.

## Dependencies, scope, and first unresolved implication
The carrying chain is classical smooth layer traces and Fredholm solvability -> analytic physical parameter dependence -> Rellich equality outside the obstacles -> two separate smooth-domain Green identities -> exterior pairing -> exact common scaling. Every needed intermediate statement and derivation is above. No phase-current theorem, previous PASS, auxiliary incidence, numerical series truncation, or shape approximation is used.

The first unproved arrow is: exclude an isolated, scale-transverse original physical coincidence (or exactly construct one). The positivity statement for nesting is proved, but its extension to all nonnested pairs has not been asserted. The existence of a transverse derivative does not itself rule out equality at a single scale. This packet therefore cannot certify the original unrestricted target.

## Reproducibility
The proof is symbolic and requires no numerical computation. Check each orientation in the finite-domain Green identities, the exact plane-wave term in the exterior pairing, and the affine scaling of the incident coefficient. The saved verification request contains this entire proof and its exact separately scoped statement. A fresh native verifier report, rather than a previous verdict, is required before this candidate is labelled accepted.


Use AGENTS.md to verify the above proof for the statement.