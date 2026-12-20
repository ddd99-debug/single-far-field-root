# A polynomial obstruction on every proportional band of the actual tangent sphere

Author manuscript for the half-turn crossing search. This note uses [the logarithmic-wave argument](log-wedge.md) and the finite truncation and local surface estimates in [the tangent-ball test](inner-gap.md). It does not use a uniform bound on a Taylor coefficient over a varying family.

## 1. Scope and claim

Use $k=1$, $p=e^{iz}$ with coefficient one, and the full three-dimensional complex FF4 column. A change of length and orthonormal coordinates returns any prescribed $k>0$ and unit incident axis. Let $A$ be a legal smooth material, $B=RA$ its half-turn image, $C=A\cap B$ the Lipschitz core. Assume the physical gluing and exposed-face hypotheses of §7 of log-wedge.md. In detail the common exterior is connected, $G_C=G_A\cup G_B$, the inner faces give the boundary of $C$ up to the seams, and the exterior face $S=\partial A\cap G_B$ is connected real analytic. The two original walls are real analytic near an exposed transverse seam point $P$. The angle at $P$ can be arbitrary transverse, and need not be constant nearby. Write (T) for equality of the two full columns.

Use the true total $U_C$ with the prescribed incident plane and the outgoing correction. Fix $y=P+a\nu_A(P)$ for $a>0$ sufficiently small, with $a<1$. The closed ball with center $y$ and radius $a$ meets $\bar A$ only at $P$ and has strictly positive quadratic separation from $\bar A$ in directions tangent to the wall. This follows by the smooth graph representation at $P$ and taking $1/a$ larger than a local bound on the wall curvatures in that graph. Write
\[
 f(\omega)=U_C(y+a\omega),\qquad
 b_l=\|\Pi_l f\|_{L^2(S^2)},\qquad
 B_N(\delta)=\left(\sum_{\delta N\le l\le N}b_l^2\right)^{1/2},
 \qquad 0<\delta<1,
\]
where $\Pi_l$ uses all harmonics of degree $l$. The boundary trace on the ball is in $L^2$ by the local finite energy. The coefficients are those of a regular interior Helmholtz expansion of the **total**, with no freedom to prescribe additional modes.

**Claim.** For each fixed pair and fixed $\delta$, if (T) fails then
\[
                     B_N(\delta)\ge N^{-C}\qquad (N\ge N_0) .          \tag{LB1}
\]
The constants can depend on the fixed physical field. If (T) holds, $b_l\le C e^{-cl}$. The latter follows exactly as in §1 of inner-gap.md. Indeed the two exterior totals glue to $U_C$ and the smooth original solution for $A$ continues analytically through $P$ by its analytic wall and Dirichlet condition. The tangent ball then has an enlarged concentric ball of regularity, and the regular radial factors give exponential decay. These statements do not exclude (T) itself.

## 2. Finite expansions at a single edge point

Use (120)–(121) of log-wedge.md with $\lambda=\log r$, $E=\partial_\lambda$, $D=\partial_\theta$ and frozen angular interval $(0,\alpha_0)$. Define
\[
 \nu_n=n\pi/\alpha_0\quad(n\ge1), \qquad
 \mathcal L=\{\nu_n+p:n\ge1,\ p\in\mathbb Z_{\ge0}\}.
\]
This is a locally finite set with positive minimum. For any $q>0$ off $\mathcal L$ and each fixed $j\ge0$ one has, with $u_j=\partial_s^j u(0,\lambda,\cdot)$,
\[
    u_j=\sum_{\mu\in\mathcal L,\ \mu<q}
                e^{\mu\lambda}P_{j,\mu}(\lambda,\theta)
                +O_{H^1_0}(e^{q\lambda}) \quad (\lambda\to-\infty).   \tag{LB2}
\]
Each $P$ is a finite polynomial in $\lambda$ with angular coefficients in $H^2\cap H^1_0$. The remainder estimate holds after any fixed number of $E$ derivatives with the expansion differentiated accordingly. No convergence of a full series is asserted.

