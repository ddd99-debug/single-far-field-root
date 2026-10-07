# Sequential verification audit

RH_MODE=AUDIT_RH

Allowed visibility: the supplied standalone statement/proof, current isolated verifier instructions/configuration, and primary mathematical references. No author history, Device B contact, other workspaces, frozen sources, or canonical control state was used.

Configured verifier and inherited mathematical reviewer: gpt-6-astra / ultra. The current .codex/config.toml specifies that pair for both root and subagents. The native theorem search performs retrieval; no separate model dispatcher or paid model API was launched.

Scope: Fix k>0 and d in S^2 and the coefficient-one plane wave exp(ik x dot d). Let D_0,...,D_m be bounded open C-infinity one-sided obstacles with connected individual exteriors, whose physical sound-soft total fields U_i have equal full complex far fields. Do not assume connected pairwise common exteriors. Extend U_i by zero to W_i inside closure(D_i). Choose R strictly containing all obstacles and use outward obstacle normal nu_i. Set q_R(f,g)=integral_(B_R)(grad f dot conjugate(grad g)-k^2 f conjugate(g)), F_R=integral_(boundary B_R)(partial_r U)conjugate(U) for the common outer field, B_ij=integral_(boundary D_i)(partial_nu_i U_i)conjugate(W_j), and v_i=W_i-W_0. Then all these integrals are well defined, q_R(W_i,W_j)=F_R-B_ij, F_R is real, B_ii=0, B_ij=conjugate(B_ji), q_R(v_i,v_j)=-B_ij+B_i0+B_0j, and q_R(W_i-W_j,W_i-W_j)=2 Re B_ij. Possible nonzero B_ij contributions are confined to parts of boundary D_i lying in G_j adjacent to bounded common-exterior components. The compression M_ij=-B_ij+B_i0+B_0j (i,j>=1) vanishes iff B_ij=i(t_i-t_j) for real t_i with t_0=0. Hermitian symmetry and zero diagonal alone imply no nonpositive sign: B_ij=c>0 off diagonal has M=c(I+J)>0 in every finite size. The explicit two-mode box fields defined in the proof are exact Helmholtz fields with complementary Dirichlet faces and independent real/imaginary parts, and their cross energy takes either sign at the two displayed widths. They are auxiliary local fields, not physical obstacle counterexamples. Finally, if all zero extensions of an equal-data family lie in the complex span of finitely many selected family extensions W_i1,...,W_is, then every member boundary is contained in the union of those selected boundaries. This last assertion is conditional on finite span and supplies no unconditional counting or global uniqueness theorem. Neither original full uniqueness nor an exact distinct equal-data physical obstacle pair is claimed.

## 0. Statement / Target and precise hypotheses

1. k>0 real and fixed d in S^2; identical incident plane wave exp(ik x dot d) with coefficient one.
2. Finite displayed family of bounded open smooth one-sided obstacles; connected individual open exteriors G_i=R^3\closure(D_i).
3. Physical sound-soft total fields: homogeneous Helmholtz equation in G_i, zero Dirichlet boundary values, outgoing scattered part relative to the prescribed common incident wave.
4. Equal full complex far fields, not merely moduli; no assumption on connectedness of G_i intersect G_j.
5. R strictly encloses all obstacle closures; outward obstacle normals; q linear in first argument.
6. The support conclusion additionally assumes a finite complex span of selected family zero extensions.

Only the complete supplied scoped proof is under audit. Historical/provenance descriptions are not mathematical premises. No original uniqueness, actual distinct equal-data pair, finite-span existence, or counting theorem is claimed.
Critical errors: none. Gaps: none.

## 1. Target and precise hypotheses — common outer field

1. For each pair, the difference of scattered fields is radiating, satisfies the Helmholtz equation outside a containing ball, and has zero far field because the incident fields and complex far fields agree.
2. Rellich uniqueness gives zero difference outside the ball; analytic continuation propagates equality precisely through the unbounded component of G_i intersect G_j.
3. Since the obstacles are strictly inside B_R, equality holds on an annulus containing its boundary. No equality in bounded common-exterior components is inferred.


Critical errors: none. Gaps: none.

## 2. Target and precise hypotheses — regularity, extension and support

