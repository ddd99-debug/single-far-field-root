# Exclusion of outgoing oblique poles near a cylindrical opening

## Statement

Let $X=(x,u)$, $u\in\mathbb R^2$, $r=|u|$, $D=\{r<R\}$, $R>0$. Use a smooth real graph $f$ on $\bar D$ satisfying $f=0,\ \partial_r f=1$ on the circle. Extend its height by zero outside $D$ to get $h$, and take $L=\{x<h(u)\}$. Write $b=\nabla_u f$, $J_f=(1+|b|^2)^{1/2}$ and $\zeta=V|_{x=f}$.

An oblique pole at $k$ means a nonzero outgoing solution
$$
 (\Delta+k^2)V=0\quad\text{in } L,\qquad V|_{x=0,r>R}=0,\qquad
 J_f\partial_\nu V=\operatorname{div}_u(b\zeta)\quad\text{on }D.
 \tag{1}
$$
Use $H^1$ on bounded truncations up to the rim, the outward normal of $L$, and the outgoing spherical condition at infinity after odd reflection across the plane. At $k=0$ use the decaying harmonic end. For the natural weak form the graph trace and test trace are extended by zero across the circle and paired in $H^{-1/2},H^{1/2}$ with a smooth extension of $b$. The proof will even use only the equation in the fluid and the two face conditions off the rim, with this energy requirement.

**Theorem.** Fix $0<4\delta<R$, a finite height bound $H_*>0$ and a finite frequency bound $K>0$. There is $\varepsilon>0$ with the following property. Suppose $f$ is radial on $R-4\delta<r<R$ and for some $0\le H\le H_*$ satisfies
$$
 -\varepsilon\le f\le H+\varepsilon\quad\text{on }\bar D,\qquad
 |f-H|\le\varepsilon\quad (r\le R-\varepsilon).
 \tag{2}
$$
Then (1) has no pole in
$$
                           |k|\le K,\qquad \Im k\ge 0 .
$$
The middle of the cap can be nonradial. The fixed-width collar can be arbitrarily thin. There is no common slope bound or convergence of any derivatives, no monotonicity on the transition annulus, and no restriction on the number of its height oscillations. The case $H=0$ is included. The bound need not be uniform as the allowed heights, aperture radii or frequencies become unbounded, or as the fixed collar width tends to zero.

