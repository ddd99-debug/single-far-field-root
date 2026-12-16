# NCT23-01. A whole-profile scale and its Green-function oscillation

Use the physical experiment and single axial puncture alternative of R2243, on the same two-sheeted cover and with the profiles $G_\sigma,H_\sigma$ of N169. The two signs are the true plane and its continued conjugate. Set $R>4$, $L>R+2$, $K>kL$ and $1/2<\alpha<1$, for example $\alpha=3/4$. On $0<|b|<1/2$ put
\[
 w_T(r)=KT\max\{1,(r/(LT))^\alpha\},\qquad
 \lambda(b)=\inf\{T\ge1:\log|H_\sigma(t,b)|\le w_T(|t|)
                    \text{ for }|t|\ge R,\ \text{both signs and both marks}\}.
                                                                    \tag{1}
\]
The weighted power in (1) is the parent branch's proposal. Define
\[
 \mathcal U=\{b:0<|b|<1/2,\
       R<|a|<L\lambda(b)\text{ for some joint point over }b\}.
\]
We prove the following facts.

* The infimum is a minimum and $\lambda$ is continuous. Its logarithm on $\mathcal U$ is locally Lipschitz with one constant $D=D(k,K,L,\alpha,R)$. Only local distances are used. On the smaller scale $|a|\le c\lambda$ one can use any $c\le L$ with an open-band margin as above.
* On any part of $\mathcal U$ lying in a disk of radius $\delta$, the oscillation along projected Brownian motion until first exit exceeds $q$ with probability at most $2\exp(-c q/\delta)$ from every interior start, with constants independent of the shape. The logarithm there has a single-valued harmonic approximation with uniform error $\le C\delta$.
* Along a sequence of actual joint points with $s=|a|\to\infty$, one has $\lambda(b)/s\to0$. At any sequence with $\lambda(b)/s\le c_0<\infty$ and any fixed $C$, the left side of the initial estimate (C) of N169 is at most
\[
                  K\max\{c_0,c_0^{1-\alpha}(C/L)^\alpha\}.          \tag{2}
\]
In particular, when $\lambda/s\to0$, the bound is zero for **every** fixed $C$. For bounded $\lambda/s$ the estimate depends on $C$, with growth strictly slower than $C$. Use care if the original uniform-in-$C$ form of (C) is needed.

## 1. Local estimate with no projection derivative

For fixed nonzero $b$, locally uniformly in $b$, one has
$\log^+|H_\sigma(t,b)|\le C_b(1+\sqrt{|t|})$ on the whole cone by the normal expansion R2243 and the interior Cauchy estimate of NDS-03. Thus the tail constraint at $T=1$ holds strictly outside a locally fixed large radius. On the remaining compact set use $\ell=\log^+|H_\sigma(t,b)|$ and
\[
 P_r(\ell)=\min\left\{\frac{\ell}{K},
          \left(\frac{L^\alpha \ell}{K r^\alpha}\right)^{1/(1-\alpha)}
                                                       \right\}.
\]
Direct inversion of $w_T(r)$ gives
$\lambda=\max(1,\sup_{\sigma,t}P_{|t|}(\ell))$. The sup includes both marks. This proves continuity, attainment, and local Lipschitz continuity with a possibly nonuniform local constant at first. Indeed on compact cone pieces the parameter derivatives of $H_\sigma$ are bounded, $\log^+$ of the modulus is Lipschitz at the cutoff 1 and $P_r$ is locally Lipschitz in $\ell$. Openness of $\mathcal U$ follows from local normalization and nonconstant projection of the joint curves. No assumption that a maximizing branch of the physical curve is regular is involved.

Fix $b\in\mathcal U$, put $T=\lambda(b)$ and choose a joint point in the band. By the true weighted meridian PDE and plane,
\[
 G_{\sigma,t}=H_\sigma,\qquad
 \partial_bH_\sigma=V(t,b)G_\sigma,\qquad
 G_\sigma(a,b)=-\sqrt{a-b}\exp(\sigma ik(a+b)/2),\qquad |V|\le C_R .
\]
The first-height primitive is taken at the actual radial mark, and paths in the double cone reach either determination. Integrate from $a$ to the inner rim, change argument there by at most $4\pi$ and continue radially to $t$. For $r=|t|$ and $q=r/(LT)$, this gives
\[
 \begin{split}
 e^{-w_T(r)} |G_\sigma(t,b)|
 &\le C\sqrt T\, e^{-(K-kL/2)T}+C T
      +{\bf1}_{q>1}\int_{LT}^{r}
                 \exp(w_T(x)-w_T(r))\,dx  \\
 &\le C T+C{\bf1}_{q>1}q^{1-\alpha}.                             \tag{3}
 \end{split}
\]
Indeed the derivative of $w_T(x)$ on the last segment is at least
$(K\alpha/L)q^{\alpha-1}$. The geometric constants include $L$ and the bounded inner turn. In particular the true plane forcing at the anchor, with its exact coefficient, has been included on both signs.

