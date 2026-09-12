# Joint physical equations for arbitrary obstacle pairs

phase_id=phase_002; execution_id=resume_003. Status: AUTHOR_DERIVED / NOT_FRESH_VERIFIED. These derivations concern the full smooth physical class, including disconnected obstacles and crossing/nonnested pairs. They are not a proof of original injectivity. The separate native pass in scoped_rank_one does not certify this document.

## Hypotheses, conventions and dependencies

Fix k0>0 and two admissible obstacles of the original statement. An angular distribution g defines the entire incident solution v_g(x;k)=<g,exp(ikx·omega)>. Let U_j,g(k) be its physical sound-soft total field, and let F_j(k) be the far-field operator in the normalization u^s=exp(ikr)F_jg/r+O(r^-2). Put S_j(k)=I+ik F_j(k)/(2pi). These are the actual lossless scattering operators. Their kernels off the identity are smooth, and their L² unitarity extends algebraically to distributions.

We use unique solvability of the smooth exterior Dirichlet problem, Rellich uniqueness, analytic unique continuation, smooth dependence on real k>0, and the compactness of H_0^1(C) into L²(C) for bounded open C. The first facts follow from exterior elliptic Fredholm theory and uniqueness; no nonresonance assumption on the *interior* Dirichlet spectrum is required. Smooth dependence follows by locally differentiating the invertible exterior boundary-value operator; the real axis contains no outgoing homogeneous exterior Dirichlet solutions. These are direct-problem dependencies, not fixed-incidence inverse uniqueness.

The primary normalization source read in this run is Albicker–Griesmaier 2020, Section 2, DOI 10.1088/1361-6420/ab98a3, paper_id=Albicker-Griesmaier-2020, arXiv id not supplied. Its far field is 4pi F_j. The finite-exception monotonicity theorem is NOT used in the derivations below.

## 1. A finite-dimensional physical interface, without a nesting assumption

Choose R large enough that both obstacles lie strictly inside B_R, and eta>0. Let Q_j=B_R\closure(D_j), Sigma=boundary(B_R). For h in C-infinity(Sigma), solve

    (Delta+k0²)u_j=0 in Q_j,
    u_j=0 on boundary(D_j),
    partial_r u_j-i eta u_j=h on Sigma,
    A_j h=u_j|Sigma.

The truncated domains Q_j are connected: any path in the connected full exterior can have its excursions outside the containing ball replaced by paths in its empty spherical collar. Robin uniqueness follows by taking the imaginary part of Green's identity, which gives u_j=0 on Sigma for homogeneous data; then its normal derivative is zero there and unique continuation gives zero on Q_j. The usual elliptic Fredholm alternative provides existence and smoothness for smooth h.

Let T_ext be the outgoing exterior DtN operator of the sphere, and set

    K_R=ker(A_1-A_2) on C-infinity(Sigma),
    B_j=I-(T_ext-i eta)A_j,
    P_R g=(partial_r-T_ext)v_g|Sigma.                 (1)

For h in K_R, both fields have the same Dirichlet trace t and normal trace h+i eta t on Sigma. Unique continuation identifies them in the portion of the unbounded common exterior inside B_R.

### Filled mismatch and the finite-dimensional injection

Let E be the unbounded connected component of G_1 intersect G_2. Define Omega_j=G_j\closure(E). If D_1 differs from D_2, one Omega_j has a nonempty component C: a point in the interior of one obstacle but outside the closure of the other belongs to such a set. Such a point exists because a smooth domain is the interior of its closure. Fix one such j and C. It is bounded, but its boundary need not be Lipschitz, and no such regularity is assumed.

For h in K_R the restriction u_j|C solves Helmholtz and is continuously zero on all of boundary(C). At its own obstacle boundary this is its Dirichlet condition. At a point of boundary(C) inside G_j, the unbounded common exterior approaches the other obstacle boundary; equality there with the other field and continuity give zero. Points shared by both obstacle boundaries also have zero trace. These alternatives exhaust boundary(C), since boundary(E) lies in the union of the two obstacle boundaries.

