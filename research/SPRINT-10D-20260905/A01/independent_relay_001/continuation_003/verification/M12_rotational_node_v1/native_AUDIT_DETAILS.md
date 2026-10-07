# Sequential proof audit

Run_id: 20260908T144324Z_bacad0849c2d

RH_MODE: AUDIT_RH

The input was the user-supplied nine-section markdown proof, read in textual order. The following 15 records break its subproofs into their individual deductions. No critical error or gap was found. Mathematical checking is analytic and symbolic; no numerical computation or formal build was used.

## Section 1. Statement and hypotheses

1. The supplied proof text is usable and its theorem matches the requested statement, including arbitrary bounded open Omega and the actual H^1_0 hypothesis.
2. Retained hypotheses: k>0, |d|=|e|=1, bounded obstacle, connected exterior G, Helmholtz equation on G, p=exp(ik d dot x), outgoing scattered field, nonempty bounded rotation-invariant Omega contained in G, and U|Omega in H^1_0.
3. Connectedness or boundary smoothness of Omega and containment of closure(Omega) in G are not added.
4. Sound-soft obstacle regularity and boundary data provide the physical field but are not separately needed after the exterior PDE and incident/outgoing decomposition; this redundancy is explicit and legitimate.
5. The smooth-boundary application of the zero trace characterization of H^1_0 is correctly separated from the actual arbitrary-open-set hypothesis.

Critical errors: none. Gaps: none.

## Section 2. Finite dimensionality of E

1. Choose a ball containing closure(Omega). Zero extension of C_c^infinity(Omega) preserves its H^1 norm; completion embeds H^1_0(Omega) isometrically in H^1_0(ball), without regularity of partial Omega.
2. The Rellich compact embedding on that ball makes the embedding into L^2(Omega) compact.
3. Testing the weak eigenvalue equation with psi=v yields norm(grad v)^2=k^2 norm(v)^2.
4. An infinite L^2-orthonormal sequence in E would be bounded in H^1 and admit an L^2-convergent subsequence; its mutual distance sqrt(2) contradicts convergence.

Critical errors: none. Gaps: none.

## Section 2. Circle representation and character convention

1. Rigid rotations preserving Omega map C_c^infinity(Omega) to itself and preserve the L^2 norm and Dirichlet form; density extends this to H^1_0 and the weak eigenspace.
2. Strong continuity follows first on smooth compactly supported functions and then by density and isometry.
3. Finite-dimensional commuting unitaries admit a common orthonormal eigenbasis. The scalar homomorphisms are continuous characters of R/(2pi Z), hence exp(imt), m an integer.
4. Only finitely many distinct integer weights occur. Differentiating the stated pullback convention gives L=(e cross (x-a)) dot grad and eigenvalue im, so the polynomial roots and signs agree.

Critical errors: none. Gaps: none.

## Section 2. U membership, nonvanishing, and P(L) continuation

1. The exterior Helmholtz equation gives the weak identity for C_c^infinity(Omega); continuity in H^1 and density extend it to every H^1_0 test function.
2. U|Omega is in E by the assumed H^1_0 membership. If it were zero, interior analyticity and connectedness of G would force U=0 throughout G, contradicting the plane wave's modulus one and outgoing O(1/r) decay.
3. Interior regularity makes eigenfunctions smooth and identifies the finite-dimensional generator pointwise with L, so product_m(L-im)U=0 on Omega.
4. For the affine rotational vector field, the derivative matrix is skew symmetric and its coefficients have zero Laplacian. The commutator [Delta,L] vanishes.
5. P(L)U therefore solves the same constant-coefficient Helmholtz equation throughout G; analytic continuation from nonempty open Omega yields equation (2.2). A rotation-invariant G is unnecessary.

Critical errors: none. Gaps: none.

## Section 3. Outgoing Green representation

1. A sphere centered at a can be chosen strictly beyond the bounded obstacle, with a neighborhood wholly in G; both Cauchy densities there are smooth.
2. With Phi=exp(ik distance)/(4pi distance), (Delta+k^2)Phi=-delta. Green's identity in the exterior of the ball, whose inner domain normal is minus the radial ball normal, gives exactly u partial_nu Phi - Phi partial_nu u.
3. The outer sphere term vanishes by the outgoing condition. This representation is independent of obstacle boundary conditions.

