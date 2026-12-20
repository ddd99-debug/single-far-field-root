# Does one prescribed unit plane's complete complex far field determine every legal three-dimensional sound-soft obstacle?

## A logarithmic gap for general pairs of smooth radial graphs

Author's derivation. The starting estimates are [polar.md](polar.md), [aperture.md](aperture.md) and the detailed recalculation in [stress-aperture-kernel.md](stress-aperture-kernel.md). The changes below remove the half-turn, the spherical Hardy assumption it supplied, the pole label obstruction and any prescribed bound on the largest radius. In particular they apply to strictly nested radial graphs. The assertion remains a necessary condition near the critical radial width. It does not decide (T) or general CB.

### 1. Statement

Let $A,B$ be distinct legal materials in the original problem with the full complex far fields of the same prescribed coefficient-one plane equal. Assume both have smooth positive radial functions about the **same** point. Use lengths multiplied by $k$, origin at the point, rotate the incident direction to $e_3$ and remove the common constant incident phase. Thus $p=e^{iz}$, $a,b$ are the two radii, and write
\[
 a_*=\min(a,b),\quad b_*=\max(a,b),\quad W=\max(b_*-a_*),
 \qquad O=A\cup B .
\]
No symmetry of the materials or special choice of incident axis in the radial frame is required. One can take as geometric cases strict nesting in either order and any number of regular crossing curves. These exhaust distinct matched positive smooth graphs by the exposed contact result R27. All common fluid is connected to infinity along rays. For ease of checking, the only local implication needed from the exposed contact argument is recalled below.

One necessarily has $W>\pi$. For sufficiently small $\epsilon=1-\pi^2/W^2>0$,
\[
 \boxed{\quad \log\min\{|A|,|B|\}\ \ge c\,\epsilon^{-1/25}.\quad}      \tag{A1}
\]
All constants in the estimate are numerical. Volumes here are normalized. In particular for any such equal pair, after decreasing $c$ one has in physical units
\[
 k W_{\rm phys}\ \ge\
 \pi+\frac{c}{\big(1+\log(1+k^3\min\{|A_{\rm phys}|,|B_{\rm phys}|\})\big)^{25}} .
\]
The same exponential lower bound as (A1) holds for $\int_O(1-\omega_3+(1+r)^{-2})\,dx$ and for the weighted actual room mass $N$ below. This excludes an exponentially growing volume range even if the largest radius is arbitrarily large for the given volume. No uniform slope or inradius estimates are used.

The local contact check uses finite boundary order of a nonzero actual Dirichlet solution on a smooth own wall, as in the finite-order input to R27. At any boundary point of $\{a<b\}$ with $a=b$, use coordinates $(y,t)$ on an angular chart with $r=a(y)+t$. Write $H=b-a$. The smooth actual $U_A$ vanishes at $t=0$ and at $t=H$ on the open $H>0$ set. For all derivatives at an accumulating point one therefore has the identity of jets
\[
 \partial_t U_A(y,0)=-H(y)\int_0^1(1-s)\partial_t^2 U_A(y,sH(y))\,ds .
\]
This follows by smooth extension at fixed geometry, Taylor's formula on the open set and passage to its boundary. If $H$ starts at order two or higher and $U_A$ at order $m<\infty$, the right side vanishes through order $m-1$, also when $m=1$. The first homogeneous polynomial of $U_A$ in physical coordinates is harmonic. It vanishes on the tangent plane and has zero derivative there in the transverse radial direction, forcing that polynomial to vanish. This is impossible. The other sign gives the same argument. An open region of equality could not have a boundary approached from the mismatch, so either the graphs agree everywhere or all zeros are regular. Alternatively, the theorem for strictly nested or transversely meeting graphs uses no contact result at all.

### 2. Exact room identities and a lower bound for the illuminated volume

Write $Q_1=B\setminus\overline A$, $Q_2=A\setminus\overline B$. Use the actual $U_A$ on $Q_1$ and $U_B$ on $Q_2$, extended by zero elsewhere, and let $w$ denote their sum. Its upper trace is zero by Rellich and continuation in the common exterior. On each occupied radial interval the upper outward derivative is the envelope pressure $\beta$ of (230), with surface measure understood. The identities and inequalities of §1 of [the kernel calculation](stress-aperture-kernel.md) hold without a change. In particular the two fields are needed only on their own sides, and
\[
 F^s=-G*\beta,\qquad
   \int\varphi\,d|\beta|\le C\int |w|[(\Delta+1)\varphi]_+\,dx,\qquad
   \int\varphi\,d|\beta|\le
    C\int(|w|\varphi+|\nabla w||\nabla\varphi|)\,dx                   \tag{A2}
\]
for nonnegative tests as in (230). Here $Z$ is the common exterior total extended by zero in $O$, $F^s=Z-p$ and $G=e^{ir}/(4\pi r)$. Empty rooms make no contribution.

Set $u=rw$. Unless $dx$ is displayed use $dr\,d\omega$ in the radial energy integrals. Put
\[
 M=\int|u|^2,\quad N=\int r|u|^2,\quad
 D_2=\int r^{-2}|\nabla_\omega u|^2,\quad D=\int r^{-1}|\nabla_\omega u|^2 .
\]
The actual total cannot vanish on any occupied open room by continuation in its connected own exterior. By (P3), which follows by testing the equation for $u$ by $\bar u$ and $r\bar u$ and taking real parts,
\[
 M=\int|u_r|^2+D_2,\qquad N=\int r|u_r|^2+D .
\]
The radial Dirichlet inequality gives $D_2\le\epsilon M$. If $\epsilon=0$, $\nabla_\omega u=0$ and the equality case is radial on a common interval, with only its first sine allowed. Here and below there are at least **two** real independent modes. Indeed choose any nonempty room sign and the corresponding actual field. No nonzero real projection can vanish on that open set, since continuation of the real Helmholtz solution in the own exterior would make the same projection vanish at infinity up to its outgoing decay, contrary to $e^{iz}$. Thus $\epsilon>0$ and we can assume $W\le4$. Every real combination on that sign, zero extended, obeys the same energy identities and radial inequality.

We will need a radial scale $s\ge c\sqrt R$ with $R=\epsilon^{-1}$ such that
\[
                |\{\omega:b_*(\omega)\ge s\}|\ge c R/s^2.           \tag{A3}
\]
To prove this take two real orthonormal modes $u_i$ on the chosen sign in $L^2(dr\,d\omega)$, multiplying the physical fields by $r$ as above. For this paragraph use probability angular measure, with the modes normalized accordingly. Some mode has squared mass at least a numerical $\delta>0$ at $r>c_0\sqrt R$ for small fixed $c_0>0$. Otherwise each has tail at most $\delta$. On the lower interval $I=(0,c_0\sqrt R)$ the sum of the two angular variances, integrated in $r$, is $\le C c_0^2$ by $D_2\le R^{-1}$ and spherical Poincaré with the mean removed. Write $\bar u_i(r)$ for the angular means. Also the sum of the nonnegative radial deficits
\[
 e_i^2(\omega)=\int(|(u_i)_r|^2-(1-R^{-1})|u_i|^2)\,dr
\]
has average $\le 2/R$. Thus there is a ray with
\[
 \sum_i\left(\|u_i(\cdot,\omega)-\bar u_i\|_{L^2(I)}^2
                      +e_i^2(\omega)\right)\le C(c_0^2+R^{-1}).
\]
Both modes on that ray lie within $Ce_i$ in $L^2(dr)$ of the same one-dimensional first-sine space, by the second radial eigenvalue. For an empty interval use the zero space. A unit real combination annihilating the two first projections on that ray has mean on $I$ of norm $\le C(c_0+R^{-1/2})$, and its variance there is $\le C c_0^2$. Its tail mass is $\le 2\delta$. This contradicts norm one for suitably small fixed $c_0,\delta$ and large $R$.

