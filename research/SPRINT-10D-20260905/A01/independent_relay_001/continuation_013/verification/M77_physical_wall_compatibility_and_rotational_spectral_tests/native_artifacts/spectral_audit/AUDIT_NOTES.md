# Independent audit of items 1–4

Run: `20260909T080955Z_2ee7ec0415d4`.

RH_MODE: `AUDIT_RH`. Allowed evidence: the current complete statement/proof packet and its stated instructions; no earlier verdicts or historical files were used. Requested model/effort: `gpt-6-astra` / `ultra`; effective backend: `UNVERIFIED`. This is a bounded helper audit, not the final verification output or a promotion of canonical state.

The `verify-sequential-statements` skill was read. The checks below follow the order of the proof. No mathematical error or gap was found in this delegated portion. The independent reconstructions below also record the potentially delicate steps that were checked and resolved.

## Assumptions and dependencies

The physical statements fix real k>0, unit d, incident field exactly exp(ik x·d), and an outgoing scattered field in a connected exterior containing the complement of a ball. A chamber is nonempty, bounded, connected and smooth, has closure compactly contained in that exterior, and has zero total-field trace on its entire boundary. The physical obstacle itself is not assumed rotationally invariant.

The auxiliary construction uses the real Dirichlet Laplacian in the axial invariant sector and then its two equatorial reflection sectors. Its eigenfunctions are interior auxiliary functions. A real differentiable eigenfunction/domain family at fixed k is assumed in the moment lemma, rather than obtained from a multiple-eigenvalue perturbation theorem.

Standard analytic dependencies are correctly scoped: the harmonic lift e^(kt)u(x) satisfies the four-dimensional Laplace equation because Δ_x u = -k²u; its real and imaginary parts are harmonic and analytic. Analytic continuation through overlapping balls gives unique continuation on a connected open domain. The positive Dirichlet form on H¹_0 of a bounded smooth domain has compact resolvent by the compact L² embedding. Restricting to a closed rotation/reflection sector preserves this form construction, compactness, and the min-max formula. Finite-dimensional complex unitary circle representations have simultaneous character decompositions; the real Laplacian's invariant complex eigenspace is the complexification of its real invariant eigenspace.

For outgoing angular derivatives, take a fixed enclosing sphere and apply Green representation outside it. For x=c+rω and y on that sphere, the outgoing fundamental solution has e^(ikr)/r times a smooth angular leading coefficient and an O(r^-1) relative remainder, uniformly after any fixed number of angular derivatives. Differentiating the compact-source kernel also in r gives (∂r-ik) of the angularly differentiated field = O(r^-2). The affine rotation generator is exactly an angular vector field in these coordinates. Therefore every fixed X^j u^s is both O(r^-1) and outgoing. No rotation of the occupied physical domain is involved.

## 1. `lem:constant_phase_forbidden`

If V=e^(iα)f with real f on a nonempty open subset, the real Helmholtz solution Im(e^(-iα)V) vanishes there and hence throughout connected G. At x=td, for all sufficiently large t, it is sin(kt-α)+O(t^-1). Taking t_j=(α+π/2+2πj)/k contradicts identically zero. Sign changes of f do not affect this argument, and no obstacle boundary condition is required. Checked without a source or prior-result premise.

## 2. `lem:rotational_wall_filter`

