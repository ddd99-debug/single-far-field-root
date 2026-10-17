# R005/B: a sharp proper-normalization test of the geometric tail route

RH_MODE=RETHLAS_ONLY. Status AUTHOR_RESEARCH. This is an abstract test of a proposed new arrow, not an obstacle, an auxiliary physical illumination, or a refutation of CB2D. It tests whether proper joint normalization, the canonical product logarithm, actual disk angular measure, corner-only arrivals, and regular local corner charts alone improve the critical tail.

## Statement and exact scope

Let Omega={|z|>1,|w|>1}, and let S={Re t>0}. Define

    nu(t)=(exp(t),exp(1/t)),    R(t)=t+1/t.

Then nu is a proper injective holomorphic immersion into Omega. Its image is a closed nonsingular analytic curve, S is its proper normalization, and exp R=zw. The antiholomorphic involution t -> 1/conjugate(t) exchanges/conjugates the two coordinates and fixes t0=1. Disk-cover angular measure based there has corner-only finite arrivals, with finite R almost everywhere. For the actual integer N=(R_b-Log(z_b w_b))/(2pi i),

    D=Re R(1)-E Re R_b=2,
    lim_{s->infinity} s mu{|N|>s}=2/pi^2=D/pi^2.

Thus the R003 tail lower-bound constant is attained even with proper joint normalization. The construction lacks the original complete source equations and a closed physical outer oval. It must not replace the actual S. The full source equations combined with R004's no-affine theorem explicitly exclude this diagnostic, as proved below.

## Proof: properness and the exact image

Both coordinate moduli exceed one because Re(1/t)=Re(t)/|t|^2>0. If nu(t_j) lies in a compact subset of Omega, then for fixed 0<delta<M,

    delta <= Re t_j <= M,
    delta <= Re(1/t_j) <= M.

Therefore delta/M <= |t_j|^2 <= M/delta, so t_j stays in a compact subset of S. This is properness of the joint map, not an unproved coordinate projection property.

For injectivity suppose t2=t1+2pi i n and 1/t2=1/t1+2pi i m. If either integer is zero, both are zero. Otherwise t1 t2=-n/m. Writing t1=x+iy, x>0, reality forces y=-pi n, and then x^2+pi^2 n^2=|n/m|. This would imply pi^2 |mn|<1, impossible for nonzero integers. Hence t1=t2. The first coordinate derivative exp(t) never vanishes, proving immersion. Local logarithms of z supply holomorphic graph charts. Properness excludes other escaping preimages in such a chart, so the image is closed and locally a single analytic graph. Its normalization is exactly S.

The involution statement and exp R=zw are direct substitutions. Its fixed locus is the open semicircle |t|=1, Re t>0; its endpoints are source corners. In particular this is not a complete physical outer zero wall.

## Exact angular probability and tail

Use t=(1+zeta)/(1-zeta), with t(0)=1. At zeta=e^{i theta}, excluding theta=0,pi, t=i cot(theta/2)=iy, and

    z_b=e^{iy},  w_b=e^{-i/y},  R_b=i(y-1/y).

Thus both coordinates are on their source unit circles and R_b is finite almost everywhere. The actual angular pushforward makes y standard Cauchy. More directly,

    R=2(1+zeta^2)/(1-zeta^2),
    Im R_b=2 cot(theta).

Since doubling the disk angle preserves normalized Lebesgue measure, Y=Im R_b has centered Cauchy law of scale two. Hence

    mu{|Y|>T}=1-(2/pi) arctan(T/2) ~ 4/(pi T).

The principal argument only changes Y/(2pi) by at most 1/2, so the two-sided squeeze proves s mu{|N|>s}->2/pi^2. Boundary Re R_b is zero and R(1)=2, giving D=2. No arbitrary exhaustion or area measure is used.

The source parameter correspondence is locally negative: writing z_b=e^{it_source}, w_b=e^{-iu_source}, one has t_source=y, u_source=1/y, and du_source/dt_source=-1/y^2<0. Each compact regular chart fixes its integer. Its constants degenerate as y goes to zero or infinity; that is precisely where the critical tail sits.

## Why the complete actual source rules it out

Suppose, additionally and only for this test, there were entire H,H# and continuous bounded V,V# on the compact source torus satisfying HR_b=4pi V and H#R_b=4pi V# at every finite arrival. For y_j->infinity with y_j modulo 2pi tending to arbitrary beta, the bases tend to (e^{i beta},1), while |R_b|->infinity. Thus H=H#=0 on every point of {|z|=1,w=1}. The one-variable identity theorem yields H(z,1)=H#(z,1)=0 for every complex z. The same argument as y->0 yields the other characteristic line. This violates the already read exact R004 no-common-affine-line theorem for an original source.

This final exclusion is source-specific. The model therefore does not refute the actual C target. It identifies exactly why a recursion based only on properness, angular probability and regular corner charts cannot pay C: it misses the constraints on all high-sheet cluster pairs supplied by the entire original source. No actual source or obstacle has been synthesized or optimized.

## Dependencies and first open arrow

Only elementary exponential identities, compactness, local logarithms and the displayed Cauchy distribution computation are needed for the diagnostic. R003 M006 supplies the comparison target D/pi^2; R004 frozen M002_v2 supplies the actual-source exclusion of its characteristic cluster lines. Both complete manuscripts and their exact first reports were read. No retrieved theorem is imported. Native search_001 and web fallback found distinguished-variety literature with stronger algebraic/all-boundary hypotheses; none pays the actual almost-everywhere boundary arrow.

First open arrow: the complete original-source relations control high-sheet clusters near curved common components strongly enough to force an actual o(1/s) tail or another contradiction.

Reproduce properness before injectivity, retain both actual coordinate phases in the angular pushforward, then use all cluster pairs before invoking the affine-source exclusion. This is a diagnostic and a failed geometric closure, not an independent verification or a general C theorem.
