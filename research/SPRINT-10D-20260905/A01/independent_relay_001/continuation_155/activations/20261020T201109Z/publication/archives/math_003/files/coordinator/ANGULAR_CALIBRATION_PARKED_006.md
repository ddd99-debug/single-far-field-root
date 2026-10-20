# Parked exact angular calibration

AUTHOR_RESEARCH; not W/DC, not accepted, and not the main task.

For the author's parked energy observation, the following exact computation may be useful only after the principal joint-density attempts are completed. Put A(theta)=sum theta_j^4 and V=A-1/3. On the degree-two harmonic space, P2 V P2 has eigenvalues 4/21 (off-diagonal harmonics xy,yz,zx) and 8/21 (diagonal trace-free quadratics). For xy, E[A x^2 y^2]/E[x^2y^2]=(11/315)/(1/15)=11/21. For x^2-y^2, the corresponding quotient is (4/21)/(4/15)=5/7. Subtract 1/3. These follow from spherical monomial integrals, not sampling.

If an angular function has no degrees zero or one, split f=P2 f+Q f. Then -Delta_S-6 >=6Q. Since 0<=V<=2/3, Young's inequality gives, for any eta>0,

  <f,(-Delta_S+eta V)f> >= (6+delta(eta))||f||^2,
  delta(eta)=12 eta/[7(9+2eta)]>0.

Indeed take t=2 eta M/(6+2 eta M), M=2/3, in
<f,Vf> >=(1-t)m||P2 f||^2-(1/t-1)M||Q f||^2, m=4/21.
The Q coefficient after adding 6||Qf||^2 is 3, and the P coefficient is delta<=6/7.

For the physical shell, radial Poincare gives the potential pi^2 r^2/[(1-rho)^2 R(theta)^2]. Because r>=rho r_* on the zero extension support and
Rmax^2/R(theta)^2-1 >= Rmax^2 (A-1/3)/sqrt(5),
one may try eta=pi^2 rho^2 r_*^2/[(1-rho)^2 sqrt(5)]. Keep the original radial and spherical measures carefully: the excess is measured relative to pi^2 r^2/[(1-rho)^2 Rmax^2], while the angular baseline is 6 integral |e|^2 dr. The current target would be a strict bound k^2 Rmax^2 > pi^2/(1-rho)^2+6+delta(eta), after proving the retained nontrivial symmetry block and strict weight step. This requires full verification before any physical claim.

This would only be an explicit small enlargement of C154's curved exclusion, not a proof of W, an all-frequency result, or a terminal result. Do not let it replace the current correlated-source analysis.
