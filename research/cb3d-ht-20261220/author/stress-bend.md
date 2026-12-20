# Countertests for the transverse support bound

Author-side check of [bend.md](bend.md), equations (102)–(117). This is a research note and carries no independent review verdict. The result under test is the bound on a transverse support difference, with the full mass of the physical pressure on the smaller-support side kept in the logarithm. I find no mathematical obstruction to the bound with the stated first-contact condition. The estimate does not decide (T) at all finite scales. In acoustic terminology it would be helpful to call the material a **Dirichlet body** throughout. “Hard” can suggest a different boundary condition.

## 1. Sign, translation and two radial lifts

For $v=\Phi_K*\mu$ the distributional sign is $(\Delta+K^2)v=-\mu$. The imaginary part of the cross flux on any sphere containing the source is
\[
 \Im\int(\overline p\,\partial_r v+\bar v\,\partial_r p)
 =\Im\int(\overline p\,\partial_r v-v\,\partial_r\overline p)
 =-\Im F(d).
\]
The coefficient of the scattered flux is $K/(16\pi^2)$. A Dirichlet exterior field has zero imaginary total flux, yielding precisely (102). Shifting the origin by $b\perp d$ multiplies the column by $e^{iK\omega\cdot b}$ and leaves its value at $d$ unchanged. Under scaling $x_{\rm phys}=a x$, $\partial_{\nu_x}U=a\partial_{\nu_{\rm phys}}U$ and $dS_x=a^{-2}dS_{\rm phys}$, giving the stated pressure normalization.

For fixed direction, with $l=1/r$, the normalized kernel of $r e^{-iKr}v$ is
\[
 \frac{1}{4\pi A(l)}
   \exp\left(iK\frac{-2\omega\cdot y+l|y|^2}{A(l)+1}\right),
 \qquad A(l)=\sqrt{1-2l\omega\cdot y+l^2|y|^2}.
\]
It is holomorphic near $l=0$ uniformly for $|y|\le6$, $|\omega\cdot y|\le18$. Both real signs use exactly this expression. For $l<0$, the signed distance equals $rA(l)<0$. Replacing it by the physical distance at the opposite point would give a different expression. A test is $\mu=(4\pi i/K)\delta_{y_0}$ with $d\cdot y_0=0$. It obeys (102) and $F(\omega)=(4\pi i/K)e^{-iK\omega\cdot y_0}$. The same limit $F/(4\pi)$ appears from both signs. Conjugating the source at $l<0$ would already give the wrong answer for this single measure.

To check the uniformity, truncate the Taylor series in $\omega\cdot y$ at degree $j-1$. Cauchy estimates on the disk of radius 18 give $C e^{CK}3^{-j}$ on the physical range after absorbing $Q\le e^K$. Restriction of that polynomial to the sphere has zero projection of degree $j$. Evaluation of a projected row costs $\sqrt{(2j+1)/(4\pi)}$ by the addition theorem. Thus a single numerical cutoff $AK$ bounds the sum of the high rows by a constant, including at $l=0$. At infinity summing low rows costs $O(1+K)\|F\|_2$. Equation (102) implies $\|F\|_2^2\le C\|F\|_2+C$ for $K\ge1$. This step needs the energy relation.

The low outgoing rows can be continued separately through $l=0$ after normalization. The recurrence in §2 follows by substitution, and $a_j$ is $i^j$ times a real number. On changing the sign of the radius only the radial factor is conjugated, while the complex row of $F$ is retained. The radial energy derivative has the positive sign stated there. Since the energy increases to two for $t>0$, taking $r_*$ with $1-j(j+1)/(Kr_*)^2\ge1/2$ for all $j\le AK$ gives the claimed factor two. In fact the resulting low-row bound is $O(1+K)$, so (104) has spare room. There is no quantitative geometric dependence here.

There is no inference of a pressure bound from (102) alone. To see the obstruction in the measure formulation, add an arbitrary multiple of $-(\Delta+K^2)\phi\,dx$ for $\phi\in C^\infty_c$ inside the housing. This leaves the column unchanged and adds the corresponding multiple of $\phi$ to $v$, but the mass can become arbitrarily large. This tests the abstract hypothesis, without constructing a physical Dirichlet pressure or a second body.

## 2. Branches, signs and unbounded horizontal offsets

Take $z=s-it$ and the lower contour in (105). The estimate $J\ge |s|$ follows from
\[
 (s^2-t^2+L^2)^2+4s^2t^2-(s^2+t^2-L^2)^2=4s^2L^2.
\]
At $s=0$ the contour stays much closer than $L$ to the real line. Thus $J>0$ throughout. The argument of the power has real part at least one and imaginary part between $-2t/L$ and zero. Integrating the derivative of the power up a vertical segment gives $0\le v_1/t\le 8\alpha/L$, independently of $a$. Its sharper *relative* bound (106) uses the angle of the power and
$(s+L/2)(1+s/J)\le L+s+J$ for $s\ge0$. For $s<0$ the relative bound $\alpha t/L$ suffices.

