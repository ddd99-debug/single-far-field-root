# R005 C014: exact strip test for the local-Hardy to original-measure arrow

Status: AUTHOR_RESEARCH / necessary abstract interface test. This is NOT an actual compact-source Helmholtz pair, NOT a physical obstacle example, and NOT an exclusion of all ways to use the actual source. It tests only the inference that the whole-coordinate-bounded H2 estimates of A007, by themselves, imply a half-coordinate moment for the original global angular measure. The failure is calculated exactly, including both harmonic measures.

## Coordinates and the unchanged parameter disk in this test

Let zeta range over the unit disk and write

    H=(1+zeta)/(1-zeta), Re H=x>0,
    z=exp H, w=i(H+1)^2,
    R=H+i pi/2+2 Log(H+1).

The branch of Log(H+1) is unambiguous because Re(H+1)>1. Thus exp R=zw, |z|>1 and |w|=|H+1|^2>1. Both coordinates avoid the closed unit material disk. For rho<1, Q=1+R-2log rho has Re Q>1. Its fractional-power estimate from C013 gives every finite moment of log(1+|R_b|), with the actual R in this model retained.

At the original disk boundary, apart from zeta=1, H=i y with y real. Hence

    z_b=exp(i y), w_b=i(1+i y)^2,
    |z_b|=1, |w_b|=1+y^2.

All finite boundary points lie on a z-source face for the unit source circle, except the one value y=0 where both coordinate moduli equal one. For each fixed bounded range of w there are only finitely many lifts of a fixed z-source value. The actual sheet can grow as |y| grows; it has not been reset.

This boundary geometry is used only for the measure test. No source q, layer representation, common-zero PDE or physical fixed oval is supplied.

## Exact whole-subdomain Hardy bound

For any L>0, the coordinate-bounded component {|z|<exp L} is precisely the vertical strip

    S_L={H=x+i y:0<x<L}.

Throughout the ENTIRE strip,

    |Re w|=2(x+1)|y|
       <=2(L+1)|H+1|=2(L+1)sqrt(|w|).              (1)

Thus the same elementary interior Parseval absorption used by A007 proves w is H2 on any disk uniformizing S_L. This is not a boundary-only use of that inequality. The direct harmonic-measure computation below verifies the finite moments as well.

## Original and local measures from the same basepoint

Take L=2. The original disk basepoint zeta=0 corresponds to H=1, which is also the midpoint of S_2. The original angular probability, expressed on the imaginary H axis, is

    dmu_global(y)=dy/[pi(1+y^2)].                   (2)

This follows directly by the Cayley map or by differentiating y=cot(theta/2).

For completeness derive the strip measure rather than appealing to a comparison theorem. The map

    r=exp(i pi H/L)

sends S_L conformally to the upper half-plane and H=L/2 to r=i. Its left edge x=0 maps to r=exp(-pi y/L)>0. The Poisson density from i is dr/[pi(1+r^2)]. Changing variable gives

    dmu_strip,left(y)=dy/[2L cosh(pi y/L)].         (3)

The right edge has the same density and carries the remaining half of the probability. For L=2 the shared left-edge density is dy/[4 cosh(pi y/2)]. The right edge is an ARTIFICIAL exit of the coordinate-bounded subdomain; it cannot be discarded in a full-disk holomorphic mean.

Polynomial moments of |y| are finite for both strip edges because their densities decay exponentially. Since |w|=|H+1|^2, w has a square-integrable boundary value for this strip cover, in agreement with (1).

However, for the original global angular probability,

    integral sqrt(|w_b|) dmu_global
       =(1/pi)integral_R dy/sqrt(1+y^2)=infinity.    (4)

The global coordinate logarithm and actual-log moments remain finite:

    integral log(1+|w_b|) dmu_global<infinity,
    integral [log(1+|R_b|)]^p dmu_global<infinity

for every finite p. Thus the failure does not come from deleting the actual log or assuming an infinite boundary value on a positive-measure set.

On the shared left edge, the exact density ratio is

    kappa(y)=dmu_global/dmu_strip,left
       =2L cosh(pi y/L)/[pi(1+y^2)].                (5)

For every q>1,

    integral kappa^q dmu_strip,left=infinity,

because its tail is comparable to exp((q-1)pi|y|/L)/|y|^(2q). In particular the L^(4/3) comparison needed in C013 fails. This explicitly calculates the otherwise unspecified measure-transfer loss.

## Exactly which actual-source input is absent

This pair does NOT obey the global original two-phase source bound. Its first coordinate has an unmatched positive atomic logarithmic mass at zeta=1, whereas log|w| has no such atom, so it also violates main M001's actual-source atomic balance.

One can see the source-growth failure directly. Fix an imaginary part y0 so Re(lambda exp(i y0)) is nonzero, and let H=x+i y0 with x tending to infinity. The term |Re(lambda z+eta w)| then grows like exp x, while

    sqrt(|zw|)=O((1+x)exp(x/2)),
    log(1+|R|)=O(log(1+x)).

Thus the full interior source inequality cannot hold. The example therefore cannot be used against a globalization proof that genuinely exploits that full inequality or the actual fixed-oval structure. It only disproves the unsupported inference from coordinate-bounded Hardy estimates plus logarithmic control and finite mixed fibers to the original-measure half-moment.

## Consequence for the current computation

A007's local estimate is substantive and correct. The exact new information needed for transfer must come from additional actual global source/geometry; it is not already encoded in that local H2 conclusion. Equations (2)-(5) show why simply summing local disk bounds, or identifying a local harmonic measure with a restriction of the original one, is invalid.

This calculation does not settle M. Its role is limited to testing the current proposed analytic interface. The compact-cycle source correlation from C010 and the nonzero reflection forcing from C012/C013 are separate unpaid steps even when all integrals are finite.

Reproduction: compute the Cayley boundary variable, map the strip to the upper half-plane, retain the artificial right edge, and compare the exact densities. All calculations are elementary and complete above; no external theorem or numerical experiment is imported.