1. The zero trace and smoothness of U near the separated chamber put U|Ω in the complex Dirichlet k² eigenspace. It is nonzero, since otherwise analytic continuation in G would contradict its coefficient-one incident wave at infinity.
2. Rotations of Ω act unitarily on this finite-dimensional eigenspace. Their generator agrees with the local differential operator X, up to the harmless choice of representation sign. With M the actual finite set of character indices, P(X) annihilates U on Ω.
3. X is a globally defined affine Killing vector field, so [Δ,X]=0, and the same holds for P(X). Thus P(X)U solves Helmholtz at every point of G. Unique continuation makes it zero throughout G. This is a differential-operator argument; it does not require R_t(G)=G.
4. Xp=ik Lp, where L=(n×(x-c))·d is linear in x-c. By induction, X^j p/p is a polynomial with degree-j homogeneous part (ikL)^j: applying X to a polynomial preserves its degree, whereas multiplication by ikL raises it by one. Since P is monic, P(X)p/p has leading part (ikL)^N.
5. If n is not parallel to d, select v with (n×v)·d nonzero. Along x=c+tv, that polynomial has nonzero degree-N growth, while P(X)u^s=O(t^-1). Their sum cannot vanish. This proves n parallel to d even when the physical obstacle lacks symmetry.
6. In the parallel case Xp=0. If 0 is absent from M, P(0) is nonzero, contradicting P(0)p+O(r^-1)=0. If 0 is present, the displayed interpolation polynomial Q_0 equals one at zero and zero at every other character eigenvalue. Consequently Q_0(X)U has exactly the same incident coefficient one, has an outgoing remainder, and restricts to the invariant eigenspace on Ω.
7. The projected restriction cannot be zero by unique continuation. If the real invariant eigenspace had dimension one, its complexification would force this restriction to be a complex scalar times one real eigenfunction. The preceding constant-phase argument prohibits that. Thus its real dimension is at least two.

All assumptions are used with the stated scope. Neither global averaging through D nor rotational symmetry of D is hidden in the proof.

## 3. `lem:stable_near_ball_exclusion`

For a ball of radius R=α/k, separation gives the radial operator -v''+l(l+1)r^-2 v and the positive j_l zeros. The form comparison across l is legitimate on a common H¹_0(0,R) form domain: the one-dimensional Hardy inequality controls the r^-2 term. Increasing l increases every radial eigenvalue strictly, because the potential difference is bounded below by its positive coefficient divided by R².

The first j_1 zero α lies in (π,3π/2). On (0,π/2), tan(t)-t is strictly increasing from zero, so it has no positive zero; on (π/2,π), tan t is negative. On (π,3π/2), tan(t)-t increases from -π to infinity and has exactly one zero. The poles of tan are not zeros of j_1. Thus α is not an l=0 zero nπ. Every first radial mode with l≥2 is above the first l=1 mode, and every higher l=1 radial mode is above it. Hence the complete eigenspace at k² is exactly l=1, with a single invariant m=0 member.

For a rotation-equivariant diffeomorphism F, pullback identifies the invariant H¹_0 spaces exactly. The displayed energy and mass forms follow from the change of variables, and uniform C¹ closeness makes their Rayleigh quotients multiplicatively close. Min-max then controls the invariant eigenvalues, including their multiplicities. Choose an interval containing the single invariant ball eigenvalue and no adjacent one. The preceding and following ordered sector eigenvalues remain outside this interval for F close enough. At most one invariant eigenvalue, counted with multiplicity, can equal k². This contradicts the filter's required dimension at least two. The argument allows the physical obstacle to vary arbitrarily within its prescribed class.

## 4. `lem:invariant_multiplicity_countertest`

The axial invariant harmonics are the m=0 spherical harmonics. Equatorial reflection acts on them by (-1)^l, so the even and odd sectors correspond exactly to even and odd l. On the annulus, the transformed radial operators have common interval (a,1) and two zero endpoint values.

As a decreases to zero, zero extension and min-max give the lower bound by the ball sector eigenvalues. A radial cutoff at radius a, with gradient O(a^-1) supported in a volume O(a³), has O(a) energy error when multiplying any fixed smooth ball eigenfunction. Mass error tends to zero. These estimates are uniform on every fixed finite-dimensional span and preserve both symmetries. Therefore min-max gives the matching upper limit. There is no appeal to a numerically computed eigenvalue.

