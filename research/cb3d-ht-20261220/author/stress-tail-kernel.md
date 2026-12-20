# Does one prescribed unit plane and its complete complex far field determine every legal three-dimensional Dirichlet obstacle?

## Author checks of the directed kernel and material substitution

I checked [directed-tail.md](directed-tail.md), §§3, 5 and 6, using the definitions of [directed.md](directed.md) and the physical equations of [tilted-integrated.md](tilted-integrated.md). The checked bytes of directed-tail.md have SHA-256 `88514655abdb4a374afa666a7c8d394ae0f8018b3d36b7f9423e8ab693c449a2`. I obtain the estimate (316) from the stated pressure and diagonal inputs (321)–(323). I found no sign or exponent failure in the specified steps. This is an internal calculation. It assumes (304), keeps both true totals in the definition of $H$ and gives no bound on $H$ by $M$. There is a bookkeeping point about products of errors in §3 below.

### 1. The exact direction and the group

Here the coordinate $z$ increases along $e=x_*/S$ in coordinates translated by $x_*$. In particular the prescribed plane has longitudinal frequency $d\cdot e$, which need not equal $-1$. With $D_z=-i\partial_z$, the partial Fourier multiplier of the **positive** kernel $G$ on the projected band is $i e^{is|z-z'|}/(2s)$. On the two sides $D_z$ on the exponential acts by $s$ for $z>z'$ and $-s$ for $z<z'$. The derivative of this continuous kernel has no delta term. Hence $(s-D_z)/i$ gives zero above and $e^{i(z'-z)s}$ below the source. The sign in $p-Z=G*\beta$ is essential. Commuting the vertical convolution through gives (309) for the smoothed $f=JC_\delta\beta$. The factor $e^{-i\ell s}$ cancels the extra propagation $+\ell$ of $a(z-\ell)$, yielding the plus sign in (311).

All Gevrey assertions can be arranged with a fixed nonnegative normalized order-two Gevrey $\kappa$ supported in $[-1,1]$. This particular regularity is needed for the longitudinal tail. For the extension of $s$ take
\[
  s(\xi)-1=-\chi_{2,3}(\xi/\delta)\,
                  \frac{|\xi|^2}{1+\sqrt{1-|\xi|^2}},
\]
with a fixed real order-two cutoff through radius two, zero beyond three. This gives both a $\delta^2$-sized compact scaled profile and a sum of first derivatives with multiplier profiles of size $O(\delta)$.

For the weights of (317) the relevant length is $\gamma L=R^{.54}$. The ratio bound follows from $\Phi=\exp(\operatorname{arsinh}(h)/4)$ and from the integrable negative tail and $O(h^{-3/4})$ positive tail of $\Phi'$. For $\sqrt{1+h^2}$ the ratio in either direction is at most $1+|h'-h|$, with $h'$ here the value at the second point. The additional power factors of $V_z$ and its reciprocal therefore fit the same estimate. On the window and fixed enlargements,
\[
         V/V_z=4L\sqrt{1+h^2}/\Phi(h)
                    \le C R^{.64+(.06)(5/4)}= C R^{.715}.
\]
The adverse end is $h<0$.

