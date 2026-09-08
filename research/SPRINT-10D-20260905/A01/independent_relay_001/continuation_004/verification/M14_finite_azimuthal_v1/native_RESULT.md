# Scoped mathematical verification

Terminal verdict: PROVED
Verifier JSON verdict: correct
RH_MODE: AUDIT_RH
Run: 20260908T152614Z_b019ac02b378

## Theorem statement and hypotheses

The exact submitted statement and complete proof are preserved in `prompt.md`. This audit accepts the finite-azimuthal-content theorem, its converse, the rotational-domain corollary, and the additional scoped multiplicity assertions in the complete appendix.

The main theorem fixes k>0 and unit d, a nonempty bounded one-sided C-infinity open D with connected exterior G, and its physical sound-soft total field U=exp(ik d dot x)+u^s. The scattered field is outgoing and the complete boundary trace of U is zero. For any axis a+R d, the centered far field A_a(theta)=exp(ik theta dot a)A(theta) is assumed to have finite integer azimuthal support. The conclusion is invariance of D and U about this same axis and disappearance of every nonzero azimuthal far-field mode. The converse follows under rotational invariance of D.

The corollary additionally assumes a nonempty bounded open Omega entirely contained in G, invariant about a+R e, and U|Omega in H^1_0(Omega). It concludes that e is parallel to d, D and U are invariant about that same axis, and the complex axisymmetric Dirichlet eigenspace at k^2 has dimension at least two. No connectedness of D, Omega or either boundary is added; no boundary regularity of Omega is added.

## Dependencies

