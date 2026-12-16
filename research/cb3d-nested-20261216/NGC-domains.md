# N-GC. Compatible opposite domains and genuine interior products

Use the single- and two-disk settings of NDF-overlap.md. In particular $X$ is the first inward surface of **whole profiles** of NRS-7 or NTG-4. It omits nonphysical entrances. Write $X_f=X\setminus\{o\}$ where $o$ is the unique exterior pole. The finite physical exterior $E$ is also its unique lifted copy in $X_f$. Use $a=\pi(x),c=\pi(y)$ with the opposite signed meridian convention $a=\rho+iz,\ c=-\rho+iz$. At every step retain the entire prescribed half-sum $H$ and the cosine sign or the actual angular frame. A product continuation up to the frame group in the two-disk case does not collapse different angular marks of the solution.

## NGC-1. Two overlapping domains, neither required to be one-sheeted

Suppose $U,V\subset X_f$ are connected open sets containing $E$ and
\[
 D=U\cap V\ \text{is connected},\qquad
 x\in U,\ y\in V,\ \pi(x)=\pi(y) \ \Longrightarrow\ x=y .                \tag{1}
\]
Then the physical cosine sign class extends to $U\times V$ in the one-disk case, including its regular axis. In the two-disk case the full physical two-period frame extends up to its actual group on $U\times V$ off the projected diagonal. Both domains may have arbitrarily many sheets above their respective projections.

Indeed $D$ is one-sheeted by (1). The pairs $(U,D)$ and $(V,D)$ satisfy the nested product conditions of NDF-2. Thus we have actual products over $U\times D$ and $D\times V$ with agreement on $D^2$. Now fix a compact opposite path from an exterior anchor $Q$ to a desired point of $V$. Choose a connected tube around it with compact closure $L\subset V$. A first-coordinate path in $U$ can be subdivided using the open cover by $D$ and $U\setminus L$, since $U\cap L\subset D$. On $D$ use the already constructed $D\times V$ product. On a piece of $U\setminus L$ there is no projected collision with the opposite tube by (1). Continue by the same weighted mixed equation as in NDF-2,
\[
 Y_{ac}=\tfrac14\left(k^2+(a-c)^{-2}\right)Y,
\]
using the first trace at $Q$ and the starting second-variable trace on the tube. If the tube has several charts one uses a thin chain of abstract path charts and their incoming determinations. Reentry into $D$ gives the previously constructed product by agreement near $Q$ and continuation on the tube. For an opposite loop use a compact tube containing that loop. At an endpoint in $U\setminus D$, the final part after a transition from $D$ lies entirely off $L$. The return matrix of the opposite loop there continues from its permitted value on $D\times V$ along this final piece, since the entire loop is available, including a common neighborhood of its starting point. An endpoint in $D$ already has the product. As in NDF-2 this suffices for the frame class and handles overlapping path tubes, without requiring the projection of $V$ itself to be injective. The diagonal of this product is contained in the restored part $D^2$.

Here and below, the compatibility test for two such products $U_1\times V_1$ and $U_2\times V_2$ is useful. On a connected component of their overlap the classes agree if *either* corresponding component of $U_1\cap U_2$ or of $V_1\cap V_2$ meets $E$. In fact they agree as classes on the full initial cross where one point is exterior; continue this equality along the indicated overlap component. Removing the complex projected diagonal does not disconnect an open connected product. In the two-disk case the comparison is of entire frames by locally constant allowed transitions. A particular angular mark is transported through such a transition, not replaced.

## NGC-2. Every opposite-disk first inward pair in the true toroidal setting

For a toroidal $A$, let $K_+,K_-$ be the two disjoint signed disks. Define
\[
 W_+=X_f\setminus \pi^{-1}(K_-),\qquad
 W_-=X_f\setminus \pi^{-1}(K_+).
\]
Each is connected since it contains the exterior and all first inward continuations through the respective disk, every one attached by a true entrance. Their intersection is $E$ and equal projected points in the two sets are necessarily the same exterior lift. By NGC-1 both $W_+\times W_-$ and $W_-\times W_+$ carry the complete physical frame off the diagonal. This is true even when the two points are deep on different inward sheets and both escape weights of NDF-1 are small.

