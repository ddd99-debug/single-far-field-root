# Does one prescribed unit plane and its complete complex far field determine every legal three-dimensional Dirichlet obstacle?

## Quantifying the leakage of the directed test

Author extension to [directed.md](directed.md), not part of the native verdict. Use D for [tilted-integrated.md](tilted-integrated.md). All the following estimates are under the exact match assumption of D and the additional directional inequality (304) at the selected maximizing point. In particular $R\to\infty$ is the regime of near-critical radial gaps. There is no common source or graph derivative bound.

### 1. Smaller window and conclusion

At $x_*=Se$ of D(19) use the coordinates $Y=(y,z)$ and notation $Z,w,\beta$ of the preceding note. Put
\[
 \gamma=R^{-.10},\quad L=R^{.64},\quad \delta=R^{-.14},\quad
 T=R^{.31},\quad \ell=5T,\quad D_0=R^{.70}.
\]
Take
\[
 h=\frac{10\gamma^{-1}\sqrt{|y|^2+(\gamma L)^2}-z}{L},\quad
 \Phi(t)=(t+\sqrt{1+t^2})^{1/4},\qquad V=\exp(-\Phi(h)).
\]
These letters are local to this calculation. Set
\[
 M=\|\sqrt V w\|_2,\quad
 H=1+\max_{D'=A,B}\sup_{x\in G_{D'}}
            e^{-(|x-x_*|/R^2)^{.15}}|U_{D'}(x)|.
\]
We obtain absolute constants with
\[
           M\le C R^2+C\big(S^{-1/2}+e^{-c R^{.012}}\big)H .         \tag{316}
\]
In particular the local room mass on $|Y|\le\gamma L$ is bounded in the same norm without the weight, up to a constant. By §2 of the preceding note and D(42)–(43) with the global bound in D §10, $S\ge\exp(c R^{.01}\log R)$. Thus a room norm larger than $2 C R^2$ forces a still larger response, with at least an exponential factor. Unlike (305), the response could in principle be in a different part of the rooms. This is a comparison of two specified norms, not a universal pointwise upper bound.

### 2. Uniform error convention

Below $\mathfrak e H$ allows any fixed polynomial in $R$ times
$(S^{-1}+\exp(-cR^{.012}))H$, with possibly decreasing numerical $c>0$. Such terms fit the second term of (316). In fact (306) used only the last backward boxes of D with their absolute sum $\gtrsim N$, removal by (22)'s disk inequality when their radii exceed $C S$, and (18) on the rest. Thus the lower bound on $S$ here does not assume a bound on $H$.

