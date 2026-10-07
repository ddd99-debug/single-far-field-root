# C082 A2 — complete trace selection and the singular-channel obstruction

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author mathematics, not independent verification. Original full-class problem remains unresolved. All mathematical work uses the assigned gpt-6-astra / ultra role; effective backend identity is unverified.

## Exact scope and dependencies

This packet proves three scoped statements: (i) the complete interior trace criterion for a strictly nested smooth pair, together with the time-reversal compatibility of the actual incoming-data space for a possibly rough bounded component; (ii) an exact physical concentric-sphere test showing why a resonant interior space, even of multiplicity at least three, does not supply the selected plane-wave trace; (iii) an abstract counterexample to a proposed regularity implication for the COMPLETE distributional kernel of a reciprocal unitary smoothing perturbation of identity. Statement (iii) is not a scattering obstacle, a physical component, or an original counterpair.

The direct-problem inputs are the exact F1–F4 contents and derivations in phase_075/tasks/B4/CARRYING_FOUNDATIONS.md: smoothness at an original smooth wall; Helmholtz analyticity and unique continuation; outgoing spherical expansion and Rellich uniqueness; uniqueness of the homogeneous outgoing Dirichlet problem. The rough H01 restriction comes from phase_075/tasks/B4/PROOF.md. The signed source convention is checked against phase_075/tasks/B2/global_followthrough/PROOF_REPAIRED.md, Section 6. All new formulas below are derived, rather than imported from the retrieved papers. Native theorem searches and web searches produced no directly applicable theorem used as a premise.

The input was read and INITIAL_JUDGMENT.md saved before those historical proofs. The root's ROOT_TIME_REVERSAL_HOSTILE_TEST.md was read at its explicit request only after independently deriving the singular-channel approach. Its rank-one test concerns time-reversal invariance versus linear S-invariance. Section 5 below instead concerns regularity of the complete kernel, and does not rely on the root test.

## 1. The complete source of a rough eigencomponent

Let D be an original admissible obstacle, G its connected exterior, and V a bounded nonempty open subset of G. Set

    E_V = {v in H01(V): integral_V grad(v).grad(conj(phi))
                         = k² integral_V v conj(phi), all phi in H01(V)}.

No regularity of boundary(V) is assumed. Zero extension gives v0 in H1(R³), compactly supported. Define its complete normal-source distribution

    N_V(v) = (Delta+k²)v0.

This distribution is supported on boundary(V), and is injective as a map on E_V. Indeed it is zero in V by the weak equation and outside closure(V) by support. If it vanishes everywhere, v0 is an entire weak Helmholtz solution, hence smooth and analytic, and is zero on the exterior open set; unique continuation makes v0=0.

E_V is finite-dimensional. One direct proof uses a cube Q containing closure(V). The zero extension embeds E_V into H01(Q), with energy k² times squared L² norm on every linear combination. Projection onto the finite collection of cube sine modes having energy at most k² is injective: a vector in the projection kernel has strictly greater energy unless zero. This establishes finite dimension without boundary regularity. No derivative-invariance conclusion follows.

If the complete boundary is smooth and splits into nodal wall Sigma and original physical wall Gamma_V, write n outward from V, q=partial_n v on Sigma and h=-partial_n v on Gamma_V. Integration by parts gives exactly

    N_V(v) = -q delta_Sigma + h delta_Gamma_V.

The old-wall term remains. The distributional definition is the one to use when no such complete smooth split is established. Its vanishing Fourier transform on |xi|=k is automatic from N_V(v)=L v0; it does not impose the actual physical h on an arbitrarily chosen eigenfunction.

## 2. Exact normal-trace selection for a nested physical pair

### Statement

Let A,D be bounded open sets with smooth one-sided boundary and connected exteriors. Assume closure(D) is a compact subset of A, and V=A minus closure(D) is connected. Put Sigma=boundary(A), Gamma=boundary(D). Let U_A and U_D be the ACTUAL fields for the same fixed coefficient-one p_d. Let

    q_A = partial_nu_A U_A on Sigma,
    T_Sigma(v)=partial_nu_A v on Sigma,   v in E_V.

