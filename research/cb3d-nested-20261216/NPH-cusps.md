# NPH. Fixed angular intersection at an isolated toroidal cusp

Use the actual hypothetical physical match, isolated pair $u,v$ and marked normalization $S$ of NMQ-transport.md. This note uses N151–N152. It does not assume finite growth of the field at the punctures. Write
\[
     x=\frac{a-u}{a-v}, \qquad y=\frac{c-u}{c-v},\qquad w=x/y,\qquad
                    \ell=\log w .
\]
Here $x,y$ omit $0,1,\infty$, $w$ omits $0,\infty$, and $\ell$ is the single-valued logarithm fixed by the real outer arc. The condition $x\to1$ means $a\to\infty$. By N152 and NMQ-3 the map $(x,y)$ from $S$ is proper into $(\mathbb C^*)^2$, including above its formerly deleted lines $x=1$ or $y=1$ where there are no points. In fact a compact annulus in each coordinate excludes the finite punctures in $a,c$, and N152 then also excludes escape to infinity in either. The point of the following argument is that the inverse images used in a comparison can be kept in **one component with one fixed nonzero angular intersection**, despite possible infinite branching.

## NPH-1. Existence of components with a fixed intersection and no ordinary lateral exit

Fix a bounded open annulus $A=\{r<|x|<R\}$ with $0<r<1<R$. Write $\zeta=w$ at the $0$ cusp and $\zeta=1/w$ at the $\infty$ cusp. At either take $0<\delta<1$ sufficiently small. The cycle vanishing at that cusp is the doubled arc between the colliding branch points. Its unsigned intersection $m$ with the transported primitive physical cycle is constant on each connected component of $\{0<|\zeta|<\delta\}$. In a cusp frame obtained with bounded sectors one circuit about the cusp acts by adding twice the short cycle to its complement, up to a common sign. Consequently $m$ is exactly the absolute coefficient on the complement. It is nonzero: in the initial basis the physical cycle was the doubled arc between $w,1$, and the other two possible colliding arcs in the scaled four-point sphere have odd intersection with it. This persists modulo two under transport of labeled points. The sign of the square root of the common scale does not affect $m$.

For one or both cusps there are components with $m$ arbitrarily large meeting the ordinary annulus. For each such component with $m$ sufficiently large, and each component $V$ of its intersection with $\{x\in A\}$,
\[
     \partial_S V\ \subset\ \{|x|=r\}\cup\{|x|=R\}.                    \tag{1}
\]
In particular there is no exit through $|\zeta|=\delta$, nor through $x=1$ at an interior point of $S$.

For existence, take any small open ordinary patch in $A$ with compact closure away from $1$. By NMQ-5 there are points escaping compact subsets of $S$ over this patch with the bounded modular coordinate $h$ tending to a point of the unit circle with irrational angle in units of $\pi$. Passing to a subsequence, $y$ tends to $0$ or $\infty$ by properness. To see that $m$ tends to infinity along a subsequence, use the reference periods of NMQ-4. In the local basis at the approaching cusp let $\tau_0$ be the positively oriented ratio of complement to shrinking periods. On finitely many bounded sectors $\Im\tau_0\to+\infty$. Indeed after interchanging the two colliding labels the scaled holomorphic-period integral on the short contour tends to a nonzero constant after the common rescaling. The other has a logarithm with increment twice the short period. This follows directly by scaling the small interval in the short integral, and on the other integrating $1/\sqrt{s(s-\zeta)}$ times a regular nonzero factor between a moving endpoint and a fixed small cutoff. The leading term has a nonzero logarithm, the regular remainder after division by the short period stays bounded, and the sign is fixed by positivity of the period area. A common sign or scaling has no effect on the ratio. Equivalently these are precisely the local logarithms of N149 with the holomorphic elliptic differential in place of the cosine differential.

The transported ratio is $(a_0\tau_0+b_0)/(c_0\tau_0+d_0)$ with integral determinant one and $|c_0|=m$. Its distance from $a_0/c_0$ is at most $1/(m^2\Im\tau_0)$. Thus bounded $m$ could give only finitely many possible limits of $h=\exp(\pi i\tau)$, all of rational angle. This proves existence. On $|\zeta|=\delta$ over $r\le|x|\le R$ the two coordinates lie in a compact part of $(\mathbb C^*)^2$, so the marks are bounded by properness and NMQ-3. For $m$ above this bound the cusp circle is inaccessible. This proves (1).

## NPH-2. Infinite multiplicity over one annulus in each of these components

For each nonempty $V$ in NPH-1, over every $x\in A$ outside a polar exception the projection $x:V\to A$ has infinitely many distinct preimages. These preimages must leave every compact subset along a subsequence, and then $\zeta\to0$. The corresponding modular limits all have the **same** rational angle on this component. Indeed the monodromy in the cusp changes the complement only by a short-cycle multiple and an overall sign, so in the preceding fractional linear description $a_0/c_0$ is unchanged modulo the even translations in the physical ratio.

Use Brownian motion on $S$ from a point of $V$, and stop at exit from the annulus in the $x$ projection. The $x$ clock gives ordinary planar Brownian motion up to this exit, by NMQ-5 and (1). It cannot die before that time, since the unstopped clock is infinite almost surely. The assertion on clocks holds from any regular start in $V$: the proof in NMQ-5 uses a nonconstant bounded map on the full normalization, compact escape and polarity of the omitted points, all independent of that start. The countable set of critical values of $x$ is avoided almost surely when starting at a regular value. Outside this set the sample path has a unique lift from a specified preimage for as long as the lift exists, by local inversion. Thus a *single* ordinary planar Brownian path in the annulus can be lifted almost surely from any finite list of starting preimages until annular exit. To formalize this use the planar marginal from the path started at each preimage. Lift existence has probability one for that marginal and is a property of the planar path by local inversion, tested on a countable exhaustion by coordinate disks. Intersect the finitely many probability-one events. Distinct lifts stay distinct by uniqueness backwards at all regular values.

