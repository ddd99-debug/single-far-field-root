# The graph and its actual Taylor cost at every point of the seam

## 1. Geometry and estimates for sources to one side

All distances in (RG1)–(RG9) are in the physical model. The comparison in this part is different from (AR3a). Use angular frequency **zero** for the real comparison, not frequency one. Set
$$
   (\partial_x^2+\partial_t^2+1+1/(4\rho^2))T=0,
       \qquad T(0,t)=\sqrt b\, t^2/2,\qquad T_x(0,t)=0 .           \tag{RG10}
$$
It is real analytic, even under $M$, with leading term $\sqrt b\,au$, cubic term zero. The sheet $a=h_0(u)$ of its zeros tangent to $a=0$ is analytic with $h_0=O(u^3)$, by the simple factor after dividing $T(uv,u)$ by $u^2$. The true physical comparison for the real field is $T/\sqrt\rho$. In a collar of this sheet choose the auxiliary boundary
$$
          h_-(u)=h_0(u)-\sigma u^2\chi(u),                        \tag{RG11}
$$
where $\sigma>0$ is small, and $\chi$ is a smooth cutoff between zero and one, identically one on a smaller strip and zero outside a compact substrip. All charts have a fixed margin within the tubular neighborhood; observation points are disjoint from the working collar. The real auxiliary domain is $a>h_-(u)$ there. Choose $K$ in (RG2) large enough that throughout the smaller strip $h_-(u)>-(K/4)u^2$ for $u\ne0$, and choose $r$ so small that the entire source region is on the excluded side. We may shrink the fixed strip and use the wider observation region $a\ge -(K/2)u^2$ near the seam in estimates.

For an integration point $Y$ in (RG2) put $s=d(Y)$. Its distance from this observation region near the seam is at least $c s^2$. Indeed $a+(K/2)u^2$ there is nonnegative and at $Y$ is at most $-(K/2)s^2$, and its spatial gradient is bounded. Each point $P$ of the seam has distance at least $s$ from $Y$. Differentiated kernels of $\mathcal P$ of each fixed order are bounded on this whole part of the closed half tube by a fixed polynomial in $1/s$. Thus $\mathcal P$ maps bounded subsets of $\mathcal H$ into bounded sets of all fixed smooth orders there. Weak convergence gives smooth convergence in each of these orders on smaller compact portions, by pointwise weak convergence and the next derivative bounds. This includes the seam by dominated convergence. The same properties hold in separated chart regions and for the trace on (RG11).

Define
$$
                   M_j=[j!\log^{\lambda j}(e+j)]^{1/2},
                         \qquad M_0=1.
$$
For every fixed derivative order $k$ the Taylor coefficients of a derivative of $\mathcal P X$ through degree $j$ at any $P$ have the bound $C_k^{j+1} M_j\|X\|_{\mathcal H}$ at degree $j$. The corresponding Taylor remainders after degrees $<j$ are bounded by
$$
             C_k^{j+1} M_j |Z-P|^j\|X\|_{\mathcal H}              \tag{RG12}
$$
throughout the indicated smaller observation tube. This applies to physical or conjugated kernels and to fixed local analytic coordinates. For each source point the kernel with those derivatives extends in the observation variable about $P$ to a complex ball of radius $c s$ with bound $C s^{-B_k}$. Use the real free kernel and the analytic correction described after (RG8), choosing the square root near its positive value. Cauchy estimates give both assertions before integration with majorant $C^{j+1}s^{-B_k-j}$ for the coefficients and for the remainder divided by the $j$th power of distance. In the remainder argument for distances $\ge c s/2$ use the fixed polynomial bound at the observation point as well as the individual Taylor terms, increasing $B_k$ if needed. For integration the fixed negative powers are absorbed by half the weight. For $v=1/s$,
$$
       \sup_{v\ge1} v^j\exp[-v^2/(2\log^\lambda(e+v))]
                           \le C^{j+1}M_j .
$$
Indeed up to $v=j^2$ bound the logarithm by a constant times $\log(e+j)$ and optimize an ordinary Gaussian, using $j!\ge(j/e)^j$. Above $j^2$ the exponential dominates $v^j$ uniformly for large $j$. Finitely many small $j$ are harmless. Cauchy–Schwarz now proves (RG12). The same bound on each smaller chart holds for real analytic solutions on a fixed neighborhood with a uniform bound there, by interior real analyticity and the analytic coordinate changes.

## 2. Division at the seam and conversion to tangent graph coordinates

Let $B$ be as in (RG8), sufficiently small, and in a smaller tube put
$$
                 Y=T+B+\mathcal P\mathfrak T B .                 \tag{RG13}