Here is the constant-coefficient inversion used in the proof. Suppose $v$ has bounded $H^1_0$ norm with all fixed $E$ derivatives as $\lambda\to-\infty$, and
\[
                (E^2+D^2)v=g .
\]
Suppose $g$ has a finite expansion with powers from $\mathcal L$ below $q$ and remainder $O_{L^2}(e^{q\lambda})$, also with all fixed $E$ derivatives. For a term $e^{\mu\lambda}P$ solve for a particular solution $e^{\mu\lambda}Q$ by
\[
              (D^2+\mu^2+2\mu\partial_\lambda+\partial_\lambda^2)Q=P .
\]
On the orthogonal complement of $\ker(D^2+\mu^2)$ invert $D^2+\mu^2$ with zero endpoints, working down from the highest polynomial degree. Its inverse there maps $L^2$ to $H^2\cap H^1_0$ by the sine basis. On the kernel solve $(2\mu+\partial_\lambda)\partial_\lambda Q=P$ on polynomials, integrating once, which permits an extra logarithm. These particular solutions and all their fixed $E$ derivatives remain bounded at $-\infty$ since $\mu>0$.

It remains to treat $g$ of order $O_{L^2}(e^{q\lambda})$ alone. Translate the upper endpoint of the half-line to zero. In the sine mode of frequency $\nu$ the bounded homogeneous lift of the endpoint data is $e^{\nu\lambda}v_\nu(0)$ and the zero-endpoint inverse has kernel
\[
    -\frac{e^{-\nu|\lambda-t|}-e^{\nu(\lambda+t)}}{2\nu},\qquad
                                     \lambda,t\le0 .
\]
The sign and the unit derivative jump follow by direct differentiation. On the modes $\nu>q$ let $\nu_*$ be the smallest such frequency. Applying the angular energy weight $\nu$ to the kernel, the operator norm on those coefficients is bounded by $e^{-\nu_*|\lambda-t|}$. Integrating against $C e^{qt}$ gives $O(e^{q\lambda})$, and the homogeneous high lift obeys the same estimate. On the finitely many modes $\nu<q$, the part for $t\ge\lambda$ contains a coefficient of $e^{\nu\lambda}$ with integral of $e^{-\nu t}g_\nu(t)$ from $\lambda$ to zero. Extending that integral to $-\infty$ costs $O(e^{q\lambda})$ in the solution. The part for $t<\lambda$ with $e^{-\nu(\lambda-t)}$ is also $O(e^{q\lambda})$. The image term of the kernel and the endpoint lift are exactly homogeneous. This proves the desired form after extracting the low homogeneous terms.

Once the residual $v_{\rm rem}$ is $O_{H^1_0}(e^{q\lambda})$, apply the same inversion to $E v_{\rm rem}$. No lower homogeneous term can occur, since integration from $\lambda$ to $\lambda+1$ would produce in the difference of $v_{\rm rem}$ a nonzero factor $(e^\nu-1)/\nu$ times that lower term. Orthogonality in the sine basis separates the terms. Repeat for successive derivatives. This argument justifies the derivative assertion without differentiating an error bound.

To prove (LB2), start with the unexpanded bound for all $j$ and their $E$ derivatives from (121), corresponding to weight zero. Increase the weight to $q$ in finitely many steps of size less than one with endpoints outside $\mathcal L$. At each step from $q_0$ to $q_1$ prove the new assertion successively for $j=0,1,2,\dots$. Differentiating the right side of (120) $j$ times in $s$ at zero gives two groups.

* Terms with a positive power of $r$ multiply $u_i$ or its $E,D$ derivatives for $i\le j+2$. They need only the old weight $q_0$, since $q_0+1>q_1$. The terms with longitudinal derivatives even have a factor $r^2$.
* Terms with coefficient nonzero at $r=0$ have no original longitudinal derivative. At least one $s$ differentiation must have hit their coefficient, since it vanishes at $(s,r)=(0,0)$. They therefore involve only $i<j$, already available at weight $q_1$.

Coefficients are analytic in $r$ after fixing the point and taking the indicated $s$ derivatives. Expand them to the finite order needed. Since at most one $D$ occurs on the right, angular $H^1$ suffices for every multiplier and the new right side is controlled in $L^2$. Multiplication by positive integer powers preserves $\mathcal L$. All fixed $E$ derivatives obey the same estimates. The inversion above finishes the induction. Overlapping truncations agree by uniqueness of finite sums of distinct powers with polynomial logarithms. No assumption of a fixed opening on an edge interval entered the proof.

## 3. The first term on the continued surface

