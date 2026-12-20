# Uniform pole exclusion at rough cylindrical openings

## Statement

Let $X=(x,u)$, $u\in\mathbb R^2$, $r=|u|$, $D=\{r<R\}$, $R>0$. Let $f\in C^\infty(\bar D;\mathbb R)$ satisfy $f=0$ and $\partial_r f=1$ at $r=R$. Extend its height by zero off $D$ to get $h$, and take $L=\{x<h(u)\}$. Write $b=\nabla f$ in the planar variables, $J_f=(1+|b|^2)^{1/2}$, $\nu$ for the outward normal of $L$ and $\zeta=V|_f$ for a graph trace.

An oblique pole at $k$ means a nonzero outgoing solution of
$$
 (\Delta+k^2)V=0\quad\text{in }L,\qquad V|_{x=0,r>R}=0,\qquad
 J_f\partial_\nu V=\operatorname{div}_u(b\zeta)\quad\text{on }D.
 \tag{1}
$$
Use $H^1$ on bounded truncations up to the rim, and the outgoing spherical condition at infinity after odd reflection across the plane. At zero use the decaying harmonic end. In the weak form the graph trace and test trace are extended by zero across the circle and paired in $H^{-1/2},H^{1/2}$ with a smooth extension of $b$. Specifically for a compact energy test $\psi$ with zero visible plane trace one has
$$
 \int_L(\nabla V\cdot\nabla\bar\psi-k^2V\bar\psi)
      -\langle\operatorname{div}_u(b\zeta),\psi|_f\rangle=0.
$$
The pairing conjugates the test.

**Theorem.** For every finite $H_*>0$ and $K>0$, there is $\varepsilon>0$ such that (1) has **no pole** for
$$
                              |k|\le K,\qquad \Im k\ge0
$$
whenever for some $H\in[0,H_*]$
$$
     -\varepsilon\le f\le H+\varepsilon\quad\text{on }\bar D,\qquad
              |f-H|\le\varepsilon\quad (r\le R-\varepsilon).
 \tag{2}
$$

There is no assumption of rotational symmetry, including in the whole transition annulus. There are no common derivative bounds, and no sign or monotonicity requirements within the height inequalities. The positive heights can be large compared with a wavelength. The flat limit is included. The bound can depend on $R,H_*,K$.

Consequently turning a bounded-height cylindrical opening into an arbitrarily steep, smoothly corrugated graph in this range cannot produce either the required real pole or an upper-half-plane pole. The geometries include legal smooth mirror pairs with a positive disk, a negative annulus and two orthogonal crossing circles. The exact single-plane implication and finite examples are given in §8. The result leaves open the existence of either kind of auxiliary pole on unrestricted graphs.

## Proof

Use a sequence violating the theorem with $\varepsilon_j\downarrow0$, $H_j\to H\in[0,H_*]$ and $k_j\to k$ in the stated compact set. The bodies above the graph play no role until §8. The limiting lower domain is
$$
                   L_0=\{x<0\}\ \cup\ \{r<R,\ x<H\}.
$$
Its cap is $x=H,r<R$ and its vertical side is $r=R,0<x<H$, absent for $H=0$. The free plane is $x=0,r>R$ on all domains.

We use the outgoing primitive of the original pole vector. Its planar trace may a priori concentrate at increasing angular orders. We control this by a two-point estimate at the real rim. To identify the limiting equation we compare the entire field with primitives of a positive-mass boundary problem on $L_0$. A direct invocation of mixed energy uniqueness for the derivative of an oblique **transpose** vector would be unjustified. That derivative can carry a singular term of order $-2/3$ at the actual rim.

### 1. Primitive, traces and an obstruction on every single ray

For an individual pole there is an outgoing primitive $W$ on the subgraph with $W_x=V$, even at the end. Multiply the odd end of $V$ by a smooth radial cutoff zero inside a large ball and one outside a larger ball. Applying $\Delta+k^2$ gives a smooth compactly supported odd source $s_0$. Its vertical primitive $s_1=\int_{-\infty}^x s_0(t,u)\,dt$ is compactly supported and even. The outgoing convolution
$$
                         -\frac{e^{ik|X|}}{4\pi|X|}*s_1
$$
has derivative equal to the cutoff field by entire outgoing uniqueness, also at zero by decay. Continue this primitive by vertical integration of $V$ from a fixed far negative plane. Its Helmholtz residual has zero $x$ derivative and is zero initially. It thus vanishes throughout the subgraph. The continued field agrees with the outgoing primitive on the connected negative end. It has local $H^1$ regularity up to the graph by integration of the tangential weak derivatives of $V$ over bounded vertical intervals. On the free plane $W_x=0$.

The trace $g(u)=-W(f(u),u)$ belongs to $H^1(D)$ and satisfies
$$
                               (\Delta_u+k^2)g=0 .
 \tag{3}
$$
For the trace assertion differentiate the vertical integral. This gives integrals of weak derivatives and $\nabla f$ times the $L^2$ trace of $V$, justified by smooth approximation in $H^1$ on a bounded truncation. Twice differentiating the graph value for a smooth field gives
$$
    (\Delta_u+k^2)(W|_f)=\operatorname{div}_u(b\zeta)-J_f\partial_\nu V .
$$
Indeed the expanded expression is $(|b|^2-1)V_x+2b\cdot\nabla_u V+(\Delta f)V$ evaluated before restriction. On a compact subpatch use $f-\tau$ and let $\tau\downarrow0$. The traces converge in local $L^2$ and the conormals converge in distributions by Green testing with a fixed smooth extension of each graph test. This proves (3).

The field $W$ is the mixed solution with Dirichlet trace $-g$ and free-plane Neumann zero. To see the weak equation through the rim, first take bounded energy tests vanishing on the Dirichlet face. Cut off at distances $\tau^2$ to $\tau$ from the circle by a logarithmic cutoff, whose squared gradient cost is $O(1/|\log\tau|)$. Then truncate general energy tests. We will use the same observation at limiting edge circles.

We need an implication of (1) on **each** radial ray, including a ray chosen at a maximum of a trace. Put $s=r-R$, and let $\theta$ be the ordinary polar angle of $u$. For each fixed graph the trace $g$ is smooth up to $r=R$. For any smooth extension $\widetilde g$ through the circle,
$$
        \int_0^\delta
          |W(0,R+s,\theta)+\widetilde g(R+s,\theta)|^2
                                   \frac{ds}{s^3}<\infty
                        \quad\text{for every }\theta
 \tag{4}
