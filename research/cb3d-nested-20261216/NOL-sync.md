
# NOL. What a common reverse motion pays, and what can break it

Research note on the axial Green case of strict nesting. This works with the actual first inward axial surface $Y$ of NMX-1 and the genuine physical cycle markings of NMX-2, not an identification of equal periods. Write $o$ for its unique physical infinity, $Y'=Y\setminus\{o\}$, $\pi$ for its coordinate projection, $g$ for its finite minimal Green function normalized by $\log|a|+O(1)$, and $K$ for the signed closed inner disk. Only the physical entrances are attached over the wall itself. Use the actual two-entry pair, $a=r+iz$, $c=-r+iz$, and the entire half-sum $H$ as in NMX. The two odd labels on a marked root are $x,y$ over $a,c$.

## NOL-1. Additional true inner flux available in the first inward budget

Here is a precise version of a useful surplus over the $4\pi$ outer charge. Choose a large regular level circle about $o$. On it use flux measure $|d^cg|$, equivalently $|\nabla g|\,ds$, and follow the descending flow of $g$. Define $\alpha$ as the flux of directions that enter the open first inward material somewhere along their trajectories. Only trajectories actually entering an open inward chart are counted. Then
\[
               0<\alpha\le 2\pi,\qquad
          \sup_{\nu}\nu(S)\ \ge\ 4\pi+2\alpha .                          \tag{1}
\]
The supremum is over the finite regular physical subarc measures allowed in N125. No claim is made identifying $\alpha$ with the exit probability of a Brownian motion started on the same circle.

Indeed the level circle has mass $2\pi$ by the logarithmic normalization. Each descending line entering the open interior has a first true physical wall crossing since the exterior has a single sheet up to a genuine analytic entrance. The exceptional trajectories passing through critical points or tangent to a regular analytic arc have flux zero. In a critical chart this follows from the finitely many critical rays. On an analytic arc the normal derivative vanishes at isolated points or identically; in the latter case each regular piece is itself on a flow line. A countable atlas covers these alternatives. Thus the first crossings are transverse except for a null set and the flux through them is precisely $\alpha$ by conservation in the regular strips. NMX-4 proves the existence of an open such family: ascend from regular interior points, use the compactly supported Dirichlet approximation of the truncated Green function to exclude loss at a high end, and run the trajectories reaching the pole backwards. Hence $\alpha>0$. The first crossings are the accessible inner germs in NMX-4 and for $m=\min(g(x),g(y))$ contribute $2\alpha$ in addition to the $4\pi$ from the outer first crossings. Regular subarc restrictions exhaust the two measures. This proves (1).

For comparison, on a finite exhaustion with a smooth genuine entrance and no other exits from the physical exterior except the cut boundaries, $\alpha$ is a **first crossing** flux, not necessarily the net flux of all entrances. Return and reentry along the same flow line can contribute additional crossings. Thus a putative price of two for some terminal subset requires a proof comparing that subset's harmonic flux with $\alpha$; (1) by itself supplies no classification or discount.

## NOL-2. Reverse occupation with one arbitrary finite price and two explicit correction terms

Take the compact regular real source measure $\nu$ of N125, $v$ its minimal potential with $-\Delta v=\nu$, and $\lambda$ the full homology price of NMX-3. Thus
\[
                0\le v\le\lambda\le m=\min(g(x),g(y)).
\]
For the middle comparison pick the accessible compact pieces used in NMX-4. There $\lambda=m$ on a full chart, so their tie charge belongs also to $-\Delta\lambda$. This justifies the potential comparison on exhaustions. The process $\lambda$ along a marked Brownian motion is a nonnegative supermartingale. One may work with stopped charts on the finite exhaustions, or use the increasing approximation of NMX-6 for bounded ordered stopping times on compact chart chains.

