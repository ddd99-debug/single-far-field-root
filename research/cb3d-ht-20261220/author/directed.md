# Does one prescribed plane and the complete complex far field determine all legal three-dimensional sound-soft materials?

## Separating pressure amplification in the rooms from growth in the common exterior

Use the original conditions and §§1–5, §6 through (19), and §10 of [tilted-integrated.md](tilted-integrated.md), with the same normalized coordinates. This additional author argument concerns the first scale gap of (42).

In [ordered-pressure.md](ordered-pressure.md) a compact one-sided axial average missed the positive sign. In [causal.md](causal.md) the sign could be restored globally but was lost under a receiver weight. Use a **transverse Fourier projection and a normal derivative together**. This eliminates propagation from below exactly in a cone. The resulting test uses values outside the material. We estimate the remaining external term explicitly.

### 1. Statement

Suppose there is an exactly matched pair of distinct smooth positive radial graphs about one center, with $W>\pi$ and $R=(1-\pi^2/W^2)^{-1}$ sufficiently large. Use $X=R$ and a maximizing point $x_*=S e$ in (19), with score $P$ there. In this note impose the additional condition
\[
                        p_0=P(e)\ge \gamma=R^{-.10}.                \tag{304}
\]
This is not automatic from (26) of the integrated proof. That formula was proved under a contradiction hypothesis on growth. Here we keep (304) explicit and impose no growth hypothesis.

Use Euclidean coordinates $Y=(y,z)$ at $x_*$ with $z$ increasing along $e$ and $y\in e^\perp\simeq\mathbb R^2$. In these coordinates $z$ need not point in the incident direction. Write $w$ for the actual room field, $Z$ for the common exterior total extended by zero in $O$, and $\beta$ for its upper conormal measure as in (1). Put $L=R^2$, $p_b=400$, $K=10$ and
\[
 h=\frac{z-K\gamma^{-1}\sqrt{|y|^2+(\gamma L)^2}}{L},
 \quad V=\exp(p_b\,\operatorname{arsinh} h),\quad
 V_0=(1+|Y|^2/L^2)^{-p_b/2},\qquad V_2=V^2/V_0 .
\]
This use of $V$ for a spatial weight is local to this note. Set
\[
    M^2=\int V|w|^2\,dY,\qquad
    B^2=\int_{\mathbb R^2}\sup_{z\in\mathbb R} V_0(y,z)|Z(y,z)|^2\,dy .
\]
Both are finite at fixed geometry. Our result is
\[
                          M\le C L+C R^{-.10} B .                    \tag{305}
\]
If $M/L$ tends to infinity, the exterior amplitude in this transverse norm exceeds the weighted room norm by a factor at least $c R^{.10}$. The supremum in $B$ precedes transverse integration. No factor representing the length of a housing is used to estimate it. The weights are different. On $|Y|\le\gamma L$ the weight $V$ has a uniform positive lower bound. The result leaves large external fields open.

### 2. Geometry and weighted bounds

First $N\le C S^3$ in the notation of (4). In §5.3 of the integrated proof, denote the dyadic radii by $s$. The last retained backward boxes have absolute sum of pressure contributions at least $cN$ by (10), (12) and the discarded bounds with small fixed constants there. For $s\ge C_2 S$, at every $r\ge C_2 S/4$ no disk centered in the slightly enlarged backward cap can be eligible at radius $r$, since $P(\omega)\ge1/2$ there whereas $P_*\le2S$. Here $C_2$ is a sufficiently large fixed constant. A disk partition with scaled derivatives $O(R^{-.49})$ as in (22) bounds squared mass on each such slice by $C R^{.94}$ times the physical angular energy of the angularly cut off field, absorbing the partition cost. With weight $r$ for $|u|^2$ in $dr\,d\omega$ and (14), this gives $\sum H_b^2\le C R^{-.06} N$ in this part. Indeed the angular taper costs $O(\sqrt R/r)$ in the physical metric, and $r\ge c R$. Use (15) direct and (18) to discard these large scales at cost $o(N)$. For the others (18) is summed inside the ball of radius $C_2S$, so $\sum P_b^2 J_0\le C S^3$ with $P_b$ the factor called $P$ in (15). Hence $cN\le C S^{3/2}\sqrt N$. This also proves $N\le C P_*^3$ by using $P_*$ in the splitting.

