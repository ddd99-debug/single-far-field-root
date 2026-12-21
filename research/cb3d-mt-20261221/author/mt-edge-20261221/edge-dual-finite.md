# The critical weight. Finite real circle jets with a prescribed source gap

Original author proof EF, 2026-12-21 UTC. This concerns the local true Helmholtz return (RG8) of **ring-low**, with its actual angular modes and its symmetric Dirichlet tube. One may take an analytic input defined on a strictly larger tube. The estimates below do not vary the equation or replace the right inverse by a polynomial model.

## 1. Statement

Take $b,T$, the conjugation by $\sqrt\rho$, the coordinates $a,u,t,x,\theta$, $z=a+iu$, $d=|z|$ and the real Dirichlet Green kernels $G_n$ as in (ED1) of **edge-dual-odd**. Thus the mode operators are
$$
 {\cal L}_n=-\Delta_z+\frac{n^2-1/4}{(b+t)^2}-1,\qquad
 t=(a+u)/\sqrt2,\quad x=(u-a)/\sqrt2 .
$$
Let $M$ exchange $a,u$. Use any fixed $A,K>0$, $0<R\le T/8$, $R<R_1\le T$, and a fixed sufficiently small $r\ll R$ as in (ED3), (RG4). For $0\le\varepsilon\le c_* r$ put
$$
 \mathcal O_\varepsilon=\{\varepsilon<d<r,\ a<-K d^2\},\qquad
 \phi(d)=\frac1{d^2\log(1/d)},\qquad w(d)=e^{-A\phi(d)} .
 \tag{EF1}
$$
Here $c_*>0$ is a sufficiently small constant. Every conclusion also holds for $w(d)=\exp(-A/[d^2\log(e+1/d)])$ with the same choice of $r$ after a fixed shrinking. In the proof only $e^{-A_2\phi(d)}\le w(d)\le e^{-A_1\phi(d)}$ with fixed $A_2\ge A_1>0$ is used. The weight multiplies the source, so the observation norm is $\|wY\|_2$.

For an integer $J\ge4$ set
$$
  {\cal D}_J=\operatorname{span}_{\mathbb R}\{
       \partial_x\partial_t^j\ (0\le j\le J),\
       \partial_t^l\ (0\le l\le4)\},\qquad
  L_J=1+\log\log(e+J).
$$
Write $Y_{n,D}(z)=[D_y G_n(z,y)]_{y=0}$, away from the center. We claim
$$
 \sup_{R/2\le d\le2R}
       \big[(1+R|n|)|Y_{n,D}|+R|\nabla_zY_{n,D}|\big]
 \le \exp\!\left(C(L_J+J\varepsilon^2)-c|n|R\right)
               \|w Y_{n,D}\|_{L^2(\mathcal O_\varepsilon)}.
 \tag{EF2}
$$
The constants $C,c>0$ may depend on the fixed tube, radii and weights. They are independent of $J,\varepsilon,n,D$. The same estimate holds for the complex linear span.

For a real conjugated Helmholtz solution $B$ on $d<R_1$, let $\|B\|$ denote its $L^2$ norm there in $da\,du\,d\theta$. Let $\mathcal P X$ be the conjugated Dirichlet solution in $d<T$ with source $w X$, extending the unweighted control $X$ by zero from $\mathcal O_\varepsilon\times S^1$. This uses the operator $-\Delta-1$ in physical coordinates and the corresponding volume conversion. For $s\ge0$ let
$$
 \|X\|_s^2=\sum_{n\in\mathbb Z} e^{2s |n|}\|X_n\|_2^2
$$
with unitary Fourier normalization. The norm at $s=0$ is the ordinary one. There is a bounded real linear choice $X=X_{J,\varepsilon}(B)$, of least ordinary norm, satisfying exactly
$$
   D(B+\mathcal P X)(0,\theta)=0
      \quad(D\in{\cal D}_J,\ \text{every }\theta),\qquad
   \|X\|_{s_0}\le \exp(C(L_J+J\varepsilon^2))\|B\|
 \tag{EF3}
$$
for some fixed $s_0>0$. At the seam the derivatives are taken from the source-free side. All angular derivatives of the identities hold. In particular an actual source gap $\varepsilon=c_*r/\sqrt J$ is possible at cost at most a fixed power of $\log(e+J)$. The rows through order four are included throughout.

Here are two precise error bounds. For a smaller gap satisfying
$$
     0<\varepsilon\le c_0[(J+2)\log(e+J)]^{-1/2}