The restriction belongs to H_0^1(C) even for a non-Lipschitz C. It lies in H^1(C) and is continuous on its compact closure. Apply the radial soft truncation u_epsilon=(1-epsilon/|u|)_+ u. The Lipschitz composition has uniformly controlled gradient, converges to u in H^1(C), and its support is a compact subset of C because u is continuous and vanishes on boundary(C). Each u_epsilon is approximable by interior smooth functions, hence u is in H_0^1(C). This avoids a tacit trace theorem on a crossing boundary.

Consequently h maps linearly to a member of

    E_k(C)={z in H_0^1(C): -Delta z=k0² z weakly in C}.

The map is injective: if its value is zero, unique continuation on connected Q_j gives u_j=0 and then h=0. The bounded-domain Dirichlet Laplacian has compact resolvent by the compact embedding of H_0^1(C), so E_k(C) is finite-dimensional. We have proved

    dim K_R <= dim E_k(C) < infinity.               (2)

This does not say K_R has dimension at most one. T1 gives a concrete case where the bound is one; arbitrary mismatch eigenvalues can have larger multiplicity.

### The exact physical compatibility equation

For an angular distribution g, equality of the physical far fields is equivalent to

    there exists h in K_R such that B_1 h=P_R g.    (3)

For the forward direction, equal scattered far fields give common exterior fields by Rellich. Take the actual outer impedance h. The outgoing scattered trace satisfies partial_r u^s=T_ext u^s, yielding (3).

Conversely let (3) hold. On Sigma, set the outgoing scattered Dirichlet trace equal to t-v_g, where t=A_1h=A_2h. Equation (3) is exactly equality of its outgoing normal trace T_ext(t-v_g) with (h+i eta t)-partial_r v_g. Thus it glues with each interior solution with matching Dirichlet and Neumann traces. Each glued field is the same prescribed entire incidence plus an outgoing scattered field, vanishes on its own complete obstacle boundary, and solves Helmholtz weakly and hence smoothly across Sigma. Exterior uniqueness identifies both as physical solutions. Their outgoing exterior portions agree, so their full far fields agree.

Both maps needed here are injective on the indicated spaces. B_1 h=0 for h in K_R glues a zero-incidence outgoing homogeneous solution and forces h=0. P_Rg=0 glues the entire field v_g to an outgoing exterior with equal Cauchy data; the entire-outgoing uniqueness lemma forces v_g=0, and injectivity of the angular Fourier transform gives g=0.

### Exact incoming moment system

Let h_1,...,h_N be a basis of K_R and f_a=B_1h_a. With spherical harmonics normalized in L²(S²), let g_lm=<g,conjugate(Y_lm)> and use the same angular coefficients for functions on Sigma. The spherical Wronskian gives

    (P_Rg)_lm=-4pi i^(l+1) g_lm/[k0 R² h_l^(1)(k0 R)].       (4)

Indeed v_g has radial coefficient 4pi i^l j_l(kr)g_lm, the outgoing DtN has multiplier k h_l'/h_l, and j_l h_l'-j_l' h_l=i/(kr)². Define the numerical coefficients

    c_a,lm= -k0 R² h_l^(1)(k0R)/(4pi i^(l+1)) (f_a)_lm.

For this fixed physical pair the original single plane wave has equal far fields if and only if the finite-unknown, infinitely constrained system

    sum_a z_a c_a,lm=conjugate(Y_lm(d)) for every l,m          (5)

is solvable. This is not a finite-source ansatz: the h_a come from the full two-obstacle PDE. Individual sequences c_a need not have polynomial growth; smooth f_a alone does not make them distributions after the factorially growing inverse multiplier. Only a combination satisfying all of (5) is asserted to have the required angular meaning.