Let $z_1,\ldots,z_N$ be **distinct** regular marked root points with the same $a$ and the same projected opposite root germ $c=C(a)$. For the assertion about singular death below assume also that their full solution germs are proportional by nonzero constant multipliers. Do not assume equality of the odd lifts or the homology. Run their inverse elements on one common planar Brownian future, as in N125. Let $D$ be the first death time of any of these lifts. Let $\tau$ be the first actual hit of a designated support by any surviving lift. The times are in the common projection clock. If a surviving chart is itself at the support at a shorter lift's death, assign the tie to the death event.

For any choice of initial index $i$ one has
\[
\begin{split}
     \sum_j v(z_j)\ \le\ \lambda(z_i)
      &+\mathbb E\big[{\bf1}_{\tau<D}\big(m(\tau)-\lambda_i(\tau)\big)\big]\\
      &+\mathbb E\big[{\bf1}_{D\le\tau}\!
                       \sum_{j:\,D_j>D}v(z_j(D))\big].                 \tag{2}
\end{split}
\]
Terms at an infinite stop with no remaining life are zero. Here $m(\tau)$ is common to all surviving histories, because the two points of a charged physical pair have unique lifts on $Y$. An analogous estimate uses any common harmonic $g(x_*)$ from a label selected at the start and costs no height discrepancy at a physical hit if that label still survives there. In this latter version one must also stop at the death of the selected label, whether or not any marked history dies at that time.

To prove (2), use the conformal projected clock and the local-time representation of N125. Before $\tau\wedge D$ there is no source contribution. At $\tau<D$ both odd lifts agree for all histories, so their conditional combined remaining potential is at most $m(\tau)$ by the reverse argument of N125, using the common tie clock up to the last surviving lifetime. At $D\le\tau$ the dead histories have no future contribution, leaving exactly the displayed conditional sum over survivors. The common noise after the stop has the ordinary Brownian conditional law; there is no assumption of independence among histories. Continuity of the local times gives no extra mass at the stop. Up to $\tau\wedge D$ the chosen price is a supermartingale, so localization and Fatou give $\mathbb E[{\bf1}_{\tau<D}\lambda_i(\tau)]\le\lambda(z_i)$. These estimates yield (2). To use a selected label, replace the chosen price up to its own lifetime by its nonnegative local martingale $g(x_*)$. If it is still present at a physical hit, uniqueness of the lift over that coordinate gives $m(\tau)\le g(x_*(\tau))$. If it dies first, retain the entire conditional sum over surviving histories.

There is a concrete restriction on the final term of (2) for proportional histories. If a shorter path dies while another is still in its regular continuation space, the dying **full solution germ** has a through-extension on a product neighborhood of the limiting projected pair. Indeed the surviving path supplies such a chart and proportionality continues along their common projected germs by uniqueness. The projection difference $a-c$ does not converge to zero on this event, almost surely by the finite clocks of NMX-6 and point polarity. In particular a simple genuinely nonextendible Abel terminal of NMX-7 cannot give that shorter death. To see this directly freeze the opposite coordinate in the arriving chart, subtract the holomorphic remainder, and solve the scalar-kernel Volterra equation of NMX-7 for the Abel half-integral. A through-extension would extend the half-integral and by Abel inversion the singular axial input itself. This contradicts the terminal premise. The statement applies to nonzero even as well as odd coefficients in the local Abel segment.

The two correction terms have different meanings. The last involves a shorter label loss despite survival of its projected solution; the first involves the possible low price of a **non-designated** history over a physical charge. NMX-8 shows that field equality does not in general force $\lambda_i=m$ there. One cannot use the designated history as an anticipative choice of $i$. When all the odd $x$ lifts already agree, use the common harmonic $g(x)$ until the physical hit or last death rather than (2). This recovers N125 with neither term. For an even label, (2) alone has not proved that same estimate.


## NOL-3. A genuine obstruction to loss at a nonphysical return

