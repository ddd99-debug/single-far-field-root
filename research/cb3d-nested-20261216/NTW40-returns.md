# NTW40. Actual infinite rotation orbits over an ordinary annulus

Keep NTW40-barrier and write $\mathcal C=\mathcal C_2$ there. Choose a component $V$ as in NPH-1,2 inside this cusp with a projection annulus containing $x=1$. Shrink to a positive-width closed circular band
\[
   0<r_1\le |x|\le r_2<1,\qquad q=x^{-1}(x),\qquad x(q)=(q-u)/(q-v)
\]
in this annulus. The notation $x^{-1}$ denotes the Möbius inverse, not a sheet of the curve. Choose the band so its image in $q$ avoids all zeros of $D(q,e)$ as a vector. This is possible by discreteness, starting on a compact radial subinterval strictly short of $1$. It is bounded away from both foci. Choose the first component of NTW40-barrier with a different fixed intersection at the same cusp type, and use the image of this band as $K_0$.

Then for almost every radius $r$ in the interior the following hold.

* On $V$, over $x=r e^{i\theta}$ every inverse point can be followed through every finite number of positive or negative turns. Inverse points over $x=r$ form an infinite set and continuation through $2\pi$ permutes it.
* Only finitely many points in this set are on periodic orbits. Every infinite orbit is indexed in both directions by the turns $j\in\mathbb Z$, with $c_j\to e$ as $j\to+\infty$ and $j\to-\infty$. The full corresponding continuous paths, not just the sections, approach $e$ on both tails.
* On either tail the logarithm of $b=c-e$ has a single determination on its projected slit domain. Relative to the logarithm **on this very domain**, the transported angular shear on the section at $x=r$ changes by $\pm 2 m_2$ at each turn (normalizing the complementary coefficient to one gives $\pm2$). On the same tail the log-size of the weighted product profiles on compact test charts in the band is $o(|j|)$. This last estimate concerns log of a norm, not the norm itself.

The orbit is not obtained by assuming a global straight inverse or that a generic path avoids an unknown natural boundary.

## 1. Complete finite turns for a full measure set of radii

Choose a regular local inverse on a closed subinterval of the section $x=r>0$; shrink that subinterval for margins. Consider its continuation for $0\le\theta\le2\pi N$ where $N$ is fixed. Negative turns are identical. Use the open set in $(\log r,\theta)$ where regular continuation has succeeded along the initial segment. It is a holomorphic graph in $p=\log r+i\theta$ there, since inverse disks along each compact successful segment work for nearby radii as well. The sector has finitely many turns. We can avoid all radii carrying a critical value of the projection $x$ by omitting a countable set. We prove a uniform finite bound, depending on $N$ and the initial chart, for the number of points of this graph over each opposite value $c$.

If $|c-e|\ge\rho>0$ for fixed small $\rho$, this follows from the local finite normalization and compactness. Indeed $x$ lies in the ordinary compact band, the other focus cannot be approached inside this cusp, and infinity is excluded by N152. No projection to $c$ is constant on a nonempty open piece. Each normalized point in a fiber can contribute at most $N+1$ times under the chosen parametrization.

For the remaining values consider the last excursion in $|b|<\rho$ up to the point being estimated. At its start the entire angular frame with its true mark has bounded norm on any prescribed finite enlargement of the lifted $q$ band. If it starts on the chosen initial segment this is compactness of that segment; otherwise it is compactness on the circle $|b|=\rho$ and NMQ-3. Choose $\rho$ small enough that on an enlarged radial band the ratio in NMQ-1 remains in the cusp for all $0<|b|\le\rho$. The finitely many enlarged turns used below do not affect this condition. Thus all charts are off the moving diagonal.

