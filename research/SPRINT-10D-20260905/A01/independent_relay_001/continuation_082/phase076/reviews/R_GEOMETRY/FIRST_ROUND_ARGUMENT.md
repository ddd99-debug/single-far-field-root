# Independent R_GEOMETRY first-round argument

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Original input and COMMON_INPUT were read before INITIAL_JUDGMENT.md; the assigned C081 scope/result and B4 proof/foundations were read afterward. No current C082 author proof has been read as of this first-round file. The initial phase075 path lookup failed because the actual name is phase_075; the corrected exact files were read. Configured mathematical role gpt-6-astra/ultra; hidden backend identity remains UNVERIFIED. This is a self-authored diagnostic, requiring a separate reviewer before acceptance.

## Original target and the exact tested arrow

The original coefficient-one fixed-plane smooth-obstacle problem remains unresolved. This note tests only the implication

> A bounded global component of the nonzero set of a complex Helmholtz solution, with two independent real phases and nonzero phase winding, supplies a compact smooth whole zero wall.

The implication is false without additional physical hypotheses. The counterexample below is an entire finite standing-wave superposition, not an actual coefficient-one-plane-plus-outgoing field. It does not refute the original problem or the version of the arrow restricted to actual physical fields.

## Exact auxiliary field

Work first at k=sqrt(6). Define

    F(x,y,z)=sin(2x) sin(y) sin(z)+i sin(x) sin(2y) sin(z)
            =2 sin(x) sin(y) sin(z) (cos(x)+i cos(y)).

Every separated summand satisfies (Delta+6)F=0, since its three squared frequencies sum to 6. Hence F is an entire real-analytic complex Helmholtz solution.

Its zero set is exactly the union of the coordinate grid planes

    x in pi Z, or y in pi Z, or z in pi Z,

and the vertical lines

    x in pi/2+pi Z, y in pi/2+pi Z, z arbitrary.

Indeed a product in the displayed factorization is zero exactly when at least one sine factor is zero or cos(x)=cos(y)=0.

Let Q=(0,pi)^3 and L={(pi/2,pi/2,z):0<z<pi}. Then V=Q minus L is a bounded GLOBAL component of {F!=0}. It is path connected because ((0,pi)^2 minus {(pi/2,pi/2)}) times (0,pi) is path connected. Every path out of Q crosses a coordinate zero plane; thus no nonzero-set path exits V. Its closure is the closed cube and its boundary consists of the cube boundary together with L. In particular V has a nonsmooth boundary.

The two real phases are linearly independent. On Q the common positive factor can be canceled, and A cos(x)+B cos(y)=0 for all x,y implies A=B=0 by varying x and y independently. Restriction to V retains the same conclusion.

For 0<rho<1 set

    gamma(t)=(arccos(rho cos(t)), arccos(rho sin(t)), pi/2), 0<=t<=2pi.

This closed smooth loop is contained in V. Along it

    F(gamma(t))=a(t) exp(it),
    a(t)=2 rho sqrt(1-rho^2 cos(t)^2) sqrt(1-rho^2 sin(t)^2)>0.

Consequently its phase period is exactly 2pi, with winding number one. Thus adding the nontrivial phase-period condition does not repair the tested geometric implication.

For completeness, writing f=sin(x)sin(y)sin(z), the current is

    J=Im(conj(F) grad(F))=4 f^2 (cos(y) sin(x), -cos(x) sin(y), 0).

Its integral over V is zero: the removed line has zero volume and each nonzero component integrates an odd cosine factor on (0,pi). Each of J_x and J_y takes both signs. This remains an auxiliary test; it does not satisfy the physical incoming/outgoing condition.

## No compact C1 whole zero hypersurface exists anywhere

Suppose S is a nonempty compact embedded C1 two-dimensional manifold without boundary contained in {F=0}. Work on one connected component S0, which is compact.

First S0 must be contained in the union P of the coordinate grid planes. A point of S0 outside P has a neighborhood where {F=0} is contained in one vertical line. No embedded two-manifold can be locally contained in a line, contradicting the rank-two local parametrization of S0.

At every a in S0 only finitely many coordinate planes meet a sufficiently small neighborhood, and after further shrinking the only relevant ones are those containing a. Since S0 is C1 and contained in their union, its tangent plane T_a S0 is contained in the union of their tangent planes. One justification is to take a C1 curve in S0 representing any tangent vector and pass to a subsequence of secants lying in a fixed member of this finite collection. A two-dimensional linear space contained in a finite union of linear subspaces is contained in one member: otherwise finitely many proper linear subspaces would cover it, which is impossible (intersect with an affine line avoiding the finitely many exceptional directions). Therefore T_a S0 is one of the three coordinate two-planes.

