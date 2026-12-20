# A direct critical Carleman estimate and the finite-jet price at the exact aperture exponent

**Original problem.** Does a single coefficient-one plane at arbitrary fixed positive frequency and unit direction determine every legal three-dimensional sound-soft material from its complete complex FF4? We work with the two physical comparisons in [spectrum-room.md](spectrum-room.md), §§1,7, and [spectrum-endpoint.md](spectrum-endpoint.md), §1. This is an author calculation. The point is to handle a large ratio of the integrated weight to the decay rate at a fixed radius, avoiding any assumption that constants in finite-order Peano estimates are controlled.

## 1. Quantitative conclusion

Let $\alpha=\max(1,\pi/(2\theta_Q))$ for comparison I of the genuine room eigenfunction with $U_A$, and $\alpha=\pi/\theta_E$ for comparison II of the two true own-exterior fields. Use the same geometric assumptions as in those notes. For the normal graphs of both walls at the single point use one of
\[
\begin{array}{ll}
  \text{power:}&
    |h(Y)-T_{m-1}h(Y)|\le C^{m+1}(m!)^{1/\gamma}|Y|^m,\quad
                                                        \gamma\ge\alpha,\\[2mm]
  \text{critical log:}&
    |h(Y)-T_{m-1}h(Y)|\le C^{m+1}
       [m!(\log(e+m))^m]^{1/\alpha}|Y|^m .
\end{array}                                                               \tag{D1}
\]
The current hypothesis on the true difference is one order $N$. In I take $V=w-U_A$ on $Q$, with $w\in H^1_0(Q;\mathbb C)$ solving Helmholtz there and $\|V\|_{L^2(Q\cap B_r(P))}=O(r^N)$, with arbitrary constant and neighborhood. Put $M=1+\|w\|_{H^1(Q)}$. In II take $V=U_A-U_B$ on the local exposed common sector, with the true own jets equal at $P$ in degrees $<N$, and $M=1$. Define
\[
 \mathcal L_N=\begin{cases}
      N^{1-\alpha/\gamma},& \text{power with }\gamma>\alpha,\\
      \log(e+N),&\text{power with }\gamma=\alpha,\\
      \log\log(e^e+N),&\text{critical log}.
                         \end{cases}
\]
Then on a fixed open interior ball $K_0$ in the corresponding sector one has
\[
                       \|V\|_{L^2(K_0)}\le C M e^{-c\mathcal L_N}.          \tag{D2}
\]
The positive constants and ball are independent of $N$ and of its Peano constant and radius. Dependence on the fixed geometric charts and physical bounds is as in [spectrum-room.md](spectrum-room.md), §8. In particular the power estimate now uses the **exact** exponent $\alpha$ instead of an intermediate $\sigma>\alpha$. For II the same type of bound holds for $\|F_A-F_B\|_\infty$. For I a bound $CM\mathcal L_N^{-b}$ with $b>0$ holds on the templates. For a fixed room the factor $M$ can be removed for large enough $N$. These deductions from (D2) are detailed in §5 below.

This proves the endpoint matching implications without a second strict-power step by taking $N$ to infinity. No computable threshold uniform over degenerating geometries is claimed. In particular each use at a new shape must meet the actual hypotheses with the indicated constants.

## 2. Finite-order input near infinity in Kelvin variables

Write $X$ relative to $P$ and use $Z=X/|X|^2$, $R_*=|Z|$, $v(Z)=R_*^{-1}V(Z/R_*^2)$. By [spectrum-endpoint.md](spectrum-endpoint.md), §3, the equation is $(\Delta+k^2R_*^{-4})v=0$. Each inverted inward defining height is its tangent linear height plus $O(1)$ with gradient error $O(R_*^{-1})$. There is one actual zero-trace face in I and none needed in II. Set
\[
 \begin{array}{c|cc}
       & h_0(t) & T_N\\ \hline
       \text{power} &t^{\gamma-\alpha}&N^{1/\gamma}\\
       \text{critical log}&1/\log t&(N\log(e+N))^{1/\alpha}.
 \end{array}
\]
For large $s$ with $s\le c_* T_N$ one has the uniform shell bound
\[
         \|v\|_{L^2(s<R_*<2s)}
                     \le C M \exp[-c s^\alpha h_0(s)],                    \tag{D3}
\]
and the same for first derivatives on any fixed positive clearance from uncontrolled faces, after a change of constants.

For the power case this is exactly the finite-order proof of [spectrum-room.md](spectrum-room.md), §8.1, in Kelvin variables. That step requires no strict inequality between $\gamma$ and $\alpha$. In the critical log case use $n_j=2^j$ and $r_j=\delta(n_j\log(e+n_j))^{-1/\alpha}$ as in [spectrum-endpoint.md](spectrum-endpoint.md), §2. For clarity, the extra details for finite order are as follows.

