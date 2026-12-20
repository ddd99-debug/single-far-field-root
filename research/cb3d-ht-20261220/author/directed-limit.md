# Does one prescribed unit plane and its complete complex far field determine every legal three-dimensional Dirichlet obstacle?

## The actual common field at the original distance scale

Author calculation on the same amplification gap as [directed-caps.md](directed-caps.md), separate from the native verdict. Inputs are [tilted-integrated.md](tilted-integrated.md) (D) and $N\le CS^3$ from [directed.md](directed.md) §2. The main comparison (334) in §§1–4 needs neither (304) nor (316), nor a comparison of norms on differently sized neighborhoods. Section 5 reuses the proof of (316) for the case in which the radial direction has large positive score.

### 1. Claim and normalization

Use the exact radial match hypotheses of D and any winning point $x_*=Se$ there at $X=R$. Set
\[
 \rho(x)=\exp[-(|x-x_*|/R^2)^{.15}],\qquad
 H=\max_{D'=A,B}\|\rho U_{D'}\|_\infty
      =\max(\|\rho Z\|_\infty,\|\rho w\|_\infty).
\]
Here each true total is extended by zero in its own material. $Z$ is the common total extended by zero in the union, and $w$ equals the nonzero-side total in either room sign and zero elsewhere. As $R\to\infty$ along any such sequence,
\[
                \|\rho Z\|_\infty=(1-o(1))H .                      \tag{334}
\]
Consequently the conclusion D(42) holds with $x$ required to be in the common unbounded fluid, with a possibly smaller numerical coefficient and **no enlargement of the distance scale**. This assertion does not identify the location of a filtered peak of (327).

We give the local limiting statement that underlies (334). Take any sequence $x_j$ on which the larger weighted true modulus is at least $\eta H$ for fixed $\eta>0$. Indices on fields and parameters are suppressed where harmless. By D(42), $H\ge \exp(cR^{.01}\log R)$. By D §10 and the radius estimate all physical amplitudes are at most $CS^3$, and $S$ dominates every power of $R$. Thus
\[
            |x_j-x_*|\le C R^2(\log S)^{20/3}=o(S^{.1}).
\]
Translate to $x_j$ and use rectangular coordinates $(y,z)\in\mathbb R^2\times\mathbb R$ with vertical pointing along $x_j/|x_j|$. Multiply all fields and conormal measures by the **constant** $\rho(x_j)/H$. This is normalization for taking limits only. Denote the resulting functions by $Z_j,w_j$, the upper pressure by $\beta_j$. The modulus of each function on a fixed ball is at most $1+o(1)$ by the weight ratio. The own zero extensions, $Z_j$ and $w_j$ are bounded in $H^1$ on every such ball, by testing their respective equations in the open fluids or rooms with a larger cutoff times the conjugate field and using the zero trace. All statements use only fixed-geometry integration by parts as in D. Pass to weak $H^1_{\rm loc}$ and strong $L^2_{\rm loc}$ limits $Z_\infty,w_\infty$ by subsequences on increasing balls.

If $|w_j(0)|\ge\eta$ along a subsequence, $w_\infty\ne0$. Indeed the squared modulus of the lifted room field $e^t w_j$ extended by zero is subharmonic as in D §10. The submean over a fixed ball in four dimensions passes to the limit on its right side. The same argument applies to $Z_j$ (or use the own fields and the open-graph integration by parts for $Z_j$). Later we will let this fixed radius decrease to zero.

### 2. Flatness of a nonzero room limit

Use radial chart coordinates at $x_j$ with $S$ replaced by $|x_j|$ in the map $\Theta$ of directed.md. On any fixed ball the maps converge to the identity in $C^1$. Composition changes a locally bounded $H^1$ sequence by $o(1)$ in local $L^2$, by integration along the interpolating maps with bounded inverse Jacobians. Thus the limits and the weak first derivatives agree also in this chart. Almost every vertical section of $w_\infty$ is supported on a closed interval of length at most $\pi$, allowing an empty support. Indeed by Fubini and subsequences we have strong $L^2$ convergence on every bounded integer interval for almost all $y$. The chart functions are supported on one interval of length at most $W\to\pi$ wherever the chart is defined. Two positive-mass subintervals at distance greater than $\pi$ would contradict this. In particular
\[
                \int |w_\infty(y,z)|^2\,dz\le \pi
                       \quad\text{for a.e. }y.
\]

