# Simultaneous pressure interpolation in shrinking annuli

## YB1. Actual result and the scales of the cost

Use the chart, physical doublet and actual two-pressure output of Y. We prove the following strengthening. Let $m$ be a positive integer, $R$ small, and $\gamma=\log 2$. Use in one annulus the $m$ readings
$$
            R_i=R\exp(\gamma i/m),\qquad 1\le i\le m.              \tag{YB.1}
$$
All earlier annuli or individual readings are held fixed when adding this annulus.

1. At the fixed all-order starting geometry the actual linear inverse for all these readings together has real smooth cost polynomial in $1/R,m$ at every fixed order, and cost
$$
                       C R^{-L} e^{C m}                            \tag{YB.2}
$$
in the holomorphic positive control norms of Y9, Y19 at any fixed orders. Measure the inputs to that inverse by the maximum of the fixed shifted line norms in Y14, or by the maximum of the projected norms there. The constants are independent of $m,R$ as $R\to0$ with $m=R^{-o(1)}$, i.e. $\log(1+m)=o(\log(1/R))$. This includes e.g. $m=\lceil\log^2(1/R)\rceil$. Previously imposed lines can be retained. In particular for unit constant changes with previous readings held fixed, when $m\gg\log(1/R)$ the **exponential order in the number of readings** in (YC.4) is attained, up to the constant in the exponent. The upper estimate concerns the signed parameters with end and frame corrections as in Y; the analytic costs include the meridian-coordinate and positive graph velocity costs of YC2 on a smaller common disk. We do not assert the sharp exponential constant.
2. On a single resulting member of Y one may impose (Y.1) on successive annuli with
$$
             m_\ell=\left\lceil L_\ell\log(1/R^{(\ell)})\right\rceil
                                                                    \tag{YB.3}
$$
for any successive prescribed finite $L_\ell\ge1$, including $L_\ell\to\infty$. The new base radius $R^{(\ell)}$ is chosen sufficiently small **after** prescribing $L_\ell$ and the previous annuli. All angular readings, all seam orders, the positive analytic bound (PD.1) with power three and the other assertions of U and Y hold simultaneously, except of course the optional separation between individual radii in Y. The sequence can be made to have $\sum_\ell m_\ell R^{(\ell)}<\infty$.

This gives exact readings in groups whose sizes in one dyadic scale can grow faster than any fixed multiple of the logarithm of the inverse radius. It does not give a divergent Blaschke sum. In particular it is necessary to distinguish the unit interpolation estimate from an estimate on the normalized nonlinear residual in (YC.6).

## YB2. A profile with real zeros and two vanishing moments

Take a small fixed $\epsilon_0>0$ and set $\tau=\epsilon_0/m$, $K_i=\tau R_i$. All the arguments of Y7 use $t=(s-R_i)/K_i$, $v=s/R_i=1+\tau t$, $k=K_i|l|$ for a source at $R_i$. Replace the weight by
$$
 \begin{split}
 W(t)= &\exp[-(\sqrt v+1/\sqrt v-2)]\\
       &{}\cdot {\rm sinc}^{2h}(\log v/\tau)
            {\rm sinc}^{2h}(\pi m\log v/\gamma),\qquad
            {\rm sinc}(x)=\sin x/x ,                             \tag{YB.4}
 \end{split}
$$
for $v>0$, and zero for $v\le0$. Use the removable value at zero, and take $h=100$. In (Y.20) omit all factors corresponding to other circles in this same new group: (YB.4) already vanishes to order $2h$ at each one. Across different groups keep (Y.20).

We record the weight estimates. Through any fixed finite number of derivatives in $t$ we have, for example,
$$
          C_j(1+|t|)^{-80}
                       \exp[-c(\sqrt v+1/\sqrt v)]
$$
as a uniform bound for the weight or those derivatives. Indeed for $v$ bounded above and below the first sinc and its derivatives have the stated polynomial decay in $t$ by the comparability of $\log v/\tau$ to $t$. For $v$ near zero or large, each derivative of the arguments with respect to $t$ costs fixed powers of $v^{-1}$ and bounded factors, since $m\tau=\epsilon_0$. There the first sinc power and the indicated derivatives are bounded by $C\tau^{2h}$ times fixed powers of $v,1/v$, using $|\log v|$ bounded below and the explicit quotient. Absorb these powers and $(1+|t|)^{80}$ by the exponential and the available factor of $\tau$. The bounds hold with any additional fixed powers of $v$ and its reciprocal after reducing $c$. In particular near a different center, $t_0=(R_j-R_i)/K_i$ with $j\ne i$, and $|t-t_0|\le1$, the bound has an additional factor $C|t-t_0|^{16}$ for the undifferentiated weight by Taylor's formula at that zero. In the small $\epsilon_0$ limit $W$ tends locally smoothly to $\mathrm{sinc}^{2h}(t)$, even for varying $m$, and both are nonnegative and positive except at isolated points of the real interior.

