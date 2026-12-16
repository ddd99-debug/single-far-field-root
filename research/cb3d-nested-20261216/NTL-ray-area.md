# NTL. Straight lifts at almost every angle and weighted projection area on the actual joint curve

This note uses the single-puncture alternative of R2243, with exactly
the same radial determinations, heights \(a,b\), double-plane data and
rank-one equation as NTD-decay and NDS-root. It only concerns
one-dimensional simultaneous components. Fix an irreducible such
component with unbounded \(a\), and a regular starting point with
\(a_0\) sufficiently large. Take a nontrivial closed interval of unit
directions \(v\) for which
\[
  a(u)=a_0+vu,\qquad u\ge0,\qquad \epsilon\Im v\ge c>0
\]
with one fixed \(\epsilon\in\{1,-1\}\), and with the entire fan in the
exterior \(|a|>A_0\) where all its joint lifts have \(|b|<1/4\).
For example take \(|\Im a_0|>A_0\) and \(\epsilon=\operatorname{sgn}\Im a_0\).
Such starting points are available by the Brownian lifting argument of
NDS-04, or the rotating near-maxima of N119. Use a fan with angular
aperture less than \(\pi\).

We prove three facts.

1. For almost every \(v\) the **unperturbed** straight ray lifts on
the normalization for every finite time. On any such lift write
\(b_v(u)\) for the opposite projection.
2. At large times and for the current radial mark, let \(d_v(u)\)
be the nearest distance in \(a\) to any distinct joint height at the
same \(b\) on that local mark, truncated at \(\kappa u\) for a fixed
sufficiently small \(\kappa>0\). That is, use only points in the disk
of radius \(\kappa u\) about \(a(u)\), transporting the mark there,
and take the minimum with \(\kappa u\), including if there are no
other points. Then
\[
          \int_{u>T}\int_v d_v(u)|b'_v(u)|^2\,dv\,du
                   \le C\,\big(\sup_{D,\ |a|>cT/2}|b|\big)^2          \tag{1}
\]
for all sufficiently large \(T\). Here \(dv\) is angular measure.
The weighted area estimate more generally admits any nonnegative
measurable integrable area weight on the \(b\)-disk. In particular
one may insert \((|b|\log(1/|b|))^{-2}\) in the integral, with a
right side \(C/\log(1/\sup |b|)\) instead. There is no factor counting
dyadic height bands on the right.
3. On almost every ray, the reciprocal of the largest unit-interval
variation in the later motion gives a lower separation scale. In
particular if
\[
 q_v(T)=\sup_{w\ge T}\int_w^{w+1}|b'_v(y)|\,dy,\qquad
 D_v(T)=\inf_{w\ge T} d_v(w),\qquad
 E_v(T)=\int_T^\infty d_v(w)|b'_v(w)|^2\,dw ,
\]
then \(q_v(T)\to0\), \(D_v(T)\to\infty\) and
\[
 D_v(2T)\ \ge\ c_1\min\{T,1/q_v(T)\}
       \ \ge\ c_1\min\{T,\sqrt{D_v(T)/E_v(T)}\}.                      \tag{2}
\]
Zero denominators have the infinite interpretation. This treats
nearest distances to actual joint roots whether or not they arise
from a second high start. In particular it does not assume the
existence of such roots.

## 1. Continuation up to every finite length

Off a countable set of directions, a straight line from the chosen
point meets no other critical or singular projection value. At the
starting value use the given inverse chart. Continue that germ until
the first obstruction. The domain of the resulting radial graph in
the fan is open away from its fixed edges and initial point: on a
compact lifted subsegment, finitely many successive inverse charts
also work on all nearby subsegments. These charts give a single
holomorphic function \(b=b(a)\) on this domain, with the continuing
marks. More precisely one may define the domain by requiring regular
continuation up to each endpoint, without deleting a whole direction
because of a later critical value. Uniqueness near a path and
uniqueness of the radial segment give agreement of the endpoint
germs. We work with this open domain in area integrals.

