# Escape of the physical room energy from the finite parabolic scale

This author argument strengthens [pressure-back.md](pressure-back.md). It removes the a priori bound on the largest radius in the compactness argument. The common input is the radial half-turn estimate of [polar.md](polar.md). Section 5 below uses a two-dimensional Schrödinger maximal theorem only for the additional conclusion about arbitrary angular windows. The volume and size conclusions in §4 do not need it.

## 1. Quantifiers and conclusions

Keep the original fixed positive frequency, prescribed coefficient-one plane, full complex far column, complete smooth Dirichlet walls and all legality conditions. Use the positive radial graphs, half-turn symmetry relation between the two materials, and transverse crossing of the radii as in polar.md. The number and geometry of crossing curves are unrestricted. As there we normalize to $k=1$ and $p=e^{iz}$, with the half-turn $\mathscr R$ about the $z$ axis. Let $a,b$ be the paired radii, $O=A\cup B$, $Q=B\setminus\bar A$, $w=U_A|_Q$ extended by zero, and define
\[
 \begin{gathered}
    L=\max a,\quad W=\max|b-a|,\quad
     \epsilon=1-\pi^2/W^2,\qquad R=\epsilon^{-1},\\
   N=\int_Q r|w|^2\,dx,\qquad
       \mathcal V=\int_O\big(1-\omega_3+(1+r)^{-2}\big)\,dx,\qquad
                    r=|x|,\quad\omega=x/r.
 \end{gathered}
\]
All lengths and volumes in what follows are normalized. Consider **any** sequence of exact matches with $\epsilon\to0$. We claim
\[
                 \frac{N}{R^2}\longrightarrow\infty,\qquad
                 \frac{\mathcal V}{R^2}\longrightarrow\infty .
                                                                    \tag{E1}
\]
Thus the normalized material volume $k^3|A_{\rm phys}|$ grows faster than $\epsilon^{-2}$, and $L\epsilon\to\infty$ by (P1). The scale obstruction cannot be bypassed by putting a long spike of negligible weighted volume on a bounded-scale configuration.

In addition, for every fixed $0<c<C<\infty$ and $M<\infty$,
\[
 \sup_{\nu\in S^2}
     \frac1N\int_{Q\cap\{cR<r<CR,\ |\omega-\nu|<M/\sqrt R\}}
                       r|w|^2\,dx\longrightarrow0 .                \tag{E2}
\]
In particular, the positive fraction of $N$ in the backward region (P2) must occur at radii beyond **every** fixed multiple of $R$. This conclusion concerns those angular windows, not all angles in the annulus.

The proof uses the radial incoming part of the field, for which a global bound survives even when $L/R$ is unbounded. The limit equation in a moving angular chart is a free evolution interrupted by pressure sources at disjoint angular sets. At bounded normalized amplitude the unit plane forces a nonzero first jump with impossible Sobolev modulus. At diverging normalized amplitude an energy identity excludes all finite-time jumps, including dense countable sets of times.

## 2. Inputs and a global incoming estimate

Use $Z$ for the common physical exterior total extended by zero in $O$, $F^s=Z-p$ and $\beta=(\Delta+1)Z$. The face decomposition of $\beta$ and the signed room conormal are those in §2 of pressure-back.md. We retain (P2)–(P5), the angular and first-sine bounds in (P9), and $N\asymp\mathcal V$ of polar.md. In particular (B2) there in the notation of pressure-back.md holds for the radial and angular energies $D,\int e_v^2$, independently of the size assumption used there.

The first multiplier in §4 of polar.md gives the following stronger form before discarding the positive bulk:
\[
  \int_{\mathbb R^3}
      \left( |F^s_r-iF^s|^2+\frac{|F^s|^2}{(1+r)^2}\right)dx
                                                            \le C N. \tag{E3}
\]
Indeed $0\le b_1'=1-(1+r)^{-2}\le1$, and the radial part of the bulk density is
$|F^s_r-i b_1'F^s|^2+(1-(b_1')^2)|F^s|^2$.
It dominates the displayed integrand up to a numerical factor. The pressure pairing $I_1$ is at most $C\sqrt{N\mathcal V}$ in modulus: in (P10) bound the direct estimate on a box by $CP_1\sqrt J(H+E)$ and sum using (P9), (P14). The compact radial remainder has the same bound since $|Q\cap\{r\le64\}|\le C\mathcal V$. This proves (E3).