By §10, $S$ dominates every fixed power of $R$. The crude bounds
\[
       \|w\|_{H^1}^2\le C S^3,\qquad
         \|\beta\|_{\rm TV}+\sup |Z|\le C S^3                      \tag{306}
\]
follow from (4) and the last estimates in that section. Write $E$ for a term at most $C S^{-4}$, allowing larger inverse powers before intermediate operations.

The weights satisfy
\[
 |\nabla\log U|\le C/(\gamma L),\quad
   \frac{U(Y')}{U(Y)}
       \le C(1+|Y-Y'|/(\gamma L))^{C},\qquad U=V,V_0,V_2,\partial_z V .
                                                                    \tag{307}
\]
Indeed $|\operatorname{arsinh}a-\operatorname{arsinh}b|
\le2\operatorname{arsinh}(|a-b|/2)$ and $V_z=p_b V/(L\sqrt{1+h^2})>0$. If $P(Y)\le\gamma |Y|/2$, with $P$ applied to the translated vector, then $V\le C V_0$. For $z\le0$ use the formula directly. Otherwise $\gamma z-2|y|\le\gamma |Y|/2$, hence $z\le5|y|/\gamma$ and $h\le-c|Y|/L$. Also $V\le C V_0$ on $|Y|\le 2L$ since $h$ is bounded above there.

We will use
\[
 \begin{split}
 &\int U(|w|^2+|\nabla w|^2)\,dY\le C M^2,\qquad U=V,V_2,\\
 &\int_{|Y|>S^{.1}} U(|w|^2+|\nabla w|^2)\,dY\le C S^{-28}.
 \end{split}                                                       \tag{308}
\]
For $V_2$ use a cutoff zero unless $|Y|\ge L$ and $P(Y)\ge\gamma |Y|/4$, one on $|Y|\ge2L$ and $P(Y)\ge\gamma |Y|/2$, of gradient $O((\gamma L)^{-1})$. On its support every point beats $P_*$ and has radius at least $c_0 R$ by (19). At every fixed radius repeat the ineligible-disk partition of (22), now for the room field multiplied by the cutoff and $\sqrt{V_2}$. Angular energy dominates $cR^{-.94}$ times squared norm. The radial difference in (13) is nonnegative. The $R^{-1}$ and logarithmic derivative costs are absorbed. On the cutoff transition $V_2\le C V$. This bounds weighted mass by $C M^2$. For $V$ this is the definition. Test the room equation with each weight times $\bar w$ to bound gradients using (307).

For the tail, on $P(Y)\le\gamma|Y|/2$ use $V,V_2\le C V_0$ and (306), giving the stated power since $L$ is below any fixed positive power of $S$ eventually. On the rest with $d=|Y|\ge S^{.1}$ use the proof of (22) with $D=\gamma d$. Its initial norm is at most $CS^{3/2}$ by (306). Taking $\lfloor d^{.2}\rfloor$ steps gives a factor
$(C R^{.57}d^{-.8})^{\lfloor d^{.2}\rfloor}$ summable on unit covers of dyadic shells with all fixed polynomial losses in $d,S$. This proves (308), also with $S^{.1}$ replaced by any fixed positive multiple.

### 3. Project the outgoing layer exactly

Let $\delta=R^{-.15}$, $T=R^{.12}$, $D_z=-i\partial_z$, and let $C_\delta$ denote a transverse convolution with smooth real symbol $\chi(\xi/\delta)$, equal to one for $|\xi|\le\delta$ and zero for $|\xi|\ge2\delta$, using one fixed profile. Use a real smooth symbol $s$ equal to $\sqrt{1-|\xi|^2}$ through $2\delta$, equal to one beyond $3\delta$, with $s-1=\delta^2$ times a uniformly smooth compact profile in $\xi/\delta$. Fix a nonnegative normalized smooth kernel $\kappa$ supported in $[-1,1]$ and define
\[
   (J f)(y,z)=\int T^{-1}\kappa(t/T)e^{-it} f(y,z-t)\,dt .
\]
This $J$ is an operator in this note. Define
\[
    f=JC_\delta\beta,\qquad
    a=\frac1i JC_\delta(s(D_y)-D_z)(p-Z).
\]
The plane $p$ includes the correct common phase in these local coordinates. Since $p-Z=G*\beta$, the outgoing multiplier or the two-dimensional Fourier transform in [ordered-pressure.md](ordered-pressure.md) gives
\[
         a(z)=\int_{z'\ge z} e^{i(z'-z)s(D_y)}f(z')\,dz',
       \qquad (\partial_z+i s(D_y))a=-f .                          \tag{309}
\]
For an individual sheet the factor $s-D_z$ annihilates the upgoing wave above it and multiplies the downgoing wave below it by $2s$. No jump delta appears in this first derivative of the continuous layer. The $1/i$ cancels the factor $i$ from $G$. This is a separation for the actual field, with a transverse cutoff on the test, not a physical angular truncation.

The ordered contribution satisfies
\[
                       \Re\int V\bar f a\,dY\ge0 .                 \tag{310}
\]
Indeed $a$ vanishes at the top and has bounded transverse $L^2$ norm at the bottom at fixed geometry, by (309). There $V\le C(1+|z|/L)^{-p_b}$. Integrating in $z$ gives a positive term $\frac12\int V_z|a|^2$ and a commutator with $s(D_y)$ of absolute value at most
\[
  \tfrac12\int |k_\delta(y-y')|\,|V(y,z)-V(y',z)|\,
             |a(y,z)a(y',z)|\,dy\,dy'\,dz ,
\]
where $k_\delta$ is the kernel of $s-1$. By (307) and $|\nabla_y V|\le K V_z/\gamma$ the difference is bounded by
\[
  (C/\gamma)|y-y'|(1+|y-y'|/(\gamma L))^C
                       \sqrt{V_z(y,z)V_z(y',z)} .
\]
The corresponding weighted first absolute kernel moment is $O(\delta)$ by transverse scaling and Schwartz decay since $\delta\gamma L\gg1$. The error is at most $C(\delta/\gamma)\int V_z|a|^2$, absorbed for large $R$.

The signal to be paired will be
\[
         b(y,z)=e^{-i\ell s(D_y)}a(y,z-\ell),\qquad \ell=5T .
\]
By (309),
\[
       b(z)=a(z)+\int_{z-\ell}^z e^{i(t-z)s(D_y)} f(t)\,dt.          \tag{311}
\]
The second term, paid for by testing inside the wall, will give the diagonal contribution. We first control $f$.

### 4. A pressure estimate with unrestricted numbers of radial levels

Use the norms
\[
  \|f\|_{\mathcal A(U)}=\left\|\int\sqrt U |f|\,dz\right\|_{L^2_y},
 \qquad
  \|g\|_{\mathcal B(U)}=\left\|\sup_z\sqrt U|g|\right\|_{L^2_y}.
\]
The first is normed by bilinear tests in $\mathcal B(1/U)$ by duality, or just by choosing the phase and then the normalized transverse norm. Ordered pairings restricted to $|z-t|\le 5T$ with a kernel bounded transversely by
$\delta^2 C_n(1+\delta|y-y'|)^{-n}$ for every fixed $n$ cost $C\|f_1\|_{\mathcal A(V)}\|f_2\|_{\mathcal A(V)}$ when one factor bears $V$. Use (307), absolute integration and transverse Young. This also works with an identity kernel. In particular it applies to the integral in (311), since the kernel of
\[
              e^{i(t-z)s(D_y)}-e^{i(t-z)}I
\]
has the same bounds times $C T\delta^2$, by differentiation of its rescaled symbol. No factor counting levels occurs.

Use a local radial chart
\[
         \Theta(y,z)=(S+z)\left(\sqrt{1-|y|^2/S^2}\,e+y/S\right)-Se ,
                 \qquad |Y|\le 10D_0,\quad D_0=S^{.1}.
\]
Here the origin for the output is $x_*$. The displacement from the identity is $O(D_0^2/S)$ and the first derivative error $O(D_0/S)$, by direct differentiation. Write $\widetilde w=w\circ\Theta$ and use a smooth cutoff $\psi$ equal to one for $|Y|\le D_0$, zero beyond $2D_0$, with first derivative $O(1/D_0)$. Write $v=\psi\widetilde w$, extended by zero. For fixed $y$ its support is in a single interval of length at most four. In these coordinates set
\[
               f_0=-(2i/\pi)\,J v .
\]
We claim for $U=V,V_2$ that
\[
      \|f_0\|_{\mathcal A(U)}\le C M,\qquad
      \|f-f_0\|_{\mathcal A(U)}
                    \le C R^{-.12} M+ E .                           \tag{312}
\]
The first bound follows from (307), (308) and the interval length. We give the proof of the second, including how the upper pressure is isolated if the two graphs come very close.

In the chart, on $|Y|\le 5 D_0$, the following squared quantities summed with weight $U$ cost at most $C M^2/R$:
* the squared transverse gradient of $\widetilde w$, integrated in volume,
* the radial deficit $e(y)^2=\int(|\partial_z\widetilde w|^2-\lambda_0|\widetilde w|^2)\,dz$ over whole occupied intervals meeting the indicated region, integrated in $y$ with weight at the upper endpoint.

For these estimates use (13) on the weight's square root times a cutoff through $6D_0$ tapering to zero before $8D_0$. The right side is at most $C M^2/R$ by (307)–(308). The physical angular gradient is uniformly comparable to $\nabla_y$ on this chart, with $r/S=1+O(D_0/S)$. The extra derivatives of the cutoff and weight cost at most $C((\gamma L)^{-2}+D_0^{-2})M^2$. For the deficit, apply the radial inequality to the weighted function itself. The integral of $|(r w_0)_r|^2$ on a full zero interval equals the integral of $r^2|(w_0)_r|^2$ with $w_0$ the weighted function. On each retained interval $r^2$ and $U$ can then be frozen at its upper endpoint at relative cost $C(S^{-1}+(\gamma L)^{-1})$ times the radial mass and energy. This also bounds the cost of the radial derivative on the weight by Cauchy–Schwarz. The relative errors are $o(R^{-1})$. Unweighted radial endpoints cause no differentiations of the graphs. These arguments apply equally to the cutoff field $v$ (or use its cutoff in (13)).

Take a bilinear test $g$ of norm at most one in $\mathcal B(1/U)$. The transpose of $JC_\delta$ sends it to a smooth $G_0$ with
\[
 |G_0|+|\partial_z G_0|+\delta^{-1}|\nabla_y G_0|
                         \le C \sqrt U\, D(y),\qquad
 \|D\|_2\le C,\quad \|D\|_\infty\le C,\quad |\nabla D|\le C\delta D .
                                                                    \tag{313}
\]
One choice of $D$ is the convolution of $\sup_z|g|/\sqrt U$ with a fixed sufficiently large multiple of $\delta^2(1+\delta^2|y|^2)^{-3}$. This dominates the kernel estimates by Schwartz decay with (307), and its derivative obeys the last inequality. The case $g=0$ is void. The normalized quantity $G_0/\sqrt U$ multiplied by $e^{-iz}$ has radial derivative bounded by $C(T^{-1}+(\gamma L)^{-1})D$, by the positive carrier of the transposed convolution.

The pressure integral against $G_0$ outside $|Y|\le D_0/2$ costs $E$. On the low side use the variation in (306) and $\sqrt U\le C\sqrt{V_0}$. On the high side use the unit-ball bound (2) with the last argument of (308), which permits all fixed polynomial weights. Thus insert the cutoff $\psi$ in radial chart variables. Replacing $G_0(\Theta(Y))$ by $G_0(Y)$ costs $O(D_0^2/S)M$ by (313) and (2). In detail the error is bounded by $C(D_0^2/S)\sqrt U D(y)$ since (307), (313) give comparability in this small displacement. The positive majorant with a slightly larger cutoff has integral against $|\beta|$ bounded by $C M$ before the small factor by the second inequality of (2), (308), the interval length and $\|D\|_2\le C$. All these tests are pulled back by the chart for spatial pairings.

We can suppose $M>0$. Let $t_b=b_*(\omega)-S$ and $t_a=a_*(\omega)-S$. On full intervals meeting the support of $\psi$ take $H=\sqrt U\,\widetilde w$, $a_0=\|H\|_{L^2(dz)}$, $\tau=R^{-1/4}$, and
\[
 F(y,z)=\frac{c_W\int_{-\infty}^z |H(y,t)|\,dt}{a_0(y)+\tau M D(y)},
      \qquad l=1-F(y,\infty).
\]
Use a smooth cutoff on $H$ equal to one through $3D_0$ and zero past $4D_0$, so all integrals are defined on the chart. With $c_W$ from (16), the radial estimate and differentiation of a Hilbert norm give
\[
 \begin{split}
 |F|+|l|+\|F_z\|_{L^2(dz)}&\le C,\\
 \|a_0 l\|_{L^2_y}&\le C M(\tau+R^{-1/2}),\\
 D(y)(|\nabla_y F|+|\nabla_y l|)
   &\le C\left(\|\nabla_y H\|_{L^2(dz)}/(\tau M)+|\nabla_y D|\right).
 \end{split}                                                       \tag{314}
\]
In the second line one may apply (16) directly to $H$, with the preceding radial estimate for the cut-off weighted function. In the last use $D/(a_0+\tau M D)\le1/(\tau M)$ and the interval length. The apparent denominator is harmless for admissibility: at fixed geometry for a nonzero test $D$ is strictly positive on the compact chart. The last line has transverse $L^2$ cost $O(R^{-1/2}/\tau+\delta)$, uniformly in $z$ with the majorant shown.

The residual pairing at the upper wall against $\psi G_0 l$ is bounded by
\[
            C M(\tau+R^{-1/2}+\delta+R^{-1/2}/\tau).
\]
Use (2) on the absolute product. The term without derivatives of the test uses (314) and $\|D\|_2\le C$. The same holds when a radial derivative hits $G_0$ or the cutoff: the needed bound for $\|H_z\|_{L^2(dz)}|l|$ follows from
$\|H_z\|_2\le a_0+(\int|H_z|^2-\lambda_0|H|^2)^{1/2}$ and bounded $l$. Transverse derivatives cost at most the last two terms and the cutoff cost $O(1/D_0)$ by (313)–(314) and the gradient bounds. All uses of Cauchy–Schwarz first integrate in an interval of length at most four.

Test the second equation of (1) against $\psi G_0 F$. The bottom trace vanishes and the upper trace gives the desired pairing up to the last error. The transverse part costs at most $C M R^{-1/2}(\delta+R^{-1/2}/\tau+D_0^{-1})$ by the transverse gradient estimate and (313)–(314). In radial variables the volume factor is $1+O(D_0/S)$, so replacing it by one costs $O(D_0/S)M$. It remains to evaluate
\[
 \int\!\int\left[\partial_z\widetilde w\,\partial_z(\psi G_0 F)
                                 -\widetilde w\,\psi G_0 F\right] dz\,dy .
\]
On each contributing interval replace $\psi G_0$ by $\psi(y,t_b) G_0(y,t_b)e^{i(z-t_b)}$. By (313) with the demodulated derivative the cost in the pairing is $O(M/T)$, including the derivative error. Apply the one-dimensional calculation of §8.4 of the integrated proof, with $z$ instead of $r$, leaving $F$ fixed. More explicitly, on lengths $h_1\ge\pi/2$ the first radial sine $A\sin(\pi(z-t_a)/h_1)$ differs from $\widetilde w$ in $H^1$ by $C e(y)$. Integration by parts on the sine against $e^{iz}F$ gives
\[
  -(\pi/h_1) A e^{it_b}(1-l)+(\pi^2/h_1^2-1)\int w_1 e^{iz}F\,dz .
\]
Here $w_1$ is that sine. The last term costs $C(e(y)+R^{-1}\|\widetilde w\|_2)$ by (16), as does replacing the first term without $l$ by $-(2i/\pi)\int e^{iz}\widetilde w\,dz$, since that formula is exact at $h_1=\pi$ for a sine and depends Lipschitz continuously on length after rescaling. The term involving $l$ is bounded by the second line of (314) after multiplication by the endpoint factor and integration. On shorter rays use the whole-norm bound $C e(y)$ of (16). Restoring $\psi G_0$ inside the remaining volume pairing costs $O(M/T)$.

Consequently
\[
              \left|\int G_0\,d\beta+\frac{2i}{\pi}\int G_0 v\,dY\right|
                            \le C R^{-.12}M+ E .
\]
Duality gives this bound for $\|f+(2i/\pi) JC_\delta v\|_{\mathcal A(U)}$. To remove $C_\delta$ from the latter term, use $\int k=1$ for its kernel and integrate the transverse derivative of $v$ on segments. The derivative norm in $\mathcal A(U)$ is at most $C M/\sqrt R$, by the transverse bound and interval length (the derivatives vanish almost everywhere off the intervals). The weighted first kernel moment is $O(1/\delta)$ by (307). The $J$ operator is bounded in this norm by (307). This proves (312).

### 5. A positive diagonal with the exact direction filter

Test (311) by $V\bar f$ and take real parts. The first term is nonnegative by (310). In the second term replace $f$ in both positions by $f_0$ and the propagator by $e^{i(t-z)}I$. By (312) and the ordered pairing estimate at the start of §4 the cost is
\[
             C(R^{-.12}+T\delta^2) M^2 + C E (M+1).
\]
At fixed $y$, $f_0$ lives on a single interval of length $\le 4+2T<\ell$. Freeze $V$ at any point on this interval, writing the frozen value as $V_b$. The relative error is $O(T/L)$, by $|\partial_z\log V|\le C/L$. The remaining ordered real part on each ray is
\[
 \frac12 V_b\left|\int e^{iz} f_0(y,z)\,dz\right|^2
       =\frac{2}{\pi^2} V_b\left|\int e^{iz}v(y,z)\,dz\right|^2 .
\]
Here the normalization of $\kappa$ and the exact demodulation in $J$ were used. Its integral is bounded below by $c M^2-E$ for sufficiently large $R$, by the first sine estimate of (28) or directly as follows. For a sine at length $\pi$ the modulus of the integral against $e^{iz}$ equals $\sqrt{\pi/2}$ times its $L^2$ norm. The difference at length $h_1$ is bounded by $C(e_v+R^{-1}\|v\|_2)$ for the full $v$, by (16) and the argument after (314), including the case of a short interval. Here $e_v$ denotes the deficit norm for $v$. Use the weighted squared deficit bound after (308), and
$\int V |v|^2=(1+O(D_0^2/S))M^2+O(S^{-28})$ by the chart, (307) and (308). We deduce
\[
                  \Re\int V\bar f b\,dY\ge c M^2-C E(M+1) .         \tag{315}
\]

### 6. Returning to the actual sampled field

The map sending $p-Z$ to $b$ is bounded in $\mathcal B(V_0)$ uniformly. Indeed the transverse multiplier, including $e^{-i\ell s}$, is a smooth compact profile at scale $\delta$, uniformly with all fixed rescaled derivatives since $T\delta^2=o(1)$. Move the one $z$ derivative to the modulated averaging kernel, still of bounded $L^1$ norm. The weights under all these translations are controlled by (307). In particular the part from $p$ costs $C L$ by transverse integration, and the part from $Z$ costs $C B$. Since $\sqrt{V_2}\sqrt{V_0}=V$, the plane contribution in (315) is bounded by $C(M+E)L$, and replacing the receiver $f$ by $f_0$ in the external part costs $C(R^{-.12}M+E)B$.

In this last external pairing replace $C_\delta$, $s(D_y)$, and $e^{-i\ell s(D_y)}$ by the multipliers $1,1,e^{-i\ell}$ respectively. This is a pairing estimate, not a norm assertion about $Z$ after deleting frequencies. To see it, first replace the phase and $s$ on the cutoff band, at cost $C T\delta^2 M B$ by the same kernel bound with this small factor. Now transpose $C_\delta-I$ to the receiver $V\bar f_0$ and integrate the transverse derivative on segments as in §4. The norm of that derivative in $\mathcal A(1/V_0)$ is at most
\[
              C (R^{-1/2}+(\gamma L)^{-1}) M
\]
by (307) and the transverse energy estimate for $v$. Thus this replacement costs $C\delta^{-1}(R^{-1/2}+(\gamma L)^{-1})M B$.

Only samples of $Z(y,z-\ell-t)$ with $|t|\le T$ remain, for $(y,z)$ in the support of $f_0$. Their kernels have bounded $L^1$ norm, including the differentiated kernel. In radial chart variables these points are strictly below the upper radius, since $z\le t_b+T$ and $\ell=5T$, and have positive physical radius. Hence **$Z(\Theta(y,z-\ell-t))=0$**. We justify the error of this last change of coordinates. The extended field belongs locally to $H^1$ with the energy estimate
\[
                 \int_{|Y|\le 5D_0} V_0 |\nabla Z|^2
                                  \le C D_0 B^2 .
\]
Test the homogeneous equation in the common exterior by a cutoff through this ball, supported within $6D_0$, times the weight and $\bar Z$. The zero trace eliminates the boundary term and (307) bounds the weight derivative. The volume integral of $V_0 |Z|^2$ over that support is bounded by $12D_0 B^2$ by definition. Line integration for a smooth approximation to $Z$ along the interpolation between $\Theta$ and the identity, whose intermediate Jacobians are uniformly close to one, gives weighted $L^2$ error $C(D_0^2/S)\sqrt{D_0}B$. The bounded shifts of size $O(T)$ preserve comparability of $V_0$. Here we pair with $\|f_0\|_{L^2(V_2)}\le C M$ by the same convolution estimate and (308). The cost is at most $C S^{-.75} M B$.

Combining with (315) gives for $M\ge1$
\[
         cM^2\le C(M+E)L+
                    C(R^{-.12}M+E)B+C E(M+1).
\]
The displayed estimates for $E$ and $S$ imply (305), with room in the powers. The case $M<1$ is immediate.

### 7. What remains

The new constraint is for high room mass at a specified tilted support satisfying (304), with arbitrary total housing and no bound on fields outside it. The causal one-dimensional approach had a sign error after localization. The exact incoming projection has instead produced the term involving $B$. This is the cost of using the extended common field at points outside the known interior. The assumptions do not place that field below $C R^{.10} M$ with a sufficiently small constant. Also (42) forces amplification in at least one true total, which by itself does not give the required lower bound on $M$ near every support. In particular a large response mainly in the common exterior has not been eliminated. No physical closure, or unconditional radial exclusion, is claimed.