1. Smooth obstacle boundary and homogeneous Dirichlet data give U_i smooth up to each original boundary locally; interior solutions are real analytic.
2. The zero Dirichlet trace allows extension by zero with no distributional boundary jump in the first weak derivative: W_i is continuous and belongs to H^1 on bounded balls (globally H^1_loc). Its weak gradient equals 1_{G_i} grad U_i.
3. The phrase W_j belongs to H^1 is used on the bounded integration domain B_R; it does not assert global square integrability of a plane-wave total field.
4. Outer equality makes v_i zero on an outer annulus and beyond, hence v_i is globally H^1 with compact support strictly inside B_R and belongs to H_0^1(B_R).
5. All volume products are integrable by Cauchy-Schwarz. Boundary normal derivatives are smooth and W_j has continuous boundary restrictions, making all displayed surface integrals finite.


Critical errors: none. Gaps: none.

## 3. Exact theorem — Green identity (1)

1. On E_i=B_R\closure(D_i), U_i solves Delta U_i=-k^2 U_i and W_j restricts to H^1(E_i). This domain has the smooth disjoint original obstacle and sphere boundaries.
2. Weak Green identity, via density and continuity of the trace, gives integral_Ei(grad U_i dot conjugate(grad W_j)-k^2 U_i conjugate(W_j))=integral_boundaryEi partial_n U_i conjugate(W_j).
3. At the sphere the trace is the common U and the normal is radial; at the obstacle the domain normal is -nu_i. These yield F_R-B_ij.
4. Extension of the left-hand integral to B_R adds zero since W_i and its weak gradient vanish almost everywhere inside D_i. Thus q_R(W_i,W_j)=F_R-B_ij with the stated minus sign.


Critical errors: none. Gaps: none.

## 4. Exact theorem — diagonal, reality and Hermitian symmetry (2)

1. W_i=0 on its own original boundary gives B_ii=0.
2. The diagonal volume form is integral(|grad W_i|^2-k^2|W_i|^2), a real number for real k, so (1) with i=j gives F_R real.
3. q_R(f,g)=conjugate(q_R(g,f)); subtracting the real F_R in (1) gives B_ij=conjugate(B_ji).


Critical errors: none. Gaps: none.

## 5. Exact theorem — differences (3) and (4)

1. Sesquilinearity yields q_R(v_i,v_j)=q_R(W_i,W_j)-q_R(W_i,W_0)-q_R(W_0,W_j)+q_R(W_0,W_0).
2. Substitute (1), B_00=0, and cancel the four F_R terms to get -B_ij+B_i0+B_0j.
3. Directly expanding a pairwise difference yields -B_ii-B_jj+B_ij+B_ji=2 Re B_ij.


Critical errors: none. Gaps: none.

## 6. Exact theorem — localization of possible nonzero integrands

1. If x belongs to closure(D_j), W_j(x)=0, including its boundary by the Dirichlet condition and continuity.
2. If x lies on boundary D_i and in closure(Omega_ij) but in G_j, an approaching sequence in Omega_ij has U_i=U_j; continuity and the zero U_i trace imply W_j(x)=0.
3. At a remaining boundary point x in G_j away from closure(Omega_ij), a sufficiently small local boundary neighborhood is contained in G_j. The one-sided smooth exterior side is connected and belongs to one common-exterior component.
4. There is a unique unbounded component because all obstacles are bounded; the local component cannot be it, so it is bounded.
5. Localization uses original smooth traces only; no integration by parts or regularity claim on bounded common-exterior chambers is needed.


Critical errors: none. Gaps: none.

## 7. What exact cancellation would require — equivalence for M=0

1. By (3) M is the matrix of the Hermitian form on the displayed differences.
2. M_ii=0 implies B_i0+B_0i=2 Re B_i0=0. Define real t_i by B_i0=i t_i and t_0=0.
3. M_ij=0 then gives B_ij=B_i0+B_0j=i(t_i-t_j), including indices with 0 by the diagonal and Hermitian identities.
4. Substitution gives the converse. The full B matrix equals i(t 1^T-1 t^T) and has rank at most two.
5. If every pairwise common exterior is connected, the localization argument makes each B vanish; the comparison to the frozen route requires no historical proof as a premise.


Critical errors: none. Gaps: none.

## 8. What exact cancellation would require — conditional min-max repair

1. If M is negative semidefinite, the form is nonpositive on the finite complex span of the differences. With the stated first-slot-linear convention, q(sum a_i v_i,sum a_i v_i)=a^T M conjugate(a); set z=conjugate(a) to apply the matrix condition.
2. Every difference lies in H_0^1(B_R). The Dirichlet Laplacian on the bounded ball has discrete spectrum; projection onto eigenfunctions with lambda<=k^2 is injective on a q-nonpositive subspace.
3. If the projection had a nonzero kernel vector, its expansion would use only lambda>k^2, giving q>0. Thus dim_C span(v_i)<=N_{B_R}(k^2), counting multiplicities and including equality at k^2.
4. This is explicitly conditional: the proof does not assert the unestablished nonpositive sign or infer a counting theorem from dimension alone.


