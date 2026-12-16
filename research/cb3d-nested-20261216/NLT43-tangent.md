# NLT43-1. At finite total charge, a comparable joint end has a unique rescaled graph and a non-atomic logarithmic slope

Use the genuine one-sheet axis-meeting normalized correspondence $\mathcal C$ of NNT42-1, **without the no-low-tie hypothesis**. Write $x=\phi(a), y=\phi(q)$, rotating $\phi$ so $\phi(-\bar a)=\overline{\phi(a)}$. Physical charged arcs thus have $y=\bar x$. Let
\[
   s_x=-\log|x|,\qquad s_y=-\log|y|,\qquad
   m=\min(s_x,s_y),\qquad \nu=-\Delta m .
\]
The potential convention is $-\Delta g=2\pi\delta_0$ for $g(z)=-\log|z|$. A Brownian law from a positive source means its unnormalized integral against that source. All sheets and coordinates refer to the true projected reduced components and not to duplicate presentations of a germ.

**Theorem.** Suppose $\nu(\mathcal C)<\infty$, allowing genuine ties down to arbitrarily small levels. Start Brownian motion on $\mathcal C$ from $\nu$, with law $\mu$. At a joint end where both projections reach the unit circle write
\[
                    b=\lim s_y/s_x .
\]
This limit exists in $[0,\infty]$ almost surely. On the part $0<b<\infty$, in logarithmic coordinates the curve becomes a single graph in every sufficiently small **fixed relative** neighborhood of the current pair along the final path, and
\[
                     \frac{d\log y}{d\log x}\longrightarrow b .       \tag{1}
\]
In particular no fixed $b\in(0,\infty)$ has positive terminal mass. Almost every path has a last tie in the sense that on some final segment the order is strict and fixed. The smaller Green projection on this segment has price one and the limiting ratio of the other Green value to it is strictly above one, possibly infinite.

The graph assertion concerns scaled ordinary neighborhoods, not a through-analytic physical continuation. It will be proved using both a weighted local area bound and the fact that a terminal output with positive price accounts for an entire atom of the conditional endpoint law of the other coordinate.

## 1. Compactness and exact potentials

First $m$ is bounded, and $\{m\ge c\}$ is compact for every $c>0$. Escape of just one physical coordinate while the other stays in a compact subset of $D$ is excluded by NNT42-1 §1. For both large, put $M=\max(|a|,|q|)$ and $N=\min(|a|,|q|)$. The two actual scattered terms on either determination are opposite spherical exponentials with a common choice of range. For the fixed compact source the squared range is $-a q+O(M+1)$. If $N/M$ is bounded below the product of the scattered terms is $O(1/M^2)$ by a common square root of $-a q$ with bounded residuals in the ranges. The two planes multiply to one, excluding a joint zero. Therefore every double escape sequence has $N/M\to0$. The individual upper bounds $\exp(C\sqrt{MN})$ on the scattered terms give $|\Re(a+q)|\le C\sqrt{MN}$ from the two pure planes. Hence
\[
                 H=-\Re(a^2+q^2)=M^2+o(M^2)
\]
on every such sequence. Also $s_x=\log|a|+O(1)$ at infinity and likewise for $q$, so sufficiently high $m$ has no ties. Take $c$ so large that $H>0$ and $m$ is harmonic on $\{m>c\}$. On that region $m-c-\epsilon H$ is harmonic, nonpositive on its finite boundary, and strictly negative on every escape sufficiently far out. This uses the compact-fiber assertion and local properness of the normalization in $D^2$. The maximum principle and then $\epsilon\downarrow0$ exclude $m>c$. A positive maximum on a whole component would also be impossible since each retained component contains a physical germ and the function is negative near infinity. This proves the claim.

The projections are time-changed disk Brownian motions, avoiding zero almost surely. Transience and compact escape follow as in NNT42-1 §1. Thus $m\to0$ at death, and $m$ is its own minimal source potential by bounded convergence on exhaustion. In particular all components have a nonzero source. Every projection has an interior limit or a circle limit. All bounded positive superharmonic functions $w\le C m$ used below are similarly their own minimal potentials, and
\[
                         (-\Delta w)(\mathcal C)\le C\nu(\mathcal C).
                                                                         \tag{2}
\]
Indeed for $p_t=\min(1,m/t)$ apply symmetry of Green potentials to
$\int p_t\,d(-\Delta w)=\int w\,d(-\Delta p_t)\le C\int p_t\,d\nu$
and let $t\downarrow0$. Consequently the measures for $m_c=\min(c s_x,s_y)$ are bounded in mass uniformly on every fixed positive compact range of $c$.