$$
for some $\delta>0$ depending on this graph. In such formulas the coordinates of $W$ are $x,r,\theta$. There is no bound on this integral imposed across the family.

Here are details of the regularity needed for (4). Use $w=x-h(r,\theta)$ in a full rim collar. The coefficients of the flattened volume form are smooth in $\theta$ with all those derivatives bounded in $L^\infty$ for this one graph. The map is Lipschitz across $s=0$ and uniformly nonsingular. The two trace regions on $w=0$ are fixed by angular differences. The graph drift uses smooth coefficients in $(s,\theta)$ extended from $s\le0$, since the graph trace is zero-extended on $s>0$. The polar Jacobian is smooth here.

All fixed angular derivatives of the flattened $V$ are locally $H^1$ up to this rim. We recall the estimate. The volume gradient matrix is positive definite. The real part of the graph divergence pairing against the same trace is one half the integral of $\operatorname{div}_u b$ times the squared modulus, by full-plane $H^{1/2}$ approximation. Insert angular difference quotients in the weak equation and test with the quotient multiplied by the square of an interior collar cutoff $\chi$, allowed to meet $w=0$. The localized principal term controls $\|\chi\nabla v\|_2^2$ for the quotient $v$, up to $C\|v\|_2^2$, terms absorbable by a small fraction of this gradient term, and commutators with the coefficients. For clarity the localized drift real part costs at most
$$
        C\int_{w=0}(\chi^2+|\chi||\nabla\chi|)|v|^2 .
$$
For a nonnegative smooth cutoff the weight, or a smooth dominating weight $C\chi$ with bounded first derivative, can be used in vertical integration of the trace. This bounds the cost by $C(\|v\|_2^2+\|v\|_2\|\chi\nabla v\|_2)$. Volume coefficient differences are bounded by the old $H^1$ norm times the localized test norm. Drift coefficient differences times the old trace, paired with one planar derivative of the test trace, obey the same bound by full-plane $H^{1/2},H^{-1/2}$ duality. The $L^2$ norm of the quotient is controlled by the old first derivatives. Using nested cutoffs gives the first angular derivative in $H^1$ by passage to a weak limit. At higher orders the commutators involve only lower angular orders with the same volume gradient or trace bounds, proving the assertion by induction.

For $W$ integrate the flattened $V$ from a fixed negative $w$ level in this chart. The initial values are smooth in physical interior coordinates and have all angular derivatives locally $H^1$ after pullback. This proves the same assertion for $W$, with $W_w=V$. In particular $g|_{r=R}$ is smooth. More explicitly, all angular derivatives of $g$ from inside have $H^1$ regularity near the circle by the vertical integral and trace formula above. Their boundary traces give angular Sobolev regularity of every order. The smooth planar Dirichlet regularity of (3) gives $g\in C^\infty(\bar D)$.

In the physical coordinates $W_{xx},W_{sx}$ are in local $L^2$ up to the rim by the estimates on $V$. Also $W_{\theta\theta}$ at fixed $x$ is in $L^2$, by expanding the square of the angular derivative at fixed $w$ minus $h_\theta\partial_w$, using $W_{ww}=V_w$. The Helmholtz equation now gives $W_{ss}$ in $L^2$. Each of these physical derivatives pulled back to the chart has any fixed number of angular derivatives in $L^2$, by the same formulas, using $W_{ss}=-W_{xx}-r^{-1}W_s-r^{-2}W_{\theta\theta}-k^2W$ for the last one. Angular Sobolev embedding with values in $L^2(ds\,dw)$ gives these estimates on **every** fixed meridian. They agree with the actual derivatives there by interior smoothness. Thus $W+\widetilde g$ belongs to meridian $H^2$ up to that corner, with zero Dirichlet trace on its true wall and zero $x$ derivative on the plane. This also gives continuity up to the rim. For instance the $H^2$ estimates on the meridian corners give uniform Hölder continuity there for this fixed graph, using their uniform Lipschitz charts, and the boundary values on the graph are continuous.

To prove (4) write $U=W+\widetilde g$, and take small circles of radius $\rho$ about $(s,x)=(0,0)$ in this meridian. The intervening fluid arcs have angles tending to $3\pi/4$. Along almost every such arc the vector $G=(U_s,U_x)$ has second component zero at the plane end, and $G_1+f_r G_2=0$ at the graph end. The endpoint bounds and one-dimensional integration give
$$
            \int |G|^2\,d\vartheta\le C\int|\partial_\vartheta G|^2\,d\vartheta ,
$$
where $\vartheta$ denotes the arc angle. Indeed the variation of each component controls its deviation from its value at either endpoint, and $f_r$ is bounded here. The right side integrated in $d\rho/\rho$ is finite by $H^2$. Since $U=0$ at the graph end, its squared value at the plane end is at most $C\rho^2\int |G|^2\,d\vartheta$. This proves (4).

### 2. A uniform mixed estimate from just the size of the data

We give the compactness details since the graphs need not have a common Lipschitz bound. On $L_j$ solve the outgoing mixed problem with Dirichlet values $-g_j(u)$ on the graph and Neumann zero on the free plane, for smooth planar data, not necessarily solving (3). Use $L_0$ also, with values $-g(u)$ on the cap and $-g(R,\theta)$ on the vertical side. The mixed inverse exists on each fixed geometry.

Here are facts about this inverse and its end condition. Truncate at a large sphere of radius $B$ enclosing the perturbed part with a fixed free annulus to spare. Use the spherical outgoing Dirichlet-to-Neumann operator on even extensions at the lower hemisphere. When the end has a Dirichlet plane instead, use odd extensions. The trace extensions are bounded by reflecting the volume functions in a free annulus. On harmonics of order $l$ the multipliers are
$$
          k h_l^{(1)\prime}(kB)/h_l^{(1)}(kB)=-(l+1)/B+O(1).
$$
There are no singularities in the compact frequency set. Zeros of the denominator are excluded by the energy identity for decaying exterior sphere solutions if $\Im k>0$, and the Wronskian at nonzero real frequencies. At zero take the removable limit. To check uniformity, factor $h_l^{(1)}(z)$ into a nonzero constant times
$$
             e^{iz}z^{-l-1}\sum_{n=0}^l
        \frac{(-2iz)^n}{n!}\prod_{p=0}^{n-1}\frac{l-p}{2l-p}.
