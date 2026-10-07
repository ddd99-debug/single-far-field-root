# Exact comparison limits and direct spectral Green reconstruction

AUTHOR_RESEARCH. Full ROOT_MONOPOLE_LIMIT_ADDENDUM_003 was read following
the preceding saved proofs. The derivation below supplies the explicit
comparison refinement requested by root and replaces the differentiable-
forward-map route where only a normalized limit is needed. Previous
proofs and warnings are preserved. No derivative of a selected SECTION,
no sorted eigenvalue derivative and no normal-R estimate is assumed.

## 1. An independently defined field on the whole actual fluid

For l=0,3 define

 V_l,z(y)=exp(-iz)phi_l(|y+z e3|)P_l((y3+z)/|y+z e3|).

This is given by an explicit formula, not by an unknown shell solution.
The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l implies that
V_l,z-h_l,z is the prescribed translated outgoing central multipole.
Its only singularity is -z e3. Since |z|=O(t), actual inner radius
a+rho_A is uniformly greater than a/2, and t is sufficiently small,
this point lies strictly inside A. Thus V_l,z solves Helmholtz on the
ENTIRE actual connected exterior of A and has the specified incident
h_l,z plus an outgoing remainder. Translation of a fixed outgoing
central multipole preserves the outgoing radiation condition.

Exterior Dirichlet uniqueness, applied on this very domain, gives

    U_A[h_l,z]=V_l,z+P_A[-V_l,z|boundary A],
    M_S h_l,z=V_l,z|boundary B-E_S(V_l,z|boundary A). (E1)

All values on the right are defined independently on the actual fluid
or its boundary. Nothing continues an unknown actual field through an
opponent's material, and no singularity is placed in the fluid.

## 2. Ordinary boundary Taylor on normalized actual sequences

Take any sequence with rho_i,n/t_n->h_i in C2 and z_n/t_n->Z, as
provided by the old fixed-width bounds. On either boundary, evaluate
the EXPLICIT smooth function V_l,z at (r_i+rho_i(theta))theta.
Since phi_l(r_i)=0, its tangential derivative on the seed wall and the
-i phase factor multiplying its seed value both vanish there. Ordinary
Taylor, uniformly on the compact spherical boundary, yields

 V_l,z_n((r_i+rho_i,n)theta)/t_n
       -> phi_l'(r_i)P_l(mu)[h_i(theta)+Z mu].       (E2)

The finite t_n remainder is O((||rho_i,n||_C2+|z_n|)^2) for this known
formula; after division it tends to zero. All angular derivatives
needed to give the normalized boundary data convergence are bounded
by the same explicit smooth field on a compact collar away from its
singularity. This does not differentiate any actual solution selection.

The whole outgoing cross-transfer E_S, pulled to the two reference
spheres, is uniformly bounded from L2(A_ref) to L2(B_ref) and converges
in operator norm to E0. The local C103 combined-field proof supplies
this fact: the inner boundary equation converges in L2 operator norm
under C2 graph convergence, its seed inverse is bounded, nearby inverses
converge by the resolvent identity, and the separated observation
kernels converge uniformly. All normal and area factors belong to
these operators. Apply this continuity to the NORMALIZED boundary
data in (E2), not to an unspecified o(1) unnormalized solution error.

Equation (E1) consequently proves exactly

    M_n h_l,z_n/t_n -> L_l k,
    k_i=h_i+Z mu,
    L_l k=-E0(alpha_l P_l k_A)+beta_l P_l k_B.        (E3)

Here alpha_l=-a^-2, beta0=-(ab)^-1, beta3=-(b^2 E3)^-1.
This recovers the synchronized PLUS sign and every source-center term.
It also directly proves ||M_S h_l,z||_2=O(t) uniformly, using the explicit
O(t) boundary values and the bounded full E_S. Multiplication by the
bounded phase and 1/zeta gives the particular monopole's O(t) bound.

Ordinary complete forward continuity for the fixed entire p gives
M_n p->M0p. Therefore the ACTUAL full affine zero divided by t_n gives

    L0 k+zeta_* L3 k+exp(-i chi_*)M0p=0.            (E4)

The exact seed source is retained separately for every parameter value;
no O(t) rate is needed for u_n,chi_n convergence. The source-center
column d_n=epsilon M_n H_z converges by the same complete exterior
continuity for its entire incident derivative. Its degree-four seed
coefficient is (R5), still nonzero uniformly over the compact cylinder.

The raw-trace proof, lead T2, and the stronger wall-only proof now use
(E3)-(E4) in place of a Frechet Taylor theorem for the full selected map.
Their limit-support and degree-seven/eight contradictions are unchanged.
No new physical state or finite-support actual wall is introduced.

