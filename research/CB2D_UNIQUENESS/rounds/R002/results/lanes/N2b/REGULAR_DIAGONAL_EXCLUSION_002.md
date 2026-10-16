# N2b: exclusion of regular physical-diagonal endpoints

RH_MODE=RETHLAS_ONLY. Exact limited author consequence of
CHARACTERISTIC_BOUNDARY_JUMPS_001.md. This is not complete N2.

## Statement and hypotheses

Use the original smooth Jordan D, actual q, actual U and entire H=-integral Jq.
Let b in Gamma. On the local physical logarithmic sheet, if q(b) is nonzero,
there is a neighborhood N of (b,conjugate(b)) in C^2 such that the actual
holomorphic U has NO zeros in N intersection (G x G*).

Consequently, for the canonical M004 common-zero component, a finite
accumulation point on the physical diagonal at which BOTH q(b) and H(b)
are nonzero is impossible. This second conclusion includes arbitrary
incoming deck histories, since the actual source representation itself
forces those histories to stabilize at the physical sheet near such a limit.

No conclusion here excludes off-diagonal mixed ends, a physical diagonal
point with q(b)=0, or nonphysical sheets over a point with H(b)=0.

## Proof of the local physical-sheet assertion

The complete logarithmic source formula is C1 up to the local closed product
of the two exterior sides. To see this without analytic-wall assumptions,
split each first derivative into a Cauchy integral with smooth density, a
logarithmic integral with smooth coefficient, and a smooth integral.
Subtract the density value at the source point in the Cauchy term. The
remaining numerator vanishes to first order in source arclength and has
continuous one-sided limits. The constant numerator is the explicit local
Cauchy jump. Logarithmic pieces are uniformly integrable. These estimates
are uniform in the other characteristic variable, including its own source
boundary; the separate logarithms enter additively, not multiplicatively.
Thus the joint first derivatives extend continuously to the product corner.
The sharper C-infinity regularity is not needed here.

Extend this C1 function to a full real neighborhood of the corner. This
requires no holomorphic extension. In smooth signed-normal coordinates it
is a C1 function on a quadrant. One can extend across each normal axis by
the elementary prescription f(-r)=3f(r)-2f(2r), which matches its value and
first normal derivative at r=0; apply it in both normal coordinates.
Call the resulting C1 extension U_tilde.

On the physical boundary diagonal the actual trace is zero:

    U_tilde(gamma(t),conjugate(gamma(t)))=0.

At each nearby point where q is nonzero, the characteristic derivatives
computed in the jump proof are

    U_z=(q/2)conjugate(nu),  U_w=(q/2)nu,               (1)
    U_conjugate(z)=U_conjugate(w)=0.

These derivatives are the limits from the holomorphic exterior product,
so the C1 extension has the same derivative at the corner. In particular
the real derivative in w is multiplication by the nonzero complex number
q nu/2. The real implicit-function theorem gives a unique C1 graph

    w=f(z), f(b)=conjugate(b),

for all zeros of U_tilde sufficiently near the corner. Its real differential
at b is complex-linear and

    Df(b)=-conjugate(nu(b))/nu(b).                       (2)

The coefficient in (2) is nonzero, so f is a local C1 diffeomorphism.
By uniqueness of the zero graph,

    f(gamma(t))=conjugate(gamma(t))                     (3)

on the whole nearby source arc. Equations (2)-(3) specify which side f maps
to which side. Since nu points from D to G,

    Df(b)nu(b)=-conjugate(nu(b)),

which points into D*, not G*. By continuity the same strict side relation
holds throughout a sufficiently small source collar. More explicitly,
in signed-distance coordinates positive on G and G*, respectively,
rho_*(f(gamma(t)+r nu(t))) is zero at r=0 and has a strictly negative
r-derivative there; it is therefore negative for small positive r,
uniformly for t in a smaller arc.

Hence f maps the local exterior side G into the conjugate material side D*.
A zero of the original U in G x G* would have w=f(z) in D*, a contradiction.
This proves the local exclusion. The auxiliary C1 extension was used only
for the real implicit-function theorem; it was never asserted to solve
Helmholtz or be holomorphic across the original wall.

## Canonical-lift qualification

Suppose points on the M004 zero lift approach (b,conjugate(b)) and H(b) is
nonzero. Choose a fixed local physical logarithm L0 of P near that base
point. The local physical-branch field U0 extends continuously there.
For every approaching point of the actual lift,

    U0=(i/2)n H, n in Z,                               (4)

because the lift logarithm is L0+2pi i n and its field is zero.
As the base tends to the physical corner, U0 tends to zero whereas H
tends to H(b) nonzero. Equation (4) forces n=0 for every sufficiently close
point. If q(b) is also nonzero, the first part excludes these zeros.

It would be wrong to omit H(b) from this second statement. On a nonphysical
sheet n, the boundary value at the physical diagonal is -(i/2)nH(b).
At H(b)=0 this value can vanish even when q(b) is nonzero, and the
physical-sheet implicit-function argument does not automatically apply.
Unbounded deck histories near zeros of H are also not controlled by (4).

## Actual-source content and limitation

The exact physical pairing

    integral_Gamma q conjugate(H)ds=-||F||_2^2/(2pi)<0

implies that q(b)H(b) is nonzero at SOME source point, hence on a nonempty
open source arc. Thus the canonical component has a genuinely excluded
physical-diagonal boundary arc for the actual source. This does not force
its remaining ends to encounter that arc. The finite-annulus geometry in
M006 meets mixed source boundaries away from the physical diagonal, so
this exclusion does not close the missing global bridge.

No claim that q has no zeros, that H has no zeros, or that either zero set
is finite is made.

## Stress test and first unsupported line

At q=0, the local graph argument is unavailable. This is a real limitation
of that method, not merely a missing estimate. For a local upper-half-plane
model take U(x,y)=sin(a x)sin(b y), with a,b positive and a^2+b^2=k^2.
It solves Helmholtz, vanishes on y=0, and its normal derivative
b sin(a x) vanishes at x=0. In characteristic variables its factor
sin(a(z+w)/2) vanishes on w=-z. That zero graph lies in
Im z>0, Im w<0 and tends to (0,0). Thus the assertion with q(b)=0 allowed
is false even for an analytic local Helmholtz model. This model is not an
original scattering field or a physical obstacle counterexample.

The original actual-source pairing cannot turn the locally excluded
diagonal arc into an exclusion of all mixed ends. The first unsupported
line toward N2 remains:

    the canonical outer-wall component must encounter an incompatible
    actual-source boundary correlation or a controlled impossible end.

## Dependencies and reproducibility

Only the exact source-cut jump derivation, a C1 real implicit-function
theorem, elementary local side orientation, and the original nonzero
pairing are used. The normal orientation and factors in (1) can also be
checked from U_z gamma'=i q/2 and nu=-i gamma'.

Native theorem retrieval for the key local assertion is preserved in
logs/native_search_002.json; its returned CR and several-complex-variables
theorems were not applicable and none was imported. Reproduce the source
derivative limits, the C1 extension, and the strict sign of the normal
derivative in the side calculation. No numerical certificate is used.

Terminal verdict: CHECKPOINT