Here the derivative of v is taken from V and nu_A is outward from A. Then

    the complete complex far fields of A and D agree
       if and only if q_A belongs to T_Sigma(E_V).              (2.1)

The trace map T_Sigma is injective. No assertion is made that every original pair is strictly nested or has a smooth comparison chamber.

### Proof

If the far fields agree, Rellich uniqueness gives U_D=U_A outside closure(A), since that connected domain is contained in G_D. U_D is smooth on a neighborhood of Sigma and is zero there. Its restriction v to V is zero on both Sigma and Gamma, belongs to E_V, and has T_Sigma(v)=q_A.

Conversely choose v in E_V with T_Sigma(v)=q_A. Smooth-boundary elliptic regularity makes v smooth up to the complete shell boundary. Define W=v in V and W=U_A outside A. The values at Sigma are both zero and the derivatives in the SAME normal direction agree. In the weak Green formula on the two sides the interface terms cancel, so W solves Helmholtz distributionally across Sigma. Interior regularity makes W a genuine solution in G_D. It is zero on every component of Gamma, and W-p_d is outgoing outside a large ball. The uniqueness of the actual outgoing Dirichlet problem for D therefore gives W=U_D. Its far field equals that of U_A.

For injectivity, if v in E_V has zero normal trace on Sigma, extend it by zero through one nonempty patch of Sigma. Its value and normal trace are zero, so the extension solves Helmholtz near that patch. It is zero on one open side and hence on the other by analyticity. Connectedness of V then gives v=0. This argument applies to an arbitrary smooth Sigma; it does not assume analyticity of the wall.

The value of the old-wall normal derivative is not a free loading. Once (2.1) holds, uniqueness proves

    h=partial_nu_D U_D = -partial_n v on ALL of Gamma.

Thus the criterion matches the entire physical pair, not only an outer layer. In an eigenbasis phi_j the unknowns are the coefficients c_j in the FULL identity q_A=sum_j c_j partial_nu_A phi_j on Sigma. Finite samples, a finite set of moments, and the existence of resonant eigenfunctions are weaker statements.

## 3. A compatibility condition on the actual incoming-data image

This section works for a rough V as in Section 1 and does not assume nesting. It isolates what reality of the interior operator genuinely implies for exterior data.

Let X consist of smooth angular densities on S² plus finite linear combinations of point deltas. For g in X define the incident field

    H_g(x)=integral_S² exp(ik x.theta) g(theta) dtheta,

where point masses mean the corresponding finite sum of unit plane waves. Define U_D^g=H_g+s_D^g by linear superposition of the direct scattering solutions. Smooth densities can be integrated under the local PDE and boundary traces. This is an auxiliary linear space; the original incident field is still precisely g=delta_d. Let F_Dg be the far-field coefficient in s_D^g(r omega)=exp(ikr)(F_Dg)(omega)/r+O(r^-2). It is smooth for every g in X. Put Rg(theta)=g(-theta), c=k/(2pi), and

    J_D g = R conjugate(g) - i c R conjugate(F_Dg).             (3.1)

Then the exact physical time-reversal identity is

    U_D^(J_D g) = conjugate(U_D^g) in G.                        (3.2)

To check its normalization, for any smooth a, integration by parts twice in the latitude variable gives

    H_a(r omega) = (2pi/(ik r)) [exp(ikr)a(omega)
                                  -exp(-ikr)a(-omega)]
                    +O(r^-2),                                 (3.3)

with the differentiated expansion as well. For a=-ic R conjugate(F_Dg), the incoming coefficient in (3.3) is exactly conjugate(F_Dg)(omega). Consequently conjugate(s_D^g)-H_a is outgoing. The difference between the two sides of (3.2) is outgoing and has zero value on the WHOLE original boundary. Direct uniqueness proves (3.2).

For completeness, the latitude average of a is smooth on [-1,1]; at its endpoints it equals 2pi times a(plus/minus omega). The two integrations by parts produce the two displayed endpoint terms and a uniform O(r^-2) remainder. Repeating for a differentiated amplitude proves the radiation estimate used above. No stationary-phase assertion for a point delta was used: only the added correction a is smooth.

