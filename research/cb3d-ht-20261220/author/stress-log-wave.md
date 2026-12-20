# Imaginary logarithmic time at a transverse edge

Author-side countertests and a strengthening for [log-wedge.md](log-wedge.md). This note makes no independent review determination. The geometry needs two local analytic faces with a transverse margin on the chart. Their opening can vary. Uniformity with respect to the coefficients and radii in a Peano condition is distinct from uniformity as the analytic chart or its opening degenerates.

## 1. Stress points in (118)–(126)

* The three-angle interpolation straightens both walls while keeping the continued first wall at $\theta=\pi$. It is increasing by compactness of $[0,\alpha_0]$ and the identity derivative there at $s=r=0$. In regular tube coordinates the edge-transverse entries of the inverse metric are $O(r)$ and the transverse correction to the identity is $O(r^2)$. Converting a transverse derivative costs $r^{-1}$ times bounded combinations of $E,D$. After multiplication by $r^2$, the terms containing a longitudinal derivative thus cost $O(r^2)$ even in a twisting frame. The terms with no longitudinal derivative can have order $O(s)$ when the opening varies. Freezing those terms to $O(r)$ everywhere would be false. At the center the leading two-dimensional operator is exactly $E^2+D^2$.
* In (122) the angular Dirichlet inequality supplies the missing unweighted $L^2$ control down to $\lambda=-\infty$. The cutoff in the radial variable must have transition at a positive outer radius with $|E\chi|\le Cr/(\tau-\tau')$. A cutoff at a remote negative value of $\lambda$ can be removed separately by the finite energy and angular inequality. The estimate for the final difference quotient uses only $\|r\,\delta_hv\|_2$, available from $\|r\partial_sv\|_2$ or $\|Ev\|_2$ at the preceding order. Shifts of $\lambda$ multiply the weights by constants bounded in either direction for small shifts. The divided difference of a lower coefficient-gradient product uses at most the current predecessor order. There is no need to postulate trace regularity at the edge for the differentiated solutions.
* In the energy induction, passing from order $m$ to $m-a$ contributes a factor at most $m^a$ from all binomial terms of order $a$ times $a!$. With the successive radii separated by $1/n$ this costs at most a geometric sum after division by $(B n)^m$. The change to (121) only costs two additional derivatives, since $D$ is already in the energy. In particular the complex bidisks of (121) give **Hilbert-space** bounds at both endpoints of the angle. The equation with $D^2$ removed from the right gives $D^2 u$ in angular $L^2$ on smaller bidisks.
* For (124) the correct domains for $(W_1,W_2)$ are $H^1_0$ and $H^1$, respectively. In the sine and cosine bases the block of index $j\ge1$ is $i(j\pi/\alpha_0)$ times the exchange matrix. The constant mode in $W_2$ has zero angular derivative and is fixed by the free group. There is no leftover angular derivative in the perturbation after writing $EDu=\partial_aW_2$. In particular a term with two longitudinal derivatives costs $O(r_0^2 r_0^{-1}/\epsilon)=O(\epsilon^3)$. The term in $u$ without derivatives is controlled even with the division by $\epsilon$ because its coefficient is $O(\epsilon^2)$.
* The group is used at real time only. Iterating on successively smaller bidisks bounds the ordered integral by (126) without differentiating the unbounded generator. The same iteration on a difference between two bounded mild solutions on a larger disk gives uniqueness on smaller disks. At fixed center, the dependence through $a+it$ allows time translation by $h$ and parameter translation by $ih$ to be compared on common disks. The small-time agreement of the two initial germs is essential here. After this comparison the continuation is holomorphic. Testing $D W_4=\epsilon W_2$ against functions smooth on the closed interval transports the weak derivative and zero traces. The quantity glued between different centers is $u=W_4/\epsilon$ and its unscaled derivatives. The two scaled auxiliary components have center-dependent normalizations and should be undone before comparison.
* Formula (128) uses only real limits from the fluid at smooth points on the first face. On that face the analytic composition with $J$ is $O((|s|+r)^N)$ on a half-disk. Its first nonvanishing homogeneous polynomial, if of degree below $N$, would vanish on an open half-plane. This observation needs no control on polynomial coefficients and no boundary derivative of the Peano remainder.

A fixed strip of complex $\lambda$ would be insufficient to infer the conclusion from the asymptotic alone. Even in a cone $|\Im\lambda|<c(-\Re\lambda)$, $\Re\lambda<0$, choose $1<p<\pi/(2\arctan c)$. Then $\exp(-(-\lambda)^p)$ is bounded, nonzero and has decay of every order on the negative real ray. This tests any proof trying to discard the long imaginary displacements. It is not a Dirichlet solution counterexample.

## 2. A shorter state and an improved time range

The continuation can alternatively be made with
\[
 |\Im\lambda|<c e^{-\Re\lambda/2},\qquad
 |s|<c e^{\Re\lambda/2},\qquad \Re\lambda<-L_0 .
\]
Put $h=\sqrt{r_0}$, $s=hy$, $\lambda=\lambda_0+a+it$. Use
\[
 Y=(u,v,z)=(u,Eu,r_0\partial_su)\in H^1_0\times L^2\times L^2,
 \qquad \|Y\|^2=\|Du\|_2^2+\|v\|_2^2+\|z\|_2^2.
\]
The free generator $(iv,-iD^2u,0)$ is skew-adjoint by the sine expansion with the displacement coefficient weighted by $j\pi/\alpha_0$. Its group preserves this norm. The full equation adds $(0,i\mathcal Bu,ih\partial_y v)$. In the second component $E^2u=\partial_a v$, $EDu=\partial_aDu$ and all terms without $\partial_s$ cost $O(h)$ multiplying at most one disk derivative in this norm. In particular $u$ is controlled by $\|Du\|_2$. Mixed longitudinal derivatives use $h^{-1}\partial_y v$ or $h^{-1}\partial_y Du$ against $O(h^4)$. The twice-longitudinal derivative is $h^{-3}\partial_y z$ against $O(h^4)$. Thus the Cauchy loss in (126) is $Ch/(b-b')$. All initial and coefficient bounds, agreement of the mild equation with the initial germ and the time-shift proof work as above. The continued displacement is itself in $H^1_0$, so angle evaluation is bounded without any reconstruction. This gives the displayed time range.

## 3. A quantitative estimate with the order in the exponent preserved

With the preceding variant put $\lambda=-L_1-w-2\log(1+w)$ for $\Re w\ge0$. The map lands strictly inside the stated region since
$|\Im\lambda|\le|\Im w|+\pi$ and $e^{-\Re\lambda/2}=e^{(L_1+\Re w)/2}|1+w|$. Set $s=\zeta e^\lambda$, $|\zeta|\le1$ real. Normalize the middle-ray value by $CM$ to obtain $|f|\le1$ as in (127). From (129), for every $0<b<N$, $g(w)=e^{bw}f(w)$ is bounded on the nonnegative real axis by a finite constant that can depend on the ray and field. It is bounded by one on the imaginary axis. In the upper and lower right quadrants respectively multiply it by
\[
    \exp\{-\eta e^{\mp3\pi i/8}w^{3/2}\}.
\]
The real part inside the factor multiplied by $-\eta$ is at least $\cos(3\pi/8)|w|^{3/2}$. This defeats $e^{b|w|}$ on large arcs. By the maximum principle and then $\eta\downarrow0$, $g$ is bounded on the whole half-plane. Apply the maximum principle to $g/(1+\eta w)$ there and let $\eta\downarrow0$. This removes the nonuniform bound. Sending $b\uparrow N$ yields $|f(w)|\le e^{-N\Re w}$. For $w>0$ this implies
\[
  |u(s,\log r,\pi)|\le CM [C r (1+|\log r|)^2]^N,\qquad |s|\le r .
\]
The original four-state proof suffices with the exponent two on the logarithm replaced by four.

The same order estimate holds for arbitrary small $r>0$ and even complex $s$, with $r$ on the right replaced by $m=|s|+r$. Indeed fix the $s$ disk of radius $R$ supplied by (121) for this real $\lambda$, and normalize to unit bound. On the disk slit at $[-r,r]$ the potential
\[
 B(s)=\frac{1}{2r}\int_{-r}^r\log\frac{R-r}{|s-x|}\,dx
\]
is nonpositive on the outer circle, bounded above by $D=\log(e(R-r)/r)$ on the slit, and at least $A=\log((R-r)/m)$. The upper bound on the slit follows by symmetry and direct integration at its midpoint. For $m$ sufficiently small $D\ge A\ge e$. The negative logarithm of the normalized modulus is at least $N(D-2\log D-C)$ on the slit, and therefore at least
\[
        N(D-2\log D-C) A/D \ \ge\ N(A-2\log A-C)
\]
by the maximum principle and monotonicity of $\log x/x$ for $x\ge e$. This proves the claim. All constants are independent of the Taylor coefficients and radii. Only the trace on the continued face is estimated.

In the physical application the propagation from the collar into the remaining compact part of a face requires its fixed analytic charts, as assumed at the start of §7. A merely smooth varying continuation away from the collar would not be justified by analytic propagation. The restriction to the prescribed incident plane enters in identifying the true core solution and in the symmetry for the two restrictions. This note gives no construction of unbounded matching orders.