The real part of $D_y^2$ equals $p_1^2+b^2+y_2^2-t^2-v_1^2$. The small heights need $b\ge T>\delta/4$ and $\eta$ small. Larger heights are only used at $s\ge100$ with $t\le s/10$. These bounds hold throughout the vertical segment to the real axis. They furnish a holomorphic square root through the closed truncation. For the attenuation, $A_1B_1=p_1t+bv_1$ and $A_1^2-B_1^2=\Re D_y^2$ give (107) exactly. On the nonnegative side the loss from the braces divided by $b^2$ is at most
\[
    2(0.49)+10^{-4}+(0.049)^2<0.99.
\]
Here $\eta\delta$ is also small compared with $L/2$. On the negative side the dangerous positive $p_1$ is bounded by six. Hence $|B_1|<t$ and
\[
    t-B_1\ge c\,t b^2/(t^2+A_1^2).
\]
On a fixed compact $s$ interval the denominator is at most $C(1+b^2)$, uniformly as $a\to\infty$. In particular the minimum at $b$ of order $\delta$ costs precisely the factor $\delta^2$ used in (108). For $s\le-100$ and $b\le |s|$, $p_1+bv_1/t<0$, so no loss occurs. For $b>|s|$ the denominator is $O(b^2)$. The same calculation for $s\ge S$, $t=s/10$, $a\ge s^{2/3}$ gives $t-B_1\ge c s^{1/3}$, uniformly on the whole unbounded range of offsets.

## 3. Downstream interpolation for small or intermediate offsets

For $a<s^{2/3}$ and $z=s(1-i/10)$ the two terms of
\[
        w=a/z+T(2/L)^\alpha z^{\alpha-1}(1+O(s^{-1}))
\]
have limiting arguments $\arctan(1/10)$ and $(1-\alpha)\arctan(1/10)$. Both are strictly inside the first quadrant, so both real and imaginary parts are comparable to $W$ with numerical constants even as $a$ or $T$ tends to zero. Also $W\le C s^{-1/3}$. Formula (107) at $y=0$ gives (110) since $b\asymp sW$ and $t^2+A_1^2\lesssim s^2$. This avoids any phase cancellation in an expansion of $D_0-z$.

To check the interpolation itself, the quotient in (111) is regular because
\[
 E_y(l,w)=
 \frac{-2(y_3+w y_1)+l|y|^2}{A_y(l,w)+\sqrt{1+w^2}}.
\]
This proves uniform holomorphy on a numerical bidisk and a uniform bound on the quadratic Taylor remainder in $w$ on a smaller bidisk by compactness of $|y|\le6$. On the real bidisk $H$ is the normalized lift from §1 divided by $\sqrt{1+w^2}$. Points with $l=0$ are covered by continuity. At the actual complex arguments $z A_y=D_y$ by the real sign and continuation along the vertical segment, since $|w|$ and $|l|$ remain small there. Thus the exponential modulation in (115) uses $D_0-z$ with positive imaginary part.

The sign in (113) is crucial. On $|\xi|\le s^{1/4}$ one has $|l_\xi|\le C s^{-3/4}$ and $|w_\xi|\le C s^{-1/12}$. At $w=0$ the expression $l/(A_y(l,0)+1-l y_3)$ has derivative $1/2$ at zero, uniformly in $y$. Its imaginary part is nonnegative by vertical integration of the real part of its derivative. The linear coefficient $-y_1/A_y(l,0)$ has the correct sign only after using the support condition $y_1\le0$. Indeed if $B=1/A_y(l_\xi,0)$ then
\[
 \Im(w_\xi B)\ge c\Im w_\xi-C|\Re w_\xi|\Im l_\xi
       \ge (c-C s^{-3/4})\Im w_\xi .
\]
The last inequality follows from $|\Re w_\xi|\le C s^{1/4}W$ and $\Im l_\xi\le C\Im w_\xi/(s W)$. It includes the diameter where both imaginary parts are zero. This check rules out a possible uncontrolled loss of order $K W$ when $W$ is small.

