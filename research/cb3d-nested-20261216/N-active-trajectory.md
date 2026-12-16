# N249. Motion required at a low contact

Use the actual continued joint incidence with one axial puncture in N243. Fix either sign and the order of the projections. Write $q,v\in[n,2n]$ for its level and the opposite level and use the two combined decisions of N243. Start in a compact set of ordinary finite nonzero marked charts with a positive law of bounded mass and bounded integral of $\log^-(|X_0-Y_0|)$. This allows the real starts of N241 and smooth averages in a regular chart about any ordinary arc. The estimates are uniform subject to these bounds on a fixed compact.

Let $E(q,v)$ require a first decision by $X$ through the specified short test, $|Y|\le1$ then, and a subsequent opposing decision by $Y$ on its own clock. Then
\[
        \frac1n\int_n^{2n}\Pr E(q,v)\,dq\le C(1+\log n)n^{-1/4}.      \tag{1}
\]
We use the common tie conventions, ignoring null sets of the levels. This is **probability**, not the unscaled bound needed in N245. Here $K_s$ is the filled compactum of this one short sign. We use $1+\log(1/\ell_{3n})=o(\log n)$, NLR37-grid and the actual joint motion up to the first combined gate at $3n$, then continue individual decisions as in NLD38-chain.

## One increment

Set $B=n^{1/4}$, $h=C_0B$ with $C_0$ sufficiently large, $p=q-h$. Write $\theta_s$ for first hit of $K_s$ by $X$, and suppose $X$ makes the short decision at $q$ while $Y$ has never touched $K_p$. Put
\[
 x=X_{\theta_q},\quad x_*=X_{\theta_p},\quad y=Y_{\theta_q},\quad D=|x-y|.
\]
Require $|y|\le1$, $D\ge e^{-B}$. For any fixed $q<r\le3n$ impose
\[
                     {\rm dist}(x,K_r)\le 2D.                         \tag{2}
\]
Put $w(z)=\max(e^{-B},{\rm dist}(z,K_r))$. The probability of these events together is bounded by
\[
       C e^{-B}+ C\,\mathbf E\int_{\theta_p}^{\theta_q}
                      \mathbf1_{\{|X|\le1/8\}}\frac{dt_X}{w(X)^2}.    \tag{3}
\]
Here $dt_X$ denotes the variance clock in one real coordinate. The right side uses an ordinary completed planar path.

Stop the increment also when $|X-x_*|$ first reaches $\delta w(x_*)$ with fixed small $\delta$. Throughout the stopped interval $w(X)\asymp w(x_*)$, $|X|\le1/8$ since $x_*$ and $w(x_*)$ are uniformly small. The probability of this extra stop is bounded by the integral in (3) times a constant by the conditional squared maximal inequality. Otherwise (2) gives $w(x_*)\le3D$.

On this last physical path, transport both determinations of the signed entry $Z(\xi,b)=\sqrt{\xi-b}\,U_j(\xi,b)$. Except on an event charged to the second term of (3), for every $|b|=3/2$ we have
\[
 |Z(x,b)|\ge 3e^q/4,\qquad
 \left|\int_{\text{any final portion}}
           \mathcal R_\xi(\xi,b;x,y)Z(\xi,b)\,d\xi\right|\le e^q/8.    \tag{4}
\]
The kernel is NLG37-low (5), regular for $|\tau|<1/2$.

For the first assertion move the maximizing test to $b$ on either determination along the circles $|T|=1,3/2,2$ and one radius, allowing extra turns. A maximum occurs on the boundary of the test annulus. At $x_*$ the difference costs at most $2e^p$. Its change is bounded using the integrals on these arcs of the martingales $\int V(X-T)Z(X,T)\,dX$ on the stopped increment, by $Z_{XT}=V Z$. The bounded coefficient, $|Z|\le e^q$ on the tests, Cauchy–Schwarz and the integrated squared maximal bound give the assertion.