At the ball endpoint, the first two l=0 radial modes give π² and 4π². The first l=2 root is less than 2π because j_2 is positive near zero and j_2(2π)=-3/(2π)²<0. Thus λ_3^+(0)≤4π². The second j_1 zero is beyond 2π, from the tan(t)=t intervals and signs. The second j_3 zero is greater than that second j_1 zero by the strict radial comparison. Meanwhile j_3(2π)=1/(2π)-15/(2π)³>0, and j_3 is positive near zero. All its positive zeros are simple by ODE uniqueness. It therefore cannot have exactly one zero below 2π (which would reverse its sign), and it cannot have two (the second is already beyond 2π). Its first zero is consequently greater than 2π. Higher odd l have still larger first roots. Exactly one odd-sector eigenvalue lies below 4π² and none equals it, so λ_2^-(0)>4π². The strict small-a endpoint inequality follows from the established convergence.

At a=9/10 and w=1/10, min-max gives n²π²/w²+l(l+1) ≤ λ_(l,n) ≤ n²π²/w²+l(l+1)/a². Ordering of first radial modes in l is strict. The l=4 first radial even mode is below the smallest second radial even mode because 3π²/w²-20/a²>0; π²>9 already proves this. Thus the first three even eigenvalues are l=0,2,4 with n=1. Similarly 3π²/w²+2-12/a²>0 makes the first two odd eigenvalues l=1,3 with n=1. Therefore the opposite-sign parity gap is at least 20-12/a²=140/27>0. All rank comparisons, including possible interloping higher radial modes, are accounted for.

The axial stretch has the displayed pulled-back quotient with the common Jacobian canceled. Min-max bounds each sector eigenvalue between (1+ε)^-2 and one times its unstretched value. The two strict endpoint inequalities persist for one sufficiently small fixed ε>0. Smooth radial diffeomorphisms on a compact parameter interval away from a=0 establish continuity in a while preserving rotation and parity. The intermediate value theorem produces equal even and odd invariant eigenvalues. Reflection parity makes the associated real eigenfunctions independent.

The stretched domain is an analytic annulus between nonspherical homothetic ellipsoids. A continuous rotation preserving it preserves its outer boundary, whose distinct principal semiaxis forces the unique continuous rotation axis. Scaling coordinates by sqrt(λ)/k produces eigenvalue k² and does not purport to scale any physical scattering field. Its disconnected exterior is acknowledged; this first construction is auxiliary.

## 5. `lem:solid_torus_multiplicity_countertest`

Write f_a(t)=(t-a²)(1-t), so F_a=f_a(t)ρ² and H_a=t f_a(t). A positive F_a occurs only when a²<t<1 and ρ>0. The derivative H_a'=-3t²+2(1+a²)t-a² has one root below a² and one in (a²,1): it is negative at 0, positive at a², and negative at 1. Hence H_a has precisely one maximum on the relevant interval. Its maximum M(a)>0 is continuous, with a positive minimum on the compact parameter interval.

The displayed partial derivatives of F_a are exact. If z is nonzero at a positive critical point, ∂zF_a=0 forces f_a'=0 and then ∂ρF_a=2ρ f_a>0, impossible. If z=0, criticality reduces to H_a'=0. Thus M(a) is the only positive critical value. Every fixed 0<ε<min M(a) gives a compact regular polynomial level boundary, hence a smooth real-analytic surface.

At fixed t, the superlevel condition is sin²θ>ε/H_a(t). The radii with H_a(t)>ε form one interval. Over that interval, the allowed θ form one interval centered at π/2; its width tends to zero at both ends. This describes a meridian disk whose smooth boundary is ensured by regularity. It is entirely away from the rotation axis. Revolving it gives a solid torus, equivalently the product of this meridian disk with the azimuthal circle.

The complement really is the strict sublevel F_a<ε: regularity ensures that every level point is approached from the superlevel side. Any strict-sublevel point can move at fixed radius toward one of the polar axes by decreasing sin²θ. If H_a(t)>ε, it already lies in an excluded cap and remains there. If H_a(t)≤ε, decreasing sin²θ also remains in the strict sublevel; when H_a(t)=ε the excluded equatorial level point is not an initial exterior point. At radii outside the annulus the factor H_a is nonpositive and there is no obstruction. Along the axis F_a=0, so the path continues to infinity. This proves connected exterior, including escape from the apparent central hole.

