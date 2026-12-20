# Uniform true-field control on solids made of parallel intervals

HM author proof. A fixed-frequency estimate is needed before applying an aperture-budget or exterior compactness test to rapidly changing walls. It is possible to let **both** graph sheets degenerate. The adaptation below was prompted by the bounded-room compression calculation in rooms-compression.md. It works directly with the outgoing problem. No high-frequency nontrapping estimate or common star center is assumed.

## The estimate

Fix $k>0$, a unit incident plane, a bounded planar Lipschitz domain $D$ and a height bound $H_0>0$. For every legal body of the form
$$
 A=\{(x,u): u\in D,\ f(u)<x<g(u)\},\qquad |f|,|g|\le H_0,
 \tag{U}
$$
where $f<g$ on the entire base and the sheets are smooth in $D$ (folds at its boundary allowed), extend the true total by zero to the material. On every fixed ball $B_R$ there is a bound
$$
 \|\widetilde U_A\|_{H^1(B_R)}\le C(k,D,H_0,R).
 \tag{U1}
$$
The estimate holds uniformly in the incident unit direction. More generally it holds along a sequence with varying projections $D_j$ if they stay in a fixed bounded set, eventually contain each compact subset of $D$, and their closures eventually miss each compact subset of $\mathbb R^2\setminus\bar D$. The bound for such a sequence may depend on the sequence. No slope, rim curvature, lower thickness or inter-body separation enters the fixed-base bound. We make no assertion of convergence of the domains to a legal obstacle.

### Reduction to a zero exterior limit

It suffices to treat one large ball containing the entire fixed housing with ample extra room. If the norms diverge, divide each zero-extended total by its $H^1$ norm in this ball, obtaining $u_j$ with norm one. The incident part tends to zero smoothly on fixed compact sets. Pass to a weak $H^1$, strong $L^2$ limit $u$. On a fixed annulus strictly inside the ball and outside the housing, convergence is smooth on compact subsets by interior estimates. On a sphere there the imaginary outward flux of each total vanishes by the Dirichlet energy identity. Green representation on this sphere for the radiating part gives smooth convergence on larger compact annuli, including across the original truncation radius. It gives an outgoing limit outside the sphere. Its imaginary power is zero, so its far field is zero and the limit vanishes there by Rellich. By continuation $u$ vanishes off $[-H_0,H_0]\times\bar D$. Indeed every fixed compact fluid ball off that cylinder along a path out is eventually free. The argument also covers bounded holes of the planar base because they lead out in the $x$ direction.

The weak Helmholtz equations pass to tests supported on those free sets. If $u=0$ everywhere, a cutoff equal to one around the housing and the elementary energy inequality
$$
 \|\chi\nabla u_j\|_2^2\le C_k(\|\chi u_j\|_2^2+\|u_j\nabla\chi\|_2^2)
$$
give strong convergence to zero, contradicting normalization. The test $\chi^2 u_j$ is legitimate on the varying Dirichlet exteriors, with no boundary constants. We show that no mass can be left in the cylinder.

### A one-sided dilation test

Fix a smooth cutoff $\chi_0(x)$ equal to one on $[-H_0-1,H_0+1]$ and zero outside $[-H_0-2,H_0+2]$. Take the initial ball large enough for this box and small fixed dilations of it. On $\mathbb R\times D_j$ split $\chi_0 u_j$ into the left part $v_j$ on $x<f_j(u)$ and the right part on $x>g_j(u)$, each extended by zero in the rest of that cylinder. They are $H^1$ there with disjoint gradients almost everywhere, by zero trace and local graph charts. Their equations on the respective open sides have loads tending to zero in $L^2$ since all cutoff derivatives fall in the fixed free region. The split is **only** used inside the footprint. No extension through its lateral edge is used for the varying functions.

After extraction on interior cylinders both parts have limits $v,v^+$ in $H^1(\mathbb R\times D)$, weakly on compact subcylinders and strongly in $L^2$ there, by the common integral bound and exhaustion. They sum to $u$ there and $|v|,|v^+|\le |u|$. In particular $v$ and $v^+$ have zero lateral trace because $u$ does and the modulus inequalities pass to traces. The Lipschitz boundary Hardy estimate yields
$$
 \lim_{\epsilon\downarrow0}\epsilon^{-1}
 \|v\|_{L^2(\mathbb R\times\{u\in D:\operatorname{dist}(u,\partial D)<2\epsilon\})}=0 .
 \tag{U2}