Let $N(t)$ count points of the fiber above $t\in A$ in $V$, with local multiplicity. For every integer $j$ achieved as a lower bound on one fiber, the same lower bound holds on regular fibers near that fiber by the local power parametrizations. The set $\{N<j\}$ is relatively closed. It is polar: otherwise it contains a compact nonpolar target, which planar Brownian motion from a regular value with $j$ lifts can hit with positive probability before exit from the connected annulus. The lifts remain distinct, a contradiction. Here the hitting assertion follows from the local logarithmic-energy argument of NMQ-5 in an interior disk and a positive-probability approach to that disk inside the annulus. In detail one may take a sufficiently small disk with a nonpolar part of the compact target inside a much smaller concentric disk. A bounded logarithmic potential of a probability supported on this part, as constructed in NMQ-5, has a strictly larger value close to the support than on the large disk boundary. Optional stopping gives the claimed positive hitting probability.

If $N$ is unbounded this proves the result, since countable unions of polar sets are polar and local orders are finite. Suppose instead its maximum is $d<\infty$. On the open set $G=\{N=d\}$ the projection is locally a finite proper covering with ramification. Indeed the inverse disks about the finitely many preimages account for all $d$ nearby points with multiplicity. Hence
\[
                       P(t)=\prod_{b\in V:\ x(b)=t}\zeta(b)
\]
is bounded holomorphic on $G$, with powers counted by multiplicity. It has a single-valued holomorphic logarithm there obtained by summing the corresponding $\ell$ or $-\ell$. Symmetric sums and products remain holomorphic through ramification by the local power coordinates.

The complement of $G$ is relatively closed polar, so $P$ extends holomorphically across it. One elementary justification is that the orthogonal and distance projections of a compact polar set to a line have zero length. Otherwise a probability of finite logarithmic energy on a positive-length compact projection can be lifted to the original compact set with no increase of the singular energy, since the projections are Lipschitz. Such a lift follows, for example, by approximating the probability by finite supported measures, choosing preimages and taking a weak limit. For removability on a compact subrectangle with sides missing the polar set, cover the compact polar set in the rectangle with disks of total radii arbitrarily small: positive one-dimensional Hausdorff content would give a probability with linear ball bounds and thus finite logarithmic energy by the elementary dyadic mass-distribution argument. To spell this out, in a bounded enclosing square use a finite dyadic tree down to level $n$, pruning boxes not meeting the set. Assign each remaining box the lesser of its side length and the sum of its children's assignments, using side length at the last level. Positive Hausdorff content bounds the root assignment below, since the minimizing cut covers the set. Send that mass down the tree within the assigned capacities and take weak limits of the measures supported on terminal pieces. A ball of radius $r$ is covered by a bounded number of boxes with side between $r$ and $2r$, yielding the linear bound, also after a slight enlargement before passing to the limit. Thus the disk cover exists. Integrating the bounded holomorphic function around the outer rectangle with the covering disks excised shows by the Cauchy formula that the outer integral gives its extension, since inner boundary contributions tend to zero at each fixed regular point. One may take the union of finitely many slightly enlarged disks inside the rectangle so its boundary avoids the polar set. This proves removability without an assumption about smoothness of the exceptional set.

As $t\to1$ on $G$ every factor $\zeta$ tends to zero, uniformly over the fiber, since $x=1$ is omitted and (1) and properness exclude a compact subsequential value in the cusp away from its tip. The extension has a zero at $1$ but is not identically zero. A sufficiently small circle about $1$ missing the exceptional set exists by the zero-length distance projection. Its winding for $P$ is positive by the argument principle and zero by the single-valued logarithm, a contradiction. This proves the claimed infinite valence in each of the fixed components.

## NPH-3. Power-controlled opposite distance and logarithmic mark on every large circle

Choose one $V$ as above. Write $e=v$ if $\zeta=w$ and $e=u$ if $\zeta=1/w$. For every fixed open sector $J$ of directions of $a$, there are constants $C>0,T_0$ such that for every $T\ge T_0$ there is an actual marked point of $V$ satisfying
\[
  |x-1|=1/T,\qquad \arg a\in J,\qquad |a|\asymp T,\qquad
  c\to e,\quad |c-e|\ge T^{-C},\quad |\ell|\le C\log T.              \tag{2}
\]
Here $c\to e$ is uniform for the points used as $T\to\infty$. In ordinary bounded-sector angular frames at this corner the norm of the mark is at most $C(1+\log T)$. Constants can depend on $V,J$.

Choose a small disk about $1$ with closure in $A$ and fix a regular starting point of $V$ in its punctured preimage, by NPH-2. Until exit from that disk the image $x$ has its full planar Brownian clock by (1). With probability at least $b_J/\log T$ the path first hits $|x-1|=1/T$ before disk exit and in any preassigned fixed open angular subarc. Indeed the hitting probability of the inner circle in the annulus is the logarithmic ratio of the outer radius to the starting radius divided by the corresponding ratio in logs for the inner circle. Conditional on hitting it, the angular law tends to normalized length. For a verification, the $n$th nonzero Fourier coefficient of the unconditioned hitting measure at fixed starting radius $r_0$ has modulus
\[
       \left|\frac{r_0^{|n|}-R_0^{2|n|}r_0^{-|n|}}
                       {T^{-|n|}-R_0^{2|n|}T^{|n|}}\right| ,
\]
by the two harmonic powers on the annulus of outer radius $R_0$. Dividing by the total probability gives zero in the limit, which proves weak convergence by trigonometric approximation. Now $a=v+(v-u)/(x-1)$ gives the desired choice of subarc.

