# A quantitative obstruction on one ball in a real chamber

For the original one-unit-plane Dirichlet problem, a small **whole** physical pressure error forces a lower bound on every local algebraic phase error of the same chamber mode. The lower bound uses the full exterior Green function. It is uniform even if the norm of the chamber mode goes to infinity, and does not require a common source ball, controlled wall derivatives, or a gap in the Dirichlet spectrum. We apply it to both rotating end chambers of [the drift construction](band-drift.md), including changes that need not preserve any seam jets.

There is historical work on exact rational demodulated phase in an open fluid set ([C121](../baseline/C121.md)), on exact three-phase observables, and on differential operators applied to fields. Here the polynomial multiplies the **values**, the test is on a ball in an auxiliary Dirichlet chamber, and the conclusion gives a uniform rate for increasing spatial degree together with the actual pressure distance. We include the proof.

## 1. Statement

Normalize as in the [physical test](core.md). Write $E$ for the unbounded common fluid, $O=\mathbb R^3\setminus\overline E$, $\Omega=O\cap G_A$. We first use the half-turn $B=RA$. Assume the exposed part consists of open smooth faces on the two walls, interchanged by the half-turn, with finitely many transverse smooth closed intersection curves, with the local common wedge in $E$ there. Assume $O$ is a bounded Lipschitz envelope and $\Omega$ a finite union of bounded Lipschitz rooms with disjoint closures or disjoint local boundary charts, as for the two graph experiments. The proof only needs the boundary description of the rooms and the zero-trace equations. In particular one may take $\Omega=Q$ when the whole common fluid is connected. If bounded common fluid occurs, use **all** of $\Omega$ and the field of $A$ there. The restriction on hidden fluid is not an equality of the two fields.

Use the full complexified Dirichlet kernel on $\Omega$ at eigenvalue one. For any $w$ in it let $m=\|w\|_{L^2(\Omega)}$, $w_0=w/(1+m)$. On the faces $\Sigma=\partial B\cap\partial E\cap G_A$ put $r(w)=\partial_n w$ with $n$ from $\Omega$ to $E$, and copy this density by $R$ on $R\Sigma$. Let $\beta=\partial_n U_O$ be the true pressure for the given unit plane on the complete envelope, normals out of $O$. Include surface area in these measures. Write
\[
                 e=\frac{\|\beta-r(w)\|_{\rm TV}}{1+m}.
\]
Thus $e=0$ is exactly the full pressure requirement in the one-room construction. In the multiroom case a match still supplies this zero through the restriction of $U_A$ to the full $\Omega$.

Fix a ball $B_0$ compactly inside $\Omega$ with fixed positive clearance from its boundary. Assume all materials lie in a fixed ball about zero. There is a path of bounded length and fixed positive clearance in $G_A$ from the centre of $B_0$ to outside a larger enclosing ball. We may instead use balls of fixed radius with varying bounded centres and the same margins. Require, for $0<\eta\le1$ fixed,
\[
                        \|w\|_{L^2(B_0)}\ge\eta m .                 \tag{48}
\]
No size assumption is made on $m$. One of finitely many accessible balls suffices, with (48) on that ball, which may depend on $w$.

Fix an integer $D\ge1$. Use any complex Cartesian polynomials $P_0,\ldots,P_D$ of degree at most $N$ with
$\max_i\sup_{B_0}|P_i|=1$. For a constant depending only on $D$, the stated bounds and clearances and $\eta$,
\[
 e+\left\|\sum_{i=0}^{D} P_i\,w_0^i\,\overline{w_0}^{\,D-i}
                                              \right\|_{L^2(B_0)}
                  \ \ge\ \exp[-C (N+1)\log(N+2)].                 \tag{49}
\]
For example a local complex linear factor $P$ times an arbitrary real function is tested by $\bar P w_0-P\bar w_0$, with the bar on the polynomial meaning coefficient conjugation. No division by a vanishing amplitude is used. For fixed geometry each nonzero matched restriction on a connected room is subject to the bound, with its own positive mass fraction.

The proof also gives a fixed-field assertion **without** any comparison, on every open ball compactly contained in a true own fluid. For the actual $U_A$, the same lower bound without $e$ holds for
\[
               \sum_{i+j\le D} P_{ij}\, U_A^i\,\overline{U_A}^{\,j} \tag{50}
\]
with the same normalization of coefficients. The constant here may depend on that field and ball. Thus even arbitrary algebraic relations of bounded field degree have a quantitative restriction on approximation by raising the spatial degree. Homogeneity in (49) is important for the geometry-uniform argument.

