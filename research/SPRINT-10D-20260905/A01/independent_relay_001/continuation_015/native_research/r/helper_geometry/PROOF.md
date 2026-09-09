# Dependency boundary and conventions

This file proves the scoped theorem in STATEMENT.md. It does not prove either original terminal alternative. An eigenfunction on an arbitrary bounded open set A means a nonzero v in H_0^1(A; R) satisfying

    integral_A grad(v) dot grad(phi) = k^2 integral_A v phi

for every phi in H_0^1(A; R). Here H_0^1 is the closure of C_c^infinity(A) in H^1, rather than a boundary trace definition.

The following standard analytic facts are used with their stated scopes.

* Smooth exterior Dirichlet regularity: a local H^1 solution of the Helmholtz equation on the exterior side of a C-infinity boundary, with C-infinity Dirichlet data, is C-infinity up to that boundary on compact subsets. Interior solutions of the constant-coefficient Helmholtz equation are real analytic. The real and imaginary parts separately solve that real equation. Consequently a solution that vanishes on a nonempty open subset of a connected open set vanishes throughout that set. Local regularity suffices; no boundary-component connectivity is used.
* Spherical harmonic completeness and radial separation: projection of a smooth exterior Helmholtz solution onto a spherical harmonic of degree ell solves f'' + 2 f'/r + (k^2 - ell(ell+1)/r^2)f = 0. Its two fundamental solutions are the spherical Hankel functions h_ell^(1)(kr) and h_ell^(2)(kr). For fixed ell their leading asymptotics are respectively (-i)^(ell+1) exp(ikr)/(kr) and i^(ell+1) exp(-ikr)/(kr). The uniform outgoing condition eliminates the second solution. Completeness holds in L^2(S^2).
* Sobolev composition and interior approximation: composing a real H^1 function with a Lipschitz scalar function vanishing at zero preserves H^1, with the almost-everywhere chain rule. An H^1 function whose support is a compact subset of an open set A lies in H_0^1(A): extend it by zero away from its compact support and mollify with radius smaller than its distance to A's complement. This assertion imposes no regularity on boundary(A).

These are foundational local PDE and Sobolev facts, not additional inverse-scattering assumptions. The only retrieved research source used for context is David Colton and Rainer Kress, *Looking Back on Inverse Scattering Theory*, paper_id = OWP-2017-24, DOI 10.14760/OWP-2017-24, arXiv id = not used. Section 2 and its complete Theorem 2.2 proof were downloaded, extracted, and read. The source assumes a connected C^2 obstacle boundary. That additional assumption is not imported here. Its Lemma 2.1 is applied below only outside a ball, where its assumptions hold, and is also justified by radial separation below.

The source's full cited Lemma 2.1 statement, with its standing domain assumptions expanded, is: if D is a bounded domain in R^3 with connected C^2 boundary and w is a local H^1 radiating solution of (Delta + k^2)w = 0 in R^3 \\ closure(D), for real k > 0, whose far-field pattern vanishes identically, then w vanishes identically in that exterior. Here radiating means r(partial_r w - i k w) tends uniformly to zero. Its section 2 defines the far-field coefficient by the uniform expansion w(x) = exp(i k |x|) w^infinity(x/|x|)/|x| + O(|x|^-2). Our usage has D equal to a ball.

# lemma lem:exterior-equality-and-decay

## statement

Under the physical hypotheses of STATEMENT.md, U_1 = U_2 on E, the unbounded common-exterior component. Moreover u_j^s(x) = O(|x|^-1) uniformly as |x| tends to infinity.

## proof

Choose a ball B_R containing both obstacle closures in its interior. The difference w = u_1^s - u_2^s solves the homogeneous Helmholtz equation outside B_R, is outgoing, and has zero far field. Its projection f_ell,m(r) onto any spherical harmonic is a multiple a_ell,m h_ell^(1)(kr): the incoming Hankel solution is ruled out by the outgoing condition. Zero far field gives f_ell,m(r) = O(r^-2). The displayed leading asymptotic of h_ell^(1) forces a_ell,m = 0. Completeness gives w = 0 on every sphere of radius greater than R, and hence outside B_R. Since the same incident wave occurs in both fields, U_1 - U_2 = w. Real analyticity on the connected set E extends this equality to all of E. No extension into another common-exterior component is made.