At the same time the holomorphic function $\lambda=\log\delta-\log\zeta$, using $\pm\ell$ for the logarithm, maps this component into a right half-plane. Its Brownian image, in its own clock until the preceding stop, has probability $\le C_0/L$ of reaching modulus $L$ before that stop, for all large $L$. It is enough to bound ordinary Brownian motion from a fixed point until exit from the half-plane, extending the clock if needed. Its horizontal maximum has the bound by the interval hitting formula. For the vertical maximum, at a first displacement of size $L$ the exit displacement has probability at least $1/2$ of going as far in that sign by reflection. The vertical exit distribution has a Cauchy tail, by the half-plane Poisson kernel. This proves the bound for the full modulus, without requiring independence of the two clocks. Taking $L=C_1\log T$ with $C_1$ large gives (2) on a positive-probability event. Inverting $y=x/w$ gives $|c-e|\asymp|\zeta|$ near $x=1$ for both choices of cusp. Properness gives $\zeta\to0$ there.

In the scaled angular family the only variable transport in this cusp is a power of the unipotent turn about its end. The exponent differs by at most a fixed constant from the net variation of $\Im\log\zeta$ divided by $2\pi$ in a bounded-sector convention. The decomposition into scale and ratio in NMQ-1 contributes only a further common sign. Since the starting mark is fixed, its norm on the chosen paths is $O(1+\log T)$. This use of the common coefficient vector keeps the two radiating entries coupled.

## NPH-4. Strictly positive lower growth order of the two physical angular entries

The preceding estimates exclude an isolated-pair match with even subsequentially subpower logarithmic growth of the opposite angular profiles. Here is a precise version. Fix a sufficiently large real exterior anchor $a_0$ and a small punctured disk about $e$ in the opposite coordinate, disjoint from $a_0$. In finitely many bounded-sector charts take a basis of the actual angular solutions at $a_0$, transported by fixed paths to the charts, then continued radially down the sectors. Denote by
\[
  M_j(\epsilon)=\max\left(e^2,\,
       \sup_{\epsilon\le |c-e|\le r_1}
           (|C_j(a_0,c)|+|D_j(a_0,c)|)\right),\qquad j=+,-,
\]
the maximum over these charts with a sufficiently small fixed $r_1$. These are the two entries from the prescribed incident plane and its true conjugate, not two independent illuminations. Then for some $\alpha>0$ and all sufficiently small $\epsilon>0$,
\[
                       \log M_j(\epsilon)\ \ge\ \epsilon^{-\alpha}
                                    \qquad(j=+,-).                    \tag{3}
\]
In particular both have strictly positive lower order in $1/\epsilon$. We use $e^2$ in this definition to mean the numerical constant $\exp(2)$, not the square of the point label.

To see this, join an ordinary exterior opposite anchor $c_0$ to the punctured disk by fixed compact paths, and then use bounded angular arcs and radial segments to $c$. There are finitely many choices up to the fixed sector conventions. Take $a_0$ so far out that all these paths are separated from the whole region $|a|\ge |a_0|$. In the first coordinate join $a_0$ to $a$ in that region with bounded angular variation and length $O(T)$. At $c_0$ the weighted angular data have growth at most $\exp(C_2\sqrt T)$ along this path, by the compact-source scaled contour bound of NMQ-4, equally valid on the finitely many sectors in $a$. The other data at $a_0$ are bounded by $C_3 M_j(T^{-C})$ along the opposite path of bounded length. The mixed equation for the weighted frame
\[
             Y_{ac}=\tfrac14\big(k^2+(a-c)^{-2}\big)Y
\]
has bounded coefficient on this rectangle of paths. The double Volterra majorant of NMQ-1 gives a factor at most $\exp(C_4\sqrt T)$. Thus each unweighted angular entry in this determination is bounded by $M_j(T^{-C})\exp(C_5\sqrt T)$, increasing constants to absorb weights. On this path family the scaled ratios in NMQ-1 follow fixed compact paths and bounded-sector approaches to the cusp: near the corner $x$ is uniformly close to $1$ and $y$ has the prescribed bounded-sector approach to $0$ or infinity. Hence the chart comparison with (2) costs at most the stated $O(1+\log T)$ in the coefficients. No uniform bound on arbitrary earlier histories has been introduced. The entire signed sine terms are $\le\exp(C_6\sqrt T)$ by the compact physical source and the bound $O(T)$ on the squared ranges for bounded $c$.

Take $J$ strictly inside a sector with positive real part for the first entry and strictly inside one with negative real part for the other. The same component $V$ supplies (2) for both choices, possibly at different points. At the respective simultaneous zeros the corresponding plane has size $\ge\exp(bT)$ for fixed $b>0$, by $p_j=\exp(jk(a+c)/2)$ and $k>0$. Consequently
\[
       bT\le\log M_j(T^{-C})+O(\sqrt T+\log(2+\log T)).
\]
These inequalities hold at every sufficiently large real $T$ after taking a common larger $C$. This proves (3) with any $0<\alpha<1/C$. A fixed change of anchor outside the disk of opposite approaches does not affect this lower-order assertion: connect the two anchors by a fixed path disjoint from that disk, propagate the two traces on the bounded rectangle using the same estimate in both directions, and allow a bounded frame change. One may shrink the disk first. The reflected pair of punctures exchanges the two entries under $s\mapsto-\bar s$ on the signed full-frame surface (NTG-4 and NMQ-1). Applying that reflection and changing anchor gives the same positive lower-order restriction at the other puncture as well.