$$
This follows by substitution into the radial equation. The sum tends normally to $e^{-iz}$ with its derivatives. Thus the remainder after the static principal term tends uniformly to zero in high orders and is continuous in operator norm on $L^2$. The radiation convention for negative real $k$ is the conjugate of the positive one.

The energy form with mass $-k^2$ and negative end operator is coercive up to compact terms. Homogeneous uniqueness follows at nonzero real $k$ by imaginary flux, exterior uniqueness and continuation. At $\Im k>0$ integrate in the full domain and use the real or imaginary energy identity. At zero use decaying harmonic energy. These arguments work for either end and any of the homogeneous Dirichlet and Neumann partitions used below, including the one with Dirichlet vertical side and Neumann cap. The Fredholm alternative after a lifting gives existence. In particular the primitive of a nonzero pole vector has $g\ne0$.

For all large $j$ the mixed solutions satisfy
$$
                 \|W_j\|_{L^\infty(L_j\cap B_B)}
                                      \le C\|g_j\|_\infty .
 \tag{5}
$$
Here $B_B$ denotes the truncating ball. The estimate holds for $L_0$ as well. First prove the analogous $L^2$ estimate by contradiction. If it fails, normalize the volume $L^2$ norm to one, with $M_j=\|g_j\|_\infty\to0$. On a fixed free annulus strictly inside the truncating sphere, interior estimates after even reflection hold uniformly by this volume bound. They give uniform estimates on and beyond the sphere and continuity of the outgoing limit there. In detail multiply the evenly reflected end by a smooth radial cutoff switching from zero to one in the free annulus. It equals the outgoing convolution of minus its compact Helmholtz residual. Thus on compact sets outside that annulus the fields and all derivatives are bounded and converge along a subsequence including at $k=0$. The same argument gives uniform decay $O(|X|^{-1})$ for the upper half-plane frequencies considered.

Use the fixed Lipschitz truncation $\mathcal L$ of
$$
             \{x<0\}\cup\{r<R,\ x<H_*+2\}
$$
by this sphere. A function in $H^1$ vanishing on the graph extends by zero to this larger domain with unchanged norm. Indeed the intervening face inside the larger domain is Dirichlet. The extended trace on its vertical side $r=R,x>0$ is zero, since $f_j$ vanishes at $R$. Apply this to
$$
                T_{M_j}(W_j)=(1-M_j/|W_j|)_+ W_j
$$
with value zero at the origin. These extensions are uniformly bounded in $H^1(\mathcal L)$. Test the equation by this truncation times a squared cutoff equal to one near the perturbed part and decreasing in a free annulus. In real two-dimensional value coordinates the derivative of $T_M$ is symmetric with eigenvalues in $[0,1]$. Thus the real gradient product controls $|\nabla T_M(W_j)|^2$. The mass is bounded by the volume norm and cutoff costs are bounded by the annular estimates. This proves the claim, including the exterior portion by the same free estimates.

A weak $H^1$ subsequential limit of the extensions has volume norm one by compactness, since on $L_j$ the discarded values have modulus at most $M_j$. It vanishes above the limiting cap inside the cylinder, and has zero trace on the cap and vertical side, using also the fixed vertical trace. In the limiting fluid it solves the homogeneous mixed equation. Indeed interior and free-plane convergence hold smoothly on compact subsets by the volume bound, with the outgoing end just established. Smooth tests avoiding the limiting Dirichlet faces suffice, by logarithmic cutoffs at the edges followed by ordinary smooth approximation respecting zero traces. This contradicts uniqueness and proves the volume estimate.

For the supremum estimate normalize $\|g_j\|_\infty\le1$. Above a sufficiently large fixed level $\ell$, the function $v_\ell=(|W_j|-\ell)_+$ vanishes at the sphere and on the graph. The modulus inequality from the equation and the homogeneous Neumann condition gives
$$
              \|\nabla v_\ell\|_2^2\le K^2\int |W_j| v_\ell .
$$
For example test with the phase times $v_\ell$, taking real parts, or first use the regularized modulus $(|W_j|^2+\tau^2)^{1/2}$. Write $\mu(\ell)=|\{|W_j|>\ell\}|$ in the truncation. By zero extension and Sobolev on $\mathcal L$,
$$
 \|v_\ell\|_6^2\le C\big( \mu(\ell)^{1/3}\|v_\ell\|_6
                              +\mu(\ell)^{2/3}\|v_\ell\|_6^2\big).
$$
Here the first term uses the bounded volume $L^2$ norm. The last term is absorbed for large $\ell$ since $\mu(\ell)\le C/\ell^2$. For $h>\ell$ we get $\mu(h)\le C(h-\ell)^{-6}\mu(\ell)^2$. For instance set $\ell_i=L+1-2^{-i}$ and choose $L$ with $\mu(L)$ so small that $\mu(\ell_i)\le 2^{-6i}\mu(L)$ follows by induction. This proves (5). The same proof works on the limiting geometry.

We record the convergence consequences. For fixed smooth planar data the mixed solutions have uniform truncated $H^1$ bounds. Lift by a smooth extension independent of $x$ near all the walls. Testing the difference with the lift removed and using (5) and the end estimates gives this bound. Extend the difference by zero into $\mathcal L$. The weak limit argument just given, now adding the lift back, proves convergence to the stated mixed solution on $L_0$. In particular the side values are exactly the values at $r=R$ of the planar datum with its negative sign.

For continuous planar data on $\bar D$ define the limiting solution by uniform approximation by polynomials and (5). This field is continuous on the limiting closure, solves the equation in $L_0$ and is smooth up to the free plane off its rim. To justify the continuity assertion, for polynomial data use the finite angular expansion by uniqueness. Subtract a smooth lifting independent of $x$ near the two corners and use the sector estimate of §5 below, which gives continuity for these energy solutions. Elsewhere ordinary smooth regularity suffices. Uniform convergence preserves the trace values and gives convergence of the outgoing ends by the free annulus argument. Therefore if $g_j\to g$ uniformly on $\bar D$, the $W_j$ converge in the fluid and on compact free-plane subsets to this same $W_0$, smoothly there by interior estimates.

We need convergence also on a cut meeting the top. For fixed $0<t<R/4$, on $r=R-t$, $-t\le x\le f_j(R-t,\theta)$,
$$
         W_j(x,r,\theta)-W_0(\min(x,H),r,\theta)\ \longrightarrow\ 0
                        \quad\text{uniformly}.
 \tag{6}