These two products attach compatibly to the whole product of NDF-2, including its fixed weighted version in NDF-5. For any admissible level $D_b=\{h_f>b\}$ of NDF-5 with $0<b<1$, $W_+\cap D_b$ and $W_-\cap D_b$ are connected. Indeed the conditional success path used in NDF-5 stays over its starting disk until its true first exit, after which the exterior suffices. Thus each such intersection connects to $E$. Apply the compatibility test to the two factors of each level product. The two opposite-disk products compare directly on $E^2$. We obtain one physical frame on the union
\[
  \mathcal O_f=\{h_f(x)+h_f(y)>1\}\ \cup\
         (W_+\times W_-)\ \cup\ (W_-\times W_+)                         \tag{2}
\]
off the diagonal. In particular the previous regular equality cut in the opposite disks is entirely removed. This statement does not require that two separately chosen marked homology classes agree on that cut.

### Regular companion throughout the projected opposite disks

The two-disk product here has a further feature. In the physical short and companion frame of NTG-4, the companion vanishing at the endpoint $L=0$ extends jointly over a neighborhood of the *closed* product $K_+\times K_-$. With the opposite ordering use the companion at $M=0$. The assertion concerns this particular companion and its ordinary local lift from the corresponding exterior approach. It is not an assertion of single-valuedness for every other mark.

Indeed with source $(u,h_0)$, the two squared endpoints are
\[
 L=(a-u-ih_0)(-c-u+ih_0),\qquad
 M=(a+u-ih_0)(-c+u+ih_0).
\]
On the slightly enlarged product of the two Jordan disks, $M$ and $L-M=-2u(a-c)$ are nonzero, after using the same compact off-axis source placement as NTG-4. Use the regular $L=0$ determination there, obtained in NTG-4 by the substitution of $\sqrt L\sin\theta$ in the vanishing cycle. The scalar ratio $L/M$ avoids $1,\infty$, and at $0$ the chosen germ is regular for either vanishing factor, including their intersection. More explicitly, the source parameter $u$ is positive and the product is contractible. The nonzero $M$ admits a logarithm there; the regular branch of the period can be continued from $L=0$ along the product without monodromy. To see the latter without treating an arbitrary branch at zero as regular, take the complement of the two factors $a=u+ih_0,\ c=-u+ih_0$. Its fundamental group is generated by the two coordinate meridians based close to their intersection. Each fixes the same regular cycle by its convergent local series. It therefore extends through both factors on continuation. Compact source integration is justified by the local regular charts with the signs continued in the source parameter as in NTG-4. One may use slightly enlarged disks containing the signed compact source support in their interiors. The companion thus gives a regular input in both variables even on pairs of singular inward histories. The other angular input need not be regular.

## NGC-3. Charge on (2)

Assume a finite Green function of $X$ at $o$ and the physical matching hypothesis, as in NDF-4. Take the normalized root curves of the actual frame over (2) continued from the physical charged germs, retaining their true marks and both lifts. Use the sources $\nu$ of mass $>4\pi$ and $m=\min(g(x),g(y))$ there. The local source curves, the bound $\nu\le-\Delta m$ and the reverse comparison N125 are unchanged. We use the actual Green function and not a replacement weight in this comparison.

For paths whose two projected limits avoid the true rims, the following additional class is covered by the same $2\pi$ per active side as NDF-4:

* A first lift dies over the open interior of a signed disk, and the second has an ordinary limit over the open interior of the **other** signed disk, with no lower bound on the latter's escape weight.

For the proof, synchronize starting points on a common first lift and take a common projected Brownian future of that lift. On a successful tail the active first point lies over one fixed disk. The other regular point over the opposite disk has a compact path to the fixed exterior coordinate $T$ in the opposite $W$ domain, whose projection stays a positive distance from the active limit. The full product in NGC-2 supplies the Goursat traces along this path. The two-root representation of NRS-3 therefore uses the actual common horizontal input at $T$. As in NTG-5, the angular companion appropriate at the active disk is regular there at $T$ and the coefficient of the other member is odd. Divide by that nonzero constant in each chart, retaining the entire regular correction and $H$. The joint companion observation above is consistent with this calculation; only the fixed-$T$ regularity is needed here. If one of two synchronized successes instead has an opposite limit in the original NDF-4 class, that side uses the very same common input and a possibly different compact opposite path. Nonconstant projective directions follow by continuation from the physical pressure as in NTG-5. The through-extension contradiction in NDF-4 and NRS-3 applies again, and N125 bounds repeated identical projected opposite germs. The sum of these allowances per side, *including* the original NDF-4 successes, is still at most $2\pi$.

