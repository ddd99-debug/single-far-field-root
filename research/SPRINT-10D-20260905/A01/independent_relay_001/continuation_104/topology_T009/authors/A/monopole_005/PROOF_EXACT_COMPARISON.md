# Preferred exact-comparison proof route

AUTHOR A late addendum 005, same context. AUTHOR_RESEARCH / NOT_SUBMITTED.
This file implements the root's fully read ROOT_MONOPOLE_LIMIT_ADDENDUM_003.
The earlier PROOF.md and EARLY_DATA.md are preserved. Use their exact statement and Sections 1--4 for actual old selected budgets, real radial graphs, centering and compactness, then the argument here. The result remains only the complete actual VALUE trace lower bound. No normal-R norm bound is asserted.

## A. Hypotheses already reconstructed from actual selected states

The old selected states, with fixed v=1/10, satisfy
rho_A=t h_A,n, rho_B=t h_B,n, z=t Z_n,
with h_A,n,h_B,n uniformly C3 bounded and precompact in C2, Z_n bounded, and all graphs on one fixed positive-width analytic neighborhood. The exact centered condition gives integral mu h_A=0 in a normalized limit. Source parameters have a compact subsequence u_n->u_*, exp(i chi_n)->exp(i chi_*), zeta_n->zeta_*!=0. Their differences need not be O(t).

These claims use the actual displayed iteration sums, the meridian embedding with both poles, real radial reparametrization and true volume barycenter detailed in preserved PROOF.md Sections 2--4. The original section is only continuous. No differentiation of that section occurs below.

## B. Explicit comparison field on the ENTIRE current fluid

For l=0,3 put

 V_l,z(y)=exp(-iz)phi_l(|y+z e3|)
                       P_l((y3+z)/|y+z e3|).

The exact algebraic decomposition is

 phi_l(r)P_l = h_l(y)+i j_l(a) H_l(r)P_l(mu),
 V_l,z=h_l,z+S_l,z,
 S_l,z=exp(-iz)i j_l(a)H_l(|y+z e3|)
                             P_l((y3+z)/|y+z e3|).       (E1)

The last field is outgoing with its only central singularity at -z e3.
For all sufficiently small selected t, the graph contains B_(a/2) while
|z|<a/4, by the proved O(t) bounds. Thus the singularity lies strictly INSIDE actual A. Every term in (E1) is defined and solves Helmholtz on the whole actual exterior of A; h_l,z is entire, and S_l,z is an explicitly known outgoing field there. It is not an unknown old scattered field extended through a solid.

By whole-exterior Dirichlet uniqueness,
P_A[S_l,z|A]=S_l,z on the entire exterior of A. Consequently

 U_A[h_l,z]=h_l,z+P_A[-h_l,z|A]
          =V_l,z+P_A[-V_l,z|A].                         (E2)

In particular the complete outer value trace is exactly
M_S h_l,z=V_l,z|B+Tr_B P_A[-V_l,z|A]. No shell inverse, spectral projection or arbitrary boundary load has been introduced.

The prescribed outgoing translation remains outgoing relative to the fixed origin: a translated outgoing multipole has the radiation expansion obtained from
|y+z e3|=|y|+z mu+O(1/|y|)
and the finite Hankel polynomial. For each bounded z this proves the Sommerfeld condition and O(1/|y|) decay. Its singular point being inside A is the essential domain condition in (E2).

## C. Ordinary boundary Taylor and complete outgoing continuity

On X_i(omega)=(R_i+rho_i(omega))omega, R_A=a, R_B=b, ordinary Taylor of the EXPLICIT field gives

 V_l,z(X_A)=alpha_l(rho_A+z mu)+r_A,l,
 V_l,z(X_B)=beta_l(rho_B+z mu)+r_B,l,
 ||r_A,l||_C2+||r_B,l||_C2 <=
             C(||rho_A||_C2+||rho_B||_C2+|z|)^2.        (E3)

Here alpha_l=-a^(-2)P_l and beta_l=phi_l'(b)P_l. The fields are smooth on fixed real collars separated from their center, and have uniform derivatives of all needed orders. Taylor's integral remainder and the chain rule give the stated C2 estimate. At each seed wall phi_l(R_i)=0. Thus angular displacement under y->y+z e3 contributes zero at first order; the radial displacement is rho_i+z mu. The exp(-iz) derivative also multiplies the zero seed trace. This explicitly recovers the PLUS synchronized-translation sign while retaining the -i term in the source.

For boundary datum d in reference L2(S2), define the complete actual exterior transfer
E_rho d=(P_A[d o X_A^(-1)]) o X_B.
It has the actual pulled layer representation
E_rho=K_(B,A)(rho) T_A(rho_A)^(-1).
The source normal vector and area density are
N_A=r_A^2 omega-r_A grad_S r_A and J_A=|N_A|;
the double layer uses N_A.grad_y G, the single layer uses G J_A.
The observation is the actual X_B.