For a fixed length \(N<\infty\), the number of distinct reachable
\(a\)'s of length \(\le N\) above one \(b\) is bounded uniformly in
\(b\), including as \(b\to0\). Here and below reachable means on
this radial graph. To see this, choose a common finite angular
strip of the universal cover \(|t|>R,\ R>4\), with room for the
bounded range of arguments of the straight paths and either radial
determination. Increase \(A_0\) if needed. Use (2) of NTD-decay,
\[
   dZ_\sigma(t)=K_0(t;a,b)(Z_\sigma(a)+P_{\sigma,t}(a,0))\,da,
     \quad H_\sigma=W Z_\sigma+\Psi_\sigma,\quad
                H_\sigma=\partial_tG_\sigma .
\]
For each fixed \(\eta>0\) the moving norm of \(Z_\sigma\), weighted by
\(\exp(-\eta\,\mathrm{dist}(a,t))\) in intrinsic Euclidean distance,
is uniformly bounded for \(u\le N\) by the operator estimates there
and ordinary Gronwall. The initial bound follows from R2243 at fixed
nonzero \(b_0\); the plane forcing stays bounded for \(u\le N\).
The same holds for \(H_\sigma\) and, integrating from the known
root, for \(G_\sigma\), allowing a slightly larger exponent.
These estimates include both radial determinations because a fixed
finite angular strip suffices, even if the transported sign of
\(\sqrt b\) changes. The unweighted scattered fields on this domain
therefore satisfy
\[
                  |S_\sigma(t,b)|\le C_{N,\eta}e^{\eta|t|}
                                                       \quad(|t|>R+1)
\]
for every \(\eta>0\), uniformly over the reachable \(b\).

A sequence of reachable fibers thus has a subsequence converging
on compact subsets of the double cone of this last inequality, in
the unweighted entries, choosing determinations consistently.
The total of either fixed sign cannot limit identically to zero:
on an imaginary half-ray its plane has type \(k/2\), whereas these
uniform bounds have arbitrarily small positive exponent and \(b\)
stays bounded. Hence the number of zeros on the compact first-height
band containing this finite portion is bounded, by local uniform
convergence, the identity theorem and the argument principle on
finitely many small disks. An unbounded sequence would contradict
this subsequence argument. This proves the reachable count claim
without a global valence bound on the projection.

Apply the holomorphic area formula to the radial graph for
\(\epsilon_0<u<N\) with fixed \(\epsilon_0>0\), using the finite area
weight \((|b|\log(1/|b|))^{-2}\) on \(0<|b|<1/4\). Polar coordinates
about \(a_0\) contribute \(u\,du\,dv\). For almost every direction,
up to the terminal time in this band the path has finite length in
this metric by Cauchy–Schwarz. A path with a subsequence \(b\to0\)
cannot have finite length, by the primitive \(\log\log(1/|b|)\).
At any finite terminal time away from the initial inverse chart,
the lift consequently stays in a compact nonzero coordinate region,
with compact normalization over the cluster fiber. A regular inverse
chart at a cluster point continues the line outside the excluded
directions, as in NDS-04. Exhausting the finite lengths proves the
first assertion. In particular later use of an ordinary line does
not assume away finite ends of arbitrary deterministic trajectories.

## 2. A directional estimate on the whole fiber

All constants in this section are uniform in the indicated fan over
the existing graph. Write \(\sigma=-\epsilon\) for the growing sign,
\(p(u)=|P_\sigma(a(u),0)|\). For large \(u\),
\[
 p(y)/p(u)\le C e^{-\lambda(u-y)}\quad (0\le y\le u),
                       \qquad \lambda=kc/2>0 .
\]
The proof of the moving-norm bound (5) of NTD-decay, now with no
noise and on the infinite strip from §1, shows
\[
   \|H_\sigma\|_{a(u),\eta}+\|Z_\sigma\|_{a(u),\eta}=o(p(u))
                                                   \quad(0<\eta<\lambda).
                                                                    \tag{3}
\]
Indeed after a fixed large initial time the rank-one coefficient
is \(O_\eta(\sup_{|a|\ge c u/2}|b|)=o(1)\) along the tail, and the
uniform initial bound from §1 allows ordinary Gronwall with growth
strictly below \(\lambda\). In particular every sufficiently late
anchor is a simple growing zero in the first height at fixed \(b\).