$$
Indeed in finitely many graph charts use the one-dimensional inequality for zero-endpoint functions $\int|v|^2/s^2\le4\int|\partial_s v|^2$ with tangential cutoffs, then absolute continuity of the integral. The same holds for the right part.

Use $0\le\eta=\eta_\epsilon(u)\le1$, zero up to distance $\epsilon$ from the side, one past $2\epsilon$, $|\nabla\eta|\le C/\epsilon$. Its support lies in $D_j$ for large $j$ at fixed $\epsilon$. For $0<t<1/4$ and $h=H_0+1$ set
$$
 v_{j,t}(x,u)=v_j\big(h+(x-h)/(1+t),u\big).
$$
It pushes support left since $h>f_j$. The functions $\eta v_{j,t}$ and $\eta v_j$ are admissible Dirichlet tests on that side. The former has zero trace there because the preimage of the left graph under the expanding map has coordinate larger than $f_j$. The zero extensions on the other side of that graph do not create a boundary term in these weak tests.

Write $E_\eta(v,w)=\int\eta(\nabla v\cdot\nabla\bar w-k^2v\bar w)$ and $E_\eta(v)=E_\eta(v,v)$. Then for $z_j=v_j$ or $v_{j,t}$,
$$
 |E_\eta(v_j,z_j)|\le o_j(1)+C\epsilon^{-1}
     \|z_j\|_{L^2(\mathbb R\times\{\epsilon\le\operatorname{dist}(u,\partial D)\le2\epsilon,\ u\in D\})}.
$$
Taking the limsup first in $j$, then $\epsilon\downarrow0$, gives zero by local strong convergence, the bounded dilation factor and (U2). Taking a shape derivative before this order of limits would incorrectly introduce unsuppressed cutoff derivatives.

The exact change of variables gives
$$
 E_\eta(v_{j,t})=(1+t)E_\eta(v_j)
   -\big(1+t-(1+t)^{-1}\big)\int\eta|\partial_x v_j|^2.
$$
On the other hand $E_\eta(v_{j,t}-v_j)\ge -C t^2$ since the $L^2$ difference is at most $Ct$ by the one-dimensional fundamental theorem, the common bounded support in $x$ and the uniform first derivative bound. Expanding this last form, using the two tests and the exact dilation identity, first take $j\to\infty$ in the weak lower bound on each fixed inner subcylinder, then let $\epsilon\downarrow0$. We obtain
$$
 \big(1+t-(1+t)^{-1}\big)\|\partial_x v\|_2^2\le Ct^2 .
$$
Now let $t\downarrow0$. Then $v$ is independent of $x$ and belongs to $L^2$, so it vanishes. Reverse $x$ for $v^+$. This proves (U1). The same argument for compactly supported $L^2$ loads of bounded norm, with the flux contribution of the normalized load tending to zero, gives the corresponding uniform outgoing resolvent bound on fixed balls (take the auxiliary outer sphere beyond the load).

### Power and limits of the estimate

For all these geometries the compact source $(\Delta+k^2)\widetilde U_A$ has uniformly bounded $H^{-1}$ norm in a fixed housing. It is also a measure of bounded variation uniformly on the housing. For a real projection, the positive part of its zero extension has nonnegative distributional image under $\Delta+k^2$. Test the true equation by a smooth nonnegative cutoff times the derivative of a convex smoothing of $t_+$, zero through zero with $0\le t h'(t)-h(t)\le\epsilon$. Integration by parts and the limit give this positivity. Test the positive measure against a cutoff equal to one on the housing and bound by the local $L^2$ norm. Subtract the corresponding negative-part measure, then combine real and imaginary projections. In particular no growth of surface area can by itself make the full pressure variation diverge at fixed housing. This control does not identify a weak limit on moving walls, or bound $\|\partial_x U_A\|_{L^2(I)}$ up to an arbitrarily changing rim.


## A nonlinear gap on a neighborhood of just one patch

Take $k=1$, $p=e^{iz}$, $M(x,u)=(-x,u)$. Keep (U) with $f\ge-d_0$ for fixed $d_0>0$. Fix a compact planar disk $L\Subset D$ about $u=0$ and a continuous function $g_*$ on a neighborhood of it with $\inf_L g_*>d_0$. Suppose the following **specific test** holds.