## 2. A field with true incoming and outgoing branches

We use the local estimate in [the interior plane test](localized.md), (9), recalled here. With $L=\Delta+1$, every complex Dirichlet mode extended by zero has $Lw$ a measure of variation $\le C m$ in the bounded region. For a real component $f$, the positive and negative parts extended by zero satisfy $L f_\pm\ge0$ by testing with a convex smoothing of the positive part with zero value and derivative at zero (the difference between this smoothing and its argument times its derivative tends uniformly to zero). A cutoff equal to one on the support bounds the masses of the positive measures by $C\|f\|_1$. Their difference gives the estimate, with the support of $Lw$ on the room walls. Each positive measure is locally in $H^{-1}$ and has no mass on the smooth edge curves: use nonnegative cutoffs equal to one at curve distances $\le t^2$, zero above $t$, linear in log distance between, with $H^1$ norm tending to zero. The same local argument works for $U_O$ extended by zero. On open faces $L$ of a zero extension is the negative outward derivative from the solving side. Thus
\[
 q(w)=Lw+r(w)\ \text{is supported on }\partial A,\qquad
                  \|q(w)\|_{\rm TV}\le C m .                       \tag{51}
\]
Indeed the $\Sigma$ terms cancel, the copies lie on the own wall and all remaining boundaries in $O$ are own walls.

Write $S$ for convolution with $e^{i|x|}/(4\pi|x|)$. The outgoing representation gives $S\beta=p$ in $O$: the exterior total extended by zero is $p-S\beta$, by applying $L$ and whole-space outgoing uniqueness. Put
\[
 V=\frac{p-Sq(w)}{1+m}=c\,e^{id\cdot x}+S\mu,\quad
 c=\frac1{1+m},\quad \mu=-\frac{q(w)}{1+m}.
\]
Inside $O$ this gives
\[
                       V=w_0+S(\beta-r(w))/(1+m).                  \tag{52}
\]
The difference on $B_0$ is $O(e)$ uniformly. The bounded source $\mu$ is a real-space complex measure only on the own wall. This construction uses the physical $\beta$, not an imposed illumination of a chamber.

Up to increasing $C$ it suffices to consider $e$ smaller than a fixed sufficiently small constant. We record uniform bounds for this class.
* On balls of fixed clearance along the path and near $B_0$, $V$ extends holomorphically to fixed complex neighborhoods with bounded norm. Use the analytic branch of each distance from the positive real value and (51). Also $w_0$ is uniformly bounded on $B_0$ by (52).
* In the far region, writing $x=r\omega$ for real unit $\omega$,
\[
      V(r\omega)=c\,e^{i\lambda r}+e^{ir}A_\omega(1/r)/r,
       \qquad \lambda=d\cdot\omega,                               \tag{53}
\]
where $A_\omega$ are holomorphic and uniformly bounded on a fixed disk about zero. This is an exact expansion for complex $|r|$ sufficiently large. Indeed use $\sqrt{1-2s\omega\cdot y+s^2|y|^2}$ with value one at $s=0$ in the layer, subtract one in the exponent before division by $s$, and integrate against $\mu$. This gives uniform angular derivative bounds as well.
* There is a fixed positive lower bound for
\[
          c+\sup_{1/4<d\cdot\omega<3/4}|A_\omega(0)| .             \tag{54}
\]
Otherwise $c\to0$, $m\to\infty$ along a sequence and (48),(52) keep the $L^2$ norm of $V$ on $B_0$ bounded below, taking $e$ sufficiently small. Pass to a weak limit of the bounded measures on the fixed compact ball and a converging chain of centres with fixed clearance, including the ball (use bounded length and steps shorter than a quarter of the clearance). The potentials converge on smaller clear neighborhoods and uniformly on the test ball by the same integral bounds and compactness. At infinity the limiting field is outgoing with far field zero on an open patch, hence zero by analyticity in $\omega$ and Rellich. Its vanishing continues along the limiting chain to $B_0$, a contradiction. This does **not** assume that the sequence has a legitimate limiting obstacle or that the pressures stay bounded before normalization.

For (50) take $V=U_A$ throughout. Both $c=1$ and the sup of the far coefficient on the indicated patch are positive, since an identically zero scattered field would leave the nonvanishing incident wave as the wall trace. Thus for (50) one has lower bounds on **both** terms. The same proof below applies to any fixed $c>0$ and nonzero far field with the other indicated properties.