The complete C095/C103 CFIE proof gives
||T_A-T_a||_(L2->L2)<=C||rho_A||_C2
by the weak 1/dist kernel estimate and Schur's inequality, and T_a is invertible on ALL spherical harmonics with eigenvalues
i a^2 H_l(a)[j_l'(a)-i j_l(a)] ->1/2.
The Neumann inverse identity gives
||T_A^(-1)-T_a^(-1)||<=C||rho_A||_C2.
The two walls have a fixed positive separation, so the source-area, source-normal and moving-observation kernels of K_(B,A) give
||K_(B,A)(rho)-K_(b,a)||_(L2->L2)<=C||rho||_C2.
It follows on the complete space that

 ||E_rho||<=C,  ||E_rho-E0||<=C||rho||_C2.            (E4)

Only continuity is needed for the subsequential contradiction. The displayed Lipschitz version follows directly from these kernel estimates; it does not assume Frechet differentiability of a selected state. E0(P_j)=H_j(b)/H_j(a)P_j, all j>=0.

Combine the EXACT identity (E2), the EXPLICIT boundary expansion (E3) and (E4):

 M_S h_l,z = beta_l(rho_B+z mu)
                  -E0[alpha_l(rho_A+z mu)] + O_L2(t^2).    (E5)

The operator error multiplies boundary data of size O(t); no operator derivative is needed. This proves the full first-order forward limit with a uniform O(t^2) remainder on the actual old set:

 M_(S_n)h_l,z_n/t_n -> L_l[h+Z tau],
 L_l[k]=-E0(alpha_l k_A)+beta_l k_B, tau=(mu,mu).      (E6)

Every angular mode remains in E_rho, its inverse, and the data. The same complete representation for the smooth entire plane shows M_(S_n)p->M0p. No field is evaluated inside the current solid. Source parameter derivatives are absent because M0h0=M0h3=0 separately for every value of zeta,chi at z=0.

## D. Actual spectral tangent by Green, including normal convergence

The following reconstruction uses actual normalized eigenspaces and does not differentiate sorted eigenvalues or the selected section.

Choose a fixed smooth radial pullback Psi_n from the reference shell Omega0 to the actual shell. Its two boundary maps are X_A,n and X_B,n. The proved C2 graph convergence implies Psi_n->id in C2. Put

 J_n=det D(Psi_n),
 A_n=J_n D(Psi_n)^(-1)D(Psi_n)^(-T).

Thus J_n->1 and A_n->I in C1, with fixed ellipticity and all real area and mass factors retained.

The nearby axial eigenspace at eigenvalue1 has dimension at most two. To prove this without an eigenvalue labeling, suppose a sequence of smaller graphs had three real orthonormal axial eigenfunctions. Pull them back. The equation and actual mass normalization give uniformly bounded H0^1 norms:
int A_n grad w . grad w=int J_n w^2=1.
Compactness on the fixed shell gives three strong L2 limits. Compactness can be obtained by zero extension into a cube, where the H1 bound controls the entire high sine-frequency tail and each finite group is compact. The limits remain orthonormal since J_n->1, and passing to the weak equation gives three axial seed eigenfunctions at1. This contradicts the complete seed dimension two.

At a positive-t exact state Re U and Im U are independent real axial eigenfunctions. If a constant phase made U real on the shell, unique continuation would make that phase real throughout the connected exterior. The asymptotics
U=t exp(iy3)+O(1/|y|)
along (R,0,0) and (R,0,pi/2) contradict this for the fixed state. Thus the actual eigenspace has dimension exactly two.

Take an actual real L2-normalized orthonormal basis phi_(j,n), j=0,3, and let w_(j,n)=phi_(j,n) o Psi_n. After a subsequence and a fixed orthogonal rotation of the bases, the compactness argument gives strong L2 convergence to the normalized seed basis psi0=phi0/||phi0|| and psi3=phi3P3/||phi3P3||. The coefficient convergence and energy equalities upgrade weak H1 to strong H1: the gradient norms converge to the seed energy and the gradients converge weakly.

Here is the additional regularity needed for Green's boundary limit. On the FIXED spherical shell, for a Dirichlet function w one has

 ||w||_H2 <= C(||Delta w||_L2+||w||_H1).              (E7)

At the smooth level, twice integrating derivatives gives
int (Delta w)^2-int |D^2 w|^2
       =int_boundary H_out (partial_nu w)^2.
Both spherical boundary curvatures are bounded, including the inner sign. On fixed radial collars, the one-dimensional fundamental theorem and Cauchy--Schwarz give
||grad w||_L2(boundary)^2
 <= eta ||D^2 w||_L2^2+C_eta||grad w||_L2^2.
Absorb this term to obtain (E7). The estimate extends by approximation. One way to justify the H2 regularity itself is to apply the estimate to smooth finite Dirichlet eigenfunction expansions on the fixed annulus: their Laplacian data converge in L2, the energy estimate gives H1 convergence, and (E7) then gives H2 convergence to the unique weak Dirichlet solution. Such a complete expansion follows from the same compact Dirichlet energy inverse; on this smooth spherical annulus its eigenfunctions are the regular separated radial ODE solutions. This uses the whole expansion, not a truncated physical solve.

The pulled actual equation is
-div(A_n grad w_(j,n))=J_n w_(j,n).
Since A_n-I is small in C1, the fixed Dirichlet Laplacian inverse and (E7) give a Neumann construction on H2 cap H0^1 for this operator with L2 right side: the perturbation div((A_n-I)grad .) has norm at most C||A_n-I||_C1 from H2 to L2. Weak uniqueness identifies this constructed H2 solution with w_(j,n). Equivalently applying (E7) and absorbing this term proves a uniform H2 bound.

For v_n=w_(j,n)-psi_j,
-Delta v_n=J_n w_(j,n)-psi_j
                      +div((A_n-I)grad w_(j,n)).
The right side tends to zero in L2: its first part uses strong L2 convergence and its second part uses the uniform H2 bound and C1 coefficient convergence. Since v_n->0 in H1, (E7) proves strong H2 convergence.

The actual normal pulled to the reference boundary is
(partial_nu phi_(j,n)) o Psi_n
 =nu_n o Psi_n . D(Psi_n)^(-T) grad w_(j,n).
The elementary collar trace inequality just used shows that gradients converging in H1 have convergent L2 boundary traces. The C1 geometry factors converge as well. Hence actual normals converge in L2 on BOTH walls to the corresponding seed normals, with their fixed normalizing constants. Actual surface Jacobians converge uniformly to the true seed areas. This is exactly the normal convergence needed below; no higher-wall or uniform analytic normal-operator bound is inferred.

The explicit seed comparison field phi_i P_i (i=0,3) solves Helmholtz on the entire ACTUAL shell: its only singularity is at0, strictly inside A. It need not vanish on the perturbed boundaries. Green with the actual phi_(j,n), which DOES vanish on both walls, gives exactly

 int_(B_n) (phi_i P_i) partial_nuB phi_(j,n) dS
    -int_(A_n) (phi_i P_i) partial_nuA phi_(j,n) dS=0.   (E8)

Ordinary explicit boundary Taylor gives
(phi_i P_i)(X_A,n)/t_n -> alpha_i h_A and
(phi_i P_i)(X_B,n)/t_n -> beta_i h_B
uniformly. Use the L2 normal convergence and actual area convergence just proved. After removing the fixed nonzero normalization of column j, division of (E8) by t_n yields EVERY entry

 int_B h_B beta_i beta_j dS-int_A h_A alpha_i alpha_j dS=0.  (E9)

This is the full symmetric Hadamard-zero matrix. True mass was used in constructing the bases; true area was used in Green; both material-normal signs are explicit. It gives the same spectral restriction as the earlier energy/frame proof without assuming any differentiable selection or sorted-eigenvalue derivative.

## E. Completion of the physical contradiction and exact scope

Suppose ||M_(S_n)(h_0,z_n/zeta_n)||/t_n->0. Complex linearity and (E6) imply L0[h+Z tau]=0. Taking the imaginary part in the complete Legendre expansion, Im E_j=-phi_j(b)/|H_j(a)|^2 is nonzero except j=0,3 by the full seed proof. Thus
h_A+Z mu=x0+x3P3 and
h_B+Z mu=x0+(bE3/a)x3P3.
True inner centering forces Z=0. Apply (E9), entry33:

 0=(4pi/7)[1/a^2-1/(b^2 E3^2)]x0.

The exact factor is nonzero, as shown with the seed bounds in preserved PROOF.md; therefore x0=0. The other two entries are retained and vanish for the paired P3 direction.

Use the full exact zero equation
(1-t_n)exp(i chi_n)
 [M_(S_n)h_0,z_n+zeta_n M_(S_n)h_3,z_n]+t_n M_(S_n)p=0.
Divide by t_n exp(i chi_n), use (E6) and compact parameter convergence. It gives
zeta_* L3[h]+exp(-i chi_*)M0p=0.
The first term has degree at most6, while the second has the NONZERO degree7 coefficient
exp(-i chi_*)15 i^8 phi7(b)/H7(a).
The radial energy argument with 56-r^2>0 on [a,b] proves phi7(b)!=0. This contradiction proves the same existential uniform whole-value-trace lower bound (5.1). Even if x0 were retained, it would add only degree3, so the separately established spectrum condition is not required to create this degree7 contradiction.

There is no normal-R norm estimate in this argument. In particular no bounded inverse for (I-Pi)(Lambda_shell,red-Lambda_B,out), at any Sobolev or analytic order, has been used or claimed. Passage to the full centered wall/core response belongs to the separate complete forward reconstruction estimate; its compatibility rows alone are not controlled here.

The scoped value-trace proof has no further identified open step under its explicit old carrying premises. The original-target first open arrow remains the complete legal-source compatibility correction with an effective nonlinear budget on an attained region beyond the old section. This addendum remains unreviewed author mathematics and does not attain either fixed target.

