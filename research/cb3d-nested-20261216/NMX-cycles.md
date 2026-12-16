
# NMX. Continuation on the double cover of the axial trace surface

Research note for N-MX. The following construction retains the changing histories of both meridian variables. The weights are not assigned to arbitrary zero sets. They are obtained from cycles of the actual continued axial field. This argument is partial, and no independent verification is claimed.

## NMX-1. Axial elements and compact-cycle continuation

Suppose for this construction that the inner body meets the axis. Write $a=r+iz,\ c=-r+iz=-b$, with $r$ signed. Let $K$ be its closed signed disk and $E=\mathbb C\setminus K$. Use both actual entries $\mathcal U=(U,\bar U)$, the entire half-sum $H$ and the unweighted cosine $W=\mathcal U-H$ of R1860 §2, with second coordinate $b=-c$ understood. At the complex axis $a=c=s\in E$ define $q(s)=W(s,s)$ on the determination from the upper real axial end. This is a single-valued holomorphic **vector** on $E$. The two winding signs there cancel when both coordinates go around the disk together. In particular on the opposite real axial end the analytic continuation of this $q$ need not be its physical cosine determination there. It satisfies
\[
 q(-\bar s)=\operatorname{swap}\overline{q(s)}
\]
by the identity on the upper end. The prescription of the plane and outgoing solution has not been changed.

Let $Y$ be an unramified surface of simultaneous analytic continuation of the two entries of $q$, with projection $\pi$ to the $s$ plane. Include the actual exterior $E$ and its analytic entrances and allow arbitrary further continuations, including the maximal analytic-element surface if desired. In the first inward version one keeps the physical $E$ and entrances but continues only inside $K^\circ$ after an entrance as in NRS-7, now for the axial germ. Use surfaces invariant under the indicated reflection and include the point $o$ capping the *physical* exterior at infinity. The assertion about $q$ does not assert removability of its singularity at $o$. Write $Y'=Y\setminus\{o\}$. Only surfaces projecting to finite coordinates on $Y'$ are used. In particular one need not add a pole over any other end.

True analytic wall arcs give entrances to this surface. Indent the actual wall under a small symmetric patch where the total continues, as in NRS-5. R1860 on the smaller core continues the exterior diagonal trace across that patch. Conversely, if the physical $q$ extends across a nonaxis point of the true wall it extends at the reflected point as well, and the two local axial endpoint integrals below continue the actual total through the real wall. This implication is explained after the cycle formula. By N99 this gives a true analytic wall arc. At a pole the ordinary regular axial power series gives the same implication. We use the physical existence of some open analytic arc from NBM-1 for the hypothetical match.

For $a\ne c$ form the possibly disconnected double cover of $Y'$ given by
\[
 Z_{a,c}=\{(y,w):w^2=(a-\pi y)(\pi y-c)\}.
\]
The simple branch points are precisely the lifts of the two coordinates. For a compact integral one-cycle $\sigma$ on this cover define
\[
 \mathcal W_\sigma(a,c)=\frac1{2\pi}
       \int_\sigma q(\pi y)\frac{\cos(k w)}{w}\,d(\pi y).                 \tag{1}
\]
Here $q(\pi y)$ means the analytic element at $y$, even on different lifts of the same plane point. The differential is holomorphic at a simple branch since the differential in the numerator has a simple zero in the square-root parameter. The period depends only on homology. It uses the **same cycle** for the two entries. It can be transported locally by representing the cycle away from the branch points and using a compact collection of charts with the signs of the square root continued. The resulting period is holomorphic in both parameters and agrees on every overlap where the homology class agrees.

For the physical initial germ take a short segment from $c$ to $a$ near the upper axis and its reverse on the opposite sheet. On that germ
\[
                  \mathcal U=H+\mathcal W_\sigma.
\]
Indeed put $s=iz-r\cos\theta$. Then $w=r\sin\theta$ and the segment integral doubled is the axial mean
\[
                \frac1\pi\int_0^\pi
                       q(iz-r\cos\theta)\cos(k r\sin\theta)\,d\theta .
\]
This is the interval formula of R971 after analytic continuation in radius. Directly, average $q(iz-r\cos\theta)e^{ikr\sin\theta}$ over the full circle. Taking the circular radial Laplacian of that mean amounts to applying the planar Laplacian before averaging. The latter gives $q''-k^2q$, cancelling $\partial_z^2+k^2$. The even regular axial solution is uniquely determined by its value at zero by its convergent recursion, as in NRS-8. Hence the integral gives the specified physical germ. This explains the factor $1/(2\pi)$ and keeps the three-dimensional radial coefficient.

Within the exterior the compact cycles transport along paths with $a,c\in E$ and $a\ne c$ by moving their two branch points on the physical exterior, as in the elementary disk isotopies of NRS-8. Consequently the physical germ at a real exterior meridian point is still given by a cycle on the physical $E$ double cover. The choices of path and sign are fixed by actual physical continuation. Near an analytic entrance one can push the endpoints slightly across a collar. For the converse entrance assertion above, when $q$ extends across the two distinct endpoint patches, extend the doubled arc by short pieces in those patches. Its compact middle part may be kept off the moving endpoints. This continues the physical period through the real point. The $H$ contribution is already entire. At an axial pole use the short integral on the upper or lower axial chart with the physical sign. These observations do not require a continuation over the unrestricted product of the projection images of $Y$.

A useful version of the construction takes a connected relatively compact smooth subdomain $Y_0\subset Y$ containing $o$, invariant by reflection. Omit $o$ in (1). Put $g=g_{Y_0}(\cdot,o)$, with logarithmic normalization and zero boundary data. This works without a global Green assumption on $Y$. In the assertions below involving a physical wall we take $Y_0$ sufficiently large to contain the compact physical arcs and histories used there. In the full-surface version a finite minimal Green function with pole at $o$ is assumed.

## NMX-2. Odd labels cannot be exchanged for a hidden history