For $U=V,V_z$ or their reciprocals,
\[
 V_z=V\frac{\Phi(h)}{4L\sqrt{1+h^2}},\qquad
 |\nabla\log U|\le C/(\gamma L),\qquad
 \frac{U(Y')}{U(Y)}
     \le C\exp\{C(|Y-Y'|/(\gamma L))^{1/4}\}.                      \tag{317}
\]
Indeed $\Phi$ has bounded derivative, of order $O(t^{-3/4})$ at positive infinity and integrable at negative infinity, giving the Hölder bound. The additional logarithmic factors obey the same difference estimate by the inverse hyperbolic sine bound and the triangle inequality. Also $|\nabla_y V|\le 10V_z/\gamma$. On
\[
                 \mathcal W=\{|Y|\le D_0,\ |h|\le R^{.06}\}
\]
we have $V\le C R^{.715}V_z$ even at the negative end. Fixed changes of the two cutoff constants are allowed.

We detail which tails are small. On $P(Y)\le\gamma |Y|/2$ we have $h\ge c|Y|/L$ by the two cases on $z$ in §2 of the preceding note, with sign reversed. For $d=|Y|\ge c_1 D_0$ on that side, $\sqrt V\le C\exp(-c(d/L)^{1/4})$. This absorbs $\exp(C(d/R^2)^{.15})$ with all fixed polynomial losses and leaves $\exp(-cR^{.015})$. On the other side for such $d$ repeat D(22) with $D=\gamma d$ there and $l=\lfloor d^{.16}\rfloor$. The factor per step is at most
$C R^{.57}d^{-.84}$, which tends to zero uniformly. This beats the same growing exponential with polynomial losses, since $d^{.16}\gg (d/R^2)^{.15}$. The initial norm uses $H$ instead of D's contradiction bound. For $d\le C_1D_0$, $h>c_2R^{.06}$ gives the small weight directly and $h<-c_2 R^{.06}$ implies $z\ge c_2D_0$ and $P(Y)>\gamma d/2$. The constants $c_1,c_2,C_1>0$ can be any fixed ones. These arguments and D(2) show
\[
 \|\sqrt V (|w|+|\nabla w|)\|_{L^2(\mathcal W^c)}
     +\int_{\mathcal W^c}\sqrt V\,d|\beta|\le \mathfrak e H .         \tag{318}
\]
One can insert fixed powers of $1+d$ and $\exp(C(d/R^2)^{.15})$ on the left, using unit covers and the radial growth of $H$ as an envelope, with local energy obtained by the cutoff equation. There is no estimate like (318) on $Z$ in the upper cone. Globally $\|\sqrt V\nabla w\|_2\le C M$ by the energy test.

### 3. Weighted projected amplitudes

Use $J,C_\delta,s,f,a,b$ of (309) and (311) with the new parameters and fixed Gevrey-2 cutoff profiles. These can be built from $e^{-1/t}$ for $t>0$ extended by zero and products, integrating for transitions. Cauchy's estimate on a disk of radius $ct$ gives the bounds $C^{n+1}(n!)^2$ after maximizing $t^{-n}e^{-c'/t}$. Profiles and symbols with these bounds on fixed compact sets have inverse kernels bounded by $C e^{-c\sqrt{|x|}}$, by integration by parts with order a small multiple of $\sqrt{|x|}$. The assertion persists with fixed derivatives. Products and analytic factors on a common neighborhood preserve those bounds by Leibniz. Consequently (317) permits weighted Young estimates at transverse scales through $\delta^{-1}$ and vertical scales through $C T$, including the reciprocal weights. Throughout, write $\|v\|_U=\|\sqrt U v\|_2$.

The identity (309) is exact. Its proof of positivity now gives
\[
             \Re\int V\bar f a\ge\tfrac14 A_1^2,\qquad
                          A_1=\|a\|_{V_z}.                           \tag{319}
\]
Use the first kernel moment $O(\delta)$ of $s-1$ with (317). At fixed geometry the bottom value is controlled by unitarity and decay of $\sup_y V(y,z)$ as $z\to-\infty$. For $|t|\le\ell$ the group $e^{its}$ is bounded by a fixed constant on each weighted space in (317). Indeed its squared norm derivative is bounded by $C\delta/(\gamma L)$ times the squared norm by the identical commutator argument with $|\nabla\log U|$ in (317). The product with $\ell$ tends to zero. For a rigorous differentiation one can use the bounded generator on the weighted space given by the kernel estimate, first on a dense common core. Also
\[
   \|(e^{its}-e^{it})v\|_U
            \le C T\delta\,\|\nabla_y v\|_U,                        \tag{320}
\]
since $s-1$ factors into transverse derivatives times symbols of size $O(\delta)$ with uniform Gevrey profiles. Apply Duhamel.

For local estimates, $a,b$ are bounded in modulus by
$C R^C H\exp(C(d/R^2)^{.15})$. For $a$ use its expression in terms of $p-Z$ with the derivative on the kernel. For $b$ the compact rescaled transverse symbol additionally includes $e^{-i\ell(s-1)}$. Its rescaled derivatives of order $n$ are bounded by
$C^{n+1}(n!)^2 (1+T\delta^2)^n$ by the chain rule (or analyticity of the phase on the cutoff support). Thus its kernel is bounded by
$C\delta^2\exp[-c(\delta|y|/(1+T\delta^2))^{1/2}]$, sufficient here since $(1+T\delta^2)/\delta=O(R^{.17})$. We will use these pointwise bounds for remainders only. In particular (318) and these kernels imply that the contribution of $\mathcal W^c$ to $\int V\bar f b$ is at most $\mathfrak e^2 H^2$. For clarity, split $\beta$ at the window with both cutoff constants halved. The outside part uses the strengthened (318) in weighted $L^1$, and the inside part must propagate at least $c\gamma L R^{.06}$ to reach $\mathcal W^c$, much farther than the $J,C_\delta$ kernel scales. Its unweighted total variation inside is polynomial times $H$ by D(2). Products of the stated small exponential errors are absorbed by reducing $c$ in $\mathfrak e$. The estimate on the first factor here retains the purely exponential tail of (318), before chart displacement. An isolated $S^{-1}H^2$ would not count as $\mathfrak e^2 H^2$. The same small tail conclusion applies to $f$ in $L^2(V)$ and to $J$ applied to the chart room function below by the same argument.

### 4. Pressure and diagonal estimates

Use $\Theta,\psi,v,f_0$ of §4 of [directed.md](directed.md) with the new $D_0$. The chart has mixed coefficients $g_{iz}=0$, $g_{zz}=1$, and volume factor $(1+z/S)^2(1-|y|^2/S^2)^{-1/2}$. We need
\[
 \begin{split}
 \|f_0\|_V + \sqrt R\,\|\nabla_y f_0\|_V
       &\le C T^{-1/2} M,\\
 \|f-f_0\|_V&\le C T^{-1/2}R^{-1/4}M+\mathfrak e H .               \tag{321}
 \end{split}
\]
Here are the changes to (312), including the shorter scales.

* Apply D(13) to a cutoff times the **weighted** field. The squares of $\nabla\log V$ and of the large cutoff gradients are $O(R^{-1})$. The weighted angular gradient bound is therefore unchanged. For the one-dimensional deficit use $H_1=\sqrt V\,\widetilde w$ with a smooth chart cutoff or $H_1=\sqrt V v$. The deficit of $(S+z)H_1$ is given directly by D(13) in the radial integral. The identity
$\int|\partial_z((S+z)H_1)|^2=\int(S+z)^2|\partial_zH_1|^2$
and uniform volume comparison give the integrated deficit of $H_1$ at cost $C M^2/R$. To pass to $\widetilde w$ on retained intervals with weight frozen at the upper endpoint, recall that the square root of a nonnegative quadratic form is a seminorm. Subtract the two functions in this seminorm. Their $H^1$ difference on a ray is bounded by $C L^{-1}\|H_1\|_{H^1}$ since the interval length is at most four and $|\partial_z\log V|\le C/L$. Thus the **squared** additional cost is $O(L^{-2} M^2)$ after integration. The same argument works for $v$. A first-order freezing estimate of the squared energy at this step would be insufficient.
* If a volume function or its transverse derivative is supported in the chart intervals, the $J$ convolution gains $C T^{-1/2}$ in weighted $L^2$ by the vertical $L^1$ to $L^2$ estimate, (317) and interval length. This proves the first line. For the dual proof use $g$ with $\|g\|_{1/V}\le1$. The bilinear transpose $J^\top$ has kernel $T^{-1}\kappa(t/T)e^{-it}$ applied at $z+t$, so $e^{-iz}J^\top g$ has derivative with only the differentiated envelope. Vertical Cauchy–Schwarz gives (313) with the additional factor $T^{-1/2}$. Take $D$ there to be the convolution of $\|g(y,\cdot)/\sqrt V\|_2$ with the indicated positive polynomial kernel. The Gevrey bound absorbs (317). Outside the chart use (318). The displacement error in the pressure test is $O(R^C S^{-1})H$ by D(2) with the positive majorant and the uniform chart derivative bound.
* Use precisely (314) with $H_1$ cut off on an enlarged chart, equal to the uncut weighted function on every interval meeting the actual test support, and $\tau=R^{-1/4}$. In the residual $\psi G_0 l$ the contributions without transverse derivatives are bounded by $C T^{-1/2}(\tau+R^{-1/2})M$ as before. The term with a transverse derivative on the test is paired in D(2) with a **transverse** derivative of $\widetilde w$. Indeed one can use
$\int\varphi\,d|\beta|\le \sum_i\int(|w_i|\varphi+|\nabla |w_i|\cdot\nabla\varphi|)$
for real components by the same proof. Take $\varphi$ to be the absolute product in the chart and use the block diagonal metric. The cost is at most
$C T^{-1/2}R^{-1/2}(\delta+D_0^{-1}+R^{-1/2}/\tau)M$.
This use of the directional derivative is necessary since now $\delta>R^{-1/4}$. The same bound applies to the transverse term with $F$ in the weak equation. In the radial part the errors in using the carrier and the first sine cost $C T^{-1/2}(T^{-1}+D_0^{-1}+R^{-1/2}+\tau)M$ by the computation following (314). Thus one obtains the second line with $C_\delta f_0$ instead of $f_0$. Removing $C_\delta$ costs $C\delta^{-1}\|\nabla_y f_0\|_V$, which suffices.

The same dual estimate without the first-sine comparison, using D(2) directly, gives for any Gevrey transverse projection $P_\lambda$ at $\delta/C\le\lambda\le C$ with uniform rescaled bounds
\[
       \|JP_\lambda\beta\|_V\le C T^{-1/2}M+\mathfrak e H.            \tag{322}
\]
Indeed its transposed test and first derivatives are all bounded by $C T^{-1/2}\sqrt V D(y)$ with scale $\lambda$ instead of $\delta$, and $\|D\|_2\le C$. The chart displacement is harmless for the positive majorant. For $\lambda\ge1$ the simpler estimate $C(1+\lambda)M$ follows from D(2) without chart or vertical gain, by weighted Young on the test and its derivatives and the global energy bound. These constants do not increase with the number of occupied intervals in different directions.

In the ordered integral in (311), (317) and the group bound give operator norm $C T$ in $L^2(V)$. Thus (321) costs $O(R^{-1/4})M^2+\mathfrak e H(M+\mathfrak e H)$ in replacing both factors by $f_0$. By (320) replacing propagation by the scalar phase costs $C T\delta R^{-1/2}M^2$. The elementary diagonal calculation in §5 of the preceding note is now unchanged. Freezing the weight costs $O(T/L)M^2$ using absolute integration on each vertical interval. The actual weighted mass of $v$ is $M^2+O(\mathfrak e H(M+\mathfrak e H))$ by (318) and the chart change. Consequently (319) gives
\[
           \Re\int V\bar f b
              \ge c(M^2+A_1^2)-C\mathfrak e^2 H^2 .                \tag{323}
\]
Constants in $\mathfrak e$ here and below can absorb any polynomial multiples.

### 5. Restoring the exact material test by the elliptic equation

On $\mathcal W$, (317) gives
$\|b\|_{V,\mathcal W}\le C R^{.3575}A_1$ by the group estimate and translation in $V_z$. Thus replacing $f$ by $f_0$ in (323) costs
\[
 C R^{.3575-.155-.25} M A_1+\mathfrak e H A_1+C\mathfrak e^2 H^2 .
\]
Here and subsequently the tails use §3. Transpose the group to $V f_0$ and replace it by its scalar phase. To justify localization, one may insert a smooth window on $f_0$ equal to one on $\mathcal W$ and supported on its double, with gradient $O((\gamma D_0)^{-1})$. Its missed part again costs $C\mathfrak e^2 H^2$. On a further fixed enlargement of the window, (320) with $U=1/V$ and (321) bound the error by
\[
       C T\delta (R^{-1/2}+(\gamma L)^{-1}) T^{-1/2}
                         R^{.3575}M A_1=o(1)M A_1 .
\]
For points beyond the enlargement use the kernel estimate after (320) for the group minus the scalar (its symbol is compact after subtraction), and the pointwise estimate for $a$. Distance to the smaller support is at least $c\gamma D_0$, hence this costs $C\mathfrak e^2 H^2$. A shifted argument $z-\ell$ only changes the enlargement constants. We are left with $e^{-i\ell}a(y,z-\ell)$ on the support of the receiver.

Put $a_0=(1/i)J(1-D_z)(p-Z)$. We show on any fixed enlargement $\mathcal W'$ that
\[
  \|a-a_0\|_{V,\mathcal W'}
    \le C R^{.3575}\delta^2 A_1+
              C(1+\delta^{-2}T^{-1/2})M+\mathfrak e H .             \tag{324}
\]
Use Fourier variables $\xi,\zeta$ dual to $y,z$ with carrier $e^{i(y\cdot\xi+z\zeta)}$. Let $K$ cut smoothly to $|\zeta+1|\le\delta^2/8$, equal to one through $\delta^2/16$, with a fixed Gevrey-2 profile. For both amplitudes the complement of $K$ costs $\mathfrak e H$ in this window. In fact the multiplier of $J$ is $\widehat\kappa(T(\zeta+1))$. On the complement, the kernel of $(1-K)J$ and its first derivative have uniform bound $R^C e^{-c\sqrt{T\delta^2}}$ by Fourier integration. For $|z|>2T$ they are also bounded by $R^C e^{-c\sqrt{\delta^2|z|}}$ by the compact support of $J$ and the $K$ kernel. Take the geometric mean there. Both bounds pay for the growth envelope of $p-Z$ and leave $\exp(-cR^{.015})$. The transverse kernels on this term have the estimates in §3.

For $K(a-C_\delta a_0)$ apply to $a$ the multiplier
\[
                    K(\zeta)\frac{s(\xi)-1}{s(\xi)-\zeta}.
\]
Its weighted norm on $L^2(V_z)$ is $O(\delta^2)$ by scaling, the denominator being separated from zero. This gives the first term of (324).

For $K(I-C_\delta)a_0$ apply to $J\beta$ the multiplier
\[
          \frac{K(\zeta)(1-\chi(\xi/\delta))(1-\zeta)}
                  {i(|\xi|^2+\zeta^2-1)} .
\]
Indeed $-(\Delta+1)(p-Z)=\beta$ and the denominator is at least $c|\xi|^2$ on the support of the numerator. This uses the actual extended field, without dividing across the characteristic sphere. On dyadic transverse annuli $|\xi|\asymp\lambda$, $\lambda\gtrsim\delta$, the kernel has weighted $L^1$ bound $C\lambda^{-2}$, by uniform Gevrey estimates after scaling by $\lambda,\delta^2$. More explicitly, after division of the denominator by $\lambda^2$ the analytic coefficients in the scaled variables are bounded uniformly and the real denominator has a positive lower bound on the cutoff support. This gives an analytic inverse on a fixed small complex neighborhood of that support. Smooth Gevrey dyadic differences partition the transverse range, and a slightly enlarged multiplier $P_\lambda$ as in (322) may be inserted for each term. The transverse and vertical kernel scales $\lambda^{-1},\delta^{-2}$ are below $\gamma L$, as required by (317). Summing (322) through $\lambda\asymp1$ costs $C\delta^{-2}T^{-1/2}M+\mathfrak e H$, and summing $C\lambda^{-2}(1+\lambda)M$ above one costs $C M$. The series converges in the weighted space and agrees distributionally by the multiplier equation. This proves (324).

Multiply (324) by $C T^{-1/2}M$ for the receiver. The coefficients of $M A_1$ and $M^2$ tend to zero since
\[
       .3575-.28-.155<0,\qquad .28-.31<0.
\]
What remains is $a_0(y,z-\ell)$ paired with the cut off $V\bar f_0$ and a scalar unit phase. The plane costs $C R^2 M$ even by the volume bound $O(D_0^3)$ and the bounded $L^1$ norm of the differentiated kernel. The term from $Z$ costs $\mathfrak e H M$. In detail, $Z(\Theta(y,z-\ell-t))=0$ on these samples for $|t|\le T$ by the exact radius test in §6 of the preceding note. The change of coordinates costs $O(R^C S^{-1})H$ in $L^2$ on this bounded window, since $\|\nabla Z\|_{L^2(|Y|\le 10D_0)}\le C R^C H$ by the exterior energy test and the physical envelope, and the intermediate maps have bounded inverse Jacobians. This last estimate does not require comparability of the vertical and radial boundary slopes.

Together with (323), Young's inequality and absorption now prove (316).

### 6. Remaining physical issue

There is no smallness hypothesis on the exterior response in this argument. There is also no proof of $H\le R^C(M+1)$. In particular the difference between testing a direction of propagation and using exact material values survives in (324) through the longitudinal tail and in passing between radial and Cartesian samples. An arbitrary very large response can still pay for both errors. Moreover (304) has not been proved at an unconditional maximizing point. Neither (316) nor D(42) supplies a contradiction or solves the half-turn equation.
