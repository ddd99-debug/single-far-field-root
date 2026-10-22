# B06 author checks, not verification

Author stage11r2b, round06. No independent reviewer or native verifier
was called. These are internal checks of the whole candidate.

- The cosine correction is a differential row operation, not division:
  eta=-nT_nA/[2(n+1)]=-K_nT_nA/[2(n+2)]. Its normal derivative is
  zero on both tangent rays. At the next compatibility the two wall
  second derivatives add a^2+e^2. The PDE coefficient is
  -(j+2)/(2(j+1)); for j=4 the wall term is -36(a^2+e^2)eta,
  agreeing directly with C_4(r,ar^2)=r^4-6a^2r^6+O(r^8).
  The general proof is (2.9)--(2.11), not this single check.

- The concomitant sign is checked by differentiating
  c_2 beta A'+[c_1 beta-(c_2 beta)']A. The result is
  beta R_n A-A R_n^*beta. The normalized two regular R_n adjoints
  have beta Wronskian 1/c_2(0)^2, so their endpoint observation matrix
  is exactly the identity. This is incompatible with annihilating Z
  by two smooth last adjoint components, whose Wronskian is zero.

- No zero-arc equation is asserted on a nonzero-twist interval. The
  full R_n is used there. Its endpoint Taylor series agrees with the
  zero-arc operator because all coefficients are smooth and the full
  equality holds on the negative arc. The positive zero set may
  contain infinitely many components; only a sequence tau!=0 ->0 is
  used for the adjoint rank argument.

- The original q_2 sign is -n sigma A, sigma=(-1)^(n/2). It follows
  from partial_X H_n(0,r)=-n sigma r^(n-1). The signed relative source
  therefore has second-wall coefficient +n sigma A. Both original
  moment determinants use this convention and the same FF4 source sign.

- The exact cutoff correction is even in t at tau(0)=0. It cancels
  every A_0 term at the order claimed for Q_1 and P_1 by t parity.
  It also cancels the curvature x_0,y_0 terms in the leading radiation
  monopole, using the integration-by-parts identity (A1).

- Radiation uses real densities S_R^R,S_R^I and a complex L2 angular
  space. Their full Gram matrix is real because the spherical kernel
  is 4pi sinc. The g_0,g_1 norms are 3/(4pi k^2) and 15/(4pi k^4).
  Their product gives 16pi^2 k^6/45 in the determinant bound.
  The complete limiting profiles improve this to at least
  64pi^2 k^6/45, with the extra nonnegative c_geo term in (S13).

- In the phase with A_0=0, the leading conormal has total degree n
  and is proportional to t r^(n-1). Its mass and first dipole terms
  vanish by separate parity. The next mass order is odd under
  simultaneous inversion. Arbitrary Z(0) is retained at the following
  radiation order. The sole quadratic angular term at that order is
  -k^2 n b_* J_hat_n omega_z(v_normal dot omega), a trace-free harmonic
  since T is orthogonal to v_normal. Lower angular terms cannot cancel it.

- The complete relative source is separately nonradiating in its two
  REAL phase components because Lw^a=S^a with w^a compact. The proof
  does not replace the far field of a real density by the pointwise
  real part of the complex physical far field. This distinction is
  explicit in Section 9.

- The missing material quadrant remains missing. The only all-space
  equations are sourced zero extensions or explicit free-space
  mathematical potentials. No physical PDE continuation, hidden-fluid
  equality, source prescription, or altered unit incident plane occurs.

No new result is described as accepted. The mathematical status of
the whole v02 object is AUTHOR_UNVERIFIED; an independent opposite
source estimate and the endpoint exclusion remain unproved.