We record a preliminary lower bound and tightness implication. For $T\ge1$ the portion of $N$ in $r\ge TR,\ \omega_3<-1/2$ is at most
\[
                               C N\mathcal V/(TR^2).                \tag{E4}
\]
Indeed at each such radius a smooth angular cutoff equal to one for $\omega_3<-1/2$ and supported in $\omega_3<-1/4$ leaves a function with support area $\le\min(2\pi,C\mathcal V/r^3)$ by filled radial intervals. Apply the spherical support inequality of §7.6 of [pressure-radial-power.md](pressure-radial-power.md) to the cutoff times $w$. The term from the derivative of the cutoff is bounded by the uncut angular energy since $\int|w|^2\,d\omega\le\int|\nabla_\omega w|^2\,d\omega$ by half-turn separation. Thus the integral of $r^3|w|^2$ on this angular region is at most $C\mathcal V\int|\nabla_\omega w|^2d\omega$ per $dr$. Integrate and use $D=\int r|\nabla_\omega w|^2dr\,d\omega\le C N/R$. The same proof applies at any fixed $T>0$. By (P2), for a fixed small $T$ the indicated region carries a fixed fraction of $N$ eventually. Therefore
\[
                  \alpha_R=\sqrt N/R\ge c'>0.                      \tag{E5}
\]
If $\alpha_R$ stays bounded, (E4) with a large fixed $T$ and (P2) give a fixed positive fraction of $N$ in an annulus $cR<r<CR$ and a cap $|\omega+e_3|<M/\sqrt R$.

### 2.1. The incoming component

Choose a sequence of chart centers $\nu_R\in S^2$ and orthogonal coordinates with last coordinate vector $\nu_R$. Parametrize a hemisphere by
\[
    \omega=\Omega_R(q),\qquad
    \Omega_R(q)=(q/\sqrt R,\vartheta_R(q))
        \text{ in these coordinates},\qquad
     \vartheta_R=\sqrt{1-|q|^2/R},\qquad s=r/R.
\]
In particular $d\omega=dq/(R\vartheta_R)$. Use $\nu_R=-e_3$ when proving (E1). With arguments $x=Rs\,\Omega_R(q)$ define
\[
 H_R(s,q)=\frac{s}{\alpha_R}e^{ir} F^s(x),\qquad
 J_R(s,q)=\frac{s}{-2i\alpha_R}e^{ir}(F^s_r-i F^s)(x).
\]
Set $J_R=0$ outside the chart. By (E3) and $dx=R^2 s^2 ds\,dq/\vartheta_R$,
\[
            \|J_R\|_{L^2((0,\infty)\times\mathbb R^2)}\le C .
\]
After passage to a subsequence let its weak limit be $H$. On compact subsets with $s>0$, $\|H_R\|_2=O(R)$ by (E3). Moreover
\[
             J_R=H_R+\frac{i}{2R}(\partial_s-s^{-1})H_R .
\]
Consequently $H_R\to H$ in distributions. For clarity, substitute $H_R=J_R-(i/(2R))(\partial_s-s^{-1})H_R$ once more on the right. The two resulting errors when paired with a fixed test are $O(R^{-1})$ and $O(R^{-2}\|H_R\|_{2,\rm loc})$. This works also for families of tests converging smoothly with fixed compact support.

Let $g_R$ be the induced metric in the $q$ coordinates multiplied by $R$. In these coordinates $g_R=I+q q^{\mathsf T}/(R-|q|^2)$ and $d{\rm vol}_{g_R}=dq/\vartheta_R$. The exact polar equation for $rF^s$ gives
\[
 \left(-2i\partial_s+s^{-2}\Delta_{g_R}+R^{-1}\partial_s^2\right)H_R
                         =\frac{Rs}{\alpha_R} e^{ir}\beta(Rs\,\Omega_R(q)).
                                                                    \tag{E6}
\]
In $ds\,dq/\vartheta_R$ the right side pairs with a test $\Phi(s,q)$ as
\[
          \frac1{R\alpha_R}\int e^{ir}\frac{\Phi(s,q)}{s}\,d\beta(x). \tag{E7}
\]
All assertions are distributional on fixed compact subsets of the open limiting chart. The metric converges smoothly to the Euclidean one, so the left side converges to $(-2i\partial_s+s^{-2}\Delta_q)H$. The use of $J_R$ in addition to $H_R$ is important for the filled radial shadow below.


