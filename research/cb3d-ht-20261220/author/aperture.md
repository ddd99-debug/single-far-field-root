# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## A forbidden exponential range of radii for the half-turn crossing

### 1. Result and dependencies

Use the problem, conventions and hypotheses of §1 of [polar.md](polar.md), in particular the two smooth positive radial graphs $A,B$ exchanged by the half-turn about the incident axis, with transverse seams. Their size, inradius, slopes, seam geometry, number of rooms and all eigenvalue multiplicities can vary. In normalized units let $L$ be the maximum radius, $W$ the maximum radial gap and $\epsilon=1-\pi^2/W^2$. Exact equality of the actual columns for the coefficient-one plane implies $\epsilon>0$ by (P3)–(P4).

**Theorem.** For some numerical $\gamma>0$ and all sufficiently small positive $\epsilon$, any such exact equality requires
\[
                          \log L>\epsilon^{-\gamma}.                \tag{228}
\]
One may take $\gamma=10^{-7}$ in the estimates below. Consequently for every fixed $p>0$ there is $c_p>0$ such that the gap in physical units satisfies
\[
 k W_{\rm phys}>\pi+c_p\big((kL_{\rm phys})^{-p}
                         +|A_{\rm phys}|/L_{\rm phys}^3\big)         \tag{229}
\]
using also (P1). The logarithmic lower bound implied directly by (228) is stronger at sufficiently large size. This is still a necessary condition. It is not a uniform positive gap from $\pi$ independent of scale, and does not address all widths.

We use the estimates of [polar.md](polar.md) and give the rest of the argument here. The local pressure comparison and the two-label argument adapt [pressure-back-support.md](pressure-back-support.md). We include their proofs because the radial depths and number of iterations are now unbounded. The new support criterion uses low angular Dirichlet energy on a superlevel set of the radius. It provides a test for the **full** incident plane on a ball with an exponentially small missing fraction even though no regular chart of known size need exist. It also gives an exponential pressure bound outside the selected support. Analytic estimates for the oscillatory kernels will be used with smooth cutoffs of derivative growth $C^{n+1}(n!)^2$.

### 2. Contradiction scales and the two physical measures