Critical errors: none. Gaps: none.

## Section 3. Rotation derivatives and radiation preservation

1. Simultaneous rotations preserve each kernel, including the radial-normal derivative kernel because the sphere normal is covariant.
2. Differentiating simultaneous invariance yields L_x K=-L_y K.
3. L_y is a tangential Killing field on the sphere and has zero surface divergence. Thus integral(-L_y K)f=integral K L_y f, with the displayed positive transfer sign.
4. Repeated integration by parts leaves the same kernels with smooth densities L_y^n u and L_y^n(partial_nu u). Differentiation under the fixed compact integral is valid.
5. The distance bound |x-y|>=r-B gives the quoted single- and double-layer kernel estimates; integration against fixed smooth densities yields uniform O(1/r).
6. Compact-source layers with these smooth densities satisfy the outgoing condition and the smooth far-field expansion. Thus every fixed polynomial Q(L) preserves both properties, including for offset axes.

Critical errors: none. Gaps: none.

## Section 4. Nonparallel-axis contradiction

1. Writing b=(e cross y) dot d=(d cross e) dot y gives Lp=ik b p and the recurrence Q_(n+1)=LQ_n+ik b Q_n.
2. L preserves polynomial degree at most, whereas multiplication by a nonzero linear b raises the top degree. Induction gives top term (ik)^n b^n.
3. Only the leading-degree term of P contributes to degree N, so P(L)p/p has nonzero top homogeneous term c_N(ik)^N b^N.
4. Along x=a+t(d cross e)/|d cross e|, the leading coefficient is nonzero, lower terms have smaller degree, and p is a fixed nonzero phase.
5. All sufficiently large points on this ray belong to G. Equation (2.2) and the radiation estimate require O(1/t), contradicting polynomial growth (or a nonzero constant when N=0). Both parallel orientations are the only surviving cases.

Critical errors: none. Gaps: none.

## Section 5. Global polynomial projectors

1. When e is either parallel or antiparallel to d, Lp=0 for every offset a.
2. Adjoining 0 to the finite set gives distinct interpolation nodes im; the Lagrange polynomials are well defined and sum identically to 1.
3. On Omega the operators Q_m(L) act exactly as spectral projectors, including a zero local projector if 0 was absent.
4. Each U_m and each (L-im)U_m is a global Helmholtz solution by commutation. The latter vanishes locally and hence globally.
5. A vanishing local component implies U_m=0 globally by unique continuation; summing the polynomial identity gives U=sum U_m everywhere.
6. Evaluation of Q_m at zero splits the incident term exactly: U_0=p+outgoing O(1/r), and U_m is outgoing O(1/r) for m!=0.
7. Consequently U_0 cannot vanish globally or locally, and the original E_0 is nonzero. No original obstacle boundary condition is asserted for the projected fields.

Critical errors: none. Gaps: none.

## Section 6. Axisymmetric multiplicity obstruction

1. Complex conjugation preserves the m=0 weak eigenspace because its coefficients and its character are real. A nonzero real or imaginary part provides a real generator if its complex dimension is one.
2. The nonzero restriction U_0=c f_0 has constant c!=0; multiplying by exp(-i arg c) makes it real on Omega.
3. The imaginary part of the rotated U_0 solves the real Helmholtz equation globally and vanishes on Omega, hence on connected G.
4. The points t_n d with k t_n=arg c+pi/2+2pi n lie in G for sufficiently large n and give imaginary part 1+O(1/t_n), a contradiction.
5. Section 5 excluded dimension zero, so dim_C E_0>=2; no hypothesis on any other E_m is used.

Critical errors: none. Gaps: none.

## Section 7.1. Simple character spaces and meridional reality

