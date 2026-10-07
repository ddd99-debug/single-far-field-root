# Actual multiphase trace, common-wall collision cost, and a full-eigenspace collar test

This is a standalone SCOPED physical result, not the original full-class uniqueness theorem. Fix the original k>0 and d in S2 FIRST and p(x)=exp(ik x dot d), coefficient ONE. All actual obstacles are bounded open one-sided C-infinity sets with connected exteriors; only scattered parts are outgoing. The complete original alternative remains UNRESOLVED.

## Reused actual family (not new construction or prescribed modal data)

Use exactly the phase040 actual family, whose complete construction proof and outgoing foundations are appended. Let x1 be the first positive zero of j1, R=x1/k, L>R, and a(omega)=product_(j=1)^3(1-omega_j^2). Put

 C_e={R<r<L:(r-R)(L-r)a(omega)>e^2},
 T_D(x)=x+chi(r)D x,

where chi=1 near closure(B_R) and0 near and beyond S_L. The old REAL matrix tuning supplies D_e=sigma_e I+O(g_e), an actual incident direction v_e, and a rotation O_e v_e=d. Set S_e=I+D_e and the ACTUAL common obstacle C_e^phys=O_e T_(D_e) C_e. Write u_e for its actual original-unit-plane field. Its exact full Schur coefficients are alpha_e, A_e=|alpha_e|, c_e=alpha_e/A_e. The old complete real outgoing operator gives A_e>=c/sqrt(g_e), g_e>0, g_e->0, and

 ||u_e composed with O_e T_(D_e)/A_e
       - sum_j c_(e,j) phi_j||_H1(B_T) ->0,
 phi_j(y)=c0 j1(k|y|) y_j/|y|,

after zero extension, with real orthonormal phi_j on B_R. The two real columns Re c_e, Im c_e have least singular value at least1/8. These are exact actual-field antecedents; no cavity forcing or free matrix is introduced here. Write V_e=u_e composed with O_e T_(D_e), divided by A_e. Normalization is used only for estimates; u_e retains the original plane coefficient.

For a smooth real rho on S2 define the nearby target

 K_(e,rho)=O_e S_e {r omega:0<=r<R+rho(omega)}.

Require closure(K_(e,rho)) disjoint closure(C_e^phys), and require their union to be original-admissible when comparing far fields. No spectral multiplicity, symmetry, analyticity or derivative bound on rho is imposed beyond smoothness and the C0 bound below. B is only a target for u_e.

## A. Complete nearby nonaffine trace and phase bound

There exist delta,c,C>0, independent of sufficiently small positive e, such that for every such target with ||rho||_infinity<delta, one of a fixed finite collection of spherical patches P_q away from all six passages satisfies

 |u_e(O_e S_e(R+rho(omega))omega)|
       >= c A_e [r_e(omega)-R-rho(omega)]  on P_q,

where r_e is the actual inner common-wall radius, the smaller root of
 (r_e-R)(L-r_e)a=e^2. The bracket is strictly positive by disjointness. Consequently

 ||u_e|boundary K_(e,rho)||_L2
 >= c A_e ||r_e-R-rho||_L2(P_q)
 >= c A_e dist(closure K_(e,rho),closure C_e^phys)>0.       (A1)

Both actual real phases remain uniformly independent on the CURRENT target: the smaller eigenvalue of the real2-by-2 L2 Gram matrix of Re u_e, Im u_e on K_(e,rho) is at least c A_e^2, and its trace M_(e,rho) is between c A_e^2 and C A_e^2. Thus (A1) is a complete physical trace obstruction in a genuinely multiphase field, not constant-phase exclusion or an affine spectral test. Every such smooth nonaffine target fails the whole-zero-wall test, and the two actual complete far fields differ whenever the union is admissible.

There is also a union conclusion without the disjointness assumption: for EVERY smooth radial K_(e,rho) with this C0 bound, if C_e^phys union K_(e,rho) is original-admissible, its complete far field differs from that of C_e^phys, even if the sets overlap or their closures touch. Here no trace of u_e inside C is asserted. This last conclusion combines the new disjoint-target result with the old complete exposed-component rigidity proof, supplied in full.

On each fixed patch away from passages there is also the actual full-field asymptotic, uniformly in angular variables,

 u_e(O_e S_e R omega)/A_e
   = - e^2 beta (c_e dot omega)/[(L-R)a(omega)] + o(e^2),   (A2)

where beta=c0 k j1'(kR)!=0. All modes and old-wall feedback are retained.

## B. Unnormalized trace in this exact three-mode excitation