$$
It suffices by (5) to prove this for fixed polynomial planar data. Near the circle $r=R-t,x=H$ add this datum to $W_j$ and zero extend the sum above the graph. These functions $v_j$ have uniform local $H^1$ bounds there and converge in local $L^2$ to the corresponding zero extension by compactness. They satisfy $\Delta |v_j|^2\ge-C$ distributionally on that neighborhood. Indeed they have zero graph trace, bounded values and bounded Laplacians inside the fluid, so testing by $\bar v_j$ times a nonnegative test gives the inequality through the extension. The mean value bound for $|v_j|^2$ plus a quadratic correction bounds the supremum on a small ball by a constant times the mean on twice the ball plus $C$ times the squared radius. Use continuity and vanishing of the limiting extension on the circle, a finite cover and then local mass convergence. This makes the finite values uniformly small near that circle. Below this small neighborhood use smooth interior convergence, since the graph heights converge uniformly to $H$ there. This proves (6), with no common smoothness near the cap.

### 3. A two-point estimate on the circle

For the rest of the proof normalize the pole primitives by
$$
                      \|g_j\|_{L^\infty(\bar D)}=1 .
$$
We prove a uniform $C^\alpha$ bound on their circle traces for some $\alpha>0$. The proof in §§3–4 uses (5), without convergence of the traces or a common angular regularity assumption. Its constants are independent of sufficiently small $\alpha$ and large $j$ unless specified otherwise. Suppress $j$.

Write $s=r-R$ and let $\xi$ denote signed arc length on the circle from an origin, with either orientation. Thus the physical Laplacian near the circle is
$$
 \mathcal D=\partial_x^2+\partial_s^2+(R+s)^{-1}\partial_s
                            +\left(\frac R{R+s}\right)^2\partial_\xi^2.
 \tag{7}
$$
Take $h_c(\xi)=\Re(\sigma g(R,\xi))$ for a fixed unit complex number $\sigma$. The subscript distinguishes this circle value from the graph height. Let $A$ be its Hölder seminorm of order $\alpha$ in arc distance, for $0<\alpha<1$. It is finite for each graph by §1. For $A>0$ it is attained by a pair of distinct points since the function is smooth. Label them from the larger value to the smaller and let $d$ be their shortest arc distance. Write
$$
               a=A d^\alpha>0,\qquad a\le2 .
$$
We only need to rule out unbounded $A$ for a sufficiently small fixed $\alpha$. In that situation $d\to0$. In all local comparisons below take $d$ small.

There are two choices of marked point. At the larger point use the projection $\sigma$, and at the smaller point use $-\sigma$. In each case take the marked point as origin and direct $\xi$ toward the other one along the short arc. In the chosen projection put
$$
       h_1(\xi)=\Re(\pm\sigma g(R,\xi)),\quad H_1=h_1(0),\quad
       G(r,\xi)=\Re(\pm\sigma g(r,\xi)),\quad w=\Re(\pm\sigma W).
$$
For **both choices** one has, using the other endpoint,
$$
 h_1(\xi)-H_1\le a\left[
                (\operatorname{dist}(\xi,d)/d)^\alpha-1\right].
 \tag{8}
$$
Here $\operatorname{dist}$ is arc distance. Fix a small positive $\gamma<1$, to be specified below, and assume $0<\alpha\le\gamma/2$. Since $(1+t)^\alpha-1\le C_\gamma\alpha(1+t)^\gamma$ for $t\ge0$, we have, with $|\xi|$ the shortest distance from the marked point,
$$
 h_1(\xi)-H_1\le C_\gamma\alpha a (1+|\xi|/d)^\gamma .
$$
On $|\xi|\le d/2$ the upper function in (8) is smooth with value zero at the origin, derivative $\ell=-\alpha a/d$ there and second derivative bounded by $C\alpha a/d^2$.

For $s\le0$, $|s|$ small and all angles, the planar values satisfy
$$
 G(R+s,\xi)\le H_1+C|s|+
                      C_\gamma\alpha a (1+(|s|+|\xi|)/d)^\gamma .
 \tag{9}
$$
For $|\xi|\le d/8$, $-d/8\le s\le0$ we have the more precise bound
$$
 G(R+s,\xi)\le H_1+\ell\xi+
         C_\gamma\alpha a\left(\frac{\xi^2}{d^2}
                                  +\frac{|s|}{d}\right)+C|s| .
 \tag{10}
$$
Indeed $|\Delta_u G|\le K^2$ by (3). Its difference from the planar harmonic extension of its trace is bounded by $K^2(R^2-r^2)/4$. The Poisson kernel in arc coordinates is bounded by $C|s|/(s^2+\xi^2)$, yielding (9) by integration since $\gamma<1$. For (10) use the upper function (8) at $|\xi|\le d/2$ and the coarse upper bound elsewhere. In the convolution at $|\xi|\le d/8$ subtract the value of this upper function there. For shifts $|\eta|<d/4$ the linear term of the difference integrates to zero by symmetry. The quadratic error costs at most $C\alpha a |s|/d$. For larger shifts the difference is bounded above by $C_\gamma\alpha a(1+|\eta|/d)^\gamma$ and integrates to the same order. Taylor expansion at the origin finishes (10). In particular
$$
                      \partial_r G(R,0)\ge -C_\gamma\alpha a/d-C .
 \tag{11}
$$

We transfer (9) into the actual fluid. Put $\rho=(s^2+x^2)^{1/2}$ and measure $\vartheta$ from the positive $s$ ray into $x<0$ and then into $x>0$ on the left. The only possible fluid angles near the rim are $0\le\vartheta\le3\pi/2$, by the definition of the subgraph. This does not require any information about the slopes. Let
$$
        \beta=1/4,\qquad
        D_1=\big(d^2+\rho^2+4R^2\sin^2(\xi/(2R))\big)^{1/2} .
$$
For fixed small $\gamma>0$ and some fixed small $\rho_0>0$ the two functions
$$
       B_1=\rho^\gamma\cos(\beta\vartheta),\qquad
       B_2=D_1^\gamma\cos(\beta\vartheta)
$$
satisfy
$$
         \mathcal D B_i\le -c B_i/\rho^2,\qquad 0<\rho<\rho_0 .
 \tag{12}