Let $M$ be the punctured base $Y_0\setminus\{o\}$ or $Y'$, and $P=\pi^{-1}\{a,c\}\cap M$. Use ordinary finite-chain homology. For the branched double cover $Z\to M$ there is an exact segment over $\mathbb F_2$
\[
          0\longrightarrow H_1(M,P)
               \xrightarrow{\operatorname{tr}}H_1(Z)
               \xrightarrow{\pi_*} H_1(M).
                                                                    \tag{2}
\]
Indeed triangulate locally finitely with the discrete branch set among the vertices. Summing both lifts of each non-branch simplex gives the relative transfer. At a branch vertex the two appearances in a transferred boundary cancel in characteristic two. On chains the transfer is injective with image the kernel of projection, since each positive-dimensional open simplex has two lifts and a branch vertex only one. Projection on ordinary chains is onto. Thus there is a short exact sequence of complexes; injectivity in (2) uses $H_2(M)=0$, since the connected surface is noncompact. Equivalently one can work on a finite triangulated neighborhood of all chains at issue. The compact-support convention here is about finite cycles and does not use locally finite homology.

The physical doubled path is anti-invariant under the cover involution, and its projection in integral homology is zero. The same holds under continuation of its class, including continuation to any larger region by inclusion. In (2) its mod-two reduction has a unique relative preimage. The boundary of that relative preimage, in $H_0(P;\mathbb F_2)$, consists of **exactly one lift of $a$ and one of $c$**. Indeed initially this is the boundary of the short path. The construction is natural under local isotopy of any compact collection of relevant branch points and under enlarging the supporting region. Thus this discrete boundary transports unchanged as a pair of labels on the two moving fibers. Even if other histories enter the integral class, they cannot delete these two odd labels. This is a statement about the marked cycle. It is not automatic for a quotient that forgets the cycle and remembers only the two period values.

Here and below one can build a surface of cycle elements by charts. At a fixed parameter take a compactly supported representative, and a regular superlevel of an exhaustion Green function still containing its support and with no branch point on its boundary. Move the finitely many branch points inside this region by small disk isotopies avoiding $o$. This specifies a stable germ of the class, with locally constant transported relative data. The inclusion of the class group on a superlevel in the full group is injective for the following reason. Every component of the complement of the superlevel reaches the boundary of the finite domain by the minimum principle, so it is not relatively compact in the open base. Its lifts in the finite double cover cannot have compact closure there either, by properness and path lifting away from discrete branch points. If a compact one-cycle in the superlevel bounds a finite chain in the full surface, the multiplicity of its filling two-chain is locally constant outside that cycle and zero off a compact set. It therefore vanishes on every exterior component. The filling is in the superlevel, as can be seen by a slightly smaller regular level still avoiding the cycle, or by the same multiplicity argument on a collar. For the infinite surface use an exhaustion without relatively compact complementary components; one obtains it by filling holes of a smooth compact exhaustion and retaining the reflection symmetry. The same argument works for the composite inclusions. Thus unequal homology classes are separated by common compact charts where a single finite isotopy transports them. Countable charts and countable integral homology give a second-countable étale space over the off-diagonal parameters. On its normalized common zero curves with both coordinates nonconstant, (2) gives two genuine holomorphic lifts into $M$, with projections $a,c$.

## NMX-3. Superharmonic price of the whole period

For the finite domain define the height of a marked class by
\[
 \lambda(\sigma)=\sup\{t>0:\sigma\text{ has a representative over }
                            \{g>t\}\setminus\{o\}\}.                  \tag{3}
\]
It is strictly positive by compact support. The odd labels $x,y$ of NMX-2 give
\[
                         \lambda\le\min(g(x),g(y)) .                   \tag{4}
\]
Indeed a representative in a higher superlevel gives its transferred relative boundary inside the same superlevel; the projection class is zero already there by the injectivity of ordinary base homology under these inclusions. Naturality and uniqueness in (2) prove the assertion. In particular there is no infinite height for a physically transported class.

On any normalized common curve in this marked space the function $\lambda$ is continuous and superharmonic. The reason is that **all topology changes are by one-dimensional handles**, including the moving ones. Here are details.

Pull $g$ back to the square-root double cover. Away from the two punctures over $o$ it is harmonic. Fix the parameter and two regular levels above and below the height, avoiding branch points on the levels. Work on this compact band for all sufficiently small parameter changes. At regular base points the lifted function is critical just at the branch points with value $g(x_i)$ for some lift of $a$ or $c$. If $dg\ne0$ there then in the square-root chart the function is a constant plus the real part of a quadratic in a local conformal coordinate. The other critical points come from $dg=0$ and have heights independent of the parameters. There are finitely many in a compact band. A harmonic critical point of order $m-1$ has a chart with height $t+\Re z^m$, $m\ge2$, by the harmonic conjugate and a holomorphic root. At a fixed level the topology change replaces $m$ separate positive sectors by a connected disk with $m$ tongues. Equivalently it attaches $m-1$ one-cells, by retracting the disk onto a tree joining the tongues together with their existing collars. Outside the critical disks the gradient flow identifies successive levels. Thus relative to the upper region the lower region has one free relative homology coordinate for each of these one-cells and no relative two-cells. This argument allows disconnected upper regions and holes around the poles.

First exclude parameters where a moving branch meets a fixed critical point. Take the height $t$ of the class at the chosen parameter. It must be a critical value by regular level isotopy. Choose the band so that only the finitely many critical points at that height are encountered. In a neighborhood of the parameter the disjoint critical disks and their attaching collars can be taken continuously, with fixed disks on the base for stationary critical points and moving lifts for the others. More explicitly, at a moving one choose the local analytic coordinate from the primitive of $g$ minus its value at that moving point, followed by the square root. At a fixed one the cover is trivial over its disk, and the original harmonic chart works. After these choices, identify the remaining strips between levels by the nonsingular gradient flow. The disks have disjoint attaching strips up to a common regular upper level: use disjoint small neighborhoods of the critical points and first choose levels sufficiently close to the common critical value outside them. The positive tongues can be continued directly to that upper level, without encountering another disk, and this persists for small perturbations. The analogous choice on the lower side separates their negative tongues. Therefore the handles may be attached in any order of their nearby heights, with the same relative coordinates obtained by restricting to their disjoint disks. This is also the local simultaneous level-change description obtained by cutting away the regular strips.