Critical errors: none. Gaps: none.

## 9. What exact cancellation would require — downstream field-value obstruction

1. Unique continuation from infinity supplies equality only in the unbounded overlap component. On a bounded component the displayed hypotheses do not give the same equality argument.
2. Consequently the connected-overlap binary evaluation argument cannot simply be invoked there.
3. The paragraph does not construct or claim a distinct physical equal-data pair, nor assert that failure of this argument proves failure of any physical global theorem.


Critical errors: none. Gaps: none.

## 10. Hostile algebraic test

1. Take the (m+1)-square matrix with zero diagonal and constant real c>0 off diagonal. It is Hermitian.
2. The compressed diagonal entries are 2c and its off-diagonal entries are c, giving M=c(I_m+J_m).
3. For nonzero z, z*Mz=c(sum |z_i|^2+|sum z_i|^2)>0, for every positive finite size m.
4. This witnesses that Hermitian symmetry and zero diagonal cannot imply nonpositivity. It is expressly an algebraic matrix, without a claim of obstacle realization.


Critical errors: none. Gaps: none.

## 11. Exact local Helmholtz hostile test — definition and PDE

1. L=pi sqrt(6)/k gives (pi/L)^2=k^2/6; mu^2=2k^2/3 and nu^2=k^2/6 with nu=mu/2.
2. The transverse eigenvalues for phi_1 and phi_2 are 2(pi/L)^2=k^2/3 and 5(pi/L)^2=5k^2/6.
3. Each longitudinal sine contributes respectively -mu^2 or -nu^2 to the x second derivative, so each summand and each of f_a,g_a satisfies (Delta+k^2)u=0.
4. The formulas are defined and analytic throughout the open box for every a>0. f_a vanishes at x=0, g_a at x=a, and both vanish on all lateral faces. No smooth obstacle realization is used.


Critical errors: none. Gaps: none.

## 12. Exact local Helmholtz hostile test — real/imaginary independence and transverse integrals

1. A constant real linear relation between real and imaginary parts on any nonempty open subset is a real-analytic identity and extends throughout the connected box.
2. There is an interior x with both longitudinal sine factors nonzero, since their zeros are discrete; the same reasoning applies to the reflected factors for g_a.
3. On that slice phi_1 is nonzero for interior y,z and phi_2/phi_1=2 cos(pi y/L) is not constant. Both coefficients in the relation must therefore vanish.
4. Sine orthogonality on (0,L) gives integral phi_1 phi_2=0 and each squared norm L^2/4=M_0.


Critical errors: none. Gaps: none.

## 13. Exact local Helmholtz hostile test — Green identity (5) and widths

1. Since f_a solves Helmholtz, q_Ha(f_a,g_a)=integral_boundaryHa partial_n f_a conjugate(g_a); smooth functions on a rectangular box justify the identity facewise.
2. At x=a the g trace vanishes; on lateral faces the g trace also vanishes. Only x=0 remains.
3. There partial_n f_a=-mu phi_1-i nu phi_2 and conjugate(g_a)=sin(mu a) phi_1-i sin(nu a) phi_2.
4. After orthogonality, the real-mode product is -M_0 mu sin(mu a); (-i)(-i)=-1 gives the imaginary-mode product -M_0 nu sin(nu a), proving (5).
5. At a_-=pi/(2mu), sin(mu a)=1 and sin(nu a)=sqrt(2)/2, giving -M_0 mu(1+sqrt(2)/4)<0.
6. At a_+=3pi/(2mu), sin(mu a)=-1 and sin(nu a)=sqrt(2)/2, giving M_0 mu(1-sqrt(2)/4)>0. These are exact trigonometric calculations, not numerical certificates.


Critical errors: none. Gaps: none.

## 14. Exact local Helmholtz hostile test — phase rotation and scope

1. Replacing g_a by e^{i theta}g_a preserves its PDE and zero boundary portions; the real/imaginary components transform by an invertible real rotation and remain independent.
2. Because q is conjugate-linear in its second argument, the cross-energy becomes e^{-i theta}q_Ha(f_a,g_a), which is the claimed phase rotation.
3. The two fixed widths already exhibit both signs with nonzero cross-energy. This bounded Lipschitz box is explicitly auxiliary, not a complete hidden component of a physical scattering pair.
4. Thus the example tests the sufficiency of the stated local conditions only and is not used to refute a global physical cancellation or uniqueness theorem.