Here is a local result about the last term of (2). An actual first inward sheet can disappear on returning to the planar wall. Its disappearance need not be a singularity of its axial germ. The result below excludes an asynchronous return in the simplest genuine multiple-cover situation, even for an **even** winding loss. It uses the actual complex axis and the whole pair of solution germs.

Let $s_*\in\partial K$ be the location of an analytic entrance. Take a small disk $D$ there, with physical chart $P$ over $D$. Write $D_-=D\cap K^\circ$, $D_+=D\cap E$. Assume the participating nonphysical collar charts are disjoint projected copies $U_j$ of $D_-$, stopping at the wall, with the corresponding true continued axial traces $q_j$. Denote by $q_0$ the trace in $P$. A sufficient version of the collar hypothesis is that all nonphysical lifts over $D_-$ are such copies. It suffices that the contour histories in question use only finitely many such copies on a smaller disk and can be transported there by their inverses until the return. We impose no through-extension on the $q_j$ in $U_j$.

Consider two marked root histories with the same projected root germ and proportional **full two-entry solution germs** on the shared portion. Assume $a$ approaches $s_*$ eventually from $D_-$ and $c$ has a limit strictly in $E$. Suppose one history survives at the projected limiting pair and the other loses its marked continuation there. Then there are integers $n_j$, finitely many nonzero, with
\[
                \sum_{j>0} n_j(q_j-q_0)=0
                    \quad\hbox{as vector germs in }D_- ,              \tag{3}
\]
and at least one $n_j\ne0$. If the odd $a$ lift of the dying history is in $U_i$, then $n_i$ is odd, and all the other $n_j$, $j>0$, are even. If its odd lift is physical then all those integers are even. In particular:

* A single participating nonphysical collar cannot give such a death. This needs no hypothesis excluding a scalar multiple between two different axial elements.
* More generally independence over $\mathbb Q$ of the listed differences excludes the asynchronous loss. This is a conditional statement; no such independence is assumed for an arbitrary physical geometry.

In the assertion about death, the usual null events of planar point polarity at isolated projection critical values are suppressed if one works with regular inverse elements. Equivalently use the maximal marked continuation and the normalization also at its projection critical points.

### Fixed local charts and continuation of the second coordinate

First shrink the disk. In the surviving germ the actual marked class is carried on a compact set over $a=s_*$ and $c=c_*$. Outside the physical chart its compact support can be kept away from the preimage of a sufficiently small disk about $s_*$: the only point of $Y$ over $s_*$ is physical. Near $s_*$ that class uses no nonphysical collar piece. For the other history, start at a late point with $a\in D_-$ and $c$ in a small exterior chart about $c_*$. Within a smaller collar the moving $a$ lifts are transported by identical planar isotopies in the participating $U_j$ and the physical chart. The $c$ lift is unique in the exterior. The homology comparison on these local product charts uses compact cycles, so it is the actual continuation, not a selection of a new axial determination. Under the sufficient full collar hypothesis one can implement the isotopy for any compact segment of the $a$ path by planar motions supported in $D_-$ and lift on all copies. Compact representatives over a strictly smaller disk meet just finitely many relevant copies: otherwise a convergent subsequence on that compact support would contradict the local chart property, including separation from all nonphysical copies at a physical entrance.

With $a$ kept on the inward side, move $c$ from its open exterior chart along a fixed path in $E$ to a point just on the exterior side of the smaller disk. There is no coordinate collision. This motion is supported on the physical exterior, where there is a single $c$ lift, and it can be made while leaving the inward side unchanged. In making the comparison it suffices to work along one chosen path with the prescribed germs and use subsequent small simply connected one-sided charts. Thus both solutions continue, with the same proportionality for their product germs, on the two opposite sides of the local disk. In particular when $c$ is then kept strictly on the exterior side, the surviving solution is analytic in $a$ through $s_*$. This can also be obtained by transporting the compact surviving representative at $a=s_*$ along the chosen exterior path. No continuation of an arbitrary hidden $c$ sheet across its own frontier has been made.

