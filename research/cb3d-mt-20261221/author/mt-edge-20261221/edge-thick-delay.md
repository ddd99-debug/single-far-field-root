# Auxiliary author notes for the delayed angular tests

The finite-family argument is in edge-thick-oblique.md. This note checks extension of a previously constructed angular dual onto a later direction with smaller positive $\gamma$. The infinite-list construction, choice of scales and physical contraction remain separate tasks.

## 1. A normalized tail interpolation lemma

Let $S=\{|\arg\rho|<\psi\}$, $2<\alpha=\pi/(2\psi)<3$. Let the positive radii $r_i$ be a list tending to infinity with $\sum r_i^{-\alpha}<\infty$. Use the analytic kernel in (L3) at physical scale $0<r\le1$ and write
$$
 (Kf)(\rho)=\int_0^1 L_\rho(b)b^{-3}f(\rho/b)\,db.
$$
Work at large $|\rho|\ge L\ge1$. Use
$$
 H(\rho)=\left(\frac{\rho}{1+\rho}\right)^q(1+\rho)^{-q}e^{-d\rho},\qquad q\ge6,\quad d>0 .
$$
All the following constants may depend on $q,d,\psi$ and the fixed derivative order, with $L$ chosen large. Take a tail such that every $r_i>4L$ in it and
$$
 (3L)^\alpha\sum_{\rm tail} r_i^{-\alpha}\le 1/100.
$$
Then
$$
 B(\rho)=\prod_{\rm tail}\frac{r_i^\alpha-\rho^\alpha}{r_i^\alpha+\rho^\alpha}
$$
is holomorphic in $S$, of modulus at most one, uniformly close to 1 on $|\rho|\le 3L$ by absolute summation of the factor changes. In particular it has a uniformly bounded reciprocal there. For each fixed $j$,
$$
 |(\rho\partial_\rho)^j B(\rho)|\le C_j(1+|\rho|)^{\alpha j}.
$$
Indeed the product in $w=\rho^\alpha$ has bounded derivatives on the closed right half-plane. For derivatives of positive order $a$ of an individual factor the bound is $2a! r_i^{-a\alpha}$ there. Leibniz and absolute summation suffice. The same derivative bound for $B^{-1}$ holds on the transition region $L\le|\rho|\le 2L$.

Use a radial cutoff $\chi$ equal to 0 on $|\rho|\le5L/4$ and to 1 on $|\rho|\ge7L/4$, obtained by scaling a fixed smooth profile. For a bounded holomorphic $f$ on $S_L=S\cap\{|\rho|>L\}$ set
$$
 \mathcal P f=\chi f-B\mathcal C[(\bar\partial\chi)f/B],
 \qquad
 \mathcal C g(\rho)=\frac1\pi\int_{\mathbb C}\frac{g(\xi)}{\rho-\xi}\,dA(\xi)
$$
with the area input extended by zero outside its support in the sector. Then $\mathcal P f$ is holomorphic on $S$, agrees with $f$ at the selected radii and has supremum at most $C\|f\|_\infty$. Indeed the $\bar\partial$ derivatives cancel in this domain and the integral of $|\rho-\xi|^{-1}$ over a disk of radius $2L$ is at most $C L$.

Put $K_H g=H^{-1}K(Hg)$ on $S_L$. For a bounded holomorphic $g$ we have $\|K_Hg\|_\infty\le C r^2 L^{-2}\|g\|_\infty$, since
$$
 \left|\frac{H(\rho/b)}{H(\rho)}\right|
 \le C\exp[-c d|\rho|(b^{-1}-1)]
$$
and $|L_\rho(b)|\le C r^2 |\rho|^{-2} b^{3/2}$. Given bounded holomorphic $f$ on $S_L$, solve
$$
 g=\mathcal P(f-K_Hg)
$$
in bounded holomorphic functions on $S$ by a Neumann series. For sufficiently large $L$ this gives $\|g\|_\infty\le C\|f\|_\infty$ and
$$
 (I+K)(Hg)(r_i)=H(r_i)f(r_i) \quad\hbox{on the chosen tail}.
$$

### Derivative control without a uniform $C^j$ bound on the projection

Denote by $D$ the real dilation vector field, which on holomorphic functions equals $\rho\partial_\rho$. If $D^j f$ for $0\le j\le N$ satisfy $\le M(1+|\rho|)^C$ on $S_L$ with $\|f\|_\infty\le M$, then
$$
 |D^j g|\le C_N M (1+L)^{C_N}(1+|\rho|)^{C_N},\qquad 0\le j\le N .