Transport the class in the lower region. Its relative coordinate vector against the upper region is constant in this identification and nonzero; otherwise it could have been represented above the band. For any intermediate regular level, the class belongs to the region above that level exactly when all the coordinates for handles **not yet attached** vanish. To see sufficiency, the relative complex of the lower region modulo the intermediate region has just the remaining one-cells in degree one and no two-cells. The map of the original relative coordinate group to that group forgets the coordinates of the attached handles. Use the exact sequence of the pair with the intermediate region; no choice of a basis of absolute cycles is needed. Necessity follows from the same quotient. Consequently on this chart
\[
                 \lambda=\min_{j:\,n_j\ne0} t_j,                        \tag{5}
\]
where the $n_j$ are the relative coordinates and the $t_j$ are fixed heights or the moving values of $g$ at a holomorphic local lift of $a$ or $c$. This is the minimum of finitely many harmonic functions. A coincidence of two numerical heights, even along a real arc, does not permit cancellation of different handle coordinates.

Continuity also holds when a branch point meets a base critical point. Choose two arbitrarily close regular levels bracketing the price, free of branch points on their boundaries. Membership in both nested image groups is locally constant by compact isotopy, so the same two levels continue to bracket the price. The exceptional parameters of this type on a normalized common curve are locally discrete in the relevant compact band by nonconstant projection and isolated base critical points. A continuous superharmonic function off isolated points extends superharmonically over them. This proves the assertion.

For the full Green surface define $\lambda$ as the increasing limit from a nested regular exhaustion as above, once the class is represented there. The levels grow by Green comparison. Equivalently use (3) with the full $g$, since a compact representative strictly above a level remains so for a sufficiently late exhaustion. Inequality (4) persists. Thus the limit is positive finite, lower semicontinuous and superharmonic by the circular mean inequalities and monotone convergence on every small curve chart. No global assertion of continuity or finite valence of this limiting function is needed.


## NMX-4. Two real wall charges at the physical pole

Use the full Green surface or a sufficiently large invariant finite exhaustion as above. For a finite exhaustion one needs it to contain the physical exterior of $B$ including $o$, an open entrance and its connection to that exterior through the physical $E$, and the compact patches reached below. We give the main assertion for the full surface. In a finite exhaustion one must not assume that an arbitrary artificial boundary inside $E$ is transparent to gradient ascent; the proof of the positive inner contribution below uses at least one point over $K^\circ$ and the physical last crossing. Choose the restricted finite surface by exhausting the full analytic elements, retaining the single initial exterior determination near the physical pole.

Normalize the actual common zero curves of $H+\mathcal W_\sigma$ in the space of transported homology elements in NMX-2. Remove $a=c$, and keep nonconstant coordinate components. One may start separately at actual regular arcs of the two walls, using the physical cycles there and all continuations. The relations with both projections nonconstant hold on these components by the physical arcs. No gluing of different cycles just because their period values agree is made. Let $\lambda$ be the price of NMX-3.

There is a finite measure $\nu$ supported on regular real physical germs, with
\[
                        \nu\le-\Delta\lambda,\qquad
                              \nu(S)>4\pi.                              \tag{6}
\]
The genuine Green pole is $o$. The argument does not require that the Green function of the larger surface agree with the old exterior Green function at the two walls.

### Access by gradient flow

In the physical exterior $E$ consider a point $a$ for which the ascent of $g$ reaches $o$ without leaving the physical sheet, has no critical point along its path, and is off the axis. The reflected point $c=-\bar a$ has the same property by the symmetry of the construction. We also allow a point on a true analytic entrance where the ascending path immediately enters $E$ transversely and then has the same property. For the finite case use ascent entirely within the finite domain. This access is stable on sufficiently small neighborhoods, including a short entrance collar if needed. The two upward paths are disjoint away from $o$ by flow uniqueness and the equal starting levels, and can be joined near $o$ at any sufficiently high level.

At such a point the **physical cycle** can be supported strictly above each level below the common starting level. Indeed in the physical exterior with $o$ added the signed section is topologically a disk. A sufficiently small regular neighborhood of the two upward stems and $o$ is a disk containing $o$ and the two branch points, and lying above the specified lower level. For a wall endpoint take a small physical indentation first, so it is an interior point of such a disk exterior. The inclusion of this neighborhood minus $o$ into the physical disk minus $o$ induces a surjection on the homology of the corresponding branched double covers. One may retract the outer annular part onto the boundary of a smaller closed disk containing all three points; the retraction lifts on the branch-free collars and does not change the inner region. In particular any of the physical exterior homology classes obtained by continuation of the initial doubled path can be represented over the indicated neighborhood. The point $o$ is always omitted from the cycle. In a finite surface the initial physical class is specified by this exterior continuation and represented on the stems. Using the larger physical disk to compare two such representatives does not create ambiguity, since the inclusion into the full continuation surface is homologically injective for a Runge exhaustion as in NMX-2. Near a fixed accessible germ the chosen representative and its perturbations fit in the same finite surface.

For nearby independent $a,c$, their marked lifts still have upward connections to the same exterior end. The same argument above any strict lower level, together with (4), gives on the local physical root chart
\[
                         \lambda=\min(g(a),g(c)).                      \tag{7}
\]
For precision, choose a fixed small neighborhood of the stem tree including a small collar about the endpoints, and lift an isotopy of this tree as the endpoints vary. It remains in the slit-free physical region, with the chosen entrance indentation if needed. At nearby parameters the upward stems are perturbations of the old ones. This gives the same class as the local continuation from the initial real germ. The disk can be shrunk around the new stems for each chosen strict lower level.

