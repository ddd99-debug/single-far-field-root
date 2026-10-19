# Alternative author calculation of the local root orders

This is an analytic coefficient check by the same author. It is not an
independent review, computational certificate, or whole-problem verification.
It checks DIRECT_SINGULAR_REACH_001.md without invoking its generic A004 jet
formula. No numerical approximation is used.

Take t0=0 in the explicit local diagnostic, put z=xi, w=2ell+eta,
q0=a(1+i), h0=-i, and sigma=(-1)^(m+n). The frozen scalar combination is
G=F_-+i F_+. Its source integrand combines to

    f_-(r)+i f_+(r)=2a(1+i)sinh(gamma r).

The full explicit field contribution is

    G_U=2 sigma (1+i) sin(a(xi+eta)/2)
                         sinh(gamma(xi-eta)/(2i)).

Its degree-two term is

    -i sigma a gamma(1+i)(xi^2-eta^2)/2,

and it has no degree-three term, because both factors are odd.

The endpoint correction, with its original orientation, is

    G_I=i a(1+i) integral_(-i xi)^0
          J((xi-ir)(2ell+eta+ir)) sinh(gamma r) dr.

For its degree-two and degree-three terms, exactly the following pieces
of the convergent analytic series contribute:

    sinh(gamma r)=gamma r+O(r^3),
    J(...)=1-2 kappa ell(xi-ir)+terms of total degree >=2.

Terms not displayed contribute total degree >=4 after integration. This is
a coefficient extraction from the exact entire integral, not a replacement
of the source evolution by a truncated kernel. The elementary integrals are

    integral_(-i xi)^0 r dr=xi^2/2,
    integral_(-i xi)^0 (xi-ir)r dr=xi^3/6.

Therefore

    G = i a gamma(1+i)/2 * [(1-sigma)xi^2+sigma eta^2]
        -i kappa ell a gamma(1+i)xi^3/3
        + terms of total degree >=4.

For the fold sigma=-1, the first equation has gradient
(P,A)=(-q0,-q0/2), so its zero curve has eta=-2xi+O(xi^2).
The restricted G has quadratic coefficient -i a gamma(1+i), hence

    R''(0)=-2i a gamma(1+i)=4a gamma/(1+i) !=0.

For the cubic sigma=1, its gradient is (P,A)=(0,q0/2), so the first zero
curve has eta=O(xi^2). Its quadratic eta term is then O(xi^4), and

    R'''(0)=-2i kappa ell a gamma(1+i)
            =4 kappa ell a gamma/(1+i) !=0.

These are precisely (10) and (11) in the direct-reach file at t0=0. The
general t0 computation there is supported separately by the exact source
derivative formulas. Both orders are exact because A is nonzero and the
first surviving scalar coefficient is nonzero.

Operational note: an attempted `python -c` availability probe returned exit
code 1 with empty stdout/stderr through the Windows alias. No Python result
was obtained, no package installation or alternate interpreter search was
performed, and no executable calculation supports these mathematical claims.
The checks above are complete analytic derivations.
