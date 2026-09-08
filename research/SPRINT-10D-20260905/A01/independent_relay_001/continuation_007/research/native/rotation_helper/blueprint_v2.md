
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