## 3. The layers in a moving chart

Use the sum of the two zero-extended rooms
\[
                  w^\#(x)=w(x)+w(\mathscr R x).
\]
At most one summand is active on each ray. Its only possible radial interval is
$(\min(a,b),\max(a,b))$, and we write $b_*=\max(a,b)$ for its upper radius. The upper conormal of $(\Delta+1)w^\#$ is $-\beta$, and the lower one must still be removed. The energy bounds for the two rooms add with factor two by disjointness. These facts allow charts centered anywhere, including a moving center that is not fixed by the rotation.

We give the details for applying §§4–5 of pressure-back.md without a global size hypothesis. On any fixed annulus $d<s<D'$ with $0<d<D'<\infty$, use a smooth radial cutoff $\chi$ supported on a slightly larger annulus and equal to one on a neighborhood of the chosen one. Let $\zeta_R$ be the angular cutoff of §4 there. Define
\[
  Y_R=\chi(s)\zeta_R(q)w^\#(r\Omega_R(q))/\alpha_R,\qquad
  m_R=\|Y_R\|_{L^2(dr)},\quad d_R=\|sY_R\|_{L^2(dr)},\quad
                       G_R=\int e^{ir}Y_R\,dr .
\]
The bounds of §4 there on $Y_R$ in $H^1_q(L^2(dr))$ and on $m_R,d_R,G_R$ in $H^1_q$ hold globally in $q$ on this annulus. In fact $r\asymp R$, $\int|w^\#|^2dr\,dq\le C N/R^2$ and $\int|\nabla_q w^\#|^2dr\,dq\le C D/R\le C N/R^2$ before normalization on the indicated cutoff. The estimates on the radial integral use only the interval length. Take subsequences with strong local $L^2$ and almost everywhere convergence of all three angular functions. Use countably many annuli exhausting $s>0$.

Exactly as in (B8), on the set where the limiting $m>0$, $S(q)=\lim b_*/R$ exists and equals $\lim d_R/m_R$. Cutting the limiting $m,G$ by any Borel subset of levels of $S$ preserves $H^1$. No derivative of the cut in $s$ is used. For a chart with potentially infinite area of $\{m>0\}$, multiply $m$ by a further fixed smooth compactly supported function of $q$. The planar support estimate (B9) and the nonatomic partition argument after (B9) then apply on its finite-area support. Exhausting the $q$ plane gives countably many positive-area layers. They agree on overlapping annuli where the cutoffs equal one, because at each $q$ with a positive limiting norm the upper scaled radius converges and the whole interval has scaled length at most $4/R$. If a level lies in the interior of a second such annulus, both cutoffs are one along the contributing intervals there eventually. In particular no direction can belong to different levels in two annuli.

Denote the distinct level values by $s_j\in(0,\infty)$ and their disjoint angular sets by $D_j$. On each set write $m_j,G_j$ for the corresponding limits extended by zero off the set. For levels in any compact subinterval of $(0,\infty)$ we have
\[
    \sum_{j}\left(\|m_j\|_{H^1}^2+\|G_j\|_{H^1}^2\right)<\infty,\qquad
                    |G_j|=\sqrt{\pi/2}\,m_j\quad\text{a.e.}         \tag{E8}
\]
The summability is by locality as in (B8). For the modulus, use (B11) on the normalized field $w^\#/\alpha_R$ on contributing rays. The estimate for its sine deficit is uniform, $O(R^{-1/2})$ in $L^2(dq)$, since $\int e_v^2\le N/R$ before normalization and $\alpha_R^2=N/R^2$. Write $A\sin(\pi(r-a_*)/h)$ for its first projection on the occupied interval of length $h$, where $a_*=\min(a,b)$. For $h=\pi$ the modulus of its integral against $e^{ir}$ is $\pi|A|/2$ and its norm is $\sqrt{\pi/2}|A|$. For $\pi/2\le h\le4$ their ratio is a Lipschitz function of $h$. The same radial spectral gap and $(W-h)a_0^2\le C e_0^2$ used in (B14)–(B16) show the difference of the two sides in (E8) tends to zero in $L^2$ on the contributing rays, including the short intervals where $a_0\le C e_0$. This proves (E8) by restriction to each limiting level.