### Outer flux

Near the pole $g=\log|a|+O(1)$, with the difference regular in the inverted coordinate. Start the descending trajectories at a sufficiently high small level circle about $o$. The total transverse flux $|\nabla g|\,ds$ there is $2\pi$. Until crossing $B$ they stay within the compact physical annulus between that circle and $B$. Except for trajectories hitting critical points or tending to them, they reach $B$: otherwise the compact limiting set lies on the limiting value of $g$ and consists of critical points, by using the normalized monotone flow on regular charts. Critical points on this compact annulus are finite, and the trajectories entering each are among finitely many rays, by the local harmonic normal form. Tangencies with the signed curve of $B$ on its regular analytic parts occur only at isolated points. In fact on any interval of identically zero normal derivative the analytic continuation of this derivative around the connected analytic wall would imply zero flux there, contrary to $2\pi$. Analyticity at the poles follows as in N99. Thus discarded trajectories have zero transverse flux.

By conservation of $d^c g$ along these trajectories, the accessible *first* crossings of $B$ give
\[
                       \int_{\rm first}|\partial_n g|\,ds=2\pi .
\]
This is also obtained by tracing small flow tubes and summing their fluxes; distinct first crossings have distinct upward trajectories to the pole. The real analytic zero curve is regular off isolated pressure zeros, and those and the signed axis points cost nothing. At each regular crossing (7) applies, so the jump of normal derivative on the tie gives $2|\partial_n g|\,ds$, as in R1860 §7. More explicitly, in $a$ coordinates the opposite projection on a physical real zero germ is the local Schwarz reflection composed with the reflection of the signed section. The two pulled-back gradients on the tie have identical tangential components and opposite normal components. The minimum therefore gives precisely the stated positive line measure. This proves an outer charge of $4\pi$.

### Positive inner flux

There is an accessible regular open subarc of $A$. In a finite domain start upward from a small transverse arc of regular points projecting strictly into $K^\circ$, available from the true analytic entrance. The upward trajectories cannot end at level zero, and only a null set goes to a critical point as above. On ascents reaching $o$, work backwards from $o$ through the unique **physical** exterior sheet. The first crossing out of that sheet must meet the actual wall in an analytic entrance. It cannot pass to another chart projecting to $E$ while its projection stays in $E$, since the physical germ already continues on all of $E$. The projected path eventually reaches $K^\circ$ by its chosen start. At a wall hit a chart from the physical exterior side gives exactly the through-extension of the axial trace considered in NMX-1. This is true also if the full surface allows other returns to $E$ on other sheets. The trajectory through a noncritical point varies in a flow box, and the exceptional tangent or axis hits can be discarded. For tangent hits on an analytic open arc either zeros of the normal derivative are isolated or the arc itself flows along a single gradient trajectory between critical points. Both contribute zero transverse measure. There are only countably many such local arcs. Thus a transverse hit occurs. Its upward connection from the physical wall persists on a smaller open analytic arc and has nonzero normal derivative there.

For the full Green surface one must justify ascendability when the positive superlevels are not compact. Here is a flux argument. For each $t>0$ put $h=\min(g,t)$ and $h_j=\min(g_j,t)$ for the increasing exhaustion Green functions extended by zero. The energy of $h_j$ is $2\pi t$ by the flux identity. Local convergence and this bound give weak convergence of their gradients to $\nabla h$ in global $L^2$. Convex combinations of tails give strong convergence of gradients, by the Hilbert space separation theorem. Divide these combinations by $t$ to obtain compactly supported functions $\psi_j$ which converge to one locally uniformly on $\{g>t\}$ and satisfy
\[
                   \int_{\{g>t\}} |\nabla\psi_j|^2\to0.
\]
Uniform convergence on compact subsets follows directly from local uniform monotone convergence of the $h_j$. Pick the starting transverse arc in a compact flow box above $t$. Ascents are followed until they reach a level $T$ sufficiently high that its superlevel is confined to a pole chart. Such a $T$ exists by comparison with the exhausted functions outside a small pole disk. Trajectories escaping all compact sets before then would have variation at least $1-o(1)$ in $\psi_j$ each. In the regular flow coordinates $(g,\widetilde g)$, with $\widetilde g$ a local harmonic conjugate, the integrated variation against transverse flux is at most
\[
            \int_{\{t<g<T\}}|\nabla\psi_j||\nabla g|
            \ \le\ \|\nabla\psi_j\|_{L^2(g>t)}
                     \|\nabla g\|_{L^2(t<g<T)}\longrightarrow0 .
\]
The last energy is finite by the same truncated function bound at $T$. The variation estimate follows on compact flow rectangles by change of variables and then by monotone exhaustion. Take the initial transversal to be a regular level segment so a trajectory cannot meet it twice. Trajectories with a compact accumulation point below the high level either continue through a regular chart or end at a critical point; a small harmonic normal-form chart gives this assertion even for a limiting critical value. The latter entrances are a countable null family. Thus almost every ascending line in the box reaches the pole, as needed.

Applying (7) on a compact part of the resulting analytic inner arc with nonzero physical pressure contributes strictly positive mass $2|\partial_n g|\,ds$ in addition to the outer charge. The two wall germs are distinct. This proves (6).

## NMX-5. No artificial analytic product boundary at positive price in a finite exhaustion

Keep a finite $Y_0$ as in NMX-1, with the full compactly supported homology elements of $Z$ and their analytic periods. Work on normalized nonconstant common curves reached from the physical germs. Brownian motion on any such curve, observed until the end of its lifetime, has the following properties almost surely.

1. Both projected plane coordinates have finite clocks and finite limits with $a_*\ne c_*$.
2. The price $\lambda$ tends to zero. At least one of $a_*,c_*$ belongs to the projected boundary $\pi(\partial Y_0)$.
3. If only one boundary lift occurs at either of the two limiting coordinates, then on a final portion the price equals the value of $g$ on this particular moving lift. The lift need not be the odd one.

