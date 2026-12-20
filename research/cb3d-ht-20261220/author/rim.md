# Does the full complex far field of the one prescribed unit plane determine every legal material?

## A nonlinear accuracy limit at the end of an illuminated patch

This calculation tests physical compact realizations of [the exact saddle pair](saddle.md), including changes of **both walls everywhere** and unrestricted changes of the outgoing field. It also applies to more general designs. It uses an oblique tangent at a rim and a complex quadrant. It has a different scope from the almost-vertical fibers of [bend.md](bend.md).

Use the legal three-dimensional materials of the original question. Scale to frequency one, $p=e^{id\cdot X}$, $|d|=1$. All lengths here are in these physical units, so an arc of size one has fixed size independent of the housing. Let $L\to\infty$, $\ell=\log L$, and put both compact materials in $B_{C L}$ for a fixed $C$. Write $A$ for the material on the inner side at the proposed patch of $B$ and
\[
                  U_A=p+\int_{\bar A}\frac{e^{i|X-Y|}}{4\pi|X-Y|}\,d\mu_A(Y),
                    \qquad \|\mu_A\|_{\rm TV}\le L^M .              \tag{191}
\]
The actual field has this representation with minus the material-outward conormal and the indicated bound, for instance under the polynomial field bound in [ray.md](ray.md) by its §2. In particular any smooth radial graph with center in the housing has such a bound, with no slope estimate.

### 1. An arc and its required accuracy

Fix $a>0$, $b>0$, $D>2$. A point $P$ in the housing and real unit $w$ may vary with $L$. Assume
\[
    d\cdot w\le-b,\qquad \sup_{Y\in\bar A} w\cdot(Y-P)\le D-2 .
\]
Let $\gamma$ be real on real arguments, holomorphic for $|\zeta|\le C_*\ell$, with
\[
 \gamma(\zeta)=P+\zeta w+e(\zeta),\quad e(0)=0,\qquad
             |e'|\le C_*\ell/L .                                   \tag{192}
\]
One can also take the radius to be any fixed sufficiently large multiple of $\ell$ and the derivative constant independently fixed. Assume the real curve from $-1$ to $D+2$ has distance at least $a$ from $\bar A$. Then for large $L$
\[
                   \max_{-1\le t\le0}|U_A(\gamma(t))|
                                    \ge e^{-C_1\ell^3}.             \tag{193}
\]
Constants may depend on fixed bounds and margins. The radius constant $C_*$ must be sufficiently large in terms of $M,b$ and the fixed data. In particular (192) holds on all required disks for fixed uniformly analytic curves on the unit scale dilated by $L$, parametrized by tangent speed one at zero. We use no regularity of the material on the other side of the arc beyond (191) and clearance.

Consequently an actual match is impossible if every point of this real unit arc is within $e^{-C_2\ell^3}$ of $\partial B\cap G_A$ adjacent to the **unbounded** common fluid, for a sufficiently large fixed $C_2$. Indeed equality of the full columns gives $U_A=0$ there, while its gradient near the arc is bounded by a fixed power of $L$ from (191). Arbitrarily rough perturbations within the tolerance are allowed. All other parts of the bodies, their topologies and possible hidden fluid are unrestricted subject to the hypotheses.

#### Proof