There are c,C,gamma>0 such that the scalar loss at the old cubic root obeys

 0<g_e<=C exp(-2gamma/e),
 A_e>=c exp(gamma/e),
 ||u_e|boundary K_(e,0)||_L2>=c e^2 exp(gamma/e)->infinity. (B1)

The old ratio ||trace||^2/M->0 remains valid and is not an absolute near-root. This exponential estimate is for the complete actual lifts/plane tuning of this family, not a rank-one radiation approximation, resonance lower-width theorem, or assertion about every multimode design.

## C. Actual nonlinear patch correction and relative geometry cost

For each selected P_q there is a scalar phase theta_e for which Re(exp(-i theta_e)V_e) has a uniformly nonzero radial derivative throughout a fixed inward collar of the ACTUAL common wall. Its unique zero on every ray in that collar is the common wall itself. Thus an exact real target retraction that cancels this phase on the patch reaches that existing wall; it does not construct a second disjoint wall. For inward gap h, the entire complex field has the uniform expansion

 V_e((r_e-h)omega)=-h partial_r V_e(r_e omega)+O(h^2),

with the actual complex derivative, uniform remainder, and no division at a normal zero. Finite fractions of the gap give legal patch motions; complete-wall contraction elsewhere is not asserted.

More generally, suppose a real smooth ambient flow Psi_t transports an initial pair of positively separated sets (K_0,C_0) to pairs (K_t,C_t) within the class in A at each t, with the ACTUAL field recomputed for C_t. Put d0=dist(closure K_0,closure C_0)>0 and I(t)=integral_0^t ||DV_s||_infinity ds. If M_t>=m0>0, then

 ||T_t||_L2>=c sqrt(m0) d0 exp(-I(t)).                    (C1)

Hence T_t->0 in this class with positive mass requires unbounded accumulated spatial Lipschitz cost. At one fixed positive-e common geometry, the same conclusion applies to target-only flows fixing C. A finite C0 displacement is not a bounded inverse-Lipschitz ambient cost. The nearby radial union endpoint is excluded by A even if contact/overlap is permitted; no claim about every touching/overlapping original endpoint follows.

## D. General fixed-shell, full-eigenspace exclusion collar

Independently let A,B be ANY fixed bounded open one-sided C-infinity sets with closure A compactly inside B, connected smooth Omega=B minus closure A, and connected exteriors as required by the original problem. A may be empty. Fix a relatively open nonempty smooth patch P with compact closure in boundary B. There exists delta_(A,B,P,k)>0 with the following property, without analyticity, symmetry or eigenvalue-multiplicity assumptions.

Let C be any original-admissible common obstacle with closure(C) disjoint from closure(B), with all required unions admissible. Suppose a part of its actual boundary is the outward normal graph

 {x+h(x) nu_B(x):x in P},  0<h(x)<delta_(A,B,P,k),

where h is smooth, and the entire open normal segments 0<t<h(x) are fluid. Then the ACTUAL U_(A union C) cannot have zero whole trace on boundary B. The corresponding two complete far fields differ.

The proof uses the full finite Dirichlet eigenspace and its subspace E^+ of functions admitting a homogeneous extension through the WHOLE outer boundary into some positive collar. E^+ is real and finite dimensional; a finite basis supplies one common collar, with no claim that every smooth-boundary eigenfunction extends. For the unique common extension E(e) and outer normal map N_P, the proof gives constants kappa,K>0 such that

 || E(e)(x+h nu)/h - N_P e ||_L2(P) <= K ||h||_infinity ||e||_L2(Omega),
 ||N_P e||_L2(P)>=kappa ||e||_L2(Omega)  for e in (E^+)_C. (D1)

This includes both real components and handles every normal zero without division by it. Any exact original-plane match would belong to this extendible space because its ACTUAL field is defined across B. No field is continued through C by assumption and no signed source is removed. The collar constant is fixed-shell dependent; no uniform small-T estimate or effective numerical radius is claimed in D.

## Exact limits

A-C concern a fixed explicit finite-open actual multiphase family and all stated nearby targets; D is a new fixed-shell/common-wall location constraint in a nested construction subclass. Neither is a reduction of arbitrary original competitors. No full nonlinear C-control inverse, controlled non-diagonal near-root, exact second wall, separate B-response estimate, small-J implication, or original terminal solution is supplied. The first original open arrow is complete actual whole-wall matching outside these proved common-wall collars, with affordable accumulated control and a distinct legal endpoint. All claims require fresh independent review before author acceptance.