In (309) write $f=-a_z-is(D_y)a$. Integration of the derivative in $\Re\int V\bar f a$ gives $+\tfrac12\int V_z|a|^2$. At fixed geometry $a$ vanishes above the source plus $T$, and has bounded transverse $L^2$ norm below by unitarity. Also $\sup_y V(y,z)\to0$ at the bottom. In the commutator term, for transverse separation $r$ the weight difference has bound
\[
  C\gamma^{-1}r e^{C(r/(\gamma L))^{1/4}}
                           \sqrt{V_z(y,z)V_z(y',z)} .
\]
This follows along the segment from $|\nabla_yV|\le 10V_z/\gamma$ and (317). The kernel of $s-1$ has absolute bound $C\delta^4 e^{-c\sqrt{\delta r}}$. Its weighted first moment costs $O(\delta)$ since $\delta\gamma L=R^{.40}$. Thus the loss is $C\delta/\gamma=C R^{-.04}$, which proves (319).

For $U=V,V_z$ or either reciprocal, apply the same argument with $|\nabla_y U|\le CU/(\gamma L)$ to the derivative of the squared group norm. The growth exponent up to $\ell$ is at most $C T\delta/(\gamma L)=O(R^{-.37})$. The generator is bounded on each fixed weighted space by the same kernel bound. Factoring the derivatives in $s-1$ and using Duhamel gives (320). In particular one must **not** assume $T\delta^2$ small here. It equals $R^{.03}$.

### 2. Scaled kernels and the longitudinal error

For $|t|\le5T$ the symbol $e^{it(s-1)}-1$ is compactly supported after subtracting the identity. In scaled variables its derivatives of order $j$ are bounded by $C^{j+1}(j!)^2(1+T\delta^2)^j$. This follows by the chain rule from the uniformly Gevrey profile of $(s-1)/\delta^2$, with the exponential derivative on the real axis costing at most $(5T\delta^2)^k$ in order $k$. In the Taylor coefficient proof, each ordered composition of $j$ has product of factorials at most $j!$, and there are at most $2^j$ such compositions. Multiplying by $C_\delta$ when appropriate keeps the same type of bound. Its inverse kernel has transverse scale $(1+T\delta^2)/\delta=O(R^{.17})$ and bound
\[
                   C\delta^2 e^{-c\sqrt{r/R^{.17}}}.
\]
Its absolute integral can cost a polynomial in $R$. The uniform group bound used in the main pairing comes from the preceding commutator.

The Fourier multiplier of $J$ is $\widehat\kappa(T(\zeta+1))$. If $K$ is the cutoff in §5, the absolute kernel bound for $(1-K)J$ including the first derivative follows by estimating
\[
 \int_{|\zeta+1|\ge\delta^2/16}
             (1+|\zeta|)e^{-c\sqrt{T|\zeta+1|}}\,d\zeta
       \le C R^C e^{-c'\sqrt{T\delta^2}}.
\]
For $|z|>2T$ use $-K*J$ in kernel notation and move the derivative to $J$, whose derivative has bounded $L^1$ norm. This gives the other bound $C R^C e^{-c\sqrt{\delta^2|z|}}$. The geometric mean still pays $e^{-c R^{.015}}$ and has a vertical tail on scale $\delta^{-2}=R^{.28}$. The factor $e^{C(|z|/R^2)^{.15}}$ is absorbed and the integrated tail costs only a polynomial times the retained exponential. On $|z|\le2T$ the first bound suffices. The transverse kernels of $a$ have the analogous integrable bounds, and $a_0$ uses the transverse identity. The test is on a fixed enlargement of diameter $O(D_0)$, so its observation volume costs only a polynomial. Thus the discarded terms are bounded by $\mathfrak e H$ using the actual field envelope, with no bound on the housing volume.

### 3. Window tails and error products

There is a distinction between the two parts of $\mathfrak e$. In general an error of size $R^C S^{-1}H^2$ need not be $O(\mathfrak e^2H^2)$ with the definition in §2 of directed-tail. For example $S=\exp(C R^{.01}\log R)$ is consistent with the scale lower bound and would give different exponential orders. The actual window tails needed before pairing against $O(R^C H)$ have the **pure stretched exponential** estimate. This avoids that issue.

Indeed, off the upper cone and at $d\gtrsim D_0$, the factor $\sqrt V$ has loss exponent at least $c(d/L)^{1/4}$, starting at $cR^{.015}$ and dominating $C(d/R^2)^{.15}$ uniformly. On the upper cone the ratio in the room iteration is at most $C R^{.57}d^{-.84}=O(R^{-.018})$ at the smallest scale and decreases thereafter. The number of iterations is of order $d^{.16}$, which also absorbs the envelope and all fixed polynomial losses. At $d\lesssim D_0$ the positive $h$ tail is covered by the weight and the negative tail implies the upper cone and $d\gtrsim D_0$. These estimates prove (318) for those tails with $C R^C e^{-cR^{.015}}H$ and without a displacement error, also for fixed smaller windows.

In the split of the convolution from a window with both constants halved to the complement of the full window, the necessary displacement is at least
\[
             c\min(D_0,\gamma L R^{.06})=c R^{.60}.
\]
This uses $|\nabla h|\le C/(\gamma L)$. A translation by $O(T)$ cannot close that gap. Even a transverse kernel at the larger scale $R^{.17}$ then pays $e^{-cR^{.215}}$. For the source outside the smaller window use the strengthened (318) with the growth envelope and (317) on the convolution. For the chart field $v$ the displacement of $\Theta$ from identity is $O(D_0^2/S)=o(1)$ and one uses a further fixed shrinkage of the window before estimating the absolute tail. This preserves the stretched exponential there. Thus these tail products can legitimately be put in $\mathfrak e^2H^2$ by reducing the exponential constant. In contrast, chart errors with a single $S^{-1}$ in the main window are paired against $M$ or $A_1$ and handled by Young's inequality.

### 4. Checking (324) as an identity and an estimate

Write $U=p-Z$ in this paragraph only. With the Fourier convention of the draft,
\[
 \widehat a=\frac1i\,\widehat J\,\chi(\xi/\delta)\,(s-\zeta)\widehat U,\qquad
 \widehat a_0=\frac1i\,\widehat J\,(1-\zeta)\widehat U,
\]
where $\widehat J$ denotes the scalar multiplier of $J$. Abbreviating $\chi(\xi/\delta)$ by $\chi$, the exact splitting is
\[
 \begin{split}
 K(a-a_0)={}&
     \operatorname{Op}\!\left(K\,\frac{s-1}{s-\zeta}\right)a\\
 &-\operatorname{Op}\!\left(
        \frac{K(1-\chi)(1-\zeta)}{i(|\xi|^2+\zeta^2-1)}
                   \right)J\beta .
 \end{split}
\]
Indeed $-(\Delta+1)U=\beta$. On the support of $K$, $s-\zeta$ is bounded away from zero. The first symbol has compact rescaled support and norm $O(\delta^2)$ with uniform Gevrey estimates at the frequency scales $\delta,\delta^2$. Weighted Young with $V_z$ and the bound $V/V_z\le C R^{.715}$ on the observation window give $C R^{.3575}\delta^2 A_1$.

For the second term write $u=\zeta+1$. On the numerator support $|\xi|\ge\delta$, $|u|\le\delta^2/8$, hence
\[
          |\xi|^2+\zeta^2-1=|\xi|^2-2u+u^2
                                \ge\tfrac34|\xi|^2 .
\]
In particular no distribution on the characteristic sphere survives this multiplier. On transverse dyadic scales $\lambda\gtrsim\delta$ divide by $\lambda^2$ and rescale $\xi=\lambda\eta$, $u=\delta^2 v$. The coefficients of the denominator are bounded and it has a positive lower bound on the relevant compact rescaled set, hence has a holomorphic reciprocal on a fixed neighborhood there. The derivatives of $1-\chi$ are harmless since its transition is met only by $\lambda\asymp\delta$. The weighted convolution cost is $C\lambda^{-2}$ by the Gevrey bounds and (317), as the larger kernel length is $O(R^{.28})$. Inserting the enlarged band in (322) therefore costs
\[
 C\delta^{-2}T^{-1/2}M+\mathfrak e H
                  \quad(\lambda\le C),\qquad
 CM\sum_{\lambda\ge1\ {\rm dyadic}}\lambda^{-2}(1+\lambda)
                  \quad(\lambda\ge1).
\]
The second sum converges. The weighted $L^2$ limit is also a local distributional limit since $V$ is strictly positive on compact sets. Independently the multiplier sums converge on compact-frequency tests and in tempered distributions by the smooth dyadic partition and the polynomial symbol bounds at infinity. This identifies both limits without using an unweighted $L^2$ bound for the original physical field. These calculations give (324).

### 5. Pairing scales and physical sampling

The $V_z$ bound on $b$ uses the group and a vertical translation of length $\ell$ with bounded weight ratio. On a fixed enlarged window it gives $\|b\|_V\le C R^{.3575}A_1$. Transpose the group on the localized $V f_0$ using the Hermitian adjoint, or on $V\bar f_0$ with the reflected symbol bilinearly. Both estimates are the same and the scalar on $a$ is $e^{-i\ell}$. The horizontal gradient of the window contributes $O(R^{-.60})$, smaller than the weight derivative $O(R^{-.54})$. The costs after pairing are as follows, listing powers of $R$.
\[
\begin{array}{c|r|c}
 \text{term}&\text{power}&\text{factor}\\ \hline
 f-f_0\text{ on the window}&.3575-.155-.25=-.0475&M A_1\\
 \text{group to scalar}&.31-.14-.5-.155+.3575=-.1275&M A_1\\
 \text{first term of (324)}&.3575-.28-.155=-.0775&M A_1\\
 \text{second term of (324), low scales}&.28-.31=-.03&M^2\\
 \text{second term of (324), high scales}&-.155&M^2
\end{array}
\]
Thus $T\delta^2$ growing is compatible with the argument. The smallest margin in this table is $.03$.

The remaining vertical convolution on $p-Z$ has kernel
\[
      (J'-iJ)(t)=e^{-it}
               \big[T^{-2}\kappa'(t/T)-2iT^{-1}\kappa(t/T)\big]
\]
where $J$ now denotes its kernel. It has bounded $L^1$ norm and support $|t|\le T$. This transfers the derivative before the pointwise sampling. The plane costs at most $C T^{-1/2}D_0^{3/2}M\le CR^2 M$ by its actual modulus one.

If $f_0(y,z)\ne0$, then $z\le t_b(y)+T$ because $J$ samples a point of the single chart interval. For every $|t|\le T$,
\[
     z-\ell-t\le t_b(y)-3T,\qquad
     |Y'|\le 2D_0+7T<3D_0,\qquad Y'=(y,z-\ell-t).
\]
The physical radius $S+z-\ell-t$ is positive and strictly below the upper radius on $\omega(y)$. Thus the **chart** sample $Z(\Theta(Y'))$ vanishes. The uncorrected Cartesian sample need not vanish. The segment maps $I+\theta(\Theta-I)$ are injective on the ball by the $O(D_0/S)$ Lipschitz bound of the perturbation and have uniformly bounded inverse Jacobians. Hence
\[
 \|Z-Z\circ\Theta\|_{L^2(B_{3D_0})}
       \le C(D_0^2/S)\|\nabla Z\|_{L^2(B_{5D_0})}
       \le C(D_0^{7/2}/S)H .
\]
The first inequality uses $H^1$ approximation of the extended function. The second follows by the exterior cutoff test, the true zero trace and $D_0\ll R^2$. Integrate in the translation variable against the absolute kernel and pair against the $L^2(V)$ receiver, using $V\le1$. This costs $\mathfrak e HM$.

After absorbing the displayed negative powers in (323), Young's inequality yields $M^2+A_1^2\le C R^4+C\mathfrak e^2H^2$. The bound on $S$ used to convert $\mathfrak e$ follows from $N\le CS^3$ of [directed.md](directed.md) §2, the bound $C(1+N)$ on both physical totals in D §10 and D(42). In particular all fixed powers of $R$ multiplying $S^{-1}$ are absorbed in $S^{-1/2}$. This recovers (316) at its stated scope. The estimate does not put the maximizer of $H$ in the observation window or in the common exterior, and (304) remains an extra directional assumption.
