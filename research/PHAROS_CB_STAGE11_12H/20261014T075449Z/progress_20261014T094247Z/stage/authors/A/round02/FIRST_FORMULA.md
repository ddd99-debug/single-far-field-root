# A02 first formula and paid/unpaid map

2026-10-14, 09:40 UTC. AUTHOR_UNVERIFIED. No native call is authorized.
This is a continuation of the SAME original fields and fixed primitives.

Write A=c I_R, B=c J_nm, Omega=A B'-B A', N=n+m,
Delta=m-n, D_1=d.e_1, D_2=d.e_2. Let phi_j(t)=chi(t)t^(j-1),
with the fixed even smooth cutoff from A01, and use Fourier transform
hat f(eta)=integral exp(-it eta)f(t)dt. Set

 K_nm=(1/(2pi)) integral conjugate(hat phi_n)hat phi_m/|eta| d eta.

The profiles are odd and have zero integral. Equivalently,

 K_nm=(2/pi) integral_(0,1)^2 chi(t)chi(v)t^(n-1)v^(m-1)
                                  log((t+v)/|t-v|) dt dv >0.

The prospective first nonzero coefficient of the FULL own-exterior
Hermitian test is

 A_epsilon = epsilon^N L0 + lower terms,
 L0=alpha beta n m Delta K_nm
                 integral h_n h_m u (D_2^2-D_1^2) Omega ds.       (F1)

This is NOT the normalization or coefficient of A01's single-layer
logarithm. The latter is at epsilon^(N+2) log(1/epsilon).

The sign and factor in (F1) follow from the material-normal flat
symbol -sqrt(eta^2+xi^2)=-|eta|-xi^2/(2|eta|)+... . The first
term commutes with A,B. The next is (1/2)|D_t|^(-1)partial_s^2.
If the two real amplitudes are u0(s),v0(s), its contribution to
-2 Im<a f,H(b f)> is

 -epsilon^N K_nm integral Omega(u0 v0'-v0 u0').

On either original wall the amplitude Wronskian is
-Delta u times the product; the specified omega_2=lambda cancels
sigma_n sigma_m and leaves the difference D_2^2-D_1^2.
No division by either incidence factor has been made.

What is paid so far: exact antisymmetric kernel reduction; full true-fluid
source identity from the previous test; this flat coefficient and its
orientation; the actual first odd conormal corrections from accepted
ca96da6a801f83a9 have been reread. What remains to be paid before (F1)
can be asserted as a full asymptotic: every curvature/subprincipal term,
the uniform shrinking-profile remainder, and the next logarithmic
coefficient after any vanishing lower coefficient. Those checks are in
progress, not inferred from the principal symbol alone.

The full-kernel calculation will use half-density coordinates on each
wall. Their first transverse moments are particularly simple:

 wall1: d_(1,j)=-2a D_1-tau D_T-(j+1)e D_2, v_1=D_2;
 wall2: d_(2,j)= 2e D_2+tau D_T+(j+1)a D_1, v_2=D_1.

The order-j source moment is its original signed amplitude times
M_j epsilon^(j+1)[d_(i,j) delta(t)-v_i delta'(t)]. These are
distributional moments of the actual source, not replacement fields.
The full exterior response is retained below the local singular terms.

Consumer still unpaid: neither A_epsilon=0 nor equality of the two
weighted auxiliary exterior solutions follows from the one given
far-field column. Cross-wall blocks and the lambda=-1 wall2 sum source
remain in the original B_epsilon. A comparison must pay them, not
identify a diagonal DtN form with that two-wall single-layer form.

Primary source read: Polterovich--Sher, arXiv:1304.7233v2, Sections
2.1--2.2, equations (2.2.1)--(2.2.3), and the symbol-parity proof in
Section 3.1. Its bounded harmonic domain is NOT our exterior Helmholtz
problem. The local Riccati calculation, normal sign, Helmholtz potential,
half-density conjugation and smoothing global response must all be
reconstructed before using it here. The PDF and once-extracted text
are saved in this round's downloads/ directory.

No new fact, physical field, measurement, wall change, helper, computation
or verification call has occurred. General N/X/CB/SC remain OPEN.