1. Reflection in a meridional plane maps every point to its own rotational orbit, so it preserves Omega even if Omega is disconnected.
2. Reflection and complex conjugation preserve H^1_0 and the real weak eigenproblem. The relation S R_t=R_-t S, together with conjugation, gives T_t Jv=exp(imt)Jv, so J preserves the same E_m.
3. J is an antilinear involution. On a complex line, Jpsi=lambda psi with |lambda|=1; choosing a phase alpha with alpha/conjugate(alpha)=lambda gives a J-fixed generator.
4. Smooth rotational covariance on Omega gives psi_m=exp(im phi)f_m on rho>0. At the reference half-plane phi=0, the J-fixed condition makes f_m real.
5. Complex simplicity of the entire E_m gives a single constant c for the entire restriction, including disconnected Omega. No plus/minus-m doublet is counted as two directions in one E_m.

Critical errors: none. Gaps: none.

## Section 7.2. Connectedness after removing the axis

1. Connected open subsets of Euclidean space admit finite overlapping-ball chains between any two points.
2. A ball minus A is path connected: each endpoint off A and A determine a plane, and an intermediate point inside the ball outside their union exists.
3. If a segment from one endpoint to that intermediate point met A, it would lie in the corresponding plane, a contradiction. Convexity of the ball keeps both segments inside it.
4. Each overlapping-ball intersection is nonempty open and therefore contains a point off A; choosing such points concatenates the paths in G minus A.

Critical errors: none. Gaps: none.

## Section 7.3. Integer gauge and continuation

1. For integer m, the unit angular factor exp(-im phi) is a globally single-valued smooth real analytic function off A, expressible as an integer power of (x_1-i x_2)/rho or its conjugate.
2. Multiplication by this factor gives a globally defined g on G minus A; differentiating and using (L-im)U_m=0 gives Lg=0.
3. The product formula is Delta(exp(im phi)g)=exp(im phi)[Delta g+2im Lg/rho^2-m^2 g/rho^2], yielding equation (7.1) with the stated minus sign.
4. All coefficients in the reduced real equation are real analytic off A. In addition, g itself is real analytic there by interior Helmholtz analyticity of U_m and analyticity of the gauge.
5. Under simplicity and nonzero activity, g=c f_m on Omega minus A with c!=0 and f_m real. This set is nonempty open because nonempty open Omega cannot lie in a line.
6. The real analytic identity theorem on connected G minus A therefore makes Im(g/c) vanish everywhere there. This does not assume a global angle branch, rotation invariance of G, or continuation across A.

Critical errors: none. Gaps: none.

## Section 7.4. Fixed phase, outgoing flux, and Rellich

1. For m!=0 the projected field is outgoing and has smooth far-field asymptotics by Section 5 and Section 3.
2. On every sufficiently large sphere about a, U_m=c exp(im phi)h with h=g/c real off A. Since phi is radially constant, conjugate(U_m) partial_r U_m=|c|^2 h partial_r h is real off the poles.
3. The actual field and its radial derivative are smooth on each sphere, so the imaginary flux vanishes at the poles by continuity and its whole-sphere integral is zero.
4. The outgoing expansion and its radial derivative give limit of the flux k integral_S2 |F_m|^2. The phase convention exp(ikr)/r gives the positive sign.
5. Because k>0, zero flux forces F_m=0. Rellich uniqueness applies outside an enclosing ball with no boundary condition required for U_m; connected-domain unique continuation then gives U_m=0 on G.
6. This contradicts activity. Every active nonzero E_m therefore has complex dimension at least two.
7. The stronger comment about real and imaginary meridional parts also follows: real-linear dependence would give a constant-phase meridional restriction and the same continuation/flux contradiction, without simplicity of the whole E_m.

Critical errors: none. Gaps: none.

## Section 8. Consequences and scope

1. A ball is invariant under rotations about every axis through its center; selecting a direction not parallel to d invokes Section 4 and excludes a nodal ball in G satisfying the stated H^1_0 condition.
2. A concentric spherical annulus has the same rotational invariances, so the same conditional exclusion holds.
3. The model-resonance remark is limited to an exact spherical closed zero surface that supplies an exterior nodal ball; it asserts no quantitative perturbation estimate.
4. The proof explicitly excludes inferring a nodal ball in G merely from a zero sphere surrounding an obstacle, preserving Omega subset G.
5. The m=0 obstruction requires multiplicity within the forced zero character; multiplicity only at other weights, or a plus/minus pair of distinct characters, cannot supply it.
6. No sufficiency, obstacle uniqueness, equal-far-field counterexample, or exclusion of general nonrotational domains is inferred.