Consequently a strictly positive amount of the real charge has to reach one of the following:

1. Some projected limit lies on a true rim. This includes nonphysical returns.
2. Both projections have ordinary lifts in the same open signed disk with $h_f(x)+h_f(y)=1$. These are locally extendible cuts, as in NDF-3 and NDF-5.
3. Both lifts die in the open interiors of **different** signed disks.

Indeed the two lifted projection clocks and their finite planar limits are controlled as in NDF-4. In the same open disk, the old strict domain applies, so simultaneous interior deaths cannot occur there. In different open disks the entire product applies. At regular distinct limiting points of the latter, a finite frame chart and local normalization prevent death at the interior point. In either case projected coincidence has probability zero by the polarity argument used before. Regular exterior limits and active open interior limits were already covered by NDF-4. This proves the list. The third event must be retained: a whole opposite product is not a proof that its two actual frontiers cannot be reached together.

## NGC-4. Independent variations of the first inward weights

The results of this section apply to **both topologies**. Use one open signed disk $K^\circ$ at a time, with $K$ its closure, and put $R=\pi^{-1}(K^\circ)$. For $x\in R$, $a=\pi(x)$, let $A_x$ be the subprobability exit measure of NDF-1, that is
\[
            A_x(g)=\mathbb E_a[g(B_\tau){\bf1}_{\mathcal A_x}] .
\]
Let $P_a$ be ordinary planar harmonic measure on $\partial K$. Thus $A_x\le P_a$. Let $f$ be bounded Borel with a positive lower bound, and
\[
        H_f(a)=P_a(f),\qquad h_f(x)=A_x(f)/H_f(a).
\]
For a bounded variation $\phi$ of $f$,
\[
        L_x\phi=\left.\frac d{dt}h_{f+t\phi}(x)\right|_{t=0}
        =\frac{A_x(\phi)-h_f(x)P_a(\phi)}{H_f(a)}.                    \tag{3}
\]
In particular the objects in (3) are genuine measures, not prescribed separately on different sheets. The derivative has this sign for the whole interval where the varying weight stays positive, since
\[
        h_{f+t\phi}(x)-h_f(x)
             =t L_x\phi\,\frac{H_f(a)}{H_{f+t\phi}(a)}.               \tag{4}
\]

**Finite interpolation.** At any finite set of points $x_i$ of distinct projections with $h_f(x_i)<1$, the first variations $L_{x_i}$ are linearly independent. It suffices to allow real smooth variations supported on the genuine analytic entrance arcs. In fact, for each inward component containing one of the selected points, one can choose in advance just one open arc of its genuine entrances, and allow variations on the union of these arcs. Consequently any prescribed finite first variations can be attained there. Small changes of the finite list of weight values can also be attained exactly by the finite-dimensional inverse function theorem.

To prove this let $G_R(x,z)$ be the positive minimal Green kernel with $-\Delta_z G_R=2\pi\delta_x$ on a connected component of $R$, using zero on all other components. It exists by Green exhaustion since
\[
                      G_R(x,z)\le G_K(a,\pi z),                     \tag{5}
\]
where $G_K$ is the ordinary Dirichlet Green kernel on $K^\circ$ with the same normalization. Indeed the right side is positive superharmonic with a pole of coefficient one at $x$ and possibly further poles, and comparison works on every finite exhaustion. On a compact subarc of a genuine entrance the lifted Green kernel has zero boundary values by (5), smooth harmonic continuation by local reflection across that analytic arc, and outgoing normal derivative $-2\pi$ times the density of $A_x$. Here the normal points out of $K^\circ$.