On the arc the uniform remainder therefore costs $CKs^{1/2}W^2$. The harmonic measure of the arc at $i$ in the upper half-disk of radius $R_s$ is $(4/\pi)\arctan(1/R_s)$, as is seen by mapping the half-disk by $(R_s+\xi)/(R_s-\xi)$ into the first quadrant. This gives precisely the order of both errors in (114). Dividing them separately by $K s W^2$, one obtains bounds
\[
 C c_*\, \delta^3 T^{-2}s^{-1/4+1/50}
 \ \le\ 16 C c_*\,\delta\,s^{-1/4+1/50},
 \qquad C s^{-3/4}
\]
under the contradiction hypothesis. Fix $S$ large for the second bound and the previous numerical bidisk requirements, then fix the near interval through $2S$ and choose $c_*$ small for all bounds. For $s\le(2+K)^5$ the remaining negative contribution has magnitude at least a constant times
$K^{1/3}(2+K)^{-1/10}(\log(2+K))^{2/3}$, dominating the log loss. Beyond that cutoff the denominator from $l=1/z$ suffices. Bounded $K$ are excluded by decreasing $c_*$ once more since $M\ge\log(2(2+K))$. These choices involve no smooth chart or geometric compactness.

## 4. Common zeros, first contact, and parameter escape

A truncation $S'$ may depend on $K,Q,\delta$ and the fixed contour constants. It must be **independent of all three real fiber parameters**. Both end caps have $|D_y|\ge c S'$ by the real-part estimate for $D_y^2$. Formula (107) controls the sign of the phase loss on the lower halves including the limit at $t=0$. Thus $S'\gg 1+Q+2S$ suffices simultaneously, with reflection on the upper halves. Vanishing of one of the two totals on some other part of the boundary is harmless since their common zeros are excluded.

For local dependence on parameters keep the measure fixed in its original coordinates. In the kernel replace $y_2$ by $y_2-u$, and define the reflected function by conjugating the parameters as well as $z$ before complex conjugation. The positivity margins at each fixed real parameter extend to a complex neighborhood by compactness of the truncation and the source. Uniform complex radii as $a\to\infty$ are unnecessary. Finitely many common zeros occur at each parameter since the plus function is holomorphic through the closure and nonzero on the lower boundary. Each common zero can be isolated in a disk with plus function nonvanishing on the circumference. The compact complement of the disks has no common zeros at all nearby parameters. For each disk the Newton sums of its plus roots are holomorphic by contour integration, keeping multiplicity. If $C$ is their companion matrix, the determinant of the minus function evaluated by the Cauchy integral at $C$ equals the product of its values on those roots, also for repeated roots by triangularization. Taking the product over disks gives one local holomorphic equation. On the real box its zero set is locally real analytic. Closedness follows separately from compactness and the boundary exclusion. If its interior is nonempty then any relative limit point of the interior has a connected neighborhood on which the defining equation vanishes by real analytic continuation, so the interior is also closed. This justifies propagation without selecting a single zero continuously.

For $x_1>3\delta/4$ and $0<a<\delta/8$ in the shifted first coordinate the image satisfies $T>5\delta/16$, $T\le2$, $|u|<2$. The Jacobian minor for $(x_1,x_2,a)$ is $1/g(x_3)>0$ and the input set is open nonempty by the support condition. With the original second coordinate fixed the whole real fiber avoids the source since $a+Tg(s)>0$. From $-\infty$ up to the first contact with $\overline{D'}$ the connected ray lies in the unbounded common fluid, and that contact lies in its closure. The required pointwise condition therefore holds even if bounded fluid pockets exist. There is no inference from a zero in a hidden pocket. Finally, on the fixed compact truncated region and at fixed $K,T,u$, $D_y=a+Tg-y_1+O(1/a)$ uniformly on the positive-real branch. Both scattered parts are $O(1/a)$ with constants allowed to depend on $K,Q,S'$. Both plane moduli have positive minima there. This contradicts the nonempty zero fiber for all $a>0$.

## 5. Physical scope

For a zero-extended smooth Dirichlet solution each of the positive and negative parts of each real component has nonnegative distributional $(\Delta+K^2)$ image. Testing by a fixed cutoff through the housing bounds its mass by $C(1+K^2)\|U\|_2$ on the fixed enlarged ball. The signed differences give the conormal measures and thus the same bound up to a constant for their total variation. In (117) the glued core solution may also be handled by restricting the conormals of the two physical solutions to the two open inner faces. The seam contributes no mass because at each fixed pair the one-sided gradients are bounded and the side area of an excised tube is $O(\varepsilon)$. Its bound need not be uniform as the tube limit is taken for each pair first. Connectedness of the common fluid is used here for the gluing, not in (103). The zero condition on the exterior union comes from the open exterior faces and continuity. The radial multiplier in [ray.md](ray.md) with $Z=X$, $\chi=1$ gives $E\le C K E^{1/2}$ and $K^2\|U\|_2^2\le E$ on the inner observation region, uniformly for star-shaped bodies. Hence those families do have a derivative-independent volume bound.

Each transverse support gap for the core and union is strictly positive under transverse crossing since otherwise a common support point of the smooth bodies has the same outward normal on each wall. This gives no quantitative lower bound along a varying family. Neither (116) nor (117) excludes small or shrinking gaps in general. The bound concerns the prescribed experiment and does not replace either total field in a disconnected hidden fluid.