For 1 use the two holomorphic odd lifts of NMX-2. Each is a conformal time change of Brownian motion on $Y_0$ up to stopping. In a smooth metric across the compact closure this motion reaches the smooth boundary in finite clock almost surely, and avoids the single point $o$, also at any stopping before that exit. For instance finiteness follows by applying the Dirichlet solution of $-\Delta u=2$ with zero boundary value, and optional stopping. Thus the lifted paths have compact closure away from the pole, with finite clocks. Projection and the ordinary time change prove 1, using point polarity for the nonidentically zero difference $a-c$ as well. The statement also holds if a single projection tends to the smooth boundary while the other retains an interior point.

The positive superharmonic price has a finite almost-sure limit by supermartingale convergence. If the limit were positive, choose a smaller positive regular level with no lifts of $a_*,c_*$ on that level and a spare margin. At late times the full class is carried in that compact superlevel, with $o$ removed. Over a sufficiently small parameter polydisk about $(a_*,c_*)$ this finite-topology double cover is trivialized by disjoint small isotopies of the finitely many branch points there. The homology element in that region is unique by injectivity, so the whole tail stays in one such continued class. Its period is holomorphic on the polydisk. The common curve has a locally proper normalization and no two-dimensional open component, since the continued physical entries are not both identically zero. Therefore the path has an interior limit on the normalized surface. One may see this by using a small proper chart decomposition over the limiting point, or the finite local branches and nested shrinking disks. This contradicts Brownian exit on the normalization, for instance by lifting to its uniformizing cover. Such a cover is a disk: either odd projection maps nonconstantly to a relatively compact bordered surface, and its own universal cover is hyperbolic. This last observation can instead be avoided by taking a complete conformal clock on the normalized curve. A Brownian path reaching an interior chart cannot have finite lifetime there, and an infinite-time Brownian path does not converge to a chart point. This proves the first assertion of 2.

For the rest, choose a sufficiently thin compact collar of the smooth boundary of $Y_0$. There $g$ has nonzero gradient by the boundary point lemma. If neither limiting coordinate has any boundary lift, shrink the collar so that no moving branch point is in it on a final segment. There are no critical levels of the lifted height in that collar. Thus (3) cannot tend to zero. If there is just one boundary lift in total, the only possible critical value in a sufficiently thin collar at late times is its moving branch height. The price is positive and must be a critical value there by NMX-3. This proves 2 and 3.

In particular, stopping as soon as the second root crosses a physical collar would have lost actual compact-cycle continuation. In this finite-surface construction **no** unaccounted stop occurs at a simultaneous interior point with positive price, even when the indicated planar isotopy of NRS-8 is impossible. The boundary here is the boundary of the chosen finite exhaustion. Its regularity is not a conclusion about a true maximal frontier.


## NMX-6. A full Green surface cannot lose a positive-price period at a remote lift

Now take the actual **first inward** surface $Y$ for the axial trace, with $o$ and exactly one sheet over the physical exterior $E$, and assume its minimal Green function $g$ is finite. This is a Green branch in the axial-element construction. Its surface is defined from $q$; it is not being identified without proof with the full-profile surface of NRS-7. A many-to-one first inward axial surface is Green by the same recurrence and two-lift argument used there.

The no-positive-price-stop conclusion of NMX-5 extends to this possibly infinitely sheeted nonproper $Y$. In particular Brownian motion on a normalized marked common curve carrying a physical germ has $\lambda\to0$ almost surely. This does not mean that a single terminal branch lift can always be selected.

### Projected remote superlevels have small capacity

Fix $\delta>0$. For an exhaustion by compact sets $C_j$ containing the physical pole chart, set
\[
           D_j=\pi\{y\in Y\setminus C_j:g(y)>\delta\}.
\]
For all large $j$ these open sets are contained in a fixed bounded plane disk, since the only lift of a point sufficiently far out belongs to the physical pole chart. Their relative Dirichlet capacities in a larger fixed disk tend to zero.

To see this take $h=\min(g,\delta)$ and compactly supported convex combinations $h_n$ of tails of the exhausted truncations, converging locally uniformly to $h$ and with gradients converging strongly in $L^2$ as in NMX-4. They can be taken between zero and $h$. Fix $n$ with $\|\nabla(h-h_n)\|_2<\epsilon$ and fix $C_j$ containing the support of $h_n$. We may also ensure $h_n=\delta$ near $o$ and $|h-h_n|<\delta/8$ on the entire physical pole chart after a small fixed shrinking. For any compact subset $F\subset D_j$ the target lifts for $F$ may be taken in a compact subset of $\{g>\delta\}\setminus C_j$ by finite local inverse charts. On this compact subset $h-h_n=\delta$.

For sufficiently large $m$ use the compact continuous cutoff
\[
       v=\min\{1,\,(2/\delta)(h_m-h_n-\delta/4)_+\}.
\]
It is one on a neighborhood of the chosen lifts, vanishes in the pole chart, and has energy at most $16\epsilon^2/\delta^2$. Take on the plane the pointwise maximum of $v$ over the fiber and zero when the fiber is empty. This is compactly supported inside the larger fixed disk. Locally only finitely many inverse charts of the compact support enter the maximum, and the function is continuous Sobolev with energy at most that of $v$. Indeed at almost every point the derivative of a finite maximum is one of the active derivatives, and the conformal change of variables sums their squared bounds over the fiber. Compactness permits local charts also at points over which some other lifts are missing. The resulting cutoff is one near $F$. Smooth approximation within the larger disk gives the same capacity bound (or use the equivalent compact Sobolev cutoff definition). Since this is uniform on compact subsets, it proves the assertion for $D_j$ by exhaustion by compact sets. No upper bound on the full valence of $\pi$ occurs in the estimate.