For each real compactly supported smooth cutoff $\chi$ the cutoff identity in D(13), equivalently its Cartesian version $\int|\nabla(\chi w_j)|^2=\int(\chi^2+|\nabla\chi|^2)|w_j|^2$, gives
\[
 \int\left(|\nabla_y(\chi w_\infty)|^2+
       |\partial_z(\chi w_\infty)|^2-|\chi w_\infty|^2\right)
              \le \int|\nabla\chi|^2|w_\infty|^2.                  \tag{335}
\]
We used lower semicontinuity in the fixed Cartesian coordinates. The vertical difference integrates to a nonnegative number on each ray by the interval length and one-dimensional Dirichlet inequality. This is valid for almost every ray by local Sobolev regularity, including the zero trace at the endpoints of the supporting interval.

Take $\chi=\phi(y)\psi(z/T)$ with $\psi$ one on $[-1,1]$ and supported in $[-2,2]$. Send $T$ to infinity. The vertical cutoff cost is $O(T^{-2}\|\phi\|_2^2)$ and the transverse cost at most $\pi\|\nabla\phi\|_2^2$. For any fixed disk choose $\phi$ one on that disk, decreasing linearly in log radius to zero at radius $B$ and zero thereafter. For a starting radius $b>0$ the squared gradient norm is $2\pi/\log(B/b)$, and approximation by smooth cutoffs is harmless. Drop the nonnegative vertical difference in (335), first restrict the transverse integral to any fixed cylinder over the disk, then send $B$ to infinity. It follows that $\nabla_y w_\infty=0$.

Write $w_\infty=f(z)$. Its support lies in an interval of length at most $\pi$. In (335) use a vertical cutoff one on the whole support. The nonnegative vertical deficit multiplied by $\|\phi\|_2^2$ is zero since the horizontal terms cancel. Thus either $w_\infty=0$ or for some real $a$ and nonzero complex $A$,
\[
       w_\infty=A\sin(z-a)\mathbf1_{\{a<z<a+\pi\}}.                 \tag{336}
\]
This argument uses the two transverse dimensions and tests only after taking a fixed-ball limit. It makes no uniform assumption on angular derivatives of the graphs.

### 3. The pressure belongs to the upper plane

In case (336) put $b=a+\pi$. In either case of the room limit there is equality in (335) for every compact cutoff by integration by parts using zero trace, or trivially if zero. Hence $w_j\to w_\infty$ strongly in $H^1_{\rm loc}$ by convergence of norms. This holds in the chart too, by uniform $C^1$ convergence of the maps and approximation of the limit by smooth functions.

We use the Cartesian distribution identities
\[
        (\Delta+1)Z_j=\beta_j,\qquad
         -(\Delta+1)w_j=\beta_j+\mu_{{\rm low},j}.
\]
Thus both separate measures are uniformly bounded in $H^{-1}$ on every fixed ball. Away from $z=a,b$ the limit of $\beta_j$ vanishes. For this we need the Kato measure inequality in the proof of D(2) **before** putting a positive part on the right:
\[
 \int \varphi\,d|\beta_{j,i}|
            \le\int |w_{j,i}|(\Delta+1)\varphi,\qquad \varphi\ge0 .
\]
For real and imaginary parts separately, the limiting absolute value is either zero or a constant times the positive sine in the slab and zero outside. The right side tends to zero on test supports missing the two planes. The same argument gives vanishing everywhere when the room limit is zero.

In case (336) $Z_\infty=0$ on $z<b$. For any fixed box strictly below $b$, take a bounded interval inside $(a,b)$ strictly above the box. In radial coordinates the integral of the squared room field over this interval converges in transverse $L^1$ on fixed disks to a positive constant. On each ray where this integral is positive, the part of the box on the ray lies in the material union, by the radial graphs. The exceptional transverse area tends to zero and $Z_j$ is uniformly bounded there. The chart convergence gives the asserted vanishing. Thus the upper measure cannot have a nonzero distributional limit at the lower plane.

To identify it at the upper plane take a smooth bump $g$ supported strictly in $(a,b)$ away from the top, normalized so that $\int g f=1$. Put
\[
                 m_j(y)=\int g(t) w_j(\Theta_j(y,t))\,dt ,
\]
using the translated chart of §2. Then $m_j\to1$ in $H^1$ on every fixed disk by strong convergence. Test the two distribution equations against a smooth compact test near $z=b$ times this factor pulled back through the inverse chart. The product tends to the original test strongly in $H^1$ also in Cartesian coordinates, by uniform metric comparability on the fixed box. At fixed geometry the factors are continuous Sobolev functions, admissible also for the measure pairing by smooth approximation (locally Lipschitz at fixed geometry by the bounded gradients and zero extensions). Wherever $m_j\ne0$, the lower endpoint lies no higher than the upper end of $\operatorname{supp}g$. Thus for a sufficiently small fixed neighborhood of $b$ and all large $j$, the lower measure pairing vanishes exactly. Passing to the limit by the uniform $H^{-1}$ bounds gives
\[
                 (\Delta+1)Z_\infty=-A\,\delta_{\{z=b\}}.
\]
Indeed the derivative of $w_\infty$ jumps from $-A$ to zero at $b$. There is no residual lower-face measure there. Subtracting the explicit solution zero below $b$ leaves a global homogeneous solution zero on an open set. Consequently
\[
                Z_\infty=-A\sin(z-b)\mathbf1_{\{z>b\}}.             \tag{337}
\]
With zero room limit $Z_\infty$ instead solves the homogeneous Helmholtz equation on all of space.