Use the signed chart $\Psi(s,t)$ on the first original wall which equals $X(s,t,\pi)$ for $t>0$ and $X(s,-t,0)$ for $t<0$. This is an analytic chart by the three-ray construction. Its tangent vectors at zero are orthonormal. Write $g(s,t)$ for the trace of $U_C|_{G_A}$ there. Thus $g=0$ for $t<0$. For $t>0$ Taylor expansion in $s$ at fixed $t$, using (121) and then (LB2) at $\theta=\pi$, gives
\[
 g(s,t)=\sum_{j+\mu<q} s^j t^\mu p_{j,\mu}(\log t)
                     + O((|s|+t)^q) .                               \tag{LB3}
\]
Here $j\ge0$, $\mu\in\mathcal L$ and $q$ can be chosen outside $\mathcal L$ and nonintegral. The Taylor remainder after degree $\lfloor q\rfloor$ is $O(|s|^{\lfloor q\rfloor+1})$ uniformly down to $t=0$. The discarded finite terms with total degree strictly larger than $q$ are $O((|s|+t)^q)$ because $\mu>0$ and powers of $t$ dominate logarithms. For example scale by $|s|+t$ and bound $(t/(|s|+t))^\mu$ times any fixed power of its logarithm. No lower bound on the ratio $t/(|s|+t)$ is needed.