For clarity, the density assertion is local even for a nonproper surface. If a smooth boundary function is supported inside the arc, extend it to a smooth function $b$ supported in a small collar on that lift up to this arc. Apply the stopped Brownian formula in that collar and on the rest of $R$:
\[
                  A_x(b)= b(x)+\frac1{2\pi}
                                      \int_R G_R(x,z)\Delta b(z)\,dA_z .
\]
The projected clock is bounded by first exit from the bounded smooth disk and has finite expectation. The terminal value of $b$ is zero unless there is genuine exit in its collar, by compact containment of the other part of its support and regularity of the entrance. Green occupation on an exhaustion and bounded convergence therefore justify the formula. Integrating by parts gives the stated density. The same identity holds on the projected disk for $P_a$.

Suppose $\sum_i t_i L_{x_i}=0$ on the selected arcs. On any participating inward component the function
\[
   \Psi(z)=\sum_i\frac{t_i}{H_f(a_i)}
          \big\{G_R(x_i,z)-h_f(x_i)G_K(a_i,\pi z)\big\},
                         \qquad a_i=\pi(x_i),                         \tag{6}
\]
where the indices use the given signed disk, then has zero Dirichlet and normal traces on its selected arc. The other signed disk, if present, has separate boundary measures. By zero Cauchy data and harmonic continuation, (6) is zero throughout the component away from the preimages of the finitely many $a_i$. Those preimages are closed discrete on the surface; deleting them does not disconnect the component. Comparing the logarithmic coefficient at $z=x_i$ gives
\[
                        \frac{t_i}{H_f(a_i)}(1-h_f(x_i))=0.
\]
The distinctness of the projections is used exactly here. This proves the assertion. In particular no nonanalytic part of the physical rim is needed to vary the weights at a regular overlap cut.

**Complete finite test at coincident projections.** If all genuine entrance arcs are allowed and repeated projections occur, the same proof gives the exact possible finite dependencies. Combine repeated identical points. For each projected value $a$, put $B_a=\sum_{\pi x_i=a} t_i h_f(x_i)$. At every point $z$ over $a$ the coefficient comparison gives $t_z=B_a$, where $t_z=0$ on unselected points. Thus a nonzero combination at $a$ requires the *entire* fiber to be selected, all coefficients equal, and $\sum_{\pi x=a} h_f(x)=1$. Conversely when that sum is one, (1) of NDF-1 and the strictly positive density change imply that exactly one lift succeeds almost surely. It follows that $\sum_{\pi x=a} A_x=P_a$ as measures and $\sum_{\pi x=a} L_x=0$. This supplies precisely the indicated dependencies.

## NGC-5. Uniform variation on accessible compact sets

A simultaneous version applies to compact sets, with a concrete access requirement. In each signed disk let $C$ be a compact subset of $R$ on which $h_f<1$. Suppose it lies in a finite union of pairwise disjoint relatively compact smooth open regions $J_j$ of $R$, projecting injectively on the union of their closures. Suppose every boundary component of these regions can be joined to a genuine entrance in
\[
                          R\setminus\pi^{-1}\pi(C) ,
\]
with only the final point on the entrance. Then there exists a common smooth variation $\phi$ supported on genuine entrance arcs such that
\[
                           \inf_{x\in C} L_x\phi>0.                   \tag{7}
\]
For example this applies to sufficiently small closed disk neighborhoods of finitely many points of distinct projection and of weight less than one. Join their surrounding circles to entrances by paths avoiding the discrete full fibers of the centers, then shrink the closed disks inside these circles. Another application is a compact set contained in one lifted Jordan disk with a path from its boundary to an entrance avoiding the full projected compact set. The access condition concerns the *full* preimage, not just the chosen copy.

Here is a proof. The functions $x\mapsto L_x\phi$ are continuous on $C$. If their linear span misses the open positive cone in $C(C,\mathbb R)$, separation and the representation of positive linear functionals give a nonzero positive finite measure $\gamma$ on $C$ annihilating all these functions. Replace the sum in (6) by integration with respect to $\gamma$. This defines a locally integrable function on $R$, harmonic off $\pi^{-1}\pi(C)$. Local integrability follows by (5) and the integrability of the planar logarithmic kernel on compact charts uniformly for compactly varying poles. The two zero Cauchy data hold on all genuine entrance arcs. The normal derivative calculation is justified uniformly in the compact family of poles by (5) and local harmonic reflection estimates on smaller arcs, or by the collar test used above. Thus the potential vanishes in a neighborhood of every $\partial J_j$ by the access assumption and harmonic continuation. Its distributional negative Laplacian in the union of the regions is precisely
\[
                       2\pi\,\frac{1-h_f(x)}{H_f(\pi x)}\,d\gamma(x)
\]
by injectivity there. Integrate against a smooth cutoff equal to one on the interiors away from the boundary collars and changing only where the potential is zero. The displayed positive measure must have mass zero. This contradicts $h_f<1$ on $C$ and proves (7). The two physical signed disks use disjoint boundary arcs, so their variations can be added.