In particular a planar Brownian path in a bounded time interval after any positive initial time almost surely avoids $D_j$ for all sufficiently large $j$. Here the sets are decreasing. For details stop at the boundary of the larger disk and use first a smooth compact target in $D_j$, enlarging any smaller compact target a little. Its equilibrium potential for that disk is the Brownian hitting probability, by the harmonic Dirichlet equation. Its gradient norm is bounded by the cutoff energy bound to the power $1/2$, by energy minimization. The disk Poincaré inequality therefore bounds its $L^2$ norm by $C\epsilon/\delta$. By smooth compact exhaustion the same bound applies to the hitting probability for $D_j$. Start at a fixed positive clock time when the density of the freely continued plane Brownian motion has bounded $L^2$ norm. Cauchy-Schwarz gives a probability tending to zero. Increasing the larger stopping disks if necessary and taking countably many initial times establishes the path statement. The energy test works in every such larger disk. It is valid for time-changed initial pieces by extending the planar Brownian motion beyond the stopping time.

### Stabilization of the period

By (2) the two odd lifts move on $Y'$. Their projected plane clocks are finite almost surely. Indeed a full Brownian path on $Y$ eventually leaves all compact sets since its Green function tends to zero as in NRS-7. An infinite spherical projection clock would give infinitely many visits to a small closed disk in the unique exterior sheet by spherical recurrence. If the projection in $Y$ is stopped earlier it has an interior stopping point. Thus the projected coordinates have finite spherical clocks, and avoid infinity also in the limit by point polarity. This gives finite plane clocks; the two finite limits $a_*,c_*$ are distinct almost surely by the same argument as in NMX-5.

The superharmonic price in NMX-3 has an almost-sure finite limit along the motion. One may use nonnegative supermartingale convergence with a right-continuous version. To spell out the pointwise issue, on compact chart stops the functions from the finite exhaustions are continuous, increase to $\lambda$, and give the circular supermean inequalities. Thus $\lambda$ is lower semicontinuous and excessive for the stopped Brownian semigroup (use harmonic comparison or the increasing limit). For any bounded stopping time followed by a positive deterministic increment, the nonnegative supermartingale inequality holds by taking limits in the corresponding finite-domain inequalities on a compact chain of charts. The same argument at arbitrary bounded ordered stops follows by using one sufficiently large exhaustion on the compact chart chain before taking limits. This is the usual excessive-function supermartingale; alternatively, on an event with a positive limiting lower bound it suffices in the following argument to use that lower bound. For a direct convergence check, the continuous approximants imply that a strict high excursion contains an open time interval. After a first low value the supermartingale maximal inequality bounds a return to a prescribed higher value by the ratio of the two values. Hitting a closed low sublevel is a stopping time by lower semicontinuity along the path and continuity of the underlying process. Iterating between rational pairs gives almost-sure convergence, and the maximal inequality also excludes divergence to infinity.

If the limiting price is positive choose a positive rational $\delta$ much smaller than the limit. By the capacity estimate, for both coordinates **all** lifts of their sufficiently late values with $g>\delta$ lie in one fixed compact set. Choose a level $t$ strictly between $\delta$ and the lower bound of the prices on a final segment, regular for $g$ and missing the values of $g$ at every lift of $a_*,c_*$. Only countably many values are excluded. On
\[
                            V=\{g>t\}\setminus\{o\}
\]
the moving branch points are now all in a finite collection of fixed disjoint small interior disks: use compactness of the indicated lifts, isolated inverse charts at the limiting values and the level gap. In each of the disks a unique moving branch persists. There are no other moving branch points in $V$ on the tail. This statement is along the actual motion. It need not hold over a full parameter neighborhood on the noncompact part.

The inclusion $H_1(Z|_V)\to H_1(Z)$ is injective. A relatively compact component below a regular level of a harmonic Green function is excluded by the minimum principle, so the compact-chain argument of NMX-2 applies here as well. At each time of the tail the transported class is represented over $V$ by the definition of $\lambda$.

Move the finitely many branch points inside their disks by smooth cutoffs, equal to translations in the local projected coordinate near each moving point and the identity away from the disks. This gives a continuous identification of the base $V$ along the tail. To see the induced identification of the double covers, compare the products $(a-\pi y)(\pi y-c)$ after that base motion with the starting product. The ratio extends continuously and nonvanishingly at the matched branch points by the translation in the local coordinate. Elsewhere it never vanishes along the parameter path. Continue its square root from one at the initial time using path lifting for the ordinary squaring covering of $\mathbb C^*$. This works also on the part of $V$ kept fixed, without assuming uniform separation from all remote projections on a parameter disk. The resulting cover identifications transport the supported class. They agree with the given continuation on the full surface at each time: locally one checks on a compact representative by the isotopy construction, and uniqueness in the smaller region follows by injectivity. Cover any compact time interval of the tail by these local comparisons.

In particular a representative on the tail is carried in a **fixed compact part** of $V$ (the initial compact support and the finitely many closed smaller moving disks). At the limiting parameters it can be moved off their finitely many branch points inside that compact part. A small parameter polydisk gives ordinary compact transport there, with the cover choices fixed by continuation; no remote puncture enters this compact calculation. The tail therefore has a single limiting period germ, including its actual homology label. The proper local normalization argument in NMX-5 now gives a forbidden interior Brownian limit. This proves $\lambda\to0$.

The result uses the unique exterior only for the projection-clock and projected-capacity bounds. It has no implication that the full price equals the height of one fixed odd lift, or that a sequence of decreasing stationary or moving handle heights cannot accumulate at zero.


## NMX-7. Pricing a selected terminal label, and the simple Abel obstruction