Critical errors: none. Gaps: none.

## 15. A conditional support rigidity fact

1. Let K be the finite union of boundaries of the selected obstacles. Each is closed; hence if x belongs to boundary D_j but not K, there is a connected ball B about x disjoint from K.
2. For each selected obstacle, connectedness of B and absence of boundary points imply B is entirely inside the obstacle or entirely in its open exterior.
3. Its zero extension is respectively identically zero or an analytic Helmholtz solution throughout B. The finite linear combination representing W_j is consequently analytic on B.
4. If the span is interpreted as equality in a function space, all extensions are continuous, so almost-everywhere equality has the same pointwise representative on B.
5. The one-sided smooth boundary at x supplies a nonempty open obstacle-side set and a nonempty open exterior-side set in B. W_j vanishes on the former; analytic identity forces it to vanish throughout B and hence U_j vanishes on an open subset of G_j.
6. Since G_j is connected, analytic continuation gives U_j identically zero in G_j. Then its outgoing scattered part would equal -exp(ik x dot d) outside a ball.
7. That is impossible: along the direction -d, the radial Sommerfeld expression (partial_r-ik)(-exp(ik r omega dot d)) has nondecaying magnitude 2k. This uses k>0, fixed nonzero incident amplitude and physical outgoing scattering.
8. The contradiction proves boundary D_j is contained in K, for every member; no finiteness of the whole family is required once the finite selected span is assumed.
9. No existence of the finite span, finite cardinality, distinct equal-data example or original global uniqueness result follows or is claimed.


Critical errors: none. Gaps: none.

## 16. Full-proof assumption and scope audit

1. Smoothness and one-sidedness supply the zero-extension/traces and local two-sided geometry; boundedness supplies a common outer sphere and a unique unbounded overlap component.
2. Equal full complex far fields and the identical incident wave supply outer equality. Connected individual exteriors are essential for global continuation in the conditional support argument.
3. Real k gives the Hermitian energy and real diagonal; k>0 and coefficient-one incidence guarantee the physical nontriviality used in support rigidity.
4. No connectedness of pairwise common exteriors was inserted. The numerical value one is stronger than needed for nontriviality but is preserved; no amplitude renormalization occurs.
5. The proof is internally complete modulo the standard named analytic/PDE facts scheduled for reference checking. There is no first unsupported mathematical implication in the scoped deductions audited here.


Critical errors: none. Gaps: none.

## Reference verification

### citation_inventory

No external paper is cited by author/title/theorem number. Standard Rellich uniqueness, analytic continuation, Sobolev trace/extension, Green identity and the Dirichlet spectral principle are invoked.

The named standard dependencies were additionally searched using the required arXiv-first order. Historical packet references are not mathematical premises.







### rellich

Let k>0. Let u be a radiating solution of (Delta+k^2)u=0 in the exterior of a bounded set in R^3, satisfying the Sommerfeld radiation condition. If its far-field pattern vanishes identically on S^2, then u vanishes outside a containing ball; unique continuation implies it vanishes throughout the connected exterior component.

The source assumes H^2_loc(R^n) intersect C^0 global fields, homogeneous Helmholtz outside bounded Omega, equal complex far fields and r^((n-1)/2)(partial_r-ik)u tending to zero. Its conclusion concerns points connected to infinity, not all complementary components.

Its extra global regularity is met for outer-field verification by a smooth cutoff: multiply each scattered field by a radial cutoff zero on a ball containing all obstacles and one outside a larger ball, then extend by zero. The resulting global smooth fields retain their far fields and radiation and solve Helmholtz outside the larger ball. Apply Lemma 3.5 there, then continue the original difference in its unbounded common-exterior component. No H^2 property of the obstacle zero extensions is asserted.