Only a maximizing index in (1) can increase $\lambda$ to first order. At such an index with $P_r(\ell)=T$ one has $|H_\sigma|=\exp w_T(r)$, and (3) gives
\[
 |\nabla_b\ell|\le C(T+{\bf1}_{q>1}q^{1-\alpha}),\qquad
 |\partial_\ell\log P_r(\ell)|\le
          \frac1{(1-\alpha)KT\max(1,q^\alpha)} .
\]
The last inequality holds on both sides at the corner by the two explicit formulas. Their product is bounded uniformly since $1-\alpha\le\alpha$. For clarity, take any segment in a disk of $\mathcal U$ and any positive difference quotients of $\log\lambda$ along that segment. Use a maximizing index at the later point and a converging subsequence of these indices in the common compact piece. At a positive increment the index can be chosen among the profile indices even when the earlier value is 1. The limit is active at the earlier point. The modulus is nonzero there, and the two smooth functions in the formula for $P$ have the indicated one-sided bounds by continuity, using only the active piece or both pieces at a tie. Thus the upper directional derivative of $\log\lambda$ is bounded by $D$. Integrate along the segment using the already established local Lipschitz property, or use the same argument in the reverse direction. This proves the first assertion, including the floor at 1.

The area fourth norm in (2) costs an additional $O_C(\log s)$ in its logarithm relative to the supremum, so (2) follows from (1). No power-growth hypothesis on the physical singularity has been made.

## 2. A planar Green estimate
Let $\mathcal U$ be any planar open subset of a disk of radius $\delta$. Let $F$ be real-valued locally Lipschitz with local constant at most $D$ throughout $\mathcal U$. Only disks contained in $\mathcal U$ are used. For Brownian motion $B$ from $x\in\mathcal U$, up to the first exit $\tau$, one has
\[
 \Pr_x\big\{\sup_{0\le v<\tau}|F(B_v)-F(x)|>L\big\}
                 \le 2\exp(-c L/(D\delta)).                          \tag{4}
\]
The constants are absolute. There exists a single-valued harmonic function $w$ on each component with
\[
                       |w-F|\le C D\delta .                         \tag{5}
\]

Indeed use a relatively compact smooth subdomain and its positive Dirichlet Green function $G$ with pole $x$, normalized by $-\Delta G=2\pi\delta_x$. Comparison with the disk of radius $2\delta$ centered at the pole gives $G\le\log(2\delta/|x-y|)$. On the $m$-th layer $m<G<m+1$ with $m$ a nonnegative integer, the integral of $|\nabla G|^2$ is $2\pi$, by testing the Green equation against $\min(1,(G-m)_+)$. The layer's area is at most $4\pi\delta^2e^{-2m}$. Cauchy-Schwarz and summation thus give
\[
                      \int |\nabla G|\le C \delta.
\]
For any such $F$ the Green representation and integration by parts, using $G=0$ at the boundary, show that the harmonic extension of its boundary values differs from $F$ by at most $CD\delta$. Apply the formula first to smooth approximations by convolution on a neighborhood of the closure. The point singularity causes no extra term in this integration by parts since $\epsilon\log(1/\epsilon)\to0$. Harmonic compactness along a smooth exhaustion gives (5) locally and by diagonalization on each component. To get (4), exhaust the component of $x$ in $\mathcal U\cap\{|F-F(x)|<L\}$ and use the same representation for $|F-F(x)|$ on the exhaustion domains. Fatou's lemma at the first $L$ crossing before exit gives probability $\le CD\delta/L$. At every successive crossing of a displacement $2CD\delta$ measured anew from the last point, the conditional chance of another is at most $1/2$. The strong Markov property proves (4) by decreasing $c$ if necessary.


Apply this to $F=\log\lambda$ on the open portion of $\mathcal U$ in the disk. For a continuing lift the estimate holds up to any earlier stop, and includes nonzero stopping points by continuity. In any conformally equivalent clock the same bound holds. The local gradient argument in §1 uses no bound on the length of a trajectory or on the geometry of this portion.

## 3. Large ratios on actual lifts