In particular, if a fixed positive fraction of $N$ lies in the annulus under consideration and $|\omega-\nu_R|<M/\sqrt R$, then at least one layer exists in a slightly larger annulus. Indeed that fraction gives a uniform lower bound for $\int_{|q|\le M+1}m_R^2\,dq$, and the mass cannot pass to a different radial limit outside the larger annulus by local strong convergence and the single interval, as in §4 of pressure-back.md.

For (E7), the signed computation (B11)–(B16) applies with $w^\#/\alpha_R$ in place of $w$, with $\Phi(s,q)/s$ as the test amplitude and **with $\vartheta_R$ replaced by one in the phase only**. The volume Jacobian still contains $\vartheta_R$. To detail the conditions, on the fixed test support $s$ stays in a compact subinterval of positive numbers and $q$ in a fixed disk. Thus both the angular bounds and the radial first-sine and derivative bounds (B11) hold for this normalized field. The Kato test controlling the lost endpoint is unchanged and the angular derivatives of the exponential at fixed $r$ are zero. Both rooms obey the same estimates. The differentiated smooth radial amplitude in (B14) costs $O(R^{-1})$, and the formula after the radial integration (B16) uses $e^{ir}$ with factor $-2i/\pi$. The coefficient multiplying the integral against $e^{ir}Y_R$ is now $s\,\Phi(s,q)/\vartheta_R$. It may be evaluated at $s=b_*/R$ by the interval length. This gives the limit equation
\[
        (-2i\partial_s+s^{-2}\Delta_q) H
           =-\frac{2i}{\pi}\sum_j s_j G_j(q)\delta_{s=s_j}.         \tag{E9}
\]
On compact $s,q$ sets this series defines a measure, since the $D_j$ are disjoint and the $G_j$ locally square-summable. The lower conormal is absent precisely because the selector preceded the radial limit.

Set $t=1/s$, $U(t,q)=H(1/t,q)$ and
\[
                  t_j=1/s_j,\qquad P_j=-s_j G_j/\pi.
\]
Then
\[
    \partial_t U=(i/2)\Delta_q U+\sum_j P_j\delta_{t=t_j},\qquad
               \int_0^\infty \|U(t)\|_2^2\,\frac{dt}{t^2}<\infty .  \tag{E10}
\]
The second assertion follows from (E3), including at the upstream end $t=0$. The change of variables in the first assertion is in distributions, with $\delta_{s=s_j}$ becoming $t_j^2\delta_{t=t_j}$.

### 3.1. The persistent radial shadow

For almost every $q\in D_j$, if $0<s<s_j$ then $Rs<b_*(\Omega_R(q))$ eventually. At such points $F^s=-p$, and the projected expression is
\[
          J_R=-\frac{s(1-\omega_3)}{2\alpha_R}
                              e^{i R s(1+\omega_3)}.               \tag{E11}
\]
For a subsequence with $\alpha_R\to\alpha<\infty$ and $\nu_R=-e_3$, (E5) gives $\alpha>0$ and (E11) tends to $-(s/\alpha)e^{is|q|^2/2}$. If $\alpha_R\to\infty$ then (E11) tends to zero for **every** sequence of chart centers. On any compact set in $(s,q)$ and the portion of the stated shadow, exceptional indicators where the obstacle does not yet fill the ray tend to zero almost everywhere. Weak $L^2$ convergence of $J_R$ and Cauchy–Schwarz against the test restricted to those indicators prove the same equalities for $H$ there. Exhaustion yields, for almost every $t$ and almost every $q\in D_j$ with $t>t_j$,
\[
  U(t,q)=
 \begin{cases}
   -(\alpha t)^{-1}e^{i|q|^2/(2t)}
                           &(\alpha<\infty,\ \nu_R=-e_3),\\
   0                       &(\alpha_R\to\infty).
 \end{cases}                                                       \tag{E12}
\]
No field regularity on limits of the wall charts has been used.

## 4. Excluding bounded $N/R^2$

