# NRG45-2. A barrier for both genuine planes on complex high trajectories

This extends the high test in N331 and the unbounded-value test in N329 §1 to complex positions, without requiring a real opposite ray. Use $a=a_*+vr$, $|v|=1$, $r\downarrow0$, a bounded actual weighted cosine anchor along the ray, and the two pure-wave remainders of N323 and N331. No root selection in the opposite coordinate is needed to form these exterior profiles. For the barrier it suffices that, at tested actual large roots,
\[
              r\le \exp(-c\sqrt{|t|})                                \tag{1}
\]
for some fixed $c>0$. In the limiting ordinary profiles one can set $r=0$, testing any points on which both profile entries are bounded by a fixed constant.

For each fixed high determination there are arbitrarily large positive heights and arbitrarily large negative heights across which **no continuous path of such marked large root positions can pass**. In particular an unbounded connected marked trajectory of those positions starting in an ordinary compact region is impossible. The two determinations may use different sequences of heights. Section 4 derives (1) for the actual finite active collar in every degree, along any cleared straight access with a persistent compact member. No assumption on the sign or reality of the individual opposite positions is needed.

## 1. Two scales of the exterior growth

Work separately near the upper and lower imaginary directions, writing $y=\tau\Im t$, $\tau=\pm1$. As in N331, uniform growth $\exp(C+C\sqrt{|t|})$ for each scattered remainder holds on the double exterior, using bounded low path length and anchor, the two ordered integral series and the compact-source sine bound. On each mark an actual zero therefore satisfies
\[
                    |\Re t|\le C_1\sqrt{|t|}.
\]
The same statement holds on the bounded-value set of the limiting profiles. Thus all possibly unbounded positions at the chosen end lie in $|\Re t|\le C_2\sqrt y$ for large $y$.

On a fixed sheet for a sign $\sigma=\pm1$, the weighted true entry is the sum of
\[
      s\sqrt{t-a}\exp(\sigma h(t+a)),\qquad H_\sigma(a,t),
                 \qquad h=k/2>0 ,
\]
where $s$ is the mark. For a fixed exterior $t_0$ define
\[
          H_\sigma^*(t)=\lim_{r\downarrow0}
                  \big(H_\sigma(a,t)-H_\sigma(a,t_0)\big).
\]
This limit exists on compact tests by the mixed equation and the bounded anchor, and has the same double-exterior growth; the difference in the anchor term is uniformly bounded. One may use fixed connecting paths to $t_0$ and continue the sheets; the bounded cosine term on compact tests follows by the derivative estimate with the bounded anchor as forcing. The weighted plane solves the very same mixed equation, so the remainder does too. The estimates here are uniform over the finitely many actual sheets or marks required. On a fixed turn near the end, changing the half-sum sign can change the scattered remainder. Keep a separate $H_\sigma^*$ for each such choice.

For any one of these finitely many functions put
\[
 T_H=\lim_{\eta\downarrow0}\ \limsup_{\substack{y\to\infty\\|\Re t|\le\eta y}}
                     \frac{\log |H^*(t)|}{\sqrt y}.
\]
It is bounded above, and $-\infty$ is allowed. Fix $\epsilon>0$. In the full parabolic strip (and on the direct horizontal paths to it from the imaginary ray), for sufficiently large $y$ one has
\[
 |H^*(t)|\le \exp((\max(T_H,0)+\epsilon)\sqrt y).
\]
The same bound up to a fixed constant holds for the maximum along a path from the fixed large imaginary height to $i\tau y$, then horizontally to $t$. If desired prepend the fixed initial path to $t_0$. Its length is $O(y)$. Integrating the mixed equation on its product with the low segment of length $r$, as in N331, gives
\[
 |H(a,t)-H^*(t)|
       \le C+C r y\exp((\max(T_H,0)+\epsilon)\sqrt y),               \tag{2}
\]
provided $r y$ is sufficiently small. Indeed the full rectangular supremum is bounded by the compact anchor bound and the maximum of $H^*$ along this path plus $C r y$ times that supremum. Each particular rectangle is bounded before absorption by compact test convergence. This is a sign-by-sign estimate. It need not have a common large exponential type for both entries.

## 2. Good horizontal slabs at nearly full directional growth

Here are two facts about any one holomorphic $H^*$ of the preceding exterior growth. Identically zero entries can be omitted from derivative tests.

* In every fixed interval of large heights $[Y-\eta Y,Y+\eta Y]$, $0<\eta<1/8$, except for a set of length $o(Y)$, the logarithmic derivative of each of the finitely many nonzero functions is $o(1)$ uniformly on
\[
                |\tau\Im t-y|\le2,\qquad |\Re t|\le 2C_2\sqrt Y+2.
                                                                    \tag{3}
\]
The $o(1)$ can be chosen independent of $y$ there.
* If $T_H>0$, for any prescribed $\epsilon>0$ there is a sequence $Y\to\infty$ and an $\eta>0$ sufficiently small so that a positive fraction of the heights in that interval satisfy
\[
               \log |H^*(i\tau y)|\ge (T_H-\epsilon)\sqrt y.         \tag{4}
\]
In particular (3) can hold simultaneously for those heights. We explain below how to handle different functions with different favorable sequences.