Let $q(p)=x^{-1}(e^p)$. On a slightly enlarged bounded rectangle with margins for the whole segment and **two additional complete turns**, use
\[
 F(p,c)=\sqrt{q(p)-c}\,[H+\text{actual cosine combination}](q(p),c),
                 \qquad U=F_p,
\]
where $H$ now denotes the full two-entry entire plane plus sine part. Both weight signs may be used consistently. At the moving point $p_c$ one has $F(p_c,c)=0$ for this actual transported combination. The collision and weight formulas give
\[
     dU=\mathcal L(p_c,c)U\,dc,\qquad
 \mathcal L(p_c,c)U(p)=q'(p)
       \left(\frac{k^2}4+\frac1{4(q(p)-c)^2}\right)
                         \int_{p_c}^{p}U(P)\,dP .                    \tag{1}
\]
Here $p_c$ means the parameter of the current root along the path; the equation for $dU$ is evaluated at fixed test $p$. On bounded holomorphic profiles on the rectangle, $\mathcal L$ and its derivative in $p_c$ are bounded uniformly, since the straight primitive has bounded length and the moving anchor remains a positive distance from the edges. The coefficient extends to all $|b|\le\rho$ even though the solution need not.

For fixed $p_c$ let $W(p_c,c)$ solve $W_c=\mathcal L(p_c,c)W$, $W(p_c,e)=I$. Its ordered power series gives uniform bounds for $W,W^{-1},W_{p_c}$, the latter of order $O(|b|)$, on this finite rectangle. With $Z=W^{-1}U$ on the path, exact differentiation gives
\[
                        dZ=-W^{-1}W_{p_c} Z\,dp_c .
\]
The current path length in the $p_c$ coordinate is bounded by $2\pi N$. This proves a uniform bound on $U$ and hence on $F$ from its moving zero and the primitive, independent of the length and winding of the $b$ motion. This is the same cancellation as in NDS-03, now using a compact test rectangle and the homogeneous whole-root equation, including its incident term.

At fixed $b$ there can be only boundedly many continuations of the weighted profiles from this family on the rectangle. In fact their signs and the absolute complementary coefficient $m_2$ are fixed up to finitely many choices. For each of these choices the remaining coefficient differs by a lattice multiple of the regular short column. At a single fixed $p$ this column has norm bounded below by the choice of band and small $\rho$. The just proved uniform value bound thus permits only a bounded number of distinct such profiles at that $b$, even if their individual integer labels are far from the original reference label.

For any one profile from the family the number of its joint zeros in the smaller compact rectangle of test parameters is bounded uniformly. Otherwise take a compactly convergent subsequence on the enlarged rectangle, with $c$ tending to a limit in the small closed disk. Unbounded numbers of zeros force the limiting pair to be identically zero by the identity theorem and the local argument principle for any nonzero scalar component. But two further turns $p\mapsto p+4\pi i$ restore the weighted entire term and all signs and add a nonzero multiple of $D(q(p),c)$ to the weighted pair. Concretely the ratio makes two turns or their inverses in the cusp; the complementary coefficient has absolute value $m_2$ and the increment after the two turns has absolute factor $4m_2$. The short column does not vanish as a vector at the chosen test point. This contradicts the limit zero. In the reachable graph a given $p$ has only one $c$. Together with the finite profile bound this proves the required multiplicity bound over $c$. The argument did not replace the true pair by an arbitrary pair of holomorphic functions.

Use now the area formula on that graph, with the integrable area weight
\[
          \frac{\mathbf1_{\{0<|c-e|<\rho\}}}
               {|c-e|^2\log^2(1/|c-e|)}.
\]
The integral of this weight times $|dc/dp|^2$ is finite by the multiplicity bound. For almost every radius the lift therefore has finite length, up to the possible stopping angle in this finite range, in the metric given by the square root of this weight. A subsequence $c\to e$ is impossible by the primitive $\log\log(1/|c-e|)$. All other escape is excluded by the compact ranges above and NPH-1, so a regular inverse disk at a cluster point continues any proposed premature terminal angle. This is the finite-length mechanism of NTL-ray-area §1 with the marked changes just proved.

Use countably many starting charts covering all regular inverse points of the section (local disks and restrictions compact in their inverses), then all $N$ and both orientations. The countable exceptional set of critical radii has already been deleted. We obtain complete finite turns from every such point over almost every $r$. Reversal and local uniqueness give a permutation. Infinite cardinality for those radii follows from NPH-2, since a polar subset of a radial interval has length zero.

## 2. Compact cycles versus genuine infinite returns

Use the projected curve from NTW40-barrier §4. Inside a fixed sufficiently small $b$ disk there is a continuous barrier from its boundary to $0$ meeting no projection of any point under consideration in the band. For example choose the tail after the last crossing of the boundary of a smaller disk. Every closed loop in this disk avoiding the barrier and zero has winding zero about zero, by the constancy of its winding number on the connected barrier joining the puncture to the outer boundary. Thus $b$ has a holomorphic logarithm on each component of the slit disk. Here and below the sign or slope of the barrier has not been prescribed.