Use the analytic function $H=e^{-id\cdot\gamma}U_A(\gamma)$ near the real segment. On a tube of fixed small complex width the kernels in (191) are holomorphic with polynomial bounds by clearance. Now write $\zeta=D+z$, $\Re z\ge0,\ \Im z=\eta\ge0,\ |z|\le R$, where $R=C_3\ell$ with $C_3$ large and fixed. We take $C_*$ larger as necessary. Write $\gamma-Y=X+iZ$ with $X,Z$ real. Uniformly
\[
     w\cdot X\ge1+\Re z,\qquad Z=\eta(w+O(\ell/L)).
\]
The second property follows by vertical integration from the real axis. For $\eta>0$, $Z/|Z|$ is within $O(\ell/L)$ of $w$. If $|X|\le 2|Z|+1$, the projection $X\cdot Z/|Z|$ is at least $1/2$ for large $L$. Thus the distance $\mathfrak r=\sqrt{(X+iZ)\cdot(X+iZ)}$ has positive real part at least $1/2$, with $\Im\mathfrak r\ge0$. Indeed its real part squared is the positive root of $s^2-(|X|^2-|Z|^2)s-(X\cdot Z)^2=0$, at least $(X\cdot Z/|Z|)^2$. In the other case $\Re\mathfrak r\ge c |X|$ and $\Im\mathfrak r=X\cdot Z/\Re\mathfrak r\ge-C\eta\ell/L$. These estimates use the branch from the real segment. Hence
\[
              |H(D+z)-1|\le C L^M e^{-b\eta/2}.                   \tag{194}
\]
In particular $|H|\ge1/2$ at $z=(R/2)e^{i\pi/4}$ for $C_3$ sufficiently large. This step uses the original plane exactly, together with the **outgoing** sign. An arbitrary local standing wave or a mixture of directions would change the estimate.

Take a common polynomial bound $B_L=L^{C_4}$ for $H$ on both regions and let $m_0=\max_{[-1,0]}|H|$. On a fixed disk centered at $D$,
\[
                \log(|H|/B_L)\le c_0\log(m_0/B_L).
\]
For example use the two constants inequality on a small upper half-disk with diameter in the tested interval to obtain a fixed positive exponent on a small interior disk. Propagate by the three-circles inequality along a finite chain in the tube of fixed width. All constants are independent of $L$. The case of zero $m_0$ is already excluded by (194) and the identity theorem.

Take the inner radius $r_0>0$ within that last disk. In the quadrant annulus $r_0<|z|<R$, $0<\theta=\arg z<\pi/2$, use the harmonic function
\[
                 r_0^2 (|z|^{-2}-|z|^2/R^4)\sin(2\theta).
\]
It is at most one on the inner arc, zero on the other three sides and at least $c/R^2$ at the test point of (194). Multiply by $c_0\log(m_0/B_L)$ and apply the maximum principle to $\log(|H|/B_L)$. This gives (193).

As a variation, any true zero arc having a smooth parametrization with uniform Gevrey derivative bounds after rescaling by $L$ fails these same tests. More precisely one may replace (192) on the arc by
\[
   \gamma(0)=P,\quad\gamma'(0)=w,\qquad
             |\partial_t^j\gamma(t)|\le L^{1-j} A^{j+1}(j!)^s,
                        \quad -1\le t\le0,\quad j\ge2               \tag{195}
\]
for fixed finite $s\ge1$, requiring the straight segment $P+[-1,D+2]w$ to have the same clearance. Take the Taylor polynomial at zero through $n=\lceil C_5\ell^2\rceil$. On the unit arc its error is bounded by $L^{-n}A^{n+2}((n+1)!)^{s-1}\le\exp(-C_5\ell^3/2)$ eventually. On the complex disk the derivative terms from order two are bounded by $C\ell/L$ in sum. Indeed consecutive majorants have ratio $O((\ell/L)(n+1)^{s-1})=o(1)$. The constants for (193) can be chosen independently of the fixed $C_5$ for all sufficiently large $L$. Take $C_5$ large, and apply (193) to the Taylor polynomial. This only uses the real derivative bounds of that one segment.

### 2. The pressure and the measured column

