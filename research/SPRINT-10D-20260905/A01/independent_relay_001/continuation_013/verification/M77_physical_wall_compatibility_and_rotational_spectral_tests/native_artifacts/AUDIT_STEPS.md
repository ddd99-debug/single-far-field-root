# Complete sequential mathematical verification

Run: 20260909T080955Z_2ee7ec0415d4

RH_MODE=AUDIT_RH. Requested model and reasoning: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

The frozen current task packet is INPUT_PACKET_SNAPSHOT.md. The root reconstruction below follows the supplied mathematical order. Parallel supporting audits are separately labeled; their agreement is not a proof premise. All deductions below were checked against the stated hypotheses.

## 1. Definitions and dependency boundary

1. Extracted the coefficient-one plane wave, real k>0, unit d, bounded smooth D, connected G, and positive chamber separation exactly as stated. No symmetry of D is assumed.
2. Since closure(Ω) is compact in G, analytic U is smooth on a neighborhood of closure(Ω); its zero trace is the ordinary H1_0 trace on a smooth bounded domain.
3. The invariant space is a REAL eigenspace; complexification is used only for Fourier characters and the complex physical solution. Total multiplicity and invariant multiplicity are kept distinct.
4. All annulus/torus/scaling and spherical-control fields are explicitly auxiliary; neither is silently identified with U_D.

Status: checked. Critical errors: none. Gaps: none.

## 2. Standard foundation 1: Helmholtz analyticity and unique continuation

1. For a weak (Δ_x+k²)u=0, W(x,t)=e^(kt)u(x) has Δ_(x,t)W=e^(kt)(Δ_xu+k²u)=0 distributionally. Weyl regularity and local harmonic power-series expansion imply W, hence u, is analytic.
2. Apply this to real and imaginary parts (k real). An analytic function zero on a nonempty open subset of a connected open domain is zero everywhere there.
3. For the later zero-Cauchy-trace argument, extending the solution by zero across a smooth local patch produces no boundary delta or derivative-of-delta terms when both traces vanish; the same lift applies.

Status: checked. Critical errors: none. Gaps: none.

## 3. Standard foundation 2: sector spectral theory

1. The form a(u,v)=∫∇u·∇v on H1_0 is densely defined, closed, and positive. Bounded-domain Poincare coercivity and Rellich compact embedding give a positive self-adjoint Dirichlet operator with compact inverse/resolvent.
2. The variational infimum over j-dimensional subspaces counts repeated eigenvalues. On a rotation/reflection sector, averaging projections preserve H1_0 and commute with both energy and mass; restrict the form to that closed sector.
3. Finite-dimensional eigenspaces consist of smooth real eigenfunctions up to the smooth boundary. Their complexifications contain the complex Helmholtz Dirichlet functions used subsequently.

Status: checked. Critical errors: none. Gaps: none.

## 4. Standard foundation 3: outgoing angular derivatives

1. Choose a sphere centered at the given c containing D. Green representation of u^s uses its smooth Cauchy densities on that sphere and the outgoing fundamental solution Φ=e^(ik|x-y|)/(4π|x-y|).
2. For x=c+rω and y on the fixed sphere, |x-y|=r-ω·(y-c)+O(r^-1), uniformly with every fixed number of angular derivatives. Expanding Φ and its y-normal derivative yields e^(ikr)/r times a smooth angular coefficient plus O(r^-2). Radial differentiation gives the corresponding Sommerfeld remainder.
3. The generator X=(n×(x-c))·∇ is purely angular relative to c, with bounded smooth angular coefficients; therefore each fixed X^j u^s remains O(r^-1), solves Helmholtz, and is outgoing. An arbitrary Cartesian derivative with an unaccounted growth factor is not substituted.

Status: checked. Critical errors: none. Gaps: none.

## 5. Standard foundation 4: finite circle characters

1. Pullback by a rotation preserving Ω preserves the L2 inner product and the Dirichlet form, hence acts unitarily on each finite-dimensional complex eigenspace.
2. A commuting family of unitary matrices has common orthogonal eigenspaces; on each one a continuous scalar homomorphism S1→S1 is e^(imt), m∈Z.
3. Its differentiated generator has eigenvalues im up to the pullback convention. Choosing the convention corresponding to X yields the displayed polynomial; reversing it merely replaces M by -M.

Status: checked. Critical errors: none. Gaps: none.

