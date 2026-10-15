# Uniform complex harmonic bound and actual plane coefficients

AUTHOR_RESEARCH; check independently. This supplements the recurrence note, not an acceptance.

Let H_lm be ordinary orthonormal complex spherical harmonics extended as degree-l harmonic polynomials to Q. The polynomial continuation of the addition identity gives

  sum_(m=-l)^l |H_lm(omega)|²
     = (2l+1)/(4pi) P_l(omega.bar(omega)),  omega in Q.

Here the second argument really is coefficient-reflected and evaluated at bar(omega); Q is conjugation invariant. Since t=||omega||²>=1 and P_l(t)<= (t+sqrt(t²-1))^l <= (2t)^l,

  |H_lm(omega)| <= sqrt((2l+1)/(4pi)) (sqrt(2)||omega||)^l,

uniformly in all m. The addition identity extends from the two real spheres by successive real-form uniqueness; the inequality for real t>=1 follows directly from the integral representation P_l(t)=pi^-1 int_0^pi (t+sqrt(t²-1)cos v)^l dv (or its elementary recurrence/integral proof). If avoiding this imported identity, prove the polynomial bound directly with a slightly larger fixed exponential base. No m-dependent prefactor is needed.

For the actual fixed boundary input exp(i q v0.omega), v0=D(xi0)d is real and nonzero. Its ordinary spherical coefficients are
  b_lm=4pi i^l j_l(q|v0|) conjugate(H_lm(v0/|v0|)).
The same real-sphere addition bound and the elementary j_l power series give |b_lm|<=C t0^l/l! for a fixed C(t0), uniformly in m. This is a coefficient of the ONE actual boundary plane, not a new incident field. Then C140 compressed-resolvent leakage in each m-sector has identical degree gaps and potential norm <=q²; only the lowest allowed l changes to |m|. The missing lower indices contribute zero. Combining leakage with b_lm gives factorial a_nm without an m-dependent norm.

For the physical lift chi Y_nm, the prolate gradient energy includes
  f int chi² [(1-eta²)|partial_eta Y|² + (1/(1-eta²)+1/P)|partial_phi Y|²] dxi dOmega.
Thus the extra term is explicitly <=f (h/3) m²/P(xi0). Together with integral |grad_S²Y|²<=Lambda and m²<=Lambda, this produces a fixed-geometry constant times 1+Lambda. It cannot simply be discarded by copying the zonal lift constant.

The extra m²/P term also enters the scaled radial ODE. Its lower-left entry is bounded by sigma(1+1/delta+q²rho²) on a path |P|>=delta, since m²<=Lambda<=sigma². The upper-right entry sigma/P is covered by the same constant. This preserves exp(C_K sigma) with constants independent of m.

Exact diagnostic data is in COORDINATOR_EXACT_RECURRENCE_CHECK.json. Its 144 integer cases test squared magnitudes only; the all-index complex signs remain the analytic algebra in the first note. No numerical scattering or new parameter scan was performed.