For the mode with that much tail mass, averaging $D_2$ supplies a nonzero slice at some $s\ge c_0\sqrt R$ with
$\|\nabla_\omega u_i(s)\|_2^2\le C s^2 R^{-1}\|u_i(s)\|_2^2$. For any nonzero $H^1(S^2)$ function $v$ the area of its support up to null sets is at least
\[
 c\|v\|_2^2/(\|v\|_2+\|\nabla_\omega v\|_2)^2 .
\]
This follows by Cauchy–Schwarz and $\|v\|_4^2\le C\|v\|_2(\|v\|_2+\|\nabla_\omega v\|_2)$, the latter by $W^{1,1}\subset L^2$ on $|v|^2$. The embedding in two dimensions follows in a finite atlas with a partition by bounding a compactly supported function by each of its two coordinate line integrals of the absolute derivative, multiplying and integrating. This proves (A3).

Use
\[
 \mathcal V=\int_O(1-\omega_3+(1+r)^{-2})\,dx,\qquad
 \mathcal V_*=\mathcal V+s^{-1}|O\cap\{s/4<r<s/2\}|.
\]
The whole indicated segment lies in $O$ along the directions in (A3). Consequently $\mathcal V_*\ge c R$, even if all the large-radius spread were at the *forward* pole.

### 3. Physical pressure without angular symmetry

The useful form of (P5) is still
\[
 N\le C\int_{\partial O} (x\cdot\nu)|\beta_{\rm dens}|^2\,dS
       = C\mathcal B .                                              \tag{A4}
\]
Here $\beta_{\rm dens}$ is the surface density of (A2). The positivity uses radial star shape. In (P6) use first $g=r$ over both signs. The left side is $M+\int|u_r|^2-D_2=2(M-D_2)$, so $M\le C\mathcal B$. On every ray
\[
 \int\frac{|u|^2}{r}\,dr\le
 \|u\|_2\left(\int\frac{|u|^2}{r^2}\,dr\right)^{1/2}\le 2\|u\|_2\|u_r\|_2
\]
by integration of $(1/r)'$ and the endpoint traces. The radial inequality on $\sqrt r\,u$ gives
\[
       D\le R^{-1}N+\tfrac14\int |u|^2/r\le R^{-1}N+C M .
\]
Now apply the averaging multiplier of polar §3 to $u$ on both signs together. For clarity, use dyadic bands $r\sim S\ge32$, cutoffs $\chi_S$ summing to one above 64, with derivative $O(S^{-1})$. For each $S$ put $V_S=\mathbf1_{S/4<r<4S}|u|^2$, $m_S=\int V_S\,dr$. Use the positive angular average with kernel proportional to $\exp(-\sqrt{1+S^2|\omega-\theta|^2})$, writing a bar for this average. For bounded increasing $0\le G_0\le1$, bounded derivative and $G_0'\ge c$ on $[-4,4]$, take
\[
 g=r\sum_S\chi_S(r)\frac{\int G_0(r-t)\overline V_S(t,\omega)\,dt}
                                      {\overline m_S(\omega)}
\]
with empty bands omitted. The logarithmic kernel gradient is bounded by $S$. Thus $|\nabla_\omega g|\le C r^2$ and $g_r$ differs by $O(1)$ from $r$ times the weighted average of $G'_0$. The flux inequality (P6) follows separately on each room with the upper sign positive and the lower sign negative. Its cross term is bounded by $C\sqrt{ND}$ and the negative angular contribution by $CD$. The radial leading mass term is at least $cN-C M-C\sqrt{ND}$. Indeed on occupied rays in the band the unaveraged normalized density sees distances at most four. Its normalized $L^1$ difference from the averaged one is bounded by $2\int |V_S-\overline V_S|dt/m_S$ where $m_S>0$. After integration this costs at most $C\sum S\int |V_S-\overline V_S|\,dr\,d\omega\le C\sqrt{ND}$ by the angular kernel's first moment $O(S^{-1})$ and integrating the gradient over short spherical arcs. The $O(1)$ remainder in $g_r$ and small radii cost $CM$. Hence
\[
 cN\le\mathcal B+C(M+D+\sqrt{ND}).
\]
Using $M\le C\mathcal B$, the preceding bound on $D$ and Young's inequality proves (A4). No Hardy inequality on a latitude has been assumed.

For the physical outgoing multiplier in polar §4 choose
\[
 b_0(r)=r+(1+r)^{-1}+\chi_0(r/s),\qquad \Psi=1+i(b_0(r)-z)
\]
where $s$ is from (A3), and $\chi_0$ is smooth nonnegative, nonincreasing, constant below $1/8$, zero beyond one and $-\chi_0'\ge c$ on $[1/4,1/2]$. Then $0\le b_0'\le1$ for large $R$. The flux of $\mathcal M=x\cdot\nabla+1-i b_0$ applied to $F^s$ has divergence
$|\nabla F^s|^2+|F^s|^2-2b_0'\Im(\bar F^s F_r^s)\ge0$ off the envelope. Its inside value $2(1-b_0'\omega_3)$ dominates
$c(1-\omega_3+(1+r)^{-2}+s^{-1}\mathbf1_{s/4<r<s/2})$. The outside-minus-inside jump is $(x\cdot\nu)|\beta_{\rm dens}|^2-2\Re(\Psi \bar p\beta_{\rm dens})$. These are the identities before (P8), obtained by substituting $F^s=-p$ on the inside and its gradient jump $\nu\beta_{\rm dens}$. The flux at infinity vanishes since $b_0-r=o(1)$ and the scattered wave is outgoing. Thus
\[
              N+\mathcal V_*\le C|I|,\qquad
              I=\int e^{-iz}\Psi\,d\beta .                          \tag{A5}
\]
All upper faces are retained, with no factor of two from symmetry. The additive bump does not change the band estimates for the multiplier, since it is bounded and its first and second radial derivatives are $O((1+r)^{-1})$ and $O((1+r)^{-2})$ respectively.

### 4. Getting backward mass without a polar seam

The next parameter $X$ will equal $R^{1/2}$ on the first pass and $R$ on the second. More generally assume
\[
 X\longrightarrow\infty,\qquad X\le R,\qquad H=\sqrt X,\qquad
                         H^{3/2}=o(\sqrt{N+\mathcal V_*}).           \tag{A6}
\]
This holds a priori for $X=R^{1/2}$ by (A3). We show
\[
 N\asymp\mathcal V_*\asymp\mathcal V,\qquad
 \int_{\{r\ge cX,\ |\omega+e_3|\le C/\sqrt X\}} r|u|^2
                            \ge c N .                               \tag{A7}
\]

The pressure below radius $2H$, with a smooth bounded taper of the same scale, contributes at most $C H^{3/2}\sqrt N$ in (A5). To see this use $|\Psi|\le C(1+r)$ and (A2) with a smooth majorant $C(1+r^2)^{1/2}$ cutoff through $4H$. Its positive Helmholtz derivative is bounded by $C(1+r)$. Cauchy–Schwarz against $r|w|^2dx$ leaves $\int_{\rm occupied}(1+r)^2r\,dr\,d\omega\le C H^3$ on this support because every occupied interval has length at most four.