For \(t\) on either determination with
\(c_2u\le |t|\le C_2u\) for fixed positive constants, and intrinsic
distance \(D=\mathrm{dist}(a(u),t)\), the sharper estimate is
\[
 \frac{|G_\sigma(t,b(u))|}{p(u)}
       \le C\left(1+B_u D\,e^{C\sqrt{B_u D}}\right)+e^{-c_3 u},
              \qquad B_u=\sup_{D_{\rm joint},\ |a|\ge c u/4}|b| .    \tag{4}
\]
The constants may depend on the fixed comparability range and angular
window. Here the determination conventions are transported as in
NTD-decay. For proof insert (3) for \(Z(a(y))\) in the exact rank-one
integral and use the bound (3) of NTD-decay for \(K_0\). For \(y\le u/2\)
the kernel costs at most \(C e^{C\sqrt u}\) along a path of length
\(O(u)\). This is absorbed by \(p(y)/p(u)\). The initial profile on
this range of \(t\) is also exponentially negligible relative to
\(p(u)\) by its fixed-\(b_0\) bound. For \(y\ge u/2\) the kernel costs
\[
       C B_u\exp(C\sqrt{B_u(D+u-y)})
\]
and the integral in \(u-y\) is bounded by
\(C B_u\exp(C\sqrt{B_uD})\) after removing \(p(u)\). These estimates
hold throughout a path of length at most \(D+1\) to \(t\), including
a possible inner turn at fixed distance from the hole. The action
of \(W\) on that path costs \(C\exp(C\sqrt{B_u(D+1)})\) by its ordered
Volterra expansion. Its forcing \(\Psi_\sigma\) costs the same times
\(C B_u p(u)\). Integrate \(H\) from the actual anchor. On bounded
distances use the direct segment for a short same-mark path; for
larger distances absorb the harmless unit length into constants.
This proves (4).