### 4. Transfer of the maximum

If (334) fails with a fixed fractional gap along a subsequence, choose a room point attaining the weighted maximum. This exists by continuity and decay of the weight at infinity at fixed geometry. Then $|w_j(0)|=1$. By the lifted submean in §1, first passing to the limit at every fixed radius then letting it decrease to zero, $|w_\infty(0)|\ge1$. The limit is continuous by (336) and bounded by one. Hence $|A|=1$. Equation (337) forces modulus arbitrarily close to one on positive-volume sets at fixed distance in the common-field limit. Strong local $L^2$ convergence and weight ratios tending uniformly to one on those sets contradict the fixed fractional gap. This proves (334).

The argument classifies common-field limits at every fixed-fraction maximum as in §1. When $w_\infty=0$, $Z_\infty$ is a nonzero bounded entire solution by submean at that point (pass to a fixed active choice of field). The volume of the material union in every fixed box then tends to zero. Indeed a nonzero real or imaginary part is analytic, hence has zero set of measure zero. Strong $L^2$ convergence of $Z_j$ gives the claim by splitting where $|Z_\infty|$ is smaller than a positive threshold or larger. The zero-set fact follows by taking at each zero a derivative of least nonzero order and using the implicit function theorem on a preceding derivative, then countably many derivative indices and local charts.

In the slab case the same reasoning above $b$ and the box argument below it give local convergence in volume of the union to $\{z<b\}$. The charts cause no change to this conclusion by uniform closeness and the Jacobian bounds. These are limits in translated physical coordinates. They do not imply convergence of complete walls or an outgoing condition on the entire limit. Both the original incident plane and its absolute size entered D(42). Normalizing by the growing amplitude sends the incident coefficient to zero locally. A standing reflection as in (337), or an entire local wave, remains possible at this step.

### 5. Where can a room maximum occur?

The following additional check uses the same critical transverse energy as §2. For any fixed $\eta>0$, if a sequence of room points satisfies $\rho(x_j)|w(x_j)|\ge\eta H$, then necessarily, for large $R$,
\[
                 P(x_j)<P_*-R^{.475}.                              \tag{338}
\]
Here $P$ is the linear score of D §6 and $n=\nabla P/|\nabla P|=(e_1-2e_3)/\sqrt5$, so $P(x)=(\sqrt5/2)n\cdot x$. We first handle the case in which $n$ has transverse component of length at least a fixed $a_0>0$ relative to the radial unit vector $e_j=x_j/|x_j|$. Assume instead $P(x_j)\ge P_*-R^{.475}$. Use the normalization in §1, set $s=|x_j|$, and use directions at radius $s$ with their actual sphere metric. The normalized functions have modulus $\le2$ throughout the ball of radius $10\sqrt R$ centered at $x_j$, by the weight ratio. Each radial interval has length at most four. From D(13) with a cutoff through $3\sqrt R$ decreasing to zero before $5\sqrt R$ we get
\[
       \int_{\{|x-x_j|\le3\sqrt R\}}|\nabla_{\rm tan}w_j|^2 dx\le C .
                                                                    \tag{339}
\]
Indeed the right hand side has factor $C/R$ on room volume at most $CR$ by the interval length. The radial difference for the cutoff field is nonnegative. The tangential derivative here is physical, and the chart direction varies with position.