### Counting across the local disk

Use the double covers of NMX-1 with $w^2=(a-s)(s-c)$. With both projected parameters close to the center there is a canonical labeling on the preimage of the outside of the disk: choose
\[
              w_+(s)=i(s-s_*)\left(1-\frac{a-s_*}{s-s_*}\right)^{1/2}
                                \left(1-\frac{c-s_*}{s-s_*}\right)^{1/2}
\]
using the branches near one, and $w_-=-w_+$. Restrict a compact cycle transverse to the cutoff circle, avoiding the endpoints of its inward arc. In each chart let $n_j$ count the passages from a $+$ endpoint on the circle to a $-$ endpoint, minus the reverse passages. This signed number is determined by the boundary of the restricted chain, so the definition is independent of decomposing a chain into paths. The outside chains stay on fixed signs. Consequently, for a closed cycle,
\[
                               n_0+\sum_{j>0} n_j=0.                    \tag{4}
\]
Under small parameter changes use the same circle and endpoint signs. Counts in these chart comparisons are fixed. For the surviving history all nonphysical counts are zero, and so is $n_0$.

The parity follows directly from the mod-two transfer of NMX-2. In a nonphysical chart there is just the $a$ branch point. Its branched double cover of the half-disk is a disk. The two lifts of the circular arc form the two boundary pieces used to count transfers. A transferred relative arc from the branch point to that circular arc contributes one passage modulo two. A transferred arc without branch endpoint contributes zero, since it has two lifts. One can check on any mod-two relative representative: a compact bounding two-chain cannot change the parity, by slicing it on the two lifted circular arcs and counting the boundary of the compact slice modulo two. This gives exactly the odd-label statement. The use of the *same* exterior signs in (4) will be essential.

### The weighted local integral

The contribution in each $U_j$ to the period is, up to terms analytic in both parameters near the indicated meeting, a common constant times
\[
              n_j \int_{s_0}^{a} q_j(s)
                    \frac{\cos(k\sqrt{(a-s)(s-c)})}
                         {\sqrt{(a-s)(s-c)}}\,ds                       \tag{5}
\]
with the same interior start $s_0$ and the same square root continued from the outside $+$ side. The factor two from the round trip is included in the common constant. Indeed any two connections of the lifted boundary pieces with the same endpoint data and same transfer number differ up to fixed boundary connectors by a closed cycle in the covered disk, which is null. One may move the endpoints along fixed arcs away from the limiting point, pairing opposite contributions and using a single radial inward stem for the remaining signed transfers. These connector terms and the exterior contour terms are holomorphic in the endpoint parameters. A smaller inward neighborhood can be taken star-shaped relative to such a start, with straight terminal segments entirely on the inward side. This follows by choosing the start on the inward normal and using the small Lipschitz slope of the wall in its tangent graph coordinates.

The same comparison works in $P$ with one addition: the disk has two branch points, so its cover is an annulus. After the same endpoint pairing, it can leave a multiple of its core cycle. This is represented by one lift of a circle surrounding both branch points and its period is holomorphic through their meeting, since the circle can be fixed away from the meeting. Thus (5) also gives the nonregular term for $P$ with $q_0,n_0$, using **the same** $a$-stem as in the other charts. The same-sheet connectors can use the outside circle with its canonical branches. Interior connectors to $s_0$ are chosen away from the small meeting disk. This also proves that the surviving solution in this comparison has no logarithmic term.