For a dying coordinate $x$ the price $r_x=\lim m/s_x$ exists $\mu$-a.s. Here is one detail for passing from compact sources in NGP40-01 to the present possibly noncompact finite $\nu$. Exhaust $\nu$ by compact restrictions $\nu_j$ with potentials $v_j$. In the path law from $\nu$, conditioned on a terminal segment of prescribed reverse age $s$ before the lifetime, the conditional probability of starting in the restriction is $v_j(Z_{\tau-s})/m(Z_{\tau-s})$. This is the reverse occupancy identity of NGP40-01 §1: conditioning on the current state and future after integrating $ds$ gives the ratio by the two occupation densities. It holds for almost every deterministic $s$ simultaneously for the countably many $j$. Use a countable dense set of these ages, recording a cemetery state and the known start when the age exceeds the lifetime. The reverse martingale convergence theorem gives limits $c_j$ at age zero with $c_j\uparrow1$ a.s., by conditional monotone convergence. For continuity from this dense set, the same bounded martingale upcrossing estimate on finite subsets of the dense set gives convergence there as $s\downarrow0$ and the ratios are continuous before death. On paths starting in $\nu_j$ the limit $c_j$ is positive a.s. by the conditional expectation identity. These paths have the compact-source limit of $v_j/s_x$ by NGP40-01. Division and exhaustion prove the asserted limit. Likewise for $y$. At least one price equals one at a joint end. This proves existence of $b$ there since $m=\min(s_x,s_y)$, including its extended values. At an ordinary end the dying coordinate has price one.

## 2. Angular disintegration and local area from potentials

Let $\beta=2\pi P_0$ be the disk-pole Brownian law. Consider all terminal lifts over its $x$ path, using the genuine reduced normalization. Distinct germs over a common terminal path have distinct terminal disk $y$ coordinates almost surely. Indeed use a common rational restart on local charts and the fiber product over $x$. The difference of the two $y$ functions is holomorphic and bounded, nonidentically zero on distinct branches since the analytic set is reduced. Its projection clock is finite if needed since a bounded planar Brownian motion cannot run for infinite variance time. Point polarity excludes terminal equality. This applies even if one of the prices is zero. Similarly on an individual lift the two disk end values are distinct unless $x=y$ identically, excluded by the real arcs. All comparisons use countably many restarts and charts.

Each lift list restricted to $r_x\ge1/j$ is finite almost surely, and its law from $\mu$ has weight $r_x\,d\beta$ per lift, as in NGP40-01 §2. The same proof applies here: occupancy in the $x$ clock is $2m$ times $x$ area on the curve and $2g$ times area in the pole law. Disintegrate with the identical future in projection during the last $h$ of $x$ lifetime on circle exits and divide by $h$. Fatou gives the integrable count bound for prices at least $1/j$, and the thresholded list allows dominated convergence since $m/s_x\le1$. Every eligible terminal path appears at all sufficiently small reverse ages. The same occupancy shows that all projected tail events null for $\beta$ have null preimage for $\mu$ on $x$-circle exits, including zero-price exits. Conversely a null terminal lift property for $\mu$ cannot fail for any actual lift over almost every $\beta$ path: disintegrate at ordinary times from $2m>0$ on all charts, and every lifted segment is present on a positive interval of reverse ages. In particular the price limits exist on these lists. None of this identifies a zero-price list with zero $\mu$ mass.

The finite unordered lists of endpoint and price data are deterministic functions of the terminal angle $\xi$ up to null sets. Indeed a test of a finite list is invariant under shortening the terminal Brownian path. Its probability from a disk point is bounded harmonic, and conditional expectation up to disk exit evaluates this function on the path. Its limit is the test itself and is also its Poisson boundary function at the terminal angle. Take countably many separating tests. Measurability of the lists follows by taking all ordinary lifts from countable restart charts and identifying those with a common final germ, as in NGP40-01.