### Agreement under weight changes

For a fixed pair $x,y$ suppose a continuous path of bounded boundary weights, continuous in supremum norm locally bounded away from zero, satisfies $h_f(x)+h_f(y)>1$ throughout the path. The resulting product sign or frame **germs** there agree. In fact at any one parameter choose thresholds for the two weights strictly below the respective values, adding to one, and compact paths from the points to the exterior within the corresponding strict levels. These paths retain a strict margin for close parameters by the uniform estimate from (3)–(4). The same physical cross is used, hence the product comparison along these paths fixes the class for those nearby parameters. If needed, detour projected coincidences within the common open product away from the diagonal. This proves local constancy and then agreement along the path.

In particular, given any compact family of ordinary equality pairs whose endpoints are contained in sets satisfying (7), one small perturbation of $f$ puts the entire family strictly into a new physical product. Both weights increase in open neighborhoods of the chosen endpoint sets along the interpolating segment, by (4) and continuity. Thus at every old strict point in these neighborhoods the new class agrees with the original. At the equality pairs of distinct projections this is the same local through-extension as in NDF-3. The argument applies also to compact subpaths just beyond these cuts on which the raised inequality remains strict. This is a local comparison on prescribed neighborhoods. No assertion that *all* weighted domains have a single mark on each disconnected pairwise overlap is needed or implied.


## NGC-6. The all-weight cut at a completely analytic rim

This section concerns a signed disk $K$ whose **whole physical rim is analytic**. It does not assume simplicity of the interior projection. It applies independently to either signed disk in the two-disk situation. The complete collar in the true lift belongs to a single component of $R=\pi^{-1}(K^\circ)$, and every inward point connects to this collar by construction. Thus $R$ is connected. For fixed $x\in R$ the two measures $A_x,P_a$ of NGC-4 have positive analytic densities on the rim, denoted $A_x(t),P_a(t)$ in arclength. Indeed the Dirichlet Green functions are positive in the interior and extend by local harmonic reflection at every point, with strictly signed boundary normal derivatives. Also if $h(x)<1$, then
\[
                        0<A_x(t)<P_a(t)                               \tag{8}
\]
at every true rim point. The difference in (5) is nonnegative and harmonic in a true collar chosen away from the projected pole, and vanishes at the true rim. It is nonzero somewhere in the collar since the integral of the density difference is $1-h(x)>0$. The strict boundary derivative follows from the boundary point lemma. The density kernels are jointly continuous, with derivatives in $x$ on compact interior charts, by the same collar estimates and interior harmonicity. These statements do not extend the profile field itself across a different projected return.

For two interior lifts $x,y$ of this disk with $a=\pi(x)\ne c=\pi(y)$, put
\[
 S(x,y)=\sup_{0<\inf f\le\sup f<\infty}\{h_f(x)+h_f(y)\}.
\]
Then $S$ is continuous on interior product charts, the supremum is attained in the extended class of nonzero finite positive measures on the true rim, and one can choose a maximizing measure supported at **at most two points**. The extended definition is $h_\Lambda(x)=\int A_x\,d\Lambda/\int P_a\,d\Lambda$. Normalizing measures to mass one gives compactness and continuity, and smooth positive densities are weakly dense. To see the two-point assertion first fix the value $m=\int P_c\,d\Lambda/\int P_a\,d\Lambda$ of one maximizer. With $d\eta=P_a\,d\Lambda/\int P_a\,d\Lambda$, maximize the integral of
\[
                          A_x/P_a + A_y/(mP_a)
\]
among probabilities with mean $m$ of $P_c/P_a$. The possible pairs of means form the compact convex hull of the image of the rim under this pair of scalar functions, with the constrained coordinate first. At an upper boundary point of this hull, a supporting line gives either a single extreme point or a segment with extreme endpoints. These are attained on the original compact image. A mixture of the two endpoints gives the required maximizer, including a vertical supporting line.