The tangent-plane map is continuous and S0 connected, so its values in this finite discrete set are constant. The corresponding coordinate function therefore has zero differential everywhere on S0 and is constant. Thus S0 lies in one affine coordinate plane. Its local rank-two parametrizations show that S0 is open in that plane by the inverse function theorem. Compactness makes it closed there. The connected noncompact affine plane has no nonempty compact subset both open and closed. Contradiction.

This also excludes boundaries of any nonempty bounded one-sided C1 obstacle on which F vanishes. It excludes arbitrary selection of zero sheets, not only the naive cubic fill. Smoothing the cube cannot preserve the exact equation F=0 on the smoothed boundary.

## Normalization to any prescribed k>0

Put a=k/sqrt(6) and F_k(x)=F(a x_1,a x_2,a x_3). Then (Delta+k^2)F_k=0. Scaling transports the bounded component, winding loop, and impossibility of a compact C1 whole zero wall. Rotations transport these facts as well. No transformation here turns the auxiliary field into the original incident plane plus outgoing scattered field.

## Exact conditional conversion for an actual field

Let D be an original admissible obstacle, U its actual total field, and V a bounded global nonzero component in G_D. Put K=closure(D) union closure(V), and let H be the unbounded component of R3 minus K. Define D_star=R3 minus closure(H).

The boundary inclusion is

    boundary(H) subset boundary(D) union boundary(V).

To see this, any boundary point of H is in K, but not in the interior of K; if it were outside both boundaries it would be interior to D, interior to V, or outside K, each impossible. U extends continuously to the original wall with zero value, and U=0 on boundary(V) in G_D. Thus the whole boundary(H) carries the zero trace from H.

If, as an EXTRA hypothesis, D_star is bounded open with one-sided C-infinity boundary and exterior G_Dstar=H, then U restricted to H is the physical total field for D_star: it solves Helmholtz there, has the same coefficient-one plane plus outgoing part, and has zero whole boundary trace. Exterior Dirichlet uniqueness identifies it. D_star differs from D because V is contained in D_star while V is contained in G_D. Consequently this extra hypothesis produces a distinct exact same-data pair.

No smoothness of boundary(H), no one-sided regular-open property, and no equality G_Dstar=H may be silently inferred from the bounded component. The auxiliary field above shows that even analyticity, two real phases and a nonzero winding period leave a genuine smooth-wall extraction obstruction. It does not show this obstruction actually occurs for a physical coefficient-one-plane field.

## Comparison-origin restrictions independently checked

For a hypothetical same-data pair, let E be the UNBOUNDED component of G_1 intersect G_2. Rellich gives U_1=U_2 only in E. The canonical Omega_2=G_2 minus closure(E) retains bounded common-fluid pockets. A point of boundary(E) lying in G_2 lies on boundary(D_1), and equality approached from E gives U_2=0 there. This produces exposed smooth zero-wall patches in G_2. It does not make an entire component of boundary(D_1) lie inside G_2 or prove agreement in every hidden common-fluid pocket. No nesting or connected-boundary assumption is justified.

The complete B4 proof and CARRYING_FOUNDATIONS were actually read. Their rough-cutoff global-component statement is stronger than a local chamber assertion and is retained exactly. The cube test must not be advertised as a physical counterexample or as an additional actual V.

## Dependencies

The auxiliary counterexample and topology proof above are elementary explicit deductions with no imported paper theorem. Conditional physical conversion uses the exact outgoing uniqueness and regularity statements/proofs in phase_075/tasks/B4/CARRYING_FOUNDATIONS.md, F1-F3; the canonical comparison proof is phase_075/tasks/B4/PROOF.md Sections 1-3. Their inherited acceptance is not enlarged.

Native theorem search was actually called for the extraction claim and a transverse-intersection angle claim. The first returned unrelated or overly remote results. Built-in search found general nodal-set background but no result needed for this explicit proof; no paper theorem is used on that basis. The second found arXiv:1902.05798, Theorem 8.3, which assumes planar obstacles, two incidences, and irrational corner hypotheses. It is not applied to this three-dimensional smooth one-incidence problem.

## First open arrow and reproduction

First open arrow: establish, or exactly refute by an original admissible pair, the additional physical compatibility that would turn an actual bounded global nonzero component into a second complete admissible smooth zero wall.

The auxiliary exact Fourier identity is reproduced by exact_cube_test.py using only the standard library and the installed interpreter. Its output is exact arithmetic, not a numerical certificate for the original scattering problem. No verifier, model session, descendant, Git, Goal, external workspace read, or installation was used.