$$
They have zero $x$ derivative on the exterior plane. To verify (12) note that the cosine is bounded below by a positive constant in the allowed sector. Its flat transverse Laplacian contributes $-\beta^2/\rho^2$ times the function. Its transverse gradient is orthogonal to that of $D_1^\gamma$ or $\rho^\gamma$. The derivatives of the powers cost at most $C\gamma/\rho^2$ times the function for the pure second derivatives, since $D_1\ge\rho$ and the first and second derivatives of $D_1^2$ cost at most $C D_1$ and $C$. The curvature term in (7) costs at most $C/(R\rho)$ times the function. First choose $\gamma$ small, then $\rho_0$ small. These choices are independent of $d,\alpha$.

Use the superharmonic function
$$
       w+H_1+C_1 B_1+C_2\alpha a d^{-\gamma} B_2 .
$$
Indeed $|\mathcal D w|\le C$ by (5). By (9) and the zero graph trace of $W+g$ this function is nonnegative on the graph for sufficiently large fixed $C_1,C_2$. On $\rho=\rho_0$ use (5) again. At the edge the lower limit is nonnegative by continuity of $W$ for each graph, $w(0,R,\xi)=-h_1(\xi)$ and the trace bound above, since $D_1$ is comparable to $d+\rho+|\xi|$. Thus the maximum principle applies on the collar, reflecting across the free plane for the Neumann condition. One can first cut off at $\rho=\tau$ and use the uniform lower limit for that one graph as $\tau\downarrow0$. We conclude
$$
              w+H_1\ge -C E,\qquad E=d^\gamma+\alpha a,
                    \quad \rho\le 2d,\quad |\xi|\le 2d .
 \tag{13}
$$

### 4. The ray chosen by the two values

Evaluate the two comparisons at the **same physical point** on the free plane, at $s=d/4$ and at the midpoint of the short arc. The two values of $w+H_1$ there sum to $a$, since the two ambient projections of $W$ cancel. Select the marked point and projection for which
$$
                           w+H_1\ge a/2
$$
there. Keep them fixed. Take $\tau=1/16$. In the following estimates assume $E/a$ is sufficiently small by absolute thresholds depending on the preceding constants. This smallness will be ensured by taking $\alpha$ small first, then testing a putative sequence with $A\to\infty$.

In the common right region $s>0$, with even reflection across $x=0$, (13) and interior Harnack give
$$
                  w+H_1\ge c a
   \quad\text{on }s=\tau d,\quad |x|,|\xi|\le 2\tau d .
$$
For detail join the midpoint to this compact face by a fixed chain of balls after dilation by $1/d$ in $s,x,\xi$, staying strictly inside $s>0,\rho<2d,|\xi|<2d$. The coordinates are uniformly bi-Lipschitz there. In physical balls the nonnegative function $w+H_1+CE$ has Laplacian bounded in modulus by a fixed constant. Subtract the zero-boundary potential of the load, bounded by $C d^2$ by comparison with a quadratic, and apply the ordinary positive harmonic Harnack inequality after adding $C d^2$. This proves the asserted bound since $d^2\le E$.

In particular
$$
           w+H_1\ge c_1 a\,s/d-C E
 \quad(0\le s\le\tau d,\ |x|,|\xi|\le\tau d)
 \tag{14}
$$
in the same reflected region. To check this, in the right box up to $s=\tau d$ with $|x|,|\xi|\le 2\tau d$ make $w+H_1+C E-C' s^2$ nonnegative and superharmonic using (13) and the bounded Laplacian, with $C',C$ chosen successively. It still has a positive multiple of $a$ as lower bound on the right end. Compare from below with
$$
     c a \sinh(Ls/d)
              \cos(\pi x/(4\tau d))\cos(\pi\xi/(4\tau d)).
$$
For a sufficiently large fixed $L$ this is subharmonic by (7), and for sufficiently small $c>0$ it is below the data. This proves (14).

In the actual fluid in $|s|,|x|,|\xi|<\tau d$ now use
$$
  \Psi=w+H_1+\ell\xi+
      P E\frac{x^2+\xi^2-L_1 s^2}{d^2}
                    -c_2 a\frac{s}{d},\qquad 0<c_2<c_1 .
 \tag{15}
$$
Choose $L_1$ large and fixed, then $P$ large and fixed. This function is superharmonic by (7), since $E/d^2\to\infty$, and the curvature contribution of the last term is nonpositive. Its $x$ derivative vanishes on the free plane. We check the rest of its boundary explicitly.

* On the graph $s\le0$, (10) bounds $w+H_1+\ell\xi$ below by $-C E(|s|/d+\xi^2/d^2)$. The positive angular quadratic covers the angular cost. The term $c_2 a|s|/d$ covers all remaining costs for $E/a$ small.
* On artificial faces the sum $w+H_1+\ell\xi-c_2 a s/d$ is at least $c_3 a |s|/d-C E$ by (13) for $s\le0$ and (14) for $s>0$, with $c_3>0$. The negative quadratic $-P E L_1 s^2/d^2$ is absorbed by half the positive term when $E/a$ is small. For $|s|=\tau d$ the remainder covers $CE$. When either $|x|=\tau d$ or $|\xi|=\tau d$, the term $P E\tau^2$ covers it by the choice of $P$.

Thus $\Psi\ge0$ by the maximum principle. The only Neumann face is a flat reflecting face. The possible nonsmooth intersections with the artificial cuts cause no issue for the continuous boundary comparison, which can be applied on each component. On the plane ray through the selected point,
$$
               w(0,R+s,0)+H_1\ge c_2 a s/d,\qquad 0<s<\tau d .
$$
By (11), for small $E/a$ the projection of $W+\widetilde g$ there is bounded below by $(c_2/2)a s/d$ for all sufficiently small $s>0$ on this individual graph. This contradicts (4).

All constants producing the upper threshold for $E/a$ were chosen uniformly for $0<\alpha\le\gamma/2$. But
$$
            E/a=\alpha+d^{\gamma-\alpha}/A .
$$
Choosing $\alpha$ below half that threshold makes an unbounded sequence of seminorms impossible. Taking the real and imaginary projections proves the uniform $C^\alpha$ estimate.

Consequently a subsequence $g_j\to g$ converges uniformly on $\bar D$, with $\|g\|_\infty=1$ and $(\Delta_u+k^2)g=0$ in $D$. For this compactness, the harmonic parts have uniformly convergent subsequences by the circle estimate and the maximum principle. The zero-boundary Poisson parts have uniformly bounded Laplacian by (3), hence are equicontinuous, for instance by the interior gradient estimate and the quadratic boundary barrier. The limit field $W_0$ and the convergence (6) are now available for this sequence.

### 5. Two regularity facts on the limiting cylinder

We need only finite angular sums for the comparison fields in this and the next section. The limiting $W_0$ itself need not be such a sum.