This requirement concerns the original Helmholtz frame. The use of a fixed true growing plane in (3) is essential. Additional entire illumination can itself have exponential size in these sectors, so the estimate does not apply unchanged to a genuine mixed incident construction.

## NPH-5. Many sheets at a common opposite point unless the lower order is infinite

Keep the component $V$ in NPH-1 fixed. If either of the two functions in (3) has finite lower order
\[
          \liminf_{t\to\infty}\frac{\log\log M_j(\exp(-t))}{t}<\infty,
                                                                         \tag{5}
\]
then there are arbitrarily large real $T$ and one common opposite value $c_T$ for each of them with the following properties. At least $bT$ distinct normalized roots in this component over $c_T$ have
\[
 \begin{split}
     &bT\le -\log |c_T-e|\le T,\qquad
       \exp(bT)\le |a|\le\exp(BT),\\
     &|\ell|\le BT .
 \end{split}                                                           \tag{6}
\]
Here $0<b<B<\infty$ are fixed. In a bounded angular convention the roots have distinct shear indices, with one common unsigned vanishing-cycle intersection $m$. They may be chosen with distinct projected heights $a$. No assumption of finite order is made in NPH-1 through NPH-4. In particular (6) is a conditional consequence, not a general reduction to finite order.

### A logarithmic coordinate and a subharmonic envelope

In a small disk about $x=1$ restricted to $V$ and $|\zeta|$ sufficiently small, use
\[
                            \eta=-\log(c-e)
\]
with one holomorphic branch throughout this restriction. In fact $c-e$ equals a fixed nonzero constant times $\zeta$ times a unit holomorphic in $x,\zeta$ on a full small bidisk about $(1,0)$. This follows by substituting $y=x/\zeta$ or $y=x\zeta$ into $c=v+(v-u)/(y-1)$. Use the logarithm of that unit on the bidisk and the already fixed $\pm\ell$ for $\log\zeta$. Hence $|\eta\pm\ell|$ is bounded with the appropriate sign.

By (2), points with $|a|$ arbitrarily large occur in this restriction. Fix $R_1$ so large that $|a|\ge R_1$ implies $x$ lies in the chosen disk compact in $A$, and $\zeta$ is in the smaller cusp. This uses N152 and the component. Let $t_0>1$ be large enough that the disk $|c-e|\le\exp(-t_0)$ is one of the working puncture disks. On the half-plane $t=\Re\eta>t_0$ put
\[
        U(\eta)=\sup\left(\{0\}\cup
              \left\{\log\left|\frac{a}{R_1\eta}\right|:
                           (a,c)\text{ over }\eta\text{ in }V,\
                           |a|\ge R_1\right\}\right),\qquad
        G(t)=\max_{\Re\eta=t}U(\eta).
\]
In this definition marks are measured in the fixed cusp and curve points are on the normalization. The positive part of $U$ has bounded vertical support on every compact $t$ interval. Indeed $c$ is in a compact ordinary annulus there, so $|a|$ is bounded by N152. The positive portion is attained by local finite branches of $\eta$ on $S$. The map is nonconstant by the real arc. Over compact $\eta$ sets the relevant points remain in compact subsets of $S$, since $|a|$ is large but bounded, $c$ is regular, and the boundary in (1) is absent. The geometric cut at $|a|=R_1$ cannot contribute to a positive maximum. Thus $U$ is continuous subharmonic, by the local maximum of the finite branch functions off critical values, their continuity under local power parametrizations at critical values, and extension by zero where no positive branch contributes. Comparison on a vertical band with the affine interpolant of its end maxima gives finite convex $G$. The horizontal sides can be taken outside the support. By (2) and the logarithmic bound on $\ell$ there, $G$ is unbounded and therefore eventually has strictly positive slope.

### Normal radii for the envelope

Write $\beta(t)=G'_+(t)$. Outside a set of finite measure at large $t$,
\[
           G(t+v/\beta(t))-G(t)=v+o(1)
                      \quad (|v|\le L)                                \tag{7}
\]
for each fixed $L$. If the derivative has a finite limit this follows by monotonicity. Otherwise place it in bands $[2^n,2^{n+1})$, subdividing a band into $n$ intervals of width $2^n/n$. Exclude neighborhoods of radius $2n/2^n$ of the finite endpoints of all nonempty interval preimages. Their total length is finite. This proves (7) by integrating the slope, as in N119.