For completeness, the usual outgoing exterior representation on the fixed sphere gives

    u_j^s(x) = integral_(partial B_R) [u_j^s(y) partial_(nu_y) Phi_k(x,y)
                                      - Phi_k(x,y) partial_nu u_j^s(y)] dS_y,
    Phi_k(x,y) = exp(i k |x-y|)/(4 pi |x-y|),

where nu is the normal pointing out of the ball. This follows from Green's second identity in an annulus and the outgoing condition. For y on the fixed sphere, Phi_k and its y derivatives are O(|x|^-1) uniformly as |x| tends to infinity. The Cauchy data are smooth on that sphere. The integral therefore gives the asserted uniform O(|x|^-1) estimate. Equivalently it follows from the uniform far-field expansion used in the measurement convention. The exact far-field normalization constant is irrelevant to both zero-difference and this decay statement.

# lemma lem:component-topology

## statement

Let D_1,D_2 be as in STATEMENT.md, without any field assumptions. Write O = G_1 intersect G_2, and let E be its unbounded component. Then

    boundary(E) is contained in boundary(D_1) union boundary(D_2).

Each Omega_j = G_j \\ closure(E) is bounded open. Every bounded component of O lies in both Omega_j. If the obstacles are distinct, at least one Omega_j is nonempty. For any nonempty component C of Omega_j,

    boundary(C) is contained in boundary(Omega_j)
    boundary(Omega_j) is contained in boundary(D_j) union [G_j intersect boundary(E)].

## proof

Outside a ball containing both closures, O is connected. It belongs to a unique component E; any unbounded component would meet this connected outside region and hence equal E. A point of boundary(E) cannot be inside O: a sufficiently small ball contained in O would be connected and, on meeting E, would lie wholly in E. It cannot be inside either D_j, since E is disjoint from closure(D_j). Thus boundary(E) is contained in the union of the two obstacle boundaries.

Omega_j is an intersection of the two open sets G_j and R^3 \\ closure(E), and is inside a sufficiently large ball. A point in a component of O other than E has a ball in O belonging to its own component; the ball is disjoint from E, so the point is outside closure(E). This proves the bounded-component assertion.

Because a smooth open domain is locally on one side of its boundary, it is regular open: D_j = interior(closure(D_j)). If both D_1 \\ closure(D_2) and D_2 \\ closure(D_1) were empty, their closures would agree, and regular openness would give D_1 = D_2. Therefore, for distinct obstacles, after interchanging the indices there is a point in D_2 \\ closure(D_1). The entire open set D_2 is disjoint from closure(E). This point lies in Omega_1, proving nonemptiness of at least one discrepancy set.

For a point x in boundary(Omega_j), closure(Omega_j) is contained in closure(G_j). If x is not in G_j, it lies in boundary(G_j) = boundary(D_j). If x is in G_j, work in a small ball contained in G_j. There Omega_j is precisely the complement of closure(E). Consequently x belongs to boundary(closure(E)), which is contained in boundary(E). This proves the second boundary inclusion. Finally, if a point of boundary(C) lay in Omega_j, a small connected ball in Omega_j meeting C would lie entirely in C, contradicting its being a boundary point. Since closure(C) is contained in closure(Omega_j), this proves boundary(C) is contained in boundary(Omega_j).

# lemma lem:continuous-zero-boundary-implies-h-zero

## statement

Let A be any bounded open subset of R^3, without boundary regularity assumptions. Suppose v is real, belongs to H^1(A) intersect C^1(A) intersect C(closure(A)), and equals zero at every point of boundary(A). Then v belongs to H_0^1(A).

## proof

For epsilon > 0 set

    T_epsilon(v) = sign(v) max(|v| - epsilon, 0).

The set K_epsilon = {x in closure(A): |v(x)| >= epsilon} is compact and contained in A, because closure(A) is compact and v is continuous and zero on boundary(A). The function T_epsilon(v) belongs to H^1(A) by the scalar chain rule and has support in K_epsilon. Interior mollification therefore places it in H_0^1(A).

Its L^2 distance to v is at most epsilon times the square root of |A|. Almost everywhere,

    grad(T_epsilon(v)) = 1_(|v|>epsilon) grad(v).

To justify convergence of these gradients without assuming anything about the zero set, note that grad(v) = 0 almost everywhere on {v=0}. Indeed, where grad(v) is nonzero the implicit function theorem locally makes {v=0} a two-dimensional graph, hence a set of three-dimensional measure zero; a countable subcover proves the assertion. Dominated convergence, with dominating integrable function |grad(v)|^2, now gives convergence in H^1(A). The closedness of H_0^1(A) yields v in that space.