$$
The constants can be chosen independently of the tail and of $L$ beyond the stated lower bounds. To verify this, dilation preserves the sector and
$$
 D\mathcal C h=\mathcal C[(D+1)h]
$$
by the substitution $\xi\mapsto a\xi$ in $\mathcal C h(a\rho)$. The zero extension across the sector sides therefore contributes no term. One applies this identity on the transition annulus, with the scaled cutoff vanishing near the radial endpoints of the annulus. It bounds the derivatives of $\mathcal P f$ by polynomial factors times bounds for the corresponding derivatives of $f$, through the formulas for $B$ and its local reciprocal.


For the term containing $g$ use one derivative of smoothing. With
$A(\rho,b)=L_\rho(b)b^{-3}H(\rho/b)/H(\rho)$, one has
$$
 D K_H g(\rho)=-A(\rho,1)g(\rho)+
    \int_0^1[D A(\rho,b)+\partial_b(b A(\rho,b))]g(\rho/b)\,db .
$$
Indeed $Dg(\rho/b)=-b\partial_b g(\rho/b)$. The boundary at zero vanishes by the exponential bound. These operations are legitimate on every strictly interior ray by Cauchy estimates, then the bounds are uniform using the displayed formula. Each further derivative introduces at most polynomial factors in $1+|\rho|,b^{-1}$ times $\exp[-c d|\rho|(b^{-1}-1)]$ in the kernel estimates, by the convergent (L3) series and differentiated elementary factors. Integration controls every fixed polynomial cost in $b^{-1}$. Thus the derivatives of $K_Hg$ through order $j$ require only derivatives of $g$ through $j-1$. Applying this to $g=\mathcal P(f-K_Hg)$ proves the assertion by induction starting with the supremum bound. The argument avoids assuming that multiplication by $B$ is uniformly bounded on unweighted angular derivative spaces.

For $Hg$ in the variable $\log\rho^2$ these estimates provide integrable derivative bounds of size at most $C_N M(1+L)^{C_N}$ on the full closed strip through any specified finite order by taking one more derivative in the hypotheses. The extra derivative ensures continuous boundary limits away from zero by the mean-value estimate. Near zero use the factor $\rho^q$ and at infinity use $\Re\rho\ge|\rho|\cos\psi$. Alternatively integration by parts on interior strip lines and passage to the edge in the numerical estimate suffice.

## 2. Preserving previous directions and retaining a decay margin

On the $n$-th ray $v=\gamma_n$ in the variables of edge-thick-oblique.md §2 let
$$
 A_n(v)=\prod_{j<n}(v-\gamma_j)/(\gamma_n-\gamma_j).
$$
One may extend the correction using
$$
 A_n(v)\left(\frac{\sqrt Z}{1+\sqrt Z}\right)^3 e^{-d\sqrt Z/2}
 \mathcal E\left[
   \left(\frac{1+\rho}{\rho}\right)^3 e^{d\rho/2} H(\rho)g(\rho)
 \right](Z,v) . \tag{T1}
$$
The Mellin transform and extension $\mathcal E$ are those of §3 of that file. This formula has a nontrivial decay factor **outside** the Mellin transform. A bound on the transform alone would yield no spatial decay in $|Z|$. Since $q\ge6$, the transformed function still has integrable logarithmic derivatives at zero and at infinity, of size at most $C_N M(1+L)^{C_N}$. The value of (T1) on the chosen ray is $Hg$. On earlier rays it vanishes identically, hence it vanishes also under the full radial correction (L3). Along the deformed contour, $\Re\sqrt Z\ge \sqrt{|Z|}/\sqrt2\gtrsim t+|s|$, so the explicit outside exponential handles both directions. On this contour the outside power also absorbs the first derivative costs at the origin. This provides the needed decay for the quadrant Green argument and a weighted dual bound of size at most $C_{n,d} M(1+L)^{C_{n,d}}$.


For a later ray $v=\gamma_k<\gamma_n$, write $\vartheta_j=\arccos\gamma_j^2$ and $a=|\nu|$. The effective Mellin exponent is
$$
 a\left[\vartheta_k-\vartheta_n+\cot\vartheta_n
      (\log\cos\vartheta_k-\log\cos\vartheta_n)\right]<0
$$
for $a>0$ by strict concavity of $\log\cos$ and its derivative $-\tan$. Thus the Fourier integral and all its required logarithmic derivatives converge even up to the two later sector sides. One can use the same fixed finite number of derivative bounds from each preceding step, since additional derivatives on a later ray can be charged to this strictly negative exponent. On $| \arg\rho|\le\psi_k$ the new trace retains the outside factor $e^{-d\rho/2}$ and the remaining terms are bounded up to fixed polynomial factors and constants depending on the directions. At a later interpolation choose a new exponent $d'$ strictly below this rate. For an old trace $G_{\rm old}$ with these bounds, the normalized input
$$
 f=-H_{\rm new}^{-1}(I+K)G_{\rm old}