If (5) is inconsistent, finitely many rows already witness that inconsistency. To prove this, choose a finite maximal independent set of coefficient rows in C^N. If the augmented rank never exceeds the coefficient rank, all other right-hand sides obey the same relations, so solving those finitely many independent equations solves every row. The contrapositive gives a finite witness. This is a fixed-pair statement, not a uniform bound or a numerical certificate for all shapes.

## 2. The actual resonant PDE projection is not absent

Choose a real orthonormal basis e_1,...,e_m of E_k(C). For the fixed physical obstacle D_j define smooth angular functions

    beta_a(omega)=integral_C U_j,delta_omega(x) e_a(x) dx.

Smoothness follows from smooth dependence of the direct solution on angular incidence on bounded sets. For any angular distribution g in the physical difference kernel,

    U_j,g|C=sum_a <g,beta_a> e_a.                  (6)

This follows from the eigenfunction assertion already proved and pairing under the integral. Its resonant coefficient vector is nonzero for every nonzero such g, by the injection argument. Pairings against Dirichlet eigenfunctions with eigenvalues different from k0² vanish by the two weak eigenvalue equations. In particular strictly negative eigenmodes of -Delta-k0² cannot detect this nonzero resonant field.

For a hypothetical single-atom counterpair, (6) says explicitly

    (beta_1(d),...,beta_m(d)) is not zero.          (7)

Thus orthogonality to these *actual resonant* exceptions is not a consequence of null far field; it would eliminate the very physical mode that null far field forces. A method demanding that orthogonality needs an additional single-atom-specific theorem. Spectral orthogonality to nonzero eigenfunctions of a compact angular operator supplies no such theorem.

Time reversal also makes the multiplicity issue precise. The physical kernel is preserved by Cg=J conjugate(S_jg), with J antipodal. To derive this directly, let f=F_jg and put r=-ik0/(2pi) J conjugate(f). The entire Herglotz field v_r has incoming coefficient conjugate(f), so conjugate(u_j,g^s)-v_r is outgoing. Thus conjugate(U_j,g) is the physical total field for J conjugate(g)+r=J conjugate(S_jg). For a common far field f this new incidence is the same for both obstacles. The incoming coefficient calculation uses c=2pi/(ik0): the incoming coefficient of v_r is -c Jr=conjugate(f); the smooth angular f gives the usual uniform radiation asymptotics. This proves the assertion without treating the supplied candidate bridge as an accepted theorem. For g=delta_d its partner is delta_-d minus a smooth far-field term. These two distributions are linearly independent because their singular supports differ. Hence a single-atom counterpair would require dim K_R>=2. This excludes rank-one physical interfaces but leaves arbitrary higher-multiplicity configurations open. No fixed bound on spectral multiplicity is part of the original hypotheses.

## 3. Subtracting BOTH differentiated physical Green identities

Here vary the auxiliary parameter k locally while holding each obstacle and angular density fixed; measured equality is assumed only at k0. Define the relative scattering operator in this document by

    R(k)=S_2(k)* S_1(k).

The order is intentional. Let g,h belong to ker(F_1(k0)-F_2(k0)) on distributions. Define T_j,g to be U_j,g(k0) on G_j and zero inside D_j. Then the following exact identity is obtained:

    (1/i)<R'(k0)g,h>
      = k0²/(4pi²) integral_R3
          [T_1,g conjugate(T_1,h)-T_2,g conjugate(T_2,h)] dx.       (8)

The bracket has compact support because both field pairs agree in E. It must be integrated as a difference; the two separate all-space integrals would generally diverge. This convention also includes bounded common-exterior cavities for crossing or disconnected configurations.

### Proof of (8)