First consider an energy solution with smooth inhomogeneous terms of finite angular order on $L_0$, with Dirichlet values on the cap and vertical side given by the same smooth planar function and homogeneous Neumann data on the free plane. This includes the polynomial lift case of §2. Subtract a smooth extension independent of $x$ near the corners. For a single angular component of order $m$ multiply by $\sqrt r$ to get an equation in $s,x$. The Laplacian in these coordinates has the added potential $(1/4-m^2)/r^2$ and the other zeroth-order term is constant. The resulting right side is a bounded potential times the function plus a bounded term near each corner. The boundary endpoints in the meridian are homogeneous Neumann and Dirichlet at the lower corner with angle
$$
           \omega=3\pi/2\quad(H>0),\qquad \omega=\pi\quad(H=0).
$$
At the upper corner when present the angle is $\pi/2$ and both endpoints are Dirichlet.

For clarity, multiply by a radial cutoff near the corner, and write $t=\log\rho$ in local polar coordinates. Angular Poincaré and finite energy put the cutoff function and its first derivatives in unweighted strip $L^2(dt\,d\vartheta)$. Its strip Laplacian is an annular error plus $e^{2t}$ times the bounded potential term and bounded load. Thus the strip load is in $L^2$ after multiplication by $e^{-b t}$ for $0\le b<2$. At $b=5/4$ solve on the entire strip in the weighted norm, using Fourier transform in $t$ and the angular modes. The inverse denominators are
$$
                   \big[(b+i\lambda)^2-\mu_l^2\big]^{-1}.
$$
Here $\mu_l=(2l+1)\pi/(2\omega)$ at the lower corner, $\mu_l=2(l+1)$ at the upper corner, $l\ge0$. The absolute values are bounded by $C/(1+\lambda^2+\mu_l^2)$. The particular solution is therefore $e^{bt}$ times a strip $H^2$ function. The difference in each angular mode has only the two homogeneous powers $e^{\pm\mu_l t}$. The negative power is excluded by unweighted mass at $-\infty$, the positive powers with $\mu_l>b$ by weighted mass at $+\infty$. This leaves at the lower corner the possible term
$$
                        c\,\rho^\lambda\cos(\lambda\vartheta),
                  \qquad \lambda=\pi/(2\omega),
$$
and, for $H>0$, a possible multiple of $\rho\cos\vartheta=s$. No term is left at the upper corner.

The weighted remainder belongs to physical $H^2$ since its second derivatives cost at most $\rho^{-2}$ times the strip derivatives with volume factor $\rho^2\,dt\,d\vartheta$ and $b>1$. Its size is $O(\rho^b)$ by strip Sobolev embedding. Its gradient is $O(\rho^{b-1})$. Indeed on a scaled annulus its ordinary Laplace load is bounded by $C\rho^2$, since the function is now known to be bounded and the subtracted powers are harmonic. Reflect even or odd at a flat endpoint on balls meeting only one face, and use the interior gradient bound on the scaled balls before rescaling. It follows that the solutions in question are continuous up to the corners. Moreover, if they are known to be $H^2$ near the corners, the coefficient of the first lower-corner power vanishes since $\lambda<1$. Then their gradients are bounded there, including the possible linear term.

The second fact is the following construction. For a smooth compactly supported function $F$ on space with a finite angular expansion, solve on $L_0$
$$
 \begin{split}
       (-\Delta+1)Y&=F_x,\\
      Y&=0\quad\text{on the vertical side and free plane},\\
      \partial_x Y&=0\quad\text{on the cap}.
 \end{split}
 \tag{16}
$$
Use the coercive energy solution $Y\in H^1$. It has only the same finite angular orders by uniqueness. At the end it decays exponentially with its derivatives, by odd reflection across the free plane, cutoff and convolution with $e^{-|X|}/(4\pi |X|)$. Define
$$
       U(x,u)=\int_{-\infty}^x Y(t,u)\,dt,\qquad
       q(u)=-U(H,u),\quad u\in D .
$$
Then
$$
       (-\Delta+1)U=F,\qquad
       (-\Delta_u+1)q=-F|_{x=H}\quad\text{in }D.
 \tag{17}
$$
The first identity follows by differentiation in $x$ and decay at negative infinity. The second follows on the interior cap because $U_{xx}=Y_x=0$ there. We have $U_x=0$ on the free plane, and $U=-q(R,\theta)$ on the vertical side when present. The function $q$ is smooth on $\bar D$. Also $U$ decays at infinity and has bounded gradient near the entire cap, vertical side and lower rim.

We verify the regularity in these assertions. The integral is locally $H^1$ up to both corners by integration on vertical fibers as in §1. The cap trace belongs to $H^1(D)$ by the same integral with a fixed top level, and is a finite angular sum. Its planar equation (17) with smooth load gives regularity through $r=R$ by the ordinary radial equations there, and at the center by planar interior regularity. Near either edge $U_x=Y\in H^1$ and the first equation (17) supplies the second radial derivative in $L^2$ in each angular order since $r$ is bounded away from zero. Hence $U$ has meridian $H^2$ and is continuous to the edges. Its vertical side trace is independent of $x$ by tangential differentiation and (16), and continuity at the cap gives the asserted value. Its decay follows by integrating the exponential end estimate for $Y$ on the negative rays, including when $r$ is large and $x\le0$. Apply the first fact of this section with the planar lifting of $-q$, smoothly extended across the circle and independent of $x$ near the corners. The $H^2$ regularity removes the low power and gives the gradient bound. In particular with the signs in (17) there is no original oblique boundary term in (16).

### 6. Reconstruction of the vertical derivative without losing the edge condition

Write
$$
                     F_\infty=(1+k^2) W_0 .
$$
This is continuous on the limiting closure and vanishes at infinity. Choose $F$ smooth compactly supported in space with finitely many angular orders and
$$
                 \|F-F_\infty\|_{L^\infty(\overline{L_0})}\le\eta .
$$
Such choices exist for arbitrarily small $\eta>0$, by polynomial approximation on large compact sets and a spatial radial cutoff in a region where $F_\infty$ is small. Let $U,q$ be from (16)–(17) for this $F$. We claim
$$
                     \max_{r=R}|g-q|\le\eta .
 \tag{18}
$$
All constants in proving (18) may depend on this one comparison $F$.

Suppose instead the maximum is $M>\eta$ and choose a unit constant $\sigma$ with
$$
                    M=\max_{r=R}\Re(\sigma(g-q)).
