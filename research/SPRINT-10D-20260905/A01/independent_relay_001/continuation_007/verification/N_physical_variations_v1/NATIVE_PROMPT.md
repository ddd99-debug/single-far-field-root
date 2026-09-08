Run_id: 20260908T201202Z_0f08ed0cdc47. Statement: # Original-class physical variation constraints

This complete scoped theorem comprises the following two statements. The original fixed-plane uniqueness or exact-pair problem remains unresolved. All derivative orders and jet multiplicities are integers; m and m_i are positive when counting a nonempty family.

# Full plane-wave boundary moments and their relative dilation identity

For every bounded one-sided smooth sound-soft obstacle D in R^3 with connected exterior, at the prescribed k>0 and real unit d with exactly the incident exp(ik x dot d), let U be its physical total field, q=partial_nu U on the whole boundary (outward obstacle normal), and F the coefficient of exp(ikr)/r in its outgoing scattered field. Then

    integral_boundaryD |q|^2 nu = 2k^2 integral_S2 (omega-d)|F(omega)|^2,
    integral_boundaryD q^2 nu = -8pi i k d F(-d).

The first vector has strictly negative dot product with d for every nonempty D. No connectedness of D or its boundary is assumed.

For ANY two admissible obstacles D_1,D_2 with equal full complex far field F at this k,d, let U_j^0 be their zero-extended total fields and Q=integral_R3(|U_1^0|^2-|U_2^0|^2). Let

    P_j(c)=integral_boundaryD_j ((x-c) dot nu_j)|partial_nu_j U_j|^2.

Then, for every c in R^3,

    P_2(c)-P_1(c)=2k^2 Q.

Both vector moments in the first display agree for the pair. With B_c the derivative at t=1 of their far-field difference when BOTH obstacles are dilated by x -> c+t(x-c) at the ORIGINAL fixed k,d, one also has

    P_2(c)-P_1(c)=4pi B_c(d)-2ik integral_S2 B_c conjugate(F).

These statements allow arbitrary boundary contacts, crossings and bounded common-exterior pockets. They are proved by identities on the individually smooth exteriors; no regularity of the symmetric difference is imposed. For proper nesting D_1 subset D_2, Q is the strictly positive integral of |U_1|^2 on D_2\closure(D_1). Thus identical zeroth-order translation moments coexist, conditionally, with a strictly positive dilation-moment difference and a nonzero common-dilation derivative.

This is a complete original-class necessary-condition theorem, not an unrestricted uniqueness theorem or an exact physical pair. It does not assert that the zeroth-order far field fails to determine the obstacle, nor that a same-data pair exists. The auxiliary finite-degree diagnostic is not a premise of this statement or its proof.


# Finite contact, first-order dilation, and rotation-jet separation

Let D1,D2 be two distinct admissible obstacles in R³: bounded one-sided C-infinity open sets, each with connected exterior, with no connectedness assumption on the obstacles or their boundaries. Choose L>0 so that both closures lie strictly inside C=(-L,L)³. For every positive frequency q and real unit incidence e, use exactly the coefficient-one wave exp(iqx·e), the full sound-soft boundary condition and outgoing radiation. Write F_j(ω;e,q) for the full complex far field, normalized by exp(iq|x|)/|x|, and ΔF=F_1−F_2. Define

    M_L(q)=#{n∈N_+³: π²(n1²+n2²+n3²)/(4L²)≤q²},
    J_L(q)=floor(M_L(q)/2).

Fix an original matching event (k,d), meaning k>0, d∈S² and ΔF(·;d,k)=0.

1. The fixed-shape, fixed-incidence frequency derivative A=∂qΔF(·;d,q)|_{q=k} is nonzero in C(S²). For any center c, common dilation D_{j,t,c}=c+t(D_j−c) at the ORIGINAL fixed k,d has far-field difference with first derivative B_c=kA≠0 at t=1. Its derivative is independent of c, and its supremum norm for each real t>0 is independent of c. There exist positive c0,δ, independent of c, such that this difference has norm at least c0|t−1| when 0<|t−1|<δ. There is also a positive linear lower bound for ||ΔF(·;d,k+h)||∞ for all sufficiently small nonzero h. These assertions apply to every distinct pair, with no nesting or relative-intensity sign assumption.

2. For a real-analytic curve γ:(−τ,τ)→S² with γ'(0)≠0, put f_γ(t)=ΔF(·;γ(t),k). If f_γ^(n)(0)=0 for every 0≤n<m, then 2m≤M_L(k). Thus at a matching base direction its first nonzero derivative exists at an order 1≤j≤J_L(k), and ||f_γ(t)||∞≥c1|t|^j for all sufficiently small nonzero t, for some c1>0. If J_L(k)=0 no matching direction is possible at k.

3. Let (q_i,e_i), 1≤i≤s, be pairwise distinct matching events with 0<q_i≤K, where K>0. Choose immersed real-analytic direction curves γ_i through e_i. If ∂t^nΔF(·;γ_i(t),q_i)|0=0 for 0≤n<m_i, where each m_i is positive, then Σ_i m_i≤M_L(K). In particular the entire matching-event set

    Z_K={(q,e):0<q≤K, e∈S², ΔF(·;e,q)=0}

has at most M_L(K) elements. No real doubling is asserted across arbitrary antipodal direction groups.

4. Let R_t be rotation by angle t about a unit axis a satisfying a×d≠0. For any center c, the commonly rotated obstacles c+R_t(D_j−c), still at the ORIGINAL k,d and coefficient-one plane wave, have far-field difference whose first nonzero derivative has order 1≤j≤J_L(k). Its order and first nonzero derivative are independent of c; its supremum norm is independent of c for every real t. The lower bound c2|t|^j holds near zero with positive c2 and a neighborhood independent of c.

5. There is a neighborhood N of (1,I) in (0,∞)×SO(3) such that, for every (t,R)∈N and every translation b∈R³, the two common similarities tRD_j+b have exactly equal full complex far fields at the ORIGINAL k,d if and only if t=1 and Rd=d. Thus the local matching similarities are precisely common translations together with rotations stabilizing the original incidence, with scale fixed at one.

This is a conditional theorem about a hypothetical original-class pair and its exact parameter or geometric perturbations. It does not exclude a single original matching event or construct such a pair, does not assume derivative or multiple-incidence data in the original measurement, and does not assert pair-independent positive lower coefficients. The immersion and transverse-axis conditions concern the perturbation path, not the original obstacle class.
. Proof:
# Complete proofs for original-class physical variation constraints

Both carrying proofs are included in full below. Previous verification outcomes and the auxiliary incidence diagnostic are not premises. The final combined theorem is last. For the jet and contact clauses, fix L>0 with both obstacle closures strictly inside C=(-L,L)^3; write M_L(q)=#{n in N_+^3: pi^2|n|^2/(4L^2)<=q^2}, M=M_L(k), and J=floor(M/2). All jet orders are integers, and m,m_i are positive when counting a nonempty family.



<!-- BEGIN COMPLETE SOURCE: results/relay001/main/continuation_007/stress_identity_v1/blueprint.md -->

# Complete carrying proofs for the full plane-moment theorem

The following two complete derivations are included as mathematical text, not by reference to their verdicts. The separately scoped final theorem is at the end. The auxiliary incidence diagnostic is deliberately not a proof premise.



<!-- BEGIN COMPLETE SOURCE: results/relay001/main/continuation_007/scale_identity_v1/blueprint.md -->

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


<!-- END COMPLETE SOURCE -->



<!-- BEGIN COMPLETE SOURCE: results/relay001/main/continuation_007/stress_helper/PHYSICAL_STRESS_IDENTITIES_v1.md -->

# Scope

