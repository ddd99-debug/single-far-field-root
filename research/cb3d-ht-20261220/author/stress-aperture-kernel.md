# Does one coefficient-one plane's complete complex far field determine every legal three-dimensional sound-soft obstacle?

## Local pressure extraction and the repeated radial slabs

Author's independent calculations on [aperture.md](aperture.md), especially §4. The version checked has SHA-256
`feba5f9bf6ad203d07c8d159b23f220112d893af758d2901cfc49b817990704a`,
and [polar.md](polar.md) has SHA-256
`6e02f134423897f7b896341afdc69f6c046821a00bddc11b67b2fee4b03d3065`.
This is an internal stress test. It supplies details for the cutoff and error conventions. Neither a formal review nor a solution of (T) is claimed.

### 1. Scope and sign conventions

Use precisely the normalizations and the radial class of polar §1. The surfaces are smooth positive radial graphs. Their difference has zero as a regular value. No uniform chart estimates, lower separation, multiplicity bound or analytic continuation through either material are available. There can be many components of either sign. Write $w=w^\#$ in this note only. It is the sum of the two zero-extended actual room fields. On a ray the open support available for $w$ is one interval $(a_*,b_*)$, of length $h\le W\le4$. For $a<b$ it carries $U_A$, and for $a>b$ it carries $U_B$. The weak gradient is zero almost everywhere outside these intervals. At the seam and away from the face interiors this follows also from extension and the null angular area of the seam. The two own fields only have to coincide in the unbounded common exterior. This is the whole common fluid here by radial paths.

Let $Z,F^s,\beta$ have the meaning of (230). With $\nu$ pointing out of the envelope into fluid,
\[
 (\Delta+1)Z=\beta,\qquad
 -(\Delta+1)w=\beta+\mu_{\rm lower},\qquad
 F^s=-G*\beta,\qquad G(x)=e^{i|x|}/(4\pi|x|).
\]
The second identity uses **the upper trace of the actual room derivative**. For example $U_A$ is a smooth interior solution across an open patch where $a<b$ and $r=b$. Its derivative out of the room agrees with $\partial_{\nu_B}U_B$ there. In the third equality the difference solves a global regular homogeneous outgoing problem. Tubes shrinking at fixed geometry remove all edge terms since first derivatives are bounded there. On compact subsets of the open faces the pressure projects absolutely continuously in angle. Globally this remains true, with no uniform bound on the angular density required.

