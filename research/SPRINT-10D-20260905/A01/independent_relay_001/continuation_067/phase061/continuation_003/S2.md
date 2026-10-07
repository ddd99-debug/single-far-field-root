# Localized real physical shape control through second order

This is a complete supporting statement for mechanism P, not the original uniqueness theorem or an original counterpair.

Fix the original k>0,d in S2 and p(x)=exp(ik x dot d), coefficient one. Let B,C be nonempty bounded open one-sided C-infinity obstacles with disjoint closures. Assume the exteriors of B, C and B union C are connected. No connectedness of the obstacles or their boundaries, symmetry, convexity, size or spectral-multiplicity restriction is imposed. Let Xi be ANY nonempty relatively open subset of Gamma_C=boundary C. All normals point out of the solid into the fluid.

For real rho in C_c^infinity(Xi), let C_(t,rho) be the obstacle with boundary x+t rho(x)nu_C(x), for all sufficiently small positive and negative t. It is realized by a smooth ambient diffeomorphism fixing B and infinity. Let U_t=p+s_t be the ACTUAL sound-soft solution for B union C_(t,rho), with outgoing s_t and zero total trace on ALL boundaries. Set

    G(t,rho)=partial_nuB U_t|Gamma_B,
    J1(rho)=d_t G(0,rho),
    J2(rho)=d_t^2 G(0,rho).

The derivatives are Eulerian on the fixed B and exist smoothly there. View Y=L2(Gamma_B;C) as a REAL Hilbert space with pairing Re integral conjugate(z)y.

**(A) Full real adjoint.** Put g=partial_nuC U_0. For z in Y let v_z be the outgoing homogeneous exterior Dirichlet solution with whole traces conjugate(z) on B and zero on C, interpreted by the L2 boundary solution. It is smooth near C; put q_z=partial_nuC v_z. Then

    <z,J1(rho)>_R = -integral_C rho Re(g q_z).

Thus z annihilates all J1(rho), rho supported in Xi, exactly when Re(g q_z)=0 on Xi. No division at zeros of g is intended.

**(B) A first-order annihilator cannot persist through every second physical response.** If z annihilates all J1(rho) and all J2(rho), rho in C_c^infinity(Xi;R), then z=0. Equivalently, every NONZERO first-order annihilator is detected by some actual second shape derivative supported in Xi. Consequently

    closure_R span {J1(rho),J2(rho):rho in C_c^infinity(Xi;R)} = Y.

For a first-order annihilator the exact quadratic formula is

    <z,J2(rho)>_R = 2 Re integral_C rho q_z Lambda_CC(rho g),

where Lambda_CC is the FULL outgoing Dirichlet-to-Neumann block on C with zero Dirichlet trace on B. Every interaction with B and all components of C is retained.

**(C) Projected and actual-family scope.** The same dense-real-span statement holds after orthogonal projection Q onto the complement of ANY finite-dimensional complex subspace N of smooth functions on Gamma_B. In every sufficiently small C-infinity normal-graph neighborhood of C, using controls supported in Xi, the closed real affine hull of the ACTUAL normal traces G is all Y (and its projection is QY). This is a statement about affine hulls and shape jets. It asserts neither density of the nonlinear attainable set, a two-sided quadratic cone, a bounded right inverse, quantitative correction, nor attained zero.

**(D) Exact physical consequence for a hypothetical nested ambiguity with a common obstacle.** Additionally let A be original-admissible, closure(A) compactly contained in B, Omega=B minus closure(A) connected and smooth, and assume A union C has connected exterior. Let E be the COMPLETE complex Dirichlet k^2 eigenspace on Omega, with no multiplicity bound, and N(E)={partial_nuB phi|Gamma_B:phi in E}. If the actual fields for A union C and B union C have identical complete complex far fields for the SAME fixed unit plane, then for EVERY Xi above there exists one real smooth rho supported in Xi such that, for ALL sufficiently small t!=0, the complete complex far fields of A union C_(t,rho) and B union C_(t,rho) differ. The projected normal mismatch leaves zero at first or second order in t. All old A/B and common C components remain; topology and original admissibility persist.

This last assertion starts from an explicitly hypothetical exact pair and explicitly perturbs its common C. It does not construct such a pair, exclude isolated pairs, infer an arbitrary connecting path, cover the no-common-component or transverse-contact alternatives, or prove original full-class uniqueness. Original problem remains UNRESOLVED; no original formalization is claimed.


---

# New downstream extension (E): actual descent and the remaining phase-lock

Retain ALL definitions and hypotheses of S(A)-(D), supplied in full with this statement. Fix N and Q as in (C), independently of the controlled C-shape. Define the actual complete normal-mismatch objective

    F(C)=Q partial_nuB U_(B union C),
    J(C)=1/2 ||F(C)||_L2(Gamma_B)^2.

Suppose F(C)!=0 and J is stationary under every real smooth normal graph supported in Xi. Let z=F(C), let v_z and q_z be the ACTUAL outgoing adjoint boundary solution in (A), and put g=partial_nuC U_(B union C). On any small patch V compactly contained in Xi where g!=0, write

    g=R exp(i theta), R>0,    q_z=i b conjugate(g), b real smooth.

Then:

1. If at some x in V the two surface covectors db and dtheta are nonparallel, or dtheta!=0 and db is a negative scalar multiple of dtheta, there exists ONE real rho in C_c^infinity(V) such that for every sufficiently small nonzero t, the ACTUAL admissible same-unit-plane solution satisfies J(C_(t,rho))<J(C).

2. Consequently a nonzero local minimum in the C-infinity normal-graph topology must satisfy, on every such patch,

       db=lambda dtheta, lambda>=0 wherever dtheta!=0.

   In a local phase coordinate this means b=beta(theta), beta'>=0. At critical phase points this principal-symbol conclusion alone imposes no additional pointwise condition.

The proof uses the complete second derivative and every B/C interaction. It selects a finite smooth high-frequency real shape and THEN a sufficiently small physical deformation; it gives no uniform step size, bounded inverse or infinite iteration. It does not exclude the monotone phase-locked case, prove existence/absence of positive-residual local minima in general, establish attained zero, or solve the original inverse problem. In the shell case N=N(E), J=0 is the exact OLD matching interface (8.1); no spectral subspace is allowed to vary independently of the walls.