Use a smooth vertical cutoff $\psi$ one through $1/2$ and zero beyond one. At a length $D$ between $R^{.48}$ and $R^{.49}$ consider on the sphere of radius $s$
\[
          m_D(\omega)=\int \psi((r-s)/D)^2 |w_j(r\omega)|^2\,dr .
\]
The arguments $r\omega$ here denote physical points before the translation in §1. On any disk of fixed multiple of $D$ about the direction $e_j$ we have
\[
                 0\le m_D\le C,\qquad \Delta_s m_D\ge -C/D^2 .      \tag{340}
\]
Indeed set $u=r w_j$ and $\theta(r)=\psi((r-s)/D)$. Half of $\Delta_{S^2}m_D$ is, in distributions,
\[
   \int\theta^2 r^{-2}|\nabla_\omega u|^2\,dr+
   \int\big(|(\theta u)_r|^2-\theta^2|u|^2-|\theta'|^2|u|^2\big)\,dr .
\]
This follows from the weak equation with a test equal to an angular function times $\theta^2\bar u$, using zero traces. Apply the radial interval inequality and divide by $s^2$, using $r/s=1+o(1)$ and the uniform bound. This proves (340).

By (336) and the fixed-fraction hypothesis the limiting slab is nonzero and contains the origin inside it. Thus on a fixed unit transverse disk $m_D$ attains a value bounded below by a fixed positive constant, uniformly for all indicated $D$ along the subsequence. This follows by integrating on a fixed box in the chart and strong convergence. Use local conformal coordinates scaled to the physical metric at $e_j$, in which the metric factors tend to one uniformly here. The submean inequality for $m_D$ plus a sufficiently large constant times squared distance from this high point divided by $D^2$ gives
\[
                  \int_{|y|\le c_1D}m_D\,dy\ge c_2 D^2
\]
for sufficiently small fixed $c_1>0$ and then fixed $c_2>0$. In fact take the mean on the disk of radius $c_1D/2$ about that point, with quadratic error smaller than half its value. By the upper bound in (340) a disk $|y|\le c_3D$ with $c_3>0$ sufficiently small can be deleted while retaining half the lower bound.

In a disk of radius $D$ centered at $C_1D$ in the direction of the positive transverse projection of $n$, all points with $|r-s|\le D$ have $P(x)\ge P_*+cD$ for large fixed $C_1$ depending on $a_0$. This uses $D\gg R^{.475}$, the chart errors $O(C_1^2D^2/s)$ and the unit length of $n$. On this disk the integral of $m_D$ is $o(D^2)$ by the proof of D(22) with the local normalized bound $2$ on the starting ball. For instance $\lfloor R^{.004}\rfloor$ steps have contraction per step at most $C R^{-.006}$. The threshold $D\ge R^{.49}$ in the statement of D(22) can be lowered here directly by its proof. At each spherical radius center the angular disks on the support after the spatial cutoff. Multiplication by an angular partition function does not enlarge that support. Thus even angular disks wider than the ball have ineligible centers, with the same absorbable partition cost. The disk and the whole vertical band can be covered with polynomially many final unit balls.

Take the transverse annulus
$c_3 D<|y|<(C_1+2)D$. The two preceding integral bounds and Poincaré on the scaled connected annulus imply
$\int_{\rm annulus}|\nabla_y m_D|^2\,dy\ge c_4>0$. Indeed a vanishing gradient norm after scaling would make $m_D$ close in $L^2$ to a constant, incompatible with the two subregions. But by differentiation and Cauchy–Schwarz using $m_D\le C$, this costs at most a fixed multiple of the tangential energy in (339) over that annulus with $|r-s|\le D$. Taking a geometric progression of $D$ with ratio greater than $(C_1+2)/c_3$ gives a number of disjoint annuli tending to infinity. This contradicts (339). All constants may depend on the fixed subsequence threshold $\eta$ and $a_0$.

For the remaining case pass to directions with transverse component less than $1/2$. Since $e_j-e=o(1)$ and $n\cdot e>0$, this gives $P(e_j)\ge1/2$. Use [directed-tail.md](directed-tail.md) at the translated center $x_j$ with axis $e_j$ and radius $s$ in place of $S$. We specify why this is permitted, since $x_j$ need not be a maximizing point.

* $s/S\to1$, so (306), the superpolynomial lower bound and the chart estimates hold there unchanged up to constants.
* In (318) the high side contraction is applied only for $d=|x-x_j|\ge c R^{.70}$ and $P(x-x_j)\ge\gamma d/2$. Consequently $P(x)-P_*\ge\gamma d/2-R^{.475}\ge\gamma d/4$ since $\gamma=R^{-.10}$. This is enough for D(22), with all ineligible disks still defined by the original winner. The low side and weight inequalities use just $P(e_j)\ge\gamma$.
* The projection and the material test after (318) use the local coordinates and the exact radial graph at every sample. The global amplitude parameter in (316) with $x_j$ as center is at most $1+H/\rho(x_j)$ by subadditivity of the distance power.

Thus on any fixed ball about $x_j$ the $L^2$ norm of $w_j$ in the normalization of §1 is at most
\[
      C R^2/H+C(s^{-1/2}+e^{-cR^{.012}})(1+1/H)=o(1),
\]
since the local weight $V$ there is bounded below by a positive constant. This contradicts the fixed-fraction submean lower bound and proves (338). A point with even higher positive score only increases the gain for the contraction.

Consequently for fixed-fraction peaks with $P(x_j)\ge P_*-R^{.475}/2$ the local limit in §4 must be the nonzero entire field in a region with vanishing material volume on fixed balls. If (336) held, a fixed box would give a fixed-fraction room point violating (338). This conclusion does **not** show that a peak has to occur at such a height. It also does not exclude a large entire-wave limit there.

### 6. Strictly above the support

One can determine the sign of propagation of the entire limit when
\[
                       P(x_j)\ge P_*+R^{.48}.                     \tag{341}
\]
Pass to a convergent subsequence of the coordinate frames, using $n$ also for the limiting score direction in these frames. Then
\[
        \operatorname{supp}\widehat Z_\infty
                     \subset\{|v|=1,\ n\cdot v\ge0\}.               \tag{342}
\]
The sphere condition follows from the homogeneous equation and boundedness. To see the sign take any fixed compact Gevrey-2 cutoff $Q$ with support near a point of the sphere where $n\cdot v<0$, sufficiently small that $n_j\cdot v\le-c<0$ throughout for the actual rotated score directions $n_j$. Use the signed kernel $K$ of $Q(D)(-G*)$ from (F19) of [pressure-tilted-flux.md](pressure-tilted-flux.md), with a fixed small angular constant instead of the shrinking one. Its proof by nonstationary integration applies on this small support. It is bounded everywhere and
\[
          |K(X)|\le C e^{-c_1\sqrt{|X|}}
           \qquad(n_j\cdot X\ge-c_2|X|).
\]
The bound uses the outgoing sign. In the translated normalization of §1 the local upper pressure variation on a unit ball at $Y$ is at most $C\exp(C(|Y|/R^2)^{.15})$ by D(2) and the weight ratio. For each fixed bounded observation $X$ the contribution to $K*\beta_j(X)$ of $Y$ with
$n_j\cdot(X-Y)\ge-c_2|X-Y|$ thus has uniformly small tails. On bounded source sets the pressure variation tends to zero by the Kato argument in §3 with $w_\infty=0$.

On the remaining cone the original score at the source exceeds $P_*$ by at least $c(R^{.48}+|Y|)$ for large $j$, by (341) and bounded $X$. The proof of D(22) applies with $D=R^{.48}+|Y|$ and the following choice of the number of contractions, valid even when $D$ is only $R^{.48}$:
\[
        l=\max(1,\lfloor c_3 D/R^{.47}\rfloor)
\]
throughout, with $c_3$ sufficiently small. Then the factor per step is at most $1/2$ for large $R$, and
$D/R^{.47}\gg 1+\log D+(D/R^2)^{.15}$ uniformly for $D\ge R^{.48}$. The resulting unit-ball variation is at most
$C(1+D)^2\exp(C(D/R^2)^{.15}-c_4 D/R^{.47})$. It tends to zero summably on the cover, since summation of even the half-rate exponential costs a fixed power of $R$ times $e^{-c R^{.01}}$. This kills the entire remaining integral. In both estimates allow unit enlargements of the cones or decrease the constants by a fixed factor for the cover. These contractions need the disk radius of D(22) to be small relative to the **spherical radius**, not relative to $D$. All radii in the upper-score ball exceed $c_0 R$. At every radius the disks of physical size $R^{.49}$ can have centers on the angular support and use the Rayleigh bound on functions cut to the smaller ball. This is exactly the partition proof following D(22), with the disk cutoff cost still absorbed.

The normalized plane is bounded by $1/H$ and disappears locally. Thus $Q(D)Z_j\to0$ locally, uniformly on compact sets. The same convolution tends to $Q(D)Z_\infty$ by strong local convergence and the Gevrey kernel tail against the weight ratio. Taking cutoffs equal to one near arbitrary strictly negative points proves (342).

This calculation does not assert (342) for a peak far below the winner. Even at (341) a single entire upward plane or a grazing wave of unit modulus satisfies the displayed limiting constraints. In the slab case (336)–(337) the two opposed plane components have the same modulus. These checks test the limiting equations only. Neither an entire field after normalization nor a reflected flat slab supplies two legal obstacles with the original incidence. The unsolved comparison is to bound the absolute size of such amplification in the original fields, or realize it with exact complete walls.