At such a $t$ choose a maximizing $\eta_0,a_0'$ with $F_0=a_0'/(R_1\eta_0)$, $|F_0|=\exp G(t)$. Write $\eta=\eta_0+z/\beta(t)$. For each fixed disk of $z$ the relevant branch quotients
\[
                   \frac{a}{R_1\eta F_0}\exp(-z)
\]
have modulus at most $1+o(1)$. To avoid any continuity issue for the artificial cut, take the maximum of their real parts and $1/2$. The cutoff branches are uniformly negligible. This maximum is subharmonic, equals one at the center and is at most $1+o(1)$. By the area submean inequality the integral of its deficit from this bound is $o(1)$. Thus on a subset of asymptotically full area of the disk there exists a root with
\[
                  a=(1+o(1))R_1\eta F_0\exp z .                       \tag{8}
\]
Here and below full-area conclusions can be read with a uniform tolerance tending to zero, by Markov's inequality. No holomorphic branch selection at the maximum is required. Since $\beta(t)$ stays above a positive constant and $|\eta_0|\to\infty$, one has $\eta/\eta_0=1+o(1)$. By using one fixed disk covering an interval longer than $2\pi$ in $\Im z$, we may choose a root in (8) with $\Re a\ge |a|/2$ or one with $\Re a\le-|a|/2$, as needed for the chosen entry. The available arguments in either case have area bounded below independently of the starting phase.

For the selected point the angular mark norm in a bounded convention is at most $C_V(1+|\eta|)$, since the cusp is fixed and its net turn is controlled by $\ell$. The Goursat estimate of NPH-4 at scale $|a|$ now gives
\[
   b_0 |a|
      \le \log M_j(\exp(-\Re\eta))
                       + C_0\sqrt{|a|}+C_0\log(2+|\eta|),             \tag{9}
\]
with $b_0>0$. By (8) one has $|a|\ge b_1 |\eta|\exp G(t)$ for a fixed $b_1>0$, so the last two terms can be absorbed for all sufficiently large $t$. This is why the penalty by $|\eta|$ in the envelope was included. If (5) holds, take $T_n\to\infty$ with $\log M_j(\exp(-T_n))\le\exp(KT_n)$. The finite exceptional measure in (7) allows a good $t\in[T_n-2L_1,T_n-L_1]$ for all sufficiently large $n$, with the fixed $L_1$ larger than the possible displacement of $\Re\eta$ used in (8). Thus $G(t)\le KT_n+O(1)$. Convexity now forces the global finite positive slope limit
\[
                             0<\beta_\infty<\infty .                  \tag{10}
\]
In particular $G(t)\le C_1t$ on the whole sufficiently far half-line, including any initially exceptional radii.

### From finite slope to actual simultaneous multiplicity

For every large $T$ use (2) at scale $\exp(\epsilon T)$, with a small **fixed** $\epsilon>0$. It supplies a point $\eta_*$ with $t_*=\Re\eta_*\to\infty$, $|\eta_*|\le C_2\epsilon T+O(1)$ and $U(\eta_*)\ge\epsilon T/2$. Choose $\epsilon$ so $t_*\le T/2$. By the global bound from (10), $t_*\ge b_2 T$ for some $b_2>0$. On the disk of radius $b_2 T/2$ about this point, $U\le C_1 T$ and its mean is at least $\epsilon T/2$. Hence $U\ge\epsilon T/4$ on a subset of area at least $b_3 T^2$. This disk also has $|\eta|\le C_3 T$ and $b_2 T/2\le\Re\eta\le T$.

Project that subset to the cylinder modulo $2\pi i$. Its projection has area at most $2\pi T$. Fubini therefore gives a fiber containing at least $b_4 T$ different translates, and one may choose among a positive-area set satisfying the bound with a slightly smaller $b_4$. They all have the **same** $c=e+\exp(-\eta)$ and give the size bounds claimed in (6), by the lower and upper bounds for $U$. One may discard the countable images of singular or critical points. The translates have distinct integer winding indices relative to the logarithm of $c-e$ on the small disk. To compare them in the scaled angular frame, use one local logarithm of $\zeta/(c-e)$ on the product of the $x$ disk with the $c$ disk. Then $\log\zeta$ differs from this logarithm minus $\eta$ by a fixed additive multiple of $2\pi i$ according to the initial choice. Consequently the mark in this convention differs by a power of the fixed cusp shear indexed by the translate. Its complementary coefficient has fixed nonzero magnitude $m$, so distinct integers give distinct vectors even up to sign. The physical comparison for different $a$ uses a basis continuous on the small $x$ disk for the scaled ratio, with the separate scale sign allowed. A chosen regular projected point cannot have two such marks by NMQ-2. Distinct normalization points at the same projected point would also require a singular image, already discarded. This proves (6).

### A local consequence at the maximum

There is a more precise conclusion when (10) holds. At the maximizing points in (7)–(8), fix any finite list of integers $j$. There are common choices of $z$ in any prescribed open subdisk for which roots occur at all
\[
          \eta_j=\eta_0+z/\beta(t)+2\pi i j,\qquad
          \frac{a_j}{a_{j=0}}=\exp(2\pi i j\beta_\infty)+o(1) .        \tag{11}
\]
Include $0$ in the list. Apply the full-area estimate on a larger fixed disk containing the finitely many translates in $z$, and intersect the corresponding good subsets. The factors $\eta_j/\eta_{j=0}$ tend to one, proving (11). This keeps distinct marked roots at one opposite coordinate. It does not say the limiting rotations are distinct when the slope is rational, or that a limiting coincidence is an exact equality. The assertion also applies whenever the finite slope is obtained independently of (5).

## NPH-6. Reverse transport forces an integral limiting slope under (5)

Assume (5) for at least one entry. The slope in (10) then obeys
\[
                             \beta_\infty\in\mathbb N .                \tag{12}
\]
The use of the two radiating entries of the actual experiment is as before. In fact in this step it is enough to control the entry in (5). One may use either sign below by reversing the angular choices. We give the details for the plus entry. This argument compares real parts of the characteristic coordinate $a$, since in these coordinates $p_+=\exp(k(a+c)/2)$.

### The starting pair and a rare excursion of the lifted logarithm

