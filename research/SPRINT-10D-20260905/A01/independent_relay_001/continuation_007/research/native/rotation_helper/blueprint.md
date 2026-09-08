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


# theorem thm:finite-direction-jet-and-common-rotation-separation

## statement

# Finite direction-jet and common-rotation separation

Fix k>0. Let D1,D2 be two distinct admissible obstacles in R³: bounded one-sided C-infinity open sets, each with connected exterior, with no connectedness assumption on the obstacles or their boundaries. Choose L>0 so that both closures lie strictly inside C=(-L,L)³. At every real unit incidence e use exactly the coefficient-one wave exp(ikx·e), the full sound-soft boundary condition and outgoing radiation. Write F_j(ω;e) for the full complex far field and ΔF=F_1−F_2. Define

    M=#{n∈N_+³: π²(n1²+n2²+n3²)/(4L²)≤k²},
    J=floor(M/2).

For a real-analytic curve γ:(−τ,τ)→S² with γ'(0)≠0, let f_γ(t)=ΔF(·;γ(t)), as a function with values in C(S²).

1. If f_γ^(n)(0)=0 for every 0≤n<m, where m is a positive integer, then 2m≤M. In particular, whenever ΔF(·;γ(0))=0, its first nonzero derivative exists at an order j satisfying 1≤j≤J. For that j there are c0,δ>0 such that ||f_γ(t)||∞≥c0|t|^j for 0<|t|<δ. If J=0 there is no matching incident direction for the distinct pair.

2. More generally, let e1,...,es be pairwise distinct unit directions and choose real-analytic immersed curves γ_i through e_i. If the matching conditions ∂t^n ΔF(·;γ_i(t))|_{t=0}=0 hold for 0≤n<m_i with positive integers m_i, then Σ_i m_i≤M. Consequently the set {e∈S²:ΔF(·;e)=0} has at most M elements. No real doubling is claimed simultaneously for arbitrary sets containing antipodal directions.

3. Fix a matching original direction d and a unit rotation axis a with a×d≠0. Let R_t be rotation by angle t about a, and let c be any center. Set D_{j,t,c}=c+R_t(D_j−c). Use the same originally fixed k,d and coefficient-one plane wave for every rotated obstacle. The resulting far-field difference has a first nonzero t-derivative at some order 1≤j≤J. Its order and first nonzero derivative are independent of c. Its supremum norm is independent of c for every real t. There exist c0,δ>0, independent of c, such that the two rotated full complex far fields differ by at least c0|t|^j in supremum norm for 0<|t|<δ.

This is a conditional finite-order separation theorem for arbitrary original-class pairs, including nonnested pairs and pairs whose signed relative intensity is zero. It does not prove that a coincidence at the original direction or rotation parameter is impossible, does not assume derivative data in the original measurement, and does not claim a pair-independent positive lower coefficient c0. The bound concerns immersed perturbation curves and transverse rotation axes, not a restriction on the original obstacles.

## proof

The fixed-frequency solution lemma supplies the analytic direction derivatives with unchanged radiation and full zero trace. The common geometry and cutoff lemma puts every matched jet in the same H_0¹(A), including for arbitrary crossings, contacts and bounded common-exterior pockets. The exact cube projection and the independent real/complex jet lemmas give assertions1 and2. Exact rigid-motion covariance, with the incident coefficient restored explicitly, gives assertion3 at the originally fixed k,d. All quantitative lower bounds follow from the first nonzero analytic coefficient, with the scope stated in the theorem. This proves the entire separately scoped statement. QED.

## Dependencies, limitations, and first open arrow

The dependency chain is classical smooth-layer trace/Fredholm solvability -> analytic fixed-frequency incidence dependence -> Rellich equality only on E -> rough-domain H_0¹ cutoff -> cube sine-mode projection -> polynomial-exponential jet independence -> exact rigid-motion covariance. The spectral projection is an exact dimension argument for complete PDE solutions, not a finite-mode scattering ansatz or approximation.

All original obstacle hypotheses are retained. The extra immersion and transverse-axis requirements concern the perturbation chosen for the conclusion. Nothing proves that a single isolated matching direction cannot exist. No numerical computation, derivative measurement, field substitution or prior verification verdict supplies a premise. The first open arrow is to exclude or exactly construct an isolated finite-order original physical coincidence.

## Reproducibility and verification boundary

This is a symbolic proof. `assemble_rotation_packet.py` concatenates the full proof body with this exact statement and theorem tail, and records hashes in `assembly_audit.json`. No numerical certificate or proof-assistant build is asserted. The parent owns any fresh proof-service submission and must send the complete assembled `blueprint.md` with `statement.md`.