- Scalar Helmholtz analyticity: if (Delta+k^2)v=0, exp(kt)v(x) is harmonic in four variables. Real-analytic identity continuation is applied on the expressly connected G or G minus the axis.
- Enclosing-sphere representation and Rellich uniqueness: an outgoing scalar Helmholtz solution with smooth Cauchy data on the sphere has the double-layer-minus-single-layer representation, exp(ikr)/r far normalization, and vanishes outside the sphere if its far field is zero. Source: [David Colton, MSRI Publications 47 (2003)](https://library.slmath.org/books/Book47/files/colton.pdf), (2-5)-(2-7), printed pp.71-72, Theorem 3.1 on p.80. The exact outward-normal sign, Sommerfeld convention and applicability without componentwise Dirichlet data were checked.
- Exterior homogeneous Dirichlet uniqueness follows from Green's identity, the outgoing flux limit k times the squared far-field L2 norm, Rellich and connected continuation.
- Compact embedding H^1_0(B) into L2(B) on a bounded ball; arbitrary bounded open Omega enters through zero extension. No regularity theorem for the boundary of Omega is used.
- A finite-dimensional strongly continuous unitary representation of the circle decomposes into integer characters, by simultaneous diagonalization and the scalar character equation.
- Elementary Lagrange polynomial interpolation and the fixed-degree Sylvester determinant criterion. The latter is used to extract a common nonzero root only where both polynomial degrees and constants are nonzero.

The mandatory arXiv theorem searches preceded built-in web search. Related 2D and electromagnetic results were not used as substitutes. The cited primary document was opened, its contextual assumptions compared, and a local PDF copy retained in `evidence/colton.pdf`.

## Sequential proof checks

### 1. Main section 1: statement and hypotheses

- k>0 is needed for outgoing flux and radial phase variation; d is unit and the chosen main axis is parallel to d.
- Bounded one-sided smooth D supplies a compact embedded boundary, local exterior half-neighborhoods and classical zero trace. Connected G is needed for continuation; connected D or boundary is not assumed.
- The corollary assumes U|Omega belongs to H^1_0, rather than inferring it from unspecified boundary regularity.
- Finite azimuthal support and existence of rotational Omega remain explicit hypotheses; no original unrestricted uniqueness conclusion is asserted.

Finding: no critical error or gap.

### 2. Main section 2: analytic, radiation and rotation foundations

- For complex U solving (Delta+k^2)U=0, exp(kt)U(x) is harmonic in four real variables; its real and imaginary parts are analytic.
- Smooth enclosing-sphere Cauchy data and outgoing layer representation give uniform angular far asymptotics and real-analytic far coefficient without analytic obstacle boundary.
- Zero far field implies exterior zero by outgoing spherical harmonic coefficients; connected-domain analyticity continues zero.
- Homogeneous Dirichlet Green identity gives zero imaginary outer flux; its outgoing limit is k times the far-field L2 norm squared, implying uniqueness.
- A bounded smooth embedded boundary has finitely many components by compactness and a finite connected chart cover; obstacle connectedness is unnecessary.
- X generates rotations around a+R d, commutes with Delta, and X exp(ik d dot x)=0 even when a is offset.

Finding: no critical error or gap.

### 3. Main section 3: local differential decomposition on G

- Outside an a-centered enclosing ball, every orbit is exterior, so Fourier projection commutes with Helmholtz and preserves outgoing radiation and the centered far coefficient.
- The shift A_a(omega)=exp(ik omega dot a)A(omega) has the stated sign: |a+r omega|=r+omega dot a+O(r^-1).
- Zero projected far field implies zero projected scattered field by Rellich; smooth Fourier uniqueness reconstructs U using finitely many modes, including zero.
- P(X)U vanishes outside the ball and is a global analytic Helmholtz solution on connected G, so vanishes throughout G.
- Lagrange projectors sum to the identity; (X-im)Q_m(X)U=0, and their exterior values are the true Fourier components.
- Nonzero m components are outgoing; U_0 is incident plus outgoing and hence nonzero. Nonzero extreme outgoing components have nonzero far fields by Rellich and continuation.
- The integer gauge is single valued and real analytic off the axis; Xb_m=0.
- A finite overlapping-ball chain and generic intermediate points show that removal of a line from the open connected three-dimensional G leaves it path connected.

Finding: no critical error or gap.

### 4. Main section 4: transverse boundary and resultant continuation

- If X is tangent on compact smooth boundary, uniqueness and completeness of its boundary flow preserve that boundary. An orbit starting in D cannot cross the invariant boundary, hence preserves D.
- A point where X is transverse is off-axis and has an exterior flow tube by the one-sided boundary hypothesis.
- Each exterior rotation arc has constant b_m and ends at a zero-trace boundary point; continuity of U, without boundary continuity of separate projectors, makes L_x have a unit-circle root.
- Using fixed q=N+M, H and H# are polynomials of maximum degree q. A unit-circle zero is common to both and annihilates their fixed-size Sylvester determinant.
- The determinant is polynomial in b_m and their complex conjugates, hence real analytic on connected G minus the axis; it therefore vanishes globally. Degree drops do not impair this analytic determinant identity.

Finding: no critical error or gap.

### 5. Main section 5: reciprocal-root asymptotic lemma

- After division by b0, L_n converges uniformly to 1 on each compact annulus, so any selected sequence of roots has a subsequence tending to zero or infinity.
- For z_n tending to zero and N>0, H_n/b0=z_n^N+epsilon_n tau_n(a_-N+o(1)); all other finitely many terms have positive powers of z_n. With N=0 the constant term tends to 1 and no such roots exist.
- For a root w_n tending to infinity and M>0, division by w_n^M gives w_n^M=-(epsilon_n tau_n a_M)^(-1)(1+o(1)); with M=0 no such roots exist.
- A reciprocal-conjugate pair can be ordered with z_n tending to zero and w_n=1/conj(z_n) tending to infinity. Thus |z_n| is asymptotic both to epsilon_n^(1/N)|a_-N|^(1/N) and epsilon_n^(1/M)|a_M|^(1/M), forcing N=M=L>=1.
- Reciprocal conjugation of the large-root equation yields z_n^L=-epsilon_n conj(tau_n a_L)(1+o(1)); comparison gives tau^2 a_-L=conj(a_L). No assumption about continuous root labeling is used.

Finding: no critical error or gap.

### 6. Main section 6: radial phase contradiction

- A nontrivial outgoing extreme mode has nonzero real-analytic far field; rotation covariance reduces it to a nontrivial analytic meridional profile on (0,pi). The complement of the finitely many discrete zero sets is nonempty.
- At fixed phi=0, b_m=e^(ikr)(a_m+O(r^-1))/r for m!=0; b0=C e^(ikr cos(theta))+O(r^-1), |C|=1, hence is nonzero for all sufficiently large r.
- Dividing by b0 gives a single common unit phase tau_r=C^-1 e^(ikr(1-cos(theta))) and coefficient errors O(r^-1).
- Since k(1-cos(theta))>0, every fixed unit phase is attained along an unbounded radius sequence. When N=M>=1, at most two phases satisfy the necessary reciprocal condition, and another can be chosen.
- At these points H and H# have exact degree q and nonzero constants, including when one extreme index is zero. Their zero resultant supplies a finite nonzero common root, equivalent to a reciprocal-conjugate pair in H.
- The lemma contradicts N!=M, a missing sign of mode, or the selected excluded phase when N=M. Thus a transverse boundary point is impossible in the presence of nonzero modes.

Finding: no critical error or gap.

### 7. Main section 7: conclusion and axisymmetric initial case

- In the nonzero-mode case, no transverse point implies D invariant. Rotating U preserves incident field, exterior equation, complete Dirichlet data and outgoing condition; uniqueness makes U invariant, contradicting an active nonzero mode.
- If only zero mode remains, XU=0 throughout G. A transverse exterior flow tube makes U equal to its zero boundary endpoint value on a nonempty open subset; continuation contradicts the incident/outgoing asymptotics.
- Therefore D is invariant in both cases. The same exterior uniqueness argument proves the converse and axisymmetry of centered far field.

Finding: no critical error or gap.

### 8. Main sections 8-9: corollary linkage and scope

- The appendix first supplies a finite polynomial annihilator on connected G, then forces the axis direction parallel to d.
- After replacing e by -e if necessary, its Lagrange components obey finite integer rotation characters outside an a-centered ball. Full exterior orbits there integrate the generator equations into actual finite Fourier components of U and its centered scattered far field.
- Main sections 1-7 then apply about that exact same offset axis and imply invariance of D and U.
- The appendix's independent m=0 phase argument gives complex axisymmetric eigenspace dimension at least two; no connectedness or boundary regularity of Omega is added.
- Claims remain scoped to finite modes or rotational H^1_0 nodal domains; the original general uniqueness problem remains unresolved.

Finding: no critical error or gap.

### 9. Appendix section 1: exact eigenproblem

- E is the complex weak Dirichlet eigenspace defined in H^1_0(Omega); the actual assumption U|Omega in H^1_0 is retained.
- The character convention v(a+R_t(x-a))=e^(imt)v(x) agrees with generator L.
- The statements are necessary conditions for the specified rotational exterior nodal domain, not an existence claim or a global uniqueness theorem.

Finding: no critical error or gap.

### 10. Appendix section 2: finite eigenspace and annihilator

- Zero extension of H^1_0(Omega) into H^1_0 of a containing ball preserves L2 and gradient norms, including for irregular or disconnected Omega.
- Compact embedding on the ball and ||grad v||^2=k^2||v||^2 exclude an infinite L2-orthonormal sequence in E.
- Rotation pullbacks preserve Omega, C_c^infinity density, H^1_0, the Dirichlet form and L2 norm, hence preserve E and are strongly continuous.
- Commuting finite-dimensional unitary operators split into common one-dimensional character lines; continuity and 2pi periodicity give integer weights and finitely many of them.
- U|Omega is a weak eigenfunction by its classical exterior PDE and H^1_0 density. Its zero restriction would force U identically zero on connected G, contradicting infinity.
- Interior smoothness identifies differentiation of the finite character expansion with L, giving P(L)U=0 on Omega. Commutation with Delta and connected continuation extend it to all G.

Finding: no critical error or gap.

### 11. Appendix section 3: radiation of rotation derivatives

- Use a sphere centered at the chosen offset a containing closure(D); both exterior Cauchy densities are smooth.
- The single-layer kernel and the sphere-normal double-layer kernel are invariant under simultaneous rotations of x and y. Thus L_x K=-L_y K.
- L_y is tangential and divergence free on this sphere. Integration by parts transfers each derivative to its fixed smooth density with positive sign.
- Iterating produces the same compact-source kernels with differentiated densities. Their bounds are O(r^-1) and O(k/r+r^-2) for r>=2B, so every L^n u^s and fixed Q(L)u^s is uniformly O(r^-1).
- These layer potentials remain outgoing and possess derivative-compatible far expansions; no differentiation of an unspecified remainder is required.

Finding: no critical error or gap.

### 12. Appendix section 4: nonparallel incident-field obstruction

- L^n p=p Q_n with Q_(n+1)=LQ_n+ik bQ_n, b=(d cross e) dot (x-a).
- L preserves polynomial degree, so when d cross e !=0, Q_n has degree n with leading homogeneous term (ik)^n b^n.
- For any nonzero degree-N polynomial P, P(L)p/p has leading term c_N(ik)^N b^N, which cannot cancel with lower degrees.
- On x=a+t(d cross e)/|d cross e|, p is constant and the polynomial grows like a nonzero t^N coefficient, whereas P(L)u^s=O(t^-1). A constant nonzero P also contradicts this decay.
- Thus e is parallel or antiparallel to d; the unoriented rotation axis is unchanged by replacing e by -e.

Finding: no critical error or gap.

### 13. Appendix section 5: global polynomial projectors

- Enlarge the finite weight set by zero and use distinct imaginary integer interpolation nodes. The projectors sum identically to 1.
- On Omega, Q_m(L) selects the character component. Globally U_m is analytic Helmholtz, and (L-im)U_m continues from its zero value on Omega.
- An absent Omega component vanishes throughout G by continuation, without assuming G rotationally invariant.
- Since Lp=0, Q0(0)=1 and Qm(0)=0 for m!=0, U0 retains p and all other components are outgoing.
- U0 is nonzero by its incident/outgoing asymptotics, so its restriction is nonzero in E0. No componentwise obstacle boundary condition is claimed.

Finding: no critical error or gap.

### 14. Appendix section 6: m=0 multiplicity

- E0 is invariant under complex conjugation because its PDE, Dirichlet condition and trivial rotation character are real. If complex dimension is one, a real or imaginary part of a nonzero element yields a real generator.
- Then U0=c f0 on all Omega for one constant c!=0. The real analytic Helmholtz solution Im(e^(-i arg(c))U0) vanishes on an open set, hence throughout connected G.
- Along x=t_n d with kt_n=arg(c)+pi/2+2pi n and n large, this imaginary part is 1+O(t_n^-1), a contradiction.
- The already nonzero E0 therefore has complex dimension at least two, independently of multiplicities in other characters.

Finding: no critical error or gap.

### 15. Appendix section 7.1: real meridional generator

- Rotationally invariant Omega contains complete circular orbits, so reflection in any meridional plane preserves it even when Omega is disconnected.
- Jv=conj(v composed with S) is an antilinear involution preserving H^1_0, E and E_m, using SR_t=R_-t S and conjugation of the weight.
- On a complex one-dimensional E_m, phase normalization makes a generator J-fixed. At phi=0 its meridional coefficient is real; rotation covariance gives e^(im phi) f_m.

Finding: no critical error or gap.

### 16. Appendix sections 7.2-7.3: punctured topology and gauge continuation

- The same finite-ball-chain argument proves G minus the axis connected.
- The integer gauge e^(-im phi) is globally single valued and real analytic off the axis. g=e^(-im phi)U_m satisfies Lg=0.
- Expanding the Laplacian gives (Delta+k^2-m^2/rho^2)g=0: the angular cross term 2im Lg/rho^2 vanishes.
- For a nonzero component in a simple E_m, g/c is real on Omega minus the axis. Its imaginary part is globally real analytic on connected G minus the axis and therefore zero everywhere there.
- The argument needs neither full rotation orbits in G nor continuation across the removed axis.

Finding: no critical error or gap.

### 17. Appendix section 7.4: outgoing flux contradiction

- For m!=0, write U_m=c e^(im phi)h with h real on G minus the axis. Along rays from a, the gauge is radially constant, so Im(conj(U_m) partial_r U_m)=0.
- Smoothness of the actual U_m and its radial derivative at the two sphere-axis intersection points extends this identity by continuity.
- Outgoing far asymptotics give flux limit k||F_m||^2. The zero flux forces F_m=0, then Rellich and connected continuation force U_m=0, contradicting activity.
- Thus every active nonzero E_m also has complex dimension at least two; the plus/minus m pair comprises distinct character spaces and does not alter this conclusion.

Finding: no critical error or gap.

### 18. Appendix sections 8-9: consequences and limitations

- A ball or concentric annulus wholly in G and satisfying the H^1_0 condition is invariant around a nonparallel axis through its center, so section 4 excludes it without spectral simplicity.
- A zero sphere that encloses obstacle material need not supply a whole exterior nodal ball, and the proof expressly excludes that inference.
- Meridional multiplicity conditions are necessary only. No claim of sufficient realization, general nonrotational obstruction, or second equal-far-field obstacle is made.
- The final exploratory realization arrow is not a proved existence claim. Historical status labels carry no mathematical authority in this audit.

Finding: no critical error or gap.

## Independent reconstruction and reference closure

Two helpers, explicitly configured as gpt-6-astra with ultra reasoning, independently reconstructed main sections 3-7 and the complete appendix respectively. Root independently checked the full proof and the specialized theorem uses. Agreement was not substituted for mathematical evidence. The provisional reference status on the early section-2 memory entry is closed by the subsequent matched-and-applicable reference records.

## Scope limitations and first unsupported line

First unproved or false line within the submitted scoped proof: none identified.

The terminal verdict concerns this submitted scoped theorem and its complete appended proof only. The existence of rotational nodal domains is not asserted; the derived conditions are necessary, not sufficient. Finite azimuthal content is not asserted for arbitrary physical far fields. Original unrestricted inverse uniqueness remains unresolved. No numerical or formal-proof certificate is asserted, and no canonical claim is promoted.

## Reproducibility and artifacts

1. Read `prompt.md` in its mathematical order.
2. Compare the ordered records in `evidence/memory/statement_checks.jsonl` and `reference_checks.jsonl` to that proof. The live native records are also retained under `memory/20260908T152614Z_b019ac02b378/` in the verification workspace.
3. Reopen the source PDF at printed pp.70-72 and 79-80 and check the exterior PDE, outward normal, far normalization and Rellich hypotheses. Raw theorem-search and web outputs are in `evidence/`.
4. Read `DEPENDENCY_GRAPH.mmd`, `STATE_DELTA.json`, and `verification.json`. The latter was validated and written through the configured verifier MCP tools.
5. Check every entry of `CHECKSUMS.sha256` with SHA-256. Paths are relative to this run directory. The checksum file and the runner-owned, still-appending `log.md` are excluded from the checksum list.

The lane's done_when condition is successful schema validation and writing of the exact required verification JSON, with sequential/reference records and the required lane artifacts. No runtime installation, replacement interpreter, B-side action, branch change, publication, merge or Goal manipulation was performed.

