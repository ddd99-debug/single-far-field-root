# NDT44-04. Superpolynomial reciprocal velocities are necessary, on both sides, on every surviving nonlattice transition

In the actual alternative of N299, assume the subpower-height conclusion of N321 and the two comparison arguments of NCY43-17 and NCY43-19. Take a finite directed chain with low disk positions $x=x_1,\ldots,x_m=y$, physical limits $a_\infty,c_\infty$ of its endpoints and genuine physical poles $A,C$ over the two ends. Put $g(C)=-\log|\phi(C)|$. We claim that on the event
\[
                   c_\infty-a_\infty\notin(\pi i/(2k))\mathbb Z
\]
one necessarily has, a.s.,
\[
    \limsup\frac{\log^+|dy/dx|}{g(C)}=\infty,\qquad
    \limsup\frac{\log^+|dx/dy|}{g(C)}=\infty .                       \tag{1}
\]
Both are terminal path limits of the actual germ differentials. No angular derivatives are assumed. In particular it suffices to control *one* of the two velocities by any finite power of the physical pole along the path, even if arbitrarily large powers are required on different paths. One may replace $g(C)$ by the other high log height since their ratio tends to one.

## 1. A one-sided estimate is automatically two-sided

For any nonconstant projected slots the velocity ratio $r=dy/dx$ is meromorphic on the normalized list. Zeros and poles are avoided on compact portions of the tilted motions. For the following argument keep all lifts until they leave their ordinary chart region, with countable restarts. If $\log^+|r|\le K g(C)$ holds eventually on part of the event, work on the open subdomain $|r|<e^{(K+1)g(C)}$, deleting zeros and poles of $r$ and using the exterior $C$ segment. The positive harmonic function
\[
                          (K+1)g(C)-\log|r|
\]
divided by $g(C)$ is a nonnegative local martingale under the pole transform. Thus on paths remaining there to the end the quotient has a finite limit a.s., by nonnegative supermartingale convergence (equivalently by localization and the maximal and upcrossing inequalities). Indeed the pole law on compact prefixes is the Doob transform with density $g(C)$; any earlier cut can be imposed first. The common event is dominated by this law by N297. Countably many choices of integer $K$ and ordinary restarts suffice. The identical argument applies to $1/r$. Hence failure of either conclusion in (1) implies
\[
                         |\log |r||\le K' g(C)                       \tag{2}
\]
eventually with finite path-dependent $K'$. In particular a meromorphic ratio with no very large poles along the trajectory cannot just decay arbitrarily fast along it. No removal of its poles elsewhere on the surface was used.

## 2. Clocks convert (2) into a depth estimate at all times

Let $B_i=\log(1/t(x_i))$, $b_i$ its running maximum with floor one as in NCY43-18. Under the input law conditioned at an initial angle $\xi$, start at the first attainment of $B_1=j$, integer $j$. On the common event the remaining **disk** clock and total disk drift variation are eventually at most $e^{-2j}j^K$ and $e^{-j}j^K$ respectively, for some deterministic $K$ after localization. These are the disk version of the Cayley estimates of NCY43-03 and NCY43-14: in late dyadic bands the negative log depth is the band index times $\log 2/2$ up to $O(\log j)$, and the conformal derivative of the inverse Cayley map there is at most the inverse band time times a polynomial in the index. Its square integrates to the stated clock estimate by the geometric tail. The disk drift bound follows from $|\nabla\log P_\xi|\le C/t(x)$ in the original disk clock and the same band summation. These estimates are under the single-angle input transform, not under a changed drift in the output. Disintegrate by the initial angle as in N297. Projections and finite diagrams are actual lifts of that conditioned motion up to earlier cuts, which do not matter on the selected final tail.

At that start write $t_0=t(y)$ and $n_0=g(C)$. While $y$ stays within $c_0t_0$ of its starting position for a sufficiently small fixed $c_0$, the positive harmonic sum of all active output heights over $y$ gives
\[
                             g(C)\le K_0(1+n_0) .
\]
Indeed the other active outputs there have low terminal limits by NCY43-17 so the sum at the center is $\le n_0+O(1)$ for all sufficiently late starts. Harnack on the disk gives the claim for every possible continuation of the final high slot. The coefficient $K_0$ is fixed. The disk is wholly contained in the active collar for late starts.