Use (Y.18) exactly and require in addition to (Y.17) that
$$
                          \int t \phi_j(t,k)\,dt=0.                \tag{YB.5}
$$
For the three unscaled columns $t^p W,\ p=1,2,4$, subtract combinations of $t^5 W,t^6 W$ solving the two vanishing moment equations, then multiply by $\langle k\rangle^p$. This is a bounded change before scaling by continuity, since at the even limiting weight the two moment columns are independent. In the proof of the uniform inverse in Y7 all integrability and limit assertions remain valid by the bounds just given. For the even columns the limiting argument is identical. The limiting odd column uses $t-a t^5$ with $a=\int t^2 W/\int t^6 W$ at the limiting weight. Its radial entry is strictly positive, because $t^2-a t^6$ has zero mean against the weight, changes sign from positive to negative as $|t|$ increases, and $m_k(t)$ is strictly decreasing in $|t|>0$. The large-$k$ limit is unchanged since both subtractions are of degree strictly higher than the original columns. This proves (Y.18) with bounded coefficients times $\langle k\rangle^{\min(p,4)}$ at degrees $p=1,2,4,5,6$, uniformly for small $\epsilon_0,d_{\max}$.

## YB3. Off-diagonal estimates

Use the maximum norm over the new group for both inputs and outputs in Y10. Consider a source at $R_i$ and observation at $R_j$, with $t,v,k$ as in YB2. Denote
$$
                x=(R_i-R_j)/K_i,\qquad X=x+t .
$$
For $j\ne i$ we have $|x|\asymp |i-j|/\epsilon_0$ and the profile vanishes to order sixteen or higher at $X=0$. All factors $R_i/R_j,K_i/K_j$ are bounded above and below by absolute positive constants. We prove that the contribution of the nonprincipal terms from this group to the right-inverse iteration has norm at most
$$
             C\epsilon_0(1+|\log\epsilon_0|) + o_{R\to0}(1),                           \tag{YB.6}
$$
where the latter term is taken at the fixed $\epsilon_0$ as in YB1. For diagonal terms retain all three principal entries in (Y.22). In this estimate any coefficient $K_j\lambda_j B$ is counted by its cost $\tau\|B\|$ in the radial correction of Y10.

First we specify which errors are negligible even on summing over the group. The estimates of Y11–Y13 for the geometric perturbations have the indicated positive powers of $R$ times at most fixed powers of $1/\tau$ and $1+|\log R|$. Such errors, even summed $m$ times, tend to zero in the regime in YB1. Here is a check independent of the number of off-diagonal terms. In (Y.26) measure shells from the actual observation, using $K_i$ as length unit. For shells with $h<1$ in that formula use the order-sixteen zero and the bounds of YB2, which cost at most $\langle k\rangle^4 h^{16}$ in place of the old sum. The diagonal case adds $p=5$ to the summation and is otherwise unchanged. For $h\ge1$ the effective length is $O(K_i)$ again by the integrated profile estimate. The $j=1,2,3$ sums of Y12, the angular cancellation (Y.27) and the orientation at the **observation** in Y13 need no change. The $j=0$ linear subtraction is unnecessary off the diagonal. Thus even the $O(R^2)$ transverse remainder divided by $K_j$ is $O(R/\tau)$. All other geometric errors of Y13 obey the same positive-power convention. When using $2-2\cos Q$ one can now replace it by $Q^2$ for the complete periodized flat kernels: on small shells the error is covered by $j=3$ of Y12, on the distant translates use the combined $O(R_js(1+|q|)^{-5})$ decay there. The errors in the same quadratic weight from (Y.12)–(Y.13) have an additional positive power of $R$ by $j=2,3$. We will estimate the resulting quadratic flat term more carefully than in Y13.