## 3. Transfer of a small real-ball residual

Let $H$ be the polynomial expression in $V,\bar V$, and $\delta$ the left side of (49), or the $L^2$ norm for (50). We may assume $\delta\le1$. In the first case $\|H\|_{L^2(B_0)}\le C_D\delta$ by (52). In the second case this holds directly. The coefficients on bounded complex sets grow at most as $C^{N+1}$ by interpolation on a fixed cube in the ball. For one real interval, using $N+1$ equally spaced nodes, the sum of absolute Lagrange weights at bounded complex distance is at most $C^N$, because the denominators scale as $N^{-N}j!(N-j)!$ up to interval factors. Apply this in each coordinate. It follows that $H$ has that growing bound in the clear complex neighborhoods, extending the conjugate by conjugating at conjugate points.

For a sufficiently large fixed $R_*$ in the range of (53), the continuation on the radial circle satisfies
\[
        \sup_{\omega,\ |r|=R_*}|H(r\omega)|
                            \le C^{N+1}\delta^\theta,\qquad\theta>0.       \tag{55}
\]
Here all directions $\omega$ are real. We detail the elementary propagation. An analytic bound $M$ in a complex neighborhood gives first derivative bounds $C M$ on a smaller real ball by Cauchy. An $L^2$ error $\epsilon$ then gives a sup bound $C M^{3/5}\epsilon^{2/5}$ on a smaller ball by integrating over a ball of radius proportional to the value divided by $M$, enlarging the constant for errors comparable to $M$. To pass along real balls suppose the function is bounded by $b$ on one small real ball of radius $\rho$, by $M$ on complex line disks of radius $10\rho$ at its centre. Interpolate on $j+1$ equally spaced points in the real interval of radius $\rho$, evaluate out to radius $2\rho$ in that line (also for complex parameters). The polynomial costs $C^j b$ and the Cauchy remainder on radius $9\rho$ costs $C M(3/8)^{j+1}$. Choosing $j$ proportional to $\log(M/b)$, with sufficiently small proportionality constant, gives $C M^{1-\theta_1} b^{\theta_1}$ for a fixed $\theta_1>0$. Zero errors follow by a limit. Fixed-length chains with fixed clearance give this estimate with some smaller positive exponent to real neighborhoods of the sphere of radius $R_*$. The last interpolation gives a complex disk in each radial line. Propagate along $|r|=R_*$ by finitely many overlapping disks in the annulus of (53) using the same interpolation or the three-circles inequality. Bounds on that fixed annulus are $C^{N+1}$. The constants in the resulting (55) are uniform.

## 4. A growing interval on one ray

Set $n=N+1$. We choose a direction in a fixed-size patch within $1/4<\lambda<3/4$. First, by (54) and the uniform angular bounds, we may ensure that either $c$ is uniformly positive or $|A_\omega(0)|$ is uniformly positive throughout this patch. For (50) ensure both. Shrink within it so the numbers
\[
                   a\lambda+b,\qquad a,b\in\mathbb Z,\quad |a|,|b|\le D
\]
are mutually separated by a fixed $\Delta>0$ for distinct pairs of integers. This requires avoiding only finitely many values of $\lambda$, with a uniform size available by the lower bound on the patch and the nonpolar latitude range. In this patch some direction has at least one polynomial coefficient of size $\ge C^{-n}$ at a real radius in $[R_*,2R_*]$. Otherwise interpolate back from a fixed-size cube in the selected conical annulus to $B_0$, contradicting the normalization. Fix this direction, allowed to depend on the polynomials.

Put $T=K n$ for a sufficiently large constant $K$, and let $M$ be the maximum modulus of all the polynomial coefficients on this ray for $|r|\le 2T$. Thus $M\ge C^{-n}$. Write $t=r/T$; the expansion is
\[
              H(Tt\omega)=\sum_{\nu} e^{i T \nu t}\, b_\nu(t),
                         \qquad \nu=a\lambda+b .                  \tag{56}
\]
It uses the four terms $c e^{\pm i\lambda r}, e^{\pm ir}A_\pm(1/r)/r$, with $A_+=A_\omega$ and $A_-=\overline{A_\omega(\bar{\cdot})}$. All coefficients $b_\nu$ are holomorphic and bounded by $C_D M$ in a fixed complex neighborhood of $1\le t\le3/2$ contained in $1/2<|t|<2$, for $K$ large. Moreover
\[
          \sum_\nu\int_{9/8}^{11/8}|b_\nu(t)|^2\,dt
                     \ge C^{-n} T^{-C_D} M^2 .                    \tag{57}
\]
Here and below constants independent of $K$ can be taken once it is above the fixed threshold.