To avoid conflict with the half-turn write $\mathscr R$ for it, and set
\[
 R=1/\epsilon\longrightarrow\infty,\qquad L\le e^{R^\gamma},
           \qquad J=\lfloor R^{.001}\rfloor .
\]
Decimal powers in this proof denote exact rationals. Write $b_*=\max(a,b)$ for the outer radius, $a_*=\min(a,b)$, $O=A\cup B$, $w_1=w$, $w_2=w\circ\mathscr R$, $w^\#=w_1+w_2$ with the zero extensions of [polar.md](polar.md). The two labels have disjoint supports up to their zero sets, and their sum occupies at most one interval on each ray, of length at most $W\le4$. Let $Z$ be the actual common exterior total extended by zero in $O$, $F^s=Z-e^{iz}$, $\beta=(\Delta+1)Z$ the outward pressure measure on the envelope. All these are the actual fields in (P2)–(P8). We have
\[
 \begin{split}
 &F^s(x)=-\int \frac{e^{i|x-x'|}}{4\pi |x-x'|}\,d\beta(x'),\\
 &\int\varphi\,d|\beta|\le
 C\int |w^\#|\big[(\Delta+1)\varphi\big]_+,\qquad
 \int\varphi\,d|\beta|\le
 C\int\left(|w^\#|\varphi+|\nabla w^\#||\nabla\varphi|\right)
 \quad(\varphi\ge0).
 \end{split}                                                       \tag{230}
\]
Indeed the convolution has the required distributional source and radiation condition, so their difference is a global outgoing homogeneous solution. For the inequalities apply the positive-part argument of (P10) to the absolute values of the real projections of both labels, then keep just the upper traces. Equivalently, $(\Delta+1)|w_i^{\rm real}|$ is nonnegative in the room by convex regularization and contributes the absolute conormal on each open face after extension. Smoothness from the actual material side at fixed geometry removes seam terms by tubes. The same argument uses the imaginary projection. The second inequality holds also for compactly supported nonnegative $H^1$ tests where used by the trace theorem at fixed geometry.

By (P2)–(P4), (230) and Cauchy–Schwarz,
\[
     \|w^\#\|_{H^1}+\|\beta\|_{\rm TV}+\sup |F^s|
                                          \le \exp(C R^\gamma).     \tag{231}
\]
For the supremum, distances at least one use variation. For shorter distances use the first inequality with a fixed cutoff supported through distance two times $(|x-x'|^2+\iota^2)^{-1/2}$. The Laplacian of the latter is nonpositive. Take $\iota\downarrow0$ and use local square integrability of the Newton kernel. This also gives the **local** bound with the room $L^2$ norm on a ball of radius two. All trace identities can alternatively be used almost everywhere.

We use $\mathfrak e$ for a quantity bounded by $C\exp(-cR^{.0001})$ with constants uniform over the stated sets. It can absorb factors $\exp(C'R^\gamma)$ and any fixed polynomial. All iterations below add errors with geometrically decreasing weights, or use a strict slack in the exponent. No unbounded iteration takes successive square roots of $\mathfrak e$.

### 3. Choosing a support by angular energy

Let $u(\omega)=|\omega+e_3|$. At a radius $s$ use the ordinary spherical metric multiplied by $s^2$. Call $(s,\theta)$ eligible if the superlevel set
\[
       \{b_*\ge s\}\cap\{\omega:\ s|\omega-\theta|\le R^{.49}\}
\]
supports a nonzero $H^1$ function, zero almost everywhere off this set, with Rayleigh quotient in this metric at most $R^{-.94}$. Use the integral of the squared gradient divided by the integral of the square. Restrict radii to $c_0R\le s\le L$ for a sufficiently small fixed $c_0>0$.

There is an eligible pair with $s\ge 10c_0R$ and $u(\theta)\le C/\sqrt R$. To see this, (P2) places a fixed fraction of the weighted mass $N$ in that angular region at radii at least $cR$. Localize there with a slightly larger smooth angular cutoff with gradient at most $C\sqrt R$, and a smooth partition in dyadic radial scales $s$ supported on $s\le r\le4s$, with bounded overlap and sum of squares bounded below on $r\ge cR$. Only scales $s\ge cR/4$ are needed, changing the cutoff below $cR$ if necessary. Further localize for each $s$ to spherical disks of physical radius $R^{.49}$ at that scale, with bounded overlap, sum of squares bounded below and physical first derivatives $O(R^{-.49})$. Such cutoffs are obtained from a maximal separated net. For each product cutoff $\zeta$ take
\[
             g(\omega)=\left(\int|\zeta|^2 r^3 |w|^2\,dr\right)^{1/2}.
\]
These functions have total squared norm in $d\omega$ at least $cN$. The sum of their squared gradient norms with each angular gradient divided by its own $s$, integrated in $d\omega$, is at most
\[
 C\left(D+R^{-.98} N+R^{-1}N\right)
                              \le C' R^{-.98} N .
\]
Here $D$ is the angular energy in (P3), and differentiating the radial norm is bounded by the norm of the derivative. The area factor $s^2$ cancels in each individual Rayleigh quotient. Selection and $b_*\ge r$ on the contributing intervals give the assertion.

Choose an eligible pair $(S,\omega_0)$ maximizing
\[
                            s e^{-R^{.2} u(\theta)}.               \tag{232}
\]
At each fixed geometry the permitted set is compact by strong $L^2$ compactness and weak lower semicontinuity on the unit sphere, using normalized functions and inclusion of the equality set at the superlevel. By the preceding selection, reducing $c_0$ if needed,
\[
      S\ge 5c_0 R,\qquad u_0=u(\omega_0)\le 2 R^{-.2+\gamma}.
                                                                    \tag{233}
\]

#### 3.1. A region of negligible pressure

Put
\[
              \mathcal L(x)=\log(r/S)-R^{.2}(u(\omega)-u_0).
\]
Uniformly for $r\ge S/2$ and $r\mathcal L(x)\ge R^{.70}$, the room norm on a fixed physical ball around $x$ is $\mathfrak e$. The pressure variation there, and even its integral against the local Newton kernel, are $\mathfrak e$ as well.

Indeed use concentric balls from radius $R^{.48}$ down to radius four about $x$, in $J$ steps. The assertion is immediate far outside the housing. Otherwise, throughout the largest ball every angular slice at radius $s$ is in the disk of the eligibility criterion centered at $\omega$ at that radius, and $s\exp(-R^{.2} u(\omega))$ strictly exceeds the maximum in (232). Here $s=r+O(R^{.48})$, and if $s>L$ there are no room points. Multiply $w^\#$ by a smooth cutoff $\zeta$ supported on one ball and one on the next smaller, with derivative $O(J R^{-.48})$. Put $U=r' w^\#$ in the running radial variable $r'$. Testing the radial equation with $\zeta^2\bar U$ gives
\[
 \int\left(|(\zeta U)_{r'}|^2-\lambda_0|\zeta U|^2
                +(r')^{-2}|\nabla_\omega(\zeta U)|^2\right)
      =\int(R^{-1}\zeta^2+|\nabla_x\zeta|^2)|U|^2 ,
           \qquad \lambda_0=\pi^2/W^2 .                             \tag{234}
\]
Integrals use $dr'\,d\omega$. The radial difference integrates to a nonnegative number by the interval inequality. The angular term is at least $R^{-.94}\|\zeta U\|_2^2$ by ineligibility at every slice. Thus the squared mass contracts by $C R^{.94}(R^{-1}+J^2 R^{-.96})\le C R^{-.018}$. After $J$ steps use (231), then (230) as for (231). Enlarging the final fixed radius costs nothing in this proof. Covering by such balls uses at most $\exp(CR^\gamma)$ balls. In particular the indicated part of $\beta$ can be omitted from (230) with a uniform $\mathfrak e$ error, including at the kernel singularity.

#### 3.2. The measured illumination on a small ball

The low Rayleigh quotient at the winning pair has another consequence. In the metric at $S$, there is a disk of radius $c R^{.37}$ within distance $2R^{.49}$ of the winning center such that the area fraction of $\{b_*<S\}$ on the disk is $\mathfrak e$. Indeed cover the support disk by squares of side $R^{.37}$ in a uniformly comparable conformal chart, with bounded overlap and a fixed enlargement allowed. One square has positive mass of the eligible function and quotient at most $C R^{-.94}$. After rescaling the square to unit size and normalizing the function to unit $L^2$ norm there, its gradient norm is at most $C R^{-.10}$. Its mean therefore has modulus at least $1/2$ for large $R$. For a mean-zero function $f$ on the unit square we use
\[
                    \|f\|_p\le C\sqrt p\,\|\nabla f\|_2,\qquad p\ge2 .
\]
For completeness the pointwise bound by the convolution of $|\nabla f|$ with $C|x|^{-1}$ cut off at distance two follows by integrating on segments from $x$ to all points of the square and changing variables on each segment. At fractional parameter $t$ the Jacobian costs $t^{-2}$ and the length factor is bounded by two, with $t\ge |x-y|/2$. Young's inequality uses exponent $2p/(p+2)$ for the kernel, giving the displayed bound. Approximation treats $H^1$. Apply this to the deviation from the mean with $p=R^{.01}$. The zero set has fraction $\mathfrak e$, proving the disk assertion.

Choose $x_0$ on its central ray at radius $S-R^{.41}$, and a normalized nonnegative smooth bump $\psi$ in the ball of radius $c'R^{.37}$ there. Take a product bump in a smaller cube, with fixed rescaled profile of derivative bounds $C^{n+1}(n!)^2$. Such bumps can use $\exp[-1/(1-t^2)]$ on $|t|<1$ extended by zero. Cauchy estimates in disks of radius a small constant times the endpoint distance $h$ give $C^{n+1}n! h^{-n}e^{-c/h}$, which implies the bounds. Almost all the ball up to fraction $\mathfrak e$ lies in $O$, by angular projection and the short radial length. There $F^s=-e^{iz}$. From (231) we obtain
\[
                   \int\psi(x)e^{-iz}F^s(x)\,dx=-1+\mathfrak e.    \tag{235}
\]

We record precisely the sources that can contribute to (235). Up to $\mathfrak e$, they have
\[
        |r'-S|\le 3R^{.72},\qquad S|\omega'-\omega_0|\le R^{.526}.
                                                                    \tag{236}
\]
To justify the angular localization, let $d_0=|x'-x_0|$, $n=(x'-x_0)/d_0$. If $d_0\le R^{.49}$ (236) follows at once. If $d_0>R^{.49}$ and $|n+e_3|\ge R^{-.29}$, the phase $|x-x'|-z$ on the bump has gradient of size at least $c|n+e_3|$ for $d_0\ge R^{.67}$, but this direct assertion need not hold just above $R^{.49}$. Use instead
\[
                 |n+e_3|\ge R^{-.29}+C R^{.37}/d_0                 \tag{237}
\]
for the nonstationary case. Differentiate along the gradient direction at the center. In coordinates scaled by the bump side the first derivative is bounded below by $c R^{.37}|n+e_3|$, and all its derivatives are bounded relative to this quantity by $C^{j+1}j!$, by the distance formula and (237). The rescaled distance amplitude has the same analytic bounds with a prefactor $C/d_0$. Integration by parts gives $\mathfrak e$.

Here and below we use the following elementary quantitative rule. On a fixed interval, if a real phase derivative has magnitude at least $D_0$ and its derivatives after division by a comparable constant have analytic bounds $C^{j+1}j!$, then the reciprocal has the same bounds times $D_0^{-1}$ by the geometric Taylor series. With a compactly supported amplitude of bounds $A C^{j+1}(j!)^2$, $n$ integrations by parts cost at most $A C_1^{n+1}((2n)!)^2 D_0^{-n}$. Indeed each step differentiates a product after multiplying by a reciprocal. After $n$ steps each term has $n$ derivatives distributed over at most $n+1$ factors, with at most $(n+1)!$ terms when counted before combining. Their factorial products are bounded by $(n!)^2$. This proves the stated weaker estimate. Choosing $n=J$ suffices whenever $D_0\ge c R^{.02}$, with bounded or polynomial prefactors. This also applies on slices, with Fubini in the remaining variables.

If (237) fails and $d_0\le R^{.72}$ then $S|\omega'-\omega_0|\le C(R^{.49}+R^{.37}+d_0(u_0+R^{-.29}))$, proving (236). For $d_0>R^{.72}$ with (237) false, $r'\ge S+c d_0$ because the two directions are close to the backward pole. Replacing $n$ by $-e_3$ can only move the direction of $x_0-d_0e_3$ closer to that pole than the direction of $x_0$. Restoring $n$ therefore gives
\[
 u(\omega')-u_0\le C R^{.49}/S+C R^{-.29}d_0/r'.
\]
Together with $\log(r'/S)\ge c'd_0/r'$ this gives $r'\mathcal L(x')\ge R^{.70}$, since $R^{.69}/S=o(d_0/r')$ in this range. Section 3.1 removes these sources. Combining the cases and using (231) proves (236).

### 4. A local transfer estimate on the winning patch

Take
\[
 \begin{array}{lll}
  u_0\ge R^{-.45}: & T=R^{.94} &\text{(oblique case)},\\
  u_0< R^{-.45}: & T=R^{.73} &\text{(axial case)}.
 \end{array}
\]
Use $dQ=S^2d\omega/R$ and $\nabla_Q=(\sqrt R/S)\nabla_\omega$, so unit disks have physical radius $\sqrt R$ at $S$. We work throughout the patch $S|\omega-\omega_0|\le 10 R^{.536}$. The constants 10 and other fixed patch factors can be increased in the estimates. In the first case $u(\omega)\ge u_0/2$ and in the second $u(\omega)\le2 R^{-.45}$. Throughout this patch, at radii $r'\ge S$,
\[
             r'-S\ge R^{.737}\quad\Longrightarrow\quad
                                 r'\mathcal L(x')\ge R^{.70}         \tag{238}
\]
for large $R$. Indeed $\log(r'/S)\ge (r'-S)/r'$ and the log penalty is at most $10R^{.736}/S$. Section 3.1 then applies. The tiny difference in the powers suffices since the argument is asymptotic.

We use a fixed nonnegative normalized Gevrey bump $\eta$ supported in $(0,1)$ as in §3.2. For $1\le j\le 1000J$ put
\[
 \eta_j(r)=T^{-1}\eta((S-r)/T-j-3),\qquad
 A_j(\omega)=\int\eta_j(r)e^{ir} F^s(r\omega)\,dr .
\]
Let $0\le\theta_j\le1$ be a smooth increasing radial cutoff equal to one above $S-jT$ and zero below $S-(j+1)T$, with derivative bounded by $C/T$. Define
\[
       m_j=\|\theta_j w^\#\|_{L^2(dr)},\quad
       P_j=\pi^{-1}\int e^{ir}\theta_j w^\#\,dr,\qquad
 M_{m,j}^2=\int_{D_m}\int_{r\ge S-jT}|w^\#|^2\,dr\,dQ.
\]
Here $D_m$ denotes any disk of radius $m$ in the scaled metric contained with the stated enlargements in the patch. Labels on $m_j$ mean using one field $w_1$ or $w_2$. Only bounded-diameter disks are needed in local comparisons. We use $M_+$ to allow a fixed increase of the disk radius and of $j$, both by numerical constants. The estimates will be iterated by taking suprema over disks, not by letting a local constant depend on the number of iterations. One can always replace a larger fixed disk norm by a fixed multiple of the supremum over unit disks with centers there or within two units. The numerical factor 1000 in the index range can be replaced by any larger fixed constant as needed. Terms above (238) cost $\mathfrak e$ in all such estimates. For norms of $w^\#$ and its first derivatives at these high radii this follows from §3.1, testing the equation with a squared unit cutoff for the gradient, and (231) for volume factors. Thus no use is made of $r\asymp S$ outside the retained radial range.

#### 4.1. Local room estimates

For each label or the sum, denoted by $v$, (234) with enlarged cutoffs gives
\[
 \begin{split}
 &\int_{D_m}\int_{r\ge S-jT}(|v|^2+|v_r|^2+|\nabla_Q v|^2)
                                      \,dr\,dQ\le C M_+^2+\mathfrak e,\\
 &e(\omega)^2=\int_{\rm interval}(|v_r|^2-\lambda_0 |v|^2)\,dr
       \ge0,\qquad \int_{\rm active} e^2\,dQ\le C R^{-1}M_+^2+\mathfrak e .
 \end{split}                                                       \tag{239}
\]
Active here means that the occupied interval meets $r\ge S-jT$ on the disk. Include the whole such interval by taking the cutoff one with an extra margin of four. The angular gradient of the cutoff in physical length costs $C/\sqrt R$, and the radial derivative costs $C/T$. In (234) use $r\asymp S$ on the retained portion. To replace $r v$ by $v$ in the radial deficit, $\int |(r v)_r|^2=\int r^2|v_r|^2$ on a whole interval, and $r^2=b_*^2+O(S)$ there. The error after division by $b_*^2$ is at most $C/S$ times the local radial mass and energy; $S\ge cR$. This proves both estimates.

Consequently $m_j,P_j$ and the individual label norms have $H^1_Q$ norm bounded by $C M_++\mathfrak e$ on the disk. The support length is at most four, also for angular weak derivatives on almost every ray after zero extension. We have
\[
 \begin{split}
 &\big\|\,|P_j|-m_j/\sqrt{2\pi}\,\big\|_2+
       \|P_j-\theta_j(b_*)P_{j+2}\|_2
                     \le C R^{-1/2}M_++\mathfrak e,\\
 &\|m_j\|_\infty\le C M_++\mathfrak e .
 \end{split}                                                       \tag{240}
\]
For the first line, on an interval of length $h\ge\pi/2$ project onto $A\sin(\pi(r-a_*)/h)$. The orthogonal error in $H^1(dr)$ is at most $Ce$ by the second eigenvalue. Also $(W-h)\|v\|_2^2\le C e^2$ and $W-\pi=O(R^{-1})$. At $h=\pi$ the ratio of the modulus of the first-sine integral against $e^{ir}/\pi$ to its radial norm is $1/\sqrt{2\pi}$, with Lipschitz dependence on $h$ in this range. On shorter intervals the entire norm is at most $C e$. Freezing $\theta_j$ on the interval costs $C/T$ times the norm, and $\theta_{j+2}=1$ on any contributing interval.

For the second line the equation tested radially by $\theta_j^2\overline{r v}$ gives, writing $m_j$ for the corresponding norm,
\[
 -\tfrac12\Delta_Q m_j^2
 \le \frac R{S^2}\int(R^{-1}\theta_j^2+|\theta_j'|^2)r^2 |v|^2\,dr .
\]
Indeed integration by parts produces the angular Laplacian and a nonnegative angular energy; apply radial Poincaré as in (234). The right side has $L^2_Q$ norm $\le C M_+^2+\mathfrak e$ on a fixed enlarged disk. For $r\le2S$ use $m_{j+2}^2$ and the $H^1$ to $L^4$ bound. At higher radii the same bound follows with an extra $(L/S)^2$ absorbed by §3.1. In uniformly comparable conformal coordinates on fixed disks subtract the logarithmic potential of the cut-off right side for $-\Delta$; it is bounded by its $L^2$ norm times a numerical constant. Apply the subharmonic mean inequality to the remainder, proving (240).

#### 4.2. Averaging the Green kernel

Set $\zeta_0=.004$ in the oblique case and $\zeta_0=.010$ in the axial case. Put $H_0=T R^{\zeta_0}$. Thus $jT=o(H_0)$, $R^{.737}=o(H_0)$ and $H_0=o(S)$. In the following estimates for a unit-size angular test $g$, the assumptions are
\[
      \|g\|_{H^1_Q}=1,\quad \operatorname{supp}g\subset D_m,\quad
        g=0\ \text{a.e. where}\ b_*<S-(j+1)T .                     \tag{241}
\]
No regularity of the boundary of this last set is used. We claim
\[
 \left|\int g(A_j+P_{j+2})\,dQ\right|\le C \rho M_+ +\mathfrak e,
 \qquad
 \rho=R^{-.012}\ \text{(oblique)},\quad \rho=R^{-.09}\ \text{(axial)} .
                                                                    \tag{242}
\]
We supply the details of the kernel and of the sign in this assertion.

Write
\[
 K_j(\omega,x')=\int\frac{\eta_j(r)e^{i(r+|r\omega-x'|)}}
                                      {4\pi |r\omega-x'|}\,dr .
\]
For $\omega$ in the test disk, sources with $|r'-S|>H_0$ give only $\mathfrak e$ after integration against the pressure. In fact let $d_1=|x'-r\omega|$ and $n=(x'-r\omega)/d_1$. On the averaging interval $d_1\ge H_0/2$. If $|n-\omega|\le c R^{-.2}$ anywhere there, then $r'\ge S+c' d_1$, $|\omega'-\omega|\le C c R^{-.2}d_1/r'$. By the patch size, $R^{.2}|\omega-\omega_0|\le C R^{.736}/S$. Hence
\[
       \log(r'/S)-R^{.2}(u(\omega')-u_0)\ge c''d_1/r'
\]
for sufficiently small $c$, since $R^{.736}/S=o(d_1/r')$. These sources are negligible by §3.1. Otherwise the phase derivative $D_1=1-n\cdot\omega\ge cR^{-.4}$ and the integration rule after (237) applies on scale $T$.

Here is a useful uniform derivative check. On a piece where $d_1\asymp D$, the phase derivative and its reciprocal have analytic derivative bounds on scale $D$ relative to their own size whenever $D_1>0$. Indeed
\[
 \partial_r D_1=\{1-(n\cdot\omega)^2\}/d_1
                 = D_1(1+n\cdot\omega)/d_1 .
\]
The factor multiplying $D_1$ extends to disks of radius $cD$ with bound $C/D$ by the explicit square root, so the claim follows by integration and Cauchy's estimate. In particular over the shorter scale $T$ in the remote case $D_1$ is comparable to its central value. The variation bounds (231) pay for the discarded terms.

For $|r'-S|\le 2H_0$ put $v_0=S|\omega-\omega'|$. There is a nonnegative radial kernel $k_0$ with
\[
 \begin{split}
 |K_j|&\le k_0(v_0)+\mathfrak e,\qquad
           \operatorname{supp}k_0\subset[0,\sqrt T R^{\zeta_0+.015}],\\
 \int_0^\infty v_0^i k_0(v_0)v_0\,dv_0
        &\le C T^{i/2} R^{(2+i)\zeta_0}(\log R)^2,\qquad i=0,1 .
 \end{split}                                                       \tag{243}
\]
For $v_0\le\sqrt T R^{\zeta_0}$ bound absolutely by $C T^{-1}(1+\log_+(T/v_0))$ since $d_1^2=(r-r')^2+(rr'/S^2)v_0^2$. For $\sqrt T R^{\zeta_0}<v_0\le 10H_0$, $D_1\ge c v_0^2/d_1^2$ by the transverse component. Use a smooth dyadic decomposition $d_1\asymp D$ on the interval, with fixed Gevrey profiles of the type above, scale $\min(D,T)$. Each piece has length at most $C\min(D,T)$, since $|r-r'|\le d_1$. The nonstationarity parameter is at least
\[
       c\min(D,T)v_0^2/D^2\ \ge\ c' v_0^2/(T R^{2\zeta_0}).
\]
Derivatives of the distance cutoffs obey the same factorial bounds on that scale by composition with the analytic scaled distance. Explicitly the order-$n$ Taylor coefficients of the inner increment are bounded by $C^n$; in a composition with the outer Taylor coefficients bounded by $C^{j+1}j!$, summing over ordered decompositions of $n$ gives at most $C_1^{n+1}n!$ before multiplying by $n!$. Dyadic cutoffs can be formed by differences of dilates of a cumulative bump. Thus four integrations give a bound $C T^{-1}(1+\log R)(T R^{2\zeta_0}/v_0^2)^4$. Past the specified support use $J$ integrations, since the parameter is at least $cR^{.03}$. For $v_0>10H_0$ the derivative is bounded below by a numerical constant from $r-r'\cos\angle(\omega,\omega')\ge r-r'$ and $d_1\ge(1-o(1))v_0$, giving $\mathfrak e$ directly. The stated moments follow by integration. The kernel support in physical scale is $o(\sqrt R)$ in both cases.

Define $\mathcal K g=r'^2\int K_j(\omega,r'\omega')g(\omega)d\omega$ at a fixed retained radius. Integrating in distance on the sphere gives
\[
 \begin{split}
  \mathcal K 1
   &=\int \eta_j(r)e^{ir}\frac{r'}{2ir}
                (e^{i(r+r')}-e^{i|r-r'|})\,dr\\
   &=\frac{i}{2} e^{ir'}\int_{r<r'}\eta_j(r)\,dr
                      +O(H_0/S+T^{-1}).
 \end{split}
\]
The oscillatory terms here have phase derivative two; the bound includes the endpoint at $r=r'$. For the error in replacing $\mathcal K g$ by $g(\omega')\mathcal K1$, (243) gives the majorant
\[
    B_g(\omega')=C S^2\int k_0(S|\omega-\omega'|)
                        |g(\omega)-g(\omega')|\,d\omega
\]
up to $\mathfrak e(1+|g(\omega')|)$. It is supported in a fixed enlarged disk and obeys
\[
 \|B_g\|_2\le C(\log R)^2 R^{3\zeta_0}\sqrt{T/R},\qquad
 \|\nabla_Q B_g\|_2\le C(\log R)^2 R^{2\zeta_0}.
\]
For the first, use the intermediate points of the short spherical arc to integrate the derivative of $g$. Starting from uniform initial point and uniform orientation, each intermediate point is uniformly distributed. Thus Minkowski and the first moment in (243) give the estimate. For the second, rotating both variables by the same small rotation preserves the kernel, so a difference quotient is bounded using the two differences of $g$ and the zeroth moment. Use the three infinitesimal rotations, whose squared derivatives sum to the squared spherical gradient, scaled by $\sqrt R/S$. Approximation gives both assertions for $H^1$ tests.

Insert a smooth radial cutoff equal to one on $|r'-S|\le H_0$ and zero outside twice this interval. In the pairing with (230), $\mathcal K$ has prefactor $-S^2/(Rr'^2)$. By the second inequality in (230) with the cutoff times $B_g$ the resulting error is at most
\[
       C M_+\left(\|B_g\|_2+R^{-1/2}\|\nabla_Q B_g\|_2\right)+\mathfrak e,
\]
**provided the lower radial cutoff is also localized**. Indeed for large $j$ the lower part of $|r'-S|\le 2H_0$ could extend more than a fixed number of $T$ below the testing slab. For $r'< S-(j+6)T$ the phase derivative is at least one since $r>r'$, and the distance is at least $2T$. Such sources give $\mathfrak e$ by the same integrations. Use an additional lower cutoff vanishing below $S-(j+7)T$ and one from $S-(j+6)T$ upwards, with derivative $\le C/T$. Now (239) applies with fixed enlargements, and the radial length occupied by the room is at most four, including for its gradient almost everywhere. The bound follows by Cauchy–Schwarz and $dx/R=(r'/S)^2 dr'\,dQ$. Errors multiplying $|g|$ have the corresponding estimate using $|g|$ in (230), and the uniform error uses (231). All these estimates cost at most $C\rho M_++\mathfrak e$.

At $r'=b_*$ with $g\ne0$, the cumulative integral in $\mathcal K1$ is one by (241). Since $b_*$ above $S+H_0$ in this patch contributes only $\mathfrak e$, we get
\[
   \int g A_j\,dQ
       =-\frac{i}{2R}\int \chi(r')e^{ir'}g(\omega')\,d\beta
                                      +O(\rho M_+)+\mathfrak e .     \tag{244}
\]
Here $\chi$ denotes the two radial cutoffs just described. For clarity, omission of any upper tail multiplied by an $H^1_Q$ test is justified by (230) with an enlarged radial cutoff and $|g|$, using (238) and the local gradient bound there. No estimate of $\|g\|_\infty$ is needed. At fixed geometry the open graph conormals have absolutely continuous angular projections, so almost everywhere angular formulas suffice.

#### 4.3. Extracting the upper conormal

Use $\widehat M=M_++e^{-R^{.0002}}$, increasing $M_+$ by an allowed $\mathfrak e$ if needed so all norm estimates in (239) for the retained band hold with right side $C\widehat M$ after taking norms (and with $C R^{-1/2}\widehat M$ for $e$). This avoids dividing an additive error by a small norm. Put
\[
 H_1=\chi w^\#/\widehat M,\quad a_1=\|H_1\|_{L^2(dr)},\quad
 \tau=R^{-1/4},\quad B_1=1+|g|,\quad c_W=\frac{\pi}{2\sqrt{2W}},
\]
\[
 f(r,\omega)=\frac{c_W\int_0^r |H_1(t,\omega)|\,dt}{\tau B_1+a_1},
 \qquad \ell=1-\frac{c_W\int_0^\infty |H_1(t,\omega)|\,dt}{\tau B_1+a_1}.
\]
At the endpoints $f$ equals zero and $1-\ell$ respectively. Differentiation of the quotients gives
\[
 \begin{split}
 |f|+|\ell|+\|f_r\|_{L^2(dr)}&\le C,\\
 |g|(|\nabla_Q f|+|\nabla_Q\ell|)
     &\le C(\tau^{-1}\|\nabla_Q H_1\|_{L^2(dr)}+|\nabla_Q g|).
 \end{split}                                                       \tag{245}
\]
The interval length and Cauchy–Schwarz give the first line and the numerator derivative estimate in the second. Use $|g|/(\tau B_1+a_1)\le1/\tau$. The differentiated integrands vanish off the interval almost everywhere. Thus products $gf, |g||\ell|$ with radial cutoffs are legitimate $H^1$ tests. One can first bound $g$ by truncation and pass to the limit using the displayed estimates. Traces agree with the stated endpoint values by the graph property and the absolutely continuous radial representatives at fixed geometry.

For rays with $g\ne0$ and $b_*\le S+H_0/2$, $\chi=1$ on the whole occupied interval, and
\[
              |\ell|a_1\le C(\tau B_1+e/\widehat M).
\]
Indeed for a pure first sine of length $W$ its $L^2$ norm equals $c_W$ times its $L^1$ norm. For longer intervals in the sense $h\ge\pi/2$ the error is bounded by $C(e+(W-h)\|v\|_2)$ before normalization, using (239)–(240); on short intervals the whole norm is $O(e)$. If $b_*>S+H_0/2$, the entire interval is in the negligible region (238) for large $R$. Use the crude mass bound $C\|w^\#\|_{L^2(dr)}$ there before normalization. It costs $\mathfrak e$ in the integral by Cauchy–Schwarz. Applying (230) to $\chi |g||\ell|$ using (245), we obtain
\[
   \frac1R\int\chi |g||\ell|\,d|\beta|
       \le C\widehat M(\tau+R^{-1/2}+T^{-1}+R^{-1/2}\tau^{-1})+
                  \mathfrak e .                                    \tag{246}
\]
For the gradient estimate use (239) and $\|\nabla_Q H_1\|_2\le C$ on the retained disk, with angular conversion $O(R^{-1/2})$. The integral of $|g|B_1$ on the fixed disk is bounded.

Pair $-(\Delta+1)w^\#$ with $R^{-1}\chi g e^{ir} f$ by the bilinear distribution pairing. At the lower endpoint the test vanishes, while at the upper endpoint the outward derivative of the room is precisely the pressure of the envelope in the same direction. Thus the left side differs from the conormal integral divided by $R$ in (244) by the error (246). The angular gradient contribution to the weak pairing costs at most $C R^{-1}\tau^{-1}\widehat M$ by (239), (245), the interval length and $|\nabla_Q g|$ having $L^2$ norm at most one. The radial term on the nonnegligible intervals is
\[
  \int g\int (r/S)^2
      \big[w^\#_r(e^{ir} f)_r-w^\# e^{ir} f\big]\,dr\,dQ .
\]
Higher intervals with $b_*>S+H_0/2$ cost $\mathfrak e$ here even with the radial cutoff derivatives, by (238) and the uniform radial norms of $f,f_r$ on bounded intervals. The first factor $(r/S)^2$ can be replaced by one at cost $C(H_0/S)\widehat M+\mathfrak e$. Keep $f$ fixed and replace the field on $h\ge\pi/2$ by the first sine from (240), at cost $C e$ on that ray. Integration by parts gives
\[
      -\frac{\pi}h A e^{i b_*}(1-\ell)
        +O\big(|\pi^2/h^2-1||A|\big).
\]
The error is bounded by $C(e+R^{-1}\|w^\#\|_{L^2(dr)})$. Dropping $\ell$ costs $C(e+\tau B_1\widehat M)$. At $h=\pi$,
\[
   -e^{i(a_*+\pi)}
       =-\frac{2i}{\pi}\int_0^\pi e^{i(a_*+s)}\sin s\,ds .
\]
Use Lipschitz dependence on $h$ as in (240). Since $\theta_{j+2}$ is one throughout every contributing interval on the support of $g$, this gives
\[
     R^{-1}\int \chi e^{ir}g\,d\beta
                 = -2i\int g P_{j+2}\,dQ +O(\rho M_+)+\mathfrak e .
\]
Short intervals obey the error estimate by (239). Substitution in (244) proves (242), including the minus sign for the incident cancellation.

### 5. Testing both labels

#### 5.1. Uniform bounds on the radial slabs

Wherever $m_j>0$ the whole averaging interval is inside $O$. Therefore
\[
  A_j=-\int\eta_j(r)e^{i(1+\omega_3)r}dr
     =\begin{cases}
       \mathfrak e,& u_0\ge R^{-.45},\\
       -e^{i\Phi}+O(R^{-.16}),& u_0<R^{-.45},\qquad
                        \Phi=S(1+\omega_3).
      \end{cases}                                                  \tag{247}
\]
In the first line $T(1+\omega_3)=T u^2/2\ge c R^{.04}$, so the integration rule applies. In the second line $(j+4)T u^2\le C R^{-.169}$ and $|\nabla_Q\Phi|\le C R^{.05}$.

Use (242) by homogeneity with $g=\zeta^2\overline{P_j}$, where $\zeta$ is one on the testing disk with a fixed smooth taper in a slightly larger disk. This test vanishes off the required set and its $H^1_Q$ norm is at most $C M_++\mathfrak e$. By (240) and $0\le\theta_j\le1$,
\[
 \Re\int\zeta^2\overline{P_j}P_{j+2}\,dQ
            \ge\|\zeta P_j\|_2^2-C R^{-1/2}M_+^2-\mathfrak e .
\]
The norm on the right controls $M_{m,j}$ up to a fixed factor and $C R^{-1/2}M_++\mathfrak e$. In the axial case absorb the incident term by half the square plus a constant. This yields
\[
      M_{m,j}^2\le
       \begin{cases}
         C R^{-.012} M_+^2+\mathfrak e,&\text{oblique},\\
         C_m+C R^{-.09} M_+^2+\mathfrak e,&\text{axial}.
       \end{cases}                                                 \tag{248}
\]
For a unit disk use the supremum of unit disk norms in its fixed enlargement as explained above. Iterate $J$ times. The angular enlargement in physical length is $O(J\sqrt R)=o(R^{.536})$ and the index increases by at most $C J$. Start with any $1\le j\le C_0 J$ for fixed $C_0$, allowing the larger fixed index factor for (239)–(247). The last norm is bounded by $\exp(CR^\gamma)$ by (231), whereas the multiplier is bounded by $(C R^{-.012})^J$. Hence on the patch of radius $8 R^{.536}$ all such $M_{m,j}$ are $\mathfrak e$ in the oblique case, and bounded by constants in the axial case, uniformly for fixed disk sizes. The same is true for the local supremum of $m_j,|P_j|$ by (240).

#### 5.2. Locking the two labels in the axial case

Use planar conformal coordinates for the metric of $dQ$ centered on the pole $-e_3$, with $\mathscr R$ represented by negation. These are stereographic coordinates rescaled to have unit metric factor at the pole. On the patch the metric factors tend uniformly to one, including along the segment to the pole, by (233). All area estimates in this subsection can thus use planar area on fixed squares.

For fixed $\sigma>0$ and each square $E$ of side four in the patch,
\[
       \int_{E\cap\{m_j>\sigma\}}|P_{j+2}-e^{i\Phi}|^2\,dQ
                                  \le C R^{-.04}\sigma^{-1}
                              \quad (0<\sigma\le1).                \tag{249}
\]
Indeed take $g=\zeta\min(1,m_j/\sigma)\overline{(P_{j+2}-e^{i\Phi})}$ with a nonnegative cutoff equal to one on the square. Its norm in (242) is at most $C R^{.05}/\sigma$ by the preceding bounds and (247). The incident error in (247) is smaller. With $c_*=\sqrt{2\pi}$, (240) and (249) imply
\[
             |\{m_j>\sigma,\ m_{j+2}\le c_*/2\}\cap E|=o(1)         \tag{250}
\]
uniformly for fixed $\sigma$, since either the modulus approximation in (240) fails by at least $1/4$, or the absolute error in (249) does.

Fix one of the two labels and write $n=m_j^{(1)}$, $m=m_{j+2}^{(1)}$ for it, relabeling if necessary. Where $n>0$ these equal the two full norms by disjointness. Let $s=n^2/m^2$ on $m>c_*/8$, extending by truncating the denominator from below. We have the estimate
\[
       |\nabla_Q s|\le
          \frac{C}{T m}\,
           \|\nabla_Q w_1\|_{L^2(r\ge S-(j+3)T)}
                  \quad\text{a.e. on }m>c_*/4 .                    \tag{251}
\]
Where $n>0$, $\theta_{j+2}=1$ on the whole interval. Then the derivative of the ratio is
\[
     \frac{2}{m^2}\Re\int
             (\theta_j^2-n^2/m^2)\bar w_1\nabla_Q w_1\,dr .
\]
The parenthesis is at most $C/T$ in modulus on this interval by its length and the cutoff derivative. On $n=0$ the weak derivative vanishes almost everywhere. Notice that (251) never differentiates the wall locations.

We prove uniform $M_{m,j}=o(1)$ on fixed disks with centers within $2R^{.529}$ of the winner in physical angular length. Otherwise the local supremum bound, a fixed finite covering and disjointness yield one label, a square of side four in that region up to a fixed enlargement, and constants $s_0,b_0>0$ such that on a subsequence
\[
                    |\{m\ge c_*/2,\ s\ge s_0\}\cap E|\ge b_0 .    \tag{252}
\]
Indeed $m_j$ is bounded below on a subset of fixed positive area for one label and we use (250) and the uniform upper bound on $m$. We can take $b_0\le1$.

Here is the propagation rule. If (252) holds with $v\in[s_0/2,s_0]$ replacing $s_0$, then on this square except for area at most one,
\[
                    m\ge c_*/2,\qquad s\ge v-C_0'/T .             \tag{253}
\]
All constants are uniform along the chain below. To prove this choose fixed $\sigma>0$ so small that $m\ge c_*/4$ and $s\ge s_0/4$ imply $n>\sigma$. The set $\{n>\sigma,m\le c_*/2\}$ has area $o(1)$ by (250). For horizontal and vertical lines through the square, in each orientation discard parameters of total length at most a fixed $\eta>0$ with $4\eta<b_0$ and $\eta<1/10$, to ensure on every retained line
\[
   \int|\partial_l m|^2\le C_\eta,\quad
   \int_{\{m>c_*/4\}}|\partial_l s|\le C_\eta/T,\quad
             |\{n>\sigma,m\le c_*/2\}\cap l|=o(1).
\]
Use (239), (251), Fubini and Markov, discarding for the last condition sections longer than the square root of the uniform area bound. The restrictions are absolutely continuous and agree at intersections; the ray integrals have continuous representatives at fixed smooth geometry.

A retained horizontal line contains a starting point at the indicated threshold by the area lower bound. It cannot descend to $c_*/4$ in either direction. Up to a first descent the ratio is still at least $v-C_\eta/T\ge s_0/4$, and between the last $c_*/2$ and the first $c_*/4$ the exceptional set would have length bounded below by $(c_*/4)^2/C_\eta$. Thus this line keeps the ratio and $m\ge c_*/2$ except for length $o(1)$. Start at its intersections with retained vertical lines outside that exceptional part. Repeat the descent argument on them, losing at most $C_\eta/T$ a second time in the ratio. The area missed is at most $4\eta+o(1)$ plus the exceptional area. This proves (253).

In particular adjacent squares with centers at distance at most one satisfy (252) at the new threshold, since their overlap has area at least nine. Move the center toward the pole along the line to zero in these coordinates. Stop at the pole or after scaled distance $R^{.534}/\sqrt R$, whichever occurs first. We remain in the region of (248). This takes $O(1+R^{.034})=o(T)$ steps, with no change of the radial index, so the threshold stays above $s_0/2$. At the pole (253) would give the chosen label on area at least fifteen in a square of area sixteen invariant by the half-turn. Its support is disjoint from its image, an impossibility.

If the motion stops before reaching the pole then throughout the final square
\[
                 u_0-u\ge c R^{.534}/S .
\]
Indeed along that radial line the chordal distance to the pole drops by $(1+o(1))R^{.534}/S$ by the explicit stereographic metric near the pole; the starting offset is $O(R^{.529}/S)$ and the final square has physical side $O(\sqrt R)$. For $r\ge S-(j+3)T$ this yields $r\mathcal L\ge R^{.70}$ since the gain is at least $c R^{.734}$, whereas $(j+3)T=O(R^{.731})$. Thus the room norm there is $\mathfrak e$ by §3.1, also after covering the whole square and all these radii. This contradicts (253). It proves the uniform $o(1)$ assertion, including for indices varying up to any fixed multiple of $J$.

Consequently $m_{j+2}$ and $|P_{j+2}|$ have uniform supremum $o(1)$ on a slightly smaller patch by (240). In (242) use $g=\zeta m_j e^{-i\Phi}$ with nonnegative cutoff one on a unit disk. Its norm is at most $C R^{.05}(M_++\mathfrak e)$. By (247) the negative real part of the pairing on the left of (242) is at least $\tfrac12\int\zeta m_j$. The square $m_j^2$ is bounded by $C m_j$, so
\[
                         M_{1,j}^2\le C R^{-.04} M_+^2+\mathfrak e .
\]
The same $J$-step iteration now gives $\mathfrak e$ for the axial case too, in the patch of physical radius $R^{.528}$, in particular for $j=1$. All enlargements used during this last iteration are $O(R^{.501})$ in physical angular distance.

### 6. Contradiction for the actual field

The region (236) with fixed physical enlargements fits within this last patch and the depth $T$ in either case. Cover it by scaled unit disks, using (248) in the oblique case and the final contraction in the axial case. Conversion to the physical measure costs only polynomial factors on this radial interval. Thus the $L^2(dx)$ room norm there with margins is $\mathfrak e$. By (230) with local cutoffs, the variation and the short-distance Newton potential of the retained pressure are $\mathfrak e$ there, as in §2. Its contribution to (235) is therefore $\mathfrak e$. The remaining pressure was removed in (236). This contradicts the value $-1+\mathfrak e$ and proves (228). The exponential lower bound for $L$ implies $L^{-p}=o(\epsilon)$ for every fixed $p>0$ as $\epsilon\to0$. Combining $W-\pi\ge\pi\epsilon/2$ with (P1), and treating the complementary finite gap by decreasing the constant, proves (229).

The argument uses the exterior source only from the matched true unit plane, and the two labels only from the actual disjoint radial intervals. A mixed illumination need not give (235) or (247); a prescribed pressure surrogate need not give (230). Small nonzero odd far field is insufficient to impose any of these exact relations. We have not ruled out (T) for unrestricted sizes and gaps.