$$
The observation side in §1 is sufficient to define this expression even slightly behind the auxiliary boundary. By (RG9), $Y$ has all the comparison derivatives through degree four along the seam. In particular one can define the desired root as $a=u^2 z(u,\theta)$, by dividing
$$
             D(u,\theta,z)=u^{-3}Y(u^2 z,u,\theta).               \tag{RG14}
$$
Here $z$ is a graph parameter, not the longitudinal spatial coordinate. For bounded $|z|<K/2$, division is smooth by Taylor's formula in $u$ at fixed $z,\theta$ with integral remainder using the third derivative. The entire path in this formula lies in the observation set of §1: its first two coordinates are $(\tau^2 u^2 z,\tau u)$. Varying the first by just a factor $\tau$ would not have this property. One has $D(0,\theta,z)=\sqrt b\,z$, since $T$ has zero cubic term. On a smaller strip the implicit function theorem gives a unique smooth solution close to $h_0(u)/u^2$, with
$$
                 h(u,\theta)=u^2 z(u,\theta)
                      =h_0(u)+O(\|B\|u^4).                       \tag{RG15}
$$
The order follows by the fourth-order matching and the integral formula. The solution depends smoothly into every fixed smooth norm on the analytic input equipped with the larger-tube $L^2$ bound, by (RG8), the uniform kernel bounds and implicit differentiation. In particular $h>h_-$ off $u=0$ when $\chi=1$, for sufficiently small inputs. At $u=0$ the two walls have the same first jet. By (RG9) all the mirror-odd derivatives of $Y$ are zero on the circle.

Here are details that the graph satisfies the full **two-variable** pointwise remainder bounds at every seam point, in its physical tangent coordinates. In (RG14) use the integral of the third derivative in the argument of $Y(\cdot^2 z,\cdot,\theta)$ at $\tau u$ times $(1-\tau)^2/2$. The estimates (RG12) give for $D$ the same coefficient and remainder bounds at $(0,\theta_0,0)$ as functions of $(u,\theta-\theta_0,z)$. Indeed expand the fixed finitely many derivatives of $Y$ at $(0,0,\theta_0)$, multiply by the polynomial factors of the chain rule and substitute $(\tau^2u^2 z,\tau u,\theta-\theta_0)$. Terms discarded after degree $j-1$ are bounded by $C^{j+1} M_j$ times the $j$th power of the input length on a small box. There are at most exponentially many coefficients and the substitution is polynomial of bounded degree with no constant term. Integrate this bound on $0\le\tau\le1$.

To check the implicit estimate and the subsequent analytic chart change at once, add equations giving the two physical tangent coordinates $\xi$ by orthogonal projection of the point $(u^2z,u,\theta)$ relative to the seam point onto its physical tangent plane. Include the equation for its normal height. They are analytic, and together with $D=0$ their Jacobian in the unknowns $(u,\theta-\theta_0,z,\text{height})$ is invertible at zero. Indeed the projections of the two chart tangent vectors there are independent, and $D_z=\sqrt b$. The bounds just obtained apply to all these equations uniformly in $\theta_0$.

We detail a finite polynomial argument for implicit estimates with these bounds. Let $Q_j=\sqrt{j\log^\lambda(e+j)}$. Truncate each equation in all coordinates through degree $j-1$ for $j\ge3$. Its homogeneous terms of degree $2\le i<j$ have coefficient sum bounded by $C^{i+1} M_i\le C_1^{i+1} Q_j^{i-2}$: use $M_i\le Q_i^i$ and absorb the extra $Q_i^2$ into the exponential constant. Thus on complex balls of radius $c/Q_j$ the nonlinear derivative is small compared to the fixed Jacobian inverse for sufficiently small $c$. By contraction the polynomial system has a unique small holomorphic solution on $|\xi|\le c'/Q_j$, with bound $C/Q_j$, and identical Taylor coefficients to the actual smooth solution through degree $j-1$. On a smaller real ball the actual solution has size $O(|\xi|)$ and lies in the contraction region. The residual of the polynomial equations there is at most $C_2^{j+1}M_j|\xi|^j$, hence so is the difference of solutions up to a fixed factor. Cauchy estimation of the holomorphic solution supplies the same bound for its Taylor remainder since $Q_j^j\le e^{j/2}M_j$. Outside the smaller ball but in the fixed real chart, use the bound for the actual solution and the Cauchy bounds for every retained Taylor coefficient at this same truncation, absorbing the fixed radius ratios to the power $j$. Orders one and two follow by smoothness. In particular if the graph in these physical tangent coordinates is $\mathcal G$, then
$$
       |\mathcal G(\xi)-T_{j-1}\mathcal G(\xi)|
                   \le C^{j+1} M_j|\xi|^j,\qquad j\ge1.           \tag{RG16}
$$
All constants and the chart size may be taken uniform along this one circle. Orthogonal reflection gives the result on the second wall as well.