For the second expand the regular kernel derivative about $x_*$ on a circle of radius $c w(x_*)$ for small fixed $c\gg\delta$. Its coefficient bounds are $C w(x_*)^{-1}(c w(x_*))^{-l}$ at degree $l$, by $w(x_*)\le3D$ and the regular series. Use the martingales
\[
                  \int ((X-x_*)/(\delta w(x_*)))^l Z(X,b)\,dX .
\]
The expected squared maximal bound after division by $w(x_*)e^q$ is bounded by the integral in (3), also for the $b$-supremum by the analytic disk mean bound on a larger compact subannulus on both turns (integrate the pointwise squared maxima in time over the annulus). Sum the square-root bounds with geometric factors $(\delta/c)^l$ and take differences of stopped values. These integrals agree with continuation of local analytic primitives by Itô's formula in each chart. This can first be done in countably many disks, then for all parameters by continuity and the convergent series. No conditioning on the terminal parameters or a last intersection is used.

## Two legs to the earlier level

In the exterior disk of $K_p$ take the bent legs of NLG37-low (5)–(8), to $x_*$ and to $y$, starting on modulus $3/2$ instead of 2. The same estimates apply since $|y|\le1$ and the first base test is separated from each point of the opposite leg by a fixed positive constant. For the latter fact use the separated bending in the region of fixed physical moduli and the expansion $\Phi(z)=d/z+O(\ell_p)$ there. The bases are $a,b$ respectively. The bound for $Z$ on either leg at the opposite base is $C e^p$ by definition and fixed compact bounds. Take the ordinary radial access for $x_*$ and the interior parameter of $y$.

Outside an event of probability $O(e^{-B})$, both terminal lengths at depths $1-|z|\le e^{-6B}$ are at most $e^{-2B}$, using zero for an empty piece. This is (3) of NLR37-grid for $L_0$ with this new depth, followed by Chebyshev. In particular only the two marginal angular bounds are necessary. For $y$ continue from $\theta_q$ to its own first $p$ exit on the event it has not yet touched this gate, which preserves the bound exactly as in that proof.

Append the last actual path to $x_*$ to reach $x$. It is contained in $|\xi-x|\le6\delta D$. We first specify the bounds for the two earlier legs with **terminal parameters $x,y$** and the regular kernel continuation backwards. Near the end of the $x_*$ leg the kernel is uniformly regular since $|x-x_*|\le3\delta D$. Up to depth $e^{-6B}$ its variation costs $O(e^{-2B}/D)$, also on the other leg by the terminal length estimate. At larger depths on the $x_*$ leg use (7) of NLG37-low. The distance to $x$ has the same lower bound in that argument because $x\in K_p$, and the distance to $y$ is controlled by the opposite bending.

For the $y$ leg use its regular last parameter interval of length $c R(1-R)$, $R=|\Phi^{-1}(y)|$, if longer than the part already treated, exactly as in NLG37-low. Earlier the quarter theorem controls distance to $x$ and parameter separation controls distance to $y$. In all cases the remaining metric lengths are at most $C(B+1+\log(1/\ell_p))\le C' B$, so the absolute kernel values and integrated variations on the earlier legs are bounded by $\exp(C''B)$ by NLG37-low (8).

If the appended path misses the other leg, the two complete legs are disjoint as required by NAP36-kernel. Otherwise use the **last** point $c_1$ of the appended path on that other leg. It is within $6\delta D$ of $x$ and is not $x$, since that leg lies outside $K_p$. Replace the entire path up to $c_1$ on the first side by a close parallel copy of the other leg up to $c_1$, retaining the final portion to $x$. This earlier path still satisfies the required bounds. Indeed $c_1$ occurs before the regular terminal portion near $y$ by its distance $\ge(1-6\delta)D$ from $y$. On the copied part the two terminal distances are therefore controlled by the quarter theorem and parameter separation, now for the leg to $y$ alone. Its metric length has the same bound. The kernel for the first leg starts backwards at $c_1$ on its regular small-ratio branch. For this continuation the other base $b$ must stay separated, so start the copy instead from a point $a'$ on modulus $3/2$ at a fixed small angle to either side of $b$. Join the corresponding side of the original leg at modulus $5/4$ by a short offset curve in the fixed annulus, with the offset decreasing from the fixed angle to zero there. The true copy uses a positive arbitrarily small final offset.

The fixed annulus construction is possible with uniform constants since the exterior expansion with its derivative there makes the starting arc a graph over modulus with bounded slope. The offset and the original leg are separated from the respective opposite base points by fixed distances. The unchanged earlier portion to $c_1$ is in a compact part of the open exterior for each individual path. Thus we can pass to the parallel limit with its $C e^p$ bound, keeping the preceding metric estimates on the limiting leg.

