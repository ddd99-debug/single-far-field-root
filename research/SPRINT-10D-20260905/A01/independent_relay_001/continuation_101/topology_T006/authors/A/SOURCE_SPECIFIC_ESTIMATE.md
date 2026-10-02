# Actual forcing, quadrature, and the unresolved next response

AUTHOR A research derivation; not a terminal bridge or verifier submission.

## Statement and state hypotheses

Set k=1, d=e3, epsilon=1-t, p=exp(ix3), p_-=exp(-ix3). Use the exact C095 q0 and q_z=exp(-iz)q0(x+ze3), with u in [2/25,9/100], v=1/10 and chi real modulo 2pi. An actual state means real strictly nested smooth materials A,B with connected exteriors and the complete outgoing inner Dirichlet solution U=g+P_A[-g|A], g=epsilon q_z+t p, satisfying BOTH complete zero walls. No positive-t state is manufactured below.

Let M=M_Phi be its actual source-to-outer-mismatch map. The statewise statements below concern 0<t<1. Uniform asymptotic constants additionally require t>=t_min>0 and a family of analytic geometry pullbacks for which M:X_L -> Y is uniformly bounded. Y is a complex analytic Hilbert space, used as a real Hilbert space, with an explicitly fixed positive width and pullback norm. These bounds are hypotheses, not newly established beyond the old chart. All asymptotics are full-function estimates; none truncate the response modes on a deformed wall.

Write e=M(q_z-p)=Mq_z/t. Let Q_u=M partial_u q_z and G_z=M partial_z q_z. The exact phase identity is

    M partial_chi q_z=i t e.                                      (A1)

Consequently e is real-Hilbert orthogonal to the chi column i epsilon t e. This does NOT identify the left singular direction of the complete centered real geometric operator.

## Full-function large positive centre expansion through second order

Write q0=a0 j0+a3 j3 P3, where a0=-i exp(i chi)H0(a) and a3=-i exp(i chi)zeta H3(a). Define

    A_+=a0/(2i)+a3/2,       A_-=-a0/(2i)+a3/2,
    C_+=3i a3,              C_-=-3i a3,
    w=exp(-2iz),            rho2=x1^2+x2^2,
    V_+=(-x3+i rho2/2)p,    V_-=(-x3-i rho2/2)p_-.

Both V_+ and V_- are entire Helmholtz solutions. Direct differentiation gives (Delta+1)(-x3 p)=-2i p and (Delta+1)(i rho2 p/2)=2i p, with conjugate signs for p_-.

For z -> +infinity,

    q_z = (A_+ p+A_- w p_-)/z
        + [A_+ V_+ + C_+ p + w(A_- V_-+C_- p_-)]/z^2
        + O_XL(z^-3).                                           (A2)

The remainder and its first z,u,chi derivatives have the same O(z^-3) bound. A z derivative need not gain a power because of the backward exponential.

Proof: on any fixed larger complex ball, r_z=z+x3+rho2/(2z)+O(z^-2), r_z^-1=z^-1-x3 z^-2+O(z^-3), and P3((z+x3)/r_z)=1+O(z^-2). The exact identities

    j0(r)=(exp(ir)-exp(-ir))/(2ir),
    j3(r)=cos(r)/r-6 sin(r)/r^2-15 cos(r)/r^3+15 sin(r)/r^4

give the displayed coefficients. Taylor remainders on a larger complex ball and the finite sine/cosine formulas are uniform in the compact u,chi class, including their stated derivatives. For an entire axisymmetric Helmholtz remainder f=sum f_l psi_l, evaluate at x=i R theta: Legendre orthogonality and the positive modified radial series give |f_l|R^l <=(2l+1)sup|f(iR theta)|. Choosing R>L converts the full ball bound to X_L by summing (2l+1)(L/R)^l. Thus the remainder is a full incident field estimate, not a pointwise or finite-mode assertion.

## What the centre column actually does to the forcing

Applying the actual M and using Mp=-epsilon e in (A2) gives

    G_z = -2it e + O_Y(z^-2).                                   (A3)

Thus its leading direction is also a complex quadrature of e. The forcing does not point along that leading real source-centre column. This is stronger source information than merely ||G_z||=O(1/z), but it is NOT a geometric inverse estimate.

