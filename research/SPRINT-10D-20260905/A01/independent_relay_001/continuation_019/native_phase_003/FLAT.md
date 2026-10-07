# Exact attack on removal of the remaining flat physical mismatch

This is an exact range countertest, not a counterpair and not a proof that the particular P4 residual is uncorrectable. It tests the next tempting implication: an arbitrarily flat smooth residual can always be removed by the base two-sphere entire-plus-outgoing inverse. That implication is false.

## Statement and assumptions

Use the same a<b, k=1 and spherical radial functions as P2. Let beta(t)=exp(-1/t²) for t!=0 and beta(0)=0, and |t|<b/2. On the outer angular sphere put

    g_t(mu)=exp(i(b+t mu))/(b+t mu),
    F_a(t,mu)=0,
    F_b(t,mu)=beta(t)[g_t(mu)-Pi_1 g_t(mu)],              (1)

where Pi_1 is orthogonal projection onto the degree-one spherical harmonic subspace; for this axisymmetric function it is just its P_1 component. The real-parameter boundary data are C-infinity, spatially real analytic, and flat at t=0 in every C^m sphere norm. They satisfy the complete l=1 two-wall compatibility. Every Taylor coefficient is zero and hence is interpolable by an entire-plus-outgoing field. Yet for EVERY real nonzero |t|<b/2 no Helmholtz field U=e+s with globally entire e and outgoing s on r>=a has these two traces.

The factor g_t is an actual outgoing monopole evaluated on the actual positive smooth radial graph r=b+t mu. Thus the loss of the analytic angular class in this test comes from an elementary physical boundary composition, not from an arbitrary nonsmooth load. The prescribed inner zero and outer data are only a range test, not two physical zero walls.

## Complete proof

All parameter and angular derivatives of g_t are bounded on |t|<=b/3, |mu|<=1. The elementary flatness of beta and Leibniz' rule prove the first assertion. Subtraction of the l=1 projection enforces the exact shell condition because the inner trace is zero.

Suppose such U=e+s existed for some fixed nonzero t. Average under rotations about e_z; this preserves the entire and outgoing properties and both traces. In the resulting axisymmetric expansion write

    U(r,mu)=sum_l [A_l j_l(r)+B_l h_l(r)]P_l(mu).

These are the usual complete separation coefficients: project the smooth solution onto P_l on each sphere, solve the radial ODE, and use regularity of e at the origin and the outgoing condition for s to identify j_l and h_l. The inner zero gives B_l=-A_l j_l(a)/h_l(a). Therefore for l!=1

    F_(b,l)=A_l d_l,  d_l=j_l(b)-t_l j_l(a).             (2)

For every fixed large radius R, the coefficients of e on that sphere obey |A_l j_l(R)|<=C_R(2l+1), for example by the L² projection bound and the norm of P_l. At large l, the exact fixed-radius estimates proved in P2 imply

    |d_l/j_l(R)| <= C_R (b/R)^l.                       (3)

There is no resonance issue in this estimate: j_l(R) is nonzero for all sufficiently large l at any fixed R, while d_l/j_l(b) tends to one. Combining (2),(3) yields

    limsup_(l->infinity) |F_(b,l)|^(1/l) <= b/R.

Since R is arbitrary, that limsup is zero. The Legendre series then converges normally for every complex mu: on each complex compact the Legendre polynomial bounds are exponential in l. Consequently F_b is the restriction of an ENTIRE function of mu.

But (1), analytically continued in mu, has a simple pole at mu=-b/t. Its numerator there is beta(t), which is nonzero, and Pi_1 g_t is a polynomial. No polynomial can remove this pole. The identity theorem therefore contradicts the entire extension deduced from (2),(3). This proves exact nonrange for every nonzero parameter, with all low angular rows already treated.

## Consequence for the current nonlinear attack

A base inverse on arbitrary smooth or fixed-width analytic boundary errors cannot be the missing theorem, even for errors flat in the deformation parameter. For each such fixed norm (1) is as small as desired near zero and still lies outside the exact image. Additional structure of P4's actual residual, or a different geometry/source correction, is necessary. This does not prove nonexistence of a suitable correction for P4 and does not extend the affine obstruction to the original obstacle class.

First still-unproved route arrow: a flat correction of the actual P4 geometry and entire incidence producing EXACT zero full far-field mismatch at a nonzero parameter. The fixed-plane endpoint remains downstream. No increase in cutoff degree, precision or Taylor order settles this image condition.

Reproducibility: equations (1)–(3) and P2's complete radial estimates constitute the proof; no numerical calculation or library is required. All data include their full infinite harmonic tails.