There is a stronger property at an ordinary optimal cut $S(x,y)=1$. **Every** maximizing probability is supported at finitely many genuine entrances. Indeed both $h(x)$ and $h(y)$ are strictly below one, since otherwise the other positive weight would give a sum bigger than one. For any maximizer $\Lambda$ of mass one put $u=h_\Lambda(x)$, $v=h_\Lambda(y)$ and $B_x=\int P_a\,d\Lambda,\ B_y=\int P_c\,d\Lambda$. Both $u,v$ are in $(0,1)$ by (8). The variation towards a point mass at $t$ gives
\[
                 \frac{A_x(t)-uP_a(t)}{B_x}
                  +\frac{A_y(t)-vP_c(t)}{B_y}\ \le\ 0.                \tag{9}
\]
The integral against $\Lambda$ vanishes, so its support lies in the zero set. The analytic left side cannot vanish identically: the same Green argument as (6) would give logarithmic coefficient $(1-u)/B_x\ne0$ at $x$. Compactness and real analyticity of the whole rim prove finiteness.

### Support entrances of a finite atomic weight

Let $\Lambda$ be any such optimizing probability. For $0<b<1$ every point in $R$ with $h_\Lambda>b$ can be joined in this strict set to a **support entrance of $\Lambda$**, with the endpoint interpreted by its true collar. Two details are needed because a Poisson kernel with a point pole need not be bounded at the projected rim and a ratio need not tend to one at other entrances.

First, in the true collar near a support point $t_0$ one has $h_\Lambda\to1$. More precisely in sufficiently small physical collars
\[
              0\le P_a(t)-A_x(t)\le C\,d(a),\qquad
              P_a(t)\ \ge\ c_0\,d(a)/|a-t|^2,                          \tag{10}
\]
where $x$ is the genuine collar lift, $d(a)$ is distance to the rim, and $t$ ranges over the rim. For the planar estimate use a conformal disk coordinate of the smooth analytic Jordan domain, extended regularly across the rim by reflection and compactness, and the disk Poisson kernel. For the first estimate the difference $G_K(a,\pi z)-G_R(x,z)$ is nonnegative harmonic in the true collar, regular through its coinciding poles and zero at the outer rim. On a fixed inner collar edge it is bounded above by $G_K(a,\pi z)\le C d(a)$ when $a$ is in a thinner outer collar. The maximum principle and the reflected boundary derivative estimate on smaller charts give (10). The same proof gives a uniform version: for any weights $f_j\,dt$ converging weakly as probabilities to $\Lambda$, and any $b<1$, there is a fixed true neighborhood of $t_0$ on the inward side where $h_{f_j}>b$ for all large $j$. In fact choose a small rim interval of radius $\delta$ about $t_0$, so its mass stays bounded below. The denominator is at least $c\,d(a)\delta^{-2}$ for $|a-t_0|<\delta$, whereas the numerator of $1-h_{f_j}$ is bounded by $C\,d(a)$. Shrink $\delta$.

Second, outside small **true** neighborhoods of all the support entrances,
\[
                            A_z(t_0)\le C h(z)                        \tag{11}
\]
for each support point. To see this take a half disk in a flattened true entrance collar about $t_0$ disjoint from the permitted locations of the pole $z$ on the surface. This exclusion concerns the actual lift; other projected copies do not give poles in the half disk. The positive harmonic function $G_R(z,\cdot)$ vanishes on its straight edge. Its inward normal derivative at the center is bounded by a constant times the integral of its inward normal derivative on a fixed smaller edge. Indeed the half-disk Poisson formula from the semicircle after odd reflection has inward derivative kernel at a real $t$ proportional to $(1-t^2)\Im \zeta/|\zeta-t|^4$ in unit half-disk coordinates, uniformly comparable for $|t|\le1/2$ at all points $\zeta$ of the upper semicircle. The integrated derivative is at most $2\pi h(z)$ with the corresponding arclength. This proves (11).

