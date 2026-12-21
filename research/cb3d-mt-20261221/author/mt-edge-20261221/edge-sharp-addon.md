# A physical application with a non-band-limited flat addition

Here we check an explicit case of the free term (AR24) in **airy-glue.md**. All-order agreement with the comparison is essential in this obstruction. It does not contradict the existence of any of the finite-order examples.

## 1. Data and choice of profiles

Keep the circular seam, chart and target $\mathcal T$ of (AR3a),(AR4) of **airy-collar.md** with the physical fixed incident plane. Parametrize a raw wall on the sphere as in **edge-sharp-smooth.md**, (S2), with $u=c_*\ell$, $c_*>0$, $\ell=\alpha_x$. Its profile is the wall value of (AR13) from **airy-return.md**. Assume smooth input, bounded coefficients and the finite real profile vector $\Phi$ supported off zero. Choose it so that
$$
                \operatorname{span}\{\Phi(t):t>0\}
                              =\mathbb R^{\dim\Phi}.              \tag{T1}
$$
This choice is compatible with the finite set of profile conditions in **airy-collar**, §3. Having made any choice meeting those conditions, take disjoint compact subintervals with nonempty interior in the positive half-line past the supports used, one per profile. On each such interval choose a nonzero real smooth function compactly supported in the interior and annihilated by all the finitely many linear moment functionals there. This is possible by finite codimension. Add it to the corresponding profile. The original moment matrix is unchanged, and (T1) follows by evaluation in the added intervals. All supports are in a new fixed compact set off zero, so any lower high-frequency threshold chosen for fitting them in the collar can be increased as needed in the initial construction. This argument does not require a moment dual system supported on the positive half-line alone.

On the actual material use the output embedding
$$
       S p_H(\alpha)+\varepsilon\,
                  e^{-(\log|\ell|)^2} e^{\alpha_y+2\alpha_z} e_x,
                    \qquad \varepsilon>0                         \tag{T2}
$$
with the added term zero at $\ell=0$. Here $S$ is (S3) of **edge-sharp-smooth**, with any fixed $\mu>0$ including $1/2$. Assume the ordinary meridian/longitude convention $\alpha_y=\sqrt{1-\ell^2}\sin\theta$, $\alpha_z=\sqrt{1-\ell^2}\cos\theta$ in the circular collar. All uses of the extra term concern the actual embedding, not an independent wave.

**Result.** Under the physical hypotheses of **edge-sharp-log.md**, §1 concerning the seam, the two walls and the comparison, the embedding (T2) cannot have both all field jets equal to $\mathcal T$ along the whole seam and actual matching. No remote discrepancy on an auxiliary cap is used. More generally one can replace the vector $e^{\alpha_y+2\alpha_z}e_x$ by a smooth real vector function analytic in a neighborhood of the sphere equator, provided its scalar first normal graph projection at zero has some nonzero Fourier coefficient of nonzero index. The addition must have the stated scalar logarithmic factor. An arbitrary all-mode flat term is not covered.

## 2. Estimating the profile part from the exposed side

Assume both the all-order hypothesis and matching. Write $G(U,\theta)$ for the true final graph and $H$ for the raw one. In the chart let $A(X)$ denote the graph coordinate. Put
$$
  L(r)=e^{-(\log r)^2},\qquad
  b(U,\theta)=
     D A(X(0,U,\theta))\big[e^{\alpha_y+2\alpha_z} e_x\big],
        \quad \ell=U/c_* .
$$
For $U>0$ let $g_1(U,\theta)=\varepsilon L(U/c_*)b(U,\theta)$. This term is holomorphic in a punctured positive sector of any aperture less than $\pi$, uniformly bounded there for small radii, by analytic coordinates and the branch of $\log U$ real on the positive ray. The same holds for $G$ by **edge-sharp-smooth**, §2. Thus every Fourier coefficient of $G-g_1$ is holomorphic there with common bounds. We apply that argument in the positive collar only. The normal directions and nonzero slope required there follow from (AR4) and the second-order jet of the stipulated true field.

Let $M(r)=\sup_{0<u\le r,\theta}|H(u,\theta)|$ and $R=(1+\eta)r$ for $\eta=1/100$. For $U$ in $[c_3r,(1+\eta/3)r]$, with any fixed $c_3>0$, one has
$$
       |G(U,\theta)-g_1(U,\theta)-H(U,\theta)|
        \le C r^{-D}\big(M(R)^{3/2}+L(r)^{3/2}\big) .           \tag{T3}
