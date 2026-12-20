# Author-side checks of the directed pressure estimate

Checked [directed.md](directed.md), equations (304)–(315) and the return to the actual common exterior, against the stated inputs of [tilted-integrated.md](tilted-integrated.md), denoted below by D. This is an author calculation, without a formal review verdict. I find no fatal gap in (305) with (304) imposed. The condition (304) must remain explicit. In D the bound (26) was obtained inside a contradiction argument. The conclusion here allows the large common exterior response quantified by $B$.

## 1. Fixed scales and weights

The global control in (306) does not need a bound on the housing radius. In D §5.3, after the absorptions, the absolute sum of the retained backward integrals is at least $cN$. For their scales $s\ge C_2 S$, the relevant intervals are inside $r\ge C_2 S/4$, in the backward cap of aperture $C/\sqrt R$. On a slightly enlarged cap $P(\omega)\ge1/2$ and thus $P(r\omega)>P_*$ when $C_2$ is large enough. Take the fixed-radius disk partition in D §6.1 with physical disk radius $R^{.49}$ on each such sphere, applied to a taper times $u$. The cutoff cost $O(R^{-.98})$ is absorbed by the ineligibility bound $R^{-.94}$. The cap taper costs $O(\sqrt R/r)$ in physical gradients. Multiplying the angular inequalities by $r$ and integrating costs at most
\[
 C R^{.94}\left(\int_{r\ge C_2S/4} r^{-1}|\nabla_\omega u|^2\,dr\,d\omega+
                      \frac{R}{S^2}N\right)
 \le C R^{-.06} N
\]
by D(14) and $S\ge cR$. This bounds the sum of $H_b^2$ for the large scales by bounded overlap. D(15) and (18) therefore discard them at cost $o(N)$ since $\mathcal V\asymp N$. On the remaining scales (18) uses only $O\cap B_{C_2 S}$ and gives $cN\le C S^{3/2}\sqrt N$. The same proof works for $P_*$ in place of $S$ since $P_*\ge cR$. In particular D(42) and its pointwise upper bound $C(1+N)$ show that $S$ dominates every fixed power of $R$. This last fact is needed when converting powers of $S$ into negligible errors.