Now $\Phi=\int (A_z(t)-bP_{\pi z}(t))d\Lambda(t)$ is harmonic in $R$, is positive at the chosen point, and is bounded above by $C h$ away from the support neighborhoods by (11). Choose these neighborhoods so that the true inward collars there are entirely in $h_\Lambda>b$, using (10). A connected positive component of $\Phi$ avoiding them would carry a bounded positive harmonic function $\Phi$ with zero limit almost surely at its Brownian lifetime. Indeed at an interior boundary the value is zero. At an inward death before genuine exit $h\to0$ by NDF-1; at a genuine exit outside these neighborhoods the finitely many ordinary $P_{\pi z}(t)$ tend to zero, and $0\le A_z(t)\le P_{\pi z}(t)$. Localization and bounded convergence contradict its positive starting value. Hence the positive component meets a support neighborhood and the desired joining path follows. This argument does not postulate a physical exterior extension of the atomic ratio at every rim point.

## NGC-7. Passage through the optimized regular cut, including varying histories

Assume $S(x_*,y_*)=1$ with $x_*,y_*$ over the open disk in NGC-6 and $a_*=\pi(x_*)\ne c_*=\pi(y_*)$. Consider all the product charts of NDF-5, with arbitrary positive bounded weights $f$ bounded away from zero individually, on their strict parts $h_f(x)+h_f(y)>1$. Then near $(x_*,y_*)$ every such physical sign or frame **class** is supplied by a finite list of physical products each extending through an entire neighborhood of the pair. The assertion is for these weighted product charts; it does not include an arbitrary returned period having no such representation.

Here are the details. For a limiting maximizing probability $\Lambda$, write $b=h_\Lambda(x_*),\ d=h_\Lambda(y_*)$. Both are strictly between zero and one, $b+d=1$. By exchanging coordinates arrange $b\le d$. The function $h_\Lambda$ obeys the fiber sum bound pointwise over $R$: the density inequalities for each finite set of lifts follow from the joint exit argument by continuity in the rim variable, and one then takes the supremum over finite subsets. Moreover it is a nonconstant ratio of positive harmonic functions on $R$. If it were constant, the approach to a support entrance would give value one, excluded by (8). At $x_*$ the numerator of $h_\Lambda-b$ is a nonconstant real harmonic function with a zero. In a small local coordinate it is $\Re u^m$ for a positive integer $m$; use the analogous form at $y_*$.

Take disjoint projected endpoint disks in these coordinates. From each center choose a rising arc to the middle of any positive sector on its disk circle, then a compact path on the strict level to a support entrance as in NGC-6, continuing a little into $E$. Keep the portion after the chosen circle a positive distance from the threshold up to the true support collar. The two paths, except at the initial endpoints, have weights strictly greater than $b,d$ respectively, with the obvious value one on the true exterior. By the fiber inequality their equal projections across the paths are necessarily equal lifts, since the initial projections are distinct. The second path also has no competing lift on itself. Therefore the first path union the second, and the second path alone, admit nested small open neighborhoods satisfying (1), after adjoining the entire exterior. The compactness and local injectivity justification is the one in NDF-3. These neighborhoods can include smaller full disks about the starting centers. There are just finitely many sector choices. NGC-1 supplies the associated product classes extending through the limiting pair. If the disk circles initially used to choose sectors are larger than the final starting neighborhoods, keep a thin tube along the selected radial arc to the circle.

To check agreement with approaching weights, it is convenient to fix smaller start circles lying in the full endpoint neighborhoods for each sector choice, and to keep a narrow tube on the radial arc out to the old circle. Intersect the finitely many starting disks so the smaller radii work for all choices. For probability densities $f_j\,dt$ converging weakly to $\Lambda$, $h_{f_j}$ tends to $h_\Lambda$ with first derivatives on fixed compact interior charts, by continuity of the kernels and interior harmonic estimates. The strict parts of the chosen rising paths from the smaller circles to the support entrances retain a uniform positive gap for large $j$ by (10) and compactness.