For the other radii take the radial partition of polar §5 on scales $S=H,2H,\ldots$ with supports $[S/2,2S]$ and the complementary small cutoff just used. At each scale take the same angular dyadic partition with parameter $\sigma$ ranging from $1/S$ to one, including both innermost caps. On the noncap boxes $t=\sqrt{1-\omega_3^2}\asymp\sigma$. Write $\mathcal D$ for angular directions in the box whose occupied interval meets that radial band, $J_0=|\mathcal D|$. Put
\[
 v=\sqrt r\,u,\quad D_S=S^{-1}\nabla_\omega,\quad
 a_0=\|v\|_{L^2(dr)},\ d_0=\|D_S v\|_{L^2(dr)},\
 e_0^2=\|v_r\|_{L^2(dr)}^2-\lambda_0 a_0^2,\quad \lambda_0=1-R^{-1},
\]
\[
 H_b^2=\int_{\mathcal D}a_0^2,\quad
 E_b^2=\int_{\mathcal D}(d_0^2+e_0^2),\qquad
 \widetilde E_b^2=E_b^2+H_b^2/(S\sigma)^2 .
\]
These integrals for the norms on a ray use its whole interval. Since $W\le4$, all intervals in $\mathcal D$ lie in $[S/4,4S]$ for large $R$.

