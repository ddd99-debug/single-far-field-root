# Exact full-shell and physical interfaces for object B

For a complete smooth material wall with material-outward normal nu and actual surface measure dS, and a complex smooth normal q, define

    J(q)=Im(conj(q) grad_Gamma q),
    C(q)=Sym integral_Gamma nu tensor J(q) dS,
    F(q)=integral_Gamma nu |q|^2 dS,
    M(q)=C(q)-Sym(F(q) tensor e3),
    Sym(T)=(T+T^T)/2.

The normalized wavenumber is1. The entire Cauchy data, actual normals/area and all modes enter these expressions. C has trace zero because J is tangential. For a wall AND boundary datum q both invariant under rotations about e3, C=diag(c,c,-2c) and F is axial by rotation invariance. On a round wall r=b with axisymmetric q,

    c=-pi b integral_-1^1 mu(1-mu^2)Im(conj(q)q_mu)dmu,
    Fz=2pi b^2 integral_-1^1 mu |q|^2 dmu.

Indeed grad_Gamma mu=(e3-mu omega)/b and the azimuthal integral of omega1^2 is pi(1-mu^2). These formulas are used only at the round seed or to compute an exact first derivative when the outer wall is stationary to first order. Actual deformed tensors retain their full geometry.

## Why the original plane imposes positivity (not a converse)

For the actual full soft-wall solution U=exp(iz)+s at a smooth body with connected exterior, put W_j=(partial_j-i delta_j3)U. Its incident plane is annihilated, so W_j is outgoing with farfield i(omega_j-delta_j3)F_far(omega), using s=exp(ir)F_far/r+O(r^-2). On the whole wall,

    W_j=nu_j q,
    partial_nu W_j=(grad_Gamma q)_j-H nu_j q-i delta_j3 q,

where q=partial_nu U and H=div_Gamma nu. This follows from grad U=nu q, Delta U+U=0 and U=0. For a real constant vector v, the imaginary Green flux of sum v_j W_j is

    v^T M(q)v = integral_S2 |v.(omega-e3)|^2 |F_far(omega)|^2 d omega.

The curvature term is real and disappears; the source derivative supplies the pressure term with its stated minus sign. Polarization gives the symmetric matrix identity. The farfield cannot be identically zero: otherwise outgoing uniqueness gives s=0 and the nonzero real plane cannot satisfy the zero wall. Its smooth analytic angular profile is nonzero on an open set. No nonzero linear v.(omega-e3) vanishes on an open sphere patch; consequently M(q)>0. This is only a necessary condition for q=q_B[p]. It does not characterize the actual plane's normal data.

## Exact equality of the two shell tensors

Let v be any complex Dirichlet eigenfield (Delta+1)v=0 on the smooth shell B\cl A, with complete zero traces on BOTH walls. Define q_A,q_B with each MATERIAL outward normal. The shell outward normal is -nu_A on its inner wall.

The real Helmholtz stress tensor

    T_jk=Re(partial_j v conj(partial_k v))
             -delta_jk (|grad v|^2-|v|^2)/2

has zero divergence. On a zero wall T nu=(|q|^2/2)nu. Applying the divergence theorem to the shell gives F(q_B)=F(q_A).

For any real constant vector e, partial_e v also solves Helmholtz in the shell. Its imaginary Green identity has zero net boundary flux. On either zero wall partial_e v=(e.nu)q and
partial_nu partial_e v=e.grad_Gamma q-H(e.nu)q. Taking the imaginary flux therefore gives e^T C(q_B)e=e^T C(q_A)e. Polarization gives C(q_B)=C(q_A) and hence M(q_B)=M(q_A). These statements hold for the COMPLETE eigenspace, with no two-mode assumption.

Object B constructs an actual shell eigenfield for which these equal tensors are positive. It does not give an outgoing extension with incident exp(iz), and does not identify its q_B with the independently determined physical q_B[p]. This distinction is part of its theorem, not a missing premise to be silently added.