$$
Indeed the difference $S p_H-p_H$ and its fixed derivatives are $O(e^{-c_j r^{-\mu}})$ there by the rotating-frame first moment proof for (S3), since the raw embedding is smooth. A fixed adjustment of the interval by a sufficiently small multiple of $r$ makes no difference. In coordinates the extra displacement in (T2) has size $O(r^{-D_1}L(r))$ with analogous first derivative estimate. Its effect on the angle and $U$ under regraphing has this same order by the uniformly bounded inverse. In the $A$ coordinate the linear term evaluated at $X(0,U,\theta)$ gives $g_1$. The quadratic error, coordinate shift within that term and base change from $H$ to zero cost at most a fixed power of $r^{-1}$ times $L(r)^2+M(R)L(r)$ plus the negligible kernel error. The shift in $H$ itself costs at most $C r^{-D_2}L(r)M(R)^{1/2}$ by the uniform second derivative bound and the difference quotient of step $M(R)^{1/2}$ on the slightly enlarged interval. Flatness allows this step to lie in $0<u<R$. Use $M^{1/2}L\le M^{3/2}+L^{3/2}$. This proves (T3).

Apply the finite-increase argument of **edge-sharp-smooth**, §4, to $G-g_1$ in place of $G$, and use
$$
              D_r=C r^{-D}(M(R)^{3/2}+L(r)^{3/2}).
$$
Here (S5) and (S7) are simpler: the approximant in (T3) has $n$-th coefficient exactly $a(t/n)B_n\cdot\Phi(t)$ at $t=nU$, where $a=U/P(U)$ extends with nonzero value at zero. The same slit-disk estimate (S6) and the finite samples at each jump yield
$$
         b_{j,n}\le C D_r^{\kappa^j}, \qquad \tau_j\le n r,
              \quad \tau_1/r\le n\le A_*/r .                     \tag{T4}
$$
The quantities are those of §4 there, with $A_*$ larger than the positive supports and $\tau_J$ the last of the $J$ jumps. The number $\kappa<1$ can be chosen so that $(3/2)\kappa^J>1.4$. Summing at $U=r$ as there gives
$$
 \sup_\theta |H(r,\theta)|\le C r^{-D'}(M(R)^{1.4}+L(r)^{1.4}).
$$
By the usual flatness of $M$ and the definition of $L$, absorb the polynomial losses into an exponent reduction before taking the supremum up to $r$. Hence
$$
                    M(r)\le M((1+\eta)r)^{1.3}+L(r)^{1.3} .
$$
For $r_j=r_*(1+\eta)^{-j}$ put $t_j=\log(1/r_j)$ and $m_j=-\log M(r_j)$, allowing infinity. Then $m_j\ge1.3\min(m_{j-1},t_j^2)-\log 2$. Start with $r_*$ sufficiently small for $m_j,t_j^2$ to be large. There must be a step with $m_{j-1}\ge t_j^2$, since otherwise $m_j$ would grow at least geometrically while $t_j^2$ grows only quadratically. From that step on $m_j\ge1.25t_j^2\ge t_{j+1}^2$, by the bounded increment of $t_j$. Monotonicity gives $M(r)\le L(r)^{1.2}$ for sufficiently small $r$.

## 3. The two-sided estimate and the fixed coefficient

In (T4) take $r=A_*/n$. The last projection is the whole vector by (T1). We obtain
$$
               |B_n|\le C e^{-1.3(\log n)^2}
$$
for sufficiently large $n$, and the corresponding bound for negative indices by reality. The constant shift in the logarithm costs only a polynomial. Since only $|n|\asymp|U|^{-1}$ can occur on **either** side in the finite dictionary, each derivative of the raw $H$ is bounded by $C_j |U|^{-D_j} L(|U|)^{1.3}$ on both sides, with polynomial losses depending on the derivative.

Consequently on both sides, including in every fixed derivative with corresponding polynomial losses, regraphing gives
$$
          G(U,\theta)=
             \varepsilon L(|U|/c_*) b(U,\theta)
                          + O\big(|U|^{-D} L(|U|)^{1.2}\big).
$$
To see the derivative assertion, express the output in the three analytic chart coordinates before inversion. The base change has all fixed derivatives bounded by a polynomial in $|U|^{-1}$ times $L(|U|)$, so the inverse change satisfies the same estimates by differentiation of the inverse identity. Its argument has modulus comparable to $|U|$. Composition with the shift in the linear addition costs a product of two such factors by the integral difference formula. The raw $H$ term has the indicated stronger rate, the smoothing error is faster than every fixed power of $L$, and the remaining errors are at least quadratic in the changes. This gives (L1) for the actual graph.

In (AR4), $D A(e_x)=-1/(\sqrt2 b_\Gamma)$ at the seam, with $b_\Gamma$ the circle radius. The first Fourier coefficient of $e^{\sin\theta+2\cos\theta}$ is nonzero: after rotation the integral against $\cos\theta$ of $e^{\sqrt5\cos\theta}$ is strictly positive by pairing opposite points. Thus $G_1(U)$ has modulus at least $c L(U/c_*)$ for small positive $U$. The fixed rescaling changes $L(U)$ only by a constant and a fixed real power of $U$. This contradicts (L2) in **edge-sharp-log**, proving the result. The same comparison works at any fixed nonzero frequency in the projection of the more general added vector.