* For II the cap difference has zero Taylor limits in orders $<N$. Through degree $\lfloor\epsilon n_j\rfloor$ the telescoping estimate uses just these zeros when $n_j\le c N$. The remaining tail is geometric on a smaller cap ball. Thus the physical real error is $\le C e^{-c n_j}$ down to radii $C/T_N$.
* For I the trace $g=U_A|_\Sigma$ has zero jet through degree $\lfloor N/4\rfloor$ for large $N$ by the trace inequality of §8.1 there. The bounds on the analytic composed caps in that section now give
  \[
                |g|\le C\big(C r (m\log(e+m))^{1/\alpha}\big)^m
  \]
  through that order $m$, with $r=|X|$. Indeed the telescoping Cauchy majorant for the derivative divided by $m!$ is $C^{m+1}(1+\sum_j e^{-c n_j}r_j^{-m})\le C'^{\,m+1}(m\log(e+m))^{m/\alpha}$ by the maximization in §2 of the endpoint proof. The lower Taylor terms cost $O(e^{-c' n_j})$ at their scale when $m\le\epsilon n_j$, and for larger $m$ the bound follows by increasing the constant. One-sided differences at order $3m$ give the same type of estimate for the first two trace derivatives, using only a bounded third derivative and a small enough fixed scale margin, as in that finite-order proof. Therefore the lift and its source obey this bound through $m\le c_1N$. Removing the inner cutoff at each fixed power in the tilted estimate (C3) uses (R2) at order $N$ for $V$ and the lift bound at $2m$, and the source estimate at $m$ bounds the weighted right side as there. Optimize at $m$ a small constant times $r^{-\alpha}/\log(1/r)$, rounded down, for $r\ge C/T_N$. The resulting $L^2$ bound on ball or annulus is $C M e^{-c r^{-\alpha}/\log(1/r)}$.
* The inversion powers in either case cost only polynomial factors, and Caccioppoli with an enlarged shell and the same Dirichlet condition gives the derivative bound. Decrease $c_*$ so only shells covered by the estimates are used.

## 3. A weight with a fixed inner cutoff

Take $R=c_{**} T_N$ with $c_{**}$ small relative to $c_*$. The target scale $L$ will now be **fixed and sufficiently large**, independently of $N$. We may take $R$ arbitrarily larger than $L$ for the large-$N$ assertion. For a small fixed $\lambda>0$ put
\[
       H(\rho)=T_0 h_0(R)+\int_\rho^R h_0(t)\,\frac{dt}{t},
                  \qquad B_R=H(L),\qquad \lambda L\le\rho\le R .            \tag{D4}
\]
Here $T_0\ge1$ is a sufficiently large fixed number. In the power case $h_0$ is nondecreasing. In the log case choose $\lambda L$ large so $T_0/\log(\lambda L)<1$. Thus $H\ge T_0 h_0$, $|\partial^j H|\le C_j h_0/\rho^j$ for $j=1,\ldots,4$, and
\[
  B_R\asymp\mathcal L_N,\qquad
  H(\rho)\le B_R+C_{\lambda,L},\quad
  H(\rho)\ge B_R-C_L\quad(L\le\rho\le2L)
\]
where the upper bound applies on the full interval. Also $\rho^\alpha H(\rho)$ is nondecreasing by differentiation. In contrast to (E7), $H/(\rho h_0)$ need not be bounded. We modify the cutoffs for $\alpha>1$ and the tilt for $\alpha=1$.

### 3.1. Exponents above one

Use the two-dimensional transverse coordinates of [spectrum-endpoint.md](spectrum-endpoint.md), §4.1, with the first axis the bisector in II or the controlled ray in I. Translate before taking the weight by
\[
   Y=Z_\perp-(D_1,0)\quad\text{in II},\qquad
   Y=Z_\perp-(D_1,D_0)\quad\text{in I}.
\]
Choose $D_0$ as in that proof, then $D_1$ sufficiently large. Put $\rho=|Y|$, $\vartheta=\arg(Y_1+iY_2)$ and $\mathcal U=\rho^\alpha\cos(\alpha\vartheta)$ in the sector $|\vartheta|<\pi/(2\alpha)$. Use
\[
                       \phi=a\{\mathcal U H+A\rho^\alpha h_0\}.              \tag{D5}
\]
Again $A$ in this formula is a large scalar and $a$ a small positive scalar. In II this sector after translation stays a fixed positive distance from both uncontrolled faces, since both inward tangent heights increase by $D_1\sin(\theta_E/2)$. In I it stays away from the uncontrolled face since the corresponding height increases by $D_1\sin\theta_Q-D_0\cos\theta_Q$. On the true controlled face the second coordinate of $Y$ is still $-D_0+O(1)$. The outward normal sign follows exactly as in (E9) by $H\ge T_0 h_0$ with $T_0$ large. In the power case the radial gradient multiplier of the correction is now $A\gamma$ instead of $A(\alpha-h_0)$ and the two transverse Hessian multipliers are $A\gamma(\gamma-1),A\gamma$, all strictly positive. Thus the gradient, Hessian trace and derivative bounds in (E8) follow from the calculation for (E9) with $h_0$ in place of $h$. No part of that computation for $\alpha>1$ requires (E7).

