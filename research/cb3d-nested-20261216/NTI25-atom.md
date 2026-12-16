# NTI25-2. The atom term and the angular sign reversal on actual tilted sections

Use NTI25-1 and its notation, and now restrict to a **pure** physical experiment. Let $c=d\cdot e>0$ and $0<\ell\le L=\pi/k$. Put $D_\ell(x)=\sin(k\ell x)/x$, including value $k\ell$ at zero. For translations $a,b$ replace $s$ in (1) of NTI25-1 by the actual zero-extended total $U^0$, subtract the corresponding expression with $p$ in both entries, and take the following common transverse finite part. At height $t$, use the disk $|x|<R$ in the plane $\Pi_t$ for the integration variable $x$, and average in $R$ with weight $\psi(R/T)/T$ for any unit-mass smooth function compactly supported in $(1,2)$, sending $T\to\infty$. Denote this form by $J_t(a,b)$. Replace the residuals in the cap correction (2) by $U^0$ and call the result $C_t^U(a,b)$. There is no cap charge for $p$. With common actual outgoing amplitude $a_+=F/(4\pi)$,
\[
 \begin{split}
 J_t(a,b)+C_t^U(a,b)
 ={}&\int_{\mu>0}D_\ell(\mu)e^{ik\omega\cdot(b-a)}
                                  |a_+(\omega)|^2\,d\omega\\
 &-D_\ell(c)e^{ikd\cdot(b-a)}\int_{S^2}|a_+|^2\,d\omega,
 \qquad \mu=e\cdot\omega .                                         \tag{1}
 \end{split}
\]
The finite part in this formula is independent of the indicated smooth averaging function. The unconditioned kernel at $e=d,\ell=L$ thus has **no negative atom**, even before the linear constraint (4) of NTI25-1. At the same spacing $\ell=L$, the diagonal of (1) is strictly positive near $e=d$ and strictly negative when $0<c$ is sufficiently small. These assertions concern the corrected expression or free heights, not arbitrary face pairs without the pressure terms.

## Proof

Use the differential Wronskian argument of NTI25-1 on the finite cap, now subtracting the entire plane-plane Wronskian at each point. The fundamental theorem of calculus is applied on the same disk to the two translated total fields together with their plane subtraction. After integrating in $r\in[0,\ell]$, the limit of the volume source term is exactly $C_t^U$ by compactness of the sources. The scattered-scattered spherical term gives the first integral in (1).

For the crossed term with $\bar p$ in the first slot and the outgoing part in the second, let $A=a+r e,\ B=b+(\ell-r)e$. The leading integrand on the sphere of radius $R$, including area and division by $2i$, is
\[
       \frac{kR}{2}(1+d\cdot\omega)
          e^{ikR(1-d\cdot\omega)}
          e^{ik(\omega\cdot B-d\cdot A)}a_+(\omega).
\]
The remainder with the same phase has amplitude of order zero with smooth symbol bounds, uniformly on these fixed translation ranges. The cap is $\mu>t/R$. On a fixed small angular patch of $d$ strictly inside the limiting hemisphere use a smooth cutoff equal to one near $d$ and the coordinate $v=1-d\cdot\omega$. The circular integral of a smooth symbol is smooth in $v$ up to $0$ by evenness of its local radial Taylor expansion after averaging. Two integrations by parts give the leading value $2\pi i e^{ikd\cdot(B-A)}a_+(d)$. Indeed the endpoint amplitude without $kR/2$ is $4\pi e^{ikd\cdot(B-A)}a_+(d)$ and the lower-end contribution of the exponential integral is $i/(kR)$. The order-zero remainder costs $O(1/R)$ here.

Away from this patch the radial oscillation rate is bounded below. The small drift of the cap rim in the radial average does not introduce a boundary term. In a fixed band of the equator use $\mu'= \mu-t/R$ to make the rim stationary, extending the smooth cutoff by zero off the band. The phase derivative in $R$ is then bounded away from zero uniformly for large $R$ and the next derivatives have symbol bounds. On all the remaining fixed angular pieces there is no moving rim. Integrating twice in $R$ against the smooth averaging weight gives $O(1/T)$ for each of these pieces, including the order-one amplitude. The use of the smooth weight here avoids a pointwise assertion about the unsmoothed plane cross term.

The opposite crossed term is the conjugate with the slots exchanged, so their combined leading value is
$-4\pi\Im a_+(d)e^{ikd\cdot(B-A)}$. The pure optical identity
$4\pi\Im a_+(d)=k\int_{S^2}|a_+|^2$
follows also by applying the same full-sphere current identity at $A=B=0$ with the real wall flux zero. On the full sphere the second pole contributes zero in the crossed term due to the factor $1+d\cdot\omega$. Integration in $r$ now gives the second term of (1). This calculation uses $c>0$ at fixed tilt before taking any limit in $c$.

For $\ell=L$, $D_\ell(1)=0$ and $0<D_\ell(\mu)<\pi$ on the open interval $0<\mu<1$. The actual analytic outgoing amplitude is nonzero on a dense open set. At $e=d$ the first term on the diagonal is strictly positive. At a limiting perpendicular direction $D_\ell(c)\to\pi$, while the first term is strictly less than $\pi$ times the full norm. Continuity of the hemisphere integrals and compactness of the perpendicular circle prove both sign assertions. For an actual nested match there is a nonempty interval of heights strictly above the support of $A$ and below that of $B$ for every such direction. Formula (1) on a near-diagonal ball of translations is directly the $A$ face form there, whereas $B$ needs its cap correction.

The two-label subtraction in NTI25-1 applies to (1) as well. The signed rank-one term does not survive that subtraction. In the mixed problem the crossed terms at the poles and the incoming spherical intensity require the two-branch calculation, not the stated pure optical equality. The compact difference cancellation, on the other hand, does not require that equality.