In particular very steep walls around a finite positive cylinder cannot create a real or upper-half-plane oblique pole by this degeneration, even if the closing wall is adjusted to tune a bounded-room eigenvalue. Smooth graphs with a positive disk, a negative annulus and two orthogonal crossing circles are included. In the physical graph setting with the prescribed unit tangent plane $p=e^{ik d'\cdot u}$, $|d'|=1$, equality of the complete complex far fields of a body and its mirror forces (1) when $L$ lies in its own fluid, the graph is its genuine wall and the exterior plane belongs to the unbounded common fluid. Nonvanishing in (1) then follows from the exact incidence, as checked at the end.

## Proof

The proof uses the outgoing **primal** primitive. In particular it never invokes ordinary mixed energy uniqueness for the vertical derivative of a transposed pole vector. That derivative can carry a singular term of order $-2/3$ at the rim. There are two other issues in this limit. A kernel could concentrate at diverging angular order and the opening angle changes from $3\pi/4$ to $3\pi/2$ for a positive limiting cylinder. We prove a uniform exponential angular tail and use the same local comparison on each fixed order.

### 1. Primitive and a uniform mixed estimate

Suppose there is a sequence of poles for graphs $f_j$ as in (2) with $\varepsilon_j\downarrow0$, $H_j\to H\in[0,H_*]$, $k_j\to k$ in the stated set. We pass to subsequences without changing the notation. Use the subscript $j$ when the geometry is important. We write $L_0$ for the limiting domain
$$
           \{x<0\}\ \cup\ \{r<R,\ x<H\}.
$$
The limiting Dirichlet part is $x=H,r<R$ together with $r=R,0<x<H$. In the mixed problem for the primitive below, the remaining plane $x=0,r>R$ carries the Neumann condition.

For each pole there is an outgoing primitive $W$ in the subgraph, with $W_x=V$, even at the end. Here are the details, suppressing $j$. Multiply the odd end of $V$ by a smooth radial cutoff zero inside a large ball and one outside a larger ball. Applying $\Delta+k^2$ gives a smooth compactly supported odd source $s$. Its vertical primitive $s_0=\int_{-\infty}^x s(t,u)\,dt$ is compactly supported and even. The outgoing convolution
$$
                   -\frac{e^{ik|X|}}{4\pi |X|}*s_0
$$
has derivative equal to the cutoff field by entire outgoing uniqueness, also at zero by decay. Continue this primitive by vertical integration of $V$ from a fixed far negative plane. Its Helmholtz residual has zero $x$ derivative and is zero initially, hence zero throughout the subgraph. It agrees with the same outgoing primitive on the connected negative end. Local $H^1$ up to the graph follows by integrating the tangential weak derivatives of $V$ over bounded vertical intervals. On the free plane $W_x=0$.

In fact $g=-W(f(u),u)$ belongs to $H^1(D)$ and satisfies
$$
                         (\Delta_u+k^2)g=0 .
 \tag{3}
$$
The trace assertion follows by differentiating the vertical integral in $u$. This gives integrals of the weak derivatives of $V$ and the product of $\nabla f$ with the $L^2$ trace of $V$, for each fixed graph. One can approximate $V$ in $H^1$ on bounded truncations by smooth extensions in this calculation. Twice differentiating the graph value for a smooth field gives
$$
 (\Delta_u+k^2)(W|_f)=\operatorname{div}_u(b\zeta)-J_f\partial_\nu V .
$$
Indeed the expanded expression is $(|b|^2-1)V_x+2b\cdot\nabla_u V+(\Delta f)V$ evaluated before restriction. For compact subpatches use the graph $f-\tau$ and let $\tau\downarrow0$. The traces converge locally in $L^2$ and the conormals converge in distributions by Green's identity with a smooth extension of each graph test. This gives (3).

The field $W$ is the outgoing mixed solution with Dirichlet trace $-g$ and free-plane Neumann trace zero. To verify its weak equation across the rim, first use bounded energy tests vanishing on the Dirichlet face and cut them off near the circle with a logarithmic cutoff from distance $\tau^2$ to $\tau$. The squared gradient cost of the cutoff alone is $O(1/|\log\tau|)$. Then truncate general energy tests. The same observation applies to piecewise smooth limiting faces below.

We recall the elementary exterior facts used here. Truncate at a fixed large sphere enclosing the entire perturbed part. On the lower hemisphere use the outgoing spherical Dirichlet-to-Neumann operator on **even** extensions for $W$. For the odd version use odd extensions of traces of functions vanishing on the plane at the end. Boundedness of these trace extensions follows by reflecting the volume functions there. On harmonics of order $l$ the multipliers at radius $B$ are
$$
 \lambda_l=k h_l^{(1)\prime}(kB)/h_l^{(1)}(kB)
                =-(l+1)/B+O(1).
$$
There are no poles in the given compact set. A zero would give a nonzero homogeneous exterior Dirichlet solution, excluded by integration for $\Im k>0$ and by the Wronskian for real nonzero $k$. At zero take the removable value. The uniform estimate follows, for $z=kB$, by factoring the spherical Hankel function into a nonzero constant times
$$
 e^{iz}z^{-l-1}\sum_{n=0}^l
 \frac{(-2iz)^n}{n!}\prod_{a=0}^{n-1}\frac{l-a}{2l-a}.
$$
The formula follows by substituting the terminating series in the radial equation. The sum tends to $e^{-iz}$ normally with its derivatives. Thus the operator has a fixed negative principal part at zero and a uniformly bounded remainder on $L^2$ continuous in operator norm there. For the continuity of this remainder use that the logarithmic derivative of the exponential times the sum tends uniformly to zero. The kernel convention for negative real $k$ is the conjugate of the outgoing positive-frequency convention.

For either limiting or finite domains the homogeneous mixed equation with this end condition has zero kernel. At real $k\ne0$ take imaginary flux and use exterior uniqueness and continuation. At $\Im k>0$ integrate over the full domain, using the imaginary or the real energy identity according to whether $k^2$ is nonreal or negative real. At zero use decaying harmonic energy. These arguments apply to other homogeneous Dirichlet and Neumann partitions as well, using the odd end for a Dirichlet exterior plane. The forms are the volume energy with mass $-k^2$ and the negative end operator, hence coercive up to compact terms by the preceding bounds. In particular $g\ne0$, since otherwise $W=0$ and $V=0$.

Normalize $\|g_j\|_{H^1(D)}=1$. Then on the fixed spherical truncation
$$
                         \|W_j\|_{H^1}\le C .
 \tag{4}
$$
For this bound lift the trace by a negative planar $H^1$ extension of $g_j$, independent of $x$ near all graph points, with a fixed spatial cutoff. The lifts have bounded $H^1$ norm. The differences from the lifts have zero graph trace. Extend those differences by zero over the graph in the fixed Lipschitz truncation of
$$
                     \{x<0\}\ \cup\ \{r<R,\ x<H_*+2\}.
$$
These are $H^1$ extensions with unchanged norms. This follows by zero extension across the Dirichlet graph in the interior of the fixed domain. The traces on its vertical side at $x>0$ are zero, since $f_j$ vanishes at $r=R$. If the norms were unbounded, divide by them. A weak $H^1$ subsequential limit is zero above the limiting cap inside the cylinder and has zero trace on the cap and vertical side, using also the trace on the fixed side. This applies to the flat case $H=0$ as well. It solves the homogeneous limiting mixed equation. Indeed smooth tests away from the limiting Dirichlet faces, allowed to meet the free plane and sphere, pass directly for large $j$. Such tests are dense in the limiting energy test space by logarithmic cutoffs at the edges, then ordinary Dirichlet approximation on smooth faces. By uniqueness the limit vanishes. Compact volume and spherical $L^2$ convergence and the real part of the form give convergence of the gradient to zero, a contradiction. This proves (4).

If $g_j\to g$ in $H^1(D)$, use the same bounded linear extension for all lifts. This argument then shows that the limits in the fluid are the unique mixed solution $W_0$ with trace $-g$ on the cap and the corresponding trace of the negative planar extension on the vertical side. In particular that side value is $-g|_{r=R}$. In passing the equation one can add the lifts back on every test away from the limiting Dirichlet boundary. Convergence in the interior and on compact free-plane patches is smooth by interior estimates and even reflection.

### 2. A comparison at an arbitrarily steep mouth

Here is the local estimate used twice below. In the meridian plane take $s=r-R$ as horizontal coordinate and $x$ as vertical. Let $t>0$ be small. Over $0<s<t$ take the rectangle $-t<x<0$. Continue it to the left by $-t<x<F(s)$ for $-t<s<0$, using the component adjacent to the rectangle. The cut at $s=0$ for $-t<x<0$ is of course included. Assume $F$ smooth with $F(0)=0,\ F'(0)=1$. The left endpoint is the nearest point with $F=-t$ if one is encountered, otherwise $-t$. Call this planar Jordan domain $D_t$. It is allowed to rise far above the rectangle. It could have a cusp at its left endpoint. Write
$$
 P=(0,0),\quad N=(0,t)\times\{0\},\quad
 B_t=\{s=t,\ -t/2<x<-t/4\}.
$$
Use the Neumann condition on $N$, zero Dirichlet on the true graph from $P$ to the left endpoint, and call all bottom and vertical cuts the artificial part $A_t$. There is **no artificial horizontal cut across the top of a high finger**.

Suppose $v$ is continuous on $\overline{D_t}$, solves $\Delta v+qv=0$ with bounded complex $q$ in $D_t$ and has the indicated homogeneous conditions on the two true faces. Use the even reflection on $N$. Assume
$$
                         v\in H^2\quad\text{near }P .
$$
Up to a constant phase suppose on $A_t$ its values $g$ satisfy, for some nonnegative bounded function $g_0$,
$$
 |g-g_0|\le\eta g_0+b,\qquad g_0\ge a \text{ on } B_t,\qquad
                          a,b,\eta\ge 0 .
$$
With absolute constants $c_0,C>0$, we have
$$
     \eta+\|q\|_\infty |D_t|\le c_0
                     \quad\Longrightarrow\quad a\le C b .
 \tag{5}
$$
Here area, including the whole tall part, is sufficient. The constants are uniform in the graph and the aspect ratio. For simplicity the functions in this estimate can be taken Borel, with the pointwise comparisons understood off finitely many endpoints.

To prove this, map the upper half of the unit disk conformally onto $D_t$ by $\Phi$. Normalize $1,-1,0$ on the diameter to $P,(t,0),(t/2,0)$, respectively, using the boundary homeomorphism for Jordan domains. Reflect $\Phi$ analytically through the diameter. Its two halves can overlap in the physical plane. All we require on the whole disk is
$$
                       \int_{\mathbb D}|\Phi'|^2=2|D_t|.
$$
The even reflection of the upper half disk function $v\circ\Phi$, denoted by $y$, satisfies
$$
                  -\Delta y=Q y,\qquad |Q|\le\|q\|_\infty|\Phi'|^2
$$
in the disk. This follows locally across the diameter by the Neumann condition. The **boundary values** of $y$ are the pullbacks of $g$ extended by zero on the true Dirichlet arc, reflected on the lower half of the circle. Use the same pullback convention for $g_0$ and the indicator of the artificial part.

We give two uniform boundary facts for this normalization.

* The preimage arcs of $B_t$ have length bounded below.
* The preimage of the artificial part stays a fixed positive distance from $1$.

First normalize a full disk map by sending its center to $(t/2,-t/4)$. The lengths then measure harmonic probabilities up to the factor $2\pi$. The two halves of $N$ and $B_t$ each have a fixed lower bound by comparison in the right rectangle. The whole graph arc from $P$ to the left endpoint also has a uniform positive lower bound. To see this after scaling $t=1$, take the polygonal path
$$
 (1/2,-1/4),\quad(-1/2,-1/4),\quad
                (-1/2,1/2),\quad(1/2,1/2).
$$
It has a fixed thin tubular neighborhood avoiding $N$, the sides $s=\pm1$ and the bottom $x=-1$. A left endpoint closer than $s=-1$ lies on the bottom. Only the true graph boundary can meet the tube. Extend its harmonic probability by one outside the domain in the tube. This is a nonnegative superharmonic function, since its complement is nonnegative harmonic and extends subharmonically by zero where it has continuous zero trace. The last point has a fixed neighborhood outside the domain on which the extension is one. The supermean inequality through a fixed finite chain of overlapping balls in the tube bounds the value at the starting point below by a positive constant. For instance take successive centers a distance at most a small fixed $\rho$ apart, using balls of radius $4\rho$ about every point of the next $\rho$-ball. This propagates a fixed fraction of the previous lower bound at each step.

The three diameter points therefore have uniformly separated preimages in the centered disk normalization. Indeed the two intervening halves of $N$ and the complementary arc containing $B_t$ all have lower length bounds. Passing to the prescribed upper half disk uses a fixed boundary homeomorphism and disk automorphisms in a compact family, since the three ordered marked points remain separated. The two stated boundary facts follow by the same lower lengths for $B_t$ and for the true graph arc between $P$ and the first artificial cut.

Next let $G$ be the positive Dirichlet Green kernel of the unit disk and $\mathcal P$ the Poisson extension. For every positive harmonic $H_1$ in that disk,
$$
 \int_{\mathbb D}G(z,w)|\Phi'(w)|^2 H_1(w)\,dw
                       \le C |D_t| H_1(z).
 \tag{6}
$$
Indeed set $\rho=|(w-z)/(1-\bar z w)|$. The two factors $G$ and $H_1(w)/H_1(z)$ are $(2\pi)^{-1}\log(1/\rho)$ and at most $(1+\rho)/(1-\rho)$, respectively. Their product is bounded on $\rho\ge1/4$. For $\rho<1/4$ we have $|w-z|\le 2(1-|z|)/3$. The mean value bound on the subharmonic $|\Phi'|^2$ gives $|\Phi'(w)|^2\le C |D_t|/(1-|z|)^2$. The integral of $C\log(C(1-|z|)/|z-w|)$ on that small ball is $O((1-|z|)^2)$. This proves (6).

The Green representation
$$
                     y=\mathcal P g+G(Q y)
$$
holds by exhaustion by smaller disks, using continuity, boundedness and (6) with $H_1=1$. For $C\|q\|_\infty |D_t|$ small the integral operator is a contraction in the bounded norm, and the same estimate (6) bounds its iterates on $\mathcal P g$ in absolute value by a geometric series times $\mathcal P|g|$. Consequently
$$
 |y-\mathcal P g|\le C\|q\|_\infty |D_t|\,\mathcal P |g| .
 \tag{7}
$$
The identically zero harmonic majorant case is immediate. Decreasing $c_0$ if necessary, we conclude
$$
                    \Re y\ge \tfrac12\mathcal P g_0
                                 -2b\,\mathcal P {\bf1}_{A_t}.
$$
At $z=\sigma$ real increasing to $1$, the first term on the right is at least $ca(1-\sigma)$ by the right-side length lower bound and the Poisson formula. The subtracted term is at most $Cb(1-\sigma)$ by the separation from $1$.

Finally $y(\sigma)=o(1-\sigma)$ by the genuine $H^2$ requirement. Here is a proof avoiding any uniform conformal smoothness assumption. The harmonic function
$$
    h_P=\Re\frac{1-\Phi^{-1}}{1+\Phi^{-1}}
$$
is positive inside, zero on the graph near $P$ and has zero normal derivative on $N$. In a small sector of angle $\alpha'$ strictly below $3\pi/4$ and above $\pi/2$, measured from $N$ into the fluid, comparison gives
$$
         h_P(\rho,\theta)\ge c\,\rho^\lambda\cos(\lambda\theta),
                       \qquad \lambda=\pi/(2\alpha')<1 .
$$
The sector is contained in the domain near $P$ by the actual rim slope. Use a positive lower bound on the fixed outer arc and even reflection at $N$ to apply the maximum principle. Thus $\rho=|\Phi(\sigma)-P|\le C(1-\sigma)^{1/\lambda}$. The constants here can depend on the individual graph. The two-dimensional $H^2$ embedding on the Lipschitz corner implies $|v|\le C\rho^\gamma$ for any fixed $\lambda<\gamma<1$, since $v(P)=0$. This proves the little-oh bound and hence (5).

### 3. Uniform exclusion of concentration in the planar primitive

Let $\theta$ now denote the angular coordinate of $u$. Use angular components $e^{im\theta}$, $m\in\mathbb Z$, $n=|m|$. By (3) and regularity at the center,
$$
 (g_j)_m(r)=a_{jm} p_{n,k_j}(r),\qquad
 p_{n,k}(r)=\left(\frac rR\right)^n
        \sum_{l\ge0}\frac{(-k^2 r^2/4)^l n!}{l!(n+l)!}.
 \tag{8}
$$
This is the regular Bessel solution, including at zero frequency. For large $n$ its sum after the power is $1+O(1/n)$ on every fixed bounded interval in $r$, uniformly in $k$ here. The first derivative of the sum is $O(1/n)$ there. In particular $|a_{jm}|\le C\sqrt{n+1}$ by the $L^2(D)$ normalization bound for large $n$. The finitely many lower orders have uniformly bounded coefficients by continuity and nonvanishing of the radial $L^2$ norms on a compact frequency set.

We prove the stronger estimate
$$
                         |a_{jm}|\le C e^{-c n}
 \tag{9}
$$
uniformly for all large $j$. Only the collar needs radial symmetry. On it use meridian variables $(s,x)$, $r=R+s$. Denote
$$
       v=\sqrt r\,[ (W_j)_m+a_{jm}p_{n,k_j}(r)] .
$$
The formula is valid also on the free side $s>0$ using the same planar mode. We work in the collar
$$
       \mathcal C_j=\{-\delta<s<\delta,\ -\delta<x<h_j(r)\}.
$$
For large $j$ it is a connected Lipschitz domain. We have the meridian equation
$$
      \Delta_{s,x}v+qv=0,\qquad
                q=k_j^2-\frac{n^2-1/4}{r^2},
 \tag{10}
$$
zero trace at the graph and Neumann zero on $N$ in this collar. The factor $\sqrt r$ is essential for the stated zero-order term. At the physical rim $v\in H^2$ for every fixed $m,j$. Indeed $v_x=\sqrt r(V_j)_m$ is in $H^1$, and (10) supplies $v_{ss}$ in $L^2$. These conclusions follow by angular projection on the rotational collar, without a global continuation of $g_j$ as a sum across the circle. Away from the rim the fields are smooth up to the separate true faces. Thus every small strip as in (5) in this collar qualifies.

The values of $(W_j)_m$ on the bottom and the two vertical cuts of $\mathcal C_j$ are $O(e^{-c n})$. On the bottom and the right cut there are fixed fluid neighborhoods, using even reflection at $x=0$ on the right. The same holds for the corresponding cut endpoints there. Uniform analytic interior estimates follow from (4), for example by lifting to a harmonic function in one extra variable by multiplication by $e^{k_j t'}$ and using the ball Poisson kernel. Composition with the angular parametrization on a fixed small complex strip and Fourier estimation then give the exponential bound.

For the left cut use $v$ on a smaller fixed slab about $s=-\delta$ lying strictly inside the radial collar on the disk side. Its $L^2$ norm there is uniformly bounded by (4) and (8), with a little extra space at the bottom. For large $n$, $-\Re q\ge c n^2$. For a cutoff $\chi$ compactly supported away from the sides and bottom of that enlarged slab but allowed to meet the graph, the zero trace and equation give
$$
      \int |\nabla(\chi v)|^2+c n^2\int |\chi v|^2
                           \le\int |\nabla\chi|^2 |v|^2.
$$
Take a sequence of nested slabs with a cutoff transition of width $A/n$ at each move of their sides and bottom. Choose $A$ fixed sufficiently large to decrease the squared mass by at least a factor two at each step. A fixed positive multiple of $n$ steps leaves a fixed neighborhood of the whole left cut, including its graph endpoint. In that neighborhood $|v|^2$ is subharmonic when extended by zero through the graph. This follows by testing the equation with $\bar v$ times a nonnegative test and taking real parts. The mean value bound gives a uniform exponential estimate on the cut. The planar term in $v$ already has this bound there by (8). This completes the claim about the three cuts. The proof has no dependence on derivatives of the graph.

We next propagate a positive comparison throughout $\mathcal C_j$ despite the possible complex frequency. Rotate $v$ by a constant phase to make $a_{jm}=a\ge0$ for this calculation. Put
$$
   A=-\Delta_{s,x}+\frac{n^2-1/4}{r^2}-\Re k_j^2,\qquad
                     \sigma=\Im k_j^2 .
$$
The zeroth-order coefficient is at least $c n^2$ for large $n$. On the right cut prescribe the nonnegative function $a\sqrt r (r/R)^n$ and on the bottom use this function times a smooth cutoff of $s$, equal to one on $s\ge-\delta/2$ and zero near $s=-\delta$. Set the left cut and graph values to zero, with Neumann zero on the free-plane side. Call the prescribed Dirichlet values $d$. They are compatible at the joining corners. By (8) and the preceding cut estimates the Dirichlet values of $v$ satisfy
$$
                      |v-d|\le (C/n)d+Ce^{-c n}.
$$
Let $w$ and $w_\sigma$ be the solutions with these new data for $A$ and $A-i\sigma$, respectively. Existence follows by coercivity after an energy lifting. The weak maximum principle gives $0\le w\le e^{C n}$. For the complex difference use the modulus inequality $A|v-w_\sigma|\le0$ in the weak sense with the homogeneous Neumann condition. It follows by taking the real part after testing against the conjugate of the difference divided by its regularized modulus $(|v-w_\sigma|^2+\tau^2)^{1/2}$ times a nonnegative test, then letting $\tau$ decrease to zero. Comparison with $(C/n)w+Ce^{-c n}$ proves
$$
                      |v-w_\sigma|\le (C/n)w+Ce^{-c n}.
$$

Write $A_0$ for the positive self-adjoint realization of $A$ with homogeneous versions of these mixed conditions. Then
$$
 w_\sigma-w=i\sigma(A_0-i\sigma)^{-1}w
           =i\sigma\int_0^\infty e^{i\sigma t'}e^{-t'A_0}w\,dt'.
$$
The integral converges in $L^2$. We have
$$
                0\le e^{-t'A_0}w\le
                   \min\{w,\ e^{C n-c n^2t'}\}.
$$
For this inequality use the resolvent approximants $(1+t'A_0/N)^{-N}$ and the weak comparison principle. A single resolvent preserves nonnegativity, maps $w$ below $w$ by $Aw=0$ and its nonnegative boundary values, and decreases the uniform bound by $(1+c n^2 t'/N)^{-1}$ by comparison with constants. Pass to the semigroup in $L^2$. Splitting the integral at $t'=n^{-1/2}$ gives, uniformly in this collar,
$$
                |v-w|\le C n^{-1/2} w+Ce^{-c n}.
 \tag{11}
$$
The bounds hold almost everywhere and by continuity in the fluid and up to the smooth portions of the true boundary. On a graph arc the zero trace of $w$ is continuous by ordinary local Dirichlet regularity. At the mixed rim continuity of $w$ also follows, if needed, by comparison on a small sector with a positive power barrier with zero Neumann derivative on the flat ray. Indeed one may take $\rho^\gamma\cos(\gamma\theta')$ with sufficiently small $\gamma>0$, using the angular coordinate $\theta'$ from the flat ray. This is superharmonic for $A$ in the sense $A(\rho^\gamma\cos(\gamma\theta'))\ge0$ and positive away from the tip.

The decisive lower estimate uses the rectangle $0<s<\delta,\ -\delta<x<0$. Let $\alpha=\pi/(2\delta)$ and
$$
 \mu=\sqrt{n^2+C_1},\qquad L'=\log(1+\delta/R),\qquad
                 C_1\ge(\alpha^2+K^2)(R+\delta)^2 .
$$
The function
$$
          w_*= a\sqrt r\,e^{nL'}
            \frac{\sinh(\mu\log(r/R))}{\sinh(\mu L')}
                       \cos(\alpha x)
$$
is nonnegative there and satisfies $Aw_*\le0$. Direct differentiation gives the factor $(n^2-\mu^2)/r^2+\alpha^2-\Re k_j^2$. It vanishes on the left and bottom, has Neumann zero at the top and is bounded by the prescribed values on the right. Hence $w\ge w_*$ in this rectangle. For $t=n^{-3}$ and all large $n$, this gives
$$
                     w\ge c a n t \quad\text{on } B_t .
 \tag{12}
$$
Indeed $\mu-n=O(1/n)$, $\log(1+t/R)\ge ct$ and $\cos(\alpha x)$ is bounded below there.

Use the small domain of §2 with $F(s)=f_j(R+s)$, $t=n^{-3}$ and the **whole graph** up to its true height. The area is at most $2t(H_*+1+t)$ for large $j$, whereas $\|q\|_\infty\le C n^2$. Thus $\|q\|_\infty |D_t|=O(1/n)$ even for thin fingers above the small rectangle. Estimate (11) applies on the artificial cuts of $D_t$ with $g_0=w$. Equations (5) and (12) imply
$$
                  c\,|a_{jm}|\,n^{-2}\le Ce^{-c n}.
$$
This proves (9) after decreasing the exponent. In particular (8) gives compactness of $\{g_j\}$ in $H^1(D)$ by the exponential tails, and the series even continue to a common slightly larger disk. The last extension has been deduced from the full equation, without requiring a common bound on the oblique energy norms.

### 4. The nonzero limiting coefficient

By (9), take $g_j\to g$ strongly in $H^1(D)$ with $\|g\|_{H^1(D)}=1$. Choose a fixed angular order $m$ with a nonzero limiting coefficient $a_m$ in (8). The limiting domain is fully rotational. Write
$$
         U_0=(W_0)_m+a_m p_{n,k}(r),\qquad
                     v_0=\sqrt r\,U_0 .
$$
The omitted angular factor is $e^{im\theta}$. This regular entire planar mode is an auxiliary mathematical consequence of (1), with no replacement of the physical incident plane in the theorem. By §1 the mixed field vanishes on the entire cap and, when present, on the entire vertical side. Its $x$ derivative vanishes on the exterior plane and is outgoing.

At the outer rim measure $\vartheta$ from the positive $s$ ray into the lower half-plane and then into the positive cylinder when present, with $\rho=(s^2+x^2)^{1/2}$. Write
$$
 (\omega,\lambda)=
  \begin{cases}
       (3\pi/2,1/3),&H>0,\\
       (\pi,1/2),&H=0 .
  \end{cases}
$$
We claim the local expansion starts with
$$
                c_* \rho^\lambda\cos(\lambda\vartheta),
                              \qquad c_*\ne0 .
 \tag{13}
$$
Here the artificial graph corner of each finite $j$ has a different angle.

We justify the expansion and the needed remainder estimates. In the exact limiting sector $v_0$ solves (10) with $k$ and a smooth bounded potential. Its endpoints carry Neumann and Dirichlet data in that order. At the upper corner for $H>0$ both endpoints carry Dirichlet data with angle $\pi/2$. Use a radial cutoff near the corner and $\tau=\log\rho$. The angular Poincaré inequality and finite energy put the cutoff function and its first strip derivatives in unweighted $L^2(d\tau\,d\vartheta)$. Its strip Laplacian is an annular cutoff error plus a bounded potential times $e^{2\tau}$ times the function. In particular the load is in $L^2$ with the weight multiplier $e^{-b\tau}$ for $0\le b<2$.

Use $b=5/4$ at each corner. To see exactly which powers precede the remainder, solve the strip equation with that weight by Fourier transformation in $\tau$ and angular modes with the homogeneous endpoints. The inverse denominators are
$$
                \big[(b+i\xi)^2-\lambda_l^2\big]^{-1},
$$
where $\lambda_l=(2l+1)\pi/(2\omega)$ for the mixed corner, $l\ge0$, and $2(l+1)$ at the upper Dirichlet corner. Their absolute values are bounded by $C/(1+\xi^2+\lambda_l^2)$. Thus the particular solution is $e^{b\tau}$ times a strip $H^2$ function. The difference from the cutoff solution has in each angular mode only the two homogeneous powers $e^{\pm\lambda_l\tau}$. At $-\infty$ the negative power is excluded by unweighted mass. At $+\infty$ the weighted mass excludes $\lambda_l>b$. Thus the only terms to be subtracted at the mixed corner are the power in (13) and, for $H>0$, a possible multiple of $\rho\cos\vartheta=s$. At the upper corner there is no subtraction.

The remainder has physical $H^2$ near the vertex, since the second derivative costs at most $\rho^{-2}$ times the strip derivatives, with volume factor $\rho^2\,d\tau\,d\vartheta$ and $b>1$. We also have the pointwise bounds $O(\rho^b)$ for the remainder and $O(\rho^{b-1})$ for its gradient. For detail the strip embedding gives the first on every unit strip. On a scaled annulus of radii comparable to one, the remainder has ordinary Laplace load bounded by $C\rho^2$ since $v_0$ is bounded there and the subtracted powers are harmonic. Reflect the separate flat endpoints by even or odd reflection on balls meeting only one face. The interior gradient bound on these balls follows by subtracting the Newtonian potential of the bounded load on a larger ball and using the harmonic gradient bound. Rescaling yields the asserted gradient estimate.

If $c_*=0$, the entire physical vertical derivative of $U_0e^{im\theta}$ belongs to the local energy space up to the actual limiting boundary by these estimates and smoothness elsewhere, including the axis. The surviving power $s$ is linear. On the vertical cylinder the derivative has zero Dirichlet value by tangential differentiation. On the flat cap it has zero Neumann derivative by the Helmholtz equation and the zero cap trace. It vanishes on the exterior plane and has the odd outgoing end because the planar term has zero vertical derivative. The same logarithmic cutoff argument as in §1 removes the two possible edge circles for the weak equation. The resulting self-adjoint mixed boundary conditions and outgoing uniqueness give zero derivative. Then $U_0$ is constant in $x$ on each fiber, equal to $a_m p_{n,k}$ by decay of the outgoing term. This contradicts the cap trace. This proves (13).

### 5. Passage from the limiting coefficient to the real mouth

Fix the order in §4, rotating both finite and limiting fields by the same constant so that $c_*>0$. For small fixed $t<\delta$ use $D_t$ of §2 for $F(s)=f_j(R+s)$. For large $j$ the left cut is at $s=-t$, since $f_j\ge-\varepsilon_j>-t$. We will compare the artificial values of
$$
             v_j=\sqrt r\,[ (W_j)_m+a_{jm}p_{n,k_j}(r)]
$$
to nonnegative data. Constants in the following bounds can depend on the fixed order and the limiting field but are independent of small $t$. Convergence in $j$ for fixed $t$ need not be uniform as $t$ decreases.

On the bottom and right cuts $v_j\to v_0$ uniformly by (4), strong convergence of $g_j$ and the interior and free-plane regularity. The limiting values have the leading nonnegative term of (13) with an $O(t)$ error there. On $B_t$ the leading term is at least $c t^\lambda$. On the left cut use the respective zero extensions above the graph and cap. They converge uniformly for $-t\le x\le H+1$ at $s=-t$. Here is a verification near the potentially very rough top. In a fixed neighborhood of the line near $(s,x)=(-t,H)$ in the radial collar, the extended $v_j$ are bounded in $H^1$ by (4), (8) and the zero Dirichlet trace. They converge strongly in local $L^2$ by compactness, with the asserted limit since $f_j\to H$ uniformly there. Moreover
$$
                       \Delta |v_j|^2\ge -C |v_j|^2
$$
for these zero extensions, by testing with $\bar v_j$ times a nonnegative test. Lift the squared modulus by multiplication by $e^{\sqrt C \tau}$ in an additional coordinate to apply the subharmonic mean value bound. This bounds its values in a small ball by a constant times the mean squared modulus on twice that ball, with a constant bounded as the radius decreases. The continuous limiting zero extension vanishes at the center $(-t,H)$. First take a small fixed ball, then use the strong local mass convergence. This makes the finite values uniformly small there. Away from this ball the convergence follows from interior smoothness or eventual zero extension, proving the left-cut assertion.

If $H=0$, the left cut in the limiting fluid has only $-t\le x\le0$. There the same nonnegative approximation with error $O(t)$ follows at once from the expansion. Use zero above it. For $H>0$ choose a small fixed $\rho_0$ strictly inside the range of the lower corner expansion and well below $H$. For $s=-t$, $-t\le x\le\rho_0$, the difference from the leading nonnegative term is still $O(t)$. Indeed for $x\le t$ this follows from the sizes of the terms. For $t<x\le\rho_0$ the linear term is $O(t)$, and the remainder vanishes on the vertical side $s=0$ and has bounded gradient by §4. For $x\ge\rho_0$ the limiting field itself is $O(t)$ by the same zero side and the bounded gradient up to the top corner, using zero extension above the cap. Use zero as approximating data on this last portion.

Consequently for each sufficiently small fixed $t$ and all sufficiently large $j$ the data in (5) can be chosen with
$$
                  \eta=0,\qquad a=c t^\lambda,\qquad b=Ct.
$$
The strip has area at most $2t(H_*+1+t)$, and the potentials (10) are now bounded independently of $j,t$. The $H^2$ hypothesis at the true rim holds for each $v_j$ as in §3. This contradicts (5) as $t\downarrow0$, since $\lambda<1$. Thus no sequence of poles as in §1 exists, proving the theorem.

### 6. Physical implication and actual steep geometries

Take the mirror $M(x,u)=(-x,u)$ and the one fixed incident plane from the statement at a real $k>0$. In the stated physical setting the actual total $U_A$ solves Helmholtz throughout its own exterior with zero trace on the entire wall. At equal far fields Rellich and continuation identify the two totals on the unbounded common fluid. Mirror covariance with this same unit plane gives $U_A\circ M=U_A$ there. In particular $V=\partial_x U_A$ has zero trace on the exterior plane. Its incident part vanishes by the exact tangential incidence. Hence $V$ is outgoing and has the odd end. Smoothness to its own wall gives $H^1$ on the bounded truncations of $L$ even at the outer rim. The graph chain rule of §1 with $U_A$ as primitive gives (1) on the open graph, and the weak form follows by the rim cutoffs. If $V$ were zero in $L$, decay on every fixed vertical ray at its negative end would imply $U_A=p$ throughout $L$, impossible at the zero wall. Thus the theorem excludes equal far fields in this family independent of how the rest of the material is completed under the stated conditions. Neither a mixed planar mode in (8) nor the presence of an auxiliary pole by itself gives the required incident wave at a physical match.

For explicit finite smooth examples take any small $\varepsilon>0$ and first use
$$
      a=R-\varepsilon/2,\qquad
      f(r)=-\frac{(r-a)(R-r)}{R-a}
$$
on $a-\varepsilon/8\le r\le R$ and a short continuation past $R$. Its slopes at $a,R$ are $-1,+1$. Its minimum is $-\varepsilon/8$. Interpolate smoothly by a cutoff to a positive constant $H$ on $r\le a-\varepsilon/4$, using $H=\varepsilon/4$ if the selected limiting height is zero. In the interpolation use convex combinations of positive values. The values of the polynomial on the inner transition are at most $3\varepsilon/8$. The interpolation can have gradients of order $H/\varepsilon$ for a fixed positive height. On a disk strictly inside $r<R-4\delta$ one may introduce arbitrary smooth angular perturbations with absolute value smaller than $\min(H/2,\varepsilon/2)$, where $H$ here denotes the actual positive plateau value. They can preserve the reflection of one horizontal coordinate. These are graphs covered by (2) for sufficiently small $\varepsilon$.

Complete the lower wall for $r>R$ by a positive graph that agrees with the short continuation at $R$ and equals the lower half of a sphere near its equator. For example take the sphere of radius $R+2$ centered high on the $x$ axis at $x=C$ with $C>H_*+2(R+2)+10$. Use a smooth convex-combination cutoff from the positive polynomial on an interval of width less than $\varepsilon/4$ past $R$ to $C-\sqrt{(R+2)^2-r^2}$. Take the upper wall $g=C+\sqrt{(R+2)^2-r^2}$. The open material consists of the intervals $f<x<g$ over $r<R+2$. These have positive length and $g+f>0$. Its two smooth faces join on an unaltered spherical collar to give a compact connected embedded one-sided boundary. The open intervals and their continuous midpoints give a connected material. Its own exterior is connected by vertical escape below or above the intervals and passage around the footprint. The mirror is another such material and they are distinct. Their only crossing circles are at $a,R$, where the slopes give orthogonality. Over $r<a$ the common interval $-f<x<f$ forms a bounded connected common fluid. The negative annulus has no central fluid interval, and the outer positive region and the two far ends join the unbounded common fluid. In particular $L$ is in the own exterior and the plane off the outer circle belongs to that unbounded component. No identification of the totals in the bounded fluid was used.

This rules out a pole construction by arbitrary steep radial mouth transitions to the finite cylinder with the allowed nonradial cap variations. It leaves open the existence of real or upper-half-plane poles on general graphs, and still more the original three-dimensional uniqueness question.