Critical errors: none. Gaps: none.

## Section 9. Dependency and open-arrow audit

1. The dependency list matches the actual proof: compact embedding, finite-dimensional circle characters, Helmholtz interior analyticity/continuation, outgoing exterior Green representation and compact-source layer asymptotics, outgoing flux identity, and Rellich uniqueness.
2. Reflection, punctured-domain connectedness, integer gauge, and polynomial growth/projectors are established internally.
3. No explicit external paper, theorem number, numerical computation, or formal proof is cited in the supplied proof. Named standard analytic dependencies are checked separately.
4. The proof's author-side review assertions are not used as mathematical evidence.
5. The remaining realization question in Section 9 is outside the scoped theorem and is not a missing implication needed for its three necessary conclusions.

Critical errors: none. Gaps: none.

## Reference applicability

The input contains no explicit external-paper citation. The following checks identify primary-source statements supporting its named standard dependencies; full search queries and raw retrieval results are retained in memory and REFERENCE_SEARCH_RAW.json. Theorems were compared by their formulas and hypotheses, not by title similarity.

### Sections 2, 3, 5 and 7.4. Outgoing representation and far field

Let k>0 and let u solve (Delta+k^2)u=0 outside a ball B_B(a) in R^3 and satisfy the Sommerfeld outgoing radiation condition. With Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|) and nu the outward normal of the ball, u(x)=integral_S [u(y) partial_nu_y Phi_k(x,y)-Phi_k(x,y) partial_nu u(y)] dS_y. Smooth compact-source single- and double-layer potentials are outgoing and have a smooth far-field expansion u(a+r omega)=exp(ikr)F(omega)/r+O(r^-2).

The source uses (-Delta-k^2)G0=delta and G0=exp(ik|x-y|)/(4pi|x-y|), exactly the supplied kernel. 'Outgoing' is the Sommerfeld condition. Lemma 2.7 assumes H^2_loc(R^3), exterior homogeneous Helmholtz, and representation on a strictly larger sphere; its normal is the ball-outward normal.

Translate the origin to a. To satisfy the source's global H^2_loc formulation, choose radii enclosing the obstacle and a smooth cutoff that is zero near the obstacle and one on a neighborhood of the representation sphere and beyond. Extend the cut-off field by zero; it remains unchanged where the formula is used and is Helmholtz outside a smaller ball. This is an auxiliary extension, not a change to U or G.

The exact kernels with fixed smooth compact sphere densities admit uniform differentiable asymptotics and yield smooth far fields and outgoingness. This applies after every integration-by-parts density transfer. No assumption about the projected fields on partial D is required.

