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