RH_MODE = RETHLAS_ONLY; newly derived mathematical stress identities for the exact coefficient-one plane-wave problem. The normalized far field is s(rω)=exp(ikr)F(ω)/r+O(r^{-2}). All normals on obstacle boundaries point into the exterior. The main limitation is stated at the end: the zero-shell identities transfer these moments and give no contradiction at a fixed coincidence.

# lemma lem:two-exterior-Green-pairings

## statement

Let D be any admissible smooth obstacle, U=p_d+s its physical field, q=∂νU, and F the scattered far field. Let V be any outgoing Helmholtz solution in the same exterior, smooth up to its boundary, with far field A. Then

    ∫∂D V conjugate(q) dS
       =4π A(d)−2ik∫S² A conjugate(F) dω,                 (1)
    ∫∂D V q dS=4π A(−d).                               (2)

## proof

Apply Green's identity on the truncated exterior with the form
V∂νconjugate(U)−conjugate(U)∂νV. Since U vanishes on ∂D, it gives the first boundary integral equal to that form integrated over a large sphere. Split conjugate(U)=conjugate(p_d)+conjugate(s).

For an arbitrary outgoing V, its compact-boundary representation gives exactly

    4π A(ω)=∫S_R [V∂r exp(−ikω·x)−exp(−ikω·x)∂rV] dS.

Here the sphere contains all excluded material. This formula follows by applying Green's identity to V and the outgoing fundamental solution exp(ik|x−y|)/(4π|x−y|), then letting the observation point tend to infinity. Its far-field expansion is uniform because the integration sphere is fixed and compact. In particular the plane term in (1) is exactly 4πA(d), at every sufficiently large integration radius.

The two outgoing expansions, with their radial derivatives, give

    ∫S_R [V∂r conjugate(s)−conjugate(s)∂rV]dS
          →−2ik∫S² A conjugate(F)dω.

The uniform O(R^{-2}) remainders contribute O(R^{-1}). The first identity follows. Repeating the calculation with U instead of conjugate(U), the plane term evaluates A at −d, and the outgoing/outgoing Wronskian tends to zero because its two leading ik terms cancel. This proves (2). No connectivity of D itself or its boundary is used. QED.

# lemma lem:plane-specific-normal-moments

## statement

For every original-class physical field,

    ∫∂D |q|²ν dS=2k²∫S²(ω−d)|F(ω)|²dω,                (3)
    ∫∂D q²ν dS=−8πik d F(−d).                          (4)

If D is nonempty, the scalar product of the vector in (3) with d is strictly negative.

## proof

For any constant real vector a define

    V_a=(∂a−ik(a·d))U.

The incident plane is annihilated exactly. Thus V_a is outgoing and has far field

    A_a(ω)=ik a·(ω−d)F(ω).

On the zero boundary, ∇U=qν, so V_a=(a·ν)q. Insert V_a into (1). Its forward value A_a(d) is zero and the remaining integral is
2k²∫a·(ω−d)|F|². This proves (3) by arbitrary a. Insert the same V_a into (2): A_a(−d)=−2ik(a·d)F(−d), proving (4).

For a nonempty obstacle F cannot vanish identically. Indeed zero far field makes the outgoing s vanish outside a ball by spherical-harmonic expansion: every radial mode is a multiple of its outgoing Hankel solution, whose leading far-field coefficient is nonzero. All coefficients therefore vanish. Analytic continuation in the connected exterior then gives s=0, contrary to the nonzero trace p_d on ∂D. Since F is continuous and nonzero somewhere, (1−ω·d)|F(ω)|² has strictly positive integral. Dotting (3) with d proves strict negativity. QED.

# lemma lem:stress-and-shell-transfer

## statement

For any smooth complex Helmholtz solution define

    Tij=Re(∂iU conjugate(∂jU))−δij(|∇U|²−k²|U|²)/2.

Then div T=0, T is symmetric, and on a smooth complete zero surface Tν=|∂νU|²ν/2. If A is a smooth bounded domain, U solves Helmholtz in A, and U=0 on all of ∂A, then

    ∫∂A |∂νU|²ν=0,
    ∫∂A x×ν |∂νU|²=0,
    ∫∂A (x·ν)|∂νU|²=2k²∫A |U|².                    (5)

The same translation identity without conjugation gives ∫∂A(∂νU)²ν=0.

In particular, if closure(D)⊂H is a strictly separated original-class nested same-data pair, the forces and the complex moments (3)–(4) on the two boundaries are identical. Their dilation moments instead differ by

    ∫∂H (x·νH)|qH|²−∫∂D(x·νD)|qD|²
          =2k²∫_{H\closure(D)}|U_D|²>0.              (6)

## proof

Product differentiation and ΔU=−k²U give div T=0. Symmetry is immediate. Tangential differentiation of the zero trace gives the traction formula. Integrating divergence zero gives the first identity; the angular-momentum identity follows from symmetry after taking the divergence of x×T. The divergence of Tx is tr T=−|∇U|²/2+3k²|U|²/2. Integration by parts with zero Dirichlet trace gives ∫A|∇U|²=k²∫A|U|², hence the third identity. The complex tensor ∂iU∂jU−δij[(∇U)·(∇U)−k²U²]/2 has the same divergence-zero calculation and supplies the unconjugated translation identity.

For a nested same-data pair, the outgoing difference has zero far field and therefore vanishes throughout the connected exterior of H by the preceding spherical-mode/continuation argument. The common trace on ∂H gives U_D=0 there. U_D is also zero on ∂D. Apply the identities to A=H\closure(D), component by component if needed. The shell's normal on ∂D is −νD, which proves transfer and (6). Its energy is strictly positive because H\closure(D) is a nonempty open subset of the connected exterior of D, on which the analytic physical field cannot vanish identically. QED.

# theorem thm:stress-screening-boundary

## statement

The exact original plane-wave problem satisfies (3)–(4) for arbitrary admissible nonempty obstacles, including disconnected obstacles and disconnected boundaries. For strictly separated smooth nested same-data pairs these moments are transferred identically across the bounded zero shell, while their dilation moment difference is the strictly positive energy in (6). Thus equality of the translation stress resultants and of the phase-sensitive translation moments gives no contradiction for such a hypothetical pair. The identities proved here do not express the dilation moment using only F. The parent's separate common-dilation derivative route seeks to express that additional moment through a first variation; no claim is made that F globally fails to determine it.

## proof

The first two lemmas prove the plane-specific identities without any nesting or component restriction. The third proves their shell transfer and positive dilation moment. The transfer equalities are consistent with identical far fields: the right sides of (3)–(4) are the same. The dilation identity contains an additional boundary moment which (3)–(4) do not specify. This establishes precisely the asserted screening outcome, not original uniqueness. QED.

# First open arrow, sources, and reproducibility

The single first open arrow remains whether the exact plane-wave incoming condition prevents a bounded circulating zero component. The auxiliary construction in `CURVED_CIRCULATING_FORCE_COUNTERTEST_v1.md` refutes a proposed local replacement using curvature, circulation and a nonzero force of the physical sign.

The general source consulted is P. A. Martin (2019), DOI 10.1016/j.wavemoti.2018.12.009, §§2.2, 3.2 and 5.1–5.2; no unproved source theorem carries this candidate. Definitions, sign conventions, both Green pairings, the phase-sensitive moment, and shell implications are proved in full above. This is exact analysis without numerical evidence. No verifier was called. The strictly separated shell clause is deliberately scoped: the parent is independently treating touching and nonsmooth nested shells in its dilation-transversality route.


<!-- END COMPLETE SOURCE -->

# Additional proof for arbitrary contacts and crossings