## 6. lem:constant_phase_forbidden

1. Im(e^(-iα)V) solves real Helmholtz, so local constant phase gives its vanishing throughout connected G.
2. Since G contains the complement of a ball, x=td belongs to G for all sufficiently large t. Outgoing v there is O(t^-1).
3. At t_j=(α+π/2+2πj)/k>0, sin(kt_j-α)=1. The O(t_j^-1) term tends to zero, contradicting vanishing. No boundary hypothesis or obstacle symmetry is needed.

Status: checked. Critical errors: none. Gaps: none.

## 7. lem:rotational_wall_filter

1. U restricted to Ω is a nonzero Dirichlet k² eigenfunction: an identically zero restriction would contradict unique continuation and |p|=1 versus u^s=O(r^-1). The finite eigenspace therefore has a nonempty finite set M of rotation characters.
2. P(X) annihilates that eigenspace. The commutator [Δ,X]=0 follows because the coefficient derivative matrix is skew-symmetric and its contraction with the symmetric Hessian is zero; Δ of the affine coefficients is zero. Thus P(X)U solves Helmholtz locally on all G even if global rotations leave G.
3. Unique continuation extends P(X)U=0 from Ω to connected G.
4. If n is not parallel to d, L(x)=(n×(x-c))·d is a nonzero linear functional of x-c. In X(pQ)=p(XQ+ikLQ), XQ does not increase polynomial degree; induction gives leading term (ikL)^N for monic P of degree N. Along a ray where L(v)≠0 it grows as t^N, whereas P(X)u^s=O(t^-1). Contradiction.
5. For n parallel to d, Xp=0. If zero is absent from M then P(0)≠0 and P(0)p+O(r^-1)=0 is impossible.
6. Q0(0)=1 and Q0(im)=0 for nonzero m in M. V=Q0(X)U is defined locally on all G, has the SAME coefficient-one p and an outgoing remainder, and its restriction to Ω is the invariant projection.
7. V cannot vanish on Ω. If dim_R E0=1, its complexification consists of complex scalars times one real eigenfunction, making V constant-phase locally and contradicting the preceding lemma. Thus real invariant dimension is at least two.
8. Chamber rotational symmetry is used only for the finite eigenspace representation. No global rotational continuation or averaging through D occurs.

Status: checked. Critical errors: none. Gaps: none.

## 8. lem:stable_near_ball_exclusion