Suppose $(x_j,y_j)\to(x_*,y_*)$ and $h_{f_j}(x_j)+h_{f_j}(y_j)>1$. Choose thresholds $b_j,d_j$ summing to one, each strictly below the corresponding value at the pair and tending to $b,d$. From $x_j$ there is a path on the strict level to a point of the smaller circle: the positive component of the harmonic numerator of $h_{f_j}-b_j$ cannot be trapped inside the disk by the maximum principle. One can continue along that circle to the fixed middle of a limiting positive sector without losing strictness. Indeed on the limiting circle the zeros of the numerator are simple. The nearby numerators converge in $C^1$ on the circle and therefore have the same ordered simple crossings, with each positive interval containing the chosen middle point. The same applies at $y_j$. Take the product chart of the corresponding sector choices. These two compact paths to the exterior are simultaneously contained in the respective factors of that chart and of the strict level product for $f_j$. In using the NDF nested product with thresholds $b_j,d_j$, either order is allowed even if the limiting two thresholds coincide. The two classes therefore agree near the pair by the initial cross and continuation, avoiding the diagonal. This is an actual comparison of germs, not just a comparison of limiting values.

Finally these agreement tests use open bounds on a neighborhood of the limiting probability in the weak topology: the compact $C^1$ bounds, positive collar masses in (10), and the finite strict gaps. The threshold choices are near $b,d$ on sufficiently small product and probability neighborhoods. The set of maximizing probabilities at the limiting pair is compact by NGC-6. Take a finite subcover of the probability neighborhoods and a common smaller product disk. All possible strict weighted charts close enough to the pair are covered, since otherwise a sequence of normalized densities would have a weak limit with value at least one, hence a maximizing probability outside the cover. This proves the finite local assertion.

On a path of the lifted solution which near this limiting pair is always supplied by one of the strict weighted product classes, including transitions made by equality of germs, this excludes a singular death of the solution at the cut. Indeed the finitely many classes extend to the same small product disk, where coinciding classes as germs agree everywhere by the identity theorem. A chosen analytic solution marking in a fixed class also has ordinary continuation throughout that disk, with no diagonal there. This conclusion does not identify distinct angular markings or extend the strict weighted domain globally. The newly reached germ on the low side need not itself be available on any strict weighted product.


## NGC-8. Why all positive weights alone need not restore every ordinary pair

This is a test of the geometry of escape probabilities only. Take the unit disk in the plane, two distinct interior points $p,q$, and the cyclic cover
\[
                          w^n=\frac{a-p}{a-q},\qquad n\ge3 .
\]
Equivalently use the rational projection $a=(q w^n-p)/(w^n-1)$ on the $w$ sphere. Remove the branch points $w=0,\infty$ and take the inverse image of the open unit disk. It is connected because the cyclic monodromy about $p$ is transitive. Its compact border has $n$ smooth circles, each projecting once to the unit circle, since the winding of $(a-p)/(a-q)$ around the rim is zero. Glue the true planar exterior to just one of these collar circles, omitting the other rim points. This gives an unramified model with one exterior, a full distinguished entrance and many inward lifts. It has a Green function by the multiple-lift argument of NRS-7.

For a lift $x$ the probability measure $A_x$ is the projected exit measure on the chosen rim. The two removed interior points are polar. Consequently the exit kernels near $w=0$ and $\infty$ are those of the smooth bordered surface with these points filled. At either filled point the cyclic rotations fix the point and permute the $n$ rims transitively while leaving the projection invariant. Their projected measures are therefore all equal. Their sum is the projected disk harmonic measure, by harmonic pullback or by stopped conformal Brownian motion. Thus the density ratio $A_x(t)/P_{\pi(x)}(t)$ tends to $1/n$ uniformly on the rim as $x$ approaches either of these points. The uniformity follows from smooth Green kernel regularity in separate compact interior and boundary collars, and strict positivity of the projected Poisson density there.

For ordinary lifts $x,y$ sufficiently near the two removed points, with distinct projections, **all** positive weights therefore give $h_f(x)+h_f(y)\le 2/n+o(1)<1$. This supplies an open region missed by every escape weight despite full entrance analyticity. It does not show that physical first inward profiles realize this cover, satisfy the true kernel moments there, or have a matching pair. More generally the local and optimized cut results give no solution to the problem of proceeding from the extended charts through an entire low region, or of controlling nonphysical rim loss and genuine simultaneous deaths. They do not yield a pure-only contradiction against the actual mixed tests. The stage remains open.
