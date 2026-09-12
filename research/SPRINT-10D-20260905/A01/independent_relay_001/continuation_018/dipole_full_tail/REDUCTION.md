# Exact full-tail reduction of the complex-dipole continuation test

AUTHOR DERIVATION, NOT_FRESH_VERIFIED. No original general physical gap is claimed closed. This develops the native lead's COUPLED_PHYSICAL_SYSTEM.md Section 5 after that lead's independent initial judgment and actual research. The source is a real physical auxiliary pair, not an arbitrarily assigned wall phase.

Set k=1 by coordinates; the target remains the coefficient-one plane p=exp(i r mu), with d the z-axis. Let a,b be the first two positive roots of j_1, and q0=j_1(r) sin(theta) exp(i phi). Both complete spheres are zero walls of this entire complex auxiliary field, with zero scattered field. Its normal derivatives are k j_1'(k r_j) sin(theta) exp(i phi) in unscaled coordinates and have critical poles. The native NEXT equation for a first-order insertion of p-q0 is

    (T_2 - conjugate(T_0)) conjugate(f)
      = conjugate(p_b) - conjugate(T_0) conjugate(p_a),
    f(mu)=(1-mu^2)g(mu), g smooth.

T_m is outgoing propagation from a to b in the azimuthal sector m. Its multiplier on P_l^m is t_l=h_l^(1)(b)/h_l^(1)(a). Conjugate(T_0) conjugates the multiplier. The same radial constants j_1'(r_j) occur in the m=0/m=2 trace relation on each sphere, so no ratio of the two normal derivatives was omitted from NEXT.

## Intertwining and the actual smooth class

Define K=(1-mu^2)d_mu^2. Then K P_l=P_l^2, where the associated Legendre convention has sign (-1)^2=+1. Consequently T_2 K=K T_0. Every pole-divisible f has f=K h with h smooth, by integrating g twice; h is unique modulo degree 0 and 1. For a smooth axisymmetric function on the sphere this integration is legitimate up to both endpoints. Thus setting G=conjugate(h) gives the equivalent equation

    (K T_0-conjugate(T_0) K)G = rhs.

The exact polynomial identity is

    K P_l=-l(l-1)P_l+2 sum_(0<=j<l, l-j even) (2j+1)P_j.

For example K P_2=2P_0-2P_2. It follows from the Legendre differential equation and the expansion mu P_l'=l P_l+sum_(j<l,same parity)(2j+1)P_j. For smooth G the coefficients decay faster than any polynomial, so the coefficient sums and the differentiated Legendre series converge; there is no finite-mode approximation in this identity.

Write I_j=Im t_j and G=sum G_j P_j. Since

    j_j(b)-conjugate(t_j)j_j(a)=i I_j h_j^(1)(a),

the j-th equation, divided by 2(2j+1), becomes

    sum_(l>=j+2,same parity)(t_l-conjugate(t_j))G_l
      -i c_j I_j G_j = F_j,
    c_j=j(j-1)/(2j+1),
    F_j=(i/2)(-i)^j I_j h_j^(1)(a).

The incident coefficients are the full (2j+1)(-i)^j for the conjugate plane. No incoming plane coefficient is truncated or replaced by a smooth angular density.

## Three-term equation for parity tails

Let H_j=sum_(l>=j,same parity)G_l. Subtract the j+2 equation from the j equation. Using G_j=H_j-H_(j+2) gives

    -i c_j I_j H_j
    +[t_(j+2)-conjugate(t_j)+i c_j I_j+i c_(j+2) I_(j+2)] H_(j+2)
    -i(2+c_(j+2)) I_(j+2) H_(j+4)
      =F_j-F_(j+2),                    j>=0.

These are two infinite tridiagonal systems, one for each parity. At j=0,1, c_j=0, so the irrelevant integration constants H_0,H_1 disappear. Conversely, if the tails decay sufficiently to define a smooth G and both sides of the original equations tend to zero as j tends to infinity, the recurrence implies that the original residual is constant on each parity and hence zero. The decay requirement is essential; the recurrence alone with arbitrary formal tails is not an equivalent physical solution.

At high degree I_j is much smaller than Re t_j, so the central coefficient has the nonzero leading behavior rho^(j+1)(rho^2-1), where rho=a/b. This suggests a tail estimate after row scaling. It is a hypothesis to test and prove, not a certified inverse or a nonlinear construction.

## Required reconstruction if the range equation is solved

Recover f=conjugate(KG). Its coefficients are

    f_j=conjugate(-j(j-1)(H_j-H_(j+2))+2(2j+1)H_(j+2)).

The m=0 outgoing correction has coefficient [f_j-(2j+1)i^j j_j(a)]/h_j^(1)(a). The m=2 field is K applied, in the angular-amplitude sense, to the outgoing m=0 expansion with inner coefficients G_j. Uniform convergence of the resulting fields and their required derivatives for r>=a must be proved. At the two walls, W_0=f and W_2=conjugate(f) yield the real velocity

    v_j(theta,phi)=-2 Re(f_jwall(mu) exp(-i phi))
                    /[j_1'(r_j) sin(theta)].

Here f_jwall denotes the whole trace on the j-th WALL, not a Legendre coefficient. Pole divisibility makes the quotient smooth; the critical poles are not discarded. The incident -q0 supplies its own m=1 component with zero traces on both base spheres.

Even a complete first-order reconstruction would only establish a tangent direction at this auxiliary physical pair. Second-order source reproduction, convergence of an actual moving-boundary family, admissibility throughout it, and arrival at the exact single-plane endpoint remain unproved. No other original geometry or degenerate configuration is excluded.
