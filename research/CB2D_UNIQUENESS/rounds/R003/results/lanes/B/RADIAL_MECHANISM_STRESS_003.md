# R003/B: exact stress test of the conserved-form mechanism

This file tests a weaker intermediate implication, not the fixed target.
It deliberately replaces the required unit plane by a cylindrical entire
incident field. It therefore is NOT an admissible original obstacle pair,
does not refute CB2D, and does not justify changing the target or optimizing
physical counterexamples. Its purpose is to identify precisely which of
the conserved-form assumptions still fail to use the single incoming atom.

## Tested implication

The proposed weaker implication is that an actual compact Dirichlet source,
nonzero physical source pairing, complete source jumps, common-zero
component, and common real source-action value by themselves prohibit an
annular component terminating at two mixed source faces.

## Exact configuration

Fix k>0 and integer m>=0. Choose two consecutive positive zeros a<R of
Y_m(kr). Define, in physical polar coordinates,

    p_m=J_m(kr) exp(i m theta),
    s_m=-H_m^(1)(kr) exp(i m theta),
    U_m=-iY_m(kr) exp(i m theta).                     (D1)

The first function is entire in Cartesian coordinates (expand J_m at the
origin). The second is outgoing in either disk exterior. The full field
vanishes at both radii a and R, and both sources are the actual normal
derivatives of this field for that changed incident profile. The inner
source is

    q_a=-ikY_m'(ka) exp(i m theta).                   (D2)

All source normals point from the disk into its own exterior. No density
is fitted. The characteristic zero component at the outer radius is

    S_R={zw=R², a<|z|<R²/a},                         (D3)

on its physical radial logarithmic branch. Its two boundary circles are
mixed source faces. They do not meet the physical diagonal source corner.

## Elementary identities used

The Bessel equation gives (r[J_mY_m'-J_m'Y_m])'=0. The regular and
logarithmic leading series at zero fix the constant:

    J_m(t)Y_m'(t)-J_m'(t)Y_m(t)=2/(pi t).            (D4)

Thus each positive Y_m zero is simple and J_m is nonzero there. The
existence of arbitrarily large positive zeros can be checked without a
numerical root: v(t)=sqrt(t)Y_m(t) satisfies
v''+[1-(m²-1/4)/t²]v=0. For sufficiently large t that bracket is at least
1/2. Write v=rho sin(phi), v'=rho cos(phi). Direct differentiation gives
phi'=(v'^2+[1-(m²-1/4)/t²]v²)/(v²+v'^2)>=1/2. Hence phi crosses
successive multiples of pi and produces simple positive zeros.

The entire plane angular integral, obtained termwise from its exponential
series, is

    integral_0^{2pi} exp[-ik a cos(theta-phi)] exp(i m phi)dphi
       =2pi(-i)^m J_m(ka) exp(i m theta).

Applying the original source far-field formula to (D2), and then (D4) at
Y_m(ka)=0, gives exactly

    F_m(theta)=4i(-i)^m exp(i m theta),
    N=||F_m||²/(2pi)=16,
    H=4iJ_m(kr)exp(i m theta),
    H#=-4iJ_m(kr)exp(-i m theta).                    (D5)

The physical pairing is integral q_a conjugate(H)ds=-16. Thus its strict
nonzero value is retained in this mechanism test.

## Both conserved forms can be evaluated completely

In characteristic polar variables,

    d_minus r=i r dtheta,
    d_minus theta=-i dr/r.

Using (D1), (D4), (D5) yields

    beta=[alpha(U,H#)+alpha(U#,H)]/2
         =-(4/pi)(dz/z-dw/w),                       (D6)
    alpha(U,U#)=2m Y_m(kr)² dr/r.                   (D7)

Thus the outer loop has beta period -16i, exactly the actual-source law
-iN. It can be transported to either mixed source end with that same
orientation. No source-face sign contradiction occurs.

Normalize the current primitive to zero on r=R. Its source-wall value is

    c_-=-2m integral_a^R Y_m(kr)² dr/r.              (D8)

For m=0 it is zero. For m>0 it is strictly negative. Every arrival of S_R
has the same primitive value zero, and its full mixed source action equals
-c_-. Consequently both the balanced nonzero beta period and the new common
source-action relation are compatible with this exact source-boundary
annulus. Neither a nonzero nor a zero c_- alone yields an obstruction.

## Exact failed assumptions relative to the original target

The incident field p_m is not the required coefficient-one plane wave.
Moreover U/H=U#/H#=-Y_m/(4J_m), so the phase determinant is identically
zero. The original plane's four-frequency argument in M004 excludes this
degeneracy. Thus this file does NOT refute the full M004 hypotheses; it
shows that the conserved-form calculation alone has not yet used their
essential source-specific content strongly enough.

The same test is compatible with finite-sheet arrival probabilities on
the annulus, including reflection and half mass on each source face. It
does not challenge A's scoped measure theorem. It challenges any proposed
automatic exclusion that uses only its geometry and the two conserved
forms while forgetting the incoming atom and proper phase determinant.

All calculations are exact algebra and Bessel ODE/series identities; no
numerical certificate or parameter optimization is performed.