For the first fact use the following elementary local estimates in a disk of radius proportional to $Y$ about $i\tau Y$. Work if needed in the double coordinate $z=\sqrt t$ on the exterior. The number of zeros in such a disk is $O(\sqrt Y)$: the circular log mean in $z$ is convex in $\log|z|$, with a fixed affine lower bound and upper bound $O(1+|z|)$. The slope increment counts zeros by the argument principle, giving the claim as in N329. We also need a harmonic gradient bound in the disk. The following construction gives it with no assumption that the given function is large on the imaginary ray.

In the coordinate $z$, on a circular annulus of radii comparable to $\sqrt Y$, the integral mean of $|\log |H^*||$ on each circle is $O(\sqrt Y+\log Y)$ by the same upper and affine lower bounds. Thus after scaling $t=Y\zeta$ the area integral of $|\log |H^*(Y\zeta)||$ over the disk $|\zeta-i\tau|<1/2$ is $O(\sqrt Y)$ by the change of variables on a fixed turn. Subtract the sum of the logarithms $\log|\zeta-\zeta_j|$ for the zeros in that disk, counted with multiplicity and with $\zeta_j=t_j/Y$. The result is harmonic on the disk with $L^1$ norm $O(\sqrt Y)$ since each logarithm has bounded area norm. The harmonic function and its gradient are $O(\sqrt Y)$ on the concentric disk of radius $1/3$. Transforming back gives
\[
          |(H^*)'/H^*|\le C/\sqrt Y+\sum_j |t-t_j|^{-1}.
\]
Discard heights within 4 of each $\tau\Im t_j$, costing $O(\sqrt Y)$ in length. On the other heights the integral of the bound for the sum, uniformly over (3), is $O(\sqrt Y\log Y)$ by integration of $2/|y-\tau\Im t_j|$. This gives the first assertion, for example using an exceptional threshold $Y^{-1/4}$. The finitely many turns use the same estimate.

For the second fact use points $t_Y/Y=\zeta_Y\to i\tau$, with $Y=\tau\Im t_Y$ and $\log|H^*(t_Y)|/\sqrt Y\to T_H$. They exist by the definition of the directional upper type. In the preceding decomposition divide all logarithms and the harmonic part by $\sqrt Y$. The harmonic part is uniformly bounded and Lipschitz on the inner disk. The zero measures have mass $O(1)$ there and on the full disk. The normalized logarithmic sum at $\zeta_Y$ is bounded below. For fixed small $\eta$, the mass of zeros with $|\zeta_j-i\tau|\le\sqrt\eta$ is therefore $O(1/|\log\eta|)$ for large $Y$, using $|\zeta_Y-i\tau|\le\eta$ and the upper bounds for all the other logarithms. The vertical segment average of $\log|\zeta-\zeta_j|$ over $\zeta=i\tau(1+u)$, $|u|\le\eta$, is at least its value at $\zeta_Y$ minus a universal constant: for zeros within $2\eta$ use the lower bound $\log\eta-O(1)$ by integrating the one-dimensional logarithm, and for the rest compare distances. For zeros at distance $>\sqrt\eta$ the loss is only $O(\sqrt\eta)$. Thus the normalized vertical mean is at least
\[
                   T_H-O(1/|\log\eta|+\sqrt\eta)-o_Y(1).
\]
All values have a uniform upper bound. Fix $\eta$ sufficiently small in terms of $\epsilon$ before taking $Y$ large. The last estimate gives a positive fraction above the level in (4), including the small change from $\sqrt Y$ to $\sqrt y$. This proves the second fact.

## 3. A connected high continuation cannot cross

First fix the determination along a proposed high continuation. In the high parabolic strip the two-turn charts can be chosen consistently because the strip is simply connected and avoids both the low point and the excluded set. If this determination has a positive $T_H$ for at least one entry, select (4) for that entry and (3) for both. Choose $0<\epsilon<\min(T_H/5,c/8)$ in (2) and (4). At the selected heights, on the entire slab (3) within the parabolic region, the chosen $H^*$ has modulus at least
\[
                     \exp((T_H-2\epsilon)\sqrt y)
\]
by the logarithmic derivative estimate, since the horizontal length is $O(\sqrt y)$. The error in (2) is $o(|H^*|)$ there under (1). At a root, or at a bounded-value point in the limiting version, the weighted plane is therefore $-H^*(t)(1+o(1))$ uniformly on the slab.