If all the coefficients of (LB3) vanish then (129) holds for every $N$, so (119) gives an open zero patch. By the analytic connectedness and physical restriction in §7 of log-wedge.md this forces (T). Thus failure of (T) gives a **first** total degree $\beta>0$ in $\mathcal L$. Let $M$ be the largest power of the logarithm among its nonzero terms. Uniformly on bounded sets of $(s,t)$ one has for $\rho\downarrow0$,
\[
 g(\rho s,\rho t)=\rho^\beta
       \sum_{a'=0}^M(\log\rho)^{a'} G_{a'}(s,t)
                 +O(\rho^{\beta+\eta})                              \tag{LB4}
\]
with some $\eta>0$. Each $G_{a'}$ is a finite sum of $s^j t_+^\mu(\log t_+)^b$ with $j+\mu=\beta$ and the one-sided factor set to zero for $t\le0$. Values at $t=0$ can be assigned zero for the trace. These functions are Hölder continuous on bounded sets since every $\mu$ is positive. The top $G_M$ is homogeneous, vanishes on $t<0$ and is nonzero on some part of $t>0$. In fact $G_M(\zeta,1)$ is a nonzero polynomial in $\zeta$, so a nonzero value occurs in every open interval of slopes. In particular there is a ray of arbitrarily small absolute slope on which the trace has a lower bound $c t^\beta$ for all sufficiently small $t>0$.

## 4. A superpolynomially small band contradicts (LB4)

Here are the scale changes and the precise dependence on the tangent-ball argument. Failure of (LB1) gives a sequence $N\to\infty$ and numbers $L=L_N$ such that
\[
           B_N(\delta)\le e^{-L},\qquad
          \log N=o(L),\qquad L\le\sqrt N,\qquad h=L/N .
\]
Indeed take increasingly large exponents of the polynomial and cap $L$ at $\sqrt N$. The previous tangent-ball result used an additional condition $L/\sqrt N\to\infty$ for propagation **after** reaching a small real patch. We only need that patch.

At $\Psi(s,t)$ the signed distance to the second wall is $d_*t+O(s^2+t^2)$ with $d_*>0$ by transversality and the orientation toward $S$. The tangent-ball distance is $a+O(s^2+t^2)$. Hence for $|s|\le T=|t|$ one has the analytic continuation ball of radius $cT$ and polynomial bound $CT^{-m_0}$ from §2 of inner-gap.md. On the negative side it is the analytic zero-wall extension through $\partial A$, with the second wall absent from the ball. On the positive side it is interior. The proof there uses local finite energy, analytic graph bounds on $\partial A$ and the linear clearance just established. Denote the true local solution by $W$.

Let $V_N$ retain the modes $l<\delta N$ of the regular ball expansion of $U_C$. For $\gamma h\le T\le h$ with $\gamma>0$ fixed, take $D=bT$, $e=\sigma D$ and the center a distance $D$ from $\Psi(s,t)$ toward $y$. Choose $b$ so $(2+\sigma)b<c$ and $\sigma b<a/2$. On the concentric spheres of radii $D-e$ and $D+e$ the respective bounds for $|W-V_N|$ are
\[
       \exp(-(1-o(1))eN/a),\qquad
       \exp((\delta+o(1)) eN/a).
\]
On the inner sphere the distance to $y$ is at most $a-e+O(T^2)$. The omitted band costs $O(N e^{-L})$ by the addition theorem and $\sigma b<a/2$. The modes above $N$ cost at most a polynomial in $N,T^{-1}$ times $(1-e/a+O(T^2))^N$ by squared summability of the data and the radial factors in §1 of inner-gap.md. On the outer sphere the retained modes cost a polynomial times $(1+e/a+O(T^2))^{\delta N}$ and $W$ has polynomial cost. Here $NT^2=o(eN)$ and $\log N+\log(1/T)=o(eN)$ for each fixed $\gamma$. The three-sphere interpolation in (93)–(94) is therefore unchanged. In detail the norm on angular spheres is comparable to the square root of a sum of nonnegative powers $c_l r^{2l}$ with $c_l\ge0$ by the regular radial factors, so the comparison logarithm is convex in $\log r$. At radius $(1+\kappa\sigma)D$ the weight
\[
    \theta_*=\frac{\log((1+\sigma)/(1+\kappa\sigma))}
                   {\log((1+\sigma)/(1-\sigma))}
\]
can be made to satisfy $\theta_*-(1-\theta_*)\delta>0$. Evaluation at radius $D$ costs a fixed constant by summation over the smaller ratio. Thus $|W-V_N|(\Psi(s,t))\le e^{-c_1 N T}$, with $c_1$ independent of fixed $\gamma$.

For clarity the small real patch follows from the following subharmonic argument of §4 there. For $|s|\le\gamma h$ take the logarithm of $|V_N(\Psi(s,hz))|$ divided by $L$. This is bounded above by a constant on $|z|\le1$ by the complex angular estimate in (95). Indeed the complex radial displacement and complex rotation angles are $O(h)$, and each degree-$l$ evaluation costs $C\sqrt{2l+1}\exp(C l h)$ by two rotations and the addition theorem. On the real diameter the bound is $o(1)$ by the smaller radial displacement $O(h^2)$ and $\log N=o(L)$. On $[-1,-\gamma]$ the bound is $-c_1|z|$ by the zero condition on the first wall. For small fixed $\lambda_*>0$ use $\gamma=\lambda_*/16$. On the upper semicircle of radius $\lambda_*$ the harmonic majorant from the outer arc of the unit half-disk costs $C\Im z$. Comparing also with the upper half-plane Poisson integral of nonpositive data supported in $[-1/4,-2\lambda_*]$ equal to $-c_1|x|$ on $[-1/8,-3\lambda_*]$ gives the bound
\[
       o(1)+(C-c'\log(1/\lambda_*))\Im z .
\]
The data are tapered within the support with magnitude at most $c_1|x|$, so the correction on the outer arc is at most $C\Im z$. The negative gain follows from $\int_{3\lambda_*}^{1/8} dx/x$. The lower half yields the same with $|\Im z|$. Choosing $\lambda_*$ small, the Poisson estimate on the disk of radius $\lambda_*$ gives a fixed strictly negative upper bound on the concentric half-radius disk. This recovers (96). On the positive real patch the error estimate for $W-V_N$ now gives
\[
       |g(s,t)|\le e^{-c_2L},\qquad
         |s|\le\gamma h,\quad \lambda_*h/4\le t\le\lambda_*h/2 .
\]
Choose a fixed $\zeta$ with $|\zeta|<1/8$ and $G_M(\zeta,1)\ne0$. At $s=\zeta t$ in this patch (LB4) requires a lower bound $c_3 h^\beta$. This is impossible since $\log(1/h)\le\log N=o(L)$. This proves (LB1).

The existence of a first nonzero term used the actual Dirichlet solution, the single-point logarithmic transfer, and analytic continuation on the open exterior face. It did not require that a formal expansion converge. An arbitrarily small leading coefficient on a moving family would prevent reading a uniform exponent or uniform threshold from this proof. No extra incident waves, measurements or extensions through hidden fluid regions are used.

A [separate single-row calculation](pressure-log-row.md) uses (LB4) directly and does not need the argument of §4.