Source: [Blasten–Liu, Lemma 3.5 and Definition 3.4, printed p.13; radiation convention (2.1).](https://arxiv.org/pdf/1808.01425)

The retrieved 2D Neumann half-space result and Beltrami theorem are inapplicable. The 2D Cakoni–Colton passage was not used as a 3D Rellich theorem.

### green_trace

Let Omega be a bounded smooth domain. A function in H^1(Omega) with zero trace has an H^1 zero extension. If u is smooth up to the boundary and Delta u=-k^2 u, then for every v in H^1(Omega), the integral of grad u dot conjugate(grad v)-k^2 u conjugate(v) over Omega equals the integral of the outward normal derivative of u times conjugate(v) over the boundary.

On a Lipschitz domain the H^1 trace kernel is H_0^1, whose zero extension belongs to H^1. Green's first identity on bounded C^1 domains extends to H^1 tests by density and bounded trace. Higher boundary regularity applies to smooth Dirichlet data.

Only the obstacle boundary is extended across: local cutoffs eliminate the outer sphere when applying the zero-trace extension statement. Original E_i boundaries are smooth. Smooth test approximation, Cauchy-Schwarz and trace continuity pass the Green identity to W_j. Bootstrapping -Delta U_i=k^2 U_i near the smooth zero boundary gives the required normal trace; the outer sphere lies in an analytic interior region.


Source: [Theorems 3.10, 3.19, s=1,p=2](https://people.tamu.edu/~guermond/M661_FALL_2023/chap03.pdf)
Source: [Theorem 2.23; Theorem 4.31](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

Fractional half-Laplacian and H^2 second-Green identities do not directly establish the requested first-Green/H^1 statement. Web fallback supplies the correct standard setting; lack of an arXiv hit is a retrieval outcome, not a proof defect.

### analyticity

Solutions of (Delta+k^2)u=0 on an open set in R^3 are real analytic; an analytic solution zero on a nonempty open set vanishes on its connected domain.

C^2 harmonic functions on open subsets of R^n are real analytic.

For each Helmholtz solution the lift h(x,t)=e^{kt}u(x) is harmonic in one higher dimension because Delta_(x,t)h=e^{kt}(Delta_x u+k^2u)=0. Apply harmonic analyticity to its real and imaginary parts, then restrict to t=0. Analytic identity on connected sets gives the continuation used in the proof.

Source: [Theorem 2.10 (harmonic analyticity).](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)



### spectral

Let Omega be a bounded smooth domain and let lambda_j be the Dirichlet eigenvalues of -Delta, counted with multiplicity. If V is a complex linear subspace of H_0^1(Omega) and the integral of |grad v|^2-k^2|v|^2 is nonpositive for every v in V, then dim V is at most the number of eigenvalues lambda_j less than or equal to k^2.

The Dirichlet realization of a symmetric uniformly elliptic operator on a bounded domain has discrete real spectrum, finite multiplicities, and a complete L^2 eigenbasis. Specialize to -Delta on B_R and complexify.

Projection onto eigenvectors with lambda<=k^2 is injective on a q-nonpositive subspace: a nonzero vector in the kernel has strictly positive energy by its spectral expansion. Therefore the count must include the eigenvalue k^2 if present. No unconditional nonpositivity is inferred.

Source: [Section 4.10, Theorem 4.25.](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

The retrieved submanifold, drifting-Laplacian and CR eigenvalue estimates are not the needed variational statement. The primary web text supplies the spectral theorem; the required dimension consequence was derived explicitly.

## Independent limited-section check

- Transverse eigenvalues plus longitudinal squares give k^2 for both modes.
- The partial Dirichlet traces, real/imaginary independence on every open subset, exact Green signs and the two width evaluations are correct.
- Phase multiplication rotates cross-energy by the conjugate phase and preserves independence.
- Finite selected-boundary union leaves an analytic ball; obstacle-side vanishing propagates to exterior-side vanishing.
- Connected individual exterior and nonzero plane wave plus outgoing scattered field justify physical nontriviality.
- No first unsupported implication, critical error or gap in the assigned sections.

Parent independently reconstructed all these steps. Agreement is not itself mathematical evidence.

## First unsupported line and scope boundary

No unsupported line was found within the declared scoped theorem. The first unresolved arrow for the discussed larger route is: physical equal-data hypotheses imply M is negative semidefinite for every finite subfamily. This is outside the verified conclusion. Even that arrow would not restore the stated binary counting argument by itself.

## Reproducibility

Read prompt.md unchanged, then statement_checks.json and reference_checks.json in their stored order. Recompute the displayed symbolic deductions by hand. arxiv_search_raw.json preserves the actual native retrieval responses; source URLs and exact theorem locations above permit reference reinspection. helper_audit.json records the independent bounded review. Native memory JSONL channels retain timestamps.

The mathematical calculations are exact analytic/trigonometric deductions. No floating-point computation, external executable mathematical certificate, or Lean formalization is claimed. No computational source is therefore required beyond the audit records.