## Analytic regularity detail
In the complete physical-analyticity proof included below, one can make the regularity bootstrap explicit. The solved boundary equation is mu=-2p-2(K_q-i eta V_q)mu. The smooth-surface layer operators gain one Holder derivative, locally uniformly for q near the fixed positive real k, and are analytic in these mapping norms. The equation therefore bootstraps the norm-analytic density successively from C^{0,alpha} to every C^{m,alpha}. The trace identities and local Dirichlet regularity give the corresponding differentiated smooth exterior traces. This supplements the included proof without changing its statement.

## Spatial derivative detail
The outgoing spatial derivative used in the included physical-stress proof can be read directly from the compact-sphere representation of a radiating field s. For x=r omega, uniformly for y on the fixed integration sphere,

    partial_a Phi_k(x,y)=ik(a dot omega)exp(ikr)exp(-ik omega dot y)/(4pi r)+O(r^-2).

The same differentiated expansion holds for the normal-y derivative of the kernel. Differentiating the representation hence proves that partial_a s is outgoing with far field ik(a dot omega)F. Since (partial_a-ik a dot d)p=0 exactly, the field V_a in the stress proof is outgoing with the far field stated there. This does not differentiate an uncontrolled remainder.

# lemma lem:relative-dilation-pressure

## statement
For an arbitrary same-data pair in the separately stated theorem, P_2(c)-P_1(c)=2k^2Q, with no boundary separation, contact or crossing restriction.

## proof
Fix a ball B_R containing both obstacles and c. Set

    T_j=Re(grad U_j tensor conjugate(grad U_j))
            -I(|grad U_j|^2-k^2|U_j|^2)/2.

The included stress proof derives div T_j=0, symmetry, and

    trace(T_j)=-|grad U_j|^2/2+3k^2|U_j|^2/2.

Apply the divergence theorem to T_j(x-c) on the individually smooth domain G_j intersection B_R. On the obstacle boundary the outward normal of the integration domain is minus nu_j, and T_j nu_j=|q_j|^2 nu_j/2. Consequently

    integral_{S_R}(x-c) dot T_j nu - P_j(c)/2
       = (1/2) integral_{G_j intersection B_R}
                       (-|grad U_j|^2+3k^2|U_j|^2).

Subtract the j=2 identity from the j=1 identity. The entire outer integrals cancel, since Rellich and unique continuation give U_1=U_2 with all derivatives in a neighborhood of S_R. Separately, ordinary Green's identity for each field, with its own whole zero boundary, gives

    integral_{G_j intersection B_R}(|grad U_j|^2-k^2|U_j|^2)
          = Re integral_{S_R} conjugate(U_j) partial_r U_j.

Its right sides agree. The relative gradient integral is therefore exactly k^2Q, while the relative mass integral is Q. Substitution into the subtracted stress identity gives (P_2(c)-P_1(c))/2=k^2Q, as claimed. There is no integration over the possibly rough difference, and no matching assertion in bounded common-exterior pockets. All quantities are finite before subtraction.

# theorem thm:full-plane-moments-and-relative-dilation

## statement
# Full plane-wave boundary moments and their relative dilation identity

For every bounded one-sided smooth sound-soft obstacle D in R^3 with connected exterior, at the prescribed k>0 and real unit d with exactly the incident exp(ik x dot d), let U be its physical total field, q=partial_nu U on the whole boundary (outward obstacle normal), and F the coefficient of exp(ikr)/r in its outgoing scattered field. Then

    integral_boundaryD |q|^2 nu = 2k^2 integral_S2 (omega-d)|F(omega)|^2,
    integral_boundaryD q^2 nu = -8pi i k d F(-d).

The first vector has strictly negative dot product with d for every nonempty D. No connectedness of D or its boundary is assumed.

For ANY two admissible obstacles D_1,D_2 with equal full complex far field F at this k,d, let U_j^0 be their zero-extended total fields and Q=integral_R3(|U_1^0|^2-|U_2^0|^2). Let

    P_j(c)=integral_boundaryD_j ((x-c) dot nu_j)|partial_nu_j U_j|^2.

Then, for every c in R^3,

    P_2(c)-P_1(c)=2k^2 Q.

Both vector moments in the first display agree for the pair. With B_c the derivative at t=1 of their far-field difference when BOTH obstacles are dilated by x -> c+t(x-c) at the ORIGINAL fixed k,d, one also has

    P_2(c)-P_1(c)=4pi B_c(d)-2ik integral_S2 B_c conjugate(F).

These statements allow arbitrary boundary contacts, crossings and bounded common-exterior pockets. They are proved by identities on the individually smooth exteriors; no regularity of the symmetric difference is imposed. For proper nesting D_1 subset D_2, Q is the strictly positive integral of |U_1|^2 on D_2\closure(D_1). Thus identical zeroth-order translation moments coexist, conditionally, with a strictly positive dilation-moment difference and a nonzero common-dilation derivative.

This is a complete original-class necessary-condition theorem, not an unrestricted uniqueness theorem or an exact physical pair. It does not assert that the zeroth-order far field fails to determine the obstacle, nor that a same-data pair exists. The auxiliary finite-degree diagnostic is not a premise of this statement or its proof.


## proof
The complete physical-stress proof below establishes both plane-specific vector identities for every admissible obstacle and the strict sign for a nonempty obstacle. Equality of F makes their right sides identical for a same-data pair. The preceding relative-dilation-pressure lemma gives P_2(c)-P_1(c)=2k^2Q for arbitrary geometry. The complete relative-intensity/common-scaling proof below establishes L_F(B_c)=2k^2Q, with the exact coefficient-one scaling of the original plane. Equating these formulas proves the asserted identity. Its strict nested conclusion follows from the positive-mass argument in that same complete proof. None of these steps uses the auxiliary standing-wave diagnostic or its force calculation.

## Scope, dependencies, first open arrow and reproduction
Every carrying proof is included verbatim before the final supplemental lemmas and theorem. The exact source files and their hashes are in ASSEMBLY_AUDIT.json; a prior verdict is not a premise. The mathematical inputs are the original physical boundary-value problem, classical layer traces and local elliptic regularity, explicitly derived Green and stress identities, and the exact scaling transformation. The first unresolved arrow is exclusion or exact realization of an isolated same-data original physical pair satisfying these identities. Nonzero first variation and positive relative mass for nesting do not exclude an isolated coincidence. The source and verification ledgers distinguish the helper's auxiliary diagnostic from this theorem.

Reproduce the proof by checking the signs on the two smooth truncated exteriors, the outgoing kernel differentiation and the exact affine scaling; no numerical computation is required. The saved request contains every proof block below plus this supplement and the exact statement.


<!-- END COMPLETE SOURCE -->



<!-- BEGIN COMPLETE SOURCE: results/relay001/main/continuation_007/rotation_helper/blueprint_v2.md -->


# V2 notation and foundation boundary

Throughout the inherited fixed-frequency proof body below, M means M_L(k), J means floor(M_L(k)/2), and F_D(ω;e) means F_D(ω;e,k), with the counting function and far-field normalization stated in the final complete theorem. The count is M_L(q)=#{n in N_+³: π²|n|²/(4L²)≤q²}. All other notation is defined locally before use. References in those lemmas to assertions1–3 of their target statement mean, respectively, the direction-jet bound, the same-frequency contact budget, and rotation covariance: their full proofs are embedded and these conclusions are included in v2 assertions2–4.

After that proof body, the complete frequency-analyticity lemma is copied from the authorized parent scale packet as an actual carrying proof block. Its previous verification verdict is not a premise. The fixed-frequency and frequency lemmas use the same classical smooth-layer foundations. The final theorem states the complete v2 scope explicitly.

# Scope, normalization, and foundations

