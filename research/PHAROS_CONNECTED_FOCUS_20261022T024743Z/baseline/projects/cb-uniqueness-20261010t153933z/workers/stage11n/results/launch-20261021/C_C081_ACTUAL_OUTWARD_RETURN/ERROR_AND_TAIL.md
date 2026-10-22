# Actual correction, discretization and complete tail obligations

AUTHOR / UNVERIFIED. This file fixes the error model before the run.
Computed values will be summarized separately. No value of the actual
inverse constant is assumed.

1. Exact physical correction. Let e_N=E_G[-r_N]. The actual trace on
the whole closed band, every radial derivative, both phase components,
wall conormal and whole FF4 are respectively V_N+e_N,
partial_r V_N+partial_r e_N, q_N+Lambda_G[-r_N] and F_N+F_eN.
There are no other scattered waves or adjusted loads. In physical
coordinates x=Qy/k, U_phys(x)=U(y), q_phys=k q(y), and
F_phys(omega)=F(Q^T omega)/k. Norms scale with their actual area or
volume measures; scalar field amplitudes do not receive an arbitrary
renormalization.

2. Full inverse required for transfer. Take a fixed sphere S_8 enclosing
A and K. On Omega_8=B_8 minus closure(A), use the full outgoing sphere
DtN operator T_8, retaining all spherical harmonic degrees. Let V be
the H1 space with zero inner trace, and let

 A_8(u,v)=integral_Omega8(grad u.grad conjugate(v)-u conjugate(v))
         -<T_8 u,v>_S8.

An exact bounded inner-wall lift L, supported away from S_8, gives
e_N=L(-r_N)+w, A_8 w=-A_8 L(-r_N) on V. Write M=||A_8^{-1}||
on the full V-to-V* space, not on a collocation section. Exterior
uniqueness gives existence/finite M at this fixed geometry, but no
small numerical M is known here. With the actual lift and interior
regularity constants,

 ||e_N||_H1(Omega8) <= (1+M||A_8||)||L|| ||r_N||_H1/2(Gamma),
 delta_j <= C_j,K (1+M||A_8||)||L|| ||r_N||_H1/2(Gamma), j<=2.

K has positive Euclidean separation from Gamma (PROOF.md). Local
elliptic regularity hence supplies the displayed C_j,K, but this run
does not certify them or M or the whole residual norm. A boundary
C0/C1 estimate for q needs additional residual regularity and full
boundary estimates; it does not follow from a sampled wall residual.
The same exact response gives ||F_eN||_L2(S2)<=C_F||r_N||_H1/2(Gamma),
with a full, presently unbounded-for-certification constant C_F.

3. Source discretization and numerical evaluation are distinct.
The stored source formula has all its nodes inside A, including all
nonaxisymmetric shape terms. A finite coefficient list does not exhaust
the boundary density. The missing physical part is e_N, not a discarded
small high Fourier mode. Complete r_N and angular derivatives are
smooth functions; samples of their magnitudes are only lower bounds
on suprema. Source nodes, normals, matrix assembly, solve and field
evaluation use binary floating arithmetic. LU reciprocal conditioning,
coefficient magnitudes, collocation residual, independent shifted wall
residual and two-solve differences are recorded as diagnostics.
They do not certify forward error or exact source positions. A rigorous
finite-source certificate would bind coefficients to exact decimals
and enclose all trig/exponential evaluations and coordinate errors.
Source placement has a large strict interior margin; it is not inferred
from solving the system. Rounding-aware containment is still owed if
the stored coordinates rather than the exact placement formula define
the finite-source field.

4. Band coverage. The grids cover both periodic angles and the entire
specified radial interval, with no deleted q zeros or shadow patches.
They are NOT continuum estimates. To certify a sampled positive fiber
with radial spacing h, one could prove a bound L_r for |partial_r W_N|
on every interval and subtract L_r h/2 (plus roundoff) from the smallest
sample. To extend to an angular patch one must also pay both angular
derivative bounds in physical coordinates. Second derivative bounds
and interval Newton may give sharper enclosures. No spacing argument
uses derivatives of the actual field without adding the matching
derivatives of e_N. A derivative positive at the scalar root alone
does not give the full-strip condition (5).

5. Second phase. For any genuine complete monotone scalar strip with
source derivative >=c_1>0 and correction derivative small enough,
the actual scalar root displacement is bounded by delta_0/c_1 when
the source strip and endpoints have the required margins. The entire
imaginary trace changes by at most
delta_0+sup_band|partial_r Im(conj(zeta)V_N)| delta_0/c_1.
This must be combined with angle coverage and root-bracketing error.
Smallness of one meridian or one moment cannot replace that norm.
No complete scalar graph is asserted merely because some sampled
radial lines have roots.

6. Full angular far-field tail. F_N=sum c_j exp(-i omega.y_j) is
retained as a complete analytic function. Its sphere quadrature is a
diagnostic, not truncation of the physical far field. If |y_j|<=7/2
and C=sum|c_j|, the degree-L Taylor polynomial in omega of each
exponential has uniform total remainder at most

 epsilon_L = C exp(7/2) (7/2)^(L+1)/(L+1)!.

All spherical harmonics above L are included in this error. For L=48,
the exact64-latitude Gauss/128-longitude rule integrates the squared
modulus of that polynomial exactly: after longitude integration the
remaining polynomial in the latitude variable has degree<=96.
Consequently the discrepancy between the exact finite-source L2 norm
and the square-root quadrature norm is at most2 sqrt(4 pi) epsilon_48.
This statement is about exact nodes, weights, coefficients and fields;
their floating roundoff errors must be added. The program prints a
floating estimate of this analytic upper-bound expression, not a
certified interval. The missing ACTUAL far-field component F_eN is
separate and bounded only by the as-yet unpaid full-response estimate
in item2. The high spherical-mode tail of T_8 is never replaced with
a finite matrix inverse.

7. Decision boundary. A negative numerical diagnostic is a scoped
failure of this construction entrance, not a rigorous exclusion of the
actual C081 field, all analytic phase references, all bands or all CB
pairs. A promising positive diagnostic would require a new validated
whole inverse/tail/residual argument before any physical conclusion.
The assignment permits no automatic numerical scan or shape tuning.