Along every closed normalized loop contained in this part of the band the winding of $y=x(c)$ is zero, since the second focus is outside the disk and $y$ has a simple zero or pole at the first focus. The global $\ell=\log(x/y)$ of NMQ-4 gives winding zero for $x$ as well. Consequently a periodic inverse of the circle cannot be entirely inside the small disk. The complement of a smaller $b$ disk in the closed band is compact on the relevant normalization. At fixed regular radius the preimage of the $x$ circle is a one-manifold and only finitely many of its connected components meet this compact set, by an inverse-chart cover of the compact intersection in which each local circle segment is connected. The use of a full subannulus compactly contained in the original $x$ annulus ensures no escape through its boundary. Each periodic component has finite degree, so there are only finitely many periodic points of the permutation.

Each remaining component through a point of the section is a line, parametrized bijectively by the continuously increasing argument of $x$ over $\mathbb R$, since every finite turn continues in both directions and there are no repetitions. Its tails leave every compact part of the normalization within the band. For example a compact part meets only finitely many section points, and on an inverse disk meeting the circle curve the argument interval is bounded on the one connected circle segment there; a nonperiodic orbit cannot traverse the same such segment twice. A finite cover handles a compact set. It follows that $c\to e$ at both ends of the entire line. In particular the infinite multiplicity assertion at a fixed angular intersection includes actual repeated section returns along one orbit.

On either tail use the logarithm of $b$ in its slit component. It fixes a single analytic comparison frame in the $c$ coordinate for the section $x=r$. Relative to that frame consecutive turns add $\pm2$ to the normalized short coefficient, since the winding contributed by $x$ to the ratio is one and the variation of $x(c)$ is already included in the slit frame. The absolute shear increment before normalization is $2m_2$, up to the common sign. The two ends may use different slit components. No assertion is made that the ordinary bounded-sector coefficient stays bounded: the slit itself can turn.

## 3. Subexponential profile cost on the returns

Take the finite rectangle argument of §1 on consecutive full turns of one nonperiodic orbit, using the same rectangle reset after each turn. We give the detail needed to avoid multiplying an uncontrolled fixed operator norm at each reset. At return $j$ retain the whole profile $U_j$ on the same fixed compact inner rectangle about the section, with two extra turns in either direction as needed. On further turns the initial profile is obtained by the exact two-turn formula of §1 (and, for a single turn, the possible sign of the weighted entire term). For either sign the derivative profile after shifting one turn at the **same** $c$ differs from that at the original parameters by a quantity of norm $O(1)$, independent of the current shear. Indeed the weighted short column is unchanged, the weighted complement gains one short multiple with coefficient of absolute value $2m_2$, and the weighted entire term changes at most by a sign. To see there is no common sign on the weighted columns, use the appropriate scale $M$ or $L$ as in NTW40-barrier §1. These rules and their derivatives hold uniformly on bounded rectangles as $c\to e$.

For a step between returns $j$ and $j+1$, enlarge the initial rectangle by a fixed one-turn margin. Its starting sup norm is at most the original sup norm plus $C$ by the preceding shift rule. One can choose the original height of the rectangle to exceed a whole period, so all new portions are translates of its parts. Put $\rho_j=\max|c-e|$ on the step. In (1) the propagator and its inverse have norm at most $\exp(C\rho_j)$ and $W_{p_c}=O(\rho_j)$, so the bound on the next reset rectangle is
\[
                 \|U_{j+1}\|_\infty\le
                       e^{C'\rho_j}(\|U_j\|_\infty+C').
\]
All constants are for fixed rectangles and the fixed orbit component. The same holds on reverse turns. Since $\rho_j\to0$ on both tails, summation gives $\log(2+\|U_j\|_\infty)=o(|j|)$. Integration from the actual current zero gives the same estimate in every step for the values on the compact test rectangle. A bound on the operator over a long rectangle growing with $j$ was not used.

These orbit and growth conclusions concern complex continuations from a real wall; they are not real deformations of the shell. They do not yet force a controlled common projected high pair.
