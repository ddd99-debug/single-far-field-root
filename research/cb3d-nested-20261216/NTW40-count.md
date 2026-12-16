# NTW40. All shears at a fixed ordinary fiber and finite energy of the lifted angular returns

Use the band of NTW40-returns, with $\mathcal C$ its fixed cusp and $m>0$ the absolute angular intersection (the argument is local and applies also to a fixed finite list of such intersections). The two weights and physical signs are those in NTW40-unwrapped. We prove a counting estimate which does not sum separately over any shear indices.

## 1. A non-cancelable test

Write $H_w(q,c)$ for the square-root weighted entire pair of the plane plus the physical sine part, and $P,D$ for the weighted complementary and short columns. Use the determination at $b=c-e=0$ for the short column described in NTW40-barrier. On the exterior $q$ annulus,
\[
                \det(D,H_w)(q,e) \not\equiv0.
\]
Indeed each $D_\pm$ there grows at most like $C\exp(C\sqrt{|q|})$. The sign of the square root of $H_w$ is immaterial. If the determinant vanished identically, on the positive-real sector $\Re q>|q|/2$ one would have
\[
      |D_-(q,e)|\le C\exp(-c_0 |q|+C\sqrt{|q|})
\]
by the growing prescribed positive plane and the upper estimate of the negative plane and the two sine terms. If $D_-$ were not identically zero, the circular means of its log modulus would be bounded below by an affine function of $\log |q|$ for sufficiently large radii, by the annular argument principle or Jensen formula. The sector upper bound and the global square-root upper bound violate this lower bound. Thus $D_-\equiv0$, and $D_+\equiv0$ by the same argument with the opposite sign (or the determinant and nonvanishing of the other plane-plus-sine entry). This contradicts NTW40-unwrapped (5). This part fails as stated if a general Herglotz correction is added.

For a bounded $q$-band compact in the ordinary twice-punctured plane choose finitely many test paths from the $q$-band including an exterior point $q_*$ where the determinant just proved is nonzero and a turn on the large $q$ annulus there. Take $|b|$ so small that the cusp and the separation from the moving diagonal hold on this whole compact path system and its small enlargements. Under that turn $H_w$ changes sign while $D$ and $P$ are unchanged, since the common scale sign and weight cancel and the ratio stays in a small disk not encircling zero at fixed $b\ne0$. Thus the continued scalar
\[
            W=\det(D,P+\epsilon H_w/m),\qquad \epsilon\in\{1,-1\},
                                                               \tag{1}
\]
has two values at the same exterior point differing by a quantity bounded below in modulus by a positive constant uniformly in small $b$. Moreover adding any shear multiple to $P$ in (1) does not change the scalar. This gives a fixed lower test for all the shears, even though the physical scalar $W$ can be very small on individual charts.

## 2. Counting, for all angular labels of the fixed intersection

Use $p=\log x$ as in NTW40-returns and the compact band there, excluding $x=1$. At each actual normalized point above the band choose the local actual pair
\[
                      F=H_w+\text{weighted cosine combination}.
\]
Include in its test system a rectangle of $p$ values with several turn margins, all the charts and paths required for (1), compact paths from the band to those charts, and their small enlargements. One may do this using a fixed finite collection of lifted systems, based at finitely many local sections in the band. All segments have bounded length in those fixed charts; initial portions to all points tested must be included. For example use a full $p$-rectangle over the band through four turns on each side, extended radially by fixed margins, then finite chains of disks on tubes starting from fixed points of this rectangle, using straight paths from the moving anchor inside the rectangle. The profiles on the chains can be viewed as separate functions on the disks agreeing on the indicated overlaps. Use also the charts near $q_*$ on both sides of the turn. Write
\[
               \mu=\log(3+\|U\|),\qquad U=F_p\ \text{or }F_q
\]
on the respective charts, with the maximum sup norm on this finite family. All local coordinates have bounded nonzero transition factors on slightly enlarged compacta. The two signs of the weight make no difference. This is the actual profile of this one label transported over its fixed system, not a choice that minimizes over shears. Integration from its true zero bounds $\|F\|\le C\exp\mu$ on the system (path enlargements can be included in the original norm). The same bound holds for both determinations of (1) on that system, by taking the determinant with $D$ and changing the known term by at most $2H_w/m$. All $D,H_w$ tests cost bounded constants there.

For fixed $b$ small and nonzero, let $N(b)$ count **all** normalized points of this intersection in the given band over that $b$, including their local multiplicities for the projection to $b$. Then at any one of the points,
\[
                          N(b)\le C\mu.                              \tag{2}
\]
Indeed for each local band chart and either sign the test (1) on its continuation system is nontrivial by the two values at $q_*$. From the lower bound there, the upper bound just proved, and finitely many overlapping disk chains, three circles yield a log maximum at least $-C\mu$ on a small disk inside each counting chart for both signs. Explicitly one can propagate a lower bound of this form across disks of radii $r,2r,4r$ with centers a distance $\le r$ apart by reversing three circles, at each step multiplying the loss by two and adding $C\mu$. A finite refinement covers the fixed compact paths. Jensen at a maximizing point in the small disk with the counting portion strictly inside the larger disk then gives $C\mu$ zeros with orders in that portion. This also applies when the actual point used to bound the profiles lies in another band chart: changing the comparison path changes the short multiple but not (1), besides a possible change of $\epsilon$ and of orientation.

