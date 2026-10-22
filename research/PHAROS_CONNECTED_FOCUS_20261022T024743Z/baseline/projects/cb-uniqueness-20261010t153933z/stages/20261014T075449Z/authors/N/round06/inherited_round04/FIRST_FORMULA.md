# Early carrying check — N round04

2026-10-14, same activation 20261014T075449Z. AUTHOR_UNVERIFIED.
No native submission is authorized or made. This is a calculation checkpoint,
not an accepted intermediate fact.

For the fixed actual amplitude rho=|U| and entire shell eigenspace E,
set rho_e=(rho^2+e^2)^(1/2) ON the shell (not zero extended),
E_e(w)=integral rho_e^2 |grad(w/rho_e)|^2,
P_e(w)=integral [(Delta rho_e+k^2 rho_e)/rho_e]|w|^2,
Q(w,z)=integral(grad w.grad conjugate(z)-k^2 w conjugate(z)).
Both wall normal derivatives of rho_e vanish. Hence E_e-P_e=Q(w,w)
for every fixed H1 shell w, without any zero-wall condition on w.

The scalar primitive H_e(t)=t atan(t/e)/2 obeys
H_e''(t)=e^3/(t^2+e^2)^2 and H_e'(0)=0. Applied to the actual U and
its zero-extended amplitude, its full distribution identity gives
m_e=e^3 |grad rho|^2/(rho^2+e^2)^2 dx -> (pi/4)sigma
on the CLOSED shell, sigma=2|a_R|H2|R+|q|dS_-+|r|dS_+.
The full positive amplitude equation yields uniform H1 form bounds for
sigma and m_e; this, not continuous-test convergence alone, extends the
fixed-vector limit to all H1 functions.

The MAIN14 extension checks directly: actual phase independence makes
E_e(z)>=c||z||H1^2 on all E for e<=1; a minimizing z_e exists uniquely,
and the fixed competitor gives ||z_e||H1=O(e^(-1/2)). Since Q(z_e,z_e)=0,
|e Q(w+z_e,w+z_e)| <= e|Q(w,w)|+2e(1+k^2)||w||H1||z_e||H1
=O(sqrt(e)). Thus source orthogonality is unnecessary for the leading
optimization. On a fixed regular sheet/wall patch, invisible modes
k in ker(Tr_sigma|E) obey integral |k|^2 dm_e <= C e^2||k||H1^2.
For k_e=O(e^(-1/2)) this is O(e), so unbounded invisible coefficients
cannot cancel a limiting regular trace mass. The full finite-patch
coercivity/exhaustion argument and source construction are being written
in the complete proof; no interchange of minimum and limit is presumed.

Original-source entrance will use only the a-weighted residual:
psi_a=(I-P_a)(p-e_a), f_a=a psi_a. Its bounded residual and nu(B_s)<=Cs^2
give |f_a|(B_s)<=C_a s^2. Dyadic integration then gives the literal
free potential modulus C h(1+|log h|). Subtracting the actual outgoing
inner Dirichlet correction keeps this modulus on compact subsets of G_-,
including a full neighborhood of the ENTIRE outer wall. No C1 gain or
f_a-to-f_mu substitution is asserted.

The source's strict positive gap and unique minimizing representative
will be reconstructed by a nonconstant inner-conormal phase box, analytic
continuation and the original unit-plane asymptotic, not imported from an
unverified author manuscript. General N/X/CB/SC remain OPEN.