Differentiation gives (Delta+k0²)U'_j,g=-2k0 U_j,g and U'_j,g=0 on its obstacle boundary. Green's identity on Q_j with conjugate(U_j,h) yields

    integral_Sigma [U'_j,g partial_r conjugate(U_j,h)
                    -partial_r U'_j,g conjugate(U_j,h)]
      =2k0 integral_Qj U_j,g conjugate(U_j,h).       (9)

The inner-boundary terms vanish by the complete Dirichlet conditions. Subtract the identities for j=1 and j=2. The unprimed fields and their normal derivatives are common on Sigma. The difference W'=U'_1,g-U'_2,g is a homogeneous outgoing solution in the common exterior at k0, with far field a=(F_1-F_2)'(k0)g: the incidence derivatives cancel, and differentiating the radiation exponential produces no extra term because the unprimed scattered difference is identically zero there at k0.

For any outgoing W with far field a and physical U_2,h, the outer Wronskian is

    integral_Sigma [W partial_r conjugate(U_2,h)
                    -partial_r W conjugate(U_2,h)]
      =4pi<a,S_2 h>.                               (10)

For smooth angular h this follows directly from stationary phase: with c=2pi/(ik0), the outgoing coefficient of U_2,h is c S_2h and its incoming coefficient is -c Jh. The outgoing/incoming conjugate cross terms have zero leading Wronskian; the outgoing/outgoing conjugate term is -2ik0 conjugate(c)<a,S_2h>=4pi<a,S_2h>. All lower-order terms vanish in the limit. The Wronskian is independent of the enclosing radius by Green's identity. For distribution h, approximate h by smooth angular data. Both sides of the exact finite-sphere identity are continuous in the distribution topology, since direct fields on the fixed sphere and the far-field adjoints involved are smooth angular kernels. This proves (10) without assuming an L² norm bound for a single atom.

Equations (9)-(10) give

    4pi<(F_1-F_2)'g,S_2h>
      =2k0 integral_R3 [T_1,g conjugate(T_1,h)-T_2,g conjugate(T_2,h)].

Finally unitarity and (S_1-S_2)g=0 at k0 imply

    R'(k0)g=ik0/(2pi) S_2* (F_1-F_2)'(k0)g.

This identity follows by differentiating S_2* S_2=I; the derivative of the prefactor ik/(2pi) multiplies the zero vector (F_1-F_2)g. Combining the last two equations proves (8), including the constant and sign.

### Consequences and exact failure

For nested D_1 strictly inside D_2, the right-hand side is k0²/(4pi²) times the annular Gram form integral_(D2\closureD1) U_1,g conjugate(U_1,h). It is positive definite on the physical kernel: a zero diagonal integral would force the field to vanish on an open set and hence force g=0. In particular the supplied T1 g0 yields a strictly positive diagonal value in (8), although its two far fields agree exactly at k0. The explicit l=0 sphere check in EXACT_HOSTILE_TESTS.md independently checks the normalization.

For general nonnested pairs the signed form in (8) remains valid, but no positivity is inferred. A positive crossing form at a resonance does not exclude a resonance at one prescribed frequency; it describes how the relative operator moves away from it. Differentiating equality at a single frequency as an equality in a neighborhood would be false, as the exact standing-wave and sphere tests show.

## First general physical implication still missing

For every distinct admissible pair, prove that the *actual PDE-generated* incoming moment system (5) is inconsistent at the prescribed d. Equivalently, prove P_R delta_d is not in B_1 K_R. The equations above reduce this to the joint physical resonant subspace and preserve both reproduction conditions and outgoingness, but do not prove the exclusion when dim K_R>=2.

A useful next mathematical action is to derive an identity among the incoming moments of two linearly independent real physical resonant modes that is incompatible with the spherical evaluation sequence conjugate(Y_lm(d)). It must include the smooth radiation correction in time reversal and survive the rank-one standing-wave tests. An arbitrary finite-dimensional subspace, negative-spectrum estimate, generic interior eigenfunction, or finite-source representation cannot supply that identity.

## Reproducibility

All operators and sign conventions are defined above. The fixed-pair reduction uses actual smooth Robin solutions, so it is independent of any finite representation of sources. The frequency identity is a symbolic Green-identity derivation; EXACT_CHECKS.py checks its displayed sphere constant. Native search outputs and primary PDFs/text are retained in the paths listed in PRIMARY_EXCEPTION_AUDIT.md. None of this document has been submitted as a completed proof of the original target.