Applying the argument to real and imaginary parts yields its complex-valued version. It does not assert that arbitrary a.e. zero extensions characterize H_0^1 on arbitrary open sets; it uses the stronger continuous zero boundary values explicitly proved in this problem.

# lemma lem:physical-real-imaginary-independence

## statement

For any single admissible obstacle D and its coefficient-one physical plane-wave total field U at the fixed k,d, the functions Re U and Im U are real linearly independent on every nonempty open subset of the connected exterior G_D.

## proof

Suppose a Re U + b Im U = 0 on some nonempty open subset, with real constants a,b. The left side solves the real Helmholtz equation. Real analytic continuation on the connected exterior implies the same identity throughout G_D. For a unit vector e perpendicular to d, fix an arbitrary real t and consider x_R = t d + R e. For large R these points are outside the obstacle and |x_R| tends to infinity, while x_R dot d = t. Since the scattered field is O(|x_R|^-1), the identity tends to

    a cos(k t) + b sin(k t) = 0.

Taking t = 0 and t = pi/(2k) gives a = b = 0. This preserves the coefficient-one incident wave exactly. It requires only individual-exterior connectivity, not connectivity of D or of its boundary.

# theorem thm:full-class-discrepancy-region

## statement

Fix the original k > 0 and d in S^2. Let D_1 and D_2 be distinct bounded open subsets of R^3 with C-infinity boundary and connected individual exteriors G_j = R^3 \\ closure(D_j), with no assumption that either obstacle or its boundary is connected. Let U_j = exp(i k x dot d) + u_j^s be their physical sound-soft total fields, with coefficient-one incidence and outgoing scattered fields. Suppose their full complex far fields under the same normalization coincide for every observation direction. Let E be the unbounded connected component of G_1 intersect G_2 and let Omega_j = G_j \\ closure(E).

Then each Omega_j is bounded and open, at least one is nonempty, and every bounded common-exterior component lies in both Omega_j. For each nonempty Omega_j and every nonempty connected component C of Omega_j, U_j is not identically zero on C, belongs to H_0^1(C; C), and vanishes continuously on the entire topological boundary of C. Its real and imaginary parts are two linearly independent real weak Dirichlet eigenfunctions at k^2. These conclusions also hold on the whole Omega_j. No transversality, nesting, common-exterior connectivity, regularity of boundary(Omega_j), size bound, spectral simplicity, or additional incidence is assumed.

## proof

The topology lemma supplies all the set assertions. Fix j with Omega_j nonempty. Smooth exterior regularity shows U_j is continuous on the closure of G_j and smooth up to its own obstacle boundary on compact sets. Since Omega_j is bounded, U_j and its first derivatives are bounded on its closure as approached through G_j; in particular U_j restricted to Omega_j belongs to H^1(Omega_j) and C(closure(Omega_j)). Its restriction is smooth inside that set.

We prove U_j vanishes at every boundary point of Omega_j. At a point of boundary(D_j), this is its physical sound-soft boundary condition. Any remaining boundary point x lies in G_j intersect boundary(E), by the topology lemma. The inclusion for boundary(E) then forces x to lie on boundary(D_(3-j)), because x in G_j excludes boundary(D_j). Choose points x_n in E tending to x. The exterior-equality lemma gives U_j(x_n) = U_(3-j)(x_n), and smooth boundary continuity for the other obstacle gives U_(3-j)(x_n) tending to zero. Interior continuity of U_j near x therefore yields U_j(x) = 0. This argument uses no field equality inside a bounded common-exterior component.

The zero-boundary truncation lemma applied separately to Re U_j and Im U_j now gives U_j in H_0^1(Omega_j; C). If C is a component, its boundary is contained in boundary(Omega_j), so the same continuity, H^1, and zero-boundary argument gives U_j in H_0^1(C; C), with no regularity assumption on boundary(C).

Because C is a nonempty open subset of G_j, the physical-independence lemma gives real linear independence of Re U_j and Im U_j on C and also on Omega_j. They are consequently both nonzero. Each satisfies (Delta + k^2)v = 0 classically inside C. Integration against a compactly supported smooth real test function gives the displayed weak Dirichlet equation; density and the H^1 membership extend it to all H_0^1(C; R) test functions. This proves that both are real Dirichlet eigenfunctions at k^2. The identical argument applies on the whole Omega_j.