RH_MODE = RETHLAS_ONLY. This is a newly derived, separately scoped original-class theorem. All scattered far fields use s(rω)=exp(ikr)F(ω)/r+O(r^{-2}). No previous verification verdict, phase-current theorem, finite-mode scattering ansatz, geometric restriction on the obstacles, or equality in a bounded common-exterior pocket is assumed.

The elementary functional-analytic foundations used are the compact-operator Fredholm alternative, smooth-boundary scalar elliptic regularity and classical layer-potential trace identities, and the one-dimensional Fourier/Parseval theorem and its tensor product. The precise layer formulas needed, their assumptions, and their use are given below. No singular-boundary spectral theorem is imported: the dimension bound is proved by zero extension and the explicit sine basis of the containing cube.

The historical method context is Schiffer's bounded Dirichlet-space argument as presented in David Colton and Rainer Kress, *Looking Back on Inverse Scattering Theory*, OWP2017-24, DOI10.14760/OWP-2017-24, §2, Theorem2.2 and its proof. In that paper's setting, scattering objects are bounded domains with connected C² boundary; the complete theorem says that equality of sound-soft far fields for all observation and incidence directions at a fixed k implies equality of the two obstacles. This stronger-data theorem is not invoked. Its infinite supply of independent plane waves explains why the method does not alone prove uniqueness at one incidence. Here every geometric, zero-trace, rough-boundary, and finite-jet step is proved explicitly in the unrestricted obstacle class. Rainer Kress, *Integral Equation Methods in Inverse Obstacle Scattering*, ANZIAM J.42 (2000),65–78, DOI10.1017/S1446181100011603, §2 Theorem1 and §4, is additional method context in two dimensions with simply connected C² obstacles; its theorem and operator normalizations are not substituted for the three-dimensional statements below. No research theorem from either source carries the proof.

# lemma lem:fixed-frequency-direction-dependence

## statement

For each admissible D, the coefficient-one plane-wave physical total field U_D(x;e), scattered field and far field depend real analytically on e∈S². The dependence is analytic in all finite smooth norms on compact exterior sets, including the exterior side of the boundary, and for the far field in all finite angular smooth norms. For every analytic curve γ in S² and integer n≥0, the derivatives

    u_n(x)=∂t^n U_D(x;γ(t))|0,
    s_n(x)=∂t^n u_D^s(x;γ(t))|0

solve the homogeneous Helmholtz equation at the unchanged k, u_n has zero trace on the entire boundary, s_n is outgoing, and s_n together with its first spatial derivatives is O(1/|x|) at infinity. Its far field is the corresponding derivative of F_D.

## proof

We give a fixed-frequency construction so that no frequency-differentiation radiation issue arises. Let Γ=∂D with outward obstacle normal ν, let Φ(x,y)=exp(ik|x−y|)/(4π|x−y|), and let Sμ and Dμ denote the single- and double-layer potentials with kernels Φ and ∂ν_yΦ. Choose η>0. On C^{0,α}(Γ), 0<α<1, put

    T=(1/2)I+K−iηV,

where K is the boundary double-layer operator and V is the single-layer trace. The classical smooth-surface layer facts used here are: K,V improve regularity by one order and are compact on C^{0,α};

    γ+ Dμ=(1/2+K)μ,  γ−Dμ=(−1/2+K)μ,
    γ+Sμ=γ−Sμ=Vμ,
    ∂ν+Sμ−∂ν−Sμ=−μ,  ∂ν+Dμ=∂ν−Dμ.

These statements are for the displayed three-dimensional fundamental solution and a compact C-infinity surface, with no surface-component connectedness condition. The kernels between different components are smooth. There are only finitely many boundary components, since a compact manifold has a finite cover by connected coordinate neighborhoods. The local compactness and trace calculations reduce in a surface chart to the estimates |ν_y·(x−y)|≤C|x−y|² and the weak singularity |x−y|^{-1}. Subtracting the density's value in the tangentially differentiated kernel gives the regularity gain; compact inclusion gives compactness. Splitting off the tangent-plane kernel and integrating over a small hemisphere gives the half-jump and normal-derivative jump above. Approximation extends these standard identities to the stated trace spaces. Smooth data yield smooth one-sided traces by the same estimates or local elliptic regularity.

T is Fredholm of index zero. If Tμ=0, w=(D−iηS)μ is outgoing with zero exterior Dirichlet trace, hence zero outside D by the uniqueness argument in the next paragraph. Its interior trace is v=−μ, and the normal jump yields ∂νv=iηv. The interior Green identity is

    ∫D(|∇v|²−k²|v|²)=iη∫Γ|v|².

Its imaginary part gives v=0 on Γ, hence also ∂νv=0. Zero extension across a boundary chart is a distributional Helmholtz solution, because both traces vanish; interior elliptic regularity and unique continuation force v=0 in each component. Thus μ=0 and T is invertible. This avoids any assumption excluding an interior Dirichlet eigenvalue.

The exterior uniqueness used here follows directly from Green's identity for a zero-Dirichlet outgoing field: the imaginary sphere flux tends to k∫|F|², and is zero. Zero far field annihilates every outgoing spherical-harmonic coefficient outside a containing sphere; each such coefficient is a constant times h_l^(1)(kr), whose leading exp(ikr)/r coefficient is nonzero. Completeness of the angular basis gives a zero field outside that sphere. A Helmholtz solution is real analytic in its open domain because its lift exp(kt)u(x) is harmonic in four real variables. Analytic continuation in the connected exterior proves uniqueness everywhere. The layer asymptotics at infinity follow by expansion of Φ on a fixed compact source surface and are uniform with first derivatives.

For e near the real sphere define

    μ(e)=−T^{-1}[exp(iky·e)|Γ],
    s(x;e)=(D−iηS)μ(e).

The boundary data are entire in the complex vector e in every smooth boundary norm. Since T is fixed, μ is analytic in C^{0,α}. The identity

    μ(e)=−2exp(iky·e)−2(K−iηV)μ(e)

and the one-order regularity gain bootstrap analyticity successively into every C^{m,α}. Consequently the potential and its one-sided smooth traces have the claimed local analytic dependence. For real unit e it is the specified scattered field by boundary trace, radiation and uniqueness. The far-field formula

    F_D(ω;e)=(1/(4π))∫Γ[-ikω·ν_y−iη]exp(−ikω·y)μ(e,y)dS_y

gives analytic dependence in every finite angular norm directly. Along γ the kernel remains fixed; differentiating changes only the density. All s_n therefore are outgoing fixed-k potentials and are O(1/r), with their first derivatives. The entire plane e^{ikx·γ(t)} solves the same Helmholtz equation for every real t, so differentiation preserves that equation and the zero total-field boundary trace. QED.

# lemma lem:one-geometry-for-all-matched-jets

## statement

Let D,H be the two distinct obstacles, ordered so that H is not contained in D. Let E be the unbounded component of G_D∩G_H and set

    A=G_D\closure(E).

Then A is a nonempty bounded open set with closure strictly inside C. Its boundary obeys

    ∂A\G_D⊂∂D,
    ∂A∩G_D⊂∂E∩G_D⊂∂H.

For any incidence curve and any derivative order for which the two derivative far fields agree, the corresponding total-field derivatives agree on E, and the derivative from D is continuously zero on the entire boundary of A. Its restriction to A belongs to H_0^1(A), without any boundary regularity assumption on A.

## proof

Distinct regular open sets admit the stated ordering. A one-sided smooth open obstacle is regular open: locally its boundary separates its interior from its exterior, so D=int closure(D). If the open H were contained in closure(D), it would be contained in D. Thus H not contained in D makes H\closure(D) a nonempty open set. It lies in A, since an interior point of H cannot be a limit of E. This proves nonemptiness. Openness is immediate.