Suppose (12) fails. Then $\xi=\exp(2\pi i\beta_\infty)\ne1$. There is an open arc of phases $\theta$ and $d>0$ such that $\Re e^{i\theta}<-2d$ and $\Re(\xi e^{i\theta})>2d$. Take $T\to\infty$ on the sequence in (5) with $\log M_+(\exp(-T))\le\exp(KT)$. Put $t=L_0T$ with a fixed $L_0>2$ so large that $\beta_\infty L_0>K+2$. By (10), $G(t)=\beta_\infty t+o(t)$, and bounded translations have $G(t+u)-G(t)=\beta_\infty u+o(1)$ uniformly. Choose the starting pair of (11) with $j=0,1$ at the prescribed phases. In detail take the bounded $z$ region in (8) wide enough in imaginary direction to give the desired open arc with area bounded below regardless of $F_0$, and impose the translated good-set condition at the same time. Avoid the countable critical values. Denote the first point by $(\eta_*,a_*)$, the second by $(\eta_*+2\pi i,a_1)$, with exactly the same $c$. Set $s=|a_*|,\ t_*=\Re\eta_*$. We have
\[
 \begin{gathered}
 t_*=t+O(1),\qquad \log|a_* /(R_1\eta_*)|=G(t_*)+o(1),\qquad
        \exp(KT)=o(s),\\
 \Re a_*<-ds,\qquad \Re a_1>ds,\qquad |a_1|/s\to1 .
 \end{gathered}                                                        \tag{13}
\]

Run planar Brownian motion in $\eta$ from $\eta_*$, lifting on the normalization from this first point, stopped at
\[
 \Re\eta=T,\qquad \Re\eta=t_*+1,\qquad
 |\Im(\eta-\eta_*)|=C_4 t_*,\qquad |a|=R_1|\eta|                       \tag{14}
\]
whichever comes first, with a large fixed $C_4$. For each fixed $T$ the rectangle in $\eta$ is compact and the positive envelope and the last cut bound $|a|$ above and below. The same compactness and critical-value avoidance as in NPH-2 therefore give the lift up to the stop. In particular it does not require univalence of either projection. Extend the planar motion freely after any earlier geometric cut for testing events in the rectangle.

Let $L(v)=L(t_*+1)+b(v-t_*-1)$ be the affine chord of $G$ on $[T,t_*+1]$, and use the same formula for complex arguments. Here $b\to\beta_\infty$. The harmonic function
\[
                         L(\Re\eta)-\log|a/(R_1\eta)|
\]
on the lift is nonnegative and has initial value $o(1)$ by (13) and the slope limit. On the last cut of (14) its value is at least $G(T)\ge cT$. By optional stopping, the probability of hitting this cut first is $o(1/T)$. Furthermore
\[
              Q=\frac{a}{R_1\eta}\exp(-L(\eta))
\]
is a holomorphic function of modulus at most one with $|Q_*|\to1$. Its stopped martingale has mean-square displacement $\le1-|Q_*|^2=o(1)$ by optional stopping. In a fixed initial part of the strip this gives arbitrarily small oscillation except with probability $o(1)$, by the maximal inequality.

For every prescribed small $\epsilon>0$ the following joint event has probability at least $b_\epsilon/T$ for some $b_\epsilon>0$ and all sufficiently large $T$:
\[
              \text{the left cut }\Re\eta=T\text{ is attained first},
              \qquad \sup\Re a\le \epsilon s .                          \tag{15}
\]
To prove it, first traverse a fixed thin horizontal tube to $\Re\eta=t_*-D$ before reaching $t_*+1$, where $D>2$ is fixed and chosen large below. The probability is a positive constant independent of $T$, by translation invariance and ordinary Brownian support in a bounded rectangle. Keep the imaginary displacement so small that $\exp(i b\Im(\eta-\eta_*))$ stays close to one. Until that traverse finishes, $\eta/\eta_*=1+o(1)$. On the part of this event with $Q$ close to $Q_*$ the identity
\[
           a/a_*=(\eta/\eta_*)\,(Q/Q_*)\exp(b(\eta-\eta_*))
\]
and (13) give $\Re a<0$. The loss from $Q$ during this initial traverse is $o(1)$, and the conditional probability from its far vertical end to the left boundary before the right one is $O_D(1/T)$. Thus the loss on the joint successful paths is $o(1/T)$, using the strong Markov property at completion of the traverse. The earlier geometric-cut loss has already been bounded unconditionally.

From that vertical end require hitting the left cut before returning to $t_*-D/2$, without leaving the vertical buffer in (14). The probability is at least $c_D/T$. Indeed the one-dimensional interval formula gives $(D/2)/(t_*-D/2-T)$. The probability of vertical exit before the intervening right line is at most $C D/(C_4 t_*)$ by the half-plane displacement estimate in NPH-3. Choose $C_4$ sufficiently large independent of $D$, then $T$ large compared to $D$. Throughout this second traverse $|\eta|/|\eta_*|\le C_5$ and $|Q|\le1$, so $|a|/s\le 2C_5\exp(-bD/2)<\epsilon$ on choosing $D$ large. This proves (15). Throughout the entire stopped process, not only on this event, $|a|\le C_6s$ by the same formula and the full rectangle.

### A two-sided stochastic profile estimate

