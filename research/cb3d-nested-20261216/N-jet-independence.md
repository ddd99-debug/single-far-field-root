# N159. Algebraic independence of an opposite trace and its projective derivative

Work with a disk inner body, $a=\rho+iz$, $t=-\rho+iz$. Use the pure problem with $k>0$. Fix an ordinary interior first-coordinate chart. At any one branch of NCY-18-1 with finitely many profile terms and a fixed cycle avoiding that chart, let $Z=(Z_+,Z_-)$ be the **weighted full** two-entry field as a function of the exterior variable $t$. In particular the entire pair $H$ occurs exactly once, multiplied by the chosen signed $\sqrt{a-t}$. For every $a$ in the chart outside a countable set,
\[
               Z_+(t),\quad Z_-(t),\quad
                      Z_-'(t)/Z_+'(t)                                  \tag{1}
\]
are algebraically independent over the constants. The same conclusion applies on any connected continuation of such an exterior trace. For polynomial relations of each fixed bounded degree the exception is locally discrete.

## The two different growth orders

Write $\kappa=k/2$ and $Z_\pm=p_\pm+f_\pm$, where
\[
                p_\pm=\sqrt{a-t}\exp(\pm\kappa(a+t)).
\]
Both $f$ entries are analytic over the full exterior of a sufficiently large circle on the double turn, with
$\log^+ |f_\pm|=O(1+\sqrt{|t|})$. Here and below derivatives are with respect to the projection $t$. On this exterior $p_+p_-=a-t$. The sine contribution to $f$ is $\sqrt{a-t}$ times the compact-source entire sine layer, with the stated bound since the squared ranges are $O(1+|t|)$. The remaining weighted terms are single-valued at the exterior end. For clarity, the original exterior cosine on one large $t$ circuit reverses sign, as every source root does when the first point is initially exterior. The weight cancels that sign. The identity continues in the first variable along the defining inward paths of the whole profiles. On any fixed compact set of such paths and charts the same growth bound follows by rectangular propagation. Start horizontally with a physical exterior first point and vertically with $t=T$ well outside all the compact paths. The initial exterior first point has the compact-source bound on the large $t$ end. The radial and bounded-turn $t$ paths have length $O(1+|t|)$ and stay separated from the first paths. For the weighted equation $Z_{at}=(k^2+(a-t)^{-2})Z/4$ the Volterra bound on the product is a constant times
$\sum_{n\ge0}(C(1+|t|))^n/(n!)^2$, bounded by $\exp(C'\sqrt{1+|t|})$. Use finitely many charts for the cycle paths in NCY-18-1. Taking the contour sum with its bounded Cauchy denominator preserves the estimate and sign. Cauchy estimates give the same growth bound for the differentiated entries. This reasoning applies to any actual profile plus additions with these same single-valued and growth properties.

On the two turns $f_-$ differs by twice the weighted entire minus sine term. This term is nonpolynomial before weighting for generic $a$. Indeed the underlying entire sine function $S(a,t)$ is nonzero. If the unweighted sine were zero identically, its angular integral representation would give zero angular Fourier density by uniqueness of Fourier transform for finite measures. Axial invariance lets one pass from the signed meridian to the full real space. That density, up to constants and reversal/conjugation, is the actual scattered far field of the obstacle, which cannot vanish by Rellich and the nonzero incident wall value. No slice on an open first chart can have a uniform finite polynomial degree in $t$: in the upper coefficient of
\[
             S_{at}+(S_t-S_a)/(2(a-t))=k^2 S/4
\]
after multiplication by $a-t$, the right side has one higher degree. More explicitly for the present $a,t$, $\partial_\rho=\partial_a-\partial_t$, $\partial_z=i(\partial_a+\partial_t)$, so the displayed equation follows by direct substitution.

To avoid a genericity issue, a slice in $t$ being polynomial could a priori occur at a countable union of discrete exceptional sets. In fact the bound on any polynomial slice is not needed. For any fixed degree take a nonidentically zero higher Taylor coefficient to see the exceptional set for that degree is locally discrete. A nonpolynomial slice makes $f_-$ essential at infinity in the double-turn variable. If it were meromorphic there, the difference of the two turns divided by $2\sqrt{a-t}$ would be an entire function meromorphic at infinity.

## An autonomous equation is impossible

A holomorphic $f$ on a double exterior with an essential singularity at infinity and $\log^+|f|=O(1+\sqrt{|t|})$ cannot obey any nonzero polynomial identity $P(f,f')=0$. Otherwise take an irreducible relation with positive degree in $f'$. By the great Picard theorem there is a value attained at arbitrarily large $t$ outside the finite exceptions for leading coefficient and discriminant. At infinitely many such points the derivative has the very same value, so the germs in $t$ are translates by local implicit inversion and uniqueness of the autonomous ordinary differential equation. We can take two points $t_1,t_2$ in a common narrow sector with $|t_2|>2|t_1|$ on the same turn. The line $t_1+u(t_2-t_1)$, $u\ge0$, remains on this chart away from the excluded disk, choosing the sector with opening less than $\pi/4$. The equality of the translated germs continues along this line. Thus the chosen value has at least $cR$ preimages up to radius $R$ for all large $R$. On the other hand annular Jensen applied to $f$ minus that value in the coordinate $\sqrt t$ gives $O(\sqrt R+\log R)$ such preimages outside a fixed circle. Indeed the circular log mean is convex in log radius with jumps of slope given by zero counts, has a fixed affine lower bound there and is bounded above by $C(1+\sqrt R)$ at doubled lifted radius. This is a contradiction.

## The formal growing exponential

The germ $p_+$ is transcendental over the field generated by $t,f_\pm,f'_\pm$ and the algebraic weight. In a putative polynomial identity, clear denominators so every coefficient has the preceding growth bound. The leading nonzero coefficient would be exponentially small, $\le\exp(-cR)$, throughout a disk of radius $R/8$ about $R$ on the positive ray, for every sufficiently large $R$, by division by the highest power. This is impossible for a nonzero coefficient. For example propagate the logarithmic bound on scaled annuli by the two-constants inequality on finitely many disks around the double turn to obtain a negative bound $-c'R$ on the entire lifted circle, since all upper errors are $O(\sqrt R)$. Equivalently use subharmonic comparison with the probability of hitting the indicated disk before leaving a slightly enlarged annulus, uniformly positive on the circle by scaling. The resulting circular log mean violates its affine lower bound.

Consequently one may replace $p_+$ by an indeterminate $r$ and $p_-$ by $(a-t)/r$ in any alleged polynomial relation of (1), including in the derivative formulas $p_\pm'=(\pm\kappa-1/(2(a-t)))p_\pm$. As $r\to\infty$ the three variables
\[
                    Z_+,\quad Z_-,\quad Z_+Z_-'/Z_+'
\]
have leading terms $r,\ f_-,\ f_-'/(\kappa-1/(2(a-t)))$. Thus the last two leading coefficients would be algebraically dependent. They cannot be: in the autonomous argument use instead the independent variable with differential $(\kappa-1/(2(a-t)))\,dt$, as detailed next. Multiplication of the third variable by the first is birational where the first is nonzero.

## The logarithmic correction in the independent variable

On each narrow sector at infinity take $u=\kappa t+\tfrac12\log(a-t)$. Its inverse is single-valued on a slightly narrower sector at large radius and $t=u/\kappa+O(\log|u|)$. To see this solve $t=(u-\frac12\log(a-t))/\kappa$ on a closed disk of radius $C\log|u|$ about $u/\kappa$ by contraction on the chosen determination. The domain may use any bounded sector strictly inside the chosen chart, with the inverse agreeing with the original points on a smaller sector. In the Picard argument choose two widely separated points on such a smaller sector with the same regular value and the same $df/du$ from among the finitely many roots. This is possible after a finite angular partition on the two turns. Their $u$ values lie on an outward directed ray segment as before, whose positive prolongation remains in the inverse chart by choosing the angular margins first and the radial ratio large. Continued repetition gives $cR$ distinct preimages at $|t|\le R$, exactly the same contradiction. This proves (1) when $f_-$ is essential.

## Fixed degrees of dependence

For each fixed degree consider the finitely many monomials of (1), with the same denominator power cleared. At a good point some finite list of Taylor coefficients in the opposite chart gives a minor of full column rank, since a vector space of possible constant relations is finite dimensional. The holomorphic minor stays nonzero except at a locally discrete set on that first chart. Thus the exception for a fixed degree of a relation is locally discrete, without any uniform degree claim for arbitrary algebraic dependence.

This uses the full single plane and its opposite conjugate together with growth and the change of sign of the actual sine layer. An uncontrolled entire addition need not satisfy either the small-order bound or the argument with the indeterminate. The conclusion on a trace does not by itself identify singular inputs or exclude the real shell.