Keeping the second order term gives the more informative identity

    G_z+2it e
      = -(t+2i epsilon A_+)e/z
        + 2i A_+ M V_+/z^2 + O_Y(z^-3).                         (A4)

Derivation: differentiate (A2), add 2i q_z and replace its leading sum by z q_z up to the indicated order. This yields

    M(R_z+2i q_z)
      = 2i A_+ Mp/z - Mq_z/z
        + 2i A_+ M V_+/z^2 + 2i C_+ Mp/z^2 + O(z^-3).

The last Mp term is O(z^-3) because Mp=-epsilon e and e=O(z^-1). Substitution gives (A4).

The curvature response M V_+ is an actual full outgoing-inner response to a known entire incident. It is not a free load. It is at the SAME order as e/z when e has its ordinary O(1/z) size. Dropping it and inferring a signed real centre-amplitude drift is unsupported. No assumption made here forces this response to vanish, to have one phase, or to have a bounded inverse image under the centered real wall operator.

For e!=0 let psi=e/||e||_Y, using the actual analytic real-Hilbert pairing. Then

    (psi,epsilon M partial_chi q_z)_R=0,
    |(psi,G_z)_R|<=C z^-2.                                     (A5)

The construction does not label psi an annihilator of the geometric operator. In fact no bound making (L^0)*psi small has been obtained. In raw physical surface coordinates psi must be transported by the analytic Riesz weights and the pullback adjoint, not reused as a raw L2 density.

## The u block carries a leading real amplitude, at a parameter cost

Put

    D=1+6i/a-15/a^2-15i/a^3,
    c=A_{-,u}/A_-=1/(zeta+i H0(a)/H3(a))=1/(zeta+1/D).

A_- is nonzero. Indeed 0<a<1 follows directly from the exact seed formula and 3<pi<22/7; hence Re D<-14 and |1/D|<1/14. It follows that

    Re(zeta+1/D) >= 2/25-1/14=3/350>0,
    Re c>0,       Re c <=350/3.                                (A6)

These are elementary exact inequalities; they do not use the old finite interval certificate.

Differentiate the leading term of (A2) in u. Subtract c times (A2). The backward plane term cancels exactly, leaving

    Q_u-c t e = (A_{+,u}-c A_+)Mp/z + O_Y(z^-2)
              = O_Y(z^-2).                                    (A7)

The state relation and e=O(1/z) justify the last estimate. Thus the real parameter speeds

    dot u = 1/(epsilon t Re c),
    dot chi = -Im c/(epsilon t Re c),
    s=0, h=0                                                  (A8)

produce the actual response e+O_Y(z^-2). This is only an asymptotic candidate: the complete O(z^-2) residual is NOT solved. No near-root or scattering approximation has been computed.

Even this leading prescription cannot be continued to t=1 while u stays in the required compact interval. Since Re c<=350/3,

    dot u >= 3/[350 t(1-t)],

whose integral diverges as t ->1. For this specified prescription, u is strictly increasing and exits the width 1/100 cylinder after a finite t interval. This rejects (A8) as a global control strategy; it does not exclude corrections with geometry, centre motion or additional controls.

The full chain equation remains

    L^0 h+s G_z+epsilon Q_u dot u+i epsilon t e dot chi=e,
    dot z=s/epsilon,  ell(h_A)=0.                              (A9)

Thus setting s to a convenient algebraic value without integrating dot z is not a solution. The phase and u speeds above are derivatives of the specified source family, not independently assigned complex incident amplitudes.

## Precise boundary

The tested dangerous source direction is leading quadrature; a distinct u column has a leading radial component but the corresponding explicit speed spends an unbounded u budget. The next centre correction includes the unestimated actual curvature response M V_+. Neither a bound for a physical centered normal correction of that remainder, nor an actual positive-t family in the large-centre regime, has been constructed.

First unproved arrow: obtain a complete source-specific centered real geometric correction estimate on an actual positive-t state family beyond the old local chart, including this remaining response and nonlinear/geometric budgets.

Reproduction: expand the displayed exact j0/j3 formulas, apply the actual linear M, and substitute the exact state identity. There is no floating computation, no spectral truncation and no claimed general uniqueness or counterpair.