For the capacity/convergence step, the cylindrical logarithmic cutoff has |∇χ_δ|=1/(ρ log(1/δ)) on δ²<ρ<δ. Its squared gradient integral in a fixed bounded cylinder is C/log(1/δ), which tends to zero. The support of 1-χ_δ has volume tending to zero. Multiplication by a fixed smooth compactly supported annular function therefore converges in H¹. Smooth approximation of the radial cutoff preserves separation from the axis; rotation averaging and signed reflection projection preserve the desired sector and compact support. For every fixed finite family of such approximants, F_a has a positive minimum on their supports, so they belong to H¹_0(Ω_(a,ε)) for all sufficiently small ε. Their Gram and energy matrices converge, giving the min-max upper bound; Ω_(a,ε)⊂A_a gives the lower bound. This proves endpoint sector eigenvalue convergence without assuming the removed axis has positive thickness or retaining a sealed annular obstacle.

One ε can be chosen to retain both strict endpoint inequalities and remain below min M(a). For this fixed ε, the full family of boundaries is a compact regular parameterized level set. Thus |∇F_a| has a uniform positive lower bound near those boundaries. The stated velocity V_a solves ∂aF_a+∇F_a·V_a=0 there. An invariant cutoff and its local parameter flows transport the boundaries and domains equivariantly, preserve reflection sectors, and give C¹-continuous pullback energy/mass forms. This proves continuity of the ordered sector eigenvalues. The parity crossing and independent real invariant eigenfunctions follow as in the annulus construction.

Finally the centroid is the origin by axial rotations and equatorial reflection. Every rotation axis preserving this positive-volume bounded domain passes through its centroid. Two nonparallel such axes through zero generate SO(3), which would force any nonempty radial orbit to include a point on the excluded z-axis. This contradiction excludes every nonparallel continuous rotation axis. Scaling and rotating to prescribed k,d preserve the asserted geometry and multiplicity. This is solely an interior spectral construction.

## 6. `lem:shape_moment_test`

Under the expressly assumed differentiability, the Eulerian derivative f' satisfies (Δ+k²)f'=0 inside the initial domain. Differentiating the zero trace gives f'=-s∂νf because all tangential derivatives of the zero boundary trace vanish. Green's second identity with any real initial k² Dirichlet eigenfunction v gives 0=-∫f'∂νv=∫s(∂νf)(∂νv). No eigenvalue branch is asserted to exist through a multiple eigenvalue.

On the first l=1 ball cluster, the basis j_1(kr)ω_i has normal traces cω_i with one common nonzero c; the zero α is simple. A boundary-area factor R² and c² cancel from the zero moment constraints. If two independent real eigenfunctions persist, their two independent coefficient vectors lie in the kernel of M_ij=∫sω_iω_j.

For s=ω_1ω_2ω_3, every integrand has odd total degree five, so its antipodal sphere integral is zero. For s=(15ω_3²-3)/2, coordinate reflections eliminate off-diagonal entries. The diagonal normalized moments are (15/15-3/3)/2=0 for i=1,2 and (15/5-3/3)/2=1 for i=3. These verify the asserted zero and diag(0,0,1) matrices analytically. The finite rational script is unnecessary as a proof premise.

## Scope and first unsupported implication

There is no first unsupported mathematical line in the delegated items 1–4 or their core proofs. The stated inability to realize any entire auxiliary boundary by a physical coefficient-one plane-plus-outgoing field is a preserved limitation, not a defect in these scoped claims. The necessary moment constraints do not prove actual eigenfunction persistence, and auxiliary invariant multiplicity does not prove physical realizability. No finding here resolves either original unrestricted alternative.

## Reproducibility

This audit uses the supplied formulas and the analytic derivations above. No eigenvalue solver, floating-point output, finite arithmetic certificate, imported historical verification, or external paper was a premise. No runtime/package installation or source modification was performed. The only new file is this helper note inside its authorized run subdirectory. Native statement-check records are appended separately for root's final synthesis.