Fix an arbitrarily small angle interval of straight unit directions $v$ near the positive real axis with $0<\Im v<c$ and closure inside that open angular interval. On an unbounded joint component take a sufficiently large start as in NTL-ray-area §1. That proof supplies a regular straight lift to every finite time for almost every such $v$. Fix one such lift $a(u)=a_*+vu$, $u\ge0$. We use $b(u)\to0$ uniformly on its tail, by R2243. Put $p=k|\Im v|/2$. We show, for $r=|t|\ge R$,
\[
           \log^+ |H_\sigma(t,b(u))|\le p u+o(u)+C\sqrt r .         \tag{6}
\]
Here $o(u)$ and $C$ can depend on the chosen lift but are uniform in $r$ and in the signs and determinations.

Recall NDS-03 on a fixed finite angular strip with both turns, chosen to contain the direction range of $a(u)$ with margin and both marks of $t$. One may use a slightly smaller fixed inner radius $R'>4$ for the strip. The moving norm with exponent $\eta$ is the supremum weighted by $e^{-\eta\,\mathrm{dist}(a,t)}$ in intrinsic Euclidean distance there. For $0<\eta\le1$ the formulas for $W,\Psi,K_0$ in that proof give
\[
 \|W^{\pm1}\|_{a,\eta}\le \exp(C|b|/\eta),\quad
 \|K_0\|_{a,\eta}\le C|b|\exp(C|b|/\eta),\quad
 \|\Psi_\sigma\|_{a,\eta}\le C|b|\sqrt{1+u}\exp(pu+C|b|/\eta).
\]
These estimates follow by integrating the bounded $V$ and $P_\sigma(a,\xi)$ in the auxiliary $\xi$ variable, with $\|L(a,\xi)\|\le C/\eta$; the constant in front of $1/\eta$ is independent of $\eta$. The rank-one equation there is
\[
 \frac{dZ_\sigma(t)}{du}
   =v K_0(t;a,b)\,[Z_\sigma(a)+P_{\sigma,t}(a,0)],\qquad
                    H_\sigma=W Z_\sigma+\Psi_\sigma .
\]
For each fixed $\eta>0$, moving the center along the line costs at most $\eta$ per unit time in the logarithmic upper norm derivative. Thus the upper derivative of $\|Z_\sigma\|_{a,\eta}$ is at most
\[
 (\eta+C_\eta|b|)\|Z_\sigma\|_{a,\eta}
                +C_\eta |b|\sqrt{1+u}\,e^{pu}.
\]
The starting norm is finite by the fixed-$b$ growth bound. Integration gives
$\limsup_{u\to\infty}u^{-1}\log^+|Z_\sigma(a(u))|\le\max(\eta,p)$,
since $\int_0^u |b(y)|\,dy=o(u)$. Let $\eta\downarrow0$. In particular the maximum of the bracket in the rank-one equation up to time $u$ is at most $\exp(pu+o(u))$ in modulus.

To control every $r$, now take $0<\eta\le1$ arbitrary. At the initial point $\|Z_\sigma(0)\|_{a_*,\eta}\le C\exp(C/\eta)$ from the growth bound $C\exp(C\sqrt r)$ and the inverse formula. Integrate the rank-one equation up to $u$ measuring the result in the norm centered at $a(u)$. Transport of the kernel from the center $a(y)$ to $a(u)$ costs at most $e^{\eta u}$. The displayed kernel bounds and the bracket estimate give
\[
       \|Z_\sigma(u)\|_{a(u),\eta}\le
           C(1+u)\exp(pu+o(u)+\eta u+C/\eta),
\]
where the $o(u)$ from the scalar bracket is independent of this new $\eta$. Return by $W,\Psi_\sigma$ and use
$\mathrm{dist}(a(u),t)\le r+u+C$. Choosing $\eta=(1+r+u)^{-1/2}$ proves (6). This proof retains the full exponential type of the scattered profiles on the large test region, where a bound in an arbitrary fixed exponential weight alone would not suffice.

For every $c_1>p/K$, let $T=c_1 u$. The right side of (6) is below $w_T(r)$ for large $u$, uniformly on $r\ge R$: on $r\le LT$ the square-root term is $O(\sqrt u)$, and beyond $LT$ it is $O(\sqrt u)(r/(LT))^\alpha$. Hence $\limsup \lambda(b(u))/|a(u)|\le p/K$. Choose successively smaller angular intervals and sufficiently late times on the corresponding lifts. This gives the claimed sequence with ratio tending to zero.

The proof is for the single axial puncture alternative only. These points need not be normal maxima of the height envelope. Neither the Lipschitz estimate nor its harmonic approximation applies without a point in the specified band. An additional incoming term alters the anchor in (3) and the rank-one forcing in §3; size on a real observation sphere alone does not justify the same complex estimates.