For the homogeneous polynomial of (49), the contribution of index $i$ always has $a+b=2i-D$, so no different index can enter the same coefficient. For real positive $r$ the coefficient at $(a,b)=(2i-D,0)$ is $P_i$ times a sum of nonnegative products including $c^D$, since the number of outgoing and conjugate outgoing choices is equal. At $(0,2i-D)$ it is $P_i$ times a complex factor of modulus at least $|A_\omega(1/r)/r|^D$: all terms with equal incident counts have the same phase, including the all-outgoing choice. This is valid also when the two labels coincide. At least one estimate is uniform up to the power of $T$. For (50), use that the formal Laurent polynomials
\[
                       (c z+h_+ w)^i(c/z+h_-/w)^j,\qquad
              h_\pm=A_\pm(1/r)/r
\]
are quantitatively independent for real $r=Tt$ on this interval. Read off the monomials $z^{-j}w^i$ in decreasing order of $i+j$. Their diagonal coefficient is $h_+^i c^j$. Any other contribution to this same label has indices $(i+l,j+l)$ with $l>0$, by counting the nonnegative number of choices of $w^{-1}$. Thus the finite triangular system has inverse bounded by $C_D T^{C_D}$. This verifies the claimed pointwise coefficient control in both cases. For the remaining polynomial norm comparison, on any fixed inner interval the $L^2$ norm of a polynomial of degree $N$ controls its sup on $|t|\le2$ with factor $C^n$. Choose $N+1$ separated nodes, one in the middle half of each of $N+1$ equal subintervals where the value is bounded by $C\sqrt n$ times the $L^2$ norm, then use the same Lagrange bound. This proves (57).

The different oscillatory terms cannot jointly cancel this amount. Integrate the square of (56) on $[1,3/2]$ with the weight $[(t-1)(3/2-t)]^n$. On the inner interval its lower bound is $c_1^n$, $c_1>0$. For each cross term integration by parts $n$ times gives an absolute bound
\[
                   C^n M^2 n! (T\Delta)^{-n}.
\]
Indeed all boundary terms vanish by the weight and its derivatives, and Cauchy's estimate on fixed small complex circles bounds the derivatives of the product including the weight. Its conjugated factor is continued by reflection. Choose $K$ sufficiently large so this bound, summed over the fixed number of pairs, is less than half the diagonal bound for all sufficiently large $n$: after substitution the ratio is bounded by $(C'/K)^n (Kn)^{C_D}$. Hence
\[
                  \max_{T\le r\le3T/2}|H(r\omega)|
                                  \ge C_2^{-n} M .                \tag{58}
\]
For this fixed $K$, powers of $T$ in the lower bound have been absorbed into $C_2^n$. The argument gives the result for $n$ sufficiently large, which is enough also for smaller degrees by using the larger degree bound and increasing the final constant.

## 5. Closing the lower bound

The exact radial continuation (53) supplies the last estimate. Expand $H(r\omega)$ in its Laurent series on $|r|\ge R_*$. The sum of the terms with indices $l\le Jn$ (including the whole negative tail) on $T\le r\le3T/2$ is bounded using (55) by
\[
                     C^{n} \delta^\theta (2T/R_*)^{Jn}
\]
for integer $J>0$, increasing $K$ initially to keep $T>2R_*$. The remaining positive tail is bounded using the circle $|r|=2T$ by $C_D M \exp(C_D T)(3/4)^{Jn}$. The circle estimate uses the exact analytic factors in (56), bounded there apart from the displayed exponential growth and the polynomial norm $M$. Take $J$ fixed and sufficiently large after $K$, so this tail costs less than half of (58). Since $M\ge C^{-n}$, comparison gives $\delta\ge\exp[-C n\log(n+1)]$. All continuation and large-radius tests were on the solution with the original plane and compact outgoing layer, without replacing a wall by a translated observation or retaining only finitely many multipoles.

## 6. Application to opening and reconnecting end chambers