Choose r<L with both obstacle closures in (-r,r)³. The exterior of the closed cube [-r,r]³ is connected, avoids both obstacles, and meets infinity, so it lies in E. Hence closure(A)⊂[-r,r]³⊂C and A is bounded.

Because A⊂G_D, any boundary point outside G_D belongs to ∂D, not the open interior of D. Inside G_D a point of ∂A belongs to ∂closure(E), hence to ∂E. If x∈∂E∩G_D, it cannot be in the open H. If it were in G_H, a small connected ball in both exteriors would meet E and would lie entirely in E, contradicting x∈∂E. Therefore x∈∂H. This proves all boundary inclusions, without any assertion about bounded components of the common exterior.

When derivative far fields match, their outgoing scattered-field difference has zero far field. The spherical-mode argument above and analytic continuation show that the difference is zero exactly throughout E. The differentiated incident fields are the same, so the total-field derivatives also agree on E. At ∂A∩G_D, the derivative from D is smooth in a neighborhood; approaching the point from E identifies its value with the exterior zero trace of the derivative from H on ∂H. At ∂A∩∂D the own-obstacle zero trace applies. This gives continuous zero values on all of ∂A. Compactness and smooth boundary regularity of the original obstacle imply a bound |∇u|≤B on A, even though A itself need not be regular. Thus u∈H¹(A).

Let ρ(x)=dist(x,R³\A)=dist(x,∂A) for x∈A. Choose a nearest boundary point y. The segment x+s(y−x), 0≤s<1, lies in the open ball B(x,ρ(x)), hence in A. Integrating the bounded gradient on that segment and taking its endpoint limit gives

    |u(x)|≤Bρ(x).

Choose a fixed Lipschitz χ with χ=0 on [0,1], χ=1 on [2,∞), and bounded derivative. Then u_δ=χ(ρ/δ)u has compact support in A. Lipschitz multiplication and mollification within that compact support give u_δ∈H_0¹(A). On {ρ<2δ}, |u∇χ(ρ/δ)|≤2B||χ'||∞. These layers have measure tending to zero by dominated convergence on bounded A, since every point of A has positive distance to its complement. It follows that u_δ→u in H¹(A), using this bound for the cutoff-gradient term and integrability of u,∇u for the other terms. Hence u∈H_0¹(A). QED.

# lemma lem:explicit-cube-capacity

## statement

Let A be any open set with closure inside C. Suppose V is a real or complex linear space in H_0¹(A) such that

    ∫A(|∇v|²−k²|v|²)≤0 for every v∈V.

Its dimension over its chosen scalar field is at most M. In particular this applies to any linear space of weak Dirichlet Helmholtz solutions on A.

## proof

Zero extension embeds H_0¹(A) isometrically, for both L² and gradient norms, into H_0¹(C). This follows directly by extending its defining C_c-infinity approximations by zero. On C the normalized product sine functions

    e_n(x)=L^{-3/2}∏_{j=1}³ sin[πn_j(x_j+L)/(2L)],
    λ_n=π²|n|²/(4L²),  n∈N_+³,

form a complete orthonormal real basis. For v∈H_0¹(C), with coefficients v_n, the Fourier identities are

    ||v||²=Σ|v_n|²,
    ||∇v||²=Σλ_n|v_n|².

The L² identity is the tensor product of the complete interval sine basis. For compactly supported smooth v, the gradient identity follows by its odd periodic extensions in the three coordinates and Parseval applied to each derivative. Approximation in H_0¹(C) extends it to every v in that space.

Project onto the M coordinates with λ_n≤k². If a nonzero v∈V were in this projection's kernel, then

    ∫C(|∇v|²−k²|v|²)=Σ_{λ_n>k²}(λ_n−k²)|v_n|²>0,

contrary to the hypothesis. Thus the projection is injective on V and dim V≤M. The field of scalars is immaterial because the basis is real. Finally a weak Helmholtz solution u∈H_0¹(A) can be tested against itself, by density, giving equality to zero in the quadratic form. Every linear combination of such solutions satisfies the same weak equation. No spectral statement for the potentially rough boundary of A was used. QED.

# lemma lem:incident-jet-independence

## statement

For one analytic immersed incidence curve γ, the 2m real functions

    Re u_0, Im u_0,...,Re u_{m−1}, Im u_{m−1}

are linearly independent on every nonempty open subset of G_D. For pairwise distinct base directions e_i and analytic immersed curves γ_i with γ_i(0)=e_i, the complex functions u_{i,n}, 0≤n<m_i, are linearly independent on every such open subset.

## proof

