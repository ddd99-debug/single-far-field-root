# Early actual-source constraint: complete radiation matrix

Status: AUTHOR DERIVATION / preparation under further examination. Not independently accepted and not asserted new. No subclass obstruction yet.

## Hypotheses and conventions

Fix k>0, unit d, p=exp(ik d.x). D is a nonempty smooth bounded sound-soft material with connected exterior. U=p+s is its ACTUAL total field in that entire exterior, U=0 on all of boundary D, and only s is outgoing. Write s(r theta)=exp(ikr) f(theta)/r+O(r^-2); this f is the usual farfield divided by 4pi if the project convention is exp(ikr)f_project/(4pi r). Let nu be material-outward, H=div_boundary nu, q=partial_nu U, and J=Im(conj(q) grad_boundary q). No q is freely prescribed.

## Calculation

For j=1,2,3 set W_j=(partial_j-ik d_j)U. The incident is annihilated exactly, so W_j is outgoing on the same real fluid, with farfield ik(theta_j-d_j) f(theta). At the complete zero wall,

    W_j=nu_j q,
    partial_nu W_j=(grad_boundary q)_j-H nu_j q-ik d_j q.

The normal Hessian equality uses Delta U=0 at the zero wall and Delta U=partial_nunu U+H q+Delta_boundary(U|boundary). Mixed Hessians equal tangential derivatives of q. All curvatures and normals are those of D.

For A_ij=int_boundary conj(W_i) partial_nu W_j, exterior Green and the complete radiation limit give

    (A_ij-conj(A_ji))/(2i)
      = k^3 int_S2 (theta_i-d_i)(theta_j-d_j)|f(theta)|^2 dtheta.

Tangential integration by parts cancels the antisymmetric REAL amplitude terms: div_boundary(nu_i e_j^T)-div_boundary(nu_j e_i^T)=0, by symmetry of the second fundamental form. Consequently the same matrix equals

    M_D(q) = (1/2) int_boundary [nu tensor J + J tensor nu
                    - k |q|^2 (nu tensor d + d tensor nu)] dS.       (B1)

For every nonzero complex vector c, c* M_D c>0. Indeed a nonempty sound-soft object cannot have f identically zero: Rellich would give s=0 and hence the nowhere-zero p=0 at its wall. The continuous farfield is nonzero on an open set. A nonzero linear polynomial c.(theta-d) cannot vanish on such a sphere patch. Thus the full nonnegative integral is strictly positive. This uses no angular truncation and no shell-spectrum assumption.

In particular, for real e perpendicular to d,

    int_boundary (e.nu)(e.J) dS > 0.                              (B2)

Also trace M_D=-k int_boundary(d.nu)|q|^2 dS>0, since nu.J=0 pointwise. Thus (B1) includes the physical drag sign but is stronger than retaining that one scalar.

## Meaning for the nested shell test

If q_B[p] is the outer normal of v in the COMPLETE E_k(B\cl A), then its actual values must satisfy (B1)-(B2). This is not yet an exclusion: arbitrary vectors of shell coefficients are not actual q_B[p]. Applying the same annihilating derivatives to v and Green in the shell gives M_B(q_B)=M_A(q_A) for the corresponding two Cauchy datasets. Equality transfers the matrix; it does not by itself contradict strict positivity.

The next nonautomatic question is whether geometry/full shell eigenfields force failure of a transverse positive block, or whether an additional actual-source moment restricts that block. A standard boundary differentiation identity alone is not claimed as the lane outcome.

## Dependencies, limitations, reproduction

Used: constant-coefficient Helmholtz, boundary Hessian decomposition, surface integration by parts, exact outgoing radiation flux, and exterior uniqueness/Rellich. The latter can be proved from the full spherical outgoing expansion outside a containing sphere and interior unique continuation. No imported paper result, numerical scattering, shell inverse, simple spectrum, symmetry, small size, near-seed assumption, or arbitrary loading is used.

Reproduce by computing the two traces of each W_j, forming A-A*, and retaining all angular terms in the radiation limit. The first unproved arrow toward a useful static exclusion is a geometric or exact-spectrum reason why this ACTUAL positive matrix cannot arise from complete shell data. Positivity alone does not supply that reason.