In particular all nonregular pieces together give (5) with the single input
\[
                          Q(s)=n_0q_0(s)+\sum_{j>0} n_j q_j(s).
\]
The left side of the period formula has a through-extension at $a=s_*$ for each fixed exterior $c$ sufficiently near but distinct from $s_*$ by proportionality to the survivor. The entire half-sum contributes only a regular term. With one such $c$ fixed, shrink the active disk and shorten the inward stem if necessary. The earlier part of the stem is regular there. The calculation of NMX-7 (with $b=-c$) shows that the Abel half-integral of $Q$ satisfies a linear Volterra equation with analytic kernel and right-hand side through $s_*$. In more detail, weighting by $\sqrt{a-c}$ gives the kernel $(a-s)^{-1/2}(1+O(a-s))$ with an analytic series and the beta-coefficient conversion of NMX-7. Restart in the inward chart and solve by its convergent Volterra series across the limit. A second Abel half-integration and differentiation therefore extend $Q$ through $s_*$. This is an extension of the **sum**, not an inference of separate extensions on each sheet.

### The logarithm now vanishes

Fix $s_1$ on a sufficiently small open arc of the true wall near $s_*$ and let $e$ be the complex unit outward normal there. Approach with $a=s_1-\epsilon e$ and $c=s_1+\epsilon e$. On the final radial stem $s=s_1-\rho e$, $\epsilon<\rho<r_0$, the square root is $-ie\sqrt{\rho^2-\epsilon^2}$ up to the common choice of sign. Thus the coefficient of $\log(1/\epsilon)$ in the integral is a fixed nonzero multiple of $Q(s_1)$. Explicitly, replacing $Q(s)$ by $Q(s_1)$ and the cosine by one leaves a bounded integral, by the bounds $O(\rho)$ and $O(\rho^2)$ on the errors and integration against $d\rho/\sqrt{\rho^2-\epsilon^2}$. The constant part has integral $\operatorname{arcosh}(r_0/\epsilon)$. The rest of the contour is kept away from the meeting and is regular, as are the entire term and the surviving solution. Hence $Q(s_1)=0$. Moving $s_1$ along that open arc and using analytic uniqueness gives $Q=0$ on the common inward chart. By (4) this is (3). The shared sign is why a relation of two terms forces equality, not just proportionality, of the two axial elements.

Finally, if all nonphysical $n_j$ vanish, the dying **homology class itself** can be represented off the disappearing collar pieces near $s_*$. In each covered half-disk replace the local chains by same-sheet connectors on the outer arcs, with no residual closed class since it is a disk. The replacements work on a fixed smaller neighborhood and allow continuation through $s_*$ with the original $c$ in its exterior chart, reversing the auxiliary $c$ path if necessary. The surviving physical chart remains available, and no other projected point is lost in that neighborhood by the assumed collar description. A compact period representative now persists up to the limiting pair. The local normalization argument of NMX-5 contradicts death. Thus some $n_j\ne0$. In the single nonphysical case (3) would give $q_1=q_0$ on the same common disk, contrary to the analytic-element identification in $Y$.

This proves the stated local restriction. It does not price a history that merely *drops a chosen even lift* while the period itself continues. For example its current transfer coefficient can already be zero. Nor does the argument move an arbitrary second-coordinate determination from the inward region to $E$ without a proof of continuation.


## NOL-4. Monodromy of a genuine source on the transported physical cycle

Here is a countertest of the proposed closure of (2) by uniqueness of the price on the actual configuration-path orbit. It uses the precise incident plane and a genuine compact outgoing source. It does **not** have two Dirichlet walls.