The map g -> U_D^g|V is injective. If its image is zero, unique continuation makes U_D^g=0 throughout G and H_g=-s_D^g is outgoing. An entire outgoing Helmholtz wave is zero. H_g=0 implies g=0, as seen by expanding the plane-wave kernel into spherical harmonics: each angular coefficient of g is multiplied by a non-identically-zero radial spherical Bessel function. Equivalently it is Fourier injectivity for a compact distribution supported on the k-sphere. In the present space X an elementary check first removes the point masses using the large-ball mean square of a finite sum of distinct planes; all off-diagonal averages tend to zero while each diagonal average is one. The remaining smooth density is then removed by the same harmonic expansion.

Define the COMPLETE physically extendible incoming-data space

    K_V(D) = {g in X: U_D^g|V belongs to E_V}.

It embeds injectively into E_V and into N_V(E_V). It is finite-dimensional. More substantively, (3.2) proves

    J_D K_V(D)=K_V(D),       J_D²=identity,                     (3.4)
    N_V(U_D^(J_Dg)|V)=conjugate(N_V(U_D^g|V)).

The square identity follows by applying field conjugation twice and the just-proved injectivity. This is the full normal-source reality relation with the actual exterior response; it includes every old-wall contribution.

In particular, if the actual fixed-plane field has the bounded component in the common input, then delta_d belongs to K_V(D), and its second forced element is

    delta_(-d) - i k/(2pi) R conjugate(F_D delta_d).             (3.5)

It is not generally delta_(-d). The smooth correction is fixed by the ACTUAL full far field and cannot be deleted. Equations (3.4) do not give invariance under an affine derivative or under the linear scattering operator. Nor does a finite-dimensional K_V imply all its elements are smooth. Section 5 gives an exact hostile test for a stronger proposed regularity repair.

## 4. Actual all-mode spherical test, including a multiple interior eigenvalue

### Statement

For an actual sound-soft ball of radius a/k centered at the origin, under the unit plane in any direction d, there is no second concentric spherical zero wall of radius b/k with b>a. Hence its far field differs from that of every larger concentric ball. This is a special-class test, not original alternative A.

### Proof from two necessary projections of the complete physical response

Project the actual incident wave and scattered field onto degree 0 and degree 1 spherical harmonics about d. The projections of exp(i r cos(theta)) are j_0(r) and 3i j_1(r) cos(theta), respectively; these follow by direct integration over t=cos(theta). The radial outgoing ODE and the zero condition at r=a therefore give, in degree ell=0,1, the exact radial factor

    j_ell(r)-j_ell(a)h_ell^(1)(r)/h_ell^(1)(a).

Both incident coefficients are nonzero. If the COMPLETE field were zero at r=b, both factors would vanish. No truncation of the physical solution is being made: these are necessary orthogonal projections of it.

Use

    j_0(x)=sin(x)/x,              h_0^(1)(x)=-i exp(ix)/x,
    j_1(x)=(sin(x)-x cos(x))/x²,  h_1^(1)(x)=-(x+i)exp(ix)/x².

The degree-zero determinant is

    j_0(b)h_0(a)-j_0(a)h_0(b)=-i sin(b-a)/(ab).

Thus b-a=n pi for a positive integer n. Substituting this into degree one gives exactly

    j_1(b)h_1(a)-j_1(a)h_1(b)
                 = i (-1)^n (b-a)/(a² b²),                    (4.1)

which is nonzero. To verify the cancellation, its numerator before simplification is

    (-1)^n exp(ia)(b-a)(sin(a)+i cos(a));

sin(a)+i cos(a)=i exp(-ia). Contradiction.

This same test explicitly survives a cavity eigenspace of multiplicity at least three. Set a=1 and choose t in (pi,3pi/2) satisfying

    (t+2)sin(t)-t cos(t)=0,     b=1+t.                         (4.2)

Such t exists: the left side is pi at pi and -(3pi/2+2) at 3pi/2. The radial degree-one Dirichlet determinant in the shell (a,b) is zero because, up to a nonzero sign convention, its numerator is

    (1+ab)sin(b-a)-(b-a)cos(b-a).

