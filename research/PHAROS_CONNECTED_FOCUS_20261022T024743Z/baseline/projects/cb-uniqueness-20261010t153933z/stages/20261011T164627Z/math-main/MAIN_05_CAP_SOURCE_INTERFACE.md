# The cap source is the missing term in an upward-flux argument

Main architectural derivation, 2026-10-11T17:48UTC. UNVERIFIED; this is
advice for the existing N19 probe, not a new assignment or accepted fact.
The half-space trace/function-space details are explicitly delegated to
that probe. No auxiliary physical incidence or counterpair is constructed.

Let D_minus be strictly inside the ORIGINAL D_plus, and take a regular
level t0 between their forward support heights in the given incidence
direction d. Write x=y+t d, Omega=D_plus intersect {t>t0}, and
A=D_plus intersect {t=t0}. Every component is retained. In the entire
half-space above this plane, the actual U=p+s is homogeneous Helmholtz
and smooth; on the entire outer part of the cap it is zero. Write
a=U|plane and g=1_A a. Because a vanishes on the smooth boundary of A,
the compactly supported zero extension g is H^1 on the plane. The full
a contains the coefficient-one constant plane trace and need not be L2.

For W=1_Omega U considered only in the OPEN upper half-space, testing
against a compactly supported smooth test function and integrating twice
gives the exact distribution identity

    (Delta+k^2)W=-r 1_(Gamma_plus intersect {t>t0}) delta_Gamma_plus,
    r=partial_(nu_plus)U.

Indeed the boundary value U kills the derivative-of-test term and leaves
-r times the test function. There is no bottom-plane term because these
tests are supported in the open half-space. Bottom data must instead be
retained as the nonzero trace g. No geometry of a single graph cap, and
no sign of r, has entered. Replacing W by a source-free half-space wave
would therefore erase an ACTUAL physical source on the outer wall.

The flux identity on the original cap, with bottom outward normal -d,
is also exact:

    Im integral_A conjugate(a) partial_t U = 0.

The outer contribution is zero because U=0 there; edge regularity is
handled by the ordinary piecewise-smooth Green limit at a regular slice.
This is a restricted integral, not a zero flux over the complete plane.

If the actual upward Dirichlet-to-Neumann relation is justified with
the needed weighted/tempered interpretation, put

    T_up = i sqrt(k^2-|D_y|^2), Im sqrt >= 0.

For compact g its self flux is the propagating quadratic form

    B(g,g)=Im <g,T_up g>
          =integral_(|xi|<k) sqrt(k^2-|xi|^2)|g_hat(xi)|^2 dxi.

Normalization here uses the unitary Fourier transform. For nonzero
compact g this is strictly positive: its entire Fourier transform
cannot vanish on the open propagating ball without vanishing identically.
The actual a is not freely chosen, and the complete relation b=T_up a
requires the separate N19 justification. Once that relation is available,
the cap identity instead says

    Im <g,T_up(a-g)>=-B(g,g)<0.

The strictly positive self term therefore demands a negative MIXED term;
it does not contradict the cap. Evanescent modes have zero imaginary
SELF energy but cannot automatically be omitted from this mixed pairing.
Grazing and the non-L2 plane must also survive the justification.

There is a useful exact source interpretation to check, rather than
simply naming the mixed term. With the convention (Delta+k^2)Phi=-delta,
let G_D be the outgoing half-space Dirichlet Green kernel. The expected
representation of the above sourced cap extension is

    W=P_up g + integral_(outer cap) G_D(.,z) r(z) dS_z.

Its sign is PLUS because the distribution source is -r delta. Taking
the bottom normal derivative, in an appropriate weak trace pairing,
would identify the same mixed flux with the outer-cap layer term:

    0=B(g,g)+Im <g, partial_t S_D(r|outer cap)>.

The statement here is a proposed interface awaiting the author's complete
edge/trace proof, not an imported Green formula with hidden regularity.
It makes the proposed contradiction test precise: one needs a NEW bound
on THIS actual outer-cap source functional incompatible with its exact
value -B(g,g). Positivity of the uncut upward propagator supplies no such
bound. Outgoing Green energy on a complete closed wall is not this mixed
cap pairing. Likewise C125's complete-wall constants do not apply to a
cap cut without paying its additional trace/localization terms.

This is the main comparison to the N17 sign screen. There, the original
pair forces a negative volume load I_C; here it forces a negative mixed
nonlocal boundary load. Either route needs an extra full-source estimate,
not an assertion that a positive self energy signs a mixed term. If N19
does not find that estimate, the genuine output is the exact source
remainder and a sharper method limit, while general N remains OPEN.