## 3. Direct spectral Green limit with mass and normal convergence

The spectral rows can also be obtained without differentiating a chosen
spectral frame. Here are the needed convergence details, restricted to
their actual order. Let Psi_n map the fixed round shell to the actual
shell, using the two radial graph displacements with fixed radial
cutoffs. It converges to identity in C2. Its transformed energy and mass
are A_n=det(DPsi_n)DPsi_n^-1 DPsi_n^-T and J_n=det(DPsi_n), which
converge to I and 1 in C1. The actual full axial eigenspace at eigenvalue
one has dimension two; choose a real basis orthonormal in its TRUE
physical L2 mass, and pull it back to the fixed shell.

The equations are

    -div(A_n grad u_j,n)=J_n u_j,n, u_j,n|boundary=0,
    integral J_n u_i,n u_j,n=delta_ij.

Uniform ellipticity gives bounded H1 norm. Compactness on the fixed
smooth annulus gives a subsequential strong L2 and weak H1 limit.
The limit solves -Delta u_j=u_j with zero traces, and the true mass
orthonormality passes to the limit. Thus the two limits span the complete
seed axial space, not an arbitrarily selected one-dimensional piece.
The energy identity and converging coefficients give strong H1
convergence as well. A fixed real orthogonal rotation of the limiting
basis, and the corresponding combinations of the actual basis, align
it with the chosen orthonormal seed basis if desired.

Uniform H2 bounds hold on this fixed shell: in interior charts, cutoff
difference quotients estimate second derivatives from the L2 forcing
and H1 norm; on boundary charts, homogeneous Dirichlet tangential
difference quotients and uniform ellipticity recover the second normal
derivative. The domain is fixed smooth and the transformed coefficients
are uniformly C1, so the chart constants are uniform. To see strong
H2 convergence, rewrite the difference equation with the fixed Laplacian:

 -Delta(u_j,n-u_j)=(J_n u_j,n-u_j)
                         +div((A_n-I)grad u_j,n).

Its right side tends to zero in L2, by strong L2 convergence, C1
coefficient convergence and the uniform H2 bound. The fixed Dirichlet
H2 estimate therefore gives strong H2 convergence. Gradient trace
continuity gives H^(1/2), hence L2, convergence of the pulled gradients.
Multiplication by the actual normal and inverse Jacobian factors, which
converge in C1, gives convergence of the true pulled normal derivatives
in L2. This proves just the conormal convergence used below. It is not
a uniform higher-order wall estimate or a normal-response inverse.

The explicit seed eigenfunction phi_i (including its angular factor)
solves Helmholtz on each actual shell, since its central singularity is
inside A. The actual eigenfunction phi_j,n vanishes on both actual walls.
Green's exact identity, using MATERIAL-outward normals, is

 integral_Bn phi_i partial_nuB phi_j,n dS_n
                -integral_An phi_i partial_nuA phi_j,n dS_n=0. (E5)

Ordinary boundary Taylor gives phi_i/t_n->h_i alpha_i or h_i beta_i
on the two reference walls. Divide (E5) by t_n, use the just-proved
L2 normal convergence and the exact converging surface Jacobians, to
obtain every entry

    integral_B h_B beta_i beta_j dS
                       -integral_A h_A alpha_i alpha_j dS=0.   (E6)

Mass was retained in choosing the actual basis. Real congruence to the
unnormalized phi0,phi3P3 basis gives precisely all three rows already
computed, including the vanishing paired-P3 off-diagonal row. Actual
full3D seed multiplicity eight remains distinct from the complete axial
rank two. No claim about differentiable sorted eigenvalues or a
differentiable selected-state curve enters this argument.

## 4. Scope of the refinement

Root's addendum's generic center-recovery sentence is read only for a
norm which truly includes the center rate (or uncentered walls that
control it). For centered walls plus core alone, it remains invalid
as a general inference. The source-specific degree-eight repairs in
CENTERED_NORM_REPAIR_002 and WALL_ONLY_HOSTILE_CHECK_003 retain the
rate and solve this issue without assuming it vanishes.

All resulting lower bounds concern the ACTUAL value trace and the
specified complete centered wall response. No lower bound in a normal
R=(I-Pi)q_B norm, no Schur-complement norm equivalence and no uniform
correct-order inverse are claimed. Those require separate actual
projector/area/Sobolev-order estimates. The explicit comparison here
does not supply them.

All computations are written exact derivations. No numerics, executable
mathematics, reviewer/service call, new author or descendant was used.