$$
In the planar disk,
$$
         (-\Delta_u+1)(g-q)=(1+k^2)g+F|_{x=H}
                           =(F-F_\infty)|_{x=H}.
$$
The second equality uses $W_0=-g$ on the cap. The planar maximum principle gives $\Re(\sigma(g-q))\le M$ throughout the disk. Consequently
$$
                      Z=M+\Re\big(\sigma(W_0-U)\big)
$$
is nonnegative on all the true Dirichlet faces of $L_0$, has homogeneous Neumann condition on the free plane and tends to $M$ at infinity. It satisfies
$$
                      (-\Delta+1) Z\ge M-\eta>0 .
$$
The maximum principle and even reflection give $Z>0$ in the fluid and on the open free plane. This step requires only continuity to the Dirichlet faces, which was proved in §2.

We need a **uniform positive lower bound along the entire circle** near the outer rim. Take any fixed $3\pi/4<\omega'<\pi$, put $\lambda=\pi/(2\omega')<1$, and use the coordinates $\rho,\vartheta$ of §3. On a sufficiently small sector $0<\vartheta<\omega'$ the limiting domain contains this sector for every angular location on the circle, including for $H=0$. On it set
$$
             \Xi=r^{-1/2}\rho^\lambda\cos(\lambda\vartheta).
$$
The exact calculation $(-\Delta+1)\Xi=(1-1/(4r^2))\Xi$ follows from the meridian equation and harmonicity of the planar power. Thus for small fixed $c>0$, $Z\ge c\Xi$ by comparison. Indeed the power vanishes at $\vartheta=\omega'$ and at the vertex, its $x$ derivative is zero at $\vartheta=0$, and on the fixed outer arc $Z$ is strictly positive with a uniform minimum by compactness in both angles. Its bounded load is dominated after choosing $c$ small. In particular, on the two artificial cuts
$$
 \begin{array}{ll}
       s=t,  & -t\le x\le0,\\
       x=-t, & -t\le s\le t ,
 \end{array}
$$
for all sufficiently small $t>0$ we have $Z\ge c_0 t^\lambda$. Both cuts lie at angles at most $3\pi/4$. The use of a strictly smaller sector than the limiting opening avoids assumptions about a leading angular coefficient of the continuous limiting solution.

Set
$$
   \chi(\theta)=\Re(\sigma q(R,\theta)),\qquad
   M_j=\max_\theta\left[\Re(\sigma g_j(R,\theta))-\chi(\theta)\right].
$$
We have $M_j\to M$. Use the whole thin strip in the **actual** fluid
$$
       \mathcal S_{j,t}=\{|s|<t,\ -t<x<h_j(r,\theta)\}.
$$
For fixed small $t$, take $j$ large enough that $\varepsilon_j<t$ so the bottom is in the fluid. On the bottom and right cut, by convergence from §2 and the bounded gradient of $U$ near the limiting rim, for all sufficiently large $j$ depending on $t$,
$$
             \Re(\sigma W_j)+M_j+\chi\ge c_1 t^\lambda .
 \tag{19}
$$
Here $U=-q(R,\theta)$ at the rim, so $\Re(\sigma U)+\chi=O(t)$ on these cuts, negligible compared with $t^\lambda$. On the left cut $s=-t$ use (6) and $Z\ge0$. For $-t\le x\le H$ the quantity $\Re(\sigma U)+\chi$ is bounded in absolute value by $Ct$ there, by comparison to the vertical side for $x>0$ and to the rim for $x\le0$. For $x>H$ use the value at $H$ as in (6). The bound includes $H=0$. Thus
$$
             \Re(\sigma W_j)+M_j+\chi\ge -Ct \quad(s=-t).
 \tag{20}
$$
The constants in (19)–(20) are independent of sufficiently small $t$.

On the actual graph with $-t\le s\le0$ we have the lower bound $-C|s|$ for this same expression. Indeed, on the circle $\Re(\sigma g_j)\le M_j+\chi$, and its planar Laplacian has modulus at most $K^2$. Compare to the harmonic extension of $M_j+\chi$ plus $K^2(R^2-r^2)/4$. The harmonic extension of the smooth $\chi$ has bounded gradient. This also gives
$$
              \partial_r\Re(\sigma g_j)(R,\theta_j)\ge-C
 \tag{21}
$$
at every point $\theta_j$ giving the maximum $M_j$. There is no uniform upper bound on the gradients asserted here.

Now write $l(r)=R\log(r/R)$ and consider
$$
       B=\Re(\sigma W_j)+M_j+\chi
                         -c_2 t^{\lambda-1}l(r)-C_2 l(r)^2 .
 \tag{22}
$$
Since $\Delta l=0$, $\Delta l^2=2R^2/r^2$ and $\chi$ is smooth, the uniform bound (5) allows $C_2$ fixed making $B$ superharmonic in $\mathcal S_{j,t}$. It has zero $x$ derivative at the free plane. Choose $c_2>0$ small using (19). The function is nonnegative on both cuts there for all sufficiently small $t$. On the left cut and true graph use (20) and the bound $-C|s|$, respectively. For $s<0$ the term $-c_2t^{\lambda-1}l(r)$ is positive and dominates those costs and the quadratic. These assertions first fix $t$ sufficiently small and then $j$ sufficiently large. Comparison, again reflecting at the free plane, gives $B\ge0$ in the strip.

At the particular radial ray $\theta=\theta_j$ on the plane, $M_j+\chi(\theta_j)=\Re(\sigma g_j(R,\theta_j))$. Since $l'(R)=1$, (21)–(22) imply
$$
 \liminf_{s\downarrow0}
   \frac{\Re\big(\sigma[W_j(0,R+s,\theta_j)+\widetilde g_j(R+s,\theta_j)]\big)}
        {s}
                    \ \ge\ c_2t^{\lambda-1}-C>0
$$
for sufficiently small $t$. This is impossible by (4). The claim (18) follows.

### 7. The contradiction in the limiting fluid

For any comparison just used, (18) and the planar equation in §6 give $\|g-q\|_\infty\le\eta$ on the whole disk by the maximum principle in every constant phase. In the limiting fluid $(-\Delta+1)(W_0-U)=F_\infty-F$, with Dirichlet values of modulus at most $\eta$, free-plane Neumann zero and decay. The same comparison gives
$$
                        \|W_0-U\|_\infty\le\eta .
 \tag{23}
