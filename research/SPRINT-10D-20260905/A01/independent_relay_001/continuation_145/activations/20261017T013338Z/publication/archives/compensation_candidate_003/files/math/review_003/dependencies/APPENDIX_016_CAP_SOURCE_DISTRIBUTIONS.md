# Cap-source topology and distribution interpretation for014

AUTHOR_RESEARCH. This is a proof-detail appendix for014, not a separate
target advance. It is supplied in the proposed review003 packet.

The cap E_rho has compact closure in a single smooth graph chart
v=A-f(eta,xi)nu+eta t+xi l. Extend f smoothly with compact support in
the (eta,xi) plane, agreeing near that closure. The global real
diffeomorphism (x_n,eta,xi)->(x_n+f(eta,xi),eta,xi) maps the cap into a
bounded subset of a plane. The complement of ANY closed bounded subset
of that plane is path connected: points off the plane can move within
their half spaces and cross the plane outside a containing disk, and
points on the plane outside the set can first move normally. Pulling
back proves connectedness of R3 minus closure(E_rho), without assuming
the cap bounds a material component or invoking a spectral restriction.

Let g=1_E q_D^sigma, regarded as a bounded compactly supported density
on the original smooth wall and zero on its complement. Its layer
potential has the distributional meaning

    (Delta+kappa^2)S_sigma g=-g delta_GammaD,
    (Delta+kappa^2)(S_++S_-)g=-2g delta_GammaD.          (A1)

These identities follow by testing the fundamental solution equation
and interchanging absolutely locally integrable integrals. Near a
smooth compact surface chart, the integral of 1/|x-v| is uniformly
bounded, as seen by comparison with int_0^d r/sqrt(r^2+h^2) dr plus
the regular part. The bounded density therefore gives locally bounded
potentials and in particular L1_loc representatives; an edge of E
does not add a new distributional source to(A1).

The same potentials have the usual local H1 interpretation. One way
to verify the required starting class is that g delta_GammaD belongs
to H^-1 on every bounded real chart, by the H1 trace inequality and
g in L2(GammaD). Local constant-coefficient elliptic regularity applied
to(A1) and the already locally bounded potential yields H1_loc.
Equivalently the weak single-layer solution constructed by that trace
functional differs locally from the integral by a distributional
homogeneous Helmholtz solution, which is smooth. Only this fixed
local Sobolev assertion is used; no moving-domain uniform estimate
or analytic density assumption is present.

If all regular Helmholtz moments of g vanish, the complete outgoing
far expansion gives zero far field. Fixed exterior Rellich gives zero
outside a large sphere; real analytic uniqueness on the connected
cap complement gives zero everywhere off the cap. Since the integral
is L1_loc and the cap has three-dimensional measure zero, it is the
zero distribution everywhere. Equation(A1) then forces g=0. There
is no hidden eigenfunction supported in an enclosed material volume,
because a cap has no such complementary component.

Finally g is not zero: if q_D^sigma vanished on the open cap E, both
actual Cauchy data of U_sigma on that D wall patch would vanish. Extend
U_sigma by zero into the adjacent material locally. Green's formula
and the two zero traces show that this extension solves Helmholtz
distributionally without a boundary delta or its derivative. Interior
analyticity of constant-coefficient Helmholtz then forces it to vanish
in a full neighborhood, and uniqueness in the connected physical fluid
forces U_sigma=0 there. That contradicts the coefficient-one original
plane and its outgoing (or full-sharp incoming) scattering condition.
This closes the nonzero-moment and non-entire claims in014 exactly.