For a smooth radial $\xi$ testing by $\xi^2\bar u$ yields
\[
 \int\big(|(\xi u)_r|^2-\lambda_0|\xi u|^2+
                         r^{-2}|\nabla_\omega(\xi u)|^2\big)
    =\int(R^{-1}\xi^2+|\xi'|^2)|u|^2 .
\]
Choose $\xi=\sqrt r$ above $H/4$, cut to zero below $H/8$ with scaled derivatives. The radial deficit is nonnegative separately on every interval. The identity, and bounded overlap on the contributing rays, give
\[
 \int_{r\ge H/4}r^{-1}|\nabla_\omega u|^2\le C N/X,\qquad
       \sum H_b^2\le C N,\qquad \sum E_b^2\le C N/X.                 \tag{A8}
\]
Here the angular norm $d_0$ is bounded in the sum using $r\asymp S$ in its band. No estimate on the sum of $\widetilde E_b^2$ at the innermost angular scales is asserted.

With $P=\sqrt S(1+S\sup_{\rm box}(1-\omega_3))$ the two box bounds required are
\[
 |I_b|\le C P\sqrt{J_0}\,(H_b+E_b),\qquad
 |I_b|\le C P\sqrt{J_0}\,\widetilde E_b/\sigma
                                      \quad\text{on noncaps}.       \tag{A9}
\]
These are the estimates of (P10) with the final angular Hardy summation withheld. For the direct bound, apply (A2) to the product cutoff after taking out $CP/\sqrt S$. In the $dr\,d\omega$ measure the required densities are
$r^2 w=\sqrt r\,v$, $r^2 w_r=\sqrt r(v_r-3v/(2r))$, and $r^2\nabla_{\tan}w=\sqrt r(S/r)D_S v$. The integral after division by $CP$ is at most $C\int_{\mathcal D}(a_0+S^{-1}(a_0+e_0)+(S\sigma)^{-1}d_0)$ by the length bound. This proves the first estimate.

For the noncap estimate set $\delta=\widetilde E_b/\sqrt{J_0}$ when both quantities are positive. A zero case follows from the direct estimate since $H_b\le S\sigma\widetilde E_b$. Use
\[
 f=\frac{\pi}{2\sqrt{2W}}\frac{\int_0^r|v|\,dt}{\delta+a_0},
 \qquad l=1-f(\infty).
\]
The first-sine approximation, (P11)–(P12), gives
\[
 |f|+|l|+\|f_r\|_2\le C,\qquad a_0|l|\le C(\delta+e_0),\qquad
 |D_S f|+|D_S l|+\|D_S f_r\|_2\le C d_0/(\delta+a_0),\quad
 \|f_{rr}\|_2\le C(a_0+e_0)/(\delta+a_0).
\]
Indeed the $L^2$ error off the first sine is $\le Ce_0$, the first sine has the stated norm ratio at length $W$, and $(W-h)a_0\le C e_0$ for an interval of length $h$. Derivatives of the numerator are bounded by the interval length and the corresponding $L^2$ norms. The $l$ part of the upper pressure costs $CP(\delta J_0+\sqrt{J_0}\widetilde E_b+E_b^2/\delta)$ by the same direct estimate with $|l|$ and the additional differentiated factor.

For the $f$ part pair $-(\Delta+1)w$ with $e^{-iz}\psi f$ where $\psi$ is $\Psi$ times the box cutoff. The lower trace vanishes. Physical angular derivative terms cost $CP\int_{\mathcal D}(d_0+d_0^2/(\delta+a_0))$. The radial terms are integrals against $e^{-ir\omega_3}$ of $B$ times one of $vf,v_r f,v f_r,v_r f_r$, where
$|B|+|B_r|\le CP$, $|D_SB|\le CP/(S\sigma)$. This follows by differentiating $\psi$ with the same bounds as polar §5.2, because $\sigma t\le C\sup(1-\omega_3)$ on these boxes. Use
\[
 e^{-ir\omega_3}=iY\cdot D_S e^{-ir\omega_3},
           \qquad Y=\frac{S}{r}\frac{\nabla_\omega\omega_3}{t^2}.
\]
One has $|Y|+S|Y_r|\le C/\sigma$ and $|D_S Y|\le C/(S\sigma^2)$. Angular integration by parts costs $CP\sqrt{J_0}(H_b+E_b)/(S\sigma^2)$ on coefficients. On a product factor the cost after integration in $r$ is at most $(CP/\sigma)d_0(1+e_0/\delta)$. If $v_r$ is differentiated, use $D_S v_r=\partial_r D_S v$ in distributions, returning the radial derivative to the phase, $BY$ and $f$ or $f_r$. The displayed bounds control those terms on the occupied interval. For fixed geometry the zero extension of $v$ is Lipschitz and the test factors paired against distributional derivatives of $v_r$ have local $H^1$ regularity and compact support. These operations include the endpoint terms without any derivative of a moving graph. Cauchy–Schwarz on $\mathcal D$ gives the second estimate of (A9).

For each active ray the segment $[S/4,S/2]$ belongs to $O$ up to endpoints. As in (P14),
\[
 P^2\le C\int_{S/4}^{S/2}(1-\omega_3+(1+r)^{-2})r^2\,dr ,
 \qquad \sum P^2 J_0\le C\mathcal V .                               \tag{A10}
\]
The small forward cap is covered because $1-\omega_3\le C/S^2$ there. This summation works also with restricted boxes or directions.

Fix a small numerical $\delta_0>0$. First discard the boxes $S\sigma\le\delta_0\sqrt X$, including the innermost caps. Their total $H_b^2$ is at most $C\delta_0 N$. Indeed at each $S$ put $H_S(\omega)=\|v\|_{L^2(S/4,4S)}$. The union lies in two caps of angular area $\le C\delta_0^2 X/S^2$. Cauchy–Schwarz and the spherical $L^4$ bound from §2 give
\[
 \sum_{\rm small\ boxes} H_b^2
 \le C\frac{\delta_0\sqrt X}{S}\,
          \|H_S\|_2(\|H_S\|_2+\|\nabla_\omega H_S\|_2)
 \qquad\text{at scale }S .
\]
Sum using $S\ge\sqrt X$, $\sum\|H_S\|_2^2\le CN$ and
$\sum S^{-2}\|\nabla_\omega H_S\|_2^2\le CN/X$ by (A8). Thus the direct bound in (A9) costs at most $C(\sqrt{\delta_0}+X^{-1/2})\sqrt{N\mathcal V}$ on all discarded boxes.

All remaining boxes have $\sum\widetilde E_b^2\le C\delta_0^{-2}N/X$. The noncap estimate discards $\sigma^{-1}\le\eta\sqrt X$ at cost $C\eta\delta_0^{-1}\sqrt{N\mathcal V}$. Choose $\delta_0$ small first, then $\eta$ small compared with $\delta_0$. Remaining boxes satisfy
\[
             S\ge\delta_0\eta X,\quad
             \sigma\le1/(\eta\sqrt X),\quad S\sigma\ge\delta_0\sqrt X .
\]
For the forward ones (A10) improves by a factor $C(\sigma^2+(S\sigma)^{-2})=O_{\delta_0,\eta}(1/X)$ in the squared estimate. The direct bound discards these too. We retain only backward boxes with $r\ge cX$ and $|\omega+e_3|\le C/\sqrt X$. The low-radius term is $o(N+\mathcal V_*)$ by (A6). From (A5) and the remaining direct bound,
\[
      N+\mathcal V_*\le C\sqrt{\mathcal V}\,
       \left(\int_{\{r\ge cX,\ |\omega+e_3|\le C/\sqrt X\}} r|u|^2\right)^{1/2}.
\]
This proves (A7). It also supplies an $X^{-1}$ rather than $R^{-1}$ upper bound for the angular energy fraction at these high radii by (A8). Only that part of the weighted energy is needed.

### 5. A tilted maximizing direction and the strong error class

For the rest of the proof assume (A6). I claim that along no sequence of matches satisfying (A6) can one have
\[
                      N\le \exp(X^{.040}).                          \tag{A11}
\]
Decimal powers throughout are exact rationals. We give the localization and all the changes required to the kernel calculation. Put
\[
 J=\lfloor X^{.040}\rfloor,\qquad
 \mathcal E=\{Y: |Y|\le C\exp(-c J\log X)\text{ for fixed }c,C>0\}.
\]
An additive error denoted $\mathcal E$ can absorb any fixed powers of $N,X$ under (A11), as well as a fixed number of positive powers of errors. No assertion is made about absorbing powers of the maximum radius $L$.

First, (A7), (A2) give
\[
 \|w\|_{H^1(dx)}+\|\beta\|_{\mathrm{TV}}+\sup |F^s|
                       \le \exp(C X^{.040}).                        \tag{A12}
\]
Indeed $M\le C N$ by the radial inequality near the origin and $W\le4$. For example $M\le\sqrt{N\int |u|^2/r}\le\sqrt{2NM}$ by §3. The $H^1$ identity is that of a Dirichlet eigenfunction extended by zero. By the single occupied interval and Hölder,
\[
 \int_{\rm occupied}r^{-1}dx
 \le4\int b_*\,d\omega
 \le C\left(\int(1-\omega_3)b_*^3\,d\omega\right)^{1/3}
       \left(\int(1-\omega_3)^{-1/2}\,d\omega\right)^{2/3}
 \le C\mathcal V^{1/3}.
\]
Thus testing (A2) with one on the compact support bounds the variation by $C\sqrt N\mathcal V^{1/6}$. The local Newton estimate in the kernel calculation §1 and the variation bound give the supremum. This avoids replacing a very thin radial spike by a bound involving $L$.

Let $u_-(\omega)=|\omega+e_3|$. Choose once per $X$ a direction $\omega_\dagger$ with
\[
 |\omega_\dagger+e_3|=3X^{-.372},
 \qquad v_\dagger(\omega)=|\omega-\omega_\dagger| .
\]
At radius $s'\ge c_1 X$, restrict the centers to $v_\dagger(\theta)\le1$. Call the pair eligible if
\[
 \{b_*\ge s'\}\cap\{s'|\omega-\theta|\le X^{.425}\}
\]
supports a nonzero $H^1$ function zero a.e. off this set, with Rayleigh quotient $\le X^{-.710}$ in the spherical metric scaled by $s'$. The restriction $v_\dagger\le1$ keeps the caps in directions with $1-\omega_3\ge c>0$ for large $X$. Any eligible pair satisfies
\[
             s'\le C\mathcal V/X^{.710}\le C N.                     \tag{A13}
\]
In fact the support area bound of §2 gives area $\ge cX^{.710}/(s')^2$ on these directions. Integrate the volume weight up through radius $s'$.

By (A7) one can choose an eligible pair at $s'\ge10c_1 X$, $u_-(\theta)\le C/\sqrt X$ with $c_1>0$ small and fixed. To check this cut $u$ smoothly to the region in (A7) using a slightly enlarged angular cutoff of gradient $O(\sqrt X)$, dyadic radial bands $s'\le r\le4s'$ and a bounded-overlap angular cover at each scale by disks of physical radius $X^{.425}$ with derivative $O(X^{-.425})$ in that scale. Use the radial norm of each cutoff field $\sqrt r\,u$ as a test. The sum of their squared norms in $d\omega$ is $\ge cN$, and the sum of the squared gradient norms with each gradient divided by its $s'$ is bounded by $C N(X^{-.850}+X^{-1})$ by (A8). In an individual quotient the area factor cancels. Selection gives the assertion.

Take a maximizing eligible pair $(S,\omega_0)$ for $s'\exp(-X^{.05}v_\dagger(\theta))$. Existence follows by compactness at fixed geometry using the weak $H^1$, strong $L^2$ limit of normalized tests, including the equality level in the defining sets. The shift in the initial penalty is $O(X^{.05-.372})=o(1)$. By (A11), (A13),
\[
 S\ge5c_1X,\qquad S\le C N,\qquad
 v_\dagger(\omega_0)\le C X^{-.010},\qquad u_-(\omega_0)\le C X^{-.010}.
                                                                         \tag{A14}
\]
Define
\[
 \mathcal L(x)=\log(r/S)-X^{.05}\big(v_\dagger(\omega)-v_\dagger(\omega_0)\big)
\]
and consider the high-penalty region
\[
 r\ge S/2,\qquad v_\dagger(\omega)\le3/4,\qquad r\mathcal L(x)\ge X^{.446}.
                                                                         \tag{A15}
\]

**No large-volume loss in removing (A15).** At each point in this region use nested balls from radius $X^{.41}$ down to any fixed radius in $J$ steps. At a slice of radius $s'$ the support of a cutoff room function is in the disk of center $\omega$ and radius $X^{.425}$ in the metric at $s'$. The center stays fixed and $\log(s'/r)\ge-C X^{.41}/r$, so the pair would beat the winner if eligible. If $s'$ exceeds all radii the slice is empty. By (234) with $R^{-1}$ there replaced by the true $R^{-1}\le X^{-1}$, the squared mass contracts in each step by at most
\[
 C X^{.710}(X^{-1}+J^2 X^{-.820})\le C X^{-.030}.
\]
For completeness this identity for a space cutoff $\zeta$ is
\[
 \int\left(|\partial_r(\zeta u)|^2-\lambda_0|\zeta u|^2+
                    r^{-2}|\nabla_\omega(\zeta u)|^2\right)
    =\int(R^{-1}\zeta^2+|\nabla_x\zeta|^2)|u|^2 .
\]
The radial contribution is nonnegative on each interval. The angular contribution is at least $X^{-.710}\int|\zeta u|^2$ by ineligibility at every slice.

Use a unit-separated cover of (A15) by fixed balls, allowing any fixed margin. The overlap of the enlarged initial balls is at most $C X^{3\cdot .41}$, independently of $L$. On each of these balls $r$ is comparable to its center's radius. Multiplying each final inequality by that radius and summing therefore bounds
\[
 \int_{\rm covered}r(|w|^2+|\nabla w|^2)\,dx\in\mathcal E.           \tag{A16}
\]
To include the gradient, use a squared unit cutoff in the Dirichlet equation on a slightly larger final ball before summing. The initial weighted mass is $N$. A sum of fixed comparison cutoffs in (A2), the same finite-overlap bound at fixed radius and the estimate for $\int_{\rm occupied} r^{-1}dx$ above give pressure variation in $\mathcal E$ there. The local Newton bound gives the corresponding short-distance assertion. All these estimates concern the full tail, even for arbitrarily large $L$.

### 6. The actual illumination and localization of its sources

Use the same angular energy selection as aperture §3.2. Cover the winning disk in a comparable conformal chart by squares of physical side $X^{.285}$ with bounded overlap. Some square has positive eligible mass and scaled (unit-square) gradient norm at most $C X^{.285-.355}=C X^{-.070}$ after $L^2$ normalization. The mean has modulus $\ge1/2$. The zero fraction is $\mathcal E$ by the mean-zero estimate $\|f\|_p\le C\sqrt p\|\nabla f\|_2$ with $p=X^{.040}$. Indeed it is $\le(CX^{-.050})^{X^{.040}}$. The estimate follows by integrating on segments in the square, bounding the mean deviation by the convolution of $|\nabla f|$ with $C/|x|$ on a fixed disk, and applying Young at exponent $2p/(p+2)$ on the kernel. The square is within $2X^{.425}$ of the winning center at scale $S$. Take $x_0$ on its central ray at radius $S-X^{.33}$. A normalized nonnegative product Gevrey-2 bump $\psi$ supported in a sufficiently small cube of side $cX^{.285}$ at $x_0$ has
\[
                         \int\psi(x)e^{-iz}F^s(x)\,dx=-1+\mathcal E. \tag{A17}
\]
Indeed almost all this cube lies in the actual $O$ up to volume fraction in $\mathcal E$ by angular projection, and (A12) bounds the remainder.

We will use the following sharper quantitative integration estimate than the deliberately loose one in the kernel calculation. In a coordinate scaled to an interval of bounded length, suppose the reciprocal of the phase derivative, denoted $q_0$, has bounds
$|q_0^{(l)}|\le D^{-1} C^{l+1} l!$ and the compactly supported amplitude has $|f^{(l)}|\le A C^{l+1}(l!)^2$. With $\mathcal T f=(q_0 f)'$,
\[
       |(\mathcal T^n f)^{(l)}|
          \le A C_0 D^{-n} C_1^n C_2^l ((n+l)!)^2.                  \tag{A18}
\]
Indeed take $C_2\ge2C$, $C_0\ge C$, $C_1\ge 2 C C_2$. In the Leibniz expansion of derivative $l+1$, the factor
$\binom{l+1}{j}j!((n+l+1-j)!/(n+l+1)!)^2$ is at most one. Sum the geometric series in $C/C_2$. This proves the induction and costs at most $A C_0 (C_1 J^2/D)^J$ after $J$ integrations. Hence a nonstationarity parameter $D\ge c X^{.084}$ suffices for $\mathcal E$ after the allowed factors. The same pointwise induction applies on the support of smooth dyadic cutoffs where the reciprocal is defined. The Gevrey-2 bump and its compositions with analytic scaled distances have the bounds proved in the kernel calculation §4.

Put $d_0=|x'-x_0|$, $n=(x'-x_0)/d_0$ for a source point. Up to $\mathcal E$ in (A17) only
\[
               |r'-S|\le 3 X^{.49},\qquad
               S|\omega'-\omega_0|\le X^{.506}                     \tag{A19}
\]
are needed. For $d_0\le X^{.425}$ this is immediate. Otherwise if
\[
                  |n+e_3|\ge X^{-.16}+C X^{.285}/d_0
\]
for a sufficiently large fixed $C$, differentiate the phase $|x-x'|-z$ along its gradient direction at the center. Its derivative on the rescaled cube is bounded below by $c X^{.285}|n+e_3|\ge cX^{.125}$ and has analytic bounds relative to this scale by the explicit distance formula and the displayed inequality. The distance amplitude is bounded with the same analytic derivative constants times $C/d_0$. Use (A18) on slices. If the condition fails and $d_0\le X^{.49}$, angular displacement at scale $S$ is bounded by
$C(X^{.425}+X^{.285}+d_0(u_-(\omega_0)+X^{-.16}))\le C X^{.480}$
by (A14). The radial displacement satisfies (A19) as well.

Finally if $d_0>X^{.49}$ and the condition fails, $r'\ge S+c d_0$ and $v_\dagger(\omega')\le3/4$ for large $X$. Replace $n$ by **the shifted unit direction** $\omega_\dagger$. The normalized direction of $x_0+d_0\omega_\dagger$ can only get closer to $\omega_\dagger$ than the direction of $x_0$ (differentiate its scalar product with $\omega_\dagger$). Restoring $n$ changes the normalized direction by at most $C|n-\omega_\dagger|d_0/r'$. Thus
\[
 v_\dagger(\omega')-v_\dagger(\omega_0)
 \le C X^{.425}/S+
       C(X^{-.16}+X^{.285}/d_0+3X^{-.372})d_0/r' .
\]
Multiplication by $X^{.05}$ costs $o(d_0/r')$ since
$X^{.475}(S^{-1}+d_0^{-1})=o(1)$. Now $\log(r'/S)\ge c'd_0/r'$, and (A15) removes this contribution. This is the step in which a shift of the maximizing pole could have lost the incident wave. The shift made here preserves (A17) and (A19). All nonstationary bounds integrate using (A12) regardless of $L$.

### 7. Local comparison on the tilted patch

We detail the scale changes to §§3–6 of [the kernel calculation](stress-aperture-kernel.md). In all its angular dilations replace the old $R$ by $X$, so $dQ=S^2d\omega/X$, $\nabla_Q=(\sqrt X/S)\nabla_\omega$. In the room equation and radial deficit keep the true $\lambda_0=1-R^{-1}$, hence $1-\lambda_0\le X^{-1}$ and $W-\pi=O(X^{-1})$. The patch has $S|\omega-\omega_0|\le10 X^{.550}$. Define
\[
\begin{array}{c|cccc}
 & T &\zeta_0&H_0=T X^{\zeta_0}&\rho\\ \hline
 u_-(\omega_0)\ge X^{-.372}\quad({\rm oblique})
    &X^{.828}&.041&X^{.869}&X^{-.002}\\
 u_-(\omega_0)< X^{-.372}\quad({\rm axial})
    &X^{.556}&.045&X^{.601}&X^{-.130}
\end{array}
\]
Throughout the patch the actual $u_-(\omega)$ is at least $X^{-.372}/2$ in the first case and at most $2X^{-.372}$ in the second, because $S\ge cX$. Both $H_0=o(S)$ and $JT=o(H_0)$. All sources there with $r'-S\ge X^{.6005}$ satisfy (A15) since the tilt penalty is $\le10 X^{.600}/S$, and $X^{.600}(1/S+1/(r'-S))=o(1)$. This threshold is $o(H_0)$ in both rows.

Use (241)'s support condition and the definitions of aperture §4. Explicitly take a fixed normalized nonnegative Gevrey-2 bump $\eta$ compactly supported in $(0,1)$ and
\[
 \eta_j(r)=T^{-1}\eta((S-r)/T-j-3),\qquad A_j=\int\eta_j(r)e^{ir}F^s(r\omega)\,dr.
\]
Take $0\le\theta_j\le1$ increasing from zero at $S-(j+1)T$ to one at $S-jT$, with derivative $\le C/T$. Set
\[
 m_j=\|\theta_j w\|_{L^2(dr)},\quad
 P_j=\pi^{-1}\int e^{ir}\theta_j w\,dr,\quad
 M_{m,j}^2=\int_{D_m}\int_{r\ge S-jT}|w|^2\,dr\,dQ .
\]
Here $D_m$ is a disk of fixed scaled radius $m$ with fixed enlargements inside the patch, and $M_+$ allows a fixed enlargement of $m,j$. All assertions are uniform for $1\le j\le C_0J$ for each fixed $C_0$. The claims needed below are
\[
\begin{split}
 &\|m_j\|_{H^1_Q}+\|P_j\|_{H^1_Q}+\|m_j\|_\infty\le C M_++\mathcal E,\\
 &\|\,|P_j|-m_j/\sqrt{2\pi}\,\|_2+
     \|P_j-\theta_j(b_*)P_{j+2}\|_2\le C X^{-1/2} M_++\mathcal E,\\
 &\left|\int g(A_j+P_{j+2})\,dQ\right|
          \le (C\rho M_++\mathcal E)\|g\|_{H^1_Q},                  \tag{A20}
\end{split}
\]
where $g$ is supported in the disk and vanishes a.e. on $b_*<S-(j+1)T$. The $L^2(dr\,dQ)$ bound for $\nabla_Q w$ in this slab is $C M_++\mathcal E$ as in (239). We verify every changed input to these estimates.

**Local energy and tails above $2S$.** Use the identity after (A15) as in the kernel calculation §3. Angular cutoff derivatives in physical coordinates cost $C/\sqrt X$, radial ones $C/T\le C/\sqrt X$. Throughout the retained band $r\asymp S$, the comparison error in the radial deficit between $rv$ and $v$ for a field $v$ is $O(S^{-1})$ relative to the sum of radial mass and energy. Thus the whole-interval deficit on active rays has $L^2_Q$ norm after taking its square root $\le C X^{-1/2}M_++\mathcal E$. The radial norm, its first derivatives and the sine projection give the first two lines of (A20) except the supremum, exactly as in (239)–(240). Above the stated high threshold the conversions for unweighted scaled $H^1$ norms use (A16) and
\[
 \int |\nabla_Q w|^2\,dr\,dQ=\int|\nabla_\omega w|^2\,dr\,d\omega
                      \le\int|\nabla w|^2\,dx.
\]
No $L/S$ factor is required there.

For the supremum the angular distributional inequality used in (240) reads
\[
 -\tfrac12\Delta_Q m_j^2\le
   \frac{X}{S^2}\int(X^{-1}\theta_j^2+|\theta'_j|^2)r^2 |w|^2\,dr .
\]
Through $2S$ the right side is bounded by $C m_{j+2}^2$ with $L^2_Q$ norm $\le C M_+^2+\mathcal E$. Above $2S$ let $B(\omega)=\int_{2S}^\infty(r/S)^2|w|^2dr$. On a fixed enlarged disk denote by $N_h$ the integral there of $r^3|w|^2\,dr\,d\omega$ over $r>2S$. By (A16), $N_h\in\mathcal E$. Thus
\[
 \|B\|_{L^1_Q}\le (2SX)^{-1}N_h,\qquad
 \|\nabla_Q B\|_{L^1_Q}
   \le \frac{2}{S\sqrt X}\,N_h^{1/2}
          \left(\int_{r>2S} r|\nabla_\omega w|^2\,dr\,d\omega\right)^{1/2}.
\]
The last angular energy is bounded by (A8). The two-dimensional $W^{1,1}$ bound of §2 with cutoff on a larger disk gives $\|B\|_{L^2_Q}\in\mathcal E$. This replaces the use of $(L/S)^2$ in (240). Subtraction of the bounded logarithmic potential of the cutoff right side and the submean inequality now prove the supremum estimate.

**Kernel errors.** With $d_1=|x'-r\omega|$, $n=(x'-r\omega)/d_1$ on the averaging interval and $D_1=1-n\cdot\omega$, first discard $|r'-S|>H_0$. Here $d_1\ge H_0/2$. If $|n-\omega|\le c X^{-.05}$ somewhere, $r'\ge S+c'd_1$ and $|\omega'-\omega|\le C c X^{-.05}d_1/r'$. For sufficiently small $c$ this implies (A15) using $X^{.600}(S^{-1}+d_1^{-1})=o(1)$ and (A14). Otherwise $TD_1\ge c T X^{-.10}\ge cX^{.456}$, and (A18) applies on scale $T$ by the relative derivative estimates in the kernel calculation §4. Discard also $r'<S-(j+6)T$ using $D_1\ge1$, $d_1\ge2T$ there. Use the product cutoff $\chi$ equal to one on $|r'-S|\le H_0$, zero outside $2H_0$, multiplied by the lower cutoff from zero at $S-(j+7)T$ to one at $S-(j+6)T$. This keeps the index enlargements fixed. To discard remote sources, first separate (A15), where distance is large in this calculation, and apply the variation bound there. All other removals use (A12). There is no absolute integration of a growing radial weight over a remote pressure tail.

On $|r'-S|\le2H_0$ put $v_0=S|\omega-\omega'|$, $v_c=\sqrt T X^{\zeta_0}$. For
\[
                K_j=\int\eta_j(r)e^{i(r+d_1)}(4\pi d_1)^{-1}\,dr
\]
one needs a slightly sharper first moment than (243). A radial majorant $|K_j|\le k_0(v_0)+\mathcal E$ can be taken with
\[
 \operatorname{supp} k_0\subset [0,v_c X^{.042}],\qquad
 \int v_0^{1+i} k_0(v_0)\,dv_0
   \le C T^{i/2}X^{(1+i)\zeta_0}(\log X)^2,\qquad i=0,1.           \tag{A21}
\]
For $v_0\le\sqrt T$ use the logarithmic absolute bound of the kernel calculation. For $\sqrt T<v_0\le10H_0$ on dyadic distance $d_1\asymp D$ let $B_0=\min(D,T)$. The available nonstationarity is
$\Lambda=c B_0 v_0^2/D^2\ge c'(v_0/v_c)^2$ and the prefactor is $C B_0/(TD)$. The derivative bounds for the reciprocal and the distance cutoff from the kernel calculation use exactly this scale. For a single integration or none, the better of the two bounds gives
\[
 \frac{C B_0}{T D}\min\{1,D^2/(B_0 v_0^2)\}
                       \le\frac C{\sqrt T\,v_0} .
\]
For $D\le T$ use $D/(T v_0^2)\le1/v_0^2$, and for $D\ge T$ use the geometric mean of $D^{-1}$ and $D/(T v_0^2)$. Four additional integrations where $v_0\ge v_c$ give another factor $C(v_c/v_0)^8$ by (A18) at fixed orders. Thus after summing distance scales,
\[
 |K_j|\le \frac{C(1+\log X)}{\sqrt T\,v_0}
                  \min\{1,(v_c/v_0)^8\}.
\]
Outside $v_c X^{.042}$ employ $J$ integrations because $\Lambda\ge c X^{.084}$. For $v_0>10H_0$ the phase derivative is bounded below by a constant and (A18) applies on scale $T$. These bounds prove (A21). The two support exponents are $.414+.041+.042=.497$ and $.278+.045+.042=.365$, both below $1/2$.

**Spherical pairing and pressure sign.** Apply the kernel calculation §5 with (A21). Here $B_g=C S^2\int k_0(v_0)|g(\omega)-g(\omega')|d\omega$ for unit $H^1_Q$ norm. The short-arc integral and simultaneous rotation difference quotients now give
\[
 \|B_g\|_2\le C(\log X)^2 X^{2\zeta_0}\sqrt{T/X},\qquad
 \|\nabla_Q B_g\|_2\le C(\log X)^2 X^{\zeta_0}.
\]
The spherical constant term is still $i e^{ir'}/2$ times the cumulative integral of $\eta_j$ below $r'$, up to $O(H_0/S+T^{-1})$. At an upper wall direction where $g\ne0$ the cumulative integral is one. Applying (A2) to the product cutoff times $B_g$ or $|g|$ costs $C(M_++\mathcal E)(\|D\|_2+X^{-1/2}\|\nabla_QD\|_2)$ for the corresponding angular factor $D$. Again the interval length gives this estimate without a radial slab length factor. The leading error exponents are
\[
\begin{array}{c|rrrr}
 &B_g&X^{-1/2}\nabla_QB_g&H_0/S&\rho\\\hline
 {\rm oblique}&-.004&-.459&-.131&-.002\\
 {\rm axial}&-.132&-.455&-.399&-.130
\end{array}
\]
so the logarithms are harmless. We have proved, for the unit test,
\[
               \int gA_j\,dQ
          =-\frac i{2X}\int \chi e^{ir'}g\,d\beta
                                    +O(\rho M_+)+\mathcal E.         \tag{A22}
\]
Only the clipped pressure occurs here. In particular any error against the possibly unbounded $g$ on the upper wall after the spherical comparison is confined to $|r'-S|\le2H_0$. Sources outside were discarded before that comparison.

For completeness in the conormal extraction use
$\widehat M=M_++\exp(-\delta J\log X)$ with $\delta$ small enough to dominate the fixed list of additive errors in the retained norms after their roots and polynomial factors. For $H_1=\chi w/\widehat M$, $a_1=\|H_1\|_2$ along a ray and $\tau=X^{-1/4}$, use the quotient
\[
 f=\frac{\pi}{2\sqrt{2W}}\frac{\int_0^r|H_1|dt}{\tau(1+|g|)+a_1},
                 \qquad \ell=1-f(\infty).
\]
All estimates of §6 of the kernel calculation now apply. In detail $|f|+|\ell|+\|f_r\|_2\le C$ and
$|g|(|\nabla_Q f|+|\nabla_Q\ell|)\le C(\tau^{-1}\|\nabla_QH_1\|_2+|\nabla_Qg|)$. On the rays with $g\ne0$, $b_*\le S+H_0/2$, the full interval has $\chi=\theta_{j+2}=1$. There $a_1|\ell|\le C(\tau(1+|g|)+e/\widehat M)$ by the first sine and the whole-interval deficit $e^2=\int(|w_r|^2-\lambda_0|w|^2)\,dr$. Higher intervals have unnormalized error in $\mathcal E$ by (A16). Applying (A2) to $\chi |g||\ell|$ costs after division by $X$ at most
$C\widehat M(\tau+X^{-1/2}+T^{-1}+X^{-1/2}\tau^{-1})+\mathcal E$.
The bilinear test $X^{-1}\chi ge^{ir} f$ against $-(\Delta+1)w$ vanishes on the lower graph. The angular cost is $O(X^{-1}\tau^{-1}\widehat M)$ and the radial replacement of $(r/S)^2$ by one costs $O((H_0/S)\widehat M)$. For $h\ge\pi/2$ integrate the first sine by parts as in the kernel calculation §6, with $W-\pi=O(X^{-1})$ and $(W-h)\|w\|_2\le Ce$ on the interval. For $h<\pi/2$ the whole radial norm including first derivative is at most $Ce$. This gives
\[
              X^{-1}\int \chi e^{ir'}g\,d\beta
                 =-2i\int gP_{j+2}\,dQ+O(\rho M_+)+\mathcal E .
\]
Multiplication by $-i/2$ in (A22) proves the final line of (A20). Neither the cutoff field nor the $H^1$ test is differentiated across an artificial angular support boundary.

### 8. Propagation to the tilted barrier, without any symmetry

Where $m_j>0$ the averaging interval is inside $O$. Thus by the exact prescribed wave
\[
 A_j=-\int\eta_j(r)e^{ir(1+\omega_3)}\,dr
   =\begin{cases}
     \mathcal E & {\rm oblique},\\
     -e^{i\Phi}+O(X^{-.148}) & {\rm axial},\qquad \Phi=S(1+\omega_3).
    \end{cases}                                                     \tag{A23}
\]
In the first row $T(1+\omega_3)=T u_-^2/2\ge c X^{.084}$ permits (A18). In the second, $(j+4)T u_-^2\le C X^{.040+.556-.744}$ and $|\nabla_Q\Phi|\le C X^{.128}$.

In (A20) take $g=\zeta^2\bar P_j$ with a smooth taper $\zeta$ one on the tested disk. By $0\le\theta_j\le1$ and the second line of (A20),
\[
 \Re\int\zeta^2\bar P_jP_{j+2}\,dQ\ge
          \|\zeta P_j\|_2^2-CX^{-1/2}M_+^2-\mathcal E.
\]
This controls $M_{m,j}^2$ up to fixed factors and the displayed errors, again by (A20). In the axial case absorb the plane term by half the square and a constant. Thus
\[
 M_{m,j}^2\le
   \begin{cases}
    C X^{-.002} M_+^2+\mathcal E&{\rm oblique},\\
    C_m+C X^{-.130} M_+^2+\mathcal E&{\rm axial}.
   \end{cases}
\]
Iterate $J$ times as in §7 of the kernel calculation using only fixed disk radii and suprema on the enlargements. The angular increase at scale $S$ is $O(X^{.540})$, the index increase $O(J)$. The terminal squared mass is at most $\exp(C X^{.040})$ by (A12) since the slabs start above $S/2$. The terminal multiplier is at most $(C X^{-.002})^J$. The uniform errors sum geometrically without taking successive square roots. For centers within $8X^{.550}$ of the winner one obtains $M_{m,j}\in\mathcal E$ in the oblique case and $M_{m,j}\le C_m$ in the axial case. The same holds for $m_j,|P_j|$ in supremum norm by (A20). Start the first iteration at any fixed multiple of $J$, to cover all later tests.

In the axial case take planar conformal coordinates for the scaled angular metric centered at $\omega_\dagger$, with unit metric factor at the origin. The factor tends uniformly to one on our patch and up to the center. By (A20), (A23), testing with
$\zeta\min(1,m_j/\sigma)\overline{(P_{j+2}-e^{i\Phi})}$ on any fixed side-four square $E$ gives
\[
       \int_{E\cap\{m_j>\sigma\}}|P_{j+2}-e^{i\Phi}|^2\,dQ
                                \le C X^{-.002}/\sigma
                       \quad(0<\sigma\le1).
\]
Indeed the $H^1$ norm is bounded by $C X^{.128}/\sigma$ and the incident error is smaller. In particular, for $c_*=\sqrt{2\pi}$ and each fixed $\sigma>0$ the area of $\{m_j>\sigma,\ m_{j+2}\le c_*/2\}$ on such a square tends uniformly to zero by the modulus estimate. All this uses $w$ itself. There is no need here to distinguish its two signs of occupation.

Suppose some fixed disk with center within $2X^{.544}$ of the winner in physical angular distance fails to have $M_{m,j}=o(1)$ uniformly. A finite covering and the local supremum bound imply on a subsequence that for $n=m_j$, $m=m_{j+2}$ and
$s_1=n^2/\max(m,c_*/8)^2$ some side-four square there satisfies
\[
       |\{m\ge c_*/2,\quad s_1\ge v_0\}\cap E|\ge b_0               \tag{A24}
\]
for fixed $v_0,b_0>0$, $b_0\le1$. On $n>0$ the cutoff $\theta_{j+2}$ equals one on the entire interval, so the differentiated ratio on $m>c_*/4$ uses the weight $\theta_j^2-s_1$ of size at most $C/T$. On $n=0$ the derivative vanishes a.e. Consequently
\[
 |\nabla_Q s_1|\le
       \frac C{Tm}\|\nabla_Q w\|_{L^2(r\ge S-(j+3)T)}
                \quad\text{a.e. on }m>c_*/4 .
\]
In particular its local $L^2$ norm on this set is $\le C/T$.

The square argument (K1) of the kernel calculation applies directly to this one norm. More explicitly, choose $\sigma>0$ such that $m\ge c_*/4,s_1\ge v_0/4$ imply $n>\sigma$. On each square discard a set of horizontal parameters and a set of vertical parameters each of length at most a fixed $\eta<\min(1/10,b_0/4)$ so that all retained segments have bounded $\int |\partial_l m|^2$, $\int_{m>c_*/4}|\partial_l s_1|\le C_\eta/T$ and exceptional length $o_\eta(1)$ for $n>\sigma,m\le c_*/2$. This is Fubini and Markov on the two derivatives and on the exceptional area. Take the continuous representatives supplied by the fixed-geometry radial norms, discarding also the null sets of non-absolutely-continuous lines. With threshold $v\in[v_0/2,v_0]$ in (A24), some retained horizontal segment has a starting point. A first drop to $c_*/4$ in either direction would force a fixed positive length between the two levels of $m$ by the derivative bound. On this length $s_1\ge v-C_\eta/T\ge v_0/4$, impossible by the exceptional-length estimate. Thus except on length $o_\eta(1)$ this horizontal has $m\ge c_*/2$ and supplies starting points on retained verticals. Repeating gives $m\ge c_*/2,\ s_1\ge v-2 C_\eta/T$ off an area at most $4\eta+o_\eta(1)$. Any square with center at distance at most one has overlap at least nine, hence satisfies (A24) at the decreased threshold. Only the threshold loss accumulates.

Move the square center toward the origin of the tilted coordinates by a total scaled distance $X^{.548}/\sqrt X$. This takes $O(X^{.048})=o(T)$ steps. All centers stay inside the earlier patch. Unlike motion toward the incident pole, this motion **cannot reach its center**. Indeed $v_\dagger(\omega_0)\ge2X^{-.372}$ by the axial assumption and the shift $3X^{-.372}$. Its physical distance at scale $S$ is at least $c X^{.628}$, larger than the motion and the initial offset. The normalized stereographic metric along the short arc implies on the whole final square
\[
          v_\dagger(\omega_0)-v_\dagger(\omega)
                                      \ge c X^{.548}/S .
\]
The initial offset $O(X^{.544}/S)$ and square size $O(\sqrt X/S)$ are smaller. For all $r\ge S-(j+3)T$ the penalty gain in $r\mathcal L$ is at least $c X^{.598}$ while the negative logarithmic part is bounded in modulus by $C X^{.596}$ when $r<S$. Hence (A15) holds on the entire terminal slab. By (A16) its room norm lies in $\mathcal E$, contradicting the propagated (A24) at threshold at least $v_0/2$. This proves the uniform $o(1)$ bound for $M_{m,j}$ on the stated smaller patch, at arbitrary fixed multiples of $J$.

It follows from (A20) on slightly smaller disks that $m_{j+2},|P_{j+2}|$ are uniformly $o(1)$ there. In (A20) test by $g=\zeta m_j e^{-i\Phi}$ with nonnegative cutoff $\zeta$ equal to one on a unit disk. The negative real part of the pairing is at least $\frac12\int\zeta m_j$ by (A23). Since $m_j$ is bounded, this controls $M_{1,j}^2$ up to a fixed factor. The $H^1$ norm of the test is at most $C X^{.128}(M_++\mathcal E)$, giving
\[
                      M_{1,j}^2\le C X^{-.002}M_+^2+\mathcal E.
\]
Iterating again gives $\mathcal E$ on the patch of physical radius $X^{.542}$, since the total enlargement is $O(X^{.540})$. This holds in particular for $j=1$.

The sources in (A19) fit within this final patch and the first radial slab in either case, with room for fixed physical enlargements. They are covered by polynomially many scaled disks where $dx=X(r/S)^2dr\,dQ$. The room $L^2(dx)$ norm in this region with margins belongs to $\mathcal E$. By (A2) with bounded local cutoffs this controls pressure variation, and by the short-distance Newton estimate also its singular integral in the sampling ball as in the kernel calculation §1. Covering the region by fixed balls costs only a polynomial in $X$ since its physical diameters obey (A19) and $r'\sim S$. Hence the contribution to (A17) lies in $\mathcal E$. The remaining sources were removed in §6. The result contradicts (A17) and proves the claim excluding (A11).

### 9. Two passes and scope

Along any sequence of exact matches with $R\to\infty$, (A6) first holds with $X=R^{1/2}$ since $H^{3/2}=R^{3/8}$ and $\mathcal V_*\ge cR$. Therefore eventually $N>\exp(R^{.020})$. Now (A6) holds with $X=R$, for which $H^{3/2}=R^{3/4}$. The same proof gives $N>\exp(R^{.040})$ for all sufficiently large $R$, and (A7) gives $\mathcal V\ge c N$. In particular $|O|\ge c N$. Since $b_*\le a+4$ and $b_*\le b+4$, the elementary cubic bound gives $|O|\le C(1+\min(|A|,|B|))$. This proves (A1) by the sequential criterion. The lower bound on $W_{\rm phys}$ follows from $W-\pi\ge(\pi/2)\epsilon$ and the complementary fixed gap.

The parameter changes are two estimates for the same matched pair at the same frequency. No motion of the walls, second incident wave, outgoing continuation through a material, or deformation connecting distinct room spectra occurs. The original half-turn radial class is included. A toroidal coordinate graph, an arbitrary body with multiple intervals on common rays, or two individually star-shaped bodies with no common radial center would need a different argument. The two-pass estimate leaves open arbitrarily large volume at the corresponding width, and gives no exact match.