$$
has all needed finite derivative estimates of size $\le C e^{-cL}$, up to polynomial factors. This follows from $\Re\rho\ge |\rho|/\sqrt2$, the strict exponential margin and the radial integration from $\rho$ to $\rho/b$. Hence the correction can be made arbitrarily small by delaying the start. The operator norm here is uniform for any collection of old traces having common bounds after rescaling.

For the derivative probes of (O9) one should retain the intended reading on the probe's own ray. To do so a delayed interpolant can use **positive** target sign on that ray, and its subsequent modifications use negative sign only on the later rays. The first input on its own ray is a multiple of $\rho^j e^{-P\rho}$, with fixed $j$ for that direction. Since $X\ge A_0+\cot\theta |Y|$ and $\theta=\pi/2-\psi$, we have $\Re(P\rho)\ge A_0|\rho|\cos\psi$ throughout that ray sector. After normalizing the derivative estimates by $(1+|P|)^N$ the input bounds are uniform through order $N$. The corrected interpolant then has these same polynomial losses in $P$ at the chosen finite regularity order. On later rays the strict Mellin gap prevents the loss from increasing. No interpretation as an independent physical incident field is used.


## 3. Uniform bottom contour when the slopes tend to zero

In §6 of the finite proof replace the fixed-family $\beta$ by any fixed $\beta_*$ strictly between 1 and the infimum of the $\beta_m$. Take $d_T=T^{2-\beta_*}$ and use the same bottom contour $k-i d_T$. For each $m$ let $P_m=c_m(D_0+i(k-i d_T))/\sqrt2+i\gamma_m l$ where $D_0$ uses the shifted argument. Write $D_{\rm real}=\sqrt{k^2+l^2}$, $Y_0=c_m k/\sqrt2+\gamma_m l$. At real frequencies $D_{\rm real}\asymp T$,
$$
 \Re P_m=c_m(D_{\rm real}+d_T)/\sqrt2+O(d_T^2/T),\qquad
 \Im P_m=Y_0-c_m k d_T/(\sqrt2 D_{\rm real})+O(d_T^2/T)
$$
uniformly. If $Y_0$ has the same sign as $k$ and the first-order change does not reverse the sign, its magnitude does not increase at first order. When those signs differ, $|Y_0|\le\gamma_m |l|$ has fixed slack against $\sqrt{1+\gamma_m^2}D_{\rm real}/\sqrt2$ since $\gamma_m\le\sin(\pi/12)$. When the first-order change reverses the sign, the new magnitude is $O(d_T)$. These alternatives, including $k=0$ by the first or second bound, give
$$
 \Re P_m-\cot\theta_m|\Im P_m|\ge c d_T
$$
with a positive constant **independent** of $m$ for all sufficiently large $T$. This version avoids relying on a uniform lower bound for $1-\cot\theta_m$, which would be false.

If the individual propagated bounds on this contour are
$$
 C_m\epsilon_m (1+T)^C
     \left(e^{-c_m T^{1+\delta}}+e^{-cT}\right)
$$
for fixed $\delta,c>0$, with $C_m,c_m>0$ independent of the choice to delay the start further, summability to $C'e^{-c'T}$ follows by choosing $\epsilon_m$ sufficiently small. Indeed
$\sup_{T\ge1}(1+T)^C e^{c'T-c_m T^{1+\delta}}<\infty$ for each $m$, and one can require each term after multiplication by $e^{c'T}$ to be at most $2^{-m}$ for $0<c'<c$. In using this observation with the Cauchy correction in (O11), it is necessary to verify that the factors $\epsilon_m$ also cover the omitted groups and the area error. On a dyadic shell an omitted pair satisfies $\rho_i\le\eta_m T_j^{\beta_m-1}$, so after the usual absorption its residual $e^{-cT_j\rho_i}$ gains the arbitrary scalar $\epsilon_m$ by taking the first radius sufficiently large. One retains half the exponent for subsequent use. The overlapping-shell errors are treated identically. The power multiplying the derivative bound can be retained throughout the maximum principle by dividing the corrected function by $(1+P)^N$ on the right sector before the argument. When integrating the resulting derivative bound to the right, any fixed-order integral costs constants depending on $m$ and at most the same polynomial in $|P|$, by the growth of the sector map along positive real segments. For the second exponential one may use $e^{-c|P|}$ with uniform $c$, since the angles stay in a compact subset of $(0,\pi/2)$.
