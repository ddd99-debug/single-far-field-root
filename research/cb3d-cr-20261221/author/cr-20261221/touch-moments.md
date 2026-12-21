# An isolated contact suffices, with a uniform price for high finite contact

## TM1. Statement

Use PJ1 including (PJ.1) and its fixed angular and scaled chart assumptions. In (PJ.2) drop the requirement that the two walls agree on an interval. Suppose just that $\phi_r\ge0$ on the fixed interval and that it vanishes at 1. Keep the stated bounds for $k_r$. The factor $\phi_r$ can be nonzero on both sides arbitrarily near 1.

**Theorem TM.** In a match there are fixed $d>0$ and $C$ such that, for every sufficiently small selected $r$ and every positive integer $n$ with $\phi_r$ vanishing through order $2n-1$ at 1,
$$
          \int_{-d}^{d}
               \frac{\phi_r(1+x)}{|x|^{2n}}\,dx
                         \le C d^{\,1-2n}.                       \tag{TM.1}
$$
In particular for $0<q<1$ its mass on $|x|\le qd$ is at most $C d q^{2n}$. A flat contact at each selected radius forces coincidence on a fixed relative interval about that contact for all sufficiently small radii. Thus even isolated flat contacts from this side without coincident arcs preclude every completion. The same exclusion holds for finite orders tending to infinity whenever the mass violates this price for every choice of $d,C$.

## TM2. A half disk

Apply PJ2–PJ4. Their estimates use only containment of the reference on the fluid side near $s=1$. The physical $U^+$ and the actual root at the other sheet have all the indicated estimates. Define $U^-$ by (PJ.8)–(PJ.9). We do not identify the two root curves or assume that the minus second component vanishes at its own first-component root.

Use the scaled fields with the common gauge of PJ3. On an angular disk about $\lambda=\theta_*$ set $m(\lambda)=c_2(\lambda)/c_1(\lambda)$. Denote the leading polynomials by $L_i$, a common fixed nonzero constant times $c_i(\alpha^2-\beta^2)$. Uniformly,
$$
 U_i^\pm=L_i+O(r^2),\qquad P_i^\pm=\partial_\beta L_i+O(r^2)
                                                               \tag{TM.2}
$$
on smaller products including the real interface. For the plus branch this follows from PJ4. For the minus branch subtract these polynomials in (PJ.9). They vanish on the diagonal, the initial error is $O(r^2)$ for $P$, and the added source is $O(r^2)$ by the size of $B,C$. Iteration and unscaled recovery of $U$ prove (TM.2). At $\beta$ near $-1$ these estimates hold also for fixed $\beta$ derivatives by Cauchy. There is a common half disk below $\alpha=1$ where the minus first component has a unique simple root $\beta_-(\alpha,\lambda)$ near $-\alpha$. Define
$$
       F(x)=-U_2^-(1+x,\beta_-(1+x,\theta_*),\theta_*) .
$$
This function is holomorphic for $\Im x<0$, $|x|<d_0$ and smooth up to the open diameter, by the differentiated integral equations in PJ5 (differentiate the free endpoint and the lower limit, using the smooth closed-side data of PJ4). It has modulus at most $C r^2$ there by (TM.2) since $L_2=m L_1$. The constants $d_0,C$ are independent of $r$.

For real $x$ the difference satisfies the sharpened version of (PJ.10),
$$
 D_i(1+x,\beta,\theta_*)=t_i(1+x,\theta_*)+
      O\left(r^2 \int_{[0,x]}\phi_r(1+l)\,|dl|\right),           \tag{TM.3}
$$
where the unoriented interval notation includes $x<0$. In the difference of the $P$ equations with zero initial value replace the $U$ difference by the diagonal $t_i$ plus the $\beta$ integral of the $P$ difference. The first forcing is $C t_i$, bounded by $C' r^2\phi_r$ on a smaller angular disk by angular Cauchy and the uniformly bounded factors $b_i$ in PJ5. Their bounds follow from the scaled derivative estimates in PJ3 applied at all fractional heights. Perform this first integration, giving the supremum bound over the subrange up to $1+x$ in (TM.3) without $t_i$. Use the same three-entry iteration with the diagonal data removed in the last two entries and this integrated forcing as first free entry. Its norm is bounded by a fixed multiple of that supremum by the decreasing weight in PJ5. Recover the difference in $U$ from its last integral. This proves (TM.3).

## TM3. Sign and moments

On the plus branch put $M=U^+_2/U^+_1$ near its simple other root, with the removable value. Uniformly near this root $M=m+O(r^2)$ and $\partial_\beta M=O(r^2)$ on smaller disks, by (TM.2), simple division and Cauchy. Both the minus and plus roots lie within $O(r^2)$ of $-\alpha$. At the minus root on the real diameter we have
$$
                   F=D_2-M D_1 .                                 \tag{TM.4}
$$
We compare the two ratios at $\alpha=s=1+x$. The upper branch ratio $M$ at the minus root is given by the plus sign in (PJ.7), with $z=-r e^{i\pi/4}s+O(r^3)$, to error $o(r^2)$ uniformly. Indeed the ratio at the plus root uses the actual common root and the difference between the two evaluations is $O(r^4)$. On the real reference the diagonal ratio $b_2/b_1$ is given with the opposite sign, regardless of whether $t$ vanishes there. To see this, along the whole segment between the two real heights $v=O(r^2)$ use (PJ.4) for the scaled $v$ derivative. At $v=0$ the derivative of $zw$ is zero since $zw=r^2(s^2+v^2)$, and the contribution of the mixed quartic relative to the leading derivative is $-r^2s^2(L_0c_i)/12$ in the coefficient multiplying $-2s$. The pure quartic is proportional to $c_i$. Moving to $v=O(r^2)$ changes these order-$r^2$ contributions by $O(r^4)$ and does not change the leading derivative. Hence the integrated ratio is
$$
       \frac{b_2}{b_1}=m-\frac{r^2 s^2\,\omega'}{12 b^2 c_1^2}
                      +o(r^2),\qquad
              M=m+\frac{r^2 s^2\,\omega'}{12 b^2 c_1^2}
                      +o(r^2),
$$
where all angular quantities are at $\theta_*$. The real $b_1$ is uniformly separated from zero with a fixed sign by the positive factor and leading derivative. Thus with one choice of sign and constants $c,C>0$ independent of $r$,
$$
    \pm\Re F(x)\ge c r^2\phi_r(1+x)
                  -C r^2 \int_{[0,x]}\phi_r(1+l)\,|dl| .         \tag{TM.5}
$$
In particular this step does not require a bound on the ordinary radial derivatives of the ratio of the two heights to their difference.

If $\phi_r$ vanishes through order $2n-1$, (TM.3)–(TM.4) and smoothness imply $F(x)=O_{n,r}(|x|^{2n})$ also from inside the half disk by Taylor's formula and the Cauchy–Riemann equations at the boundary. Integrate $F(x)/x^{2n}$ around the lower half disk of radius $d<d_0$ with a small semicircular indentation at zero and let the indentation shrink. The modulus of the integral on the diameter is at most $\pi C r^2 d^{1-2n}$. In the error of (TM.5), on the right half of the interval,
$$
    \int_0^d x^{-2n}\int_0^x\phi_r(1+l)\,dl\,dx
     \le\frac{d}{2n-1}\int_0^d \phi_r(1+l) l^{-2n}\,dl .
$$
The same estimate holds on the left. Choose $d$ fixed small enough to absorb both errors. This proves (TM.1). Applying it for unbounded $n$ at each flat contact gives coincidence by positivity and continuity. No estimates on the size of derivatives of order $2n$ enter the price.