In (307), $|h(Y')-h(Y)|\le C|Y'-Y|/(\gamma L)$ and $V_z=p_b V/(L\sqrt{1+h^2})$. For the extra denominator in $V_z$ use $\sqrt{1+a^2}\le\sqrt{1+b^2}(1+|a-b|)$. This gives the claimed ratio and gradient estimates, including for $V_z$. On the low-score region with $z>0$, (304) yields $\gamma z-2|y|\le\gamma |Y|/2$, hence $z\le5|y|/\gamma$. The sign in $h$ then gives $h\le-c|Y|/L$. For $z\le0$ this bound is direct. In particular both $V$ and $V_2$ are at most $CV_0$ there. On $|Y|\le 2L$ only an upper bound for $h$ is needed.

For (308) write $\chi$ for the stated spatial cutoff and apply D(13) with multiplier $\chi\sqrt{V_2}$. Every point in its support beats the score $P_*$ and has radius at least $c_0R$ by D(19). With $I=\int\chi^2 V_2|w|^2$, angular ineligibility at each radius gives
\[
 cR^{-.94} I
 \le C\big(R^{-1}+(\gamma L)^{-2}\big) I+
                    C(\gamma L)^{-2}M^2 .
\]
Only where $\nabla\chi$ is nonzero is the comparison $V_2\le CV$ used in the last term. The right-hand coefficient of $I$ is absorbable. The weighted gradient estimate follows from testing the room equation with $U\bar w$. Beyond any fixed positive multiple of $S^{.1}$ on the low side the weight costs $\le C S^{-40}L^{400}$, giving $S^{-37+o(1)}$ for (308) by (306). For the corresponding pressure estimate with $\sqrt U$, (306) gives $S^{-17+o(1)}$. On the high side the proof of D(22) uses ineligibility and needs D(21) only for the initial mass. Here (306) bounds that mass. With $d=|Y|$, $D=\gamma d$ and $l=\lfloor d^{.2}\rfloor$, the norm ratio is $\le C R^{.57}d^{-.8}$ and after iteration dominates every fixed power of $d,S$ on dyadic unit-ball covers. The same argument works on a fixed enlargement, by decreasing the score constant. All these costs suffice for $E=O(S^{-4})$ in the pressure step.

## 2. Orientation and the sign in (309)–(311)

The transverse convolution multiplier of $G(\cdot,z-z')$ on the selected band is $i e^{is|z-z'|}/(2s)$. Its first derivative has no point mass. For $z>z'$, $D_z$ on the exponential has eigenvalue $s$, and for $z<z'$ it has eigenvalue $-s$. Thus $(s-D_z)/i$ gives zero above and $e^{i(z'-z)s}$ below. Convolution by $J$ commutes with that propagation integral. These calculations justify (309) with the stated sign for $p-Z=G*\beta$. The exact one-sided description is for the smoothed $f$; the averaging $J$ itself has support of width $2T$.

With $S_1=s(D_y)$ and $f=-a_z-iS_1 a$, the real part of $V\bar f a$ has derivative term $-\tfrac12 V\partial_z|a|^2$. Its integral has sign $+\tfrac12\int V_z|a|^2$. At the bottom $a$ has bounded transverse $L^2$ norm by unitarity of the propagator and compact vertical support of $f$ at fixed geometry, while $\sup_y V$ tends to zero. At the top $a=0$. The remaining term is bounded by the commutator in the draft since $S_1$ is self-adjoint. Evenness of its symbol is not needed. Interpolating in $y$ with (307) and $|\nabla_y V|\le K V_z/\gamma$ gives the geometric-mean estimate there. The kernel of $s-1$ is bounded by $C_n\delta^4(1+\delta|y|)^{-n}$, so the weighted first moment is $O(\delta)$ since $\delta\gamma L=R^{1.75}$. The loss $C\delta/\gamma=C R^{-.05}$ is absorbable. Finally $e^{-i\ell S_1}$ exactly cancels the additional $+\ell$ in the propagation length of $a(z-\ell)$, giving the plus sign in (311).

## 3. Chart and physical upper pressure in (312)–(314)

Write $\omega(y)=\sqrt{1-|y|^2/S^2}\,e+y/S$, so the physical point is $(S+z)\omega(y)$ in coordinates relative to the original center. The metric in $(y,z)$ has coefficients
\[
 g_{zz}=1,\qquad g_{iz}=0,\qquad
 g_{ij}=(1+z/S)^2\left(\delta_{ij}+\frac{y_i y_j}{S^2-|y|^2}\right),
 \qquad
 \sqrt{\det g}=\frac{(1+z/S)^2}{\sqrt{1-|y|^2/S^2}} .
\]
This supplies exact radial orthogonality as well as the volume comparison. On $|Y|\le10D_0$, $\Theta-I=O(D_0^2/S)$ and its derivative is $O(D_0/S)$. Radial intervals remain single. A full occupied interval meeting $|Y|\le5D_0$ lies within $6D_0$ for large $S$ because its length is at most four. By (307), the weights at the chart point and its image are comparable with relative error $O(D_0^2/(S\gamma L))$.

For a multiplier which equals $\sqrt{U}$ in chart coordinates on the required region, cut off before $8D_0$, D(13) bounds the weighted transverse gradient and the nonnegative radial deficit of the product by $CM^2/R$. To make the radial reduction explicit, on each interval write $q$ for the weighted cut-off field. Then
\[
 \int\big(|(r q)_r|^2-\lambda_0 r^2|q|^2\big)\,dr
             =\int r^2\big(|q_r|^2-\lambda_0|q|^2\big)\,dr .
\]
Freezing $r^2$ at $b_*^2$ changes the right side after division by $b_*^2$ by at most $CS^{-1}\int (|q_r|^2+|q|^2)$. The angular measure factor $b_*^2\,d\omega$ is comparable to $dy$ on those intervals. Removing the variable $\sqrt U$ in favor of its endpoint value has relative energy cost $O((\gamma L)^{-1})$ by (307) and Cauchy–Schwarz. Both errors integrated are $o(M^2/R)$. The same argument applied with the cutoffs in $H$ and $v$ gives the stated deficit bounds for those fields without needing a graph derivative.

For bilinear transposition,
\[
       (J^t g)(y,z)=e^{iz}\int T^{-1}\kappa((u-z)/T)e^{-iu}g(y,u)\,du .
\]
Thus the carrier in (313) has positive sign. A transverse transpose reflects the convolution kernel and retains all its bounds. Its weighted envelope can be dominated by a constant times $\delta^2(1+\delta^2|y|^2)^{-3}$ by taking sufficiently many Schwartz powers, since $\delta\gamma L\gg1$. This gives the stated $D$ with $\|D\|_\infty\le C\delta$ and $|\nabla D|\le C\delta D$. The derivative of $e^{-iz}G_0/\sqrt U$ costs at most $C(T^{-1}+(\gamma L)^{-1})D$. This is a bilinear transpose calculation; a sign change here would affect the radial projection.

After the tail estimates of §1, insert $\psi\circ\Theta^{-1}$ on the physical wall. The test replacement $G_0(\Theta(Y))\to G_0(Y)$ costs $C D_0^2 M/S$ by (2) of D with the positive majorant $\sqrt U D$ pulled back using $\Theta^{-1}$ and a slightly larger cutoff. Its gradient is bounded by a constant times $\sqrt U D$ on that region before the displacement factor. Cauchy–Schwarz integrates over a length at most four in $z$ at each fixed $y$. This step does not change the pressure surface measure to planar area. The Jacobian used later belongs to the weak volume integral.

In (314) the weighted first-sine defect gives $a_0|l|\le C(\tau M D+e_H)$ with $e_H^2=\|H_z\|_2^2-\lambda_0\|H\|_2^2$. In differentiating the numerator, $\int|\nabla_y H|dz\le2\|\nabla_y H\|_{L^2(dz)}$ since the weak derivatives vanish off the occupied interval almost everywhere. The factor $D/(a_0+\tau M D)$ is bounded by $(\tau M)^{-1}$. For fixed geometry and any nonzero test, $D$ is strictly positive on the compact chart, which suffices for admissibility. The error from the upper test factor $l$ in the radial part of D(2) is controlled by $\|H_z\|_2\le a_0+e_H$, bounded $l$, and $\|a_0 l\|_{L^2_y}$ from (314). The chart metric gives no mixed angular-radial derivative. These estimates support the bound $CM(\tau+R^{-1/2}+\delta+R^{-1/2}/\tau)$.

The lower trace is killed exactly by $F$ on each interval, while the upper trace is $1-l$. Replacing $\psi G_0$ by its frozen endpoint expression times $e^{i(z-t_b)}$ costs $O(M/T)$ in both terms of the weak radial integral by the demodulated derivative and $\|F_z\|_{L^2(dz)}\le C$. At width $\pi$ the first sine satisfies
\[
      -(2i/\pi)\int_{t_a}^{t_a+\pi}e^{iz}A\sin(z-t_a)\,dz
                              =A e^{it_a}=-A e^{it_b}.
\]
The boundary conormal has precisely this sign. The length perturbation and the error off the first sine are controlled by D(16), also when $h_1<\pi/2$ by using the full norm there. Thus the bilinear pressure comparison has the indicated sign. To remove $C_\delta$ use translation along transverse segments after differentiating $v$. At each intermediate $y$ the derivative of $v$ is still supported on at most four units in $z$. The weighted first kernel moment is $O(\delta^{-1})$. This costs $O(R^{-.35} M)$, smaller than the dominant $O(R^{-.12} M)$ in (312).

## 4. Positive diagonal and the last physical coordinate conversion

For $|t-z|\le5T$, the difference of the propagation kernel and $e^{i(t-z)}I$ costs $C T\delta^2=C R^{-.18}$ in the ordered pairing. The rescaled difference of symbols has every fixed derivative of this order. The spatial ratio bound in (307) and transverse Young give the asserted $\mathcal A(V)$ pairing without counting radial levels. The $L^1$ integrals in the two vertical variables are taken separately at each transverse position.

At each fixed $y$ the support of $f_0$ fits an interval of length $4+2T<5T$ for large $R$. Therefore integration over $z-5T\le t\le z$ exhausts the ordered half of the product support. With $V$ frozen at $V_b$ the real part is half the squared modulus of the integral of $e^{iz} f_0$ times $V_b$. The error from freezing is $O(T M^2/L)$ by $|\partial_z\log V|\le C/L$. Directly $\int e^{iz}Jv\,dz=\int e^{iz}v\,dz$. On a sine of length $\pi$ the ratio of that modulus to the radial $L^2$ norm is $\sqrt{\pi/2}$. For the full $v$, the corresponding modulus differs from $\sqrt{\pi/2}\|v\|_2$ by $C(e_v+R^{-1}\|v\|_2)$ by D(16). The squared weighted deficit and the chart mass comparison therefore give a lower bound $c M^2-O(S^{-28})$ on the frozen diagonal. The error in (312) produces $C R^{-.12}M^2+CE(M+1)$, consistent with (315).

For the actual exterior contribution, eliminating the rescaled phase error and $s-1$ costs at most $CT\delta^2 MB$. The remaining transverse cutoff is moved to $V\bar f_0$. In $\mathcal A(1/V_0)$ its gradient is controlled by the $\mathcal A(V_2)$ norms of the derivative and the undifferentiated $f_0$, with the latter multiplied by $C/(\gamma L)$. This uses $V/\sqrt{V_0}=\sqrt{V_2}$. The translation cost is at most $C\delta^{-1}(R^{-1/2}+(\gamma L)^{-1}) MB$. Vertical differentiation acts on the smooth modulated averaging kernel after integration by parts, with bounded $L^1$ cost. Hence only actual $Z$ values remain, without a transverse frequency projection.

For the remaining shift let $Y'=(y,z-\ell-t)$, $|t|\le T$. For a point of the receiver support, $z\le t_b+T$, whence $z-\ell-t\le t_b-3T$. The support also gives $|Y'|\le 2D_0+7T<3D_0$, so $S+z-\ell-t>0$. These two bounds put $x_*+\Theta(Y')$ inside the radial union $O$. No condition on the vertical fiber at the uncorrected Cartesian point $x_*+Y'$ has been assumed. This distinction is necessary for steep graphs.

For completeness, on $|Y'|\le 3D_0$ the maps $\Phi_\theta=I+\theta(\Theta-I)$ are injective, by the Lipschitz constant $O(D_0/S)<1$ of the perturbation on the convex ball. They have uniformly bounded inverse Jacobians and send the ball into $|Y|\le5D_0$. Along these maps the weight $V_0$ is comparable by (307). Thus
\[
 \int_{|Y'|\le 3D_0} V_0\,|Z-Z\circ\Theta|^2
       \le C\frac{D_0^4}{S^2}\int_{|Y|\le5D_0}V_0|\nabla Z|^2
       \le C\frac{D_0^5}{S^2}B^2 .
\]
The first estimate follows by approximation in $H^1$, the second by the stated cutoff test in the true common exterior, using the zero trace. The $\sup_z$ in $B$ is taken before transverse integration. Translating the weights back by $O(T)$ is bounded uniformly. Pairing against $\|f_0\|_{L^2(V_2)}\le CM$ costs $C S^{-.75}MB$. In particular the proof needs no uniform Lipschitz bound on the original radial functions.

In the last display of §6 of the draft, division by $M\ge1$ costs at most $C E B$ from the additive pressure error and $E\ll R^{-.12}$. Thus no a priori smallness condition on $B$ is used in reaching (305). The displayed exponents leave slack for the stated $R^{-.10}$.

## 5. Suggested clarifications

* Give the chart coefficients $g_{zz}=1$, $g_{iz}=0$, and the volume factor at the first use of the weak pairing. This explicitly separates the change of variables in the weak equation from pushing a conormal measure onto a chart.
* Write the bilinear transpose of $J$ and the direction of its carrier before (313), and distinguish direction filtering from the vertical smearing of the source by $J$.
* In the last coordinate step record $|Y'|<3D_0$ and $z-\ell-t\le t_b-3T$ together. These exclude the remote opposite ray as well as the possibility of sampling above the upper endpoint in radial coordinates.
* The assumptions control the tilted score and the relative size of two weighted norms. Neither (305) nor (315) bounds the exterior term by the room mass. No unconditional match exclusion follows from the checks here.