Source: [Proposition 2.1; Lemma 2.5; Lemma 2.7; Proposition 2.8](https://arxiv.org/pdf/1209.0982).

### Section 7.4. Outgoing flux and Rellich uniqueness

Let k>0 and let u be an outgoing solution of (Delta+k^2)u=0 in the exterior of a ball in R^3, with u(a+r omega)=exp(ikr)F(omega)/r+O(r^-2) and the corresponding radial derivative expansion. Then lim_(r to infinity) Im integral_(S_r(a)) conjugate(u) partial_r u dS = k integral_(S^2) |F|^2. If F=0, Rellich's lemma implies u=0 in the exterior of that ball.

Proposition 4.8 requires k>0, a distribution satisfying Helmholtz outside a ball, and surface L^2 mass tending to zero; it concludes exterior vanishing. It requires no obstacle boundary condition. The flux identity uses the positive exp(ikr) normalization.

The smooth compact-layer expansion gives partial_r u=ik exp(ikr)F/r+O(r^-2). Multiplication by conjugate(u), integration with dS=r^2 d omega, and passage to the limit yield k integral |F|^2. When F=0, u=O(r^-2), hence integral_Sr |u|^2=O(r^-2) tends to zero. A cutoff extension permits the global distribution formulation; translation handles center a.

Rellich gives zero only outside the enclosing ball. The supplied proof correctly applies connected-domain unique continuation afterwards to obtain zero on G.

A retrieved theorem about the real part of the flux is not the imaginary-flux identity and was not substituted for it.

Source: [Proposition 4.8; flux computation on printed pages 17-18](https://arxiv.org/pdf/1209.0982).

### Section 2. Compact Sobolev embedding

Rellich-Kondrachov compact embedding: if B is a bounded ball in R^3, every bounded sequence in H^1_0(B) has a subsequence converging strongly in L^2(B).

The retrieved Rellich-Kondrachov statement is compactness H^1(O)->L^2(O) on a bounded Lipschitz domain O in Euclidean space.

Apply it only to the containing smooth ball B, with H^1_0(B) a subspace of H^1(B). Zero extension from arbitrary Omega is justified from the definition as the H^1 completion of C_c^infinity(Omega). Thus Lipschitz regularity is not silently imposed on Omega. Complex functions follow by applying compactness to both real components.

Source: [Theorem 4.2](https://arxiv.org/html/2402.18074v1).

### Sections 2, 5, 6 and 7.3. Interior regularity, analyticity and continuation

If O is a connected open subset of R^n and u is a distributional solution of (Delta+k^2)u=0 on O with constant real k, then u is real analytic in O. If u vanishes on a nonempty open subset of O, then u vanishes identically on O.

Theorem 5 concerns real smooth solutions of a real-analytic elliptic scalar equation F(x,v,g,M)=0 on an open subset of R^n; its ellipticity condition is xi^T (partial_M F) xi !=0 for xi!=0. No periodicity or boundedness is imposed in this theorem, although the surrounding paper studies periodic problems.

Interior elliptic bootstrapping makes the weak constant-coefficient Helmholtz solutions smooth. Apply Theorem 5 separately to real and imaginary parts with F=trace(M)+k^2 v, whose matrix derivative is the identity. For ordinary Helmholtz continuation, Theorem 4.6 also applies directly with a_ij=delta_ij, b_i=0, c=k^2 and u in H^2_loc on connected G.

The coefficient k^2-m^2/rho^2 is not globally bounded on G minus A, so the globally bounded-coefficient formulation of Theorem 4.6 is not invoked there. The proof's explicit alternative instead multiplies analytic U_m by the globally analytic integer gauge and uses the identity theorem for real analytic functions on the connected punctured open set.

For a real analytic function, the set of points where every derivative vanishes is closed by continuity and open by local Taylor expansion. A nonempty open zero set makes it nonempty, and connectedness makes it the whole domain.

Source: [Theorem 5](https://arxiv.org/pdf/2206.04954).

Source: [Theorem 4.6 and its coefficient assumptions](https://arxiv.org/pdf/1209.0982).

### Section 2 and Sections 7.1-7.3. Internally established algebra and geometry

Finite-dimensional circle decomposition, reflection-fixed line, punctured-domain connectedness and integer gauge.

These are supplied derivations rather than external-paper citations. The finite-dimensional spectral theorem and scalar continuous characters give the decomposition; the exact conjugation/reflection calculation, ball-chain proof and integer-power formula were checked directly.



## Independent-review reconciliation

The gauge auditor independently reconstructed reflection invariance, the real generator of a simple character, disconnected Omega, connectivity of G minus A, the integer gauge formula, and the flux contradiction. The radiation auditor independently confirmed the Green sign, rotation derivative sign, and incident-polynomial growth.

The radiation auditor raised a conditional concern about inferring outgoingness from decay alone. This is not an actual implication in the submitted proof: its compact-source layer sentence separately invokes the standard fact for the explicit outgoing kernel. Direct expansion gives Phi=exp(ikr)exp(-ik omega dot (y-a))/(4pi r)+O(r^-2), and the double layer has leading multiplier -ik omega dot nu_y. The remainder is differentiable with the required uniform bounds on the fixed sphere, yielding (partial_r-ik)L^n u=O(r^-2) and a smooth far field. The candidate concern and this disposition remain in failed_checks.jsonl; they are not silently discarded. The review rests on these reconstructions rather than consensus.