The angular cutoff is now **a function of $\mathcal U H$**, zero through 1 and one from 2 onward, extended by zero outside the sector. On its derivative support $\phi\le a(2+A\rho^\alpha h_0(\rho))$ irrespective of how large $B_R$ is. Its derivatives through order two cost at most $C_L(1+B_R)^2(1+\rho)^{C_\alpha}$ by the product rule, since $\rho\ge\lambda L$. This removes the large uncontrolled-face strip cost that a fixed angular transition would produce at fixed inner radius.

### 3.2. Exponent one without a bound on the integrated tilt

This case occurs only in I, with $\theta_Q\ge\pi/2$. As for (E11), take the full radius $\rho=|Z|$, $x$ along the inward normal of the controlled face, $y$ along its ray into the room, $\omega=Z/\rho$, $\mu=y/\rho$. Use the physical cutoff $y>B_0$ to avoid the uncontrolled face, as in §4.2 of the endpoint proof. Replace the bounded angular tilt by
\[
 \begin{split}
       W(\omega)&=K e^{-\mu}+D_0\omega_x-C_0,\\
       \phi&=a\big\{(y+W(\omega))H(\rho)+A\rho h_0(\rho)\big\}.             \tag{D6}
 \end{split}
\]
Constants will be chosen so that $y+W\le0$ in the entire transition strip $B_0\le y\le B_0+1$ and the boundary term is favorable. The positive Hessian effect of $K e^{-\mu}$ is important at small radii relative to $B_R$.

The key computation is for a two-plane containing $e_y$ with complementary unit vector $v\perp e_y$. For $f(\mu)=e^{-\mu}$ one has
\[
  \rho^2\operatorname{tr}_{v^\perp}D^2 f(\mu)
      = f''(\mu)\big(1-\mu^2-\mu^2(\omega\cdot v)^2\big)
                 - f'(\mu)\mu\big(1+3(\omega\cdot v)^2\big) .
\]
Indeed $|\nabla\mu|^2=(1-\mu^2)/\rho^2$, $\Delta\mu=-2\mu/\rho^2$, and $\rho^2 D^2\mu(v,v)=-\mu+3\mu(\omega\cdot v)^2$. The display is bounded below by $e^{-1}[(1-\mu^2)^2+\mu]$ for $0\le\mu\le1$, uniformly positive. Choose $K$ sufficiently large relative to $D_0$. The trace for $W$ therefore has a positive lower bound $cK/\rho^2$ on every such two-plane and, by uniform continuity, on all two-planes containing a unit vector sufficiently close to $e_y$.

Here are the choices and the full sign check. Write $G=H+h_0$ and $h_0'=b h_0/\rho$ where $b=\gamma-1$ for the power case and $b=-h_0$ in the log case. The gradient divided by $a$ is
\[
        H e_y+\big[A(1+b)-(y+W)/\rho\big]h_0\omega
                                                     +H\nabla W .
\]
For $A$ large and then large $\lambda L$, the radial coefficient in brackets is positive of size comparable to $A$. Since $\mu\ge0$ and $\nabla W=O_{K,D_0}(1/\rho)$, the gradient magnitude is comparable to $aG$. The upper derivative estimates in (E8) follow by differentiation. For the Hessian divided by $a$ one has
\[
       A D^2(\rho h_0)+ H D^2W
                   +O(h_0/\rho)+O_{K,D_0,C_0}(h_0/\rho^2) .
\]
The first error is independent of $A,K,D_0,C_0$. The trace of $D^2(\rho h_0)$ on every two-plane is at least $c_\gamma h_0/\rho$ in the power case by radial and tangential eigenvalues $\gamma(\gamma-1)h_0/\rho,\gamma h_0/\rho$, and at least $h_0/(2\rho)$ in the log case as in (E11). Take $A$ large relative to the first error. On the controlled face $\mu$ has normal derivative $O(1/\rho^2)$ and $\omega_x$ has normal derivative at most $-1/(2\rho)$ for sufficiently large radius, since $x=O(1)$ and $\nu=-e_x+O(1/\rho)$. Choose $D_0$ large compared to the normal errors of size $C H/\rho+C_A h_0/\rho$, then $K$ as above, then $C_0$ large enough for the strip inequality. For $\lambda L$ large all extra normal derivative errors $O_K(H/\rho^2)$ are absorbed. This proves the boundary sign. For the Hessian lower bound, when $H/h_0$ exceeds a sufficiently large **fixed** number the gradient direction is close to $e_y$, so the trace contribution of $H D^2W$ on every plane containing the gradient is positive by the computation above. Otherwise it is only $O_{A,K,D_0}(h_0/\rho^2)$ and absorbed by the radial term. This verifies (E8) in all ranges without a growing lower cutoff.