Each curve germ to be counted is contained in one of the local (1) divisors, since its actual coefficients include a complementary coefficient of modulus $m$ throughout a sufficiently small chart. Local factorization shows that its normalization multiplicity for projection to $b$ costs at least this many zeros in the scalar restriction to the fiber. Distinct local branches cost additively. We are using the normalization of the projected curve, not a free covering with arbitrarily repeated copies of the same analytic germ. This proves (2).

## 3. A summable estimate on every typical nonperiodic return

On one turn reset the turn index of the fixed test system at $x=r$ as in NTW40-returns. One can take the same fixed system throughout every open turn. The derivative along each such turn satisfies
\[
                         |d\mu|\le C |db| .                           \tag{3}
\]
Indeed $\partial_c F_q=V F$ on the fixed tubes, with only the extra fixed factor $q'(p)$ in the $p$ charts. The norm bound follows by the same primitive from the current actual zero. Integration and the reverse inequality apply to the sup norm without selecting a maximizing coordinate. At a turn reset the two norms $\|U\|$ differ by at most a fixed additive constant. The weighted scalar columns pick up only a fixed short multiple, the entire part changes at most by sign and the same continuation change holds on the fixed compact paths. Equivalently, compare the chart just before the reset with the chart after pulling the fixed test system back by one full turn. The derivative of $D$ and the entire derivatives on all these compact paths are uniformly bounded. Hence the jump of $\mu$ is at most $C\exp(-\mu)$ for either of its limiting values, increasing $C$ for small norms.

The area formula gives
\[
       \int_{\{0<|b|<\rho\}\cap\text{band in }\mathcal C}
               \frac{|db|^2}{\mu |b|^2\log^2(1/|b|)}
             \ \le\ C\int_{0<|b|<\rho}
                    \frac{dA(b)}{|b|^2\log^2(1/|b|)}<\infty .       \tag{4}
\]
Here $|db|^2$ means pullback of Euclidean area; along turn sections take either measurable convention for $\mu$. Formula (2) applies at each one of the fiber points, so their reciprocal weights sum to at most $C$. This use of (2) is uniform over **all** returns in the band, not just a single inverse graph or a fixed number of turns. In the $p$ chart the pullback is $|db/dp|^2\,d\Re p\,d\Im p$. Thus for almost every $r$, on both tails of every infinite orbit of NTW40-returns the integral of $|db/d\theta|^2/\mu$ is finite, with the stronger factor in (4) available too. In fact summing integrals over the whole portions in the small disk over all those disjoint orbits is allowed. This uses the full-measure regular circle description there. The fixed rays used for resets have area zero.

On either nonperiodic tail write $t\ge0$ for the elapsed absolute angle from one chosen return, and use the auxiliary floor
\[
                     f(t)=\sqrt{\max(\mu(t),\log(3+t))}.
\]
Inside each turn $|f'|^2\le C|db/dt|^2/\mu+C(3+t)^{-2}$ by (3). At the resets the floor ensures an absolute jump at most $C/(3+t)$ by the jump estimate (if one side exceeds the floor use that side). Consequently with $f_j=f(2\pi j)$ for the chosen orientation and $j\ge0$,
\[
       \sum_{j\ge0}|f_{j+1}-f_j|^2<\infty,\qquad
       \sum_{j\ge1}\frac{\sup_{2\pi j\le t\le2\pi(j+1)}\mu(t)}
                            {j^2}<\infty.                            \tag{5}
\]
For the second assertion apply the elementary discrete Hardy inequality to the successive absolute increments (or to the total variations on the individual turns, whose squares also sum). For clarity, for nonnegative $a_j$ and $A_n=\sum_{j\le n}a_j$, summing $A_n^2/[n(n+1)]$ by parts up to a finite endpoint bounds it by $2\sum a_n A_n/n$. Since $n(n+1)\le2 n^2$, Cauchy–Schwarz yields $\sum(A_n/n)^2\le16\sum a_n^2$ on the same finite range, then in the limit. Include the initial value as a first increment.

In particular a persistent cost $\mu_j\gtrsim j/\log j$ on a tail is impossible, improving mere sublinear log-size. This is a cost on actual transported profiles on fixed ordinary test sets. It is not a bound on the maximum of the singular analytic trace over a complete opposite circle. Finite energy on the returns alone still allows unbounded shear and costs of order $\sqrt j$. No independent verification or verdict on general N follows from this conditional argument.