$$
This provides approximating primitives on the **whole** limiting fluid. We still have to pass their derivative boundary problem, in particular at the lower rim.

Take $\eta\downarrow0$, indexing $F,U,Y$ accordingly. The right sides $F$ are uniformly bounded on $L_0$ but their supports and derivatives need not be bounded uniformly. Nevertheless (16) gives a uniform $H^1$ estimate for $Y$ on every fixed truncation. Use the positive weight $\omega=e^{-\alpha\sqrt{1+|X|^2}}$ with fixed small $\alpha>0$. Test by $\omega Y$ and integrate the right side by parts in $x$. In detail
$$
 \int_{L_0} F_x \,\omega\bar Y
          =-\int_{L_0} F\,\partial_x(\omega\bar Y)
                       +\int_{\rm cap} F\,\omega\bar Y .
$$
There is no term on the vertical side or free plane. The volume term is bounded by a constant times the square root of the weighted energy by integrability of $\omega$. The cap term has the same bound by the fixed Lipschitz trace estimate near the cap. The gradient of the weight in the left side costs at most $\alpha/2$ times the weighted energy. Taking real parts proves the asserted estimate.

Since $Y=U_x$, (23) identifies its weak local $H^1$ limit up to the boundary as $Y_\infty=\partial_x W_0$ in the open fluid. It has zero Dirichlet trace on the free plane and vertical side. Pass to (16) in the weak form on compactly supported energy tests $\psi$ with those zero traces, using the displayed integration by parts to pass the loads by uniform convergence. The limiting right side equals
$$
                         (1+k^2)\int_{L_0}Y_\infty\bar\psi .
$$
Indeed $F_\infty=(1+k^2)W_0$ has this vertical derivative, and its cap value is the actual continuous trace. Integrate vertically on almost every fiber, with the test vanishing on the free plane and the vertical side having zero vertical normal component. This argument does not assume an a priori full $H^1$ bound on the limiting primitive near the corner. It proves
$$
             \int_{L_0}\big(\nabla Y_\infty\cdot\nabla\bar\psi
                                   -k^2 Y_\infty\bar\psi\big)=0 .
$$
The end is odd outgoing since $W_0$ has the even outgoing end. The weak mixed problem with zero Neumann condition on the cap and Dirichlet on the other faces therefore has only the zero solution by §2. Hence $W_0$ is constant on each vertical fiber. Its decay at the negative end forces $W_0=0$, contrary to its trace $-g$ on the cap and $\|g\|_\infty=1$. This contradiction proves the pole exclusion.

### 8. Physical use and finite smooth examples

Let $M(x,u)=(-x,u)$, fix a unit tangent plane $p=e^{ikd'\cdot u}$ with $k>0$ real and $|d'|=1$, and suppose $B=MA$. Assume $L$ in the statement lies in the own fluid of $A$, the graph over $D$ is part of its true smooth wall and the plane at $r>R$ belongs to the unbounded common fluid. At equal far fields Rellich and continuation identify the two actual totals on that unbounded component. Mirror covariance for the same plane gives $U_A\circ M=U_A$ there. Thus $V=\partial_x U_A$ vanishes on the free plane. Its incident part vanishes by the exact tangential incidence, so it is outgoing with the odd end. The field belongs to $H^1$ on bounded truncations even at the rim by smoothness to the own wall. The graph chain rule of §1 gives (1), with the weak form through the rim by the logarithmic cutoff argument. If $V$ vanished identically in $L$, the decay of the scattered term on each fixed vertical ray at its negative end would give $U_A=p$ up to the graph, impossible at the zero wall. Thus the theorem excludes equal far fields for the entire stated family, regardless of the remaining completion subject to these conditions. No identification in a bounded common fluid is used. Nor is an auxiliary pole by itself asserted to provide the prescribed plane.

For actual finite smooth examples take any sufficiently small $\varepsilon>0$. Set
$$
          a=R-\varepsilon/2,\qquad
          f(r)=-\frac{(r-a)(R-r)}{R-a}
$$
on $a-\varepsilon/8\le r\le R$ and a short continuation past $R$. Its slopes at $a,R$ are $-1,+1$, and its minimum is $-\varepsilon/8$. For any fixed $H\in(0,H_*]$ interpolate smoothly by a cutoff to this positive constant on $r\le a-\varepsilon/4$, using convex combinations of positive values. For a sequence with zero limiting height one may instead take $H=\varepsilon/4$. The polynomial on the inner transition is at most $3\varepsilon/8$. Introduce arbitrary smooth small angular perturbations preserving the signs, the height constraints and the values and radial derivatives at the two circles. For example add functions bounded by $\min(H/2,\varepsilon/2)$ with compact support in the constant region. Near the outer circle one may multiply the polynomial by
$$
                  1+c\,\chi(r)(R-r)\,\varepsilon^{-1}
                                          \cos(m\theta)
$$
with $0<c<1/4$, $0\le\chi\le1$ smooth supported in $|r-R|<\varepsilon/8$ and equal to one near $R$, for any positive integer $m$. This gives examples without even a rotational collar. The heights in (2) still hold and both slopes are preserved. Reflection of one horizontal coordinate can be retained by the angular choices.

Complete the lower wall for $r>R$ by a positive graph agreeing with the short continuation at $R$ and with the lower half of a sphere near its equator. For instance use radius $R+2$ with center $x=C$ on the axis, $C>H_*+2(R+2)+10$. Interpolate by a smooth convex-combination cutoff from the positive continuation within width $\varepsilon/4$ to $C-\sqrt{(R+2)^2-r^2}$. Use the upper wall $g_{\rm top}=C+\sqrt{(R+2)^2-r^2}$. The open material consists of $f<x<g_{\rm top}$ over $r<R+2$. Its fibers have positive length and $g_{\rm top}+f>0$. The two smooth faces join on an unaltered spherical collar and give a connected compact embedded one-sided boundary. The intervals and their continuous midpoints give a connected material. Its own exterior is connected by vertical escape below or above the intervals and passage around the footprint. Its mirror is another such material and they are distinct. Their only crossing circles are at $a,R$ with orthogonality by the slopes. The common interval $-f<x<f$ over $r<a$ gives a bounded connected common fluid. The negative annulus has no central fluid interval, and the two far ends and outer positive part join the unbounded common fluid. In particular the required subgraph and visible plane conditions hold.

These examples and the uniform exclusion concern a particular degeneration of apertures. They do not determine the original three-dimensional uniqueness question or the possible obstruction at a general finite graph outside (2).