Under (2), until that exit the modulus of $dy/dx$ is bounded by $e^{K_1(1+n_0)}$. For a rigorous clock use, stop also at the first violation of this bound with $K_1$ enlarged, any earlier chart loss and the input clock and drift cutoffs above. By the conformal differential $dy=r\,dx$, integrating with respect to the single-angle input motion gives, almost surely eventually,
\[
     \sup |y-y_{\rm start}|\le e^{-j+K_1(1+n_0)} j^{K_2}             \tag{3}
\]
up to these stops. The predictable level $n_0$ is already known at the start. Divide by $e^{K_1(1+n_0)}$ and use the drift bound and the stopped martingale square estimate with $K_2>K+3$; the exceptional probabilities are summable in $j$. On the event where (2) holds with the chosen bounds the other stops are eventually unnecessary. The $y$ projection tends to a circle point, so it must leave the disk of radius $c_0t_0$ by the end. Consequently (3) implies
\[
              j-B_m({\rm start})\le K_1(1+n_0)+O(\log j).
\]
At any intervening time use the preceding integer passage of the input depth and the monotonicity of both running depths. Up to tagged real width $W$ one has $g(C)\le(1+o(1))\log W$ for the **whole** prefix by NCY43-08 and the strip estimate (the width may be taken in $A$). Thus, writing $b=b_1$, $n=\log W$,
\[
                        b-b_m\le K_3 n+O(\log(2+b)).                 \tag{4}
\]
There is no assumption that the current physical pole never returns close to the origin compared with its earlier radius. The local harmonic height bound, not a future global maximum of $C$, was needed in (3).

## 3. Transfer to all the retained angular lifts

In the finite trace argument NCY43-19 the selected path might have siblings with the same limiting low angles and possibly different high outputs. It is enough that (4) holds on **one** of the paths in this group. To see this, compare the final $y,y'$ of any two such paths on the event of the specified angular equality. Use the common diagram law restricted to these equal angles. It is dominated by the Poisson mixture at each final slot by N297. Disintegrating by their common terminal angle $\eta$ thus gives a common part dominated by $P_\eta(y)$ and $P_\eta(y')$ on the lifted diagram. This use of a shared terminal angle does not disintegrate further by the initial angle or make an atom assumption on its conditional law. Hence the ratio $P_\eta(y)/P_\eta(y')$ has a finite positive limit by N295 §3. As in NCY43-20 the two instantaneous negative log depths differ by $O(\log(2+b))$ since the forward expansion bounds them by $b$, and so do their running maxima. All siblings therefore satisfy (4), as do all intermediate low slots by expansion.

## 4. The width argument with the loss (4)

The estimate $b/n\to\infty$ follows from N321, as in NCY43-20. Then the right side of (4) is $o(b)$. In the coarse cutoff estimates of NCY43-19 this suffices: all the other depths at $b=K n$ have the needed large linear lower bound for $K$ large (one can choose $K$ larger than the coefficient in (4)). In fact the cutoff is at a much smaller previous log width by $b/n\to\infty$, so the loss is $o(K n)$. The width version of NCY43-18 now gives $b/W\to0$ on a nonlattice event. In the fixed-parameter estimates for bounded depth-ratio steps the loss is absorbed in any fixed small fraction of $b$ as in NCY43-22 §2. Thus the first exponent conclusion $\log b\sim n$ of NCY43-13 follows by NCY43-19 §6. At that point (4) is $O(\log(2+b))$, so the quantitative argument in NCY43-19 applies unchanged. This rules out a nonlattice event under (2) and proves (1).

One direct consequence is failure of normal inverse disks on such an event. At arbitrarily late points there can be no inverse $x(y)$ into the disk on a disk of radius $t(y)|C|^{-K}$ for any chosen fixed $K$: Schwarz's lemma there would give $|dx/dy|\le C_0|C|^K t(x)/t(y)\le C_0|C|^K$. The quantifier is that points failing this radius bound must occur arbitrarily late for each $K$. The forward low map need not be single-valued globally either. For a single edge with a genuine finite ordinary mark, NDT44-01 gave such inverse disks with $K=0$ by an actual state pivot; the tilted pole case is the outstanding difference.