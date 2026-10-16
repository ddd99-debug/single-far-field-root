# Concrete reference-source incidence for the proposed two-kernel period

AUTHOR_RESEARCH. This is a possible NEW INPUT to your coefficient/branch test, not an independent geometry-only result and not a claimed terminal theorem.

For the SAME reference quartic, every target Y(z) with rho<z<=1 has at least two REAL reference sources w in Gamma_K for which (Y(z)-w)^2=0. Here is a full short check, without a scan.

Write s=rho^2, t=z^2, u=L(z)^2. Then 1/2<s<1, s^2+s=1, t in(s,1], and u^2=(t^2+t-1)/(2t^2). The real incidence circle has center R=z(1,L/sqrt2,-L/sqrt2), radius |I|=zL, and plane I.(w-R)=0; R is perpendicular to I. Its nearest point to zero has distance

    z(sqrt(1+u)-sqrt(u)),

and its farthest point has first coordinate z(1+sqrt(u)/sqrt(1+u))>z>rho.

The nearest distance is strictly less than rho iff u>(t-s)^2/(4ts). Squaring positive quantities reduces that to

    8s^2(t^2+t-1)>(t-s)^4,

or 8s^2(t+s+1)>(t-s)^3. The latter follows from s>1/2, t>s, t<=1: its left side is >4 while the right side is <1/8. Thus the nearest circle point satisfies P<0 (use sum w_i^4<=|w|^4), whereas the farthest has P>0 just from its first coordinate. Continuity on the circle yields at least two actual reference-wall incidences. No transversality or uniqueness of these sources is claimed.

Possible use: suppose your two-kernel period I(y,w) is legitimately holomorphic in FULL w neighborhoods of the entire connected real Gamma_K, with a fixed actual lifted cycle and positive gaps for BOTH q_y(v) and q_v(w). If you prove its local radial Helmholtz reduction, then at the above q_y(w)=0 points, actual holomorphy may force the singular cos(k sqrt(q))/sqrt(q) coefficient to vanish. The surviving sin(k sqrt(q))/sqrt(q) is entire in q. This would be a specifically paid regularity condition, not an arbitrary choice of coefficients. Check all joint-domain components and coefficient propagation along Gamma_K; no scalar-only identity or source-root reset is sufficient.

Do not assume the premise: for a cycle C the second gap is min_(v in C,w in Gamma_K)|(v-w)^2|>0 with compatible roots for all original sources. If the inserted actual u_K Green germ has already left that domain, the radial reduction cannot use the original density without its own continued-period terms. Likewise, a period germ that is proved to equal an entire regular kernel has that entire continuation, but an unrelated later cycle must not be called the same period without germ identity.

For sign calibration, with a real positively oriented sphere C and two physical kernels, Green gives

    integral_C [Phi_tau(v-w) grad Phi_sigma(y-v)
               -Phi_sigma(y-v) grad Phi_tau(v-w)].dS
      = n_w Phi_sigma(y-w)-n_y Phi_tau(y-w),

where n_y,n_w are the ordinary enclosure indicators in a real nonincident configuration. When sigma=+, tau=- and both points coincide inside, the value is i*kappa/(2*pi), consistent with Phi_+-Phi_-. This is a calibration for the SAME bilinear convention, not a global classification of all complex cycles.