Suppose $\alpha_R$ is bounded along a subsequence. Use the chart $\nu_R=-e_3$ and pass further to $\alpha_R\to\alpha\in(0,\infty)$. By (E4)–(E5), (P2) and §3 above there is at least one positive-area layer. Choose $s_0>0$ below such a level and keep the levels $s_j>s_0$. In this case
\[
              \sum s_j^3 |D_j|<\infty,\qquad
              \sum s_j \|\nabla G_j\|_2^2<\infty .                 \tag{E13}
\]
For the first claim use Fatou in the $q$ chart, as $b_*/R\to s_j$ on $D_j$ and
\[
        \int_{|q|\le3\sqrt R/4} (b_*/R)^3\,dq
                      \le C\mathcal V/R^2\le C
\]
by the backward star volume and $1-\omega_3\ge1$ there. For the second, use dyadic $s$ annuli, with radial cutoffs equal to one on neighborhoods of the corresponding half-open bands and with bounded overlap. Apply lower semicontinuity and gradient locality on each band to $G_R$ of §3. Up to constants their squared gradient bounds weighted by the band radius sum to at most
\[
 \frac C{\alpha_R^2}\int_{r\ge c s_0R}
      \frac rR\left(|\nabla_q w^\#|^2+R^{-1}|w^\#|^2\right)
                                                 dr\,dq\le C_{s_0}.
\]
Here the integrals in $q$ are restricted to the cutoff chart. The first term uses $D/(R\alpha_R^2)\le C$. For the second use the mass estimate with $r^3$ and $r\ge c s_0 R$. Taking finite sums first proves the assertion over all bands.

By (B9) and (E13),
\[
 \sum_{s_j>s}\|P_j\|_2
   \le C\left(\sum_{s_j>s}s_j|D_j|\right)^{1/2}
           \left(\sum_{s_j>s}s_j\|\nabla G_j\|_2^2\right)^{1/2}
                           \quad (s\ge s_0).                       \tag{E14}
\]
Thus the source solution of (E10) on $0<t<1/s_0$ is the absolutely convergent series
\[
                    U(t)=\sum_{t_j<t} S(t-t_j)P_j,\qquad
                        S(t)=e^{it\Delta_q/2}.                     \tag{E15}
\]
In fact the series solves the equation distributionally and tends to zero in $L^2$ at zero. Its difference from $U$ is a homogeneous solution of constant $L^2$ norm by the Fourier-transform argument of (B18). The finite integral in (E10) provides a sequence of times approaching zero along which $\|U\|_2$ tends to zero. Thus the difference vanishes. Formula (E15) holds for almost every time.

Put $A(s)=\sum_{s_j>s}|D_j|$ and $B(s)=\sum_{s_j>s}s_j|D_j|$. By disjointness, (E12), (E14) and unitarity, for almost every $s>s_0$,
\[
 (s/\alpha)^2 A(s)\le \|U(1/s)\|_2^2
           \le C B(s)\sum_{s_j>s}s_j\|\nabla G_j\|_2^2.             \tag{E16}
\]
The layers are bounded above. Indeed if $A(s)>0$ for every $s$, then
$B(s)=s A(s)+\int_s^\infty A(u)\,du$.
By (E13)–(E16), for sufficiently large $s$ this forces
$s^2 A(s)\le C'\int_s^\infty A(u)\,du$
almost everywhere. The positive tail integral has logarithmic derivative at least $-C'/s^2$, incompatible with tending to zero at infinity. Thus $s_*=\sup\{s_j:s_j>s_0\}$ is finite. For $s\in(s_0,s_*)$ cancel $A(s)>0$ in (E16) using $B(s)\le s_* A(s)$. As $s\uparrow s_*$ the summable gradient series must retain a nonzero atom. Hence $s_*$ is attained.

The first jump now occurs at $t_*=1/s_*$. Absolute summability and continuity of $S$ give a strong $L^2$ limit $P_*$ from above at this time. The first case of (E12) forces $|G_*|=(\pi/\alpha)\mathbf1_{D_*}$ almost everywhere. As in §6 of pressure-back.md, this nonzero indicator multiple cannot belong to $H^1(\mathbb R^2)$. This contradiction proves (E1).

In particular (E1) and $|O|\le2|A|$, $\mathcal V\le3|O|$, (P1) already imply $L/R\to\infty$. The remainder of this argument controls normalized room mass near each finite parabolic scale even when $L/R$ tends to infinity.

## 5. A summation estimate for disjoint jumps

We give the argument needed for infinite-area supports, where (E14) may fail. Let $\Delta$ be the usual planar Laplacian with Fourier multiplier $-|\xi|^2$, and $S(t)=e^{it\Delta/2}$. For any finite set of $H^1(\mathbb R^2)$ functions $P_j$ vanishing off pairwise disjoint measurable sets, times $t_j$ in an interval $I$ of length $h$, and $t_0\in\bar I$, we claim
\[
 \left\|\sum_{t_j\in I}\big(S(t_0-t_j)-1\big)P_j\right\|_2
                 \le C\sqrt h
                    \left(\sum_{t_j\in I}\|\nabla P_j\|_2^2\right)^{1/2}.
                                                                    \tag{E17}
\]
Any choices of endpoints are allowed if all times used are at distance at most $h$ from $t_0$.

### 5.1. An external maximal theorem and the precise deduction

We use [Du, Guth and Li, *A sharp Schrödinger maximal estimate in* $\mathbb R^2$, Annals of Mathematics 186 (2017), p. 608, Theorem 1.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v186-n2-p05-p.pdf#page=2). For data with Fourier support in a fixed unit annulus the $L^3$ norm on a disk of radius $B\ge1$ of the maximum over Schrödinger times from 0 to $B$ is at most $C_\eta B^\eta$ times the $L^2$ norm of the data, for any $\eta>0$. Here maximum means supremum. The opposite sign follows by conjugation, the factor $1/2$ by parameter restriction, and translations of the disk by invariance. A fixed finite change of annulus is covered by splitting into finitely many annuli and rescaling.

For clarity the consequence we need is a **global $L^2$** bound, not a global $L^3$ claim:
\[
 \left\|\sup_{|t|\le1}|S(t)f_K|\right\|_{L^2(\mathbb R^2)}
                 \le C K^\gamma\|f_K\|_2,\qquad K\ge1,\quad
                    \gamma=2/3+2\eta<1,                            \tag{E18}
\]
for Fourier support $|\xi|\asymp K$. Scale to unit frequency so the time length is $B=K^2$. Tile the plane by squares of side $B$ and use a smooth unit-frequency cutoff equal to one on the relevant annulus. On a given square first restrict the data to a sufficiently large fixed enlargement of that square and then apply the Fourier cutoff. Hölder from $L^3$ to $L^2$ and the quoted theorem bound the norm there by $C_\eta B^{1/3+\eta}$ times the enlarged data norm. The enlarged squares have bounded overlap. The omitted data contribute at points of the square only via the cutoff kernel with $|x-y|\ge C_0 B$ for $C_0$ large. In that region the kernel of $S(t)$ times the cutoff is bounded for all $|t|\le B$ by $C_m(1+|x-y|)^{-m}$ for every $m$, by repeated Fourier integration by parts since the spatial frequency is in a fixed annulus. The resulting global error is bounded in $L^2$ by convolution with this integrable majorant. Sum squares and undo the dilation. This gives (E18).

### 5.2. Proof of (E17)

First take $h=1$. Test the sum against a smooth function in a dyadic Fourier annulus $|\xi|\asymp K$, denoted by $f_K$. Transfer one spatial derivative to each $P_j$ by the identity
$\langle P_j,g\rangle=\langle\nabla P_j,\nabla(-\Delta)^{-1}g\rangle$
for such test frequencies. The supports of these gradients are disjoint up to null sets by Sobolev locality. Hence the absolute pairing is at most
\[
  \left(\sum\|\nabla P_j\|_2^2\right)^{1/2}
  \left\|\sup_{|t|\le1}
      |(S(t)-1)\nabla(-\Delta)^{-1}f_K|\right\|_2.
\]
For $K\ge1$ the last norm is at most $C K^{\gamma-1}\|f_K\|_2$ by (E18). For $K<1$ it is at most $C K\|f_K\|_2$ by integrating the time derivative and using unitarity. The two dyadic bounds are summable, proving (E17) at unit length by duality. The spatial dilation by $\sqrt h$ proves the claimed estimate by parabolic scaling. In particular for a countable family with square-summable $H^1$ norms on a bounded time interval, the sums $\sum S(-t_j)P_j$ converge unconditionally in $L^2$. Indeed the frozen sum of the $P_j$ is orthogonal, and (E17) bounds the remainder for every finite subfamily.

## 6. Energy identity for possibly dense jump times

We work on a bounded time interval $[a,b]$ inside $(0,\infty)$ with endpoints off the countable time set. By (E8), $\sum_{a<t_j<b}\|P_j\|_{H^1}^2<\infty$. The distributional solution (E10) has a representative possessing both strong $L^2$ one-sided limits at every interior time. In fact in the interaction representation it is
\[
                S(-t)U(t)=V+\sum_{a<t_j\le t} A_j,\qquad
                         A_j=S(-t_j)P_j .                          \tag{E19}
\]
Here $V$ is a constant vector. The sums converge uniformly in the cutoff time by unconditional convergence, and finite sums solve the appropriate source equation. The source measures converge on compact subsets by disjoint supports and Cauchy–Schwarz. The remaining homogeneous distributional solution has constant interaction representation by the Fourier argument of (B18). This proves (E19), using the right-continuous representative. The second case of (E12) implies
\[
                     \langle S(-t_j)U(t_j+),A_j\rangle=0          \tag{E20}
\]
because $P_j$ is supported on $D_j$, and the strong right limit vanishes there.

We justify summation of the energy changes in (E20). This is necessary since unconditional convergence alone need not permit an ordered double sum. Use the real inner product given by the real part of the complex one. Split $[a,b]$ dyadically and classify every distinct ordered pair $t_i<t_j$ by the first split placing them in the left and right children of the same interval $I$. Assign endpoints consistently to a unique child. Put
$M_I^2=\sum_{t_j\in I}\|P_j\|_{H^1}^2$.
For any left and right subfamilies in those children the inner product of their sums of $A_j$ is bounded in modulus by
\[
                             C_{a,b}\sqrt{|I|}\,M_I^2.              \tag{E21}
\]
Indeed apply the same unitary $S(t_0)$ to both sums, with $t_0$ the midpoint. Each is its frozen sum of $P_j$ plus an error of norm $\le C\sqrt{|I|}M_I$ by (E17). The frozen sums are orthogonal by disjointness and have norm at most $M_I$. This proves (E21), including for infinite subfamilies.

At depth $n$ the sum of the bounds (E21) is at most $C_{a,b}2^{-n/2}M_{[a,b]}^2$, uniformly in all subfamilies. Thus the sum of these block inner products converges absolutely. For each fixed right index the preceding indices group by precisely these splits and sum by unconditional convergence. Summing over a finite right subfamily and then exhausting it, the dyadic bound permits passage to the limit. The result is the same as for simultaneous finite exhaustion on both sides, since at each fixed split the two sums converge. By the finite square expansion this ordered interaction therefore equals
\[
               \frac12\left(\left\|\sum A_j\right\|_2^2
                                          -\sum\|A_j\|_2^2\right).
\]
Now sum (E20) using (E19). The terms are $\langle V,\sum A_j\rangle$, the diagonal sum $\sum\|A_j\|_2^2$ and the ordered interaction just computed. Their sum is zero. Consequently
\[
            \|U(b)\|_2^2-\|U(a)\|_2^2
                          =-\sum_{a<t_j<b}\|P_j\|_2^2 .             \tag{E22}
\]
This argument allows accumulation at either end of any such compact interval and at interior times.

By (E10) one can choose $a\downarrow0$ off the time set with $\|U(a)\|_2\to0$. Equation (E22) now forces $U=0$ almost everywhere and all $P_j=0$. By the modulus relation in (E8) no layer of positive mass can exist. If (E2) failed, a subsequence of centers witnessing its failure would give such a layer by §3, while (E1) puts it in exactly this zero-shadow case. This contradiction proves (E2).

## 7. What remains open

By (P2) and (E2), after removal of every fixed annulus reaching up to $CR$, a fixed fraction of $N$ still lies in the narrow backward band. The estimates of polar.md that bound the pressure by the product of the two localized masses can also be used to locate weighted material volume at larger radii. Equations (E1)–(E2) do not give a uniform gap above $\pi$. For $r/R\to\infty$ the angular compactness cost on the transverse Fresnel scale grows like $r/R$, which need not stay bounded. The present limit proof does not classify that regime.

The full two-wall matching and the true outgoing field entered via the selected signed conormal, (E3), and the pointwise expression (E11) inside the actual material. In particular a decaying auxiliary incident wave need not yield the nonzero plane in (E12), so the exclusion of bounded $N/R^2$ cannot be inferred for that comparison experiment.