* No outgoing layer with a compact $H^{-1}$ source in $[-d_0,H_0]\times\bar D$, added to $p$, vanishes on the reflected graph $x=-g_*(u)$ over the interior of $L$.

For example the analytic germ from (G) satisfies the test by (D3)–(D4), using a source of any fixed finite norm and the identity theorem. No analytic assumption on the actual neighboring body is necessary. Fix a nonempty relatively open bounded mirror patch $P$ with closure outside the housing footprint, in the unbounded planar complement. There exist $c,\epsilon>0$, depending only on the fixed data, such that
$$
 \sup_L|g-g_*|\le\epsilon
 \ \Longrightarrow\
 \min\left\{
 \|F_A-F_{MA}\|_{L^2(S^2)},\
 \min_{|\eta|=1}\|\Re(\eta\partial_x U_A)\|_{L^2(P)}
 \right\}\ \ge c .
 \tag{U3}
$$
One can shrink $P$ to a smaller disk compactly contained in it. The other portions of **both** walls can change unrestrictedly within the class (U) and the stated lower constraint, with no derivative norm and no common collar. Even $J$ symmetry, a circular seam and the number of hidden components can be dropped. If the remote patch is separated from the aperture by some extra geometry this proof still requires the free paths specified below. The fixed half-space suffices.

Indeed, if (U3) fails, take a sequence with the graph error tending to zero and one measured quantity tending to zero. By (U1) pass to a locally weak $H^1$ limit of the zero extensions. Its source is supported in the same fixed housing, bounded in $H^{-1}$, and its exterior germ is the actual unit plane plus the outgoing potential of that source with the negative sign. This follows by Green representation, or by weak convergence of the compact sources against the fundamental solution away from the housing. Thus the FF4 amplitudes converge smoothly. Take a convergent subsequence of the phases if necessary. Vanishing far difference gives equality of the two limiting fields outside a large sphere by Rellich. Vanishing of the real projection on $P$ gives the same equality. In fact the odd reflected difference has vanishing real Cauchy data after that constant rotation. Its real part is zero on the connected free region out to infinity. The odd difference is outgoing with no incident term, and two radial sequences with phases $1,i$ force its full far amplitude to vanish.

Write the first limiting field as $V$, the other as $V\circ M$. The tube over $L^\circ$ with $x<-g_*(u)$ is eventually common free fluid on each of its compact subsets and connects straight to negative infinity. Therefore $V=V\circ M$ there by continuation. The first is analytic throughout $x<-d_0$. On almost every vertical line the true reflected field vanishes at $x=-g_j(u)$ in the continuous one-dimensional representative. The squared $L^2(du)$ norm of its value at $-g_*(u)$ is at most
$$
 \|g_j-g_*\|_{\infty,L}\int_{[-H_0-1,H_0+1]\times L}
        |\partial_x(\widetilde U_{A_j}\circ M)|^2 .
$$
Evaluation at this fixed bounded graph is a bounded map from $H^1$ to $L^2(du)$ by one-dimensional Sobolev evaluation, even for continuous $g_*$ without a derivative bound. The limit is zero there. From the lower side the vertical representative equals $V$, so $V$ vanishes on the patch by continuity, contradicting the specific test. In particular the exact failure at (G) cannot be approached by avoiding its single complex arc by a small real change in height, even with no analytic continuation whatsoever of the perturbed arcs.

A useful stronger version takes $g_j\le g_*+o(1)$ on $L$ and only requires $|g_j-g_*|\le o(1)$ on subsets of $L$ of area at least $\sigma>0$. Here assume $g_*$ real analytic on a connected neighborhood. The free-tube argument is unchanged. Evaluation at $-g_*$ converges **strongly** in $L^2(du)$, since one-dimensional evaluation obeys
$$
 \|v(-g_*(u),u)\|_{L^2(L)}^2
 \le C\|v\|_2(\|v\|_2+\|\partial_x v\|_2)
$$
on a fixed box containing the whole graph, enlarged to contain $\sup_L |g_*|+1$ in the one-sided version, and the moving fields converge strongly in volume $L^2$. The small integral on the varying subsets forces the zero set of the limiting trace to have area at least $\sigma$ by testing the sets where its modulus is $\le\delta$ and taking $\delta\downarrow0$. Its analytic expression from below is zero on the whole disk. Thus some fixed tolerance and positive gap work for that one-sided version too. No convergence of a complete obstacle family in a smooth topology is used.