In the large test coordinate $q$ put
\[
   Y(q,c)=\sqrt{(q-c)/2}\,(\text{transported cosine combination})_+,
          \qquad Z=Y_q .
\]
Take the one combination transported along the first point, with its sheet sign. This weighted function is single-valued in the whole annulus
$\mathcal A=\{R_2<|q|<C_7s\}$, for $R_2$ sufficiently large and $C_7>2C_6+8$. Indeed when $c$ is near $e$ the scaled ratio $x(q)/y(c)$ circles neither the cusp tip nor any other collision on one large $q$ circuit, whereas the common scale has one turn. The resulting $-I$ of NMQ-1 is canceled by the square root. The analytic continuation in $c$ along the path retains the primitive combination. At the moving height $a$,
\[
      Y(a,c)=-\sqrt{(a-c)/2}\,H_+(a,c),\qquad
      dZ(q,c)=\tfrac14(k^2+(q-c)^{-2})Y(q,c)\,dc                       \tag{16}
\]
where $H_+$ denotes the actual entire part, plane and signed sine. The second formula uses the weighted equation at *fixed* $q$ and holomorphic Itô differentiation. The compact-source sine part has modulus at most $\exp(C\sqrt s)$ for $|a|\le C_6s$ and bounded $c$. Stop additionally at $\Re a>\epsilon s$, interpreted by the first upper threshold. Use a slightly larger threshold than the one in (15) if needed. This profile estimate will apply on that event.

Here are details of the two-sided estimate to address the rare probability in (15). Set $\delta_T=\exp(-T)$,
\[
  \mu=\max(s^{-1},\sqrt{\delta_T/s}),\quad
  W(q)=\exp\big(-4\mu\sqrt{|a-q|^2+\mu^{-2}}\big),\quad
  E=\int_{\mathcal A}|Z|^4 W\,dA,\qquad
  \mathcal L=\log(E+D_0).
\]
Use a deterministic constant $D_0$ whose fourth root is a sufficiently large power of $s$ times $\exp(k\epsilon s/2+C_8\sqrt s)$, with $C_8$ fixed large. For $T$ large the center has $R_2+2<|a|\le C_6s$ throughout the stopped path. In the weighted fourth norm,
\[
       \|Y-Y(a,c)\|_4\le C\mu^{-1}\|Z\|_4,\qquad
                               \|1\|_4\le C\mu^{-1/2}.                 \tag{17}
\]
This is the plane-annulus form of N135 (3). For clarity its constants do not require a center at a fixed positive fraction of $s$. Use a chord to $q$ unless it meets the disk of radius $R_2+1$, in which case two radial segments and a bounded circular arc at $R_2+1$ have bounded excess over the Euclidean chord, also using this latter path for $|q|<R_2+1$. In fourth-root weights, integrating $Z$ on these paths therefore costs at most a constant times the unweighted path integral of $e^{-\mu|z-q|}f(z)$ with $f=|Z|e^{-\mu|a-z|}$. On the inner portion $|z|\le 3/\mu$ the area mean bound gives $f(z)\le C\min(|z|-R_2,1/\mu)^{-1/2}\|f\|_4$. Its integral costs at most $C\mu^{-1/2}\|f\|_4$ by the radial paths or the chord bound by distance from its nearest point to zero, keeping the factor $C e^{-\mu|q|}$, of fourth norm $O(\mu^{-1/2})$. On the outer portion $C_7s-|z|\le 2/\mu$ the path to $q$ is terminal with remaining length at most a constant times the outer distance and that distance decreases at a rate bounded below. This follows from the radial path or the chord from $|a|\le C_6s$ and the choice of $C_7$. Area mean there gives the factor $(C_7s-|z|)^{-1/2}$ times the local fourth norm of $f$ on a disk of radius $C/\mu$ about $q$. Its integral costs $C\mu^{-1/2}$ times that local norm, which costs another $C\mu^{-1/2}$ by integration in $q$. On the remaining part use area mean at radius comparable to $1/\mu$. The path length inside each such disk is $O(1/\mu)$, so the resulting integral operator is bounded by a kernel $C\mu e^{-\mu|z-q|}$ with both integrals $O(1/\mu)$. This proves (17).

The derivative ratios of $W$ in the center are $O(\mu)$ and $O(\mu^2)$ for first and second derivatives. From (16)–(17) the fourth norm of the coefficient of $dc$ in $dZ$ is at most $C\mu^{-1}(E+D_0)^{1/4}$. Consequently
\[
       d\mathcal L=dM_0+dB_0,\qquad
       d\langle M_0\rangle+|dB_0|
             \le C\big(\mu^2d[a]+\mu^{-2}d[c]\big) .                 \tag{18}
\]
Here $M_0$ is a real local martingale, $B_0$ the finite variation part, and brackets on complex maps denote clocks of the real part. In fact the $|Z|^4$ drift is bounded by a constant times $\|Z\|_4^2$ times the squared norm of its differential coefficient, and the martingale coefficient by $C\|Z\|_4^3$ times that norm. The weight terms obey the stated derivative bounds, the cross term is bounded by the sum of the two costs, and the logarithmic Itô correction is bounded in absolute value by the same expression. This checks both signs, since $D_0$ is constant. All computations first localize on compact lifted charts with slightly enlarged $q$ annuli for differentiating the integral. The uniform bounds pass through localization.

Expected total clocks of the bounded holomorphic coordinates $a$ and $c-e$ until the stop are $\le C s^2$ and $\le C\delta_T^2$, respectively, by the square martingale identity. Thus the expected cost on the right of (18) is at most $C(1+s\delta_T)$. Markov's inequality for total variation and the square inequality for the martingale show that for each fixed $\gamma>0$ the probability that $\mathcal L$ changes by more than $\gamma s$ is $O_\gamma(s^{-1}+\delta_T)=o(1/T)$. The estimate is valid from either a large or a small initial profile, without using any reversed filtration.

