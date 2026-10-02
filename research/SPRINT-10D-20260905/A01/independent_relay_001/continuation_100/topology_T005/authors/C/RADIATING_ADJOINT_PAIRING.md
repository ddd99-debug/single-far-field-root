# Actual incident slopes and the radiating adjoint: what is and is not automatic

AUTHOR_RESEARCH. This tests the lead's full-range observation against C's uniqueness attack. T004 B §3, read in full with its scope qualifications, already separates nonradiating shell modes from the entire real adjoint. No new complete characterization is claimed.

## Actual operator and normal conventions

Let A be compactly contained in B, with smooth boundaries Sigma,Gamma and connected shell Omega. Let P_A be the outgoing exterior Dirichlet solution operator, `E=Tr_Gamma P_A`, `M f=f|Gamma-E(f|Sigma)`. Both material normals point out of the materials. Fix an actual exact total field U=g+w, zero on both walls, with `q_A=partial_nuA U`, `q_B=partial_nuB U`. Real wall controls give

`J(h_A,h_B)=-E(q_A h_A)+q_B h_B`.

Use the real pairing Re int conj(psi)F, but retain complex identities below. The real adjoint conditions are

`Re(conj(q_A) E*psi)=0 on Sigma`,

`Re(conj(q_B) psi)=0 on Gamma`.                     (A1)

They impose no division by either normal. Writing psi=i q_B v with v real is only local on the nonzero set and requires additional weighted/divisibility conditions at zeros.

## Automatic nonradiating shell compatibilities

For every entire Helmholtz f, the actual `V_f=f+P_A[-f|Sigma]` has zero inner trace and outer trace M f. For every member phi of the *complete* shell Dirichlet eigenspace, Green's identity gives

`int_Gamma conj(partial_nuB phi) M f = 0`.          (A2)

Indeed integrate `conj(phi)(Delta+k²)V_f-V_f(Delta+k²)conj(phi)` in Omega. Both phi value traces vanish; the remaining inner term vanishes because V_f=0 there. Thus (A2) is a complex identity, not only its real part. It applies to every actual incident slope, every finite entire control, and their full combinations. Adding finite incident controls cannot fill a genuinely missing nonradiating shell functional; it is already zero on all of them. It does not show that the whole real adjoint consists of these functionals.

## Constructed incoming state and exact far-field pairing

Let G_A^-(y,x) be the complete incoming Dirichlet Green kernel for the actual inner material. It can be constructed as the incoming free kernel minus the actual incoming Dirichlet correction of its inner boundary trace; conjugation of the outgoing construction supplies the latter. Reciprocity follows by the bilinear Green identity on a large truncated exterior; the incoming-incoming large-sphere Wronskian tends to zero. Set

`z_psi(y)=int_Gamma G_A^-(y,x) psi(x) dS_x`.

This is incoming, zero on Sigma, continuous through Gamma, has derivative jump `partial_nuB z|outside-partial_nuB z|shell=-psi`, and solves `(Delta+k²)z=-psi delta_Gamma`. Reciprocity and conjugation identify `partial_nuA z|Sigma=E*psi`. These are actual Green fields, not assigned two-phase data.

Write its incoming far field in the problem's normalization as

`z_psi(r theta)=e^{-ikr} F_psi^-(theta)/(4pi r)+O(r^-2)`.

For an entire f, apply Green to f and conj(z) between Sigma and a sphere S_R surrounding B. The source term on Gamma and the inner domain normal -nu_A give exactly

`int_Gamma conj(psi) M f = int_S_R [conj(z) partial_r f-f partial_r conj(z)]`.       (A3)

For a plane `p_d=e^{ik d.x}`, the outgoing representation of conj(z) identifies the right side with its far field at -d. Therefore

`int_Gamma conj(psi) M p_d = overline(F_psi^-(-d))`.   (A4)

The sign is fixed also by the free-kernel check: with no inner boundary, `F_psi^-(theta)=int_Gamma e^{ik theta.x}psi(x)dS`, which gives precisely the same positive sign. With a Herglotz incident `H[a](x)=int_S2 e^{ik omega.x}a(omega)domega`, integration of (A4), justified on the bounded walls, yields

`int_Gamma conj(psi) M H[a] = int_S2 a(omega) overline(F_psi^-(-omega)) domega`.       (A5)

These are complete angular identities and make no simplicity assumption.

## Specialization to the actual affine family

Let a0 be the exact smooth finite l=0,3 Herglotz density of q0. For an actual exact state with `g_t=t p+(1-t)q0`, define

`P=overline(F_psi^-(-d))`,

`H=int_S2 a0(omega) overline(F_psi^-(-omega)) domega`.

Since M g_t=0 at that state, one has the full complex identity

`t P+(1-t) H=0`                                      (A6)

for every psi, before imposing (A1). For the fixed-lambda affine slope p-q0, the complex pairing is

`P-H=-H/t=P/(1-t)` for 0<t<1.                        (A7)

A real adjoint state satisfying (A1) obstructs this actual slope only if Re(P-H) is nonzero. Conversely its vanishing for all adjoints addresses only closure of range in a Hilbert setting; bounded exact solvability and analytic regularity require the stronger range estimate. The additional lambda slope contributes its actual density moment times 1-t; it cannot simply be omitted.

At t=1, (A6) says P=0 for every such Green source. A zero at one observation direction does not imply a zero far field. Thus a claim that this endpoint directional identity proves every adjoint is nonradiating is false as an inference.

For an explicit algebraic countertest to that inference, the nonzero analytic zonal function `F(mu)=P2(mu)-P4(mu)` vanishes at mu=-1 and is orthogonal to the l=0,3 density moments. It satisfies these directional/moment restrictions without being identically zero. This is only a far-field-function countertest: it is **not** asserted to be realized by a psi satisfying the actual coupled boundary conditions (A1). Realizability of such a radiating adjoint remains the substantive missing step.

## Consequence for C's uniqueness competitor

The seed's three vortex circles do not add a sign to (A7). Real phase periods and Green compatibility control different objects. Neither nonzero phase winding nor SC topology presently rules out radiating states satisfying (A1). Likewise the explicit smoothed-input path only changes the density moment in (A5); boundedness of that density's local field is not a range theorem.

First unsupported arrow: reconstruct or exclude the complete radiating solutions of (A1), or obtain a source-specific bound for their actual forcing pairing strong enough for exact real solvability. No such result is proved here. This derivation locates the remaining source-specific test; it is not a new full-range theorem or a terminal obstruction.

Reproduction: apply the signed Green identity including the inner normal and Gamma source jump, then the outgoing representation of conj(z). The proof is exact, with no scattering evaluation, spectral cutoff or approximate source realization.