Each of the three degree-one real spherical harmonics therefore yields a nonzero shell eigenfunction at normalized frequency one. These functions vanish on BOTH walls and their full signed source is nonradiating. The physical unit-plane field for the inner ball nevertheless has a nonzero degree-zero trace on the outer sphere, since sin(t) is nonzero in that interval. The physical old-wall response and the physical outer trace cannot be replaced by the shell eigenmode normal derivatives. This is an exact example of the failure of the proposed sufficiency of resonant all-wall data, not an exact same-data pair.

For arbitrary fixed k, the radii a/k,b/k and coordinate y=kx give the displayed normalized ODE; exp(ikx.d)=exp(iy.d) has coefficient one. Rotation merely aligns the polar axis with the already fixed d. The zero-wall contradiction is unchanged. No approximate values or numerical eigenvalue certificates are used.

## 5. Exact hostile test: a complete singular kernel with no smooth channel

### Statement

There is a unitary S on L²(S²), with S-I having a real-analytic reciprocal kernel, such that

    ker(S-I : distributions -> smooth functions)
                         = span{delta_d,delta_(-d)},           (5.1)

but ker(S-I on L²)=0. Its time-reversal map J=R conjugation S is an anti-linear involution. Thus finite-dimensionality of the COMPLETE generalized kernel, unitarity, reciprocity, smoothing, and absence of smooth non-scattering inputs do not force that kernel to be smooth. This is an abstract operator statement only.

### Construction and proof

Take orthonormal e_1,e_2 perpendicular to d and f_j(omega)=omega.e_j. Let T=exp(Delta_S²), defined on spherical harmonics of degree ell by multiplication by exp(-ell(ell+1)). T is positive self-adjoint, real, commutes with the antipodal map R, and has a smooth kernel. These assertions follow directly from the complete orthonormal spherical-harmonic expansion; polynomial growth of derivatives is dominated by the displayed exponential weights.

Set

    A=(1/10)(M_f1 T M_f1 + M_f2 T M_f2).

A is real, symmetric, positive, smoothing and commutes with R. Its L² norm is at most 1/5, since |f_j|<=1 and ||T||=1. For any distribution u, pairing Au against conjugate(u) is legitimate and gives

    <Au,conjugate(u)>=(1/10)sum_j ||T^(1/2)(f_j u)||²_L².     (5.2)

One proves (5.2) by finite harmonic sums followed by passage to the limit: distribution coefficients grow at most polynomially and the exponential factors dominate them. Hence Au=0 implies f_1u=f_2u=0; the converse is immediate.

The simultaneous zero set of f_1,f_2 on S² is {d,-d}. Thus u is supported at these two points. In local coordinates (f_1,f_2) near either point, a point-supported distribution is a finite sum of derivatives of delta. The identities f_1u=f_2u=0 eliminate every positive derivative order, by x_j partial^alpha delta=-alpha_j partial^(alpha-e_j)delta. Therefore

    ker A on distributions=span{delta_d,delta_(-d)}.           (5.3)

Let S=exp(iA). The exponential is unitary on L². Moreover

    S-I=i A B,     B=integral_0^1 exp(itA)dt=I+C.

C is smoothing, and ||C||_L²<=||A||/2<=1/10, so B is invertible on L². B is also injective on distributions: if Bu=0, then u=-Cu is smooth and L², hence zero. If (S-I)u=0, then Bu belongs to ker A. A annihilates each delta in (5.3), so B acts as identity on that kernel. Subtracting Bu (viewed as that delta combination) from u and using injectivity of B gives u=Bu in ker A. This proves (5.1). It also proves the zero L² kernel, because a nonzero point delta is not an L² function.

The smoothness assertions for C and S-I do not require convergence in a guessed topology. Since A is smoothing, the terms with at least two factors admit arbitrary Sobolev bounds by placing one A at each endpoint and estimating middle factors on L². The factorial series then converges between any fixed negative and positive Sobolev orders; the one-factor term is already smoothing.