On a successful path in (15) the terminal opposite radius is $|c-e|=\exp(-T)$. On the terminal lift $|\ell|\le C(1+|\eta_*|+t_*)=O(s)$, so the marks grow at most polynomially in $s$. The Goursat estimate of NPH-4 over slightly enlarged $q$ annuli, followed by Cauchy estimates, gives
\[
        \log^+\sup_{\mathcal A}|Z|
                    \le \exp(KT)+O(\sqrt s+\log s)=o(s).
\]
For the fixed bounded inner ring of $q$ use the same mixed equation from the anchor on fixed compact paths, keeping $q$ separated from the opposite disk. Thus $\mathcal L$ at the terminal point is at most $2k\epsilon s+o(s)$. Since (15) has probability at least $b_\epsilon/T$, the two-sided bound proves at the deterministic starting point
\[
                        \mathcal L(0)\le 2k\epsilon s+\gamma s+o(s).  \tag{19}
\]
The weight removal costs $O(\mu s+1)=o(s)$ in logarithm. In particular (17), the initial plane bound in (16) and interior area mean at $q=a_1$ give
\[
                    \log^+ |Y(a_1,c_*)|
                       \le k\epsilon s/2+\gamma s/4+o(s).             \tag{20}
\]

### The change of mark and the contradiction

The cosine term needed at the second point differs from the combination in (20) by at most a common sign and a fixed multiple of the short vanishing cycle at the cusp. Indeed $\eta$ has shifted by $2\pi i$, $c$ is exactly the same, and the finite change in $a$ within the large annulus may be taken with bounded turn. In the small product of $x$ near $1$ and $c$ near $e$, the factor $\zeta/(c-e)$ is a holomorphic unit. Thus the one turn changes the complementary cycle by twice the short one, and the common scale contributes only its sign. The intersection $m$ is fixed. The short solution is regular across the puncture at the fixed exterior anchor by NTG-4, with the regular companion appropriate to the vanishing squared endpoint. To see that the regular companion has the required label, take $q$ large and use a simple collar of the appropriate signed disk in the opposite exterior. Its monodromy is the cusp turn by NMQ-1, so the primitive fixed direction is unique, and the regular angular solution across that disk is exactly this direction up to sign. Transport to the small chart and use the Goursat rectangle of NPH-4. Its weighted size at $q=a_1$ is at most $\exp(O(\sqrt s+\log s))$. This step would fail for a change of the complementary coefficient.

Using (20) at the second root, the entire signed sine bound and $|a_1|\asymp s$, the plus plane would therefore satisfy
\[
                 kds/2+O(1)\le k\epsilon s/2+\gamma s/4+o(s).
\]
Choose $\epsilon,\gamma$ sufficiently small compared with $d,k$. This is impossible. For a minus-entry finite-order sequence, start with $\Re a_*>ds,\ \Re a_1<-ds$ and use the upper threshold for $-\Re a$ instead. This proves (12).

## NPH-7. Scope, remaining obstructions, and tests of stronger extrapolations

The conclusions above have not excluded the toroidal exceptional-pair alternative. In particular they do not decide the complete nested problem. The true mixed-illumination test cannot be bypassed by just keeping a two-cycle monodromy. The nontrivial rank and uniqueness of a returned physical mark in N149 and NTG-3 used the original optical identity and the obstruction to a simultaneous entire zero germ for the specified incidence. In this note the first-growth test (3), the estimate (9) and the bound versus the second root in NPH-6 require the prescribed planes with the entire *sine* part of the same compact scattered source. The absence of an arbitrary extra entire term is material there. The reference elliptic period and the Brownian harmonic estimates alone would not distinguish the mixed experiment.

The following gaps matter even in the isolated-pair configuration.

* The fact that $x$ omits $1$ and is small on a cusp boundary does not by itself give the interior bound that a single inverse on an unramified half-plane would enjoy. Pulling $x$ to a universal cover of the twice punctured plane requires choosing a lift. Different boundary components of the normalized inverse problem may land in different lifted horodisks. Neither NMQ-4 nor the square-root sign of the common scale was shown to identify them.
* (2) controls one lower rate of approach to the finite focus at every large height. It provides no uniform upper order at the puncture. Accordingly (5) is an additional hypothesis for NPH-5 through NPH-6. In the absence of (5), choosing a stopping height $T$ where a global opposite profile is subexponential compared with the maximum at $t=L_0T$ is not justified, nor is the approximation of the long chord slope by a fixed finite number.
* Even assuming (5), an integer $\beta_\infty$ in (11) gives ratios tending to one. Distinct marks then still allow nearby distinct projected heights. The fixed translation by $2\pi i$ is compulsory for an exactly equal opposite coordinate. A smaller shift generally changes $c$. The reverse argument controls errors at scale $s$, not at the separation of two heights differing by $o(s)$.
* Finite vertical support of the envelope at fixed $t$ does not directly select a useful comparable but nonmaximal translate. Even if a height of size a fixed fraction of the maximum is selected, its initial harmonic chord defect can be of order one. The loss at the lower cut of (14) is then only $O(1/T)$, of the same order as the probability in (15). The starting small oscillation of $Q$ also requires a vanishing defect. This explains why merely inserting that height in place of a normal maximum in NPH-6 has not given an exclusion.

**INCOMPLETE — OPEN.** These are research arguments, not an independent verification or an authorization to change any hypothesis in the full problem.