Define a finite measure on the endpoint pairs from $\mu$ with $x$ ending on the circle. Its $x$ projection is absolutely continuous against $d\theta$ by the preceding null-set comparison. Disintegrate in this convention as $d\theta\,\kappa_\xi(d\eta)$ where the second coordinate can be interior. For a positive-price listed output $\eta$ the mass of its atom is exactly
\[
                              \kappa_\xi(\{\eta\})=r_x .             \tag{3}
\]
In fact the list accounting gives precisely this mass on the corresponding measurable graph, using thresholds and a finite-list ordering, and no duplicate positive or zero-price end with the same $\eta$ can occur. The last assertion is the distinctness argument on the common path, transported by the projected null-set comparison. Since the list is determined by the angle, it applies to the disintegration as stated, not only to individual sampled paths.

We need a local version of this identity. For any positive $w\le m$ as in (2), put
\[
                V_w(x)=\sum_{z:\,x(z)=x}w(z)
\]
counting projection multiplicities at regular values. This is an area-a.e. sum and
\[
 V_w=G_{\mathbb D}\big(x_*(-\Delta w)\big)-G_{\mathbb D}(\lambda_w) , \tag{4}
\]
where $\lambda_w$ is the law of interior $x$ endpoints from $-\Delta w$, and the kernel is normalized by $-\Delta G_{\mathbb D}(\cdot,p)=\delta_p$. To check (4), run the projected motion up to its possibly interior stop and continue it by ordinary disk motion there. Occupation before the stop is $2V_w$ by area change. Full occupation minus the continuation gives (4), with the time change preserving the Brownian law up to the stopping in its enlarged filtration. The Poisson sweep of the signed measure in (4), with ordinary probability Poisson kernels, is the law of circle $x$ endpoints from $-\Delta w$.