The following form of NRS-1 accommodates switching of the relevant lift. Use either a finite surface of NMX-5 or the full Green surface of NMX-6. Work with any finite $\nu\le-\Delta\lambda$ on the marked normalized common curves $S$. For definiteness take the first coordinate $a$. Consider the terminal event that on a final portion there exists a lift $x$ of $a$ in $Y'$ tending to the end of its own conformal Brownian lifetime, with $g(x)\to0$ and
\[
                                   \lambda=g(x).
\]
One can also impose further measurable tail conditions. These hypotheses refer to one lift along the tail, not to a fixed label at the starting point. In a smooth finite domain all paths with a single boundary lift in NMX-5 are of this kind. Additional histories need not vanish.

For almost every starting $x$, consider all inverse curve germs $z\in S$ over $a=\pi x$ with $\lambda(z)\le g(x)$. Use a common Brownian future of $x$ in $Y$ and lift its projection from each such $z$ in turn up to that lift's lifetime. Let $m_a(x)$ bound the **expected number** of these lifts for which the indicated $x$ trajectory survives together with it up to the terminal event (including the final label condition above). Then the mass of this event is at most
\[
 \liminf_{T\to\infty}\frac1T
          \int_{e^{-T}<g<1} m_a(x)\frac{|\nabla g|^2}{g}\,dA_Y.         \tag{8}
\]
In particular an almost-sure upper count of one gives $2\pi$. There is a reflected version for $c$.

Here is a proof that does not require global transport of the final label. For the occupation argument on $S$ use the same bound $2\lambda\,dA$ as in NRS-1. It holds also for a lower semicontinuous finite superharmonic function: on a relatively compact smooth region the potential of its Riesz measure is bounded by that function by the superharmonic comparison principle, or by the Riesz decomposition on the region. The logarithmic clock argument is applied to $g(x)$ **after a restart on the final portion**, by using countably many restart times and countably many lift charts. On each successful path the contribution of those times where the current lift satisfies $\lambda\le g(x)$ and remains the chosen terminal lift is at least $(2-o(1))T$ in the truncated clock $d[g(x)]/g(x)^2$ of NRS-1. At each current time sum this nonnegative integrand over all candidate $x$ above $a(z)$ satisfying this inequality and multiply by the indicator of the required success with that lift. This counts the desired final portion at least once. Conditional expectation replaces each indicator by its probability from $(z,x)$. The change-of-variables calculation now takes place on the fiber product of $S$ and $Y'$ over the $a$ plane. Locally $d[g(x)]$ has density the squared conformal gradient of $g$ pulled to the $z$ chart. Multiplying by the occupation bound and using $\lambda\le g(x)$ gives at most twice the integral in (8) before division by $T$. The sum of the individual success probabilities at fixed $x$ has the stated expected-count bound by common future coupling. All sums are countable off discrete projection critical values. Fatou proves (8). This is an inequality for events with the specified continuing terminal lift, not a claim that every zero-price end has such a lift.

### What can be excluded by a truly singular ordinary lift

Consider a subevent with one simple terminal Abel contribution. The assumptions here are explicit because maximality of one element alone does not show them on all paths. Suppose $x$ tends to a finite planar frontier value $a_*$ on a one-sided chart of the actual axial element $q$, with no analytic through-extension there. The opposite parameter $b=-c$ has a finite limit $b_*$, $a_*+b_*\ne0$. Assume that, for the terminal contours, a fixed nonzero multiple of a short segment ending at $a$ in this same active $q$ chart carries the singular part, and the remaining contour terms are holomorphic on a product neighborhood of $(a_*,b_*)$. For example the remainder condition holds for a fixed compact part avoiding the two limiting fibers. Use a common one-sided segment start $s_0$, chosen sufficiently close, and a star-shaped subchart where the indicated segments and their elementary Abel integrations exist. This is a local test at a simple frontier, not an imposed global regularity condition on $Y$.

For two such successful competing histories above the same active lift, the actual weighted profiles at the limiting opposite charts are proportional as full local continuation germs, with equal opposite projection germs, almost surely. In particular different endpoint values do not each cost one even if the cycle coefficients on the segment are different.

Indeed normalize the two profiles by their respective nonzero segment coefficients, including their locally chosen square-root signs. With $u=a-s$, weighting by $\sqrt{(a+b)/2}$ and absorbing the constant factors of (1), the contribution has kernel
\[
  \frac1{\sqrt{a-s}}
    \left(\frac{a+b}{s+b}\right)^{1/2}
                    \cos\!\big(k\sqrt{(a-s)(s+b)}\big)
     =\frac1{\sqrt{a-s}}\sum_{n\ge0} p_n(a,b)u^n .
\]
Here $p_0=1$ and $p_1=1/(2(a+b))-k^2(a+b)/2$. The common trace is
\[
                 F(a)=\int_{s_0}^a \frac{q(s)}{\sqrt{a-s}}\,ds .
\]
For $n\ge1$ convolution of powers on the segment gives
\[
 \int_{s_0}^a (a-s)^{n-1/2}q(s)\,ds
   =\frac{1}{B(n,1/2)}\int_{s_0}^a (a-\xi)^{n-1}F(\xi)\,d\xi .
\]
The series for the resulting kernel $K$ converges normally for small active disks since the reciprocal beta factors grow at most polynomially. Its diagonal is
\[
                   K(a,b,a)=\frac1{4(a+b)}-\frac{k^2(a+b)}4 .
\]
The difference of the two diagonal evaluations is exactly the primitive difference for $V$ in NRS-3. A common additive normalization of the primitive cancels. The mixed equation is that of the complete profiles, since they are actual continuations and only nonzero constant multipliers were used. Thus these are (2) of NRS-3 with the requisite diagonal difference. Restarting the integral slightly later only alters the regular correction. If $F$ extended through $a_*$ then so would
\[
            q(a)=\frac1\pi\frac d{da}
                      \int_{s_0}^a \frac{F(\xi)}{\sqrt{a-\xi}}\,d\xi .
\]
For the last assertion restart on a small regular disk near the endpoint, leaving an earlier compact part away from it; the final segment integral of a holomorphic input extends there. The inverse formula follows by composing the two half-integrals and using $B(1/2,1/2)=\pi$.