For two reachable anchors at a common \(b\) with large times \(u,w\)
the times are comparable by constants independent of the fiber.
Indeed apply (4) from the smaller time if the ratio is bounded.
To see an unbounded ratio is impossible, the same proof with
\(D=O(w+u)\) for \(w\ge u\), now allowing the larger endpoint,
gives the cruder bound
\[
       |G_\sigma(a(w),b)|\le C(1+w)^C e^{C\sqrt w}\,(1+p(u)).
\]
Here the initial profile at fixed \(b_0\) costs \(C e^{C\sqrt w}\)
by R2243, the rank-one integral costs \(C(1+u)^C e^{C\sqrt w}p(u)\)
and the final Volterra operators use \(|b|\le1/4\).
The lower bound at the other root is \(c'\sqrt w e^{\lambda w}\);
this precludes an unbounded ratio. The same argument allows a smaller
time in a fixed initial compact range. Thus no accumulation of dyadic
overlap factors occurs.

With comparable times on a disk of radius \(\kappa u\) and the same
local mark, use the straight segment for \(D=|a(w)-a(u)|\). At the
two roots the logarithm of the ratio of the square-root weights is
\(O(D/u)\). Applying the underlying derivative estimate of (4)
from both anchors and using the exact root values yields
\[
    |\Im(a(w)-a(u))|
             \le C\left(D/u+\sqrt{B D}+\log(1+B D)\right)+o(1),       \tag{5}
\]
where \(B\) is the larger of \(B_u,B_w\). Explicitly, integration from
one anchor gives the modulus ratio at most
\(1+C B D e^{C\sqrt{BD}}+e^{-c'u}\), using
\(|P_\sigma(a,b)|/p(u)\to1\); use also the reversed bound.
For bounded distances the growing normalized total converges to
\(e^{\sigma ikv/2}-1\) in the displacement \(v\), by (3).
Its simple zero at zero excludes distinct roots at distances less
than a fixed positive constant on the same mark. It follows from (5)
that the horizontal distance between two such reachable points is
at least half their distance for sufficiently large times: divide
by \(D\), use the separation and \(B\to0\).

## 3. Counting with the nearest spacing

For each fixed \(b\) and sufficiently late graph portion, all reachable
times lie in a single comparability range as just proved. Cover that
first-height annulus by a bounded number of disks of diameter smaller
than \(\kappa\) times the least time, and use the two determinations
separately on each disk. Within each group, sort the points by real
part. Each nearest distance \(d_v(u)\) is at most twice the distance
to its neighbor in the real projection, using (5); the two end terms
are bounded by \(\kappa u\). Thus
\[
                       \sum_{\text{reachable over }b} d_v(u)/u\le C.  \tag{6}
\]
One may use all distinct projected heights in a group because the
radial graph assigns at most one \(b\) to each \(a\), and the count
on any fixed compact range is finite. The nearest distances used in
(6) include **all** other joint heights in the stated local disk
and can only be smaller than the distances to other reachable points.
These are measurable quantities by local finite analytic clusters,
or by restricting to compact coordinate charts and taking countable
unions. The late simple roots exclude a coincident second branch on
the same mark.

Apply area on the open radial graph to
\((d_v(u)/u)|b'(a)|^2\), multiplied if desired by any nonnegative
weight of \(b\). This is precisely the integral on the left of (1)
in fan coordinates. The image for \(u>T\) lies in the small disk in
(1). Equation (6) proves (1) and its weighted variant at once. In
particular, on almost every infinite ray the unweighted integral
\(E_v\) is finite on the tail, and \(D_v\) is bounded below by a fixed
positive constant, so \(q_v(T)\to0\).

## 4. A forward window free of distinct companions

Fix an infinite ray with the last properties. To prove (2), suppose
along a sequence of large \(T\) there is a companion at time
\(u_0\ge2T\) with separation \(D\) satisfying
\(D=o(T)\) and \(D q_v(T)\to0\). Increase \(D\) to at least 1 for
norm estimates, without changing the physical displacement. Write
\(H=H_\sigma\) for the growing sign and use the moving exponential
norm of exponent \(\nu=\nu_0/D\), \(0<\nu_0<\lambda/4\). The true
equation in the ordinary time of the line is
\[
    \frac{dH(t,b(u))}{du}
      =V(t,b(u))\left(-P_\sigma(a(u),b(u))
                      +\int_{a(u)}^t H(x,b(u))\,dx\right)b'_v(u).
\]
The integration operator has norm \(\le C D\), by intrinsic distance
on the strip. Hence with \(h(u)=\|H\|_{a(u),\nu}/p(u)\), ordinary
Gronwall on \([T,\infty)\) gives
\[
 h(u)\le C h(T)e^{-(\lambda-\nu)(u-T)+CD\int_T^u|b'_v|}
       +C\int_T^u e^{-(\lambda-\nu)(u-y)+CD\int_y^u|b'_v|}
                                             |b'_v(y)|\,dy .          \tag{7}
\]
One may first apply the moving integral inequality before dividing
by \(p(u)\), then use its ratio bound. Since each unit window costs
at most \(q_v(T)\), the second term is \(O(q_v(T))\) and the first is
at most \(C h(T)e^{-\lambda(u-T)/2}\) for all large \(T\).
For this small exponent the initial norm is still bounded by
\(h(T)\le C\exp(CD)\). In detail the same integral as in (4)
with \(|b|\le1/4\) gives, for arbitrary intrinsic distance \(r\),
\[
         |H(t,b(T))|/p(T)\le C(1+r)^C e^{C\sqrt{1+r}} .
\]
The kernel there uses \(r+T-y\) and integrates against
\(e^{-\lambda(T-y)}\); the fixed initial terms have the extra
\(e^{-\lambda T}\) compensating \(e^{C\sqrt{T}}\). The final \(W,\Psi\)
bounds use paths of length arbitrarily close to \(r\).
Taking the \(\nu\)-weighted supremum gives the claimed estimate.

As \(D=o(T)\), (7) now implies \(\sup_{u\ge2T} D h(u)\to0\).
On disks of radius \(3D\) this bounds the variation of \(G\) by
\(o(p(u))\). Thus the actual growing zeros in this disk lie within
\(o(1)\) of displacements in \((4\pi/k)\mathbb Z\), with exactly
one simple zero near each such displacement in the inner \(2D\)
disk by Rouché, as in NTD-scale. The companion at \(u_0\) therefore
lies near a nonzero lattice member. Follow that **fixed** member for
every later \(u\). Its simple zero continues to be a joint zero by
overlapping implicit graphs in \(b\) and the identity theorem, exactly
as in NTD-decay §1. Here it is enough to fix one sufficiently late
\(T,u_0,D\) of the sequence: the small uniform perturbation above
holds forever, and for the now fixed lattice member (3) makes its
displacement converge to that member as \(u\to\infty\).

Such a persistent fixed member contradicts the decaying-mean
argument of NTD-decay §§2–4. To check its hypotheses on this line,
there is no stochastic error; the decaying profiles satisfy
\(\sup |Z_\epsilon|=e^{o(S)}\) on the truncated region of radii
from a fixed large constant to \(C S\), for \(u\le5S\), by the
same moving Gronwall estimate with arbitrarily small positive
exponent and the bounded decaying source. For \(S\le u\le4S\)
the line \(A(u)=a_0+vu\) is a fixed-angle positive distance at scale
\(S\) from the hole. In the normal-family argument take the
rescaled complex variable \(A(u_*+z)=a_0+v(u_*+z)\) and, if needed,
shrink the squares by a fixed factor. The slit propagation and
entire radial nonvanishing proof are unchanged. The mean in its last
step becomes \(\int_0^{d_0} f(x+w/v)\,dw=0\), with the chosen fixed
nonzero real lattice member \(d_0\). The period \(d_0/v\) has nonzero
imaginary part. Translating any point to a bounded horizontal strip
by this period and using the same \(|f(x+iy)|\le e^{\eta|y|}\)
again contradicts \(f(0)=1\). This checks the use of the actual
decaying plane and the true radial marks, independently of how the
initial charge was acquired.

The contradiction proves the first inequality of (2) by the
sequential criterion for a positive lower bound. The second follows
by Cauchy–Schwarz on each unit window with weight \(d_v\).
Neither (1) nor (2) prescribes a finite interval on which a second
physical joint root must be present. A single high lift with no
companion still fits these estimates, and large gaps are not excluded
when the near-future projection variation is too big on the spacing
scale. A mixed incidence changes the type comparison at a fixed
opposite coordinate and both of the exact plane tests, so the
argument does not apply by merely deleting its extra wave.

## 5. A consequence on the inverse square scale

Put \(\beta_T=\sup_{D,\ |a|>cT/2}|b|\). For a fixed \(\xi>0\),
on almost every ray and for all large \(T\),
\[
 D_v(2^j T)\ \ge\ c_2\min\left\{T,
 \left(\beta_T^2\log^{1+\xi}(1/\beta_T)\right)^{-(1-2^{-j})}\right\}
                                                    \quad(j\ge1).    \tag{8}
\]
Indeed the integrable area weight
\((|b|^2\log^{1+\xi}(1/|b|))^{-1}\) in (1) gives on that ray
\(E_v(T)=o(\beta_T^2\log^{1+\xi}(1/\beta_T))\) by the vanishing
tail of its weighted integral and monotonicity at small radii.
Use the same upper bound for every later \(E_v\), and iterate (2).
The initial \(D_v(T)\) is bounded away from zero. The induction
constant can be chosen independent of \(j\): if \(B>1\) denotes
the reciprocal energy bound and \(T\le B^{1-2^{-j}}\), then
\(\sqrt{B T}\ge T\); otherwise the next root is
\(\sqrt{B B^{1-2^{-j}}}=B^{1-2^{-j-1}}\). A small enough fixed
constant survives the factor \(c_1\) and the square root.
In particular, taking \(2^j\) between \(\log(1/\beta_T)\) and twice
that value gives an inverse-square lower bound up to the displayed
logarithm, on the later scale \(2T\log(1/\beta_T)\), capped at \(T\).
This does not convert \(\beta_T\) to a power of \(T\); no such estimate
is available at the unrestricted puncture.
