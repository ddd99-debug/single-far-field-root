# NHF29. Localizing the angular phase gives a sharp bank-dependent upper bound on a later Green depth

Use the physical fixed test and the common levels $n$ and $m=n+h$ of NHF29-increments for fixed $h>0$, chosen also for NHF29-envelope. Write $\Phi_m$ for the exterior map at the later threshold and $a_0=2/k$. Consider the designated coordinate $x$ and its actual high mark $a$ at the **earlier** graph stop, on the event $E$ of NHF29-increments. The same conclusion holds for a single-coordinate contact. Then in probability given $E$,
\[
 \boxed{\quad
  \frac{n\log n}{D_m}\,g_m(x)
       \ \le\ \frac{\pi h}{2}\,
            \operatorname{sech}\!\left(\frac{\pi\,\Re(a/n)}{2a_0}\right)
                    +o_{\Pr}(1) .\quad}                              \tag{1}
\]
The qualifier on (1) means that the positive excess over the displayed right-hand main term tends to zero in probability. There is no conditioning on the later contact. The argument is a pointwise maximum version of NHF29-frequency, with analytic localization in the horizontal coordinate. It does not require control of a choice of an inverse graph on a whole strip.

## 1. Localized Taylor subtraction

Fix an interval $I\subset\mathbb R$ of finite positive length, a sign $\sigma$ and a positive constant
\[
        \beta<\inf_{t\in I}\frac4\pi\cosh\left(\frac{\pi t}{2a_0}\right).
\]
For sufficiently small fixed $\epsilon>0$ let
\[
 \chi_m(Y)=\sqrt{\epsilon m/\pi}\int_I
                 \exp\{-\epsilon m(Y-u+\sigma i a_0)^2\}\,du,\qquad
 L_m(Y)=\exp(-2m+\sigma ikmY)\chi_m(Y).
\]
With $p=\Re Y$, $v=a_0+\sigma\Im Y$,
\[
  |\chi_m(Y)|\le e^{\epsilon m v^2},\qquad
  |L_m(Y)|\le C\sqrt m\,
     \exp\{m(-kv+\epsilon v^2-\epsilon\,\operatorname{dist}(p,I)^2)\}.
                                                                    \tag{2}
\]
On compact subintervals of the interior of $I$ and $|v|=O(\log m/m)$ one has $\chi_m(Y)=1+o(1)$ uniformly, by comparison to the Gaussian integral over the full line. The latter remains 1 after an imaginary shift by contour deformation.

Take the disk function $W(Y)=\tanh(\pi Y/(4b))$, where $b>a_0$ is a fixed sufficiently small enlargement chosen below, and write $A$ for its inverse from the disk to the strip of half-width $b$. There exists a fixed $u_0>0$ so that
\[
       \sup_{|w|=e^{-u_0}} |L_m(A(w))|
                  \le C\sqrt m\exp\{-(\beta+\eta)m u_0\}             \tag{3}
\]
for some fixed $\eta>0$. Here are the choices. Take $u_0$ small and $b=a_0+u_0^2$. On the contour near the selected bank and for bounded $p$,
\[
    -\log|W(Y)|=
       \frac{\pi}{2b}\operatorname{sech}\left(\frac{\pi p}{2b}\right)
                    (b+\sigma\Im Y)+O((b+\sigma\Im Y)^2)
\]
by differentiation of the hyperbolic tangent. The expansion is uniform on fixed compact horizontal intervals. In particular $kv/u_0$ tends uniformly to $(4/\pi)\cosh(\pi p/(2a_0))$ there. Take a fixed small enlargement of $I$ in which this exceeds $\beta$ by a fixed margin. For those $p$ on this bank the quadratic correction in (2) is $O(u_0^2)$, so (3) follows. On the opposite bank with bounded $p$, $v$ tends to $2a_0$, and $-kv+\epsilon v^2$ is bounded strictly below zero for small enough $\epsilon$. For $p$ outside the enlarged interval, including unbounded $p$, $-kv+\epsilon v^2\le C u_0^2$ because $-u_0^2\le v\le2a_0+u_0^2$. Use the strictly negative distance correction. These choices prove (3).

Remove the Taylor polynomial $S_m(w)$ of $L_m(A(w))$ through degree $\lfloor\beta m\rfloor$. By (3) that polynomial is exponentially small on $|w|\le1+c_*$ for a sufficiently small fixed $c_*>0$. At fixed bounded $a$, $Y=a/m$, the remaining series has the bound
\[
        |L_m(Y)-S_m(W(Y))|
                     \le \exp(-\beta m\log m+O(m)).                  \tag{4}
\]
The constants can depend on the chosen fixed compact range and interval.

## 2. Bounding the localized test on the entire incidence

Use the upper-level disk coordinate $z$ and $x=\Phi_m(z)$ over
\[
               r_0=C_0\ell_m\le |z|\le r_1=e^{-m^{-2}} .
\]
The initial radius is chosen as in NHF29-envelope, hence $|x|\le1/8$. All heights at $r_0$ are in a fixed bounded range by R2243. On the whole annulus the short-test radial propagator estimate of NIB29-inverse §1 gives
\[
         |\Im a|\le a_0 m+C\sqrt{|a|}+C\log m.                       \tag{5}
\]
Indeed the radial length up to this depth is $O(1+\ell_m\log m)$ by N183 (4) and the homogeneous propagator costs at most $\exp(C\sqrt{|a|})$. At every height with $|a|\ge3$ use the true growing-plane sign, and enlarge constants for smaller heights. Thus for bounded $|Y|$ the heights are in $|\Im Y|<b$ at large $m$, and for large $|Y|$ one has $|\Re Y|\ge|Y|/2$ uniformly. It follows, taking a sufficiently large fixed split between the two regions, that $W(Y)$ is holomorphic on all these labels and $|W(Y)|\le1+c_*$, since the hyperbolic tangent tends to $\pm1$ exponentially in $|\Re Y|$ uniformly in the imaginary part.

