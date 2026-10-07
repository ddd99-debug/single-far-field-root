# Actual transverse-current inertia test and its precise limit

AUTHOR_RESEARCH. This continues B001 beyond a scalar Green identity; it is a necessary source screen, not a realized matching state or a geometry-only exclusion. Targeted novelty is UNKNOWN.

## Exact source screen

Under B001, define the REAL symmetric current tensor and pressure vector

    C_D(q)=Sym int_boundary nu tensor Im(conj(q) grad_boundary q) dS,
    F_D(q)=int_boundary nu |q|^2 dS,
    Sym X=(X+X^T)/2.

Tangentiality makes tr C_D=0 pointwise under the integral. The actual plane condition gives

    C_D(q)-k Sym(F_D(q) tensor d) > 0.                          (B3)

For e perpendicular to the fixed original d, the source term disappears. Thus C_D is strictly positive on the entire TWO-dimensional plane d-perp. A real symmetric traceless 3-by-3 matrix with that property has EXACTLY two positive eigenvalues and one negative eigenvalue, hence

    det C_D(q)<0.                                             (B4)

No shell multiplicity2 is assumed: this is spatial dimension3, not the dimension of E_k. Further, C_D(-conj(q))=-C_D(q), while F_D(-conj(q))=F_D(q). A field and its phase conjugate cannot both be the boundary normal for pure single-plane scattering (even allowing different plane directions), because the conjugate tensor has only one positive eigenvalue. This is consistent with the lead's correlated time reversal: the reversed source is NOT a pure opposite plane.

Construction implication: nonconstant phase or an interior vortex is insufficient. The COMPLETE boundary phase current must have the specified positive transverse inertia and adequate longitudinal pressure in (B3). A chosen shell eigenfield with C=0 or the opposite inertia cannot be identified with q_B[p] by adjusting a global complex factor: multiplication by a nonzero scalar scales C and F by its positive squared modulus and preserves inertia. This is an all-scale screen on an ACTUAL proposed field, not a claim that every unselected shell field fails.

## Axisymmetric specialization without reflection

For d=e3 and an actually axisymmetric D and U, use a smooth north-to-south arclength meridian (rho(s),z(s)). Its oriented unit tangent is tau=(rho',z'), the outward normal is nu=(-z',rho'), and surface area is rho ds dphi. Let q=q(s), j(s)=Im(conj(q)q'). Then

    C_D=diag(c,c,-2c),
    c=pi int rho(-z')rho' j ds,
    F_D=(0,0,Fz),  Fz=2pi int rho rho' |q|^2 ds.

All meridional variation, poles and any overhang compatible with the given radial graph remain. No z-reflection symmetry is inserted. The exact actual conditions become

    c>0,             -k Fz>2c.                              (B5)

More precisely c=(k^3/2) int_S2 [1-(theta.d)^2]|f|^2 and
-2c-kFz=k^3 int_S2(1-theta.d)^2|f|^2, both strictly positive. These relations bind the sign to the ORIGINAL plane direction and the entire scattered field. They do not permit choosing q or a shell coefficient at will.

## Complete-shell substitution: what survives and what is automatic

Suppose matching holds, v=U_A|Omega belongs to the complete shell eigenspace, and q_i=partial_nu_i v on both walls. Translation invariance/Green gives F_B(q_B)=F_A(q_A). Applying the B001 matrix Green calculation to W_j=(partial_j-ikd_j)v in the bounded shell gives M_B=M_A. Hence C_B=C_A. The normals on the inner shell boundary are -nu_A; q_shell=-q_A; the current of q_shell equals that of q_A. This is why the sign is a DIFFERENCE between the two material-wall tensors.

These equalities are automatic for full shell eigenfields. They furnish no contradiction with C_A=C_B of inertia (2+,1-), or with the common positive M. They do not show that such a field is physically attained either. Therefore it would be false to count C_B-C_A=0 as a new original-p obstruction. The nonautomatic content is the source positivity/inertia required of the common tensor, not its transfer through the shell.

## First unresolved arrow

Establish for a concrete complete radial shell, with all its real eigenfunctions and actual matching amplitudes, that its possible common C cannot satisfy (B3), OR construct actual shell data satisfying this screen and the rest of the complete outgoing matching. No such full-shell computation/estimate is obtained here. Selecting an arbitrary finite matrix or an arbitrary complex boundary density would not close this arrow.

## Reproducibility and limitations

B001 plus real symmetric spectral decomposition proves (B3)-(B4). Parametrize nu and the meridian tangent, integrate cos^2(phi) and sin^2(phi), and use nu.J=0 to reproduce (B5). The equality of both wall tensors follows either from the outgoing-annihilator Green form in Omega or from the commutator of Helmholtz with the full constant derivatives. No executable numerical evidence, source truncation, small-size/nonresonance argument, or independently verified theorem is claimed.