Similarly, the factor for **earlier groups** in (Y.20) differs from one by $O(R(1+|v|)^C)$, with the fixed power and constants allowed to depend on the earlier finite list. Dropping this difference costs the same kind of negligible errors. One may use (Y.26) with that extra $R$ except for the linear angular term, where one first uses (Y.14) and the subtraction $e^{ilq}-1$ at $k<1$ as in (Y.27). This retains the factor $\mu(k)$, so division by it is harmless. The radial term has size $O(R)$ before multiplying by the extra $R$, with only fixed powers of $1/\tau$. The replacement of $\sigma(s)-\sigma(R_j)$ by zero in the explicit flat calculation (Y.25) obeys the same rapid bounds as in Y11, now with $|X|$ in place of $|t|$ in the bound on the exponential difference and an extra polynomial in $v$. This is absorbed by the real weight. In that calculation one uses $k\ge K_i$ when dividing by $\mu(k)$ for nonzero frequencies. For $k=0$ the odd angular terms vanish. Truncation at the end of the fixed collar is rapidly small using $e^{-c\sqrt v}$, with only fixed powers of $1/\tau$. These estimates concern the **real and shifted** charts, before any complex radial costs.

We now prove the off-diagonal bounds for the remaining flat integrals. Perform the contour move of Y11 on the complete kernel with polynomial weights $1,Q,Q^2$. The quadratic one is absolutely integrable at large $|q|$ for the complete kernel. For $k>0$ its transform can be computed by the second derivative in frequency on each piece; this also follows by integration by parts on the tails, since the separate weighted terms have $O(1/|q|)$ tails with integrable derivatives and the nonzero frequency is fixed. At $k=0$ use the limit of the complete transform. The logarithmic terms of the direct and image second derivatives cancel at zero. It will also be legitimate to take separate limits after radial integration by the zero means below.

In units of $K_i$ the direct angular kernel transform is $m_k(X)$ from (Y.16). The damping from (Y.25) is $e^{-dk X}$, apart from the output exponential of modulus at most one. Ignoring bounded scalar ratios from $R_i/R_j$, the four multipliers to estimate after integration against $\phi_p(t,k)$ (now $p=0,1,2$ labels a profile) are the following functions of $X$:
$$
 \begin{array}{ll}
  e^{-dk X}m_k(X)/\langle k\rangle ,
    & e^{-dk X}(X+\dfrac{K_i}{2R_j}X^2)m_k(X),\\[3pt]
  e^{-dk X}\partial_k m_k(X)/\mu(k),
    & e^{-dk X}\partial_k^2 m_k(X).
 \end{array}                                                       \tag{YB.7}
$$
The first is the normalized longitudinal entry. The second is measured with radial factor $R_j\lambda_j$. The third uses the angular cost of Y10. The fourth is measured with factor $K_j\lambda_j$. In particular these bounds control the same inverse as in (Y.22)–(Y.23). The ratio $s/R_j$ in the source pressure cancels $(s/R_i)^{-1}$ in (Y.19) up to $R_i/R_j$. The angular shifts of the outputs in this computation are always at $R_j$, irrespective of the source reading.

## YB4. Two moment gains

For $|x|\gg1$ each integral in (YB.7) is bounded by $C |x|^{-2}$. We supply the details. Write $m_k(X)=|X|^{-2}F(k|X|)$. For $\xi>0$ the function $F$ and its fixed derivatives decay exponentially at infinity. At $0<\xi\le1$ one has
$$
   |F|\le C,\quad |F'|\le C\xi(1+|\log\xi|),\quad
   |F''|\le C(1+|\log\xi|),\quad
              |F^{(j)}|\le C_j \xi^{2-j}\quad(j=3,4).
$$
These follow from the Gaussian integral of Y7 at $|X|=1$: differentiate the exponential $e^{-\xi^2/(4z)}$ and estimate the integrals of $z^{-a}e^{-z-\xi^2/(4z)}$, which are bounded by $C$, $C(1+|\log\xi|)$ and $C_a\xi^{2-2a}$ for $a=0,1,>1$ respectively. The large-argument claim follows by extracting part of $e^{-c\xi}$ from the same integrals. In particular for $k\le1$ the last two functions of (YB.7) have first and second $X$ derivatives bounded by $C|X|^{-1},C|X|^{-2}$ away from zero, also with the exponential factor present. The first two functions have second derivative bounded by $C|X|^{-2}$ for $|X|\ge1$. For $k\ge1$ on $|X|\ge1$ all these second derivative bounds hold with additional rapid decay in $k$ by the exponential, uniformly for small $d_{\max}$. The same assertions apply for the continuous pairing limits at zero frequency.