1. For the ball, regular separated radial functions v=r f_l satisfy -v''+l(l+1)r^-2 v=λv with Dirichlet endpoints. Hardy's inequality gives the common H1_0 radial form domain; regularity at zero selects spherical Bessel j_l, excluding singular solutions.
2. For l'>l the added potential is ≥[l'(l'+1)-l(l+1)]/R²>0, so every fixed radial index increases strictly by min-max.
3. j1(t)=0 means sin t-t cos t=0 for t>0. On (0,π/2), tan t-t has derivative tan²t>0 and no positive zero; on (π/2,π), tan t<0. On (π,3π/2) it increases from -π to +∞, giving the unique first α. Thus π<α<3π/2 and α is not an l=0 root nπ.
4. All l≥2 first roots exceed α and subsequent l=1 roots do too; the entire k² ball eigenspace has l=1 only. Its axial invariant part has the single m=0 harmonic.
5. Equivariant pullback preserves the exact invariant function space. Uniform C1 proximity of DF to I bounds both pulled-back energy and mass by factors 1±ε; their Rayleigh quotients have factors (1±ε)/(1∓ε).
6. Use neighboring invariant eigenvalues to choose a fixed gap around k². The finite set below stays below the gap, the next stays above, and ordering handles every higher eigenvalue. At k² the invariant dimension is therefore at most one in a sufficiently small C1 neighborhood.
7. The contradiction uses item 1 for any physical D, whose size and symmetry do not enter these form bounds.

Status: checked. Critical errors: none. Gaps: none.

## 9. lem:invariant_multiplicity_countertest

1. On A_a, axis-invariant harmonics have m=0; under z→-z, the Legendre factor has parity (-1)^l. Thus even and odd l give the two stated orthogonal real sectors and radial operators H_l on (a,1).
2. As a↓0, extension by zero gives the ball lower variational bound. Cutting off a finite ball-eigenfunction family in r<2a costs O(a) energy because |∇χ|=O(a^-1) on volume O(a³); mass error tends to zero. The cutoff preserves both sectors and is uniform on a finite span. This proves each indexed-sector eigenvalue limit.
3. Ball even sector: l=0 radial modes at π² and 4π² plus a first l=2 mode below 4π² give λ3+≤4π². The j2 expression is positive near zero and negative at 2π, ensuring such a zero.
4. Ball odd sector: first l=1 root <2π, second >2π from the signs and monotonicity of tan t-t between its poles. Fixed-index radial comparison puts the second j3 zero above the second j1 zero. j3(2π)=(2π)^-1-15(2π)^-3>0 and j3 is positive near zero. All positive zeros are simple by ODE uniqueness, so with at most one possible zero before 2π it actually has none. Higher odd l first roots are larger. Hence λ2->4π².
5. The two limits produce a small a0>0 with λ3+(a0)<λ2-(a0).
6. At a1=9/10, min-max sandwiches λ_l,n between n²π²/w²+l(l+1) and n²π²/w²+l(l+1)/a1². Every second radial mode is above the relevant first modes: even gap >2700-2000/81>0, odd gap >2700+2-1200/81>0. Monotonicity in l identifies ranks l=0,2,4 for even and l=1,3 for odd.
7. The parity difference at a1 is at least 20-12/a1²=140/27>0.
8. Axial stretch Tε preserves parity and axial invariance. Jacobians cancel in the quotient, and the longitudinal energy coefficient is (1+ε)^-2. Multiplicative min-max bounds preserve both strict endpoint signs for one sufficiently small ε>0.
9. Radial equivariant smooth diffeomorphisms on a∈[a0,a1] give locally C1-continuous forms and eigenvalues. The intermediate value theorem makes the two ordered real-sector eigenvalues equal at one a*. Opposite parities force independent eigenfunctions.
10. The stretched annulus has two homothetic nonspherical ellipsoid boundaries and the sole continuous rotation axis is their distinct principal axis. It is bounded, connected, and analytic; no connected exterior is claimed for this annulus. Scaling by sqrt(λ)/k transforms only its interior eigenvalue λ to k².

Status: checked. Critical errors: none. Gaps: none.

## 10. lem:solid_torus_multiplicity_countertest

1. For t≥0, F_a=(t-a²)(1-t)ρ²>ε>0 implies a²<t<1 and ρ>0. H_a(t)=t(t-a²)(1-t) has H_a'(a²)>0 and H_a'(1)<0; its concave quadratic derivative has exactly one zero in (a²,1), yielding a strict maximum M(a)>0 continuous in a.
2. For ρ>0, ∂zF=2zρ²(1+a²-2t) and ∂ρF=2ρ[(t-a²)(1-t)+ρ²(1+a²-2t)]. If z≠0 and ∂zF=0, ∂ρF>0. At z=0, positive criticality is H_a'=0. Axis points have F=0. Hence every 0<ε<min_a M(a) is a regular positive level, compact in a fixed shell, with analytic boundary.
3. Coordinates (t,θ) on ρ>0 are a smooth coordinate map. H_a>ε is one interval (t-,t+); the θ-section is one centered interval in (0,π), collapsing at its endpoints. The meridian region is a disk; regularity removes endpoint cusps. Revolving this disk away from the axis produces an embedded solid torus.
4. The strict exterior is {F_a<ε}: each such point can decrease sin²θ at fixed t to reach the axis without crossing F=ε (outside the annulus the product is nonpositive). Points at t=t± that belong to the strict sublevel already avoid the equator. The axis lies entirely in the exterior and reaches infinity. Thus the whole exterior is connected.
5. The cylindrical logarithmic cutoff vanishes for ρ≤δ² and equals one for ρ≥δ. Its energy in a fixed finite cylinder is O(1/log(1/δ)); its exceptional volume tends to zero. Multiplication of a smooth compactly supported annulus function therefore tends to the function in H1. Smooth approximation away from the axis and parity/rotation averaging retain the sectors.
6. Approximate a finite low-eigenspace span first, then choose one ε small enough that all approximate supports satisfy F_a>ε. Min-max plus inclusion yields convergence of each fixed sector eigenvalue to the annular one at each endpoint. One ε preserves both strict endpoint signs simultaneously.
7. At that ε, compactness of the parameterized boundary union and regularity give a uniform positive gradient bound. The field V_a=-(∂aF_a)∇F_a/|∇F_a|² near the boundary satisfies ∂aF_a+∇F_a·V_a=0. A symmetric smooth cutoff yields flows mapping the domains locally, preserving both sectors; pulled-back form bounds imply eigenvalue continuity.
8. Intermediate value again gives equality of λ3+ and λ2- and hence two independent real invariant eigenfunctions.
9. The centroid is the origin by axial rotations and equatorial reflection. Any continuous rotation symmetry fixes the centroid, so its axis contains the origin. Two nonparallel rotation generators and their Lie bracket span so(3), so such symmetries would imply SO(3) invariance. A nonempty radial open set contains points on the z-axis, whereas this torus omits the entire axis. Therefore no nonparallel continuous axis exists.
10. Uniform scaling by sqrt(λ)/k and rotation onto d preserve torus topology, boundary analyticity and connected exterior, and set the eigenvalue to k². No outgoing extension or physical realization is inferred.

Status: checked. Critical errors: none. Gaps: none.

## 11. lem:shape_moment_test

1. Under the assumed differentiable domain/eigenfunction family at fixed k, the Eulerian derivative obeys (Δ+k²)f'=0 in Ω and trace f'=-s∂νf. This is conditional and does not assert that a multiple eigenvalue admits a differentiable branch.
2. Green's identity against a real initial Dirichlet eigenfunction v gives 0=-∫f'∂νv=∫s(∂νf)(∂νv). No eigenvalue-derivative term occurs because k is fixed.
3. For the first l=1 ball modes, choose real basis with normal traces cωi. c≠0 by simplicity of the radial zero; the factor c²R² does not affect the zero moments. Two independently persisting modes give two independent vectors in the nullspace of M.
4. Cubic s=ω1ω2ω3 makes every sωiωj odd under the antipodal map, so M=0. With s=(15ω3²-3)/2, diagonal normalized moments are (15/15-3/3)/2=0,0 and (15/5-3/3)/2=1. Reflections kill off-diagonals.
5. The monomial average formula is the three-dimensional sphere beta-integral with (-1)!!=1. Vanishing moments provide a necessary first-order test only; no nonlinear persistence claim is made.

Status: checked. Critical errors: none. Gaps: none.

## 12. lem:exact_added_obstacle_bridge

1. Positive separation of compact smooth boundaries follows from closure(Ω) compact in G. D∪Ω is bounded open with disjoint-union smooth boundary, and it is distinct because Ω is nonempty and disjoint from closure(D). Its exterior is connected by the explicit additional hypothesis.
2. Restrict U_D to that exterior. It solves Helmholtz, has zero traces on both boundary parts, and still equals the SAME incident p plus the SAME outgoing scattered field near infinity.
3. For uniqueness, an outgoing zero-Dirichlet difference has real ∫(|∇w|²-k²|w|²), hence zero imaginary outer flux. Its large-sphere flux tends to k∫|w∞|²; therefore w∞=0. Expand the outgoing solution beyond a sphere in spherical harmonics: zero far-field coefficient sets every Hankel coefficient to zero (an independent proof of the required Rellich implication). Unique continuation on connected exterior then gives w=0.
4. Consequently physical far fields agree in the original fixed k,d and amplitude normalization. The existence of a physical chamber remains explicitly unproved and is not a gap in this conditional statement.

Status: checked. Critical errors: none. Gaps: none.

## 13. Supporting derivation: Scope and hypotheses

1. Σ is a compact connected embedded smooth surface without boundary contained in connected G. Jordan–Brouwer separation provides its bounded side B and outward normal. Smooth separation from Γ follows by compactness.
2. Only real normal speeds h and s are shape controls. The fixed physical incident wave and w_h's outgoing condition are not altered. Separate compactly supported tubular vector fields realize the two small motions as ambient diffeomorphisms, preserving connected exterior and disjointness.
3. The empty-obstacle interpretation causes no omitted case: p never vanishes, so the hypothetical zero-surface/chamber antecedents would then be impossible.

Status: checked. Critical errors: none. Gaps: none.

## 14. Supporting derivation Section 1: Potthast derivative and disconnected applicability

1. Native arXiv-first search and primary-source fallback were completed in potthast_audit; full source and complete relevant proof read, including the last continuity lemma and damaged formulas checked as rasters.
2. The source uses outward-from-D normal and R^s for scattered field, with vector h. For the present real k>0 and fixed entire p, the derivative boundary condition is -V·∇U, hence -h q_D.
3. Pulled-back CFIE kernels and their first two C2 shape derivatives have an integrable O(|x-y|^-1) bound. Remote kernels and arbitrary fixed observation derivatives are bounded because of positive separation. Inverse differentiation follows from the inverse identity and a Neumann-series neighborhood.
4. The CFIE is invertible at real interior Dirichlet eigenfrequencies: zero exterior trace gives zero outgoing exterior potential; jump relations give an interior impedance condition ∂νv=iηv. Its imaginary energy identity yields zero boundary trace on each interior component, and zero Cauchy data give v=0. Thus the null density vanishes.
5. Distinct smooth compact boundary components are finite and positively separated. Singular estimates apply on each diagonal block, off-diagonal blocks are smooth, and the interior impedance argument is componentwise. No simple-connectivity or obstacle symmetry assumption is added.
6. Source Theorem 6's unrestricted B(C1,C) operator-norm wording is overstrong, but that is not the specialized assertion used in the packet. Fixed p has a uniform Taylor remainder O(||V||²) on a compact neighborhood, giving the needed differentiability directly. The source caveat is resolved for this proof and preserved in the source audit.
7. The k≠0 trace-limit argument is justified because Φk-Φ0=ik/(4π)-k²|z|/(8π)+O(|z|²) has weaker singular derivative orders. No Cartesian smoothness of |z| at zero is required.

Status: checked. Critical errors: none. Gaps: none.

## 15. Supporting derivation Section 2: real trace projection and smooth divisibility

1. Differentiating U_t(y+t hν_D)=0 gives w_h=-h q_D; the fixed incident term has zero derivative, so w_h is outgoing. Evaluating on the moving Σ adds s∂νΣU; zero trace kills tangential derivatives. Thus L(h,s)=Ah+s q with the displayed plus sign.
2. With s real, Im(conj(q)sq)=0, so L(h,s)=f implies Kh=Im(conj(q)f).
3. Where q≠0, r/q is real iff Im(conj(q)r)=0. The multiplier is Re(conj(q)r)/|q|²; if q is nowhere zero it is smooth on compact Σ.
4. At zeros, existence of a smooth real multiplier is exactly r∈q C∞(Σ;R), including equality on the zero set. The off-zero quotient's reality alone cannot enforce smooth extension.
5. For the explicit local example, ∂x²[t(x²-t²/3)]=2t and ∂t²[t(x²-t²/3)]=-2t; ∂y² exp(iky) cancels k². W=exp(iky)x also solves Helmholtz. The t=0 normal trace is exp(iky)x², while the residual is exp(iky)x. The product conj(q0)r=x³ is real, both vanish at x=0, and the ratio is 1/x. Hence no continuous multiplier exists across x=0.
6. This is an auxiliary local Helmholtz example with h fixed to zero. It does not assert that physical q has this zero or that all other h fail.

Status: checked. Critical errors: none. Gaps: none.

## 16. Supporting derivation Section 3: physical Green/flux cokernel

1. E=B\closure(D) is a bounded smooth open set, possibly disconnected. A connected D component cannot cross Σ; because of separation each relevant boundary component is fully inside B or outside it. Boundary E consists of Σ and Γ∩B, with normals νΣ and -νD.
2. Both conj(U) and w_h solve the same real-k Helmholtz equation on E, and U=0 on all its boundary. Green's identity gives 0=-∫Σw_h conj(q)+∫Γ∩B w_h conj(q_D). Substitution w_h=-h q_D yields ∫Σconj(q)Ah=-∫Γ∩B h|q_D|².
3. The right side is real, and adding real s q contributes the real integral ∫Σs|q|². Thus both mean Kh=0 and Im∫Σconj(q)L(h,s)=0 hold.
4. If q vanished identically, the zero Dirichlet and Neumann data permit zero extension across a local patch. The weak Helmholtz/analyticity argument forces U=0 locally and then on connected G, contradicting the plane-wave asymptotic. Hence q is not identically zero.
5. For f=i q the real functional Im∫conj(q)f equals ∫|q|²>0. Under real pairing Re∫conj(iq)f it is the same functional, so iq is a nonzero full-derivative cokernel vector.
6. Independently, div Im(conj(U)∇U)=Im(|∇U|²-k²|U|²)=0. Integrating over E for any closed Σ in G and using the physical zero boundary on Γ proves the nonlinear flux identity. Differentiation at a zero wall reproduces the annihilation up to sign.
7. Therefore the arbitrary target i q is excluded but physical first-order defects already obey conservation. No physical nonexistence or sufficiency of a mean-zero condition is deduced.

Status: checked. Critical errors: none. Gaps: none.

## 17. Supporting derivation Section 4: remote kernel and real adjoint

1. For the outgoing Dirichlet Green function normalized by (Δ+k²)G_D=-δ, reciprocity is bilinear: apply Green's identity to two outgoing Green functions on a large truncated exterior and let the outer-sphere Wronskian term tend to zero. Thus differentiation in the source variable has the usual Dirichlet Poisson interpretation.
2. Green representation of a solution with boundary value b is -∫Γ b∂νG_G with νG=-νD, hence +∫Γb P for P=∂νD(y)G_D. Substituting b=-h q_D gives Ah=-∫ΓP q_D h. This fixes the sign independently.
3. The pole and observation surface are separated from Γ. Smooth elliptic boundary regularity, also obtainable by the inverse CFIE and remote potentials, gives a C∞ kernel on Σ×Γ. Multiplication by smooth q_D and q is harmless.
4. Cauchy–Schwarz bounds every fixed x-derivative by C_m||h||L². Bound one more Sobolev derivative than the chosen finite order and use Rellich compact embedding on compact Σ. Thus A and K extend to real L² controls and are compact into every fixed finite Sobolev space.
5. Fubini with real h and η gives ∫ΣηKh=∫Γh[-Im(q_D(y)∫Ση(x)conj(q(x))P(x,y)dSx)]dSy. No complex-Hilbert adjoint or incoming kernel is inserted; this is precisely the displayed REAL adjoint.
6. Taking η=1 and using the flux identity first on smooth real controls gives K*1=0 pointwise by smoothness and density.

Status: checked. Critical errors: none. Gaps: none.

## 18. Supporting derivation Section 4: exact singular range and inverse limitation

1. Apply the compact positive spectral theorem to K*K on the real input Hilbert space. For each σ_j>0 choose real orthonormal e_j and set f_j=Ke_j/σ_j. Their closed spans are (ker K)⊥ and closure(range K)=(ker K*)⊥.
2. If Kh=g, its e_j coefficients are necessarily (g,f_j)/σ_j, so their squares must sum finitely and g must be orthogonal to ker K*.
3. Conversely, that square-summable sequence defines h0 in (ker K)⊥. Boundedness of K gives Kh0=Σ(g,f_j)f_j=g using the orthogonality condition. Adding arbitrary ker K gives every solution. Finite rank, including zero rank, is handled by the finite or empty sum.
4. Orthogonality alone describes the closure, not the actual range. The square-summability condition is genuinely additional when singular values tend to zero.
5. A bounded right inverse from an infinite-dimensional closed Hilbert subspace Y of a fixed Sobolev target into L²Γ would make Id_Y=KR compact (the range Y is closed with the inherited topology), impossible for an orthonormal sequence. If K were onto an infinite-dimensional Hilbert target, its restriction to (ker K)⊥ and the bounded inverse theorem would produce the same contradiction.
6. The closed-target assertion is in the fixed Sobolev/L² setting just specified. A smaller range with a stronger norm is explicitly excluded from that assertion. Solving in L² also need not produce smooth h or smooth real divisibility at q=0.

Status: checked. Critical errors: none. Gaps: none.

## 19. Supporting derivation Section 5: outgoing spherical transfer factors

1. The exterior Dirichlet problem on r>a separates into normalized spherical harmonics. The unique outgoing radial solution is a multiple of h_l^(1)(kr). The real spherical j_l,y_l Wronskian is nonzero on z>0, so h_l^(1)(ka)≠0 and τ_l is well-defined.
2. The finite Hankel polynomial follows inductively from h0=-i e^(iz)/z and the spherical recurrence, or by matching the radial ODE with the outgoing leading coefficient. Its product with its conjugate is an even polynomial in z^-1 with constant coefficient one.
3. For v=z h_l^(1)(z), set Q=|v|² and p=1-l(l+1)/z². Differentiate using v''=-p v to get Q'''+4pQ'+2p'Q=0; since p'=2l(l+1)/z³, this is the displayed third-order equation.
4. Matching z^(-2j-3) terms gives c_(j+1)/c_j=(2j+1)(l-j)(l+j+1)/(2(j+1)). With c0=1 this yields (l+j)!/(l-j)! times (2j)!/(4^j(j!)²), positive through j=l. Thus cancellations in the modulus polynomial are accounted for.
5. The ratio |τ_l|²=ρ²Q_l(kR)/Q_l(ka) is ρ² times a positive weighted average of ρ^(2j), 0≤j≤l. Its minimum gives the lower bound ρ^(2l+2).
6. Writing j=l-s, c_j/c_(j+1)≤2/[s(l+1)] follows from (j+1)(l+1)≤(2j+1)(l+j+1). Repeating yields c_(l-m)/c_l≤[2/(l+1)]^m/m!. Summing bounds Q_l(z) by c_l z^-2l exp(2z²/(l+1)).
7. Use that upper bound at kR and the leading-term lower bound at ka, then take square roots to obtain the claimed upper transfer factor ρ^(l+1)exp((kR)²/(l+1)). l=0 also satisfies the bound (its transfer magnitude equals ρ).
8. The coefficients ρ^n at degrees 2n have finite weighted ℓ² norms of every polynomial order in 2n, so the spherical series is in every Sobolev space and hence C∞.
9. If Tf=g, uniqueness of harmonic coefficients forces |f_(2n,0)|≥ρ^(-n-1)exp(-(kR)²/(2n+1)), tending to infinity. This excludes square summability and thus L² data. Every finite truncation has a finite smooth inverse since all τ_l are nonzero.
10. The angular L² normalization removes radius-area factors; including fixed physical surface factors would change norms by constants only. This is an auxiliary complex Dirichlet-control model and does not assert physical shape surjectivity or a physical zero wall.

Status: checked. Critical errors: none. Gaps: none.

## 20. Supporting derivation Sections 6–7 and historical comparison appendices

1. All reused mathematical ingredients actually needed here (constant phase, Hankel polynomial, axis capacity) are derived in the assembled proof and independently reconstructed in this audit. M8/M11 historical verdicts and author/helper agreement are not premises.
2. The statements about previous reads, preliminary judgments, pending runs and backend labels are historical provenance. They are not newly attested by this verification, and no proof step depends on treating them as evidence.
3. The distinctions among an auxiliary outgoing example, a physical local vortex, a global zero boundary and an admissible equal-far-field pair are retained. No local-vortex result is specialized into a full wall.
4. The finite-control, compatibility and invariant-multiplicity countertests refute only the explicitly named shortcuts. They do not imply failure of every nonlinear physical construction or uniqueness for arbitrary pairs.
5. The one original-target open arrow is physical realization of a useful full zero boundary with the separation and connected-exterior hypotheses of item 8. This is explicitly outside the eight scoped conclusions.

Status: checked. Critical errors: none. Gaps: none.

## 21. thm:scoped_postcomparison_results and accompanying exact scripts

1. Matched items 1–4 to the rotational, near-ball, annulus/torus and conditional moment lemmas; items 5–7 to supporting Sections 1–5; item 8 to the conditional added-obstacle bridge. No hypothesis or quantifier is dropped in this assembly.
2. All eigenvalue scaling is auxiliary; the bridge uses the exact original k,d and coefficient-one p. Ω need not be rotational for the bridge. The disconnected physical D class is retained throughout.
3. Reexecuted the supplied shape-check logic with fractions.Fraction using only the authorized installed interpreter and -B. Both normalized moment matrices match, and exact bounds are 140/27, 216700/81 and 72554/27.
4. Reexecuted the supplied mode-check logic through degree 80: 7007 exact assertions passed, including coefficient identities, recurrence, rational finite-exponential bounds and local polynomial cancellation. Saved exact output and raw stdout; floating log10 displays are diagnostic only.
5. Finite scripts corroborate finite identities only. The all-degree transfer/nonrange claim and existence of a crossing are established by the analytic proofs above; no crossing parameter, physical wave or equal-data pair was computed.
6. The entire scoped theorem has no unresolved proof error or gap. The original physical-realization premise remains unproved as stated.

Status: checked. Critical errors: none. Gaps: none.