Repeated differentiation gives

    ∂t^n exp(ikx·γ(t))|0=exp(ikx·e)P_n(x),
    deg P_n≤n,
    [P_n]_{degree n}=(ikx·γ'(0))^n.

Indeed each derivative of the exponent is linear in x. In the product rule for the nth derivative, n linear factors occur only by taking the first exponent derivative n times; every other term has fewer factors. In particular any nonzero combination Σc_nP_n has the degree of its largest nonzero index, with a nonzero top homogeneous part.

A real relation between the displayed real and imaginary fields is Re Σc_nu_n=0 for some complex coefficients c_n, not all zero. This is a real analytic relation on G_D and extends from any nonempty open subset to the entire connected G_D. The outgoing derivative estimates then imply

    Re[exp(ikx·e)P(x)]=O(1/|x|)

at infinity, where P=Σc_nP_n is a nonzero polynomial. Choose a unit v with v·e≠0 and v·γ'(0)≠0. For the highest nonzero index n, P(rv)=ar^n+O(r^{n−1}) with a≠0 (for n=0 use P(rv)=a). With λ=kv·e≠0, choose a sequence r→+∞ for which exp(iλr)a=|a|. The real part on this sequence is |a|r^n+O(r^{n−1}), or the nonzero constant |a| for n=0, contradicting O(1/r). Thus the real relation is impossible.

For several base directions, a complex relation extends by analytic continuation and gives

    Σ_i exp(ikx·e_i)P_i(x)=O(1/|x|)

at infinity. If any block has a nonzero coefficient, let N be the maximum polynomial degree of its nonzero P_i. Choose a unit v outside the finitely many hyperplanes

    v·(e_i−e_j)=0 (i≠j),  v·γ_i'(0)=0.

This is possible since their normal vectors are nonzero. Every nonzero block retains its polynomial degree on x=rv, and the frequencies λ_i=kv·e_i are distinct. After division by r^N, the preceding relation says

    Σ_{deg P_i=N} a_i exp(iλ_i r)→0,

where every displayed a_i is nonzero. A finite sum of exponentials with distinct real frequencies cannot tend to zero unless all coefficients vanish: its mean squared modulus on [0,T] tends to Σ|a_i|², because the integrated cross exponentials divided by T tend to zero; if the sum tended to zero, its boundedness would make the same mean tend to zero. This contradiction proves complex independence. No independence of the conjugates across antipodal blocks is asserted. QED.

# lemma lem:matching-jet-capacity-and-lower-bound

## statement

All assertions 1 and 2 of the target statement hold.

## proof

Use the one fixed region A constructed from the pair's geometry, with the ordering D,H. If the far-field jets match for 0≤n<m along one curve, the corresponding u_n from D belong to H_0¹(A) and solve the homogeneous Helmholtz equation. Their real and imaginary parts do too, because k is real. The preceding independence lemma gives 2m real independent elements in a null space of the Dirichlet quadratic form. The cube-capacity lemma gives 2m≤M.

At a matching base direction, if all derivatives through order J were zero, take m=J+1 to obtain 2(J+1)≤M, contrary to J=floor(M/2). Thus a first nonzero derivative f^(j)(0) exists with 1≤j≤J. Let G=f^(j)(0)/j!≠0. The analytic C(S²)-valued Taylor expansion gives

    f(t)=t^jG+O(|t|^{j+1}).

For sufficiently small nonzero t its norm is at least (||G||∞/2)|t|^j. The case J=0 is already excluded by taking m=1.

For several distinct matching base directions, their Σm_i complex independent derivative fields all lie in the same H_0¹(A) Dirichlet null space. Its complex dimension is at most M, proving Σm_i≤M. If there were more than M matching directions, choose M+1 distinct ones, choose an immersed analytic curve through each, and take every m_i=1. This contradicts the bound. Hence the full set of matching directions has cardinality at most M. QED.

# lemma lem:exact-rigid-motion-covariance

## statement

For Q∈SO(3), b∈R³ and any admissible D, the obstacle QD+b under the coefficient-one incident wave exp(ikx·d) has far field

    F_{QD+b}(ω;d)=exp(ikb·(d−ω))F_D(Q^{-1}ω;Q^{-1}d).

Consequently all assertions 3 of the target statement hold.

## proof

Set y=Q^{-1}(x−b). The function

    exp(ikb·d)U_D(y;Q^{-1}d)

has incident term exp(ikb·d)exp(iky·Q^{-1}d)=exp(ikx·d), with coefficient exactly one. Orthogonal invariance gives the unchanged Helmholtz equation. Its whole zero boundary is Q∂D+b and its scattered part is outgoing. The map preserves the entire original admissibility class. Uniqueness identifies this function with the physical total field of QD+b. Expanding |x−b|=|x|−ω·b+O(1/|x|) and its direction at infinity gives the displayed far field exactly.

For rotations about c, write b_t=c−R_tc and put γ(t)=R_t^{-1}d. Since γ'(0)=−a×d≠0, assertion1 supplies its first nonzero direction order j≤J and leading coefficient G. The rotated difference is

    ΔF_{t,c}(ω)
       =exp(ikb_t·(d−ω)) f_γ(t)(R_t^{-1}ω).              (R)

The phase has modulus one and the observation rotation is a bijection of S². Therefore

    ||ΔF_{t,c}||∞=||f_γ(t)||∞

for every real t, independently of c. The preceding lower bound gives the claimed c-independent constants.

The far fields are analytic with values in every finite angular smooth class. Thus (R) is analytic in t with values in C(S²). Since f_γ and all its derivatives below order j vanish at zero, differentiating the phase and the observation composition can contribute nothing at those orders or to the order-j leading coefficient. Equivalently f_γ(t)=t^jG+O(t^{j+1}) in C¹(S²), R_t^{-1}=I+O(t), and the phase equals1+O_c(t), giving

    ΔF_{t,c}=t^jG+O_c(t^{j+1}).

Its first nonzero derivative is j!G, independently of c. The norm bound itself remains center-independent by the exact identity, regardless of the center dependence in this last remainder. QED.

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

# lemma lem:all-pair-frequency-separation

## statement

For any distinct original-class pair with ΔF(·;d,k)=0, the function A∞=∂qΔF(·;d,q)|k is nonzero. No sign or nonvanishing condition on the signed relative intensity is required.

## proof

Use the geometry A=G_D\closure(E) constructed above, with H not contained in D. It depends only on the two obstacles, not on frequency or direction. Let v=U_D(·;d,k), which is nonzero on the nonempty open A by analyticity, connectedness of G_D, and the physical plane-wave asymptotics. The matched fields coincide on E, so v has zero trace on ∂A and belongs to H_0¹(A).

Suppose for contradiction that A∞=0. Write dots for fixed-shape frequency derivatives at k. The complete analytic-frequency lemma embedded immediately above gives smooth one-sided traces, dot U_j=0 on ∂D_j and

    (Δ+k²)dot U_j=−2kU_j.

We must justify that W=dot U_D−dot U_H is outgoing on E; an individual frequency derivative need not be. Outside a sphere S_R containing both obstacles, let V(q)=u_D^s(q)−u_H^s(q). Its exterior representation is

    V(q,x)=∫S_R[V(q,y)∂ν_yΦ_q(x,y)−Φ_q(x,y)∂νV(q,y)]dS_y.

At q=k, V and its normal derivative vanish on S_R by the original equality and Rellich continuation. Differentiating the representation therefore kills every term differentiating Φ_q. The remaining formula represents W as an outgoing potential at the unchanged k. Its far field is exactly A∞ by differentiation of the compact-surface far-field formula. In E it solves (Δ+k²)W=−2k(U_D−U_H)=0. If A∞=0, the spherical-mode argument and continuation show W=0 throughout E.

Put w=dot U_D. Its equality to dot U_H on E gives its zero trace at ∂E∩G_D, while its own boundary derivative trace is zero on ∂D. Exactly the geometry and distance-cutoff argument already proved for u_n applies to w: that argument used only smoothness, bounded gradient on a bounded region, and continuous zero boundary values, not a homogeneous equation. Thus w∈H_0¹(A), as well as v∈H_0¹(A).

Define the Hermitian form

    B_k(f,g)=∫A[∇f·∇conjugate(g)−k² f conjugate(g)].

The two distributional equations, first tested on C_c-infinity(A) and then extended to H_0¹(A) by density, give

    B_k(v,w)=0,
    B_k(w,v)=2k∫A|v|².

But conjugate symmetry gives B_k(w,v)=conjugate(B_k(v,w))=0. Since k>0 and v is nonzero, this is a contradiction. Hence A∞≠0. This is a weak Dirichlet compatibility argument on the arbitrary open A; it invokes no smoothness of ∂A and no hidden equality on bounded common-exterior pockets. QED.

# lemma lem:all-pair-common-dilation

## statement

Assertion1 of statement_v2.md holds.

## proof

For D_{t,c}=c+t(D−c), write x=ty+(1−t)c. The exact total field is

    U_{D_{t,c}}(x;d,k)=exp(ik(1−t)c·d)U_D(y;d,tk).

The incident coefficient is restored to one since the incident factor on the right is exp(ikx·d). The Helmholtz equation follows by the scaling chain rule; the whole boundary maps exactly; outgoing radiation, smoothness and connected exterior are preserved. Expansion at infinity gives

    F_{D_{t,c}}(ω;d,k)
       =t exp(ik(1−t)c·(d−ω))F_D(ω;d,tk).

At a matching base event, differentiating the difference at t=1 annihilates all differentiated-prefactor terms. Thus B_c=kA∞, independent of c and nonzero by the preceding lemma. Also, for every real t>0,

    ||ΔF_{t,c}||∞=t||ΔF(·;d,tk)||∞,

which is center-independent. Analyticity gives
ΔF(·;d,k+h)=hA∞+O(h²) in C(S²), so its norm is at least ||A∞||∞|h|/2 for small nonzero h. Equivalently ΔF_{t,c} has the nonzero first coefficient kA∞, and the exact norm identity gives a linear lower bound with constants independent of c. These constants may depend on the given pair and on k,d. QED.

# lemma lem:finite-frequency-direction-contact-budget

## statement

Assertion3 of statement_v2.md holds.

## proof

Fix K>0 and any finite list of distinct matching events (q_i,e_i) with q_i≤K and matching direction jets of orders 0,...,m_i−1. Every one of the corresponding total-field derivatives from the same oriented obstacle D lies in the same H_0¹(A), by the geometry/cutoff lemma applied at its frequency. It satisfies the weak Dirichlet equation with eigenvalue q_i².

Group the events by frequency. Within a group the base directions are distinct, so the complex exponential-polynomial independence lemma gives a space of dimension equal to the sum of its m_i. If u and v belong to groups of frequencies q and p, weak testing in both orders gives

    ∫A∇u·∇conjugate(v)=q²∫A u conjugate(v)
                       =p²∫A u conjugate(v).

When q≠p, both their L² inner product and gradient inner product are zero. Hence the sum of the group spaces is direct and has dimension Σm_i. For an element z=Σ_q z_q of that sum,

    ∫A(|∇z|²−K²|z|²)
       =Σ_q(q²−K²)||z_q||²≤0.

The explicit cube-capacity lemma at frequency K bounds its dimension by M_L(K), proving the multiplicity assertion. If Z_K had more than M_L(K) elements, one could choose M_L(K)+1 distinct events, choose any immersed analytic direction curve through each, and set all m_i=1. The resulting contradiction proves the full cardinality bound, even though the interval (0,K] was not assumed compact at its lower endpoint. QED.

# lemma lem:local-common-similarity-classification

## statement

Assertion5 of statement_v2.md holds.

## proof

For a common similarity x=tRy+b, t>0, R∈SO(3), its exact total field is

    exp(ikb·d)U_D(y;R^{-1}d,tk).

The incident field is exactly exp(ikx·d), the transformed Helmholtz equation has the unchanged physical k, the entire boundary is zero, and the scattered field is outgoing. Smoothness and exterior connectedness are preserved. The same far-field expansion used for scaling and rotations yields

    ΔF_{t,R,b}(ω;d,k)
       =t exp(ikb·(d−ω))ΔF(R^{-1}ω;R^{-1}d,tk).         (S)

In particular this difference vanishes identically if and only if (tk,R^{-1}d) is a matching event. Translation b never changes that equivalence.

Choose K>k. The matching set Z_K is finite and contains (k,d). Therefore there is an open product neighborhood V of (k,d) in (0,K)×S² containing no other matching event. By continuity, a neighborhood N of (1,I) can be chosen so that (tk,R^{-1}d) lies in V for (t,R)∈N. In that neighborhood (S) vanishes exactly when (tk,R^{-1}d)=(k,d), equivalently t=1 and Rd=d. This is valid for every b∈R³, not only small translations. Conversely t=1 and Rd=d make (S) zero because the original event matches. This proves the exact local classification without an analytic-zero-set theorem or an assumption on the topology of the obstacle difference. QED.

# theorem thm:finite-contact-dilation-and-rotation-separation

## statement

# Finite contact, first-order dilation, and rotation-jet separation

Let D1,D2 be two distinct admissible obstacles in R³: bounded one-sided C-infinity open sets, each with connected exterior, with no connectedness assumption on the obstacles or their boundaries. Choose L>0 so that both closures lie strictly inside C=(-L,L)³. For every positive frequency q and real unit incidence e, use exactly the coefficient-one wave exp(iqx·e), the full sound-soft boundary condition and outgoing radiation. Write F_j(ω;e,q) for the full complex far field, normalized by exp(iq|x|)/|x|, and ΔF=F_1−F_2. Define

    M_L(q)=#{n∈N_+³: π²(n1²+n2²+n3²)/(4L²)≤q²},
    J_L(q)=floor(M_L(q)/2).

Fix an original matching event (k,d), meaning k>0, d∈S² and ΔF(·;d,k)=0.

1. The fixed-shape, fixed-incidence frequency derivative A=∂qΔF(·;d,q)|_{q=k} is nonzero in C(S²). For any center c, common dilation D_{j,t,c}=c+t(D_j−c) at the ORIGINAL fixed k,d has far-field difference with first derivative B_c=kA≠0 at t=1. Its derivative is independent of c, and its supremum norm for each real t>0 is independent of c. There exist positive c0,δ, independent of c, such that this difference has norm at least c0|t−1| when 0<|t−1|<δ. There is also a positive linear lower bound for ||ΔF(·;d,k+h)||∞ for all sufficiently small nonzero h. These assertions apply to every distinct pair, with no nesting or relative-intensity sign assumption.

2. For a real-analytic curve γ:(−τ,τ)→S² with γ'(0)≠0, put f_γ(t)=ΔF(·;γ(t),k). If f_γ^(n)(0)=0 for every 0≤n<m, then 2m≤M_L(k). Thus at a matching base direction its first nonzero derivative exists at an order 1≤j≤J_L(k), and ||f_γ(t)||∞≥c1|t|^j for all sufficiently small nonzero t, for some c1>0. If J_L(k)=0 no matching direction is possible at k.

3. Let (q_i,e_i), 1≤i≤s, be pairwise distinct matching events with 0<q_i≤K, where K>0. Choose immersed real-analytic direction curves γ_i through e_i. If ∂t^nΔF(·;γ_i(t),q_i)|0=0 for 0≤n<m_i, where each m_i is positive, then Σ_i m_i≤M_L(K). In particular the entire matching-event set

    Z_K={(q,e):0<q≤K, e∈S², ΔF(·;e,q)=0}

has at most M_L(K) elements. No real doubling is asserted across arbitrary antipodal direction groups.

4. Let R_t be rotation by angle t about a unit axis a satisfying a×d≠0. For any center c, the commonly rotated obstacles c+R_t(D_j−c), still at the ORIGINAL k,d and coefficient-one plane wave, have far-field difference whose first nonzero derivative has order 1≤j≤J_L(k). Its order and first nonzero derivative are independent of c; its supremum norm is independent of c for every real t. The lower bound c2|t|^j holds near zero with positive c2 and a neighborhood independent of c.

5. There is a neighborhood N of (1,I) in (0,∞)×SO(3) such that, for every (t,R)∈N and every translation b∈R³, the two common similarities tRD_j+b have exactly equal full complex far fields at the ORIGINAL k,d if and only if t=1 and Rd=d. Thus the local matching similarities are precisely common translations together with rotations stabilizing the original incidence, with scale fixed at one.

This is a conditional theorem about a hypothetical original-class pair and its exact parameter or geometric perturbations. It does not exclude a single original matching event or construct such a pair, does not assume derivative or multiple-incidence data in the original measurement, and does not assert pair-independent positive lower coefficients. The immersion and transverse-axis conditions concern the perturbation path, not the original obstacle class.

## proof

The geometric region A is fixed by D1,D2 alone and is valid at every matched frequency or incidence. Its continuous zero traces and H_0¹ cutoff are proved without regularity of its boundary. Analytic incidence dependence, the exact cube projection and jet independence give assertion2; frequency grouping and weak orthogonality give assertion3. The complete embedded frequency-dependence proof, outgoing cancellation at coincidence, and weak compatibility contradiction give the nonzero all-pair frequency derivative; exact common scaling then proves assertion1. The complete rotation covariance proof gives assertion4, with the same single-curve J_L(k) bound. The finite event set and exact common similarity covariance prove both directions of assertion5. Every coefficient-one incident field, boundary and radiation transformation has been checked. These arguments establish all parts of the separately scoped statement. QED.

## Dependencies, scope, and first open arrow

The complete chain is smooth-layer/Fredholm solvability -> analytic physical frequency and incidence dependence -> Rellich equality only on the unbounded common exterior -> one fixed rough zero region with H_0¹ traces -> exact Dirichlet form identities -> cube capacity and jet independence -> exact similarity covariance. All carrying lemmas are embedded here. No prior verdict, auxiliary incident wave, numerical truncation, finite-mode scattering ansatz, spectral-multiplicity assumption or sign of relative intensity is used.

The original fixed k,d problem remains unresolved. These conclusions permit an isolated original matching event, even though common dilation separates it to first order and generic common rotations separate it at bounded finite order. The single first open arrow is to exclude or construct such an isolated original physical coincidence.

## Reproducibility and verification boundary

This is exact analysis. `assemble_rotation_packet_v2.py` preserves v1 and embeds the full frequency foundation, new extension proofs, and the exact `statement_v2.md` in `blueprint_v2.md`. `assembly_audit_v2.json` records component hashes. No numerical, formal or verifier result is asserted by this helper. The parent owns the fresh complete verification submission.


<!-- END COMPLETE SOURCE -->


# theorem thm:complete-original-class-variation-constraints

## statement
# Original-class physical variation constraints

This complete scoped theorem comprises the following two statements. The original fixed-plane uniqueness or exact-pair problem remains unresolved. All derivative orders and jet multiplicities are integers; m and m_i are positive when counting a nonempty family.

# Full plane-wave boundary moments and their relative dilation identity

For every bounded one-sided smooth sound-soft obstacle D in R^3 with connected exterior, at the prescribed k>0 and real unit d with exactly the incident exp(ik x dot d), let U be its physical total field, q=partial_nu U on the whole boundary (outward obstacle normal), and F the coefficient of exp(ikr)/r in its outgoing scattered field. Then

    integral_boundaryD |q|^2 nu = 2k^2 integral_S2 (omega-d)|F(omega)|^2,
    integral_boundaryD q^2 nu = -8pi i k d F(-d).

The first vector has strictly negative dot product with d for every nonempty D. No connectedness of D or its boundary is assumed.

For ANY two admissible obstacles D_1,D_2 with equal full complex far field F at this k,d, let U_j^0 be their zero-extended total fields and Q=integral_R3(|U_1^0|^2-|U_2^0|^2). Let

    P_j(c)=integral_boundaryD_j ((x-c) dot nu_j)|partial_nu_j U_j|^2.

Then, for every c in R^3,

    P_2(c)-P_1(c)=2k^2 Q.

Both vector moments in the first display agree for the pair. With B_c the derivative at t=1 of their far-field difference when BOTH obstacles are dilated by x -> c+t(x-c) at the ORIGINAL fixed k,d, one also has

    P_2(c)-P_1(c)=4pi B_c(d)-2ik integral_S2 B_c conjugate(F).

These statements allow arbitrary boundary contacts, crossings and bounded common-exterior pockets. They are proved by identities on the individually smooth exteriors; no regularity of the symmetric difference is imposed. For proper nesting D_1 subset D_2, Q is the strictly positive integral of |U_1|^2 on D_2\closure(D_1). Thus identical zeroth-order translation moments coexist, conditionally, with a strictly positive dilation-moment difference and a nonzero common-dilation derivative.

This is a complete original-class necessary-condition theorem, not an unrestricted uniqueness theorem or an exact physical pair. It does not assert that the zeroth-order far field fails to determine the obstacle, nor that a same-data pair exists. The auxiliary finite-degree diagnostic is not a premise of this statement or its proof.


# Finite contact, first-order dilation, and rotation-jet separation

Let D1,D2 be two distinct admissible obstacles in R³: bounded one-sided C-infinity open sets, each with connected exterior, with no connectedness assumption on the obstacles or their boundaries. Choose L>0 so that both closures lie strictly inside C=(-L,L)³. For every positive frequency q and real unit incidence e, use exactly the coefficient-one wave exp(iqx·e), the full sound-soft boundary condition and outgoing radiation. Write F_j(ω;e,q) for the full complex far field, normalized by exp(iq|x|)/|x|, and ΔF=F_1−F_2. Define

    M_L(q)=#{n∈N_+³: π²(n1²+n2²+n3²)/(4L²)≤q²},
    J_L(q)=floor(M_L(q)/2).

Fix an original matching event (k,d), meaning k>0, d∈S² and ΔF(·;d,k)=0.

1. The fixed-shape, fixed-incidence frequency derivative A=∂qΔF(·;d,q)|_{q=k} is nonzero in C(S²). For any center c, common dilation D_{j,t,c}=c+t(D_j−c) at the ORIGINAL fixed k,d has far-field difference with first derivative B_c=kA≠0 at t=1. Its derivative is independent of c, and its supremum norm for each real t>0 is independent of c. There exist positive c0,δ, independent of c, such that this difference has norm at least c0|t−1| when 0<|t−1|<δ. There is also a positive linear lower bound for ||ΔF(·;d,k+h)||∞ for all sufficiently small nonzero h. These assertions apply to every distinct pair, with no nesting or relative-intensity sign assumption.

2. For a real-analytic curve γ:(−τ,τ)→S² with γ'(0)≠0, put f_γ(t)=ΔF(·;γ(t),k). If f_γ^(n)(0)=0 for every 0≤n<m, then 2m≤M_L(k). Thus at a matching base direction its first nonzero derivative exists at an order 1≤j≤J_L(k), and ||f_γ(t)||∞≥c1|t|^j for all sufficiently small nonzero t, for some c1>0. If J_L(k)=0 no matching direction is possible at k.

3. Let (q_i,e_i), 1≤i≤s, be pairwise distinct matching events with 0<q_i≤K, where K>0. Choose immersed real-analytic direction curves γ_i through e_i. If ∂t^nΔF(·;γ_i(t),q_i)|0=0 for 0≤n<m_i, where each m_i is positive, then Σ_i m_i≤M_L(K). In particular the entire matching-event set

    Z_K={(q,e):0<q≤K, e∈S², ΔF(·;e,q)=0}

has at most M_L(K) elements. No real doubling is asserted across arbitrary antipodal direction groups.

4. Let R_t be rotation by angle t about a unit axis a satisfying a×d≠0. For any center c, the commonly rotated obstacles c+R_t(D_j−c), still at the ORIGINAL k,d and coefficient-one plane wave, have far-field difference whose first nonzero derivative has order 1≤j≤J_L(k). Its order and first nonzero derivative are independent of c; its supremum norm is independent of c for every real t. The lower bound c2|t|^j holds near zero with positive c2 and a neighborhood independent of c.

5. There is a neighborhood N of (1,I) in (0,∞)×SO(3) such that, for every (t,R)∈N and every translation b∈R³, the two common similarities tRD_j+b have exactly equal full complex far fields at the ORIGINAL k,d if and only if t=1 and Rd=d. Thus the local matching similarities are precisely common translations together with rotations stabilizing the original incidence, with scale fixed at one.

This is a conditional theorem about a hypothetical original-class pair and its exact parameter or geometric perturbations. It does not exclude a single original matching event or construct such a pair, does not assume derivative or multiple-incidence data in the original measurement, and does not assert pair-independent positive lower coefficients. The immersion and transverse-axis conditions concern the perturbation path, not the original obstacle class.


## proof
The complete stress, relative-intensity and affine-scaling derivation proves the first statement, including all arbitrary-contact and pocket cases. The complete incident-jet and rigid-rotation derivation proves the second statement, including its real and complex independence counts and exact coefficient-one geometric transformation. Their assumptions are exactly those displayed in the two statements. The second result does not require any sign or nonvanishing of Q. Thus it applies also to the nonnested, zero-relative-intensity possibility left open by the first result. No conclusion here assumes extra measurements for the original inverse problem; parameter variation is used to derive conditional behavior of a hypothetical physical pair. All asserted parts therefore follow from the fully included proofs.

## Scope and first unresolved implication
These are complete original-class implications, not proof of original uniqueness. The first unresolved arrow is exclusion or exact realization of an isolated original physical same-data pair compatible with the displayed scale, rotation and boundary-moment constraints. Finite-order isolation does not itself exclude the original coincidence. No finite-mode auxiliary construction is a premise.

## Reproducibility
ASSEMBLY_AUDIT.json records exact complete source embeddings. The saved native request includes this entire proof and exact statement; verify its hashes and the real unchanged structured report. No prior PASS, numerical residual, or model-only consensus is substituted for fresh native verification.


Use AGENTS.md to verify the above proof for the statement.