Fix small $\delta>0$. In (1) of NHF29-envelope one can use $C_\delta=1+\delta$ after rechoosing $D$. Indeed on $R\le r_\delta$ in that note the early term is negligible in mean, the short anchor has normalized modulus at most $1+O(e^{-m})$ and the weighted late sum is $\le C_\delta' R$ for $r_\delta$ small enough, by the displayed sum there and the eighth-power weight. Choose $r_\delta$ to absorb the latter by $\delta/2$. On $R>r_\delta$ the remaining positive logarithmic cost is bounded by $C_\delta''(R_0^2+R_1^{8/5})$, with a constant allowed to depend on $r_\delta$. The proof of the same negligible boundary mean and outer bound follows. We choose $\epsilon$ in §1 small depending on $\delta$ as necessary.

On each label consider the holomorphic test
\[
 T=D(z)^3\, a e^{-\delta Y^8}\{L_m(Y)-S_m(W(Y))\}.                   \tag{6}
\]
We claim
\[
                     |T|\le e^{C\delta}+o(1)                       \tag{7}
\]
uniformly for the entire annulus, with $C$ independent of $\delta$. The Taylor polynomial part costs $o(1)$ by the uniform bound on $W$, (5), and the taper. Indeed by (5) one has
$\Re Y^8\ge |Y|^8/2-C$ for all labels and large $m$. This uses $|\Im Y|\le a_0+1+ C\sqrt{|Y|/m}$, so at sufficiently large $|Y|$ the ratio $|\Im Y|/|Y|$ is uniformly small. For $|a|\le m a_0/2$ the other part is exponentially small by (2) and small $\epsilon$. For $|a|\ge m a_0/2$, $|x|\to0$ uniformly by escape. The exact cancellation and the sharpened envelope give
\[
       |D|^2 |a| e^{-k m v}
             \le (1+o(1))(1+\delta)^2
                        \exp(\delta \max(1,|Y|)^8/8).               \tag{8}
\]
If $0\le v\le 3a_0+1$ and $v\ge C_1\log m/m$, use (2) in its first form with $-kv+\epsilon v^2\le-kv/2$. This gives $o(1)$ after taper for large $C_1$. For $|v|\le C_1\log m/m$ the first estimate in (2) gives $|\chi_m|\le1+o(1)$, and (8) suffices. For $-(3a_0+1)\le v< -C_1\log m/m$, retain the extra factor $|D|$ from (6), bounding it by the square root of (8) divided by $|a|^{1/2}e^{k m |v|/2}$. This absorbs $\exp(\epsilon m v^2)$ and leaves the taper with a negative leading exponent. Finally, if $|v|>3a_0+1$, (5) implies $m v^2\le C' |Y|$ and $|Y|\ge c m$. Therefore the first estimate in (2) together with (8) costs only $\exp(C'\epsilon |Y|)$ beyond the previous factors, absorbed by the remaining taper uniformly. These bounds prove (7).

At the initial circle $|z|=r_0$, (4) bounds (6) by $\exp(-\beta m\log m+O(m))$. Harmonic interpolation on the annulus using (7) gives at every label
\[
 \log|T|\le C\delta+o(1)-
     \frac{\beta m\log m-O(m)}{\log(r_1/r_0)}
                           (g_m(x)-m^{-2}).                          \tag{9}
\]
To justify this with all marks, compare on the normalized incidence to the affine harmonic function of $\log|z|$ on the right. Each compact subannulus has a compact range for the heights above any fixed positive lower bound. Labels tending to zero have $T\to0$ uniformly at fixed $m$, and cannot produce a positive excess. One may first truncate below a sufficiently small positive modulus of $a$. The maximum principle, including ramified points in local charts, proves the comparison. The inner-circle estimate uses the coefficient $\beta$ with an $O(m)$ loss including the integer rounding. No limiting exchange in a count of inverse sheets enters this step.

## 3. The earlier physical high marker

At the earlier stop the specified mark satisfies $Y=a/m$ with $\Re Y$ in a compact bank window and $v=O(\log m/m)$ by NDT28-phase. Moreover
\[
                   |a|e^{-k m v}=(1+o(1))e^{-2h}.
\]
The designated projection, run only to the earlier graph stop, is a time-changed disk Brownian motion for the later map, starting at $O(\ell_m)$ in disk coordinates. The submartingale bound for $|1-D|^2$ and the disk Poisson kernel from that start show
$\mathbb E|1-D(z)|^2=o(D_m/\log m)=o(\alpha_n)$.
Hence $D(z)=1+o_{\Pr}(1)$ conditional on $E$. The start of the interpolation annulus has bounded heights, as do all points with $|z|\le r_0$, so this large mark has $|z|>r_0$. If $|z|>r_1$, (1) is automatic. Elsewhere, on compact subintervals of the interior of $I$, the test (6) has
\[
                    \log|T|\ge -2h-C_I\delta-o_{\Pr}(1).
\]
Use (9), $\log(r_1/r_0)=D_m+O(1)$ and $m=n+h$. First let $\delta$ decrease to zero through a countable sequence, then use arbitrarily small intervals with $\beta$ increasing to the indicated local coefficient. Finite compact covers for each tolerance yield (1), with no assumption about an angular density of the selected event within its bank.

The particularly small upper depth is obtained only where a genuine high mark is present. There is no converse lower bound on the Green depth accumulated on reaching a specified later threshold. Its harmonic average on the *whole* earlier contact law need not be concentrated at the high events.
