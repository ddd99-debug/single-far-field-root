# Independent geometry and terminal attacks, version 1

Scope: reviewer-generated auxiliary geometry, formed before current author proofs. These are not claims of an actual equal-data pair. They require another reviewer before use as new carrying mathematics. RH_MODE=RETHLAS_ONLY; original target remains unresolved.

## Test G1: infinitely many transverse intersections

Let f(t)=exp(-1/t^2)sin(1/t) for t>0 and f(t)=0 for t<=0. Take 0<epsilon<1/2, D1=B(0,1), and D2={0} union {r omega: omega in S^2, 0<r<1+epsilon f(omega_3)}. Because f is C-infinity and positive radial radii are bounded below by 1-epsilon, these are bounded one-sided smooth domains with connected exterior. Both complete boundaries are connected.

For every n>=1, the latitude omega_3=1/(n pi) belongs to both boundaries. Their intersections accumulate at the equator, and their entire lower hemispheres coincide. The positive-root derivative is

    f'(1/(n pi))=(-1)^(n+1)(n pi)^2 exp(-(n pi)^2) != 0.

Hence each positive-root latitude is a transverse intersection and the radial union/intersection graphs max(1,1+epsilon f), min(1,1+epsilon f) fail to be C1 there. Neither compactness nor finiteness of connected complete boundary components justifies a finite crossing decomposition or smooth union/intersection construction. Radial interpolation 1+s epsilon f, 0<s<1, does produce smooth nonendpoint geometries, but supplies no zero trace for either physical field and therefore does not repair the missing WALL/realization implication.

## Test G2: individually connected exteriors, disconnected common exterior

Define the smooth increasing cap function

    h(t)=0 if t<=1/2,
    h(t)=exp(2-1/(t-1/2)) if t>1/2.

For x!=0 write r=|x| and t=x_3/r. Define

    D_plus  = {x: (r-2)^2+h(t)<1/4},
    D_minus = {x: (r-2)^2+h(-t)<1/4}.

Each domain lies in 3/2<r<5/2, so the polar formulas are smooth throughout a neighborhood of its closure. Each level boundary is regular: away from r=2 the radial derivative 2(r-2) is nonzero; when r=2, the boundary requires h(plus/minus t)=1/4, whose root t0=1/2+1/(2+log4) is strictly between 1/2 and 1 and has h'(t0)>0. The angular gradient at plus/minus t=t0 is nonzero. Thus each obstacle has a compact one-sided C-infinity boundary.

Each exterior is path connected. For D_plus, directions with h(t)>=1/4 have no obstacle on their radial ray, and in particular the positive axis connects the inner ball to infinity. In every other direction the forbidden radial interval is (2-sqrt(1/4-h(t)),2+sqrt(1/4-h(t))). An exterior point on the inner side connects radially to the inner ball, and one on the outer side connects radially to infinity. The same proof with the negative axis applies to D_minus. Strict inequalities at the exterior points avoid the boundary endpoints.

For every t in [-1,1], min(h(t),h(-t))=0. Consequently

    D_plus union D_minus = {x: 3/2<|x|<5/2},
    G_plus intersection G_minus = {x: |x|<3/2} union {x: |x|>5/2}.

Thus the common exterior has a bounded hidden component despite each original exterior being connected. Filling that component changes the obstacle union to the ball of radius 5/2; it is a new geometric operation whose effect on the actual field, admissibility, and terminal quantifiers must be proved when invoked.

## Terminal quantifier audit

The following three levels must remain distinct:

1. Geometry-only pair: two admissible domains, each with its own physical scattering field; equal far fields not assumed. G1/G2 belong here.
2. Hypothetical original equal-data pair: exact coefficient-one plane wave, fixed k,d, equal full complex far field. Rellich gives equality only in the unbounded common-fluid component before additional continuation is proved. C033 or other exact physical contact restrictions may forbid G1/G2 as equal-data realizations.
3. Third obstacle A: requires separate existence, full smooth one-sided boundary, connected exterior, and the physical zero-wall compatibility. Excluding all A satisfying extra hypotheses does not eliminate level 2 unless level 2 is proved to produce such a nonendpoint A.

G1/G2 refute only the respective geometry-only inferences. They neither refute an intrinsic original-pair reduction using physical Cauchy data nor provide an admissible scattering counterpair.

## Review acceptance checks

Any forthcoming author proof must identify the whole connected component being followed; use no implicit finite intersection partition; account for all exit/accumulation points and caps; preserve the correct side and normal; prove exterior connectedness after construction; and separate necessary conditions from a realization theorem. A third-wall or residual theorem receives no terminal promotion without a proved existential reduction or an actual physical realization.

## Search and dependencies

Native theorem search was run for geometry/connected complement and scattering/nodal intersections. No external theorem is used in G1/G2. The search found arXiv:1312.5156, Lemma 6.2, on complement components of bounded C0 domains; it is a lead only and is not imported without full context/proof inspection. Broad scattering search returned results with incompatible incidence/medium hypotheses and an unaudited general uniqueness claim; none is used.

First open arrow: a justified full original-pair reduction/realization or direct contradiction under exact scattering hypotheses.

Terminal verdict: CHECKPOINT.