Subtract the value and the linear Taylor term in $t$ of each multiplier at $X=x$ inside its pairing, using (Y.17), (YB.5). On $|t|\le |x|/2$ the above bounds give $C t^2 |x|^{-2}$, with rapid decay for large $k$ absorbing all profile factors. On $|t|>|x|/2$ and $k\le1$, the first two functions have at most a constant times $1+|X|^{-2}$ growth. The differences in the last two from their values at $x$ are bounded by $C(1+|\log(|X|/|x|)|)$ using the derivative estimates, also when the signs differ. For the latter fact compare first at the same modulus across the signs: the undamped functions are even and the difference of the exponential factors costs $C k|X| e^{dk|X|}$, sufficient by the same bounds. The linear subtraction costs at most $C(1+|t|)$. These bounds integrate with ample room against the tail of the profiles and their high-order zero at $t=-x$. There is no $|\log k|$ loss.

On this same tail for $k>1$, the subtractions at $x$ are rapidly small in $k$, as are the multipliers for $|X|\ge1$ up to bounded powers of $X$. For $|X|<1$ the multipliers can all be bounded by
$$
          C (1+k)^2 |X|^{-2}(1+|\log(k|X|)|)e^{-c k|X|}.
$$
Use the $|X|^{16}$ profile factor there. After insertion of the remaining factor $O(\langle k\rangle^4)$ the integral is bounded uniformly in $k$ by rescaling $X$ by $k$, with the tail decay in $|t|$ still available. This proves the $C |x|^{-2}$ estimate. At frequency zero the estimates also prove the required separate limits in the two subtracted functions by dominated convergence of the differences. For the logarithmic term the limit of such differences follows, for example, from $F'(\xi)/\xi$ equal to a constant times the integral for $g$ at $|X|=1$, and differentiating it once with $\xi\partial_\xi$. Differences of the logarithmically divergent integral at fixed positive ratios converge by subtracting in the Gaussian integrals, and its scaled derivative has a finite limit by changing $z=\xi^2 y$.

For the image use $X_+=(R_i+R_j)/K_i+t>c/\tau$ in the kernel and retain $X$ in the exponential and radial factor of (YB.7). For the opposite ray use the corresponding transform from Y11 with lengths $R_j/K_i$ and $s/K_i$. In both cases the second derivatives in $t$ of all four normalized entries are bounded by $C\tau^2$, with additional rapid decay in $k>1$. Here is a verification. Put $b=R_j/R_i\in[1/2,2]$, $\zeta=k/\tau$. The transforms are constant multiples of
$$
       \tau^2(b+v)^{-2} F(\zeta(b+v)),\qquad
       \frac{\tau^2 b v}{(b^2+v^2)^2}
                         G(\zeta\sqrt{b^2+v^2}),
$$
where $G$ is the transform of $(1+y^2)^{-5/2}$ from Y11. The $t$ derivatives are $\tau\partial_v$ and the damping is $e^{-d\zeta(v-b)}$. The radial factor in (YB.7) grows at most as $C(1+v)^2/\tau$. For the third entry division by $k$ at $k\le1$ leaves the combination $F'(\xi)/\xi$ with **constant** prefactor for the image, so after two $v$ derivatives one uses the same logarithm cancellation just proved. The fourth image entry uses $F''$ with constant prefactor as well. Derivatives on the damping cost powers of $\zeta$ which absorb the logarithm. The opposite entries use $G$, with $G''$ bounded and $\xi G''',\xi^2 G^{(4)}$ bounded at zero; these follow by the same Gaussian calculation for the weight $z e^{-z-\xi^2/(4z)}$ in place of $e^{-z-\xi^2/(4z)}$. For $k>1$ the exponential decay dominates the additional powers in all cases. This gives the asserted second derivative bounds. Two moment subtractions give $O(\tau^2)$ per source for these reflected terms.

## YB5. Simultaneous inversion, earlier readings and insertion

