# MAIN23 — a spatial source coefficient beyond the phase-cut row

Main personal derivation,2026-10-14 13:27UTC. AUTHOR_UNVERIFIED.
N07's whole phase-cut comparison has returned dependent. This note uses
the actual original f_a near an actual regular interior vortex arc;
it does not replace it by the smoother mu-source or assume such an arc
exists in every pair. Native overlap search recalled MAIN07/N02 trace
costs and the old amplitude-phase covariance; no novelty assertion.

Use MAIN22's compact arc, real normal matrix D, G=D^T D, y=r v(phi),
g=v^T Gv, and actual canonical phi_a(theta). Fix a point s on the arc.
The leading angular coefficient of the ORIGINAL source is formally

 f_a(s,rv)=r^-1 F_s(phi)+lower,
 F_s(phi)=det(G)/g^(3/2)
     [p(gamma(s))-e_a(gamma(s))-phi_a(arg(Dv))].          (23.1)

Only boundedness of phi_a is currently accepted. Therefore (23.1)
must be justified in an angular integral or rescaled Lp sense; it is
NOT a pointwise O(1) remainder after substituting a rough phase function.
The physical phase is arg(Dv)+O(r), and claiming a pointwise derivative
of phi_a would be invalid. This is the first analytic obligation.

There is nevertheless an exact algebraic evaluation of the FIRST
normal angular coefficient of the displayed leading load. Put

 b_phi=integral_0^(2pi) phi_a(theta)(cos theta,sin theta)^T dtheta.

If u(theta)=(cos theta,sin theta), the normal angle change has
v=D^-1u/|D^-1u| and |dphi|=g/|det D| dtheta. Hence

 [det(G)/g^(3/2)] v |dphi|=|det D| D^-1u dtheta,
 integral_0^(2pi) F_s(phi)v(phi)dphi
                         =-|det D(s)| D(s)^-1 b_phi.    (23.2)

Orientation is paid by the absolute Jacobian even when det D<0.
The p(gamma)-e_a(gamma) contribution is exactly zero because the
integral of u is zero. It is retained in all other angular modes.
No physical coefficient was independently prescribed or set to zero.

For a flat two-dimensional normal Laplacian,
Delta_y[(c.y)log r]=2(c.v)/r. Since L v_a=-f_a, (23.2)
predicts the logarithmic normal-response coefficient

 c(s)=|det D(s)| D(s)^-1 b_phi/(2pi).                   (23.3)

A genuine actual-response assertion would have to prove, with the
complete variable metric, longitudinal terms and outgoing correction,

 v_a(s,y)-v_a(s,0)=(c(s).y)log|y|+o(r|log r|),          (23.4)

or a precisely specified averaged/weak version if that is the strongest
valid conclusion at bounded phi_a regularity. The formal normal model
alone does not prove (23.4). The full Green representation is a possible
route: the original source is order1/r, the inner boundary correction
is smooth on this separated tube, and angular first moments determine
the logarithmic singular part. All rough-composition errors must still
be paid. No mathematical computation was used.

Every z in the ENTIRE E is smooth, so an established nonzero coefficient
in (23.3) survives adding any fixed E vector. This would sharpen the
accepted h(1+|log h|) modulus at exact original-source scope. It does
NOT automatically prohibit finite quotient energy: r log r divided
by rho has a gradient whose rho²-weighted integral is locally finite.
Nor does it force the curve trace distance in MAIN22 to be nonzero.
The global canonical normal equations only say F_a(E)=0 and P_a psi=0;
they must be checked explicitly before asserting b_phi=0 or b_phi!=0.
Even b_phi=0 would leave nonresonant angular forcing and the full global
Green trace. Thus no N exclusion, nonradiation or opposite source sign
is claimed here. The proposed next test concerns this ACTUAL spatial
singular coefficient and its complete canonical/whole-wall consumer,
not another phase-cut width or a positive dual norm alone.