For distinct opposite projections the two terminal limits differ almost surely by the finite-clock point-polarity argument, and NRS-3 would extend $F$. For coincident projection germs the normalized kernels are identical, so the profile difference is regular on the terminal product. Unless identically zero its analytic zero set continues the common graph through the limiting point outside a countable exceptional set, as in NRS-6. Substitution into the linear Volterra equation then extends $F$ also. The nonconstant projective derivative hypothesis of NRS-3 is the one for the two actual entries, by Cauchy uniqueness on the noncharacteristic root germ and continuation back to the physical field. All fixed charts and restarts here can be chosen in countable atlases. We obtain the asserted coincidence and proportionality.

The clause about proportionality is serious. Inequality (8) counts **homology-marked** successful paths. The argument just given excludes two inequivalent fields but does not exclude distinct homology classes with proportional full solution germs.

## NMX-8. Equal periods do not determine the price, even for a pure plane plus genuine outgoing sources

This is a countertest of the attempted identification of all identical solution germs. It supplies no second wall and is not a CB counterexample.

Choose two real coaxial circular monopole sources with positive radii at two different generators, each of nonzero real strength, with all four signed meridian points distinct. Illuminate by the prescribed plane and add their genuine outgoing potentials. Enclose the source projections strictly inside a symmetric round disk $K$ about zero. At the upper axial end the cosine trace, up to nonzero constants, has the two summands
\[
        q_j(s)=\frac{\cos(k\sqrt{(-is-h_j)^2+u_j^2})}
                         {\sqrt{(-is-h_j)^2+u_j^2}},\quad j=1,2.
\]
Take their sum in both entries. In $K^\circ$ the first inward axial surface has four sign elements $(\epsilon_1,\epsilon_2)$. They are connected by individual loops at the four distinct square-root points and are distinct by their local singular terms. The unramified surface omits these branch points. Only the original exterior determination is glued back to the physical exterior; the other three determinations have genuine open ends of this *first inward* surface along the disk boundary. By the recurrence argument it is Greenian.

Fix a circle just inside the round boundary surrounding all four marked points. On its two lifts labeled $(+,-)$ and $(-,+)$, the two axial traces are negatives of one another. Take $a,c$ far in the physical exterior so the additional double cover of (1) over $K^\circ$ splits into two copies by the common square root of $(a-s)(s-c)$. Lift each of the two circular cycles once on the first copy and subtract its lift on the second. Let $D$ be the sum of these two anti-invariant cycles with the same planar orientations. Its period vanishes identically as a two-entry holomorphic germ in $(a,c)$ because the projected paths and kernels are the same and the traces cancel.

Nevertheless $D$ is nonzero in homology. A proper arc on the first copy from the $(+,-)$ boundary end to the $(-,-)$ boundary end can cross the $(+,-)$ circle once, pass between the sheets by a path inside that circle, and leave by the unused boundary end, without crossing the $(-,+)$ circle. The planar part inside the circle avoids the punctures and includes a loop around one branch point of the first source. Its intersection with $D$ is $\pm1$. The same test works after the exterior sheet has been included.

Let $\sigma$ be the original doubled physical arc at a real point very close to the upper axis far out. The class $\sigma+2D$ has the same odd labels, the same period and hence exactly the same full total as $\sigma$ on this germ. But the price is different. Indeed the above intersection arc stays over $K^\circ$ and is disjoint from a small pole chart. The Green function is bounded outside that chart by a constant $M$. The class $\sigma+2D$ intersects the arc with nonzero algebraic number and so cannot be represented above $M$. In contrast $\sigma$ is carried above $M+1$ by taking its initial segment sufficiently far out in the pole chart. This proves failure of a price assignment based only on the full field and the odd labels for arbitrary cycles.

This test does **not** prove that these two classes are connected by continuation along a physical common zero curve, let alone along a closed loop of such a curve. A theorem controlling the actual orbit of the physical marked period could still overcome it. The example isolates why mere equality of two analytic functions and preservation of the odd labels do not justify the identification.


## NMX-9. Status and failures of the charge closure

The attempted proof was to continue the two real common walls across every history, charge all terminal mass by the price of its active characteristic, and use $4\pi$ as a strict upper bound. The compact cycle on the axial trace surface resolves a portion of the missing product continuation. NMX-2 does not identify higher winding coefficients with the two odd labels. The Green price in NMX-3 includes the full integral class, and NMX-4 compares it on real walls at the physical pole. NMX-5 and NMX-6 eliminate a positive limiting price on the indicated surfaces. These steps do not prove the required upper bound.

The first missing global step is a terminal charging theorem exhausting the zero-price mass. An active label can be a history label of even coefficient, and no argument here selects a single such label along every terminal path of the infinite surface. Several lifted punctures may approach their frontiers together, even at the same planar coordinate. A first inward surface can also have continuable return cuts. The simple Abel obstruction in NMX-7 needs its actual regular remainder and a true through-extension obstruction. Arbitrarily equating different cycles when they give the same field is contradicted at the level of this price by NMX-8. Synchronizing the actual pasts of the physical orbit is a separate question not settled by that example.

The distinction between the axial-element surface and the full opposite-profile surface in NRS-7 matters: no equality of the two is used. In the non-Green case, a proper exhaustion is still available but its boundary is an artificial cut and its Green heights need not have a finite limit. The ring test has real outgoing sources, not two sound-soft walls. The interval and homology arguments alone do not distinguish the prescribed plane from all possible added entire incidences. A mixed double-wall test such as R998 would change $H$ while retaining the possibility of a nontrivial period and genuine zero walls. No contradiction is being asserted from the existence of the period itself. The disk geometry is used essentially; the argument has not proved a corresponding global budget with general toroidal markings.

**INCOMPLETE — OPEN**. These are exploratory mathematical steps and countertests, with no request for independent verification of partial results.