If neither entry has positive type, take $\epsilon<c/4$. The error in (2) is now $O(1)$ throughout the high region. Choose any arbitrarily large heights with (3). At a root $t_1$ exactly at such a height choose the growing sign, so the weighted plane has modulus at least $c_1\sqrt y$. This entry's $H^*$ cannot be identically zero, and (3) ensures that at every other root $t_2$ within a fixed small distance of $t_1$ the same entry still has modulus comparable to $\sqrt y$ or larger. Equivalently the plane at $t_2$ keeps this lower bound up to a fixed factor because $\Re(t_2-t_1)$ is bounded. Thus again the relative plane comparison holds for that sign.

In both cases choose a fixed $d>0$ smaller than $1$ and $\pi/(2h)$. For roots on a connected crossing starting at $t_1$ and first reaching $|t_2-t_1|=d$, the same determination applies. The quotient of the two comparisons at these roots gives
\[
              \exp(\sigma h(t_2-t_1))=1+o(1).
\]
Indeed the low points are $o(1)$ apart, the quotient of the square roots tends to one on this chart, and the quotient of the two $H^*$ values tends to one by integrating the small logarithmic derivative on the segment. This is impossible on the circle of radius $d$. The argument permits a different $r$ for each root and does not require a monotone height parametrization.

If the continuation is one of several marked germs, work with continuous lifts through the normalized curve. The mark on each single excursion at high positions is constant in the high turn charts. A family of excursions starting at a fixed large threshold and reaching unbounded heights would yield a subsequence with the same chosen turn and end, so the preceding barriers for that turn suffice. One must not choose a common favorable sequence (4) for two unrelated remainders. The same reasoning allows a fixed finite collection of bounded initial heights in place of the fixed threshold.

## 4. Actual application without degree two or real motion

Suppose there is a proper finite active correspondence of degree $d_0$ on the collar, and a **cleared** straight access. Assume some member in a fixed ordinary compact is present at each sufficiently late point. As in N327 §1, symmetric monic coefficient bounds in the disk coordinate, Cauchy on relative disks provided by clearance and continuity of roots give a uniformly bounded anchor throughout a small sector. One compact root still occurs in an enlarged compact on those disks, and the mixed derivative estimate transports the anchor from the ray. Hence the uniform parabolic strip estimate of §1 holds on that sector.

We claim that every large position on the ray satisfies
\[
                 \sqrt{|t|}\lesssim 1+|\log r|.
\]
Here is a proof allowing simultaneous high roots and collisions. In the uniformizing opposite disk coordinate near zero the physical position is meromorphic with a simple pole at zero. Near each high center choose a small coordinate radius separating a cluster near zero from all other positions, with that radius and the size of the separating gap bounded below uniformly. For example choose $d_0+1$ fixed disjoint narrow annuli very close to zero; some annulus contains no root, and a sufficiently high center has the selected root below all these annuli. Root continuity with the uniform monic coefficient bounds preserves a smaller gap in a disk of radius $c_0 r$ about the low center. On that disk the inside cluster is a proper subcorrespondence and all its positions have large modulus. Each lies in one of the disjoint upper and lower parabolic regions. Split by the sign $\tau$ within this cluster. No actual position equals the pole at an ordinary collar point.

The quantities $\sqrt{-i\tau t}$ have uniformly bounded imaginary part there and positive real part. The cluster is a finite holomorphic correspondence into a fixed horizontal strip, taking multiplicities. On a concentric half disk, the displacement of each continuous lift from its starting value at the center is bounded by a constant depending only on the strip and $d_0$. Indeed map the strip conformally to the unit disk. For a value $b$ at a point of the half disk take the product over the cluster of disk automorphisms carrying $b$ to zero, evaluated at the varying images. This symmetric holomorphic product is bounded by one and vanishes at that point. By Schwarz's lemma its value at the center has modulus at most $1/2$. Thus one center value is within pseudohyperbolic distance $2^{-1/d_0}$ of $b$. In the strip this bounds ordinary distance by a fixed constant, since its hyperbolic density is bounded below. The union of the $d_0$ resulting fixed-radius disks around center values has connected components of bounded diameter. A continuous lift from the center stays in one such component on a radial segment of the half disk. This proves the displacement bound including at ramification.

Travel down the ray on a grid of ratios close enough to one for those half disks. A lift starting at a bounded position has uniformly bounded endpoint on a sufficiently short relative step by the same disk-coordinate root continuity **if the root starts outside the fixed high threshold**: choose the step so its displacement in the uniformizing coordinate is smaller than half the distance of the bounded region from zero. For lifts above the high threshold the preceding strip estimate gives bounded increase of $\sqrt{|t|}$ on a step. A finite grid segment has continuous lift labels by local normalization and compact properness. Summing the step bounds, including a final partial step, proves the claim uniformly for every ray position. This is (1) for large $|t|$ with some $c>0$.

Apply §3 to high excursions of these continuous labels. There are no unbounded opposite positions along this final ray. This extends N331 to any finite degree and any cleared straight access under the persistent compact-member condition. The proof does not give a high bound from bounded ray data alone when neither (1) nor control in neighboring low disks is available. It uses the sublinear scattered growth and both prescribed pure planes; their role is not reproduced by an arbitrary smooth mixed incidence.