Here are the boundary estimates we use for (4). For every finite positive measure $\gamma$ in the disk, along $\beta$-a.e. path tending to $\xi$,
\[
 \frac{G_{\mathbb D}\gamma(x)}{s_x}
       \longrightarrow \frac{d\,{\rm sweep}(\gamma)}{d\theta}(\xi).
                                                                         \tag{5}
\]
This holds also for averages of $G_{\mathbb D}\gamma$ over disks in the local $\log x$ coordinate centered at the current point with radii at most $c s_x$, $c<1$, divided by the center value $s_x$. For compactly supported measures this is the elementary boundary expansion of the disk Green kernel. For general measures the error for a positive tail is controlled by
\[
   \beta\{\exists t:\ G_{\mathbb D}\gamma(X_t)>\epsilon g(X_t)\}
                           \le \gamma(\mathbb D)/\epsilon .
\]
Indeed for a regular compact set in that open superlevel, its equilibrium measure $e$ has potential at most one and the pole hitting mass in the convention of $\beta$ is $\int g\,de$. Compare this with $\epsilon^{-1}\int G_{\mathbb D}\gamma\,de$ by symmetry. Exhaust the open set by such compacts avoiding the pole. Use tails of arbitrarily small masses and monotone convergence of the swept densities. Positive tails in the disk averages are bounded by their center potentials by superharmonicity. This proves both versions, for all choices of radii along the path. The use of (4) only requires the disk averages, independent of versions at exceptional points. Also for any finite positive measure $\Lambda$,
\[
            \Lambda\{|\log(x'/x)|<c s_x\}=o(s_x)                     \tag{6}
\]
along the same typical path. In fact the Green kernel from the center has a positive lower bound in the indicated disk. The compact part eventually contributes nothing there and the tail potential divided by $s_x$ tends uniformly to zero as the tail is exhausted, as above.

If $w/m$ has a terminal limit $l$, then the law of the $x$-circle endpoints used for $w$ is the one from $\mu$ weighted by $l$. To verify this, in the $x$-projection clock integrate any bounded nonnegative terminal test on $x$-circle exits over the last $h$ units before death, normalized by $h$, first in the law from $-\Delta w$. At each current state the future test with that remaining lifetime restriction is the same in the two laws. The occupation identity therefore gives the statistic in the law from $\nu$, with integrand multiplied by $w/m$ at that state. Bounded convergence proves the assertion. The same proof applies when one wants the whole terminal lift test rather than the $x$ angle alone.

## 3. Sharp sheet budget in a small box

Fix a typical joint path of $\mu$ with $0<b<\infty$. Its endpoints are $\xi,\eta$, the Green ratio tends to $b$, and $r_x=\min(1,b)$, $r_y=\min(1,1/b)$ are positive. We will use estimates along both projected paths, which are valid by the terminal null-set transfer above. For every rational open arc $I$ and every rational $e>0$ let
\[
 h_I(y)=P1_{\partial\mathbb D\setminus I}(y),\qquad
                   w_{I,e}=\min(m,e h_I(y)),
\]
taking proper arcs of length below $2\pi$. These are bounded positive superharmonic with finite masses by (2). The terminal ratio $l=w_{I,e}/m$ tends to one on $x$-circle exits whenever $y$ ends in the disk or reaches the complementary open arc. On a circle output in $I$, $h_I(y)/s_y$ extends continuously to a strictly positive finite function in the interior of $I$ by the Poisson formula. Thus the ratio has a limit also there, using the price $r_y$ and interpreting it as one at $r_y=0$. Endpoints of rational arcs are null. Consequently the circle density for $V_m-V_{w_{I,e}}$ is at most
\[
                                \kappa_\xi(I).                        \tag{7}
\]
Use the averaged (5) for these differences and for the exchanged choices. There are only countably many tests.

Write $x_0,y_0$ for the moving pair, $s=s_x(x_0)$, $b_0=s_y(y_0)/s$. In any sequence of local boxes let
\[
             X=\frac{\log(x/x_0)}{s r},\qquad
             Y=\frac{\log(y/y_0)}{s r},
\]
where $r\downarrow0$ at an arbitrary rate. In every fixed bounded polydisk $|X|<A,\ |Y|<B$ the active fraction satisfies $m/s\to\min(1,b)$ uniformly and $s_y/s\to b$. For $I$ containing $\eta$ the test $h_I$ is bounded there by $C_I s_y$. Thus $m-w_{I,e}\ge s(r_x-o(1)-C'_I e)$. By area change and the disk averages from (4)–(7),
\[
 \limsup\int_{|X|<A,\ |Y|<B} dA_X
                   \le \pi A^2\,\frac{\kappa_\xi(I)}{r_x-C'_I e}.
\]
Here $dA_X=(i/2)dX\wedge d\bar X$ on the curve, so the left side counts every projected sheet. Take $e\downarrow0$ then $I$ decreasing to $\eta$, using (3). The exchanged argument is identical. We get
\[
 \limsup\int_{|X|<A,\ |Y|<B}dA_X\le\pi A^2,\qquad
 \limsup\int_{|X|<A,\ |Y|<B}dA_Y\le\pi B^2 .                         \tag{8}
\]
These are local area bounds and not pointwise bounds on the global degree of a fiber. The second bound uses the other projected path at its own clock and rescaling radius $r/b_0$.

## 4. Relative Green energy

In any smooth conformal parameter let $R=s_y/s_x$. For fixed $0<c<C<\infty$ the measure
\[
     d\Lambda=\mathbf 1_{\{c<R<C\}}
           \frac{|\nabla s_y-R\nabla s_x|^2}{s_x}\,dA
\]
is finite. Indeed it is the integral over $c<q<C$ of $-\Delta\min(q s_x,s_y)$ by coarea on the level $R=q$: the jump density is $s_x|\nabla R|$. Formula (2) bounds these masses. Critical levels can be omitted by Sard and coarea. This also follows by differentiation of a smooth integral of the scalar minima. Use countably many rational ranges covering all positive finite $b$.

Apply (6) to the $x$ projection of $\Lambda$ with radius $s/2$. Its mass in that entire strip of the curve is $o(s)$. Hence, as long as $r\downarrow0$ **sufficiently slowly** that $r^{-2}\Lambda\{|\log(x/x_0)|<s/2\}/s\to0$, on each fixed bounded polydisk
\[
   \int |dY-RdX|^2\longrightarrow0,\qquad
   \int |dY-bdX|^2\longrightarrow0.                                  \tag{9}
\]
Here the square means the conformal area norm of the indicated complex differential. The first limit is exactly the scaled measure estimate by the Cauchy–Riemann equations with real coefficient $R$. The second follows from (8) and $R\to b$ uniformly in the box. In particular if a sequence of shrinking radii is prescribed beforehand, one can ensure (9) at arbitrary sufficiently late times by taking a diagonal sequence. No regularity of $\psi$ on the terminal circle is used.

## 5. Recovering an unramified graph

Set $W=Y-bX$ in this section. This letter is a scaled coordinate, not the cosine column. Consider the positive measures $dA_X$ pushed from the scaled local curves to $(X,W)$ space. By (8) they have locally bounded mass. Every subsequential weak limit is a product
\[
                         dA_{\mathbb C}(X)\,d\sigma(W).
\]
Indeed apply Stokes to a compactly supported smooth product test $\varphi(X)\chi(W)dX$ on the normalization. The term containing $d\bar W\wedge dX$ tends to zero by (8)–(9). So does any term containing $dW\wedge dX$ (it vanishes identically). The remaining identity is $\int \partial_{\bar X}\varphi\,\chi\,dA_X\to0$. Conjugation and real tests give both distributional real derivatives zero in $X$ in the limit, which proves the product form. Supports in fixed boxes are compact in the unscaled normalization for each sufficiently late pair by local properness. From (8) the total mass of $\sigma$ is at most one.

In $(X,W)$ coordinates the analytic curve passes through $(0,0)$, and its area in a ball of radius $R$ there is at least $\pi R^2$. For reference the bound follows on the normalization from $\Delta |z|^2=4\,dA_{\rm curve}$ in the measure convention and $\Delta\log |z|\ge2\pi\delta_0$ for the holomorphic vector $z$ measured from a point on the curve. Integrate both on a regular sublevel $|z|<R$ and compare normal derivatives on its boundary, passing to arbitrary radii by approximation. It applies about any point with its ball relatively compact in the chart, with multiplicities counted. The area here is $dA_X+dA_W$ and the second summand tends to zero by (9). Taking closed balls in the limit yields $\sigma(\{|W|\le R\})\ge1$ for every $R>0$. Thus $\sigma=\delta_0$. The same lower area bound about any sequence of points in a fixed compact set with $|W|$ bounded below would contradict this convergence. Therefore every point in fixed compact boxes lies uniformly close to $W=0$.

For instance over $|X|<1$ the part $|W|<1$ is now proper over that disk, since it cannot cross the lateral wall $|W|=1$ even on the closed $X$ disk. Its finite degree is at least one by the center point and at most one by (8) on a smaller disk. There is no vertical component because the original projections are nonconstant. It is a single unramified analytic graph, with $W\to0$ uniformly and $W'(0)\to0$ by Cauchy. This proves (1) for the original final path: if it failed at a sequence of arbitrarily late times, take a subsequence with radii tending to zero slowly enough for (9), giving a contradiction.

More precisely, for some $r_*>0$ and all sufficiently late times, in
\[
 |\log(x/x_0)|<s r_*,\qquad
 |\log(y/y_0)-b\log(x/x_0)|<s r_*,
\]
the component with the current pair is the unique graph, without crossing the second lateral wall over that disk. Otherwise for each $r_j\downarrow0$ there would be arbitrarily late bad times for $r_j$. Pick one so late that the small-energy expression in §4 at radius $r_j$ is below $1/j$ and all centers tend to the indicated terminal values. The same compactness argument at those prescribed radii is a contradiction. This proves the stated fixed-relative-neighborhood claim.

## 6. Exclusion of atoms and of recurrent ties

The meromorphic differential quotient $D=(dy/y)/(dx/x)$ on each charged component is not identically a positive constant. If it were, on a regular real arc $y=\bar x$ one would have $d\log\bar x=b\,d\log x$ with $b>0$. Hence $d\arg x=0$ on that arc. This is impossible on a transverse physical charged arc since its charge is $2|d\arg x|$. Components interchanged under the physical symmetry have the same property.

For any fixed $b>0$, if $D$ is nonconstant, a Brownian motion on the component cannot have $D\to b$ with positive probability, by point polarity in the image clock. On a final bounded chart the image clock cannot be infinite and remain bounded. The exceptional zero set and poles are polar, or can be avoided after an ordinary restart. The case of any other constant is automatic. Thus (1) excludes atoms throughout $(0,\infty)$. In particular $b=1$ is null. A path having ties arbitrarily late would be joint with $b=1$, since at a tie both Green values equal $m\to0$. This proves eventual strict order and the terminal expansion assertion.

## Scope

The total mass hypothesis was used both for the occupation budget and for the integrability of the relative energy. It allows an unbounded active count at exceptional points and infinitely many low ties in the full set. The conclusion concerns almost every terminal path, not a tie-free ring. It does not by itself give a stationary law for iterating an active relation, rule out a zero opposite price or prove physical uniqueness. The intensity and no-atom steps use normalized projected charts and the true charged arcs. They are compatible with mixed examples as abstract Green assertions; compactness at the two large coordinates used the exact pure prescribed planes.