$$
with sufficiently small fixed $c_0>0$, the two **exact** least-norm controls in (EF3), regarded in the common ambient space, obey
$$
 \|X_{J,\varepsilon}(B)-X_{J,0}(B)\|_{s_0}
       \le C e^{-c\phi(\varepsilon)}\|B\|
       \le C e^{-c'J}\|B\| .
 \tag{EF4}
$$
We decrease $s_0$ when necessary. At every gap $0\le\varepsilon\le c_*r/\sqrt J$ set $V=B+\mathcal P X_{J,\varepsilon}(B)$ on the observation side. For each fixed $q\ge0$ and all sufficiently large $J$,
$$
 \sup_{\substack{a,u\ge0,\ d\le c_q/\sqrt{J\log(e+J)}\\\theta\in S^1}}
        \sum_{|\alpha|\le q}|\partial^\alpha(V-V\circ M)|
       \le C_q e^{-c'_q J}\|B\|.
 \tag{EF5}
$$
Here derivatives include the angular variable. These errors are summable, in particular at dyadic orders.

The dependence in the logarithm of the cost cannot be reduced in general. For the fixed homogeneous analytic input
$$
                    B_\star=\sqrt\rho\,\sin x
$$
and **any** unweighted control satisfying the odd rows in (EF3),
$$
              1+\|X\|_0\ \ge\ c\exp\!\left(c'(L_J+J\varepsilon^2)\right).
 \tag{EF6}
$$
This particular lower bound will follow by an outer Wronskian. It needs neither the low even rows nor an estimate on angular derivatives of $X$. In particular fixed positive $\varepsilon$ with unrestricted $J$ is a different question from a gap tending to zero.

## 2. Pole order and the price of an unseen inner circle

We prove (EF2) first for odd combinations with real coefficients in one angular mode, writing $N=|n|$, $v=Y_{n,D}$, $D$ odd. Normalize $\|wv\|_{L^2(\mathcal O_\varepsilon)}\le1$. A zero norm is allowed by homogeneity using the norm plus a positive number and taking a limit.

Use exactly (ED5)–(ED11) with $d_0=r/10$, $B_0=\max_{d=d_0}|v|$, and $\ell=\log(1/r)$. For clarity, (ED5)–(ED7) use the zero outer condition and give
$$
 \sup_{R/2\le d\le2R}\big((1+RN)|v|+R|\nabla v|\big)
       \le C_b B_0 e^{-c_bNR}.
 \tag{EF7}
$$
With $\psi''=V_n\psi$, $\psi(0)=1$, $\psi'(0)=0$ in $t$ and $V_n$ as in (ED1), the real gradient of $v/\psi$ is represented by
$$
     H=e^{-S}\psi(\partial_a-i\partial_u)(v/\psi),\qquad
     |S|\le C_b(1+N)r ,
$$
holomorphic in $0<d<r$ by (ED8). The pole of $H$ has order at most $m=J+5$. To check a bound linear in $J$, pair $v$ as a distribution with a smooth function $f$ supported near zero. By transposition the result is $D{\cal L}_n^{-1} f(0)$ with the Dirichlet inverse. Interior estimates and invertibility bound its absolute value by $C_{D,n,J}\|f\|_{H^{J+1}}$, using the interior $H^{J+3}$ estimate on the inverse and the planar embedding into $C^{J+1}$. Thus the distribution has order at most $J+1$ there. The ball scaling in (ED4) gives $|\nabla v|+|v|\le C_{D,n,J}d^{-J-4}$. This proves the claimed pole bound. No such nonuniform constant will be used quantitatively.

Put $\Psi(\zeta)=\zeta+8(1+K)(1-i)\zeta^2$, $s=r/2$, and $\mathcal G=H\circ\Psi$. Take
$$
     4\varepsilon\le\delta\le c_1 r,\qquad \delta>0
$$
for a small fixed $c_1$ chosen below. We assume $4c_*\le c_1$. Then (ED10) on $\delta\le|\zeta|\le s$ outside the open first quadrant gives
$$
 \log^+|\mathcal G(\zeta)|\le C_b\left(
      1+Nr+\log(1/|\zeta|)
      +\frac{A_2}{|\zeta|^2\log(1/(2|\zeta|))}\right).
 \tag{EF8}
$$
Indeed the measuring balls used there, or their reflected balls, have $d\ge |\zeta|/2>\varepsilon$, and (ED10) is a local bound valid also at the critical exponent. On $|\zeta|=s$, (ED11) gives
$$
 \log^+|\mathcal G|\le \log^+B_0+C_b(1+\ell+Nr).
 \tag{EF9}
$$

We need a bound on the **entire** inner circle. In the Laurent expansion write $\mathcal G=\mathcal G_++\mathcal G_-$ with $\mathcal G_-$ the negative powers. The nonnegative powers are given by the Cauchy projection on $|\zeta|=s$, so at radius $\delta\le s/2$,
$$
   |\mathcal G_+|\le2\sup_{|\zeta|=s}|\mathcal G|.
$$
The function $\mathcal G_-(\delta e^{i\alpha})$ is a polynomial in $e^{-i\alpha}$ of degree at most $m$. Its supremum on the entire circle is at most $C^m$ times the supremum on $\pi\le\alpha\le3\pi/2$. To see this, interpolate at $m+1$ equally spaced points in this arc. At node $j$ the product of the distances to the others is at least $(c/m)^m j!(m-j)!$, by the elementary chord bound. The corresponding numerator in the Lagrange formula has absolute value at most $2^m$ on the unit circle. Summing gives the claim using $m!\ge(m/e)^m$. The chosen arc lies in the observed or reflected region of (EF8). Subtract and add $\mathcal G_+$ to conclude
$$
 \sup_{|\zeta|=\delta}\log^+|\mathcal G|
 \le \log^+B_0+
 C_b\left(1+Nr+\log(1/\delta)+m+
                     \frac{A_2}{\delta^2\log(1/(2\delta))}\right).
 \tag{EF10}
$$
In particular the term $m\log(s/\delta)$ of a direct pole maximum bound has been reduced to $C_b m$.

## 3. The truncated diameter integral and all modes

Pass to $\xi=\zeta^2$ in the first quadrant as in (ED13). In the half-annulus $\delta^2<|\xi|<s^2$, majorize $\log^+|\mathcal G(\sqrt\xi)|$ by the sum of the following positive harmonic functions.

* Use the upper half-plane Poisson extension of (EF8) on $\delta^2\le|\tau|\le s^2$ with $|\zeta|=\sqrt{|\tau|}$, set to zero elsewhere.
* Multiply the right side of (EF9) by $\omega(\xi/s^2)$.
* Multiply the right side of (EF10) by $\omega(-\delta^2/\xi)$.

Here $\omega(z)=(2/\pi)\arg((1+z)/(1-z))$ in the upper unit half-disk. Each term covers its respective boundary, and the corner points are handled by the same vanishing logarithmic barriers as in (ED13). On the comparison circle $d=d_0$, preimages in this quadrant satisfy $|\xi|\asymp r^2$, $|\xi|\le s^2/4$. The two arc factors are at most an absolute $\eta<1$ and $C\delta^2/r^2$, respectively. Choose $c_1$ so small that $\eta+C c_1^2<1$ and this comparison circle lies outside the inner cut.

The only change to the Poisson calculation in (ED12)–(ED13) is the integral
$$
 \int_{\delta^2}^{s^2}\frac{dt}{t\log(1/(2\sqrt t))}
       =2\log\frac{\log(1/(2\delta))}{\ell}.
$$
For $|\tau|\le c_2r^2$ use the kernel bound $C/r^2$ and this integral. On the rest use the mass bound one and (EF8) there. On the comparison circle outside the open quadrant (EF8) applies directly. The term $(\delta/r)^2\log(1/\delta)$ from the inner arc is bounded by $C(1+\ell)$. Combining these bounds with $B_0\le C_b r\exp(C_b(1+N)r)\sup_{d=d_0}|H|$ from (ED9), we may absorb $(\eta+C c_1^2)\log^+B_0$. This yields
$$
 \log^+B_0\le C_b\left[
 1+\ell+Nr+
 \frac{A_2}{r^2}\left(\ell^{-1}
                  +\log\frac{\log(1/(2\delta))}{\ell}\right)
      + m\frac{\delta^2}{r^2}\right].
 \tag{EF11}
$$
Take
$$
   \delta=\max(4\varepsilon,c_1 r/\sqrt{J+5}).
$$
Then (EF11) is at most $C_{b,K,r,A_2}(L_J+J\varepsilon^2)+C_b Nr$. In particular the coefficient of $Nr$ remains independent of $r$. Insert this in (EF7) and choose $r/R$ sufficiently small.

For a general real test, split $Y=Y_o+Y_e$ into the odd and even parts. The disk $B_-$ in (RG7), in the fixed annulus $r/4<d<r/2$, and its reflection are still in $\mathcal O_\varepsilon$. There $2Y_e=Y+Y\circ M$. Thus for $\|wY\|_{L^2(\mathcal O_\varepsilon)}\le1$, (RG7) bounds all five even coefficients by $C_r e^{C_b Nr}$, using $w$ bounded below on that disk. Here and in the remainder $C_r$ can include the other fixed parameters. More explicitly, (RG5) on a shrinking annulus $d\asymp t$ costs at most $C t^{-p}(1+N)^p$ times those coefficients, for a fixed $p$. This follows by the local rescaling proof of (RG5) with finitely many derivatives. In particular, after increasing $p$ and absorbing the fixed powers of $1+N$ into $C_r e^{Nr}$, we have
$$
      |Y_e(z)|\le C_r d^{-p}e^{C_b Nr}\quad(0<d<r),\qquad
      \|wY_o\|_{L^2(\mathcal O_\varepsilon)}\le C_r e^{C_b Nr}.
 \tag{EF12}
$$
The even part at $d\asymp R$ is bounded using (ED5)–(ED7) with its inner supremum at $d_0$, since no parity is used for those comparisons. The odd part uses (EF11) after normalization. Choosing $r/R$ small enough to absorb all these $Nr$ terms proves (EF2). Splitting into real and imaginary parts costs only an absolute factor.

By Green's identity at $d=R$ the functional $wY_{n,D}\mapsto-D B_n(0)$ now has operator norm at most
$$
 \exp\!\left(C(L_J+J\varepsilon^2)-c|n|R\right)\|B_n\|_{C^1(d=R)}.
 \tag{EF13}
$$
Indeed $B_n$ solves the homogeneous equation in the disk across the circle of integration and $Y_{n,D}$ represents its jet by the same Dirichlet Green identity as (RG8).
Riesz representation on the finite real weighted test span in each mode gives the control, extended to the two real coordinates of a complex Fourier coefficient. The representatives for opposite modes are conjugates, so the resulting physical control is real. They have least ordinary $L^2$ norm because their difference from any other representatives is orthogonal to the test span. The circular Cauchy norm in (EF13) is at most $C\|B\|$ by interior estimates before taking Fourier coefficients. Summation with a small exponential angular weight proves the norm bound in (EF3). The moment identities follow by differentiating the actual kernel from the observation side as justified next.

## 4. The angular and transverse errors

Let $V=B+\mathcal P X$ for any control of finite ordinary norm. On $a\ge-(K/2)u^2$ in a smaller tube, for every fixed derivative order $q$ the derivatives of $V$ through order $q$ have, at every seam point, Taylor remainders after degrees $<m$ bounded by
$$
  C_q^{m+1}(\|B\|+\|X\|_0)
              [m!\log^m(e+m)]^{1/2}\,d^m\qquad(m\ge1).
 \tag{EF14}
$$
Here we take transverse Taylor expansions at the same real angle as the evaluation point. Angular derivatives up to the indicated fixed order are allowed. This is (RG12) of **ring-wall** at the critical power. To verify the endpoint directly, a source at radius $v$ has distance at least $cv^2$ from this region and distance at least $v$ from every seam point. The exact physical kernel plus the analytic Dirichlet correction thus has fixed derivative bounds $C_q v^{-p_q}$ on the real region and on complex balls of radius $cv$ about those seam points. The radius for the analytic correction can be fixed by working strictly inside the tube as in (RG8). Cauchy estimates give the integrand bound $C_q^{m+1} v^{-p_q-m}d^m$ when $d$ is within half that complex radius, and outside this range the same estimate follows by adding the kernel bound to the bounds on its individual polynomial terms. The fixed power $v^{-p_q}$ is absorbed by half the weight. For $t=1/v$ the remaining estimate is
$$
    \sup_{t\ge 2} t^m e^{-A_1 t^2/(2\log t)}
        \le C^{m+1}[m!\log^m(e+m)]^{1/2}.
$$
For $t\le (e+m)^2$ use $\log t\le2\log(e+m)$ and optimize the resulting Gaussian. For $t>(e+m)^2$, $t^2/(\log t)^2$ dominates $m$ uniformly for large $m$, and the finite remaining orders have finite suprema. Cauchy–Schwarz proves (EF14), while domination by the weight times any fixed inverse power gives all fixed derivatives up to the seam. Thus the jets agree with the integrated kernel jets. The same bounds hold in the reflected observation region for $V\circ M$.

For any control satisfying the odd rows, $W=V-V\circ M$ has zero transverse jets through order $J+1$, at all angles and with every fixed number of angular derivatives. Indeed the even $x$ derivatives vanish formally by reflection. The first $x$ derivative and its $t$ derivatives up to $J$ are zero by the imposed rows. The equation, with coefficients independent of $x$, determines each next odd $x$ derivative from the one two steps earlier. It holds up to the seam by the one-sided bounds and interior equation. These arguments also justify reading each Fourier identity in (EF3) pointwise on the whole circle.

In (EF14) take $m=J+1-q$ for $J$ sufficiently large compared to $q$. On $a,u\ge0$ the two Taylor remainders apply, with no polynomial part for their difference. For $d\le c_q/\sqrt{J\log(e+J)}$ choose $c_q$ sufficiently small to give $C_q^{m+1}[m!\log^m(e+m)]^{1/2}d^m\le C_q e^{-cJ}$. By (EF3) at the stated gaps, the remaining factor is at most $\exp(C L_J)\|B\|$. This proves (EF5).

## 5. A summable comparison of exact controls

In this section take $0<\varepsilon\le c_0/\sqrt{(J+2)\log(e+J)}$, where $c_0$ will be small. We first prove for some fixed $\gamma,c>0$ that
$$
 \|wY_{n,D}\|_{L^2(\mathcal O_0\setminus\mathcal O_\varepsilon)}
      \le C e^{-c\phi(\varepsilon)}
                  \|wY_{n,D}\|_{L^2(\mathcal O_\varepsilon)}
       \qquad (|n|\le\gamma\phi(\varepsilon)).
 \tag{EF15}
$$
Normalize the right-hand observation norm to be at most one. For $Y_e$ this follows from (EF12) by first taking $\gamma$ small. For $Y_o$, form $H,\mathcal G$ as in §2, now using the norm bound of (EF12) instead of one. By homogeneity (EF11) evaluated at the optimizing cut in §3 still gives
$$
              \log^+ B_0\le C_r L_J+C_b Nr
$$
for this odd part, since $J\varepsilon^2$ is bounded. To estimate the pole near the smaller radius, return to (EF10) with a **different** cut $\delta=L\varepsilon$, $L\ge4$ fixed large, taking $c_0$ small enough that $\delta\le c_1r$. The normalization factor of (EF12) contributes at most $C_r+C_bNr$ in the logarithm. The same conclusion follows by applying the projection proof before (EF10) directly with the adjusted side and outer bounds.
The maximum principle for $\zeta^m\mathcal G(\zeta)$ in $|\zeta|\le\delta$, followed by integration from the diagonal on the circle of radius $d$ as in (ED9), now gives for $0<d\le\varepsilon$
$$
 \begin{split}
   \log^+|Y_o(z)|\le{}&
       C_r L_J+C_b Nr+C_b\bigl(m+\log(1/\delta)\bigr)\\
       &+C_b A_2\phi(\delta)+m\log(2L\varepsilon/d).
 \end{split}                                                       \tag{EF16}
$$
Indeed the preimage of each point on that circle has modulus comparable to $d$ and at least $d/2$, and the factor from $|S|$ and the ratios of $\psi$ on the circle costs only $C_b(1+N)r$ in the logarithm.

We give the parameter choices to make the weight dominate this expression. First take $L$ so large that $2 C_b A_2/L^2<A_1/10$, and thereafter $c_0$ so small that $\log(1/(L\varepsilon))\ge\frac12\log(1/\varepsilon)$. Next take $\gamma$ so small that the $Nr$ term is at most $(A_1/10)\phi(\varepsilon)$. By decreasing $c_0$ we can arrange $\phi(\varepsilon)\ge C_*(J+5)$ for any specified $C_*$ uniformly over $J\ge4$. Indeed at the upper bound on $\varepsilon$ the ratio to $J+5$ is bounded below by $c/[c_0^2(1+\log(1/c_0))]$ and $\phi$ increases as $\varepsilon$ decreases in this range. We have
$$
   \phi(d)\ge (\varepsilon/d)\phi(\varepsilon)
                \quad(0<d\le\varepsilon)
$$
by monotonicity of $t/\log t$ for large $t$. Thus $m\log(\varepsilon/d)\le (A_1/10)\phi(d)$ for sufficiently large $C_*$. The other terms $C_r L_J+C_b(m+\log(1/\delta))+m\log(2L)$ are at most $(A_1/5)\phi(\varepsilon)$ by the same choices, using $\log(1/\varepsilon)=o(\phi(\varepsilon))$. Multiplying by the weight in (EF16) gives the pointwise estimate $|w Y_o|\le e^{-A_1\phi(d)/2}$. This proves (EF15), with harmless absolute factors for the splits into parity and real coordinates.

For each mode in (EF15), split an uncut weighted test into its outer and inner restrictions. By (EF15) the resulting finite-dimensional subspace is the graph of a linear operator $S_n$ on the outer test span with $\|S_n\|\le C e^{-c\phi(\varepsilon)}$. The cut-off representative is some $(x,0)$ with $x$ in the outer span. The full least-norm one has form $(y,S_n y)$, and testing against the graph gives
$$
                   (I+S_n^* S_n)y=x.
$$
Consequently $\|(y,S_ny)-(x,0)\|\le(\|S_n\|+\|S_n\|^2)\|x\|$. Summing with (EF13) proves (EF4) on these modes, since $C L_J$ is absorbed into a reduction of the exponential rate up to a fixed multiplicative constant. On $|n|>\gamma\phi(\varepsilon)$ use (EF13) directly for both returns. The geometric tail after multiplication by $e^{s_0|n|}$, for $s_0<cR/2$ in the notation of (EF13), is $O(e^{-c'\phi(\varepsilon)})\|B\|$. This proves (EF4). By the fixed-order kernel estimates of §4 the same summable difference holds in each fixed smooth norm on smaller compact observation regions. The two sources each solve all the imposed finite rows exactly.

For example, put $J_j=2^j$, $j\ge2$, $U_j=X_{J_j,0}(B)$. For each fixed input the uncut $U_j$ are successive orthogonal projections of any later $U_k$ to the earlier weighted-test subspaces. This is true mode by mode since the same functional is restricted to nested tests. The increments are orthogonal also for $\|\cdot\|_{s_0}$, which simply weights the modes. Hence for some fixed $p$ and all $l\ge3$,
$$
 \sum_{j=3}^l\|U_j-U_{j-1}\|_{s_0}^2
      \le C (1+l)^{2p}\|B\|^2 .
$$
By partial summation the series weighted by $(1+j)^{-2p-\eta}$ is bounded by $C_\eta\|B\|^2$ for each $\eta>0$. Both bounds persist for $U_j$ replaced by the exact positive-gap controls of (EF4), since the errors there are absolutely summable. This yields a quantitative dyadic comparison. It implies no unweighted convergence of the full controls.

## 6. Sharpness by a fixed physical Helmholtz input

Take $B_\star=\sqrt\rho\sin x$ and write $W$ for the angular **average** of $V-V\circ M$ with $V=B_\star+\mathcal P X$. It is enough to use the odd rows, and $X$ is otherwise arbitrary. Put $D_*=1+\|X\|_0$. The function $W$ solves $\mathcal L_0W=0$ in the open set
$$
  \mathcal U=\{a>0,\ u>0,\ d<T\}\ \cup\
         \{r<d<T\}\ \cup\ \{d<\varepsilon\}.
$$
The last set is omitted for zero gap. In $\mathcal U$ form $H$ by (ED8), setting $\beta$ to zero outside $\mathcal U$ in that construction and using the whole disk of radius $T$ in the Cauchy integral. We again have $\sup |S|\le C_b T$ and $H$ holomorphic throughout $\mathcal U$, because $W$ is real. All estimates on the closed quadrant used below follow from §4 on a smaller neighborhood, from the positive separation on compact sets away from zero, and from the regular zero-Dirichlet potential near the exterior circle. In particular
$$
          \sup_{a,u>0,\ d<T}|H|\le C D_* .
 \tag{EF17}
$$
The same estimate holds on $T/4<d<3T/4$, and on $d\le\varepsilon/2$ if $\varepsilon>0$. In the latter disk each source at radius $v>\varepsilon$ has distance at least $v/2$, and the estimate follows from the same kernel bounds with the flat weight. We do not need a gradient bound uniform on the whole inner disk up to the edge of the source. Existence of the holomorphic reduction throughout its interior uses only the bounded ratio defining $\beta$, independently of the gradient size.

### 6.1. The critical logarithm

In the closed quadrant take $q=1$ in (EF14). All the odd rows give the vanishing jets of §4. For small $d$ and $2\le m\le J$ we obtain
$$
  |H|\le C^{m+1}D_* \big[\sqrt{m\log(e+m)}\,d\big]^m .
$$
There are constants $\eta,d_1>0$, independent of $J$ and $\varepsilon$, such that on
$$
   [J\log(e+J)]^{-1/2}\le d\le d_1
$$
we may take $m=\lfloor\eta\phi(d)\rfloor$ and have $2\le m\le J$ and $C\sqrt{m\log(e+m)}\,d\le1/2$, for all sufficiently large $J$.
Indeed $\log(e+\phi(d))\le C\log(1/d)$ for small $d$, and $\phi([J\log(e+J)]^{-1/2})\le C J$. Choose $\eta$ first and then shrink $d_1$ with $d_1<T/10$. Thus on this interval
$$
           |H|\le C D_* e^{-c\phi(d)} .
$$
Use $\log(|H|/(C D_*))$ with $C$ large enough to give a nonpositive subharmonic function on the quadrant by (EF17). It has upper bound $-c\phi(d)$ on its two sides on the stated interval. The zero case is immediate for all the upper estimates on this function. Squaring $z$ sends the quadrant to the upper half-disk of radius $T^2$. At points in a small fixed disk $\mathcal B$ about $z=(T/2)e^{i\pi/4}$ the harmonic measure on the diameter portion $|\tau|\le d_1^2$ has density bounded below by a fixed positive constant. Indeed after dividing the squared variable by $T^2$ use the conformal map $v\mapsto((1+v)/(1-v))^2$ to the upper half-plane. The indicated diameter portion maps into a compact interval with derivative bounded away from zero, and the images of the evaluating points remain in a compact subset of the upper half-plane. The Poisson formula gives the claim. Extending the negative side bound by zero elsewhere and applying the subharmonic comparison yields
$$
 \sup_{\mathcal B}|H|
 \le C D_* \exp\!\left(-c\int_{1/[J\log(e+J)]}^{d_1^2}
                         \frac{d\tau}{\tau\log(1/\sqrt\tau)}\right)
 \le C' D_* e^{-c' L_J}.
 \tag{EF18}
$$
The finitely many initial orders are included by enlarging $C'$. One may justify the piecewise side bound by first using continuous nonnegative minorants of the cost supported inside the indicated interval, then taking a monotone limit.

### 6.2. The independent gap term

If $\varepsilon>0$, the order of vanishing of $H$ at zero is at least $J+1$ since all jets of $W$ through order $J+1$ vanish and $e^{-S}$ and $\psi$ have the indicated bounds. The maximum principle after division by $z^{J+1}$, on the disk of radius $\varepsilon/2$, gives
$$
                 |H|\le C D_*\,2^{-J-1}
                     \quad\text{at }d=\varepsilon/4.
$$
In the squared variable $\xi=z^2$ the inner radius is $\nu=(\varepsilon/4)^2$. On the upper half-annulus $\nu<|\xi|<T^2$ use the positive harmonic function
$$
    h(\xi)=\sin(\arg\xi)
      \frac{|\xi|^{-1}-|\xi|/T^4}{\nu^{-1}-\nu/T^4}.
$$
It vanishes on the real sides and outer arc, is at most one on the inner arc and has lower bound $c\varepsilon^2/T^2$ on the squared image of $\mathcal B$. Comparing the normalized logarithm with $-(J+1)(\log 2)h$ gives
$$
             \sup_{\mathcal B}|H|\le C D_*e^{-c J\varepsilon^2}.
$$
This is trivially true for $\varepsilon=0$ by (EF17). The geometric mean with (EF18) yields on this fixed disk a bound $C D_* e^{-c(L_J+J\varepsilon^2)}$.

### 6.3. The full annulus and nonzero pairing

Throughout $T/4<d<3T/4$, $H$ is holomorphic and bounded by $C D_*$. A fixed chain of disks transfers the last smallness to all of $d=T/2$. For example use radii $h_0,2h_0,4h_0$ centered on that circle, with $4h_0<T/4$ and the first $h_0$-disk inside $\mathcal B$. The three-circle inequality bounds each $2h_0$-disk norm by the geometric mean of the inner and outer bounds. Advancing by at most $h_0$ a fixed finite number of times covers the circle and costs only a fixed factor in the exponent. As $W=0$ on the diagonal, integrate $W/\psi$ along this circle to deduce
$$
       \sup_{d=T/2} (|W|+|\nabla W|)
           \le C D_* e^{-c(L_J+J\varepsilon^2)} .
 \tag{EF19}
$$
Indeed $|\nabla(W/\psi)|=|e^S H|/\psi$, and $\psi$ is positive with bounded logarithmic derivative in this fixed mode.

Take $Y(z)=\partial_{x_y}G_0(z,y)|_{y=0}$. This solves the homogeneous equation in $T/2<d<T$ and has zero trace at $d=T$. On the latter circle the actual trace of $W$ is $2B_\star$, since the Dirichlet potentials vanish there. Green representation of the smooth solution $B_\star$ in the full disk therefore gives
$$
       \left|\int_{d=T} W\,\partial_\nu Y\,ds\right|
            =2|\partial_x B_\star(0)|=2\sqrt b .
$$
Green's identity on the annulus makes this equal to the absolute Wronskian pairing on $d=T/2$. The latter is bounded by the right side of (EF19) times a fixed constant. This proves (EF6).

## 7. What the bounds control

For the local inverse on the given larger-tube inputs, the logarithm of one plus the worst least ordinary norm on the input unit ball is comparable, up to fixed multiplicative constants for large $J$, to
$$
                          L_J+J\varepsilon^2 .
$$
The upper bound is (EF3) and the lower bound uses one fixed analytic example rescaled to unit norm. In particular at $J=2^j$ a positive gap of order $2^{-j/2}$ still permits polynomial cost in $1+j$. The largest gap up to constant factors preserving that cost scale is $\sqrt{L_J/J}$ for large $J$. At the smaller gap in (EF4), replacing the exact uncut choice by the exact cut choice has an absolutely summable error on the dyadic sequence. For arbitrary sequences of analytic input increments $B_j$, formula (EF3) also bounds the total norm of their separate returns when the corresponding weighted norms of the inputs are summable. The imposed order sets may differ between stages, so summing such controls need not impose every jet on a single final input.

The construction and sharpness are for the genuine local differential operator with a fixed artificial outer Dirichlet boundary, an allowed choice in the moment return. The input $B_\star$ tests the operator norm. It is not proposed as an alternative physical incidence. The results concern finite rows and do not prove existence of one obstacle realizing the full critical sequence or equality of its reflected far field.

## 8. Smooth exact controls at the same logarithmic cost

If smooth interior sources are desired, take one of the two explicit weights in §1. By decreasing $c_*$ once, the bound (EF3) can also be obtained with real linear controls whose zero extensions are smooth, with a fixed margin inside the three cutoffs for $\varepsilon>0$. More precisely at each fixed derivative order $q$ there is a bound
$$
         \|X\|_{C^q}+\|w X\|_{C^q}
              \le C_q\exp(C(L_J+J\varepsilon^2))\|B\|.
 \tag{EF20}
$$
The same choice works for all $q$. For zero gap these controls and densities extend flat at the seam. They need not be the least-norm controls of (EF4).

Let $\sigma(v)$ be smooth, zero for $v\le0$, equal to $e^{-1/v}$ for small positive $v$, positive for every $v>0$ and one for $v\ge1$. Put
$$
 \begin{split}
   b_1&=1-\tfrac32\varepsilon/d,\qquad
   b_2=3/4-d/r,\qquad
   b_3=-a/d^2-(K+1),\\
   \tau(z)&=e^{-\phi(d)}\prod_{i=1}^3\sigma(b_i).
 \end{split}
$$
Extend this by zero at the seam. The support lies in $3\varepsilon/2\le d\le3r/4$, $a\le-(K+1)d^2$. On $3\varepsilon<d<r/4,\ a<-(K+2)d^2$, all three arguments are at least $1/2$. Thus (EF2) applies with the observation norm replaced by $\|w\tau Y\|_2$ on $\mathcal O_\varepsilon$, since this norm dominates a fixed positive multiple of the norm with radial weight $\exp(-(A_2+1)\phi)$ on that smaller region. The terms $J(3\varepsilon)^2$ cost just a fixed change of constants. Take the associated Riesz choice $\widetilde X$ for the weight $w\tau$ and use $X=\tau\widetilde X$ with the original weight $w$. Then all the rows are exact.

In a fixed mode $\widetilde X_n=w\tau Y_n$ on the open nonzero set of $\tau$, for a finite test combination $Y_n$ solving $\mathcal L_nY_n=0$ there. Set
$$
    v_*=\min(1,b_1,b_2,b_3)>0,\qquad
    h=\frac{c d^4 v_*^2}{1+|n|}.
$$
On a ball of radius $h$ the functions $d$ and $v_*$ are comparable to their central values. Indeed the first derivatives of $b_i$ there are bounded by $C_r d^{-2}$, using $\varepsilon\le2d/3$ at the center, and $c$ can be chosen uniformly small. On that ball all fixed derivatives of the logarithms of $w$ and $\tau$ of positive order $l$ are bounded by $C_{r,l} h^{-l}$. For the radial logarithms use the bound $C_l d^{-2-l}$. For each cutoff use $|\partial^\alpha b_i|\le C_{r,l}d^{-1-l}$ for $|\alpha|=l\ge1$ and the bound $C_l v_*^{-1-l}$ on the $l$-th scalar derivative of $\log\sigma$ at the arguments in question. Products in the chain rule are bounded by $C_{r,l}d^{-2l}v_*^{-2l}$. In particular $w\tau$ is comparable throughout the ball to its central value. Since $|n|h\le1$, scaling the interior elliptic estimate for $Y_n$ and differentiating the multipliers gives, at the ball center and $|\alpha|\le q$,
$$
  |\partial_z^\alpha X_n|+
  |\partial_z^\alpha(w X_n)|
       \le C_{q,r} h^{-1-|\alpha|}\tau(z)\|\widetilde X_n\|_2 .
$$
Here $\partial_z^\alpha$ denotes ordinary meridional derivatives. The remaining factor $\tau\le C\exp(-\phi(d)-c/v_*)$ absorbs every fixed inverse power of $d$ and $v_*$. All these derivatives therefore tend to zero at the edge of the nonzero set, including the seam. The zero extension is smooth by successive differentiation, for example by applying the mean value bound on each component of a coordinate line inside that set. The remaining fixed powers of $1+|n|$ and the factors from angular derivatives are summable by (EF13) for the modified weight. This proves (EF20).

## 9. All inner radii, including thin remaining annuli

One can also let $\varepsilon$ approach the fixed source outer radius $r$. In (EF2)–(EF3) for $0\le\varepsilon<r$ replace $L_J+J\varepsilon^2$ by
$$
     L_J+J\varepsilon^2+\log\frac r{r-\varepsilon}.
 \tag{EF21}
$$
The same replacement works in (EF6). Constants are independent of the remaining width. We only have to handle $\varepsilon\ge c_*r$ in the upper bound.

Put $s=(r+\varepsilon)/2$, $s'=s/2$, $\Delta=r-\varepsilon$. Take a real test $v$ with the same normalized observation bound as in §2, **including** the low even tests. Let $B_0=\max_{d=s'}|v|$. By (ED5) and the scaled interior estimate on $d=s$,
$$
    \sup_{d=s}(|v|+|\nabla v|)
           \le C_b(1/r+N) B_0 .
$$
Use the same $\psi,H,S$ as in §2, with the whole $v$, and $p=v/\psi$. The pole order of $H$ is at most $m=J+5$ by the same distribution argument, since $J\ge4$. Thus
$$
 \sup_{d=s}\log^+|H|\le\log^+B_0+C_b(1+\ell+Nr).
$$
On the fixed arc $3\pi/4\le\arg z\le5\pi/4$ of this circle the balls of radius $c\Delta/(1+N\Delta)$ lie inside the measured annulus and $a<-Kd^2$ for sufficiently small absolute $c$, by $s\ge r/2$ and the initial choice of $r$. There $d\ge r/4$ so the weight is bounded below in terms of the fixed parameters. The interior estimate as in (ED10) gives on the arc
$$
             \log^+|H|\le C_r+2\log(r/\Delta)+C_b Nr.
$$
Apply the disk Poisson inequality to $\log^+|(z/s)^m H|$. The function inside the absolute value is holomorphic through zero. From each point of $d=s'$ the chosen arc has harmonic measure bounded below by an absolute $\alpha>0$. Therefore
$$
 \sup_{d=s'}\log^+|H|
 \le (1-\alpha)\log^+ B_0+
        C_r+C_b\big(Nr+m+\log(r/\Delta)\big).
 \tag{EF22}
$$

For mixed parity one needs a replacement for the diagonal value in (ED9). It comes from the outer Dirichlet condition. The positive function $\psi$ is bounded below by a common constant on $d<T$, by convexity in the high modes and the choice for the finitely many low modes in (ED8). At $d=s'$ both $\psi$ and its reciprocal are bounded by $C_b e^{C_b Nr}$. Since $\mathrm{div}(\psi^2\nabla p)=0$ and $p|_{d=T}=0$, radial Cauchy–Schwarz and integration by parts give
$$
 \frac{c_b}{\log(T/s')}\int_0^{2\pi}|p(s',\theta')|^2\,d\theta'
 \le \int_{s'<d<T}\psi^2|\nabla p|^2\,da\,du
 =-s'\int_0^{2\pi}\psi^2 p\,\partial_d p(s',\theta')\,d\theta' .
$$
Here $\theta'=\arg z$ is the planar angle, and the radial estimate follows by integrating $\partial_d p$ out to $T$ with weights $d$ and $1/d$. Cauchy–Schwarz on the last integral first bounds the circle $L^2(d\theta')$ norm of $p$ by $C_b s'\log(T/s') e^{C_b Nr}\sup_{d=s'}|\nabla p|$, also if the norm is zero. Integrating the angular oscillation of $p$ on that circle then gives
$$
                B_0\le C_r e^{C_b Nr}\sup_{d=s'}|H|.
$$
This absorbs the first term in (EF22). Use (EF7) with the new $s'\le r/2$ and take $r/R$ small enough once. Since $J\le(c_*r)^{-2}J\varepsilon^2$ in the remaining case, we obtain (EF2) with (EF21). The Riesz argument is unchanged.

For the lower bound, the proof of §6 already applies for all $\varepsilon<r$. When $\varepsilon\ge r/2$, the first odd row for $B_\star$ alone also gives
$$
             \sqrt b\le C_r (r-\varepsilon)^{1/2}\|X\|_0 ,
$$
because the corresponding zero-mode test kernel is bounded on that annulus and its area is $O_r(r-\varepsilon)$. Combining with (EF6) by a geometric mean, and using the bounded width term for $\varepsilon<r/2$, proves the stated lower estimate. In particular simply charging a prefactor depending on a fixed inner radius would obscure a genuine additional logarithmic cost when the remaining source width shrinks.

## 10. Summable trimming with smooth controls, including their derivatives

The summability conclusion can be kept in the smooth construction of §8. There replace the factor $\sigma(b_1)$ by $\chi_\varepsilon=\sigma(4 b_1)$, so $\chi_\varepsilon=1$ on $d\ge2\varepsilon$ and $\chi_0\equiv1$. Write $\tau_\varepsilon=\chi_\varepsilon\tau_0$ with $\tau_0=e^{-\phi(d)}\sigma(b_2)\sigma(b_3)$. All of §8 applies to this choice. Let $\widetilde X_{J,\varepsilon}$ be the least-norm representative with the weight $w\tau_\varepsilon$ and $X^\infty_{J,\varepsilon}=\tau_\varepsilon\widetilde X_{J,\varepsilon}$ the resulting smooth exact control with the original weight. For each fixed $q$ and $0<\varepsilon\le c_0/\sqrt{(J+2)\log(e+J)}$, after a fixed reduction of $c_0$, one has
$$
 \begin{split}
  \|\widetilde X_{J,\varepsilon}-\widetilde X_{J,0}\|_{s_0}
   &+\|X^\infty_{J,\varepsilon}-X^\infty_{J,0}\|_{C^q}\\
   &+\|w(X^\infty_{J,\varepsilon}-X^\infty_{J,0})\|_{C^q}
          \le C_q e^{-c_q\phi(\varepsilon)}\|B\|.
 \end{split}                                                       \tag{EF23}
$$

Indeed common outer tests on $d\ge2\varepsilon$ have weight $w\tau_0$. If their norm is at most one, the purely radial weighted tests with weight $w e^{-\phi}$ on $2\varepsilon<d<r/4,\ a<-(K+2)d^2$ have norm at most a fixed constant. Apply the proof of (EF15) to this smaller observed region with inner radius $2\varepsilon$ and the new radial weight. The estimates (EF12), (EF16) after multiplication by that weight hold at **all angles** on $0<d<2\varepsilon$. The normalization uses the smaller measured set only up to the comparison circle. For the tail, (EF16) used the holomorphic pole bound inside a full circle and integration from the diagonal. Thus the inner test norms with either $w\tau_0$ or $w\tau_\varepsilon$ are at most $C e^{-c\phi(\varepsilon)}$ for $|n|\le\gamma'\phi(\varepsilon)$, since $\phi(2\varepsilon)\asymp\phi(\varepsilon)$ and both extra cutoff factors are bounded.

Consequently both test spaces are graphs of exponentially small inner operators over the same outer test space. Apply the graph comparison following (EF16) twice with the same outer least-norm solution. Above the angular cutoff use the separate exponential mode gains as in §5, reducing $s_0$ if needed. This proves the first bound of (EF23). Multiplication by $\tau_\varepsilon$ is bounded in ordinary $L^2$, and $\|\tau_\varepsilon-\tau_0\|_\infty\le C e^{-c\phi(\varepsilon)}$ by their agreement off $d<2\varepsilon$ and the radial factor on this inner region. Hence the smooth controls and their physical densities have the same exponentially small differences in $L^2$, absorbing $\exp(C L_J)$ as in §5. For either difference $f$, use the zero-extended functions on $\mathbb R^2\times S^1$ and
$$
       \|f\|_{C^q}\le C_q\|f\|_{H^{q+2}}
          \le C_q\|f\|_2^{1/2}\|f\|_{H^{2q+4}}^{1/2}.
$$
The last high order norm is bounded by (EF20) on a fixed bounded support. This proves (EF23), with both smooth controls satisfying all the finite equations and the positive-gap one supported strictly inside the allowed open region.
