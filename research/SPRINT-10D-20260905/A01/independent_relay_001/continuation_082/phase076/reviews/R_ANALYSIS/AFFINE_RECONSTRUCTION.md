# Independent reconstruction of the lead's common-affine strain test

This is a nonauthor reconstruction of the mathematical claim sent by the lead at 04:54 UTC, pending a complete byte-bound lead candidate. It is not a review of an unseen complete proof. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. The exact original physical class, coefficient-one plane, fixed k and fixed d are retained.

## Statement being checked

Suppose distinct original admissible obstacles D1,D2 have equal full complex far fields at k. Let X(x)=Mx+b be a common real affine velocity, S=(M+M^T)/2. Consider the actual paths D_j(t)=(I+tM)D_j+t b for small t, with t=0 the base obstacles, and keep the incident plane fixed. If S is nonzero positive semidefinite or nonzero negative semidefinite, the two far-field shape derivatives cannot be equal.

More generally, if those derivatives are equal, then on the directed fixed rough defect Omega one must have

    integral_Omega grad u_a . S grad u_b = 0  (a,b=1,2),

where u_1=Re U2 and u_2=Im U2 at the base point.

## Exact direct-problem derivative dependency

The needed shape differentiability statement is: for a smooth actual boundary deformation with velocity X, the Eulerian derivative w_j is a homogeneous outgoing Helmholtz field in G_j and has boundary value

    w_j=-(X.nu_j) partial_nu_j U_j.

It is smooth up to its fixed original wall. The far-field derivative is its far field. This statement must be proved for the actual fixed-plane problem; it cannot be replaced by pulling back the physical field under a non-isometric affine map and asserting that Helmholtz stays invariant. A small real affine map is a diffeomorphism, so admissibility is preserved along the path. Standard differentiation of the combined boundary integral equation after pulling all integration surfaces back to the fixed smooth wall is one sufficient derivation of the stated shape dependence.

## Reconstruction

By outgoing uniqueness and continuation, base far-field equality gives U1=U2 on the unbounded common component E. If the shape derivatives agree, the outgoing homogeneous difference w1-w2 has zero far field and gives w1=w2 throughout E.

Set z_j=w_j+X.grad U_j. On each own wall grad U_j=nu_j partial_nu_j U_j, because the full tangential derivative of the zero trace vanishes. Consequently z_j has zero whole own-wall trace. On E both U and their gradients, and both w, agree, so z1=z2 there. Exactly the original rough-defect construction gives z2=0 on the whole boundary of Omega. Its zero own-wall extension is Lipschitz; the distance cutoff gives z2 in H01(Omega). The same is true of u=U2.

For the affine field X, the commutator is exact:

    (Delta+k^2)(X.grad u)=X.grad((Delta+k^2)u)+2 sum_ij M_ij partial_ij u
                        =2 S:Hess u.

Thus L z2=2 S:Hess u. No affine invariance of a finite-dimensional cavity eigenspace is claimed or required.

Taking real and imaginary parts gives L z_b=2 S:Hess u_b. Test against u_a in H01(Omega). This is legitimate first for compact test functions and then by density, since every involved field and its derivatives are bounded on the bounded physical region. Integrate one derivative in the Hessian term; the H01 test has no boundary term. The left weak pairing vanishes because z_b is also H01 and L u_a=0. Hence

    0=-2 integral_Omega grad u_a . S grad u_b.

The sign is immaterial to the zero, and every index in the displayed Gram identity is justified. Summing a=b gives the complex Hermitian energy version.

If S is positive semidefinite and nonzero, diagonalize it over R. Its energy is a sum of nonnegative directional derivative norms and at least one coefficient is positive. Therefore some nonzero direction e satisfies partial_e u_a=0 almost everywhere. Extend u_a by zero to R3; H01 membership makes this an H1 function with compact support and no first-derivative jump. H1 line slicing along e makes it almost everywhere constant on each line; compact support makes each constant zero. Thus u_a=0. Applying this to both real phases contradicts nonzero U2. For negative semidefinite S use -S.

## Hostile checks and scope

Translations and rotations have S=0 and are correctly not excluded. In particular simultaneous translation multiplies the base far-field difference by a phase, so at an equal-data pair its derivative is indeed zero. A claim excluding all nonzero affine velocities would fail this exact physical check.

Indefinite S is not excluded: the quadratic energy can cancel. The full 2 by 2 Gram condition gives extra necessary identities but no contradiction without another sign or realization argument. The conclusion is derivative transversality only, not an exclusion of an isolated exact pair. The first original open arrow remains the existence or exclusion of that base coincidence.

## Review boundary

The commutator, fixed rough-domain argument, Gram condition and semidefinite contradiction are fully reconstructed above. The new direct-problem shape differentiability statement is an explicit dependency to audit in a complete lead candidate. No unseen proof, hidden axiom, physical counterpair or endpoint theorem is accepted here.