Testing $(\Delta+1)|\Re w_i|$ and its imaginary counterpart for each label $i$ yields (230). For instance set $T_\delta(s)=\sqrt{s^2+\delta^2}-\delta$. Its derivative vanishes at zero and
$T_\delta-sT'_\delta\ge-\delta$. Convexity and passage to the limit give a nonnegative measure. On open face neighborhoods where the chosen conormal component does not vanish, that measure contains its absolute value as surface density by the local sign of the component inside the room. This proves domination on the open face, and the residual zero-density and seam sets do not matter. On the union of the intervals, summing the two label masses and gradient norms gives the mass and gradient norm of $w$. The first estimate in (230) follows by applying the distribution to a smooth nonnegative test. For the second, one integration by parts suffices. At fixed geometry the conormal trace functional is continuous on $H^1$ on compact subsets by the graph trace theorem and bounded densities. Positive approximation then gives the asserted estimate there. Constants do not involve the norm of that fixed-geometry trace map. Similarly the smooth radial regularization of $1/|x-x'|$ in §2 gives an upper bound for the pressure potential within distance one of $x$ by $C\|w\|_{L^2(B_2(x))}$, with its sign coming from $\Delta(|x-x'|^2+\iota^2)^{-1/2}\le0$.

An arbitrary outgoing source on the same graph need not satisfy the second identity, and an arbitrary incoming mixture would change (235) and (247). The same calculation makes no claim about the torus template.

### 2. The smallest mass and the upper tail

I keep a separate error symbol throughout this test. With $J=\lfloor R^{.001}\rfloor$ let
\[
 \mathcal E_\sharp=\{X: |X|\le C\exp(-c J\log R)\text{ for some fixed }c,C>0\}.
\]
The constants may depend on the finite list of test disk sizes and index enlargement factors. They are uniform over all their centers and $1\le j\le C_0J$ for any fixed $C_0$. This class absorbs any fixed power of $R$ or $L\le\exp(R^\gamma)$, $\gamma=10^{-7}$, and any fixed number of positive powers of error terms. In particular it permits summation over any polynomial number in $L,R$ of unit-scale balls. The estimates before (239) give this stronger class directly.

* In §3.1 the radial interval inequality applies to $\zeta U$ even if the ball cuts an interval. Every angular slice of $\zeta U$ is supported in the ineligible disk and the superlevel set for its own radius. More explicitly, if $r\mathcal L(x)\ge R^{.70}$ and $|s-r|\le R^{.48}$ then $\log(s/r)\ge-C R^{.48}/r$. The disk **center** in (232) can be kept at $\omega=x/r$. Every point in the slice obeys $s|\omega'-\omega|\le2R^{.48}$, so the change of angular penalty need not even be paid. Slices above $L$ vanish. The contraction for squared mass is at most $C R^{-.018}$, and raising it to $J$ dominates (231). A fixed number of Caccioppoli estimates gives the same class for first derivatives. The two pressure estimates from §1 of this note also give this class on fixed balls. The cutoff argument may end at any fixed radius to pay for enlargements.
* In §3.2 the mean-zero $L^p$ bound and $\|\nabla f\|_2\le C R^{-.10}$ on a rescaled square give missing area $\le(CR^{-.095})^{R^{.01}}$. The integrations by parts below have error in $\mathcal E_\sharp$ also at (237), whose scaled nonstationarity is at least $c R^{.08}$.
* For high sources in the patch, put $\Delta=r'-S\ge R^{.737}$. Then
\[
 \frac{R^{.736}}S\frac{r'}{\Delta}
  =R^{.736}(S^{-1}+\Delta^{-1})=o(1).
\]
Thus (238) holds even if $r'/S$ tends to infinity. For the high tail of any disk norm one may cover the relevant points by fixed balls from §3.1, then use the first estimate in (231) or simply their number for coordinate factors. Cutoff gradients for that tail can be chosen bounded by enlarging by a fixed distance. In particular all integrals over this part of the patch with a polynomial weight in $r',S,R$ and involving $|w|^2$ or $|\nabla w|^2$ are in $\mathcal E_\sharp$.

**A precaution concerning (245).** An unspecified error of size $O(e^{-cR^{.0001}})$ divided by $e^{-R^{.0002}}$ need not be small. The text permits enlarging $M_+$ before taking quotients. This is sufficient. In fact all raw errors through (239), including the powers of $R$ needed for the radial deficit, lie in $\mathcal E_\sharp$, so one may use $\widehat M=M_++e^{-R^{.0002}}$ exactly as written, without using a generic small-error quotient. Alternatively define
\[
 \widehat M=M_++e^{-\delta J\log R}
\]
for a sufficiently small fixed $\delta>0$ chosen after the finitely many uniform raw estimates through (239). Then all these estimates hold with no additive error after dividing the corresponding norms by $\widehat M$ (and the deficit by $R^{-1/2}\widehat M$). The difference $\widehat M-M_+$ is again in $\mathcal E_\sharp$. In this second convention every subsequent estimate can keep the stronger error class. The iterative estimates will use the original $M$, never the quotient of iterated errors.

### 3. Local energy and radial profiles

The variable $Q$ refers to the scaled spherical metric with $dQ=S^2\,d\omega/R$ and $\nabla_Q=(\sqrt R/S)\nabla_\omega$. For $v$ a label or $w$, use (234) with a product cutoff supported on a fixed enlargement of the disk and a radial slab starting at $S-(j+C)T$. Take it equal to one on all intervals meeting the tested slab, allowing a margin of four below $S-jT$. Initial and final cutoffs have physical gradients bounded by $C/\sqrt R,C/T$ respectively on the retained radii. No upper cutoff is necessary. For $r\ge2S$ the preceding upper tail bounds absorb extra factors. With $U=rv$ the entire right side of (234) is at most $CM_+^2+\mathcal E_\sharp$, since $|U|^2dr\,d\omega=R(r/S)^2|v|^2 dr\,dQ$. The angular term equals $\int|\nabla_Q(\zeta v)|^2dr\,dQ$. The radial term is nonnegative separately on each interval, so one can retain only the active intervals. Adding back the radial $\lambda_0$ term gives the first line of (239). On an active retained interval
\[
 \int |(rv)_r|^2=\int r^2|v_r|^2,\qquad
 \left|\frac{r^2}{b_*^2}-1\right|\le C/S .
\]
The radial measure factor is $R/S^2$. Dividing the interval inequality by $R b_*^2/S^2$ and integrating gives precisely the deficit bound in (239), with the additional $C/S$ cost controlled by $S\ge cR$. The argument uses untruncated intervals for $e$.

On $h\ge\pi/2$ the component orthogonal to the unnormalized first sine has $H^1(dr)$ norm at most $Ce$. The gap to the second eigenvalue stays bounded below, also relative to that second eigenvalue. Moreover $(W-h)\|v\|_2^2\le Ce^2$, and hence $(W-h)\|v\|_2\le Ce$. For $h<\pi/2$ the whole $H^1$ norm is $\le Ce$. The two constants needed later are
\[
 \frac{|\pi^{-1}\int_0^\pi e^{it}\sin t\,dt|}{\|\sin\|_{L^2(0,\pi)}}=
 \frac{1}{\sqrt{2\pi}},\qquad
 \frac{\|\sin(\pi t/W)\|_{L^2(0,W)}}{\|\sin(\pi t/W)\|_{L^1(0,W)}}=
 \frac{\pi}{2\sqrt{2W}} .
\]
After rescaling to a fixed interval, both ratios are Lipschitz for $h\in[\pi/2,4]$. Freezing $\theta_j$ at $b_*$ costs $O(1/T)\|v\|_2$. If $\theta_j$ is positive anywhere on the interval, $\theta_{j+2}=1$ on the entire interval. These facts prove the first line of (240), and no derivative of the moving endpoint is needed.

For the second line, pairing the radial equation for $U$ with $\theta_j^2\bar U$ at each angle in distributions leaves $-\tfrac12\Delta_\omega\int\theta_j^2|v|^2 dr$ on the left after dropping the nonnegative angular energy and applying radial Poincaré. Multiplication by $R/S^2$ gives exactly the inequality in §4.1. On $r\le2S$ the right side is at most $C m_{j+2}^2$, uniformly bounded in $L^2_Q$ by $C M_+^2+\mathcal E_\sharp$ by the $H^1$ to $L^4$ embedding on a fixed larger disk and (239). For the rest, the radial norm on $r>2S$ has $H^1_Q$ norm in $\mathcal E_\sharp$, also after paying $(L/S)^2$. In conformal coordinates the logarithmic potential of an $L^2$ function on the fixed larger disk is bounded by a constant times that norm. Subtraction and the submean inequality control $m_j^2$ by the potential bound and its own $L^1$ norm. Smoothness of the graphs at fixed geometry supplies continuous representatives. This proof handles angular concentration on disks much smaller than a unit disk without any uniform estimates on the wall slopes.

### 4. The nonstationary kernel, uniformly for growing slab indices

Use $D_1=\partial_r(r+d_1)$ from §4.2. On a piece where $d_1\asymp D$, let $B=\min(D,T)$. The distance extends holomorphically to radius $cD$ about each real point of the piece, with modulus comparable to $D$. Indeed for a displacement $\xi$ the squared distance changes by at most $2d_1|\xi|+|\xi|^2$. The derivative
\[
 D_1' = \frac{1+n\cdot\omega}{d_1}D_1
\]
has a coefficient holomorphic there of modulus $\le C/D$. Thus whenever $D_1>0$, both $D_1$ and its reciprocal have analytic derivative bounds relative to their values at the real point, on the $B$ scale. On any connected piece of length $CB$ where $d_1\asymp D$ their values remain comparable by integrating this equation. In particular the smallness of $D_1$ incurs **only one inverse factor per integration**.

Here is an explicit check of the integration count. In scaled coordinates on such a piece a dyadic cutoff in distance has derivative bounds $C^{n+1}(n!)^2$. In composing with the analytic scaled distance, the coefficient of degree $n$ from a term of degree $l$ costs at most $C^{n+l+1}l!\binom{n-1}{l-1}$ before multiplying by $n!$. Finite products preserve the Gevrey-2 bound by Leibniz' rule. The same holds for the translated bump because $B\le T$. For the rescaled original amplitude the prefactor after integration in the new coordinate is $CB/(TD)$. Integrating by parts $n$ times introduces $n$ reciprocal phase derivatives and a total of $n$ derivatives on the amplitude and these reciprocals. Before combination there are at most $(n+1)!$ terms. The factorial product from differentiations is at most $(n!)^2$. With $\Lambda=B\inf D_1$ on the relevant piece this gives the bound
\[
 \frac{CB}{TD}\,(C_1 n^4/\Lambda)^n,\qquad n\ge1.
\]
One may integrate globally against each smooth dyadic cutoff and estimate the resulting integrand on its support. No artificial boundary terms are produced by separating the at most two distance pieces for the estimate. The same derivative counting applies in Cartesian slices to (237) with an initial amplitude $\le C/d_0$ after rescaling. At $\Lambda\ge cR^{.02}$ the bound with $n=J$ lies in $\mathcal E_\sharp$ even after polynomial factors in $L,R$.

Let $H_0=T R^{\zeta_0}$, with the two scales of §4. For every fixed index multiplier $C_0$, $(C_0J+10)T=o(H_0)$ and $R^{.737}=o(H_0)$. All radial slabs under consideration lie at $r\sim S$.

1. If $|r'-S|>H_0$, then $d_1\ge H_0/2$ throughout the averaging interval. If $|n-\omega|\le cR^{-.2}$ somewhere, then $r'\ge S+c'd_1$ and $|\omega'-\omega|\le CcR^{-.2}d_1/r'$. Since
\[
 R^{.736}r'/(S d_1)\le C R^{.736}(S^{-1}+d_1^{-1})=o(1),
\]
one gets $r'\mathcal L(x')\ge c''d_1$ by choosing $c$ sufficiently small. This is in the negligible region of §3.1. Otherwise $D_1\ge cR^{-.4}$ throughout, and on scale $T$ the nonstationarity is at least $cR^{.33}$. The cutoff integral is in $\mathcal E_\sharp$. The estimates are uniform in the angle of evaluation. A source that satisfies the first option for even one such angle is already covered by the pressure estimate.
2. The large lower subband $r'<S-(j+6)T$ must also be discarded by oscillation. In it $d_1\ge2T$ and $D_1\ge1$. This justifies a second cutoff changing from zero to one between $S-(j+7)T$ and $S-(j+6)T$. Its derivative is $O(T^{-1})$. A cutoff of width $H_0$ alone would give a norm on $O(R^{\zeta_0})$ slabs and would not justify (248) with fixed index enlargements.
3. In $|r'-S|\le2H_0$ write $v_0=S|\omega-\omega'|$, $v_c=\sqrt T R^{\zeta_0}$. For $0<v_0\le v_c$ direct integration against the distance gives $CT^{-1}(1+\log_+(T/v_0))$. At $v_0=0$ the kernel can actually diverge for an averaging ray through its source. Interpret this bound in the extended sense and the assertions almost everywhere. The logarithm is locally square integrable in angular area. Thus any $L^2_Q$ test, at fixed geometry, permits the required Fubini exchanges even before oscillatory cancellation. For $v_c<v_0\le10H_0$ the transverse projection gives $D_1\ge c v_0^2/d_1^2$ because the angular separation is $o(1)$ and $r'\sim S$. There are $O(1+\log R)$ distance scales between $c v_0$ and $CH_0$. Each piece has length $O(B)$ by $|r-r'|\le d_1$ and the support of $\eta_j$. On it
\[
 \Lambda\ge c\,B v_0^2/D^2\ge c'\,(v_0/v_c)^2.
\]
Four integrations suffice for the bound $CT^{-1}(1+\log R)(v_c/v_0)^8$. Beyond $v_cR^{.015}$ use $J$ integrations. Finally for $v_0>10H_0$, $D_1\ge 1+(r-r')/d_1$ is bounded below by a positive constant. This last region is also in the strong error class. For $i=0,1$ the retained majorant integrates against $v_0^{1+i}dv_0$ to at most $C T^{-1}v_c^{2+i}(\log R)^2$. Its outer radii in the two regimes have exponents $.489,.390$ respectively, strictly below $1/2$.

### 5. The spherical convolution against a rough test

Let $\chi$ be the product of the two cutoffs in §4 above and in aperture §4.2. The remaining pairing is
\[
 -\frac1R\int \chi(r')\frac{S^2}{r'^2}\,\mathcal K g(\omega',r')\,d\beta(x'),
 \qquad
 \mathcal K g=r'^2\int_{S^2}K_j(\omega,r'\omega')g(\omega)d\omega .
\]
For the constant test the change of variables from polar angle to distance has area differential $2\pi d_1\,dd_1/(rr')$. Consequently
\[
 \mathcal K1=\int \eta_j(r)e^{ir}\frac{r'}{2ir}
       \big(e^{i(r+r')}-e^{i|r-r'|}\big)\,dr
   =\frac i2 e^{ir'}\int_{r<r'}\eta_j(r)\,dr+O(H_0/S+T^{-1}).
\]
The other two pieces have radial derivative of phase two and at most one interior endpoint each. The errors are uniform also for $r'$ in the averaging interval. At $g(\omega')\ne0$ on the upper face the last cumulative integral is one by (241), including equality at the superlevel cutoff.

For the difference $\mathcal K g-g(\omega')\mathcal K1$ the majorant $B_g$ in §4.2 follows because $r'\sim S$. There are also errors of strong class times $1+|g(\omega')|$. At fixed $v_0$ the uniform initial point and uniform azimuth give uniform intermediate points along the short arc. Its length in scaled coordinates is at most $C v_0/\sqrt R$. The $L^2_Q$ norm of the corresponding averaged absolute difference is therefore bounded by $C v_0/\sqrt R$ for $\|g\|_{H^1_Q}=1$. The exact spherical area factor is $2\pi v_0\,dv_0/S^2$. This gives the first norm below. For the second norm rotate both variables simultaneously. The difference of the two absolute values is bounded by the sum of the two $g$-differences under that rotation. Use the zeroth moment and the three rotation generators, multiplied by $\sqrt R/S$, with squared lengths summing on derivatives to $|\nabla_Q g|^2$. Thus
\[
 \|B_g\|_2\le C(\log R)^2R^{3\zeta_0}\sqrt{T/R},
 \qquad
 \|\nabla_QB_g\|_2\le C(\log R)^2R^{2\zeta_0}.
\]
The support lies within one additional scaled unit of the disk for large $R$. All statements extend by $H^1$ approximation on the sphere. No extension by a discontinuous cutoff on the superlevel set has been taken.

More explicitly, for a nonnegative angular $H^1$ function $D$ supported on this enlarged disk, (230) gives
\[
 \frac1R\int\chi D\,d|\beta|
 \le C\widehat M\big((1+T^{-1})\|D\|_2+R^{-1/2}\|\nabla_QD\|_2\big).
\]
Indeed $dx/R=(r'/S)^2dr'\,dQ$, the physical angular gradient costs $O(R^{-1/2})$, and on each ray both $w$ and its gradient are supported on a set of length at most four. Apply Cauchy–Schwarz there first, then in angle, and use (239) with both enlargements fixed. No factor $\sqrt{H_0}$ enters this bound. Apply it to $D=B_g$ and $D=|g|$. For the uniform error use (231). For $S^2/r'^2$ the replacement by one incurs $O(H_0/S)$ in the main term. High-radius omissions against $|g|$ alone can also be bounded by (230) with a cutoff on $r'>S+H_0/3$, the estimates of §2 above and polynomial volume bounds, without dividing by $\widehat M$.

The powers for the three potentially largest errors, suppressing at most two logarithms, are
\[
\begin{array}{c|rrr|r}
 &B_g& R^{-1/2}\nabla_Q B_g & H_0/S & \rho\\ \hline
 {\rm oblique} &-.018&-.492&-.056&-.012\\
 {\rm axial}   &-.105&-.480&-.260&-.090
\end{array}
\]
This establishes (244), with the negative sign from the source formula.

### 6. Extracting a single face from the distributional derivative

The quotient in (245) avoids differentiating $b_*$. In detail put $H_1=\chi w/\widehat M$, $a_1=\|H_1\|_2$ on a ray, and $N(r)=c_W\int_0^r|H_1|\,dt$, $D=\tau(1+|g|)+a_1$. Here $c_W=\pi/(2\sqrt{2W})$, $\tau=R^{-1/4}$. At almost every angle the following estimates hold uniformly in $r$,
\[
 |N|\le C a_1,\quad
 |\nabla_Q N|+|\nabla_Q a_1|\le C\|\nabla_QH_1\|_{L^2(dr)},\quad
 |\nabla_Q D|\le \tau|\nabla_Qg|+\|\nabla_QH_1\|_{L^2(dr)}.
\]
The sole length factor is the length of an occupied interval. Use the weak norm derivative inequality and $|g|/D\le1/\tau$. For $f=N(r)/D$, $\ell=1-N(\infty)/D$ these imply (245), including
$\|f_r\|_{L^2(dr)}\le C$. The cutoff products $\chi gf$ and $\chi |g||\ell|$ belong to $H^1$. For example truncate $g$ in the outer product, keeping the original $D$ in $f,\ell$. Dominated convergence for the product gradients uses the bound for $|g|\nabla_Q f$ and the corresponding bound for $\ell$. On the fixed compact radial support the length can be finite but large for this membership argument. All **norm estimates** for pairings below restrict to the occupied intervals first. On a Lipschitz radial graph the $H^1$ traces agree almost everywhere with the absolutely continuous radial representatives by changing to graph coordinates. Thus the lower test trace vanishes and the upper trace is $g(1-\ell)$ times its other factors.

Where $g\ne0$ and $b_*\le S+H_0/2$ the entire occupied interval has $\chi=\theta_{j+2}=1$, because $b_*\ge S-(j+1)T$ and $h\le4$. On this set the first-sine estimate of §3 gives
\[
 |a_1-N(\infty)|\le C e/\widehat M,\qquad
 a_1|\ell|\le C(\tau(1+|g|)+e/\widehat M).
\]
If $b_*>S+H_0/2$ the entire interval lies in (238), so the crude unnormalized bound $|\ell|\|w\|_2\le C\|w\|_2$ gives strong error after integration against $|g|$. Outside the support allowed by (241), $g$ and its weak derivative vanish almost everywhere. In (230) applied to $\chi|g||\ell|$ the zero-order term is thus bounded by $C\widehat M(\tau+R^{-1/2})$ up to the strong error, since $\int |g|(1+|g|)\,dQ\le C$ on a fixed disk. The radial gradient term is bounded by $C T^{-1}\widehat M$. The physical angular gradient costs
\[
 C R^{-1/2}\widehat M\left(\|\nabla_Qg\|_2+
     \tau^{-1}\|\nabla_QH_1\|_{L^2(dr\,dQ)}\right)
 \le C R^{-1/2}(1+\tau^{-1})\widehat M.
\]
This recovers (246). No global bound on an angular density of pressure has been inserted.

Now use the **bilinear** pairing of $-(\Delta+1)w$ with $R^{-1}\chi g e^{ir} f$. The upper boundary term is the one in (244), without its factor $-i/2$, up to (246). The angular contribution in the weak volume formula is bounded by $C R^{-1}(1+\tau^{-1})\widehat M$ because each angular gradient supplies $R^{-1/2}$ on the retained band. The high intervals cost a strong error in the radial and zeroth-order terms using the bounded $f$ and uniformly bounded radial $L^2$ norm of $f_r$. Elsewhere on the support of $g$, $\chi=1$ and replacing $(r/S)^2$ by one costs $C H_0\widehat M/S$ after integration. For $h\ge\pi/2$ replace only $w$, keeping $f$ unchanged, by $u=A\sin(\pi(r-a_*)/h)$ at radial $H^1$ cost $Ce$. On each such ray,
\[
 \begin{split}
 \int\big(u_r(e^{ir} f)_r-u e^{ir} f\big)\,dr
  &=-\frac{\pi}{h}A e^{ib_*}(1-\ell)
    +(\pi^2/h^2-1)\int u e^{ir}f\,dr,\\
 |(\pi^2/h^2-1)A|&\le C(e+R^{-1}\|w\|_2),\\
 |A\ell|&\le C(e+\tau(1+|g|)\widehat M).
 \end{split}
\]
At $h=\pi$ one has
\[
 -A e^{i(a_*+\pi)}
  = A e^{ia_*}
  =-\frac{2i}{\pi}\int_{0}^{\pi} A e^{i(a_*+t)}\sin t\,dt .
\]
For other lengths in the retained range Lipschitz dependence of both sides after rescaling gives error $C(e+R^{-1}\|w\|_2)$. The integral of $w-u$ in $P_{j+2}$ costs $Ce$ as well. For short rays apply the whole-norm estimate from §3. After multiplication by $g$ and integration all costs fit in $C\rho\widehat M$ up to the strong error. Therefore
\[
 \frac1R\int\chi g e^{ir'}\,d\beta=-2i\int gP_{j+2}\,dQ+
 O(\rho M_+)+\text{small error}.
\]
The multiplier from (244) gives $(-i/2)(-2i)=-1$, as required in (242). In particular conjugating a pressure factor here would change the conclusion.

### 7. Closing the tails under the two iterations

The bound (242) is homogeneous in the $H^1$ norm of $g$. Its support conditions for $g=\zeta^2\bar P_j$ hold without any open-set hypothesis on the radial threshold. Since $P_j=\theta_j(b_*)P_{j+2}+E_j$ with $\|E_j\|_2\le CR^{-1/2}M_+$ up to the additive error, expansion gives
\[
 \Re\int\zeta^2\bar P_jP_{j+2}
 \ \ge\ \int\zeta^2|P_j|^2-C R^{-1/2}M_+^2-\text{small error}.
\]
This uses $\theta_j(1-\theta_j)\ge0$. The modulus estimate and $m_j^2\ge\int_{r\ge S-jT}|w|^2dr$ then give (248), with the axial incident term absorbed by half the left square and a constant. In the oblique case $T u^2\ge c R^{.04}$ and the stronger integration-by-parts estimate applies. For the axial case the small frequency error in (247) is uniform up to $j=C_0J$.

Here is explicit accounting for the growth of the disks. A radius $1+C$ disk is covered by a fixed number of unit disks with centers at distance at most $C+3$ from the original center, independent of $S,R$ by bounded distortion in the patch. Increase each resulting radial index to $j+C'$ using monotonicity of the full slab mass. Thus an inequality with a fixed $M_+^2$ can be bounded at each step by a **constant** times the supremum of the corresponding unit-disk squared norms. Its iteration for $J$ steps has terminal term bounded by
\[
 (C R^{-a})^J e^{C' R^\gamma},\qquad a=.012,\ .09
 \quad\text{or later } .04 .
\]
It lies in $\mathcal E_\sharp$, and the sum of the additive errors is bounded by twice their uniform size. The total index increase is $O(J)$ and the angular expansion is $O(J\sqrt R)$ in physical length. The square root is taken once at the end, never stepwise on the additive error. The first iteration may start at any fixed multiple of $J$, so the second one and the uses of (239)–(240) are covered by first choosing this multiple large enough. A literal upper index of $1000J$ is immaterial because every estimate was proved at arbitrary fixed multipliers. With the original normalization one can use the weaker $\mathfrak e$ class for all additive errors after (245). With the second normalization from §2 one can use the stronger class throughout.

For clarity the label argument in §5.2 survives the low regularity of the input to (242). On a fixed square the $H^1$ norm of $\zeta\min(1,m_j/\sigma)\overline{(P_{j+2}-e^{i\Phi})}$ is bounded by $C R^{.05}/\sigma$ using (240) and the first iteration. Thus the area of $\{m_j>\sigma,\ m_{j+2}\le\sqrt{2\pi}/2\}$ tends to zero uniformly for fixed $\sigma$. For a fixed label set $n=m_j^{(1)}, m=m_{j+2}^{(1)}, c_*=\sqrt{2\pi}$. On $n>0$ the entire interval for this label has $\theta_{j+2}=1$, so in the differentiated ratio $s=n^2/m^2$ the weight $\theta_j^2-s$ is bounded by $C/T$ on that interval. On $n=0$ the weak derivative vanishes almost everywhere once $m$ is truncated below in the denominator. Consequently on $m>c_*/4$ the $L^2$ norm of $\nabla_Q s$ is at most $C/T$ on each fixed square.

From a set of area $b_0>0$ satisfying $m\ge c_*/2$, $s\ge v$ in a side-four square, one obtains the following more precise version of (253). For every fixed $\eta<\min(1/10,b_0/4)$,
\[
 \left|\{m<c_*/2\text{ or }s<v-C_\eta/T\}\cap E\right|
       \le 4\eta+o_\eta(1) .                                       \tag{K1}
\]
Take retained horizontal and vertical lines as in the original proof. The area $b_0$ ensures one retained horizontal through a starting point, not that every retained horizontal has one. On this line descent to $c_*/4$ would cost length at least $(c_*/4)^2/C_\eta$ between the two levels, all in the exceptional set except endpoints, because $v-C_\eta/T\ge s_0/4$ enforces $n>\sigma$ while $m\ge c_*/4$. This contradicts the retained-line error tending to zero. Except on length $o_\eta(1)$ the line therefore retains $m\ge c_*/2$ and provides starting points on retained verticals. Apply the same argument on those verticals. The continuous representatives and almost-everywhere absolute continuity on lines agree at their intersections since the original radial integrals are continuous at fixed geometry. This gives (K1). Its constants do not grow with the number of squares. Area is replenished at each overlap and only the threshold loses $C_\eta/T$ per step.

Upon reaching the pole one obtains more than half the square for a single label, contradicting disjointness under the half-turn. Stopping short of it yields (238)'s stronger penalty mechanism from §3.1 even at the lowest retained radial index, since the angular gain is $cR^{.734}$ versus depth $O(R^{.731})$. Thus the uniform $o(1)$ bound is valid for the entire required index range. In the last test $g=\zeta m_j e^{-i\Phi}$ the real part has the correct negative sign on $m_j>0$. The norm of this test is at most $C R^{.05}(M_++\text{small error})$, producing the last squared-mass contraction with $a=.04$. The same count as before gives the required error through (236). Conversion of room norms on these fixed-enlargement slabs uses $dx=R(r/S)^2dr\,dQ$ and only polynomial losses there.

**Outcome.** I do not find a fatal error in §4 or its repeated use with the stated exponents. The lower cutoff, the pre-quotient error convention and the restriction to occupied lengths in the pressure estimates are essential. The pointwise kernel formula on its singular ray should be read almost everywhere. These arguments give no control of a merely approximate far-field equality.

