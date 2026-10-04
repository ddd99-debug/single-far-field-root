# Actual shell metric and non-small Joukowski constants

AUTHOR_RESEARCH; H-forward. This is an author response to the lead's TWO_SIDED_LENS_ATTEMPT_001, not a reviewer acceptance. No new exact zero-control state is supplied.

## Exact physical energy identity

Use r=exp(s), meridian factors M,J of C095, and h=r^(1/2)sqrt(M). In (s,theta,phi) coordinates the physical Euclidean metric has coefficients r^2 J, r^2 J, r^2 sin(theta)^2 M^2. Thus volume is r^3 M J ds dOmega, with the positive real branches. For an axisymmetric field u and y=hu,

    ||u||_(H1(shell))^2
      = integral [ |y_s-a y|^2 + |y_theta-c y|^2
                        +r^2 J |y|^2 ] ds dOmega,
    a=partial_s log h=1/2+M_s/(2M),
    c=partial_theta log h=M_theta/(2M).

This exact identity includes both poles because y is regular zonal and the measure is the spherical measure. There is no 1/sin(theta) division in the axisymmetric energy.

Consequently the cylinder norm integral(|y_s|^2+|grad_S2 y|^2+|y|^2) is bounded by G^2 ||u||_H1^2, where

    G^2=max{2, sup_shell (1+2|a|^2+2|c|^2)/(r^2 J)}.

The reverse bound is E_geom^2=max{2,sup_shell [2|a|^2+2|c|^2+r^2J]}. These are ordinary real geometric constants. If needed a boundary extension can be made with y(a+t)=chi(t)e^(-t(N+1/2))g, supported in a real collar. Its cylinder H1 norm is <=C_chi ||g||_H^(1/2), by a direct all-degree integration. Thus E_geom C_chi is an actual physical lifting bound from the gauged datum.

At a fixed enclosing sphere R, retain the WHOLE outgoing operator T_R with eigenvalues k H_l'(kR)/H_l(kR), all l,m. If K is the ordinary variational inverse norm on zero-inner-trace H1 and L is the corresponding form norm, then

    ||u||_H1(truncated exterior) <= (1+K L) E_geom C_chi ||g||_H^(1/2).

For sigma>0, ||g||_H^(1/2) <= C_sigma ||g||_(A_sigma^(1/4)),

    C_sigma <= exp(sigma) (1/(4 e sigma))^(1/4).

The last bound follows by maximizing x^(1/4)e^(-sigma x), x>0, with x=l+1. It is a coarse valid majorant for every l. Therefore the required ordinary physical constant is explicitly the product of (1+KL), the collar lifting, geometric conversion, and positive-width embedding constants. This does NOT assume an analytic forward inverse.

## Joukowski geometry, all poles and global real fluid

Let Phi(w)=beta(w+gamma/w), beta>0, gamma>0. On |w|>sqrt(gamma) it is univalent: equality of two values gives (w1-w2)(1-gamma/(w1 w2))=0, and the second factor cannot vanish. Its derivative never vanishes there. It maps the upper half of this exterior disk to Im(Phi)>0 since Im(Phi)=beta Im(w)(1-gamma/|w|^2).

At a real r>sqrt(gamma), put c_r=gamma/r^2. Then

    M=beta(1-c_r),
    J=beta^2[(1-c_r)^2+4c_r(1-mu^2)],
    K_potential=c_r/(1-c_r)^2.

The real surfaces have horizontal semiaxis beta(r-gamma/r) and axial semiaxis beta(r+gamma/r). Both increase strictly with r>sqrt(gamma). They are smooth embedded nested spheroids; revolution of the injective upper-half meridian gives a one-to-one fluid shell, not merely locally regular level sets. Their exterior is connected and every larger real level is in the actual exterior of the inner spheroid.

On a complex ellipse of width tau, the two meridian arguments lie in |w|>=r exp(-tau). If r exp(-tau)>sqrt(gamma), both Phi' factors are nonzero. This proves J has no zeros there and fixes the square-root branches. M is a positive scalar at each real s. Hence both pole values and all complex branches needed on the lead's lens are controlled. The exact J zeros occur at mu=+/-cosh(log(r/sqrt(gamma))); this records the sharp available angular domain rather than hiding it.

Take gamma/Q^2=1/2. Then the inner axial ratio is 3. A lens annulus exp(-H-eta)<|w|<exp(b+eta) is lawful whenever sigma+eta<(log 2)/2, because exp(-H-eta)=Q exp(-sigma-eta)>sqrt(gamma). There is no upper radial obstruction. In the real shell r>=Q, 0<c_r<=1/2, a=(1+c_r)/(2(1-c_r))<=3/2, c=0 and r^2J>=beta^2 Q^2/4. Therefore

    G^2 <= max{2,22/(beta^2 Q^2)}.

Also r^2J <= beta^2(r+gamma/r)^2 <= beta^2(exp(b)+gamma exp(-b))^2 on this shell, giving an explicit E_geom bound. This is a genuine non-small geometric example. It is a forward-tool test and is not claimed to satisfy two zero walls for the C105 source or the original plane.

## Scope

K remains an ordinary, separately checkable outgoing physical inverse, not C1 or the normalized shape inverse. C095's spherical Neumann estimate is not used to bound it for this non-small spheroid. The lead's finite-mode physical-norm step can use exactly these constants. Establishing critical C1 from them remains in the lead's unreviewed lens derivation; this file supplies its physical input/domain calculation.