Take any prescribed $k>0$. In the axial coordinates add to $e^{ikz}$ the true outgoing line potential with constant density on the axis segment $1\le h\le2$. Absorb the harmless real factor $4\pi$ in its density, so the potential is
\[
       s(r,z)=\int_1^2\frac{\exp(ik\sqrt{r^2+(z-h)^2})}
                               {\sqrt{r^2+(z-h)^2}}\,dh .
\]
Use both entries of the total. Use an auxiliary round signed disk $K$ of radius $4$, with exterior $E$. This is a disk for the continuation experiment, not a hard wall. The source is compact in its interior; the actual field solves the three-dimensional Helmholtz equation off the segment, regularly at every other real axis point, with the Sommerfeld condition for $s$. The unweighted cosine part on the upper axial end is the same in both entries. With $\xi=-is$ for the axial parameter $s$ it is
\[
 q_0(s)=\int_1^2\frac{\cos(k(\xi-h))}{\xi-h}\,dh
       =\log\frac{\xi-1}{\xi-2}+J(\xi-1)-J(\xi-2),
  \qquad J'(w)=\frac{\cos(kw)-1}{w}.
\]
An entire primitive $J$ exists. Write the scalar formulas in the two equal entries. In $K^\circ$ the surface of axial elements has the ordinary logarithm sheets with generators
\[
                        q_j=q_0+2\pi i j,\qquad j\in\mathbb Z .
\]
In particular the nontrivial relation $q_2-2q_1+q_0=0$ has exactly one odd nonphysical coefficient. The physical germ is a single-valued section on the slit plane obtained by removing $i[1,2]$. Only that exterior sheet is attached at the outer circle in the first inward construction. The other sheets have regular open collar ends at that circle. This first inward surface is Green by the unique exterior and multiple-lift argument.

Choose initially $a=p>4$, $c=-p$ and the actual physical cycle. The letter $p$ here denotes a coordinate value, not an extra illumination. Keep $c$ fixed. Move $a$ through the positive real point of the outer circle and then towards $i$ from the right, avoiding the segment. On the physical slit sheet this is ordinary continuation of the true doubled cycle by compact isotopy. Move $a$ twice positively around $i$ on a small circle in $K^\circ$ avoiding $2i$, then reverse the approach path until just before the outer circle.

There are two distinct monodromy calculations.

* For the **actual full field**, set $Q=(a-ih)(ih-c)$. The sine kernel is entire in $Q$. Near $a=i$ the only endpoint singularity in the cosine integral is on a short initial interval of $h$. Substitute $t=\sqrt{a-ih}$ there. The Jacobian is proportional to $t\,dt$ and cancels its reciprocal, leaving a holomorphic even integrand in $t$ depending holomorphically on $a,c$ for the chosen square root of $ih-c$, which never vanishes near this endpoint. The two integration endpoints in $t$ are $\sqrt{a-i}$ and a nonvanishing local holomorphic function. The remaining $h$ interval is regular. Thus the continuation has only a square-root branch in $a-i$ and returns after two turns as a full product germ, including the second entry. No change in the plane or in the outgoing and conjugate incoming determinations at the returned germ has been made.
* For the **actual homology label**, the odd $a$ lift of NMX-2 follows $q_0$ to $q_2$. The motion of the branch set and the period really can be transported: on the compact interior part the logarithmic surface is a covering of the twice-punctured disk. Small disk isotopies moving $a$ away from the two punctures and the distinct fixed $c$ lift to that covering, and their double covers transport the compact class as in NMX. The parameter changes on the initial slit part use the actual section and its doubled contour. On the returning interior segment the shifted odd lift persists. Its other coordinate remains on the unique physical exterior.

Consequently at the same projected pair just inside the outer circle there are two actual transports of the initial physical class, obtained with and without the two-turn loop. Their full analytic fields agree exactly. Continuing the common projected germ to the circle kills the shifted marked history, since $q_2$ is not attached there and its odd label cannot disappear while the marked class persists. The original one continues across the ordinary physical entrance. This is an asynchronous **marked** death on the actual configuration-path orbit, and the surviving field is regular across the very same point.

The prices also differ before the cut is reached. On the shifted collar $g\to0$ at the finite smooth outer edge. For example bound the exhausted Green functions outside the physical pole chart by their common bound on its boundary, then compare in a round outer subannulus of the shifted collar with the harmonic function having that bound on the inner circle and zero on the outer circle. Pass to the increasing limit. The shifted price thus tends to zero by the odd-label inequality, whereas the unshifted cycle stays in a fixed compact continuation chart through the endpoint and has a positive lower bound for its price. Unlike arbitrary addition of a null period, this test follows a transport of the initial class. It concerns the configuration space, without claiming a common zero on the pure example.