Here is a uniform exclusion of actual half-turn pairs at the true pressure stage, beyond the special nonzero fourth-order defect. It applies even to sequences which repair all visible seam jets, should these exist in the class. The connector and the material itself need not have bounded curvature or area, and the spectral multiplicity may vary.

Take two bounded Lipschitz solids of revolution with disjoint closures $D_1,D_2$ used as **limiting rooms**, each about a line parallel to $e_y$, with centres $x=\pm L$ in the notation of [the two-end construction](band-drift.md), after its final scaling. Each at eigenvalue one has precisely the real span of
\[
               (x-x_j)\, g_j(r_j,y),\quad z\,g_j(r_j,y),
       \qquad r_j^2=(x-x_j)^2+z^2,\qquad g_j\text{ real}.
\]
This condition is arranged there on each unperturbed rotational end before inserting the nonrotational tuning or bridge; any chosen preliminary separation of angular-zero levels is made radially. The two-end exclusion below works for any fixed finite number of such rooms with pairwise disjoint closures, also with independent positions and axes, replacing the two coordinates in this display by the respective linear coordinates about that axis.

For each end fix a ball $B_j\Subset D_j$ away from the axis and a passage in the own fluid of $A$ to a larger enclosing sphere with the uniform bounds of §1. All materials are in a fixed ball. Suppose a sequence of real geometries has the following properties:
1. Each fixed compact subset of each $D_j$ is eventually in $\Omega$, or more generally off an exceptional finite union $K$ of smooth compact curves. Keep the chosen balls with a fixed margin in $\Omega$.
2. The volume of $\Omega\setminus\bigcup_j D_j$ tends to zero.

Then for every sufficiently late geometry and **every** complex combination of the entire room kernel,
\[
                      \|\beta-r(w)\|_{\rm TV}\ge c(1+\|w\|_2)       \tag{59}
\]
with $c>0$ independent of the geometry along the sequence. Thus neither matching nor normalized whole-pressure convergence is possible in these limits.

Indeed, otherwise choose a subsequence with $e\to0$. For $w=0$ use (49) with a constant polynomial directly. For nonzero $w$ the zero extensions of $w/m$ have unit mass and gradient norm one, so a subsequence converges strongly in $L^2$ and weakly in $H^1$ in a fixed large ball. The limit is supported on the union of the closures by the volume hypothesis and the uniform $L^6$ bound, and hence has zero Dirichlet traces on those Lipschitz rooms. The equation holds in each by interior testing off $K$, then by the capacity cutoffs of §2 on $K$. Therefore a nonzero limit on some $D_j$ is a complex linear polynomial $P$ in the indicated two coordinates times the real function $g_j$. Its mass on $B_j$ is positive by continuation. Normalize $P$ on $B_j$ and use $D=1,N=1$ in (49) with the test $\bar P w_0-P\bar w_0$. This tends to zero by strong convergence, since $m/(1+m)\le1$, whereas (48) holds for some fixed $\eta>0$. This contradicts (49). By the sequential argument the obstruction also gives a uniform neighborhood, for example with all compacta at distance $\ge t$ from the boundaries and curves retained and excess volume $\le t$, for all sufficiently small $t>0$ and the same passages and size bounds.

In particular take the positive tube radius and the nonrotational end deformations both sufficiently small in the two-end construction, using its exact spectral compensations. The fixed scaling uses the unperturbed eigenvalue. The only possible interior lost sets in the limit are centreline segments in the drilled version. A fixed ball in the right end, with $x$ near $L$, $0<y<1/4$, and positive $z$ just above the inner radial graph and below the outer graph, can exit vertically towards positive $z$ in $G_A$ with a positive margin independent of the small parameters. The same holds on the left: the centre curve is planar, the normal disks are embedded, the graphs on that small interval are untouched and one can choose the interval inside the fixed collar. Neither bridge reaches the vertical passages. Small full-graph changes preserving the stated margins are also allowed. All claims thus apply to positive finite parameters, with either topology. If the tuned examples are obtained by first fixing the small nonrotational change and then taking a sufficiently thin tube, the needed assertion is that the final tuning goes to zero in this successive choice. One may equivalently take a diagonal sequence and use the resulting neighborhood criterion directly.

This closes an attempted repair of this particular two-phase start by changes confined to arbitrarily small collars and the connecting tube, even allowing large higher derivatives. It does not show a lower bound on every compact configuration. In particular there is no argument that a general chamber has such limiting sections or that an arbitrary pair of real modes admits the algebraic phase approximation ruled out in (49).