We give two absolute error estimates under explicit additional patch conditions. Use the two radial graphs about zero exchanged by a half-turn fixing $d$, with transverse seams, the notation $Q,O,\Sigma$ and the full upper pressure error $e(w_0)$ of [coverage.md](coverage.md) §1 for an arbitrary complexified room eigenfunction $w_0$ at one. There is no coefficient bound. In (191)–(193) assume both bodies lie in the same support half-space
\[
                       w\cdot(Y-P)\le D-2 .
\]
Assume the arc of (193) is in a reference analytic radial graph at radius between $cL$ and $C L$. Use a strip of fixed width around the unit arc **in physical units** on this graph. We require its distance to $\bar A$ to be at least $a$ and its radial direction $n=X/|X|$ to satisfy $n\cdot w\ge c$ there. On that strip the graph in tangent-plane coordinates has a fixed analytic radius and fixed analytic bounds after translation in physical units, and the radial component of its normal has absolute value at least $c$. Use a fixed margin in these hypotheses on a slightly larger strip. The radius of $B$ on the same rays is within $\eta$ of the reference radius. No estimate of the derivatives of this difference is needed. We claim for $\eta\le\exp(-C_6\ell^3)$ with $C_6$ sufficiently large,
\[
 \begin{split}
     \inf_{w_0}e(w_0)&\ge \exp(-C_7\ell^3),\\
        \|F_A-F_B\|_{L^2(S^2)}
                   &\ge\exp(-C_8 L\ell^3\log\ell).
 \end{split}                                                        \tag{196}
\]
All constants are fixed independently of the spectral multiplicity or pressure coefficients. The first estimate in fact only needs the single support condition for $A$.

#### 2.1. From the full pressure error