## NOL-5. A zero-curve version under mixed illumination

The following variation tests the extra hypothesis of staying on a real common zero germ. It deliberately changes the illumination and still does not provide the closed physical walls.

Use the outgoing sources on $[1,2]$ and $[-2,-1]$ on the axis with opposite constant densities. Use the incident $e^{ikz}-e^{-ikz}$. The actual total is odd under $z\mapsto-z$ and vanishes on the plane $z=0$. Thus in the complex variables the physical regular germ belongs to the common zero curve $c=-a$. Regular real germs exist arbitrarily far out: the incident derivative at the plane is $2ik$, while the derivative of the compact outgoing field tends to zero there. The two entries use the same true source geometry and their actual conjugate pair. The second plane is nonzero and essential to this construction.

Again take the signed disk of radius $4$, and start at a large positive radius on this zero germ. Approach $a=i$ from the right along $c=-a$. Choose the path in the right half-plane avoiding the source endpoints, the origin and both projected slits as needed on the first approach. Both coordinates then move on the physical slit sheet. The two small endpoint circles around $i$ and $-i$ are disjoint. Run $a$ twice around $i$ and simultaneously $c=-a$ twice around $-i$. The paths are on the **continued common zero curve**, since the two germs vanish there by analytic continuation, not because their signs have been reset at the endpoints. If a local projection chart needs a regular point, the isolated excluded values on the continued line are avoided by a small path perturbation on the line. The pressure derivative is not identically zero on the initial component.

Near $(a,c)=(i,-i)$ the upper source contributes a square-root dependence on $a-i$ as in NOL-4; its other factor is nonzero there. For the negative source the endpoint at $h=-1$ instead has the square-root dependence on $c+i$, with the other factor nonzero. The remaining integrals are regular. Two turns therefore restore the full product germs, not just the zeros. The axial trace at the upper end has logarithmic part
\[
        \log\frac{\xi-1}{\xi-2}-\log\frac{\xi+2}{\xi+1}.
\]
Both active odd labels undergo nonzero logarithmic shifts at their respective endpoints. As before, the interior element cover of the punctured disk permits the two compact parameter motions by disjoint lifted isotopies. On the return path the projected root is the same line with the same full fields. At the auxiliary outer circle the histories with shifted labels die, while the original physical history continues through. Both odd labels here reach cut edges together. Their Green prices tend to zero on the shifted histories, and the physical one is regular there.

Thus being on a genuine zero curve is not sufficient for the reduction to a common history. This example uses a mixed illumination and an unbounded plane of zeros. It makes no assertion that the same monodromy occurs with the original single plane and two complete bounded Dirichlet walls.

## NOL-9. Status of the attempted budget

The attempted extension of N125 to all disappearing marks is unresolved. Its first failed step is to dominate a reverse family of identical projected pressure germs by the height of an arbitrary history that pays for a terminal event. NOL-2 separates the two losses. NOL-6 and NOL-7 show actual logarithmic return failure under the single prescribed wave on one complete true spheroid. NOL-8 realizes the obstruction even on the same two odd labels by genuine physical motion of the zero germ. Thus replacing individual prices by their infimum, or assuming simultaneous lifetime for the actual zero-curve orbit, cannot repair this argument. NOL-3 excludes a simpler collar loss when a single nonphysical chart participates. Its restrictions do not apply to arbitrary simultaneous singular frontiers or to a family of linearly dependent logarithmic sheets.

These statements concern the axial trace and its Abel-cycle surface. They do not establish an obstruction to a different continuation surface built from an entire opposite profile. The examples do not have two distinct compact nested hard walls. There is no answer here to general axial strict nesting, including the separate toroidal topology. Status **INCOMPLETE — OPEN**. No independent verification of the partial results has been requested.