The kernel is in fact real analytic, so mere angular analyticity does not repair this countertest. Multiplication by a coordinate f_j maps degree ell harmonics only into degrees ell-1 and ell+1. If P_ell denotes the degree ell orthogonal projection, then

    ||P_ell A|| and ||A P_ell|| <= C exp(-ell(ell-1)),

with a fixed enlarged C covering ell=0,1. For n>=2,

    ||P_ell A^n P_m|| <= C² exp(-ell(ell-1)-m(m-1)) ||A||^(n-2).

The n=1 matrix is supported on |ell-m|<=2 and has the same type of Gaussian decay with a smaller positive exponent. Summing the factorial exponential series gives Gaussian decay in both degrees for the kernel of S-I. Spherical harmonics are restrictions of homogeneous harmonic polynomials, whose growth on each compact subset of the complexified sphere is at most exponential in their degree times a polynomial normalization factor. Gaussian coefficient decay therefore makes the kernel series locally normally convergent on that complexification. In particular the real kernel is real analytic. The same argument applies to C.

Because A is real symmetric and RAR=A, S^T=S and R S^T R=S. This is reciprocity in the plane-wave indexing convention. Also R conjugation S R conjugation=S*, so J²=identity. Writing F=(2pi/(ik))(S-I) gives

    F-F*=i k/(2pi) F*F,

the usual unitary/optical operator identity in that normalization. Thus adding that identity does not repair the failed regularity implication.

This model is deliberately NOT physical. In fact F delta_d=0 would make it transparent to a plane wave, which no nonempty sound-soft obstacle can be: zero scattered far field would force scattered field zero, while the nowhere-zero incident plane could not vanish on the obstacle boundary. Accordingly this is a hostile test of an abstract proof step only. It supplies no actual obstacle pair, bounded component or source realization, and does not refute a stronger implication using those physical requirements.

## 6. Complete failed attempts and first open arrow

Attempt 1: use finite E_V to differentiate a physical eigenfield repeatedly and force a constant-coefficient annihilator. The first unsupported line is membership of the differentiated field in E_V; its boundary trace generally changes. This was rejected before use.

Attempt 2: use interior conjugation to obtain both delta_d and delta_(-d) as independently allowed pure planes. The first false omission is the smooth physical far-field correction in (3.5). The correct relation is (3.1)–(3.4).

Attempt 3: repair that omission by claiming a finite-dimensional COMPLETE incoming nullspace of a unitary reciprocal smoothing operator consists of smooth densities. Section 5 disproves that operator implication exactly, even when the L² kernel is zero. This failure is distinct from the root's separate S-invariance countertest.

Attempt 4: declare a multiply degenerate shell eigenvalue together with the full nonradiating signed layer to be sufficient for a physical second wall. Section 4 gives an exact shell with multiplicity at least three and both eigenfunction zero walls, while the actual same-unit-plane inner-ball response fails the outer whole-wall value condition in degree zero. The physical selected trace remains indispensable.

No attempted proof establishes the arbitrary physical exclusion. Exactly one first open arrow remains:

    Prove that the COMPLETE physically extendible normal-source image
    N_V(U_D^g|V), for a bounded global zero-free component of an actual
    fixed-plane field, cannot contain the selected g=delta_d;
    or realize that membership together with a complete second legal wall.

The nested criterion isolates this as q_A not in T_Sigma(E_V). Neither a generic position argument, a smooth-density kernel theorem, nor Section 5's abstract model decides that physical membership for arbitrary original obstacles. The next concrete analytic test is to identify a wall-dependent property of T_Sigma(E_V) that survives non-spherical mode coupling and distinguishes the actual q_A; there is no justified universal sign or regularity property in this packet.

## Reproduction and acceptance boundary

Read the original input, the named carrying proofs, and this complete derivation. Run exact_checks_v2.py with the installed interpreter named in COMMON_INPUT; its stdout checks the rational norm bounds and the complete polynomial cancellation in (4.1). The earlier exact_checks.py and its actual stdout are preserved; v2 strengthens that limited multiplication check. Neither is a numerical scattering certificate. All infinite-dimensional assertions have the analytic proofs above. No verifier was invoked by this worker, and no original theorem was submitted or claimed.