On the diagonal use (Y.18) exactly as in Y11, and the $O(1+|\log\tau|)$ bound on the quadratic angular coefficient in Y13. For the off-diagonal contributions use YB3–YB4. Use the Fourier multiplier convention of Y10, with the fixed extra derivatives of Y14. The angular term is again odd before multiplication by $\omega_j$, and all the radial terms and the quadratic angular term are multiples of $\lambda_j$, with the constant length factors described in (YB.7). In applying (Y.23) one may correct all terms $R_j\lambda_j f$ directly by the radial input $-f$, as in the diagonal solve. Thus the total cost of the off-diagonal errors has bound
$$
             C\sum_{i\ne j}\epsilon_0^2/|i-j|^2
                    + C m\tau^2+o_{R\to0}(1),
$$
and the extra cost on the diagonal is bounded by $C\tau(1+|\log\tau|)+o_{R\to0}(1)$. This proves (YB.6), and first choosing $\epsilon_0$ small gives the contraction of Y10 uniformly in the group size.

We justify the additional factors needed when earlier readings are present. In a new profile the earlier-circle factor in (Y.20) has already been included in the errors of YB3. In each old profile multiply by all $m$ new factors of the second type in (Y.20). The product tends to one in its effects on all old real controls and operator entries in Y14. For detail, at $s>4R$ the numerators are at most one on the real axis and on any fixed compact subinterval the product converges to one with all derivatives since $mR\to0$. The denominators are $1+O(mR)$ in product. For $0<s\le4R$ bound the numerator product by $(1+2R/s)^{16m}$. Since
$$
        m\log(1+2R/s)\le C m\sqrt{R/s}=o(1)/\sqrt s ,
$$
the old flat factor $e^{-c/\sqrt s}$ absorbs it uniformly. Fixed derivatives cost only extra polynomial factors by the product rule, or one can take the same estimate on complex disks of radius $c s$ and apply Cauchy's estimate. The latter argument works also on the positive complex disk using $|s|$ in place of $s$, where $\Re(1/\sqrt s)$ has a fixed positive lower multiple of $1/\sqrt{|s|}$. Fixed complex neighborhoods away from zero present no issue. Near a new circle retain its own factor of order sixteen explicitly. Thus all the old-to-new and old-to-old estimates of Y14 hold with at most fixed additional powers of $m$ in the former and a change tending to zero in the latter. In the estimate for the old-to-old change near an old observation the multipliers converge smoothly and the common principal cancellation still applies. For new-to-old data sum the bounds of Y14 over $m$ profiles, with at most fixed additional powers of $m$ in the constants by YB2.

Because $m=R^{-o(1)}$, these fixed powers are harmless in the small off-diagonal product with the earlier lines. The same holds for (Y.29) times the recovery cost: scaled radial differentiations on an annulus of size $R$ now cost fixed powers of $m$, and the sum over the new group still gives $O(R^{1/4-o(1)})$ for the change to the compatibility scalar after its restoration. Thus the two conditions of Y14 hold at insertion, with neighborhoods of at least inverse-polynomial size. In the norm estimates for each fixed real order and shifted order at reduced width the costs are polynomial in $m,1/R$ and the inverse width loss, by the real derivative bounds of YB2. In taking the complex radial norms of Y9 or Y19 there is only the extra factor $\exp(C m)$ in (YB.2), since $|\Im\log v|\le\pi/2$ in the right half-plane and $|\mathrm{sinc}(z)|\le e^{|\Im z|}$ by integral representation. The sharp real and complex cost statements in part 1 of YB1 follow. The constant in the exponent need not be small.

For (YB.3) perform the construction of Y15–Y18 one **group** at a time. For fixed $L_\ell$ the complex bound is polynomial in $1/R$ as required there. At insertion the inverse and all finite costs, including summation of corrections over the group and their angular frequency tail bounds, have the same allowed polynomial dependence. For the real angular tails in Y15 use the exponential part of (YB.4) with the fixed constants in $e^{-c\sqrt{R/s}}$ for the new group, and the uniform absorption for the old controls just proved. The start (Y.32) still suffices. In particular all new true readings have errors smaller than arbitrary powers by (Y.6), uniformly as $R_i\in[R,2R]$ with the old solution fixed. Retain the corresponding shifted derivative bounds by the same margin choices. Y15–Y17 therefore apply to the entire enlarged list at once. At any subsequent stage the just-added group is fixed, including its sizes and profiles, so its open inverse estimates persist for further small changes. Use summable complex allowances also in Y19 with $A=4$ and the needed angular derivatives; on the original V part use its wider-sector bounds as in YC3 to retain the cubic positive graph estimate on the smaller disks. This supplies (PD.1) with power three. Summing as in Y18 proves the assertions in YB1.