Use $Z$ for the Dirichlet total of $O$ extended by zero. In a large ball about the origin the difference $V=\widetilde U_A-Z-\widetilde w_0$ satisfies
\[
       \|V\|_{L^2(B_{C' L})}\le C L e(w_0),\qquad
       \|V\|_{H^1(B_{C'L})}\le L^{C_9}\quad(e(w_0)\le1).
\]
Indeed (167) and the transposition argument preceding it in [coverage.md](coverage.md) give the first bound on $G_A$, and the difference is zero in $A$. The second follows from that bound, the polynomial ambient energy estimates there for the two true totals, and the energy identity for the full Dirichlet mode. Choose the housing with fixed enlargement throughout.

At the actual radius $b(\omega)$ of $B$, $V$ has trace $U_A$ on the strip. By the one-dimensional trace inequality along rays over fixed radial intervals about the reference graph,
\[
              \int_{\rm strip} |U_A(b(\omega)\omega)|^2 L^2d\omega
                                  \le L^{C_{10}} e(w_0).
\]
Here and below use ray directions of the strip, on which the actual graph is exposed with clearance, and radial Fubini for the zero extensions. The inequality follows by bounding a point value squared by the interval integral of $C|V|^2+2|V V_r|$ and applying Cauchy–Schwarz. Thus the same norm at the reference graph costs at most $L^{C_{11}}(e(w_0)+\eta^2)$ using (191). If the maximum in (193) has size $m_0$, the smooth field on the reference graph has modulus at least $m_0/2$ on a subdisk of radius $\min(c,m_0 L^{-C_{12}})$ by the polynomial gradient bound. The angular measure multiplied by $L^2$ there is comparable to area. This proves the first part of (196).

#### 2.2. Reaching the common fluid from infinity

Let $W=U_A-U_B$ in the unbounded common fluid. Its representation is the difference of (191) with no plane left, and total measure norm bounded by a fixed power of $L$. Fix a large $K_0$, to be chosen at the end. Suppose the second inequality of (196) fails. For sufficiently large $C_8$ depending on $K_0$ this implies
\[
                |W|\le \exp(-K_0 L\ell^3)
             \quad\text{for }|X|\ge C_{13} L                       \tag{197}
\]
with a numerical enlargement of the original housing. Here is a proof including the high harmonics. At observation radius $r$ large compared with $C L$, multiply the outgoing kernel by $r e^{-ir}$ and write the resulting function as a holomorphic function of $\omega\cdot Y$ in $|\omega\cdot Y|\le 8 C L$. The analytic square root near $r$ differs from $r$ by $O(L)$ there, so the function is bounded by $\exp(C' L)$. Taylor truncation at degree $j-1$ bounds the $L^2$ norm of its degree $j$ spherical row after integration against the wall measures by $\exp(C''L) 8^{-j}$. The addition theorem gives a further cost $O(\sqrt{j+1})$ for the supremum norm. Thus degrees past $N=\lceil C_{14} K_0 L\ell^3\rceil$ are negligible for large $C_{14}$.

The degrees through $N$ are bounded by the measured norm times a polynomial in $N$ and $\max_{j\le N}|r h_j^{(1)}(r)|$, by the outgoing radial equation and its normalization at infinity. The latter maximum is at most $\exp(C(N+1)\log(2+N/L))$. Apply the three-term recurrence starting from degrees zero and one, with per-step growth at most $1+(2j+1)/r$ on the maximum of two consecutive moduli. As $\log(2+N/L)\le C\log\ell$ for large $L$ at fixed $K_0$, choosing $C_8$ last proves (197).

At all points $X$ within any fixed bounded distance of $P$ satisfying $w\cdot(X-P)\ge D$, we next have
\[
                             |W(X)|\le L^{C_{15}}\exp(-c K_0\ell^3). \tag{198}
\]
Continue $W(X+z w)$ to the right half-plane $\Re z\ge0$. Every source has real longitudinal separation at least two. Thus all continued distances have real part at least two and imaginary part bounded by $|\Im z|$ by the square-root formula of §1. The bound $L^{C_{15}}e^{|\Im z|}$ follows. Take $R=C_{16}L$ large enough that the positive segment $[R,2R]$ satisfies (197). In the half-disk of radius $4R$ slit by this interval the harmonic measure of the slit at $1$ is at least $c/R$. After dividing by $R$ that measure is uniformly positive on the compact middle part of a fixed small semicircle inside the slit radius, by positivity and compactness. Compare on the smaller half-disk with harmonic extension of a nonnegative smooth bump there, zero on the vertical diameter. Its value at $1/R$ is bounded below by $c/R$ by the disk Poisson kernel with odd reflection.

An upper harmonic majorant for $\log|W|$ before using the slit bound is
\[
 C_{17}\ell+C_{18}\left[
       x+\frac1\pi\int_{-8R}^{8R}
          |\tau|\frac{x}{x^2+(y-\tau)^2}\,d\tau\right],
                 \qquad z=x+iy .
\]
Indeed the integral over $[y-x,y+x]$ alone is at least a fixed multiple of $|y|$ by symmetry and convexity, and the boundary values give the same inequality on the diameter. At $1$ the cost is $O(\ell)$. Subtract $K_0 L\ell^3$ times the slit harmonic measure and use the maximum principle. This proves (198) at distance one further along the line. To obtain it at $X$ start instead at $X-w$, with clearance one, which obeys the same bounds.

#### 2.3. Reaching the trace without smooth perturbation bounds

Move in the radial direction $n$ from any tested point of the reference arc, starting a fixed small distance outward and ending at a fixed bounded distance with strict support clearance in (198). This segment has a tube of fixed positive radius in the common exterior. Indeed both radial graphs remain below it on a fixed physical neighborhood of the ray by the reference slope, $\eta$ and the clearance to $A$. Decrease the tube width depending on the positive starting distance. At the far end use $n\cdot w\ge c$. Both totals have polynomial bounds there and in the tube by (191). Three-ball propagation in a fixed finite chain gives
\[
             \|W\|_{L^\infty(B_*)}\le L^C\exp(-c' K_0\ell^3)
\]
on a ball of fixed radius near the start. For example lift to the harmonic functions $e^t W(X)$ in dimension four and use logarithmic convexity of spherical $L^2$ means from the orthogonal Taylor series and the interior mean value estimate. Constants can depend on the fixed starting distance, which may be taken as small as any required fixed constant.

Let $\eta>0$ be the allowed upper bound, increasing zero to this bound if necessary. Shift the reference graph radially outwards by $2\eta$. This leaves uniform analytic graph bounds on smaller patches since the radius is comparable to $L$ and the normal is uniformly transverse to the radius. The shifted analytic surface lies outside $B$ on the chart. On a fixed small patch centered at the shifted point we have
\[
                 \|U_B\|_{L^2(dS)}\le L^C\sqrt\eta .
\]
This follows by integrating the radial derivative over length at most $3\eta$ from the zero boundary value, using the ambient polynomial energy of [coverage.md](coverage.md) §1. Surface measure is on the uniformly controlled shifted graph.

Take a smooth small comparison domain outside this graph, with a portion of its boundary equal to the patch and diameter less than one. Uniform $C^2$ charts result by flattening, choosing a fixed rounded domain with flat base, and transporting back. All interior points belong to $G_B$ by radial ordering and after shrinking are in $G_A$. Solve the Helmholtz Dirichlet problem there with trace a smooth localization of the small data $U_B$ on the analytic patch, identically those data near the center, zero elsewhere. Call the solution $H$. We have
$\|H\|_{L^2}\le C L^C\sqrt\eta$.
Indeed the zero-boundary inverse on $L^2$ has uniform $H^2$ estimates by coercivity, flattening and the Dirichlet boundary estimate under the uniform smooth chart bounds. Its normal derivative in $L^2$ tests the given data by Green's formula. Existence uses smooth data for each fixed geometry.

The solution $U_B-H$ has zero trace on an analytic patch. By the homogeneous continuation proof in [pressure-ball.md](pressure-ball.md) §2, it extends across a uniform smaller patch with polynomial bounds from its ambient $L^2$ norm. Lift to dimension four, flatten the analytic boundary, and differentiate tangentially in the homogeneous Dirichlet energy estimate. The coefficients are independent of the normal coordinate, with derivatives bounded by $C^{j+1}j!$. On shrinking boxes the energy estimates at order $j$ cost $C^{j+1}j!$ times the original norm, and the equation recovers higher normal derivatives with another geometric factor. The Taylor extension radius is independent of the solution norm.

Thus $U_A-(U_B-H)$ is a polynomially bounded Helmholtz field across a fixed ball about the shifted center. Choose $B_*$ inside this ball on the outward side, where $H$ has its small interior bound. A fixed number of three-ball steps to the center gives
\[
 |U_A|\ \le\ L^C\left(e^{-c' K_0\ell^3}+\sqrt\eta\right)^{c''}
\]
there, since $U_B-H=0$ on the shifted graph. Return to the unshifted point at cost $L^C\eta$. All choices can be made uniformly on the arc. Taking $C_6,K_0$ sufficiently large and then $C_8$ sufficiently large contradicts (193). This proves (196), hence a lower bound for the true odd column, whose norm differs from the full difference by a factor two.

### 3. A compact physical realization of the design, and the failure of its nonlinear correction

Take $h=1/L$, $d=e_3$ and $R$ the half-turn about this axis. We specify scaled coordinates $\bar X=X/L=(y,z)$. Use the translated quadratic in §5 of [saddle.md](saddle.md),
\[
         f(x)=-1-1/16+\tfrac14((x_1-3/2)^2-x_2^2).
\]
At $y_0=(1,0)$ it has value $-1$ and slope $(-1/4,0)$. Use any fixed $m\ge1$, $\kappa=1/2$, and the **exact** solution $\sigma$ of (189). Denote the two graph leaves at $\tau=\mp\sigma/2$ by $z_A^*(y),z_B^*(y)$ in that order. Explicitly the leaf at $\tau$ has graph
\[
 z_\tau=-1-1/16-\tau+
               \tfrac14\left[\frac{(y_1-3/2)^2}{1+\tau}
                                     -\frac{y_2^2}{1-\tau}\right].
\]
Both leaves are transverse to rays from the origin on a fixed small neighborhood of $(1,0,-1)$. Indeed the scalar $z-y\cdot\nabla z$ at the limit point is $-3/4$. Write $\alpha_h,\beta_h$ for their scaled radial functions on a common fixed angular disk there. Take the disk sufficiently small that $\omega_1>1/2$ and the radii are between $1$ and $2$. There $\beta_h-\alpha_h\ge c h$, by the negative derivative of the height in $\tau$ bounded away from zero, radial transversality, and $\sigma/h\to\pi m$. In particular the proposed local illuminated walls are ordered correctly.

Take
\[
 \begin{split}
 P&=L(y_0,z_B^*(y_0)),\qquad
     w=(1,0,\partial_1 z_B^*(y_0))/|(1,0,\partial_1 z_B^*(y_0))|,\\
 \gamma(t)&=L(y_0+t w_\perp/L,\ z_B^*(y_0+t w_\perp/L)).
 \end{split}
\]
Thus $w\cdot d<-1/6$ and $w\cdot P>L$ for large $L$, and (192) holds. Decrease the angular disk to ensure $w\cdot\omega\ge1/2$. As baseline normalized radial graphs take
\[
      \alpha^0=\tfrac14[1-\omega_1/(1+\omega_1^2)],
                  \qquad \beta^0=\alpha^0\circ R .
\]
Take a smooth nonnegative angular cutoff $\chi\le1$ compactly supported on the disk, one near its center direction $(1,0,-1)/\sqrt2$. Take a smooth $0\le\theta\le1$ equal to one through $3$ and zero above $4$. On this disk interpolate **both** radial functions, with common weight
\[
             \chi(\omega)\theta\big(w\cdot(L\beta_h(\omega)\omega-P)\big)
\]
on the proposed saddle values and the rest on the baseline. On the rotated disk exchange the radii by rotation. Elsewhere keep the baseline. Multiply by $L$ to obtain the physical radii $a,b$.

Both materials are smooth radial balls with connected entire walls and exteriors. Their radii are ordered strictly on each side of $\omega_1=0$, have one orthogonal transverse seam by the unchanged baseline jets, and have $|A\triangle B|\ge c L^3$ by the untouched area. The true common fluid is connected and the difference room over the positive hemisphere is connected. All the support inequalities of §2 hold with $D=7$. On the disk each candidate positive-radius value used with nonzero weight has longitudinal projection at most $w\cdot P+4$, or is a baseline value. On the rotated disk the directions have negative $w$ projection by shrinking the original disk. No interior radial segment violates the same upper bound.

For any fixed $-1\le t\le D+2$ the point $\gamma(t)$ is on the proposed $\beta_h$ leaf, and the actual $A$ radius below it on the disk is at most $L\alpha_h$. Uniform slope bounds for the two reference leaves give fixed positive Euclidean clearance by the radial gap, also in a small fixed-width strip. In fact on nearby rays at angular distance at most $c'/L$ one retains at least half the radial clearance to the point by taking $c'$ small. More distant rays stay a fixed positive Euclidean distance from the point, whose radius is comparable to $L$. On the tested interval $[-1,0]$ the weight is one including a fixed-width surrounding strip of sufficiently small width. The analytic graph and transversality estimates there follow directly from the quadratic. The same compact design includes a fixed **scaled** disk strictly behind the cutoff along the negative tangent, where the two exact saddle leaves are retained.

Thus the actual physical pressure over every spectral combination and the full odd column of these compact half-turn pairs obey (196). These bounds persist for all designs staying within the specified patch tolerance and preserving the fixed clearance and support margins, even replacing the entire baseline and changing every normal derivative. They do not require the reference patches to remain exact or the eigenvalues to remain fixed. For example one may approximate the radial functions uniformly to much better than this tolerance by polynomial restrictions while keeping the seam. Approximate the even midpoint minus $1/4$ and the odd signed half-gap minus its baseline value, each after division by $\omega_1^2$, by polynomials with the correct rotation parity. Both quotients are smooth by the untouched band. Restore the factor and baseline. The sign follows by the original lower bound on the gap divided by $|\omega_1|$ in each fixed geometry, and the seam jets through order one are unchanged. Choose the accuracy separately for each $L$ before the inequalities are applied. A polynomial representation for the wall does not truncate the physical field.

The first lifting failure here is a lower bound on an actual exposed trace, followed by full conormal and far-field bounds. There is no control of designs that move the rim by a wavelength, leave an intervening obstacle on the escape side, or remove the required arc. In particular the all-order local agreement of the two rows in (190) gives no estimate paying the **compact** residual below (196).