## 4. The fixed-target comparison

With $h_0$ replacing $h$ in $S=a h_0\rho^{\alpha-2}$ and $B_*=aG\rho^{\alpha-2}$, the proof of (E14) applies. The required small ratios are bounded by $C/(a h_0\rho^\alpha)$ and $C/(a^2 h_0G\rho^{2\alpha})$ and can be made uniformly small by taking $\lambda L$ large after $a$ is fixed. Derivatives of $h_0$ have the same relative bounds $C_j/\rho^j$. Thus on the support
\[
        \int S|\nabla\phi|^2 |e^\phi f|^2
             \le C\int |e^\phi(\Delta+k^2R_*^{-4}) f|^2 .
\]
All constants in this inequality are independent of $R$, even at fixed $L$.

Choose a small fixed spatial ball centered in an interior direction with $L<\rho<2L$ and with transverse coordinates strictly inside the cone in (D5), or $y/\rho$ bounded below in (D6). Take the full radius comparable to $L$ on this ball. There $\phi\ge c_0 a L^\alpha B_R$ for large $R$ with $c_0>0$ independent of large $L$. On the inner transition $[\lambda L,2\lambda L]$ the upper bound is $C a\lambda^\alpha L^\alpha B_R+O_L(1)$ by (D4), after taking $\lambda L$ large relative to the fixed tilt constants. Choose $\lambda$ small to make $C\lambda^\alpha<c_0/2$.

Apply the inequality to $v$ multiplied by the angular or height cutoff above and radial cutoffs with transitions on $[\lambda L,2\lambda L]$ and $[R/2,R]$. In (D5) also cut off the absolute longitudinal coordinate between $R/2$ and $R$. This keeps all estimates within the finite-order Kelvin range of (D3) for sufficiently small $c_{**}$. On either outer transition with $R_*\asymp R$, the upper bound for $\phi$ is $C a R^\alpha h_0(R)$ since $\rho^\alpha H$ is nondecreasing. On angular or height transitions (D5) and (D6) give at most $a(2+C A\rho^\alpha h_0(\rho))$, and $\rho\le R_*+C$. Choose $a$ small relative to (D3), and then take $L$ sufficiently large for all the preceding requirements. The weighted error norm on these transitions is bounded by $C_L M(1+B_R)^2$. Indeed the exponential from (D3) absorbs the weight and all fixed polynomial powers of $R_*$ on each full-radius shell, with a summable remainder. The factor polynomial in $B_R$ is kept separately. On the inner transition the bound is at most
\[
             C_L M(1+B_R)^2 \exp\big(\tfrac12 c_0 a L^\alpha B_R\big).
\]
All cutoffs equal one on the fixed target ball for large $R$. The quantity $S|\nabla\phi|^2$ there has a fixed positive lower bound. Taking square roots gives the desired smallness $C_L M e^{-c_L B_R}$ on this ball. The inverse Kelvin map sends it to a fixed open set containing a ball in the original physical sector, with bounded Jacobian factors there. This proves (D2). Bounded small orders can be included by larger constants.

## 5. Physical implications

The three-ball continuation in §8.3 of [spectrum-room.md](spectrum-room.md) uses only the exponent in a fixed interior bound, so it applies with $\mathcal L_N$ in place of $N^\lambda$. In II it reaches a surrounding sphere in the unbounded common component and then the actual outgoing FF4 difference. In I it reaches balls at depth $t$ from every point of $\Sigma$ with bounds $CM\exp(-c t^{b_1}\mathcal L_N)$. The $1/2$-Hölder estimate in that proof and $t=\mathcal L_N^{-1/(2b_1)}$ give an inverse-power bound in $\mathcal L_N$ on $\Sigma$. The outer-envelope trace is zero on the other exposed face. Interpolating the small trace with its bounded $H^1$ norm and using the true outgoing trace-to-far-field estimate there yield the stated bound on $F_A-F_B$ for the two half-turn templates. The fixed-mode observability argument in §8.4 there removes $M$ for all sufficiently large orders on a fixed room. In particular when every order is attained in that one room the exact columns agree. Conversely a physical match supplies the one true state that attains all orders. No assertion about a common threshold for new rooms is implicit in these estimates.

The proof compares actual fields under the original plane. It does not give a geometry attaining the physical jet and it does not turn approximate pressure matching or finite angular truncations into a counterexample.