Here are precise conventions for this change of legs. For a polygonal approximation of the appended path make intersections with the other leg transverse, off its endpoints. The other leg is a simple regular analytic arc, including its initial and terminal points, since $y$ is interior. Use the side of the last outgoing segment at the last intersection. Truncate and join the parallel copy to this segment in an arbitrarily small disk there. The rest of the last segment and the remaining path avoid the original leg. Self-intersections of the new first leg cause no change, by the product-parameter argument of NAP36-kernel after avoiding revisits of its own endpoint. There is no need for a uniform mutual distance of the two complete paths. For the actual continuous appended path pass first through polygonal approximations in successive primitive disks avoiding zero. If the approximations require a last intersection, the terminal integral is controlled by (4) even if the times change. Indeed analytic primitive integrals converge uniformly in the subinterval endpoints along uniformly close paths with the same initial determination. This follows by subdividing the compact time interval among finitely many primitive disks. The approximation may be made after fixing $x,y,b$, and the estimates apply to both possible determinations. Along the earlier copy the bounds are uniform in the last crossing position under the restrictions already proved, with the parallel limit taken at each individual approximation. If the first leg has ended at $x_*$ via a finite length boundary access, it is treated by the limiting convention of NLG37-low. All products of disjoint paths admit the actual mark yielding the prescribed terminal joint zero.

The Riemann identity at the joint zero now has the first terminal value and final integral as in (4). All other terms together are bounded by $C e^{p+C'B}$. Choosing $C_0$ sufficiently large gives a contradiction, proving (3).

## Summation

For fixed $r$,
\[
        \mathbf E\int_0^{\theta_r}
                    \mathbf1_{\{|X|\le1/8\}}\frac{dt_X}{w(X)^2}
                                      \le C(1+B).                     \tag{5}
\]
Indeed near the compactum use exterior disk coordinates with the initial parameter of modulus $O(\ell_r)$. For parameter modulus at least $1/2$ and depth $t$ the occupation density is at most $Ct$ in these coordinates before change of clock. Up to depth $e^{-3B}$ use $1/w^2\le e^{2B}$ and the area integral of $|\Phi'|^2$. On larger depths use $w\ge c t|\Phi'|$ and integrate $C/t$. For modulus below $1/2$ and $|X|\le1/8$ use $w\ge c |X|$ and $|\Phi'|\le C |X|/|z|$ by univalence of the inverse physical coordinate in this disk. On the small physical disk separated from the compact starts, the Green kernel of the parameter disk is bounded by $C+\log(1/|z|)$, giving $C(1+\log(1/\ell_r))^2$ by integration over $|z|\ge c\ell_r$. This is $O(B)$ here. For the part of the fixed physical disk not separated from starts one may split at a smaller fixed radius; the remaining Green integral is $O(1+\log(1/\ell_r))$ by the exterior expansion and the locally integrable logarithmic pole. These bounds prove (5).

Remove $D<e^{-B}$ at cost $O((1+\log n)/B)$ by the common stopped logarithm in (1) of NLD38-chain. Requiring $Y$ to win the opposing decision even with the specified sign lowered to $p$ costs at most $h/n$ in (1) by monotonicity on one path at fixed $v$. Divide the $q$ interval into blocks of length at most $R=n^{3/4}$, and take $r$ equal to the right endpoint of each block. Where (2) fails, $x,y$ have a bounded Harnack chain outside the combined sign gate at $r$ since the corresponding distant line is far from $x$. By NLD38-chain (2) at the short decision, the conditional probability of the opposing decision by $Y$ at the lowered threshold is bounded by $C$ times that of the opposing decision by $X$ at the raised threshold. On the latter event $X$ won this sign at $q$ but lost at $r$. Over all blocks the possible $q$ have total length at most $R$ on each extended path at fixed $v$. Thus this costs $C R/n$.

On the rest apply (3) with the block's fixed $r$. Integration in $q$ over a block counts an instant between $\theta_p$ and $\theta_q$ with weight at most $h$ by monotonicity of these first hits. By (5) the total normalized cost is at most
\[
                   C e^{-B}+ C h (1+B)/R .
\]
This proves (1). Only the contact with the specified sign needs to be integrated in this argument. The estimate uses the full mixed equation, and the single physical puncture assumptions on both actual fields. Its short part alone supplies no exclusion of mixed illumination and no decision for N.
