# Effective radial support and angular separation for the physical unit plane

Author argument by ht-pressure. We prove a growth obstruction of every fixed polynomial order for an exact match in the half-turn problem. The proof uses the estimates of [polar.md](polar.md) and the local transfer calculations in [pressure-back-support.md](pressure-back-support.md). We specify the exact ranges and changes needed below. Neither the conclusion nor the size bound assumed for contradiction in pressure-back-support.md is an input.

## 1. Result and scales

Keep the original positive prescribed frequency, single coefficient-one incident plane, complete complex far field, smooth complete Dirichlet walls, connected legal materials and connected own exteriors, with the true three-dimensional Sommerfeld condition. Let $A$ be a positive smooth radial graph about a point of an axis parallel to the incident direction, $B$ its image under the half-turn $\mathscr R$ about that axis. Assume that zero is a regular value of the difference of the two radii. Any number of crossing curves is permitted. Use the normalized variables of polar.md, with lengths multiplied by $k$, the center at zero, the incident direction $e_3$ and $p=e^{iz}$. Write $a,b$ for the two radii, $O=A\cup B$, $Q=B\setminus\bar A$, $b_*=\max(a,b)$ and
\[
 L=\max a,\quad W=\max|b-a|,\quad
 \epsilon=1-\pi^2/W^2,\quad R=\epsilon^{-1},\quad
 w=U_A|_Q,\qquad N=\int_Q r |w|^2\,dx,\quad
 \mathcal V=\int_O [1-\omega_3+(1+r)^{-2}]\,dx .
\]
Here $r=|x|$, $\omega=x/r$, and the room field is extended by zero. For a full-column match one has $W>\pi$ by polar.md. We claim that **along any sequence of exact matches with $W\downarrow\pi$, for every fixed $P>0$**
\[
     \frac{N}{R^P}\longrightarrow\infty,\qquad
     \frac{\mathcal V}{R^P}\longrightarrow\infty,\qquad
     \frac{L}{R^P}\longrightarrow\infty.                            \tag{U1}
\]
The same statement holds without monotonicity as $W\to\pi$ from above. In particular, for each fixed $\gamma>0$ there exists a constant $c_\gamma>0$ such that any exact match satisfies
\[
     k W_{\rm phys}>\pi+c_\gamma\left(
      \frac{|A_{\rm phys}|}{L_{\rm phys}^3}
                       +(k L_{\rm phys})^{-\gamma}\right).         \tag{U2}
\]
No constant independent of $\gamma$ is claimed. This does not exclude unrestricted superpolynomial escape.

Argue by contradiction along $R\to\infty$, $N\le R^P$ for some fixed $P\ge 2$. No upper bound on $L$ enters the proof. All constants may depend on $P$. The fixed decimals in exponents are rational numbers. A rapid bound means $O_M(R^{-M})$ for every fixed $M$. Uniformity is always over the stated regions and geometries, with constants allowed to depend on a fixed number of window enlargements.

We use $N\asymp\mathcal V$ and the fraction of $N$ in (P2), which in particular lies in
\[
          r\ge c_0 R,\qquad u(\omega):=|\omega+e_3|\le C R^{-1/2}.
                                                                    \tag{U3}
\]
Choose $c_0$ smaller if needed. The room energy (P3) and $M\le\sqrt{ND}$, $D\le C N/R$ in (P4) yield
\[
  \|w^\#\|_{H^1(\mathbb R^3)}^2\le C N,\qquad
  \int r |\nabla_\omega w^\#|^2\,dr\,d\omega\le C N/R,\qquad
                         w^\#=w+w\circ\mathscr R.                  \tag{U4}
\]
The two labels are disjoint on every ray, with at most one occupied interval, ending at $b_*$ and of length at most $W\le4$. As in (S4)–(S5), let $Z$ be the common exterior total extended by zero in $O$, $F^s=Z-p$ and $\beta=(\Delta+1)Z$ the true upper conormal measure. With $\psi\ge0$,
\[
 \begin{split}
  F^s(x)&=-\int \frac{e^{i|x-x'|}}{4\pi |x-x'|}\,d\beta(x'),\\
  \int\psi\,d|\beta|&\le C\int |w^\#|[(\Delta+1)\psi]_+\,dx,\\
  \int\psi\,d|\beta|&\le C\int
           (|w^\#|\psi+|\nabla w^\#||\nabla\psi|)\,dx .
 \end{split}                                                       \tag{U5}
\]
The positive part follows from the real-component Kato inequalities before bounding their right sides. These are statements at fixed geometry with no geometry-dependent constants in the inequalities. The conormal on the upper wall in $(\Delta+1)w^\#$ is $-\beta$. The fundamental solution and this sign use the actual outgoing corrections and the common total on the true exterior.

### 1.1. Removing dependence on the largest radius

Use $(1+|x|^2)^{-1/2}$ in (U5), with a radial cutoff zero through $H/2$ and one beyond $H$ for $H\ge2$. There is no issue of compact support at each fixed geometry. The positive-part factor is bounded by $C/(1+r)$ on $r\ge H/2$ and zero below. By Cauchy–Schwarz with weight $r$ and the single occupied interval,
\[
 \int (1+r)^{-1}\,d|\beta|\le C\sqrt N,\qquad
 \int_{r\ge H} (1+r)^{-1}\,d|\beta|
                     \le C\sqrt{N/H}.                               \tag{U6}
\]
In fact the second squared weight on the occupied set is integrated as $\int r(1+r)^{-2}\,dr\,d\omega$, bounded by a constant without cutoff and by $C/H$ on the tail. Thus at sample points of polynomial size a rapid kernel bound times $(1+r')^{-1}$ is sufficient. If every source has distance at least one to a sample of polynomial size, the integral of the reciprocal distance is at most polynomial by (U6). When a region needs to be covered by local balls to prove rapid smallness, one may restrict to $r'\le R^{A}$ with $A$ depending on the target decay order. Beyond this cutoff the integral against the free-space kernel is arbitrarily small to the desired order by (U6), taking $A$ sufficiently large. This argument does not assume a polynomial bound on the unweighted variation of $\beta$.

## 2. A support defined by angular occupancy

Put
\[
             h_0=R^{0.499},\qquad q=0.40,\qquad
             p_*=0.498,\qquad b_0=100(P+1).
\]
For $u(\nu)\le1$ and $\rho\ge c_0 R/2$, let
\[
        C(\nu,\rho)=\{\omega:|\omega-\nu|\le h_0/\rho\}.
\]
Call $(\nu,\rho)$ occupied if at least half of this cap in spherical area satisfies $b_*(\omega)\ge\rho$. Define $H(\nu)$ as the largest occupied $\rho$, and zero in the absence of one. Occupancy is closed in $(\nu,\rho)$ by upper semicontinuity of the integral of the indicators, since the defining inequalities are closed and the caps have continuously varying area. For fixed geometry all relevant radii are bounded. Uniformly in the sequence, occupancy implies
\[
                 \mathcal V\ge c h_0^2\rho,\qquad
                    H(\nu)\le C R^P/h_0^2,                         \tag{U7}
\]
since on these caps $1-\omega_3$ is bounded below and $O$ contains the radial segments through $\rho$ in the indicated directions, up to endpoints.

There is an occupied pair with $\rho\ge c_0R$ and $u(\nu)\le C'R^{-1/2}$. Otherwise for each such radius cover the angular region in (U3) by caps of radius $h_0/\rho$ with bounded overlap and centers in that region, increasing $C'$ if necessary. On each cap the zero set of $w^\#(\rho,\cdot)$ has at least half the area, hence
\[
        \int_{\rm cap}|w^\#|^2
          \le C (h_0/\rho)^2\int_{\rm cap}|\nabla_\omega w^\#|^2 .
\]
This follows by the mean Poincaré inequality on the cap and Cauchy–Schwarz on the support. Sum, integrate with $\rho^3d\rho$ and use (U4). The fraction of $N$ in (U3) would be $O(h_0^2/R)=o(1)$, impossible. One can take a maximal separated net for the cap cover.

Choose an occupied pair $(\omega_0,S)$ maximizing
\[
                   \frac{\rho}{(1+R^q u(\nu))^{b_0}} .
\]
Set $u_0=u(\omega_0)$, $\kappa=R^{-q}+u_0$. By (U7) and the previous paragraph
\[
       cR\le S\le C R^P,\qquad u_0\le C R^{-0.39},\qquad
       H(\nu)\le S\left(\frac{R^{-q}+u(\nu)}{\kappa}\right)^{b_0}
              \le S\left(1+\frac{|\nu-\omega_0|}{\kappa}\right)^{b_0}
                  \quad(u(\nu)\le1).                              \tag{U8}
\]
The first power bound follows from $(1+R^q u_0)^{b_0}\le C R^{P-1}$. The exponent $b_0$ can be very large; it is fixed along the sequence. The support bounds concern angular occupancy, with no assertion about isolated protrusions.

### 2.1. A pressure estimate on regions of low occupancy

Suppose $x_*$ is a point such that throughout $B_{10\sqrt R}(x_*)$ we have, with $y=\rho\nu$,
\[
           \rho\ge c_0R/2,\qquad u(\nu)\le1,\qquad H(\nu)<\rho .
                                                                    \tag{U9}
\]
If the last two inequalities hold but the radius is less than $c_0R/2$, this lemma is not used. Under (U9), $w^\#$ in $L^2(B_{2\sqrt R}(x_*))$ and $|\beta|(B_{\sqrt R}(x_*))$ are rapidly small.

To prove this, take nested balls centered at $x_*$ with radii between $2\sqrt R$ and $5\sqrt R$, separated by a fixed positive multiple of $\sqrt R$. Take a smooth cutoff $\zeta$ one on the smaller, zero outside the larger with physical gradient at most $C/\sqrt R$. For $U=r w^\#$ the Dirichlet equation tested with $\zeta^2\bar U$ gives
\[
 \int \left(|(\zeta U)_r|^2+r^{-2}|\nabla_\omega(\zeta U)|^2
               -(1-1/R)|\zeta U|^2\right)\,dr\,d\omega
       =\int \left(R^{-1}\zeta^2+|\nabla_x\zeta|^2\right)
                                             |U|^2\,dr\,d\omega .
\]
The radial difference on the left is nonnegative on every ray by the length and the two Dirichlet traces. On every radius cover the angular support of $\zeta U$ by caps of radius $h_0/r$ with centers in the larger ball and bounded overlap. There is a zero set of at least half the area in each cap by (U9). Applying the angular inequality just used yields
\[
       \int_{\rm smaller}|w^\#|^2\,dx
                  \le C R^{-0.002}\int_{\rm larger}|w^\#|^2\,dx .
\]
An arbitrary fixed number of nested cutoff steps is allowed, with constants depending on that number. This proves rapid decay by (U4). A cutoff in (U5) now gives the pressure assertion. Together with (U6), this permits discarding, in a kernel integral with sources at distance at least one, any source region where (U9) holds around every source point. Within $r'\le R^A$ use a cover by polynomially many balls centered at such points and outside use the tail bound. A bounded multiple of the reciprocal distance is allowed.


## 3. Local windows near the effective support

Use two alternatives.

* In the oblique case $u_0\ge R^{-p_*}$ take $T=R^{0.998}$ and work on
\[
               S|\omega-\omega_0|\le C_2(Tu_0+\sqrt R).            \tag{U10}
\]
Here $u/u_0\to1$ uniformly since $T/S=O(R^{-0.002})$ and $\sqrt R/(S u_0)=O(R^{-0.002})$.
* In the axial case $u_0<R^{-p_*}$ take $T=R^{0.96}$ and work on
\[
       S|\omega-\omega_0|\le C_2 T\kappa,\qquad
                         u(\omega)\le C_2 R^{-p_*}.                 \tag{U11}
\]
Now $\kappa\asymp R^{-0.40}$, $T\kappa\asymp R^{0.56}$ and $u=o(\kappa)$.

The constant $C_2$ may be any fixed positive number. Enlarging by fixed physical transverse distances $C\sqrt R$ at radius $S$ only requires changing $C_2$. In both cases $S|\omega-\omega_0|\le C T\kappa$. Define $\eta_j,A_j^\lambda,K_j^\lambda$ as in (S10), with a fixed nonnegative smooth bump $\eta$ supported inside $(0,1)$ of integral one:
\[
 \begin{split}
  \eta_j(r)&=T^{-1}\eta((S-r)/T-j-3),\\
  A_j^\lambda(\omega)&=\int \eta_j(r)e^{i\lambda r} F^s(r\omega)\,dr
                       =-\int K_j^\lambda(\omega,x')\,d\beta(x'),\\
  K_j^\lambda(\omega,x')&=\int
             \eta_j(r)\frac{e^{i(\lambda r+|r\omega-x'|)}}{4\pi|r\omega-x'|}\,dr .
 \end{split}                                                        \tag{U12}
\]
Use any fixed positive integer $j$. The kernels may have an integrable logarithmic singularity on rays, harmless in the surface measure integral.

### 3.1. Remote sources at radial frequency one

For $\lambda=1$ throughout both regions, and for $\lambda=-\omega_3$ in (U11), the integral over sources $|x'-S\omega|>C_j T$ is rapid provided $C_j$ is sufficiently large. The same holds after inserting any bounded cutoff depending only on the source. Here and below the regions for the sources are independent of the averaging radius $r$.

Put $x'=r'\omega'$, $d=|x'-r\omega|$, $v=(x'-r\omega)/d$. On the remote region $d$ is a sufficiently large multiple of $T$ and comparable to $|x'-S\omega|$. Choose a small constant $c_b>0$ depending on $b_0$. If
\[
                 \lambda-v\cdot\omega<c_b^2\kappa^2               \tag{U13}
\]
at some radius of the averaging interval, then $|v-\omega|\le 2c_b\kappa$ for sufficiently large $R$. Indeed $1-\lambda=0$ or $1-\lambda=u^2/2=o(\kappa^2)$. Thus $r'\ge r+(1-o(1))d$ and $|\omega'-\omega|\le C c_b\kappa d/r'$. For every $\rho\nu\in B_{10\sqrt R}(x')$ we get
\[
      \frac{|\nu-\omega_0|}{\kappa}
             \le C\frac{T}{S}+C c_b\frac{d}{r'}+
                                      C\frac{\sqrt R}{r'\kappa}.
\]
Here $r'\ge S$, $\sqrt R/\kappa\le R^{0.90}=o(T)$ and $d/r'\le 2$. By (U8) and the elementary inequality $(1+t)^{b_0}\le1+C_{b_0}t$ on $0\le t\le1$,
\[
                H(\nu)\le S+C_{b_0,C_2}T+C'_{b_0} c_b d .
\]
Take $c_b$ small and then $C_j$ large. This bound is strictly below $\rho\ge S-(j+4)T+(1-o(1))d-10\sqrt R$. The directions are near $-e_3$ and the radii exceed $c_0R/2$. Such sources satisfy (U9).

For all other remote sources the phase derivative $D_1=\lambda-v\cdot\omega$ is at least $c_b^2\kappa^2$. The derivatives of $D_1$ of order $m\ge1$ are $O_m((1-(v\cdot\omega)^2)d^{-m})$ by differentiating the distance. The factor $1-(v\cdot\omega)^2$ is at most $C D_1$ since $1-\lambda=o(\kappa^2)$. As in §2.1 of pressure-back-support.md each radial integration by parts gains $C/(T\kappa^2)\le C R^{-0.16}$, retaining the factor $C/|x'-S\omega|$. By (U6) the integral is rapid. This proves the assertion. The choice of which sources to discard using (U9) can depend on the sample direction, as all the resulting integral bounds are uniform.

For the return test $\lambda=-\omega_3$ in (U11), among the remaining sources with $|x'-S\omega|\le C_j T$ those of perpendicular distance greater than $C'_j\sqrt R$ to the sample line also have rapid integral. In fact $T u\le C R^{0.462}=o(\sqrt R)$, and for perpendicular distance $l>C'_j\sqrt R$ the radial derivative is at least $c l^2/d^2$. On dyadic pieces with $d\sim D'$ the radial differentiation in §2.1 of pressure-back-support.md gains $C D'/l^2\le C T/R$ per step. Integrate by (U6).

### 3.2. Transfer on a two-sided radial window

In the scaled metric $S^2/R$ times the spherical metric, write $dQ=S^2 d\omega/R$, $|\nabla_Q|=\sqrt R|\nabla_\omega|/S$ as in §3 of pressure-back-support.md. We reuse the disk notation $D_m$ of fixed scaled radius $m$ and the angular functions $m_j,P_j$ of that section, now **with two-sided radial cutoffs**:
\[
 \begin{split}
       M_{m,j}^2&=\int_{D_m}\int_{|r-S|\le jT}|w^\#|^2\,dr\,dQ,\\
       m_j&=\|\theta_j w^\#\|_{L^2(dr)},\qquad
       P_j=\pi^{-1}\int e^{ir}\theta_j w^\#\,dr .
 \end{split}
\]
The smooth $\theta_j$ has values in $[0,1]$, is one when $|r-S|\le jT$, vanishes for $|r-S|\ge(j+1)T$ and has derivative bounded by $C/T$. Use $m_j^{(1)},m_j^{(2)}$ for the two labels separately. Write $M_+$ for a larger fixed local norm with adjusted indices. Let $A_j=A_j^1$. For angular $g\in H^1_Q$ supported in the disk, now require
\[
         S-(j+1)T\le b_*\le S+(j+1)T+4\quad\hbox{where }g\ne0 .
                                                                    \tag{U14}
\]
This holds when $g$ contains a factor vanishing where $m_j=0$. We obtain
\[
 \begin{split}
 &\|P_j\|_{H^1_Q}+\sum_{\ell=1,2}\|m_j^{(\ell)}\|_{H^1_Q}
          +\|m_j\|_{H^1_Q}+\|m_j\|_\infty\le C M_+,\\
 &\left\|\ |P_j|-\frac{m_j}{\sqrt{2\pi}}\right\|_2
       +\|P_j-\theta_j(b_*)P_{j+2}\|_2\le C R^{-1/2} M_+,\\
 &\left|\int g(A_j+P_{j+2})\,dQ\right|
      \le C\|g\|_{H^1_Q}\left(\Xi M_++O(R^{-\infty})\right),\qquad
       \Xi=R^{-1/4}+T/S+(\log R)^2\sqrt{T/R}.                        \tag{U15}
 \end{split}
\]
For precision here are the dependencies and the checks against all changes in §§3.1–3.3 of pressure-back-support.md.

1. The proof of (S11)–(S14) uses cutoffs one on the intervals meeting the chosen radial window. Every such interval is wholly within an additional four in both radial directions, with $\theta_{j+2}=1$ where needed. The integration by parts, nonnegative radial deficit and projection onto the first sine on long rays are unchanged. In (S11) replace the inner integration region by $|r-S|\le jT$; its right side still involves a larger fixed window. The supremum proof holds with two-sided $\theta_j$ since the derivative enters only as its square. These steps give the first two lines and the angular energy bound in (S11). All local norms are polynomial by (U4).
2. The constant-kernel integral (S16) holds on $|r'-S|\le C_3 T$. Outside a sufficiently large such window §3.1 above gives a rapid contribution, including in an angular test by the local $L^1_Q$ bound on $g$. In the window the measure variation is polynomial by (U6). Use (S17) with $\xi=0.0002$, so $\sqrt T R^\xi=o(\sqrt R)$ in both cases. The dyadic phase argument and the common rotation proof of (S18) only use $T/S=o(1)$ and the two displayed scales. The proof of (S19) then applies with (U14): the $\eta_j$ integral up to $r'=b_*$ is one on this support. The radial cutoff used in (S19) can be one on the full range in (U14); the bounded angular support of the comparison error only uses larger fixed disks. The bound (U6) replaces (S3) for rapidly small angular errors on this radial window.
3. In the signed conormal extraction (S20)–(S22), (U14) ensures a cutoff one on every contributing interval. The selector still vanishes at the lower endpoint and has upper value $1-\ell$ as there. The errors depend only on the length, the radial sine deficit, $\nabla_Q w^\#$ in a larger fixed window and the norm of $g$. The normalization in (S20) gives $-2iP_{j+2}$ on those intervals, with error $O(R^{-1/4}+T/S)M_+\|g\|_{H^1_Q}$. Combining with the factor $-i/2$ from the outgoing angular integral yields the last line of (U15).

In particular no bound on $b_*$ itself is used to remove high narrow spikes on the local disks. The two-sided cutoffs in the chamber tests and (U9) for the remote sources perform different functions.


## 4. Decay of chamber mass and the axial contradiction

As in (S23), on $m_j>0$ the whole averaging interval lies inside $O$, hence
\[
       A_j=-\int\eta_j(r)e^{ir(1+\omega_3)}\,dr .
\]
On (U10) this is rapid since $T u^2\ge cR^{0.002}$. On (U11) it is
\[
             -e^{i\Phi}+O(R^{-0.036}),\qquad
    \Phi=S(1+\omega_3),\qquad |\nabla_Q\Phi|\le C R^{0.002}.         \tag{U16}
\]
In (U15) the gains for $\Xi$ are $O(R^{-0.0008})$ on (U10) and $O(R^{-0.018})$ on (U11). Apply (U15) with $g=\zeta^2\overline{P_j}$ for a fixed nonnegative cutoff $\zeta$ equal to one on the disk. The second line of (U15) and $0\le\theta_j\le1$ give
\[
   \operatorname{Re}\int\zeta^2\overline{P_j}P_{j+2}\,dQ
                      \ge\|\zeta P_j\|_2^2-C R^{-1/2} M_+^2 .
\]
The incident term is rapid in the first case and may be bounded by $C\|\zeta P_j\|_2$ in the second. This gives
\[
 M_{m,j}^2\le
 \begin{cases}
 C R^{-0.0008} M_+^2+ O(R^{-\infty}), &\text{on (U10)},\\
 C_{m,j}+C R^{-0.018} M_+^2,          &\text{on (U11)} .
 \end{cases}                                                       \tag{U17}
\]
The estimates are uniform for centers in any fixed one of the regions, with the right side using larger fixed windows. As in (S25), iteration any fixed finite number of times is allowed. All such enlarged disks are inside regions with larger fixed constants. Since the last norm has a fixed polynomial bound, (U17) proves rapid decay of every $M_{m,j}$ on (U10), and a uniform bound for each fixed $m,j$ on (U11).

### 4.1. Transport along a short segment in (U11)

We claim that in the axial case every fixed $M_{m,j}$ with center satisfying
\[
                       S|\omega-\omega_0|\le C\sqrt R              \tag{U18}
\]
tends uniformly to zero. This step is needed before the second line of (U17) can be upgraded. The distance of $\omega_0$ to the axis in the scaled metric can be arbitrarily larger than $T$; we only need to reach the axis or decrease the support upper bound by enough to leave the radial window.

Assume some such local norm stays bounded below along a subsequence. In conformal planar coordinates based at the pole and normalized in the scaled metric, consider fixed squares of side four in (U11), with fixed enlargements allowed. These coordinates and their inverse have bounded metric factors on the region, and the half-turn is negation. For every such square $E$ and fixed $0<\sigma<1$ the proof of (S26)–(S27) gives
\[
     |E\cap\{m_j>\sigma,\quad m_{j+2}\le \sqrt{2\pi}/2\}|=o(1)     \tag{U19}
\]
uniformly in planar area. Indeed in (U15) use
$g=\zeta\min(1,m_j/\sigma)\overline{(P_{j+2}-e^{i\Phi})}$ with the nonnegative cutoff one on $E$. It has $H^1_Q$ norm $O(R^{0.002}\sigma^{-1})$ by (U15)–(U17) and the bounded radial length. Thus the integral of $|P_{j+2}-e^{i\Phi}|^2$ over the part with $m_j>\sigma$ is $o(1)$ by (U16). The second line of (U15) gives (U19).

At least one label has $n=m_j^{(\ell)}$ bounded below on a set of fixed positive area in a square at bounded scaled distance from $\omega_0$. This follows from the presumed lower bound and the uniform supremum estimate on $m_j$. Put $m'=m_{j+2}^{(\ell)}$, $s=n^2/(m')^2$ where $m'>0$. Set $c_*=\sqrt{2\pi}$. With fixed $s_0,b_1>0$ reduced if necessary, (U19) and disjointness give in the initial square
\[
                     |\{m'\ge c_*/2,\ s\ge s_0\}|\ge b_1 .         \tag{U20}
\]
The square propagation rule following (S29) applies unchanged to these two-sided cutoffs. To check its estimate (S28), on $n>0$ the full radial interval has $\theta_{j+2}=1$ and the oscillation of $\theta_j^2$ across it is $O(1/T)$. Thus
\[
   |\nabla_Q s|\le C (T m')^{-1}
       \|\nabla_Q w^{(\ell)}\|_{L^2(|r-S|\le (j+3)T)}
             \quad\text{a.e. on }m'>c_*/4 ,
\]
where $w^{(\ell)}$ denotes this label's field. On $n=0$ the derivative vanishes almost everywhere in that range. The remaining ingredients of the rule are the uniform local $L^2$ gradient bounds on $m'$ and on the chamber label from (S11), (U15), (U17), and the small exceptional set (U19). In particular the horizontal and vertical lines in its proof can be selected with uniformly bounded line integral of $|\partial_l m'|^2$, line integral of $|\partial_l s|$ on $\{m'>c_*/4\}$ at most $C/T$, and exceptional length $o(1)$. A descent of $m'$ from $c_*/2$ to $c_*/4$ with $s\ge s_0/4$ would require a fixed positive exceptional length by Cauchy–Schwarz. This is the reason for the uniform threshold loss $C/T$ and the renewal of the same area bound $b_1\le 1$ in a square with center moved at most one in each coordinate. Starting from (U20), one may thus reach any chain of $o(T)$ such squares with the same label and index, with the threshold remaining above $s_0/2$ for large $R$. On the terminal square the label is positive except on area at most one.

Choose a constant $K_j>j+20$. If $S u_0\le K_j T\kappa$, move to the square centered at the pole. Otherwise move on the meridian from $\omega_0$ toward the pole to a terminal center $\omega_1$ defined by
\[
                    u(\omega_1)=u_0-K_j T\kappa/S .
\]
In either case the starting square is a bounded scaled distance from $\omega_0$. The whole path with fixed square margins satisfies (U11) for a sufficiently large fixed $C_2$. Indeed the meridian decreases $u$, its length is comparable to the decrease in $u$ at these small angles, and margins of order $\sqrt R/S$ are allowed. It takes
\[
                 O(1+T\kappa/\sqrt R)=O(R^{0.06})=o(T)
\]
steps. The pole square is impossible since the label and its half-turn translate are disjoint on this square of area sixteen. At the other terminal center and on its fixed scaled enlargements, including physical balls of radius $10\sqrt R$ at radii $S+O(T)$, (U8) gives
\[
          H(\nu)\le S(1-K_j T/S+O(\sqrt R/(S\kappa)))^{b_0}
                                  \le S-(K_j-1)T .
\]
Here $\sqrt R/\kappa=o(T)$ and $b_0\ge1$. Therefore (U9) holds around the entire terminal window $|r-S|\le(j+3)T$. Its chamber norm is rapidly small by §2.1 and a polynomial cover, contrary to (U20) propagated there. This proves the claim on (U18).

### 4.2. Return in the axial case

By (U15) the local suprema of $m_j,|P_j|$ on (U18) are now $o(1)$ for all fixed indices. Take $g=\zeta m_j e^{-i\Phi}$ in the last line of (U15), with $\zeta\ge0$ equal to one on the disk. Its $H^1_Q$ norm is at most $C R^{0.002} M_+$. The negative real part of the pairing is at least $\tfrac12\int \zeta m_j\,dQ$ by (U16) and the supremum bound for $P_{j+2}$. Since $m_j^2\le C m_j$, we obtain
\[
            M_{m,j}^2\le C R^{-0.015} M_+^2+O(R^{-\infty})
\]
on (U18). Iteration yields rapid decay on these disks.

Choose any $\omega$ in the winning cap $C(\omega_0,S)$ with $b_*(\omega)\ge S$, guaranteed by occupancy. Then
\[
                       A_1^{-\omega_3}(\omega)=-1.                 \tag{U21}
\]
By §3.1 all remaining sources have $|x'-S\omega|\le C T$ and transverse distance at most $C\sqrt R$ from the ray. Since $S|\omega-\omega_0|\le h_0<\sqrt R$, this is covered by the local norms just proved rapid with fixed margin. The singular kernel incurs no loss: on every sample $x$ the contribution from $|x'-x|\le1$ is controlled by
\[
    C\int_{|x'-x|\le2}|w^\#(x')|(1+|x'-x|^{-1})\,dx',
\]
using the test $(|x'-x|^2+\iota^2)^{-1/2}$ cut off through radius two in (U5) and letting $\iota\downarrow0$. Its uncut Laplacian is nonpositive and the displayed weight is square integrable on the ball. The farther retained sources are controlled directly by (U5) with smooth cutoffs supported on the fixed enlargement. Thus the whole integral is rapid, contradicting (U21).


## 5. Oblique support and the exact transverse frequency of the incident wave

In this case $u_0\ge R^{-0.498}$ and $T=R^{0.998}$. The mere projection of the incident frequency on the winning ray is insufficient: some remote emitted directions could have the same radial projection and a larger value of $u$. We use the genuinely two-dimensional occupied set in the winning cap to test the transverse frequency as well.

Fix a linear isometry $J:\mathbb R^2\to\omega_0^\perp$, and use the transverse coordinates
\[
       \omega(y)=\omega_0(1-|y|^2/S^2)^{1/2}+Jy/S,\qquad |y|\le2h_0 .
\]
For all such real $y$ define
\[
      A(y)=A_1^{-\omega(y)_3}(\omega(y))
          =\int \eta_1(r)e^{-ir\omega(y)_3}F^s(r\omega(y))\,dr .    \tag{U22}
\]
In the winning cap $|y|\le h_0$ and $d\omega$ is comparable to $S^{-2}dy$. Thus $A(y)=-1$ on a measurable set of area at least $c h_0^2$ inside $|y|\le h_0$. The equation here is the true unit coefficient, not a conclusion from the modulus of a pressure.

### 5.1. Retaining only transverse oscillations

For $x'=r'\omega'$ let
\[
 D=|x'-S\omega_0|,\qquad d=|x'-r\omega(y)|,\qquad
 v=\frac{x'-r\omega(y)}d,\qquad \phi=d-r\omega(y)_3 .
\]
We separate the sources into fixed subsets independent of $(r,y)$. In each test of existence or uniformity below, let $|y|\le2h_0$ and $r$ vary over the whole closed averaging interval, including the support of $\eta_1$. We claim that
\[
 \begin{split}
     A(y)&=A_*(y)+O(R^{-\infty}),\\
     A_*(y)&=-\int_{\mathcal B}\int
                \eta_1(r)\frac{e^{i\phi}}{4\pi d}\,dr\,d\beta(x'),
 \end{split}                                                       \tag{U23}
\]
uniformly in these real $y$, where on $\mathcal B$
\[
 D>C T,\qquad d\asymp D,\qquad
              c u_0\le |v+e_3|\le C' u_0
                       \quad\text{for all }r,y .                  \tag{U24}
\]
Here $C$ is a sufficiently large fixed constant.

First take $D\le C T$. With $l_0=|x'-(x'\cdot\omega_0)\omega_0|$, consider $l_0\le C'(Tu_0+\sqrt R)$. These sources have $|r'-S|\le C T$ and $S|\omega'-\omega_0|\le C''(Tu_0+\sqrt R)$. Here $r'\asymp S$, and $x'\cdot\omega_0>0$ since $T=o(S)$. They are covered by polynomially many fixed disks and a fixed radial margin in (U10). Their contribution is rapid by (U17) and the cutoff and Newton estimates of §4.2, with fixed enlargements containing the sample balls. For the rest of the near region the perpendicular distance $l$ to the line of $\omega(y)$ is comparable to $l_0$, because the shift is $O(h_0)=o(\sqrt R)$. Since $u(\omega(y))/u_0\to1$, for sufficiently large $C'$ we have
\[
      \partial_r\phi=-\omega(y)_3-v\cdot\omega(y)
       =1-v\cdot\omega(y)-u(\omega(y))^2/2\ge c l^2/d^2 .
\]
The same dyadic integration as in §3.1 gains $C T/R$ in each step, proving rapid smallness.

Now take $D>C T$. Then $d\asymp D$. If $|v-\omega(y)|>2u_0$ throughout, $\partial_r\phi\ge c u_0^2$ with $1-(v\cdot\omega(y))^2\le C\partial_r\phi$. Radial integration gains $C/(T u_0^2)\le C R^{-0.002}$ each step as in §3.1. The integral of $D^{-1}$ against $|\beta|$ on this region is polynomial by (U6).

For each remaining source $|v-\omega(y)|\le2u_0$ somewhere. This implies $|v+e_3|\le C' u_0$ uniformly throughout. In fact at that sample the perpendicular component of $x'$ relative to its ray is $O(Du_0)$ and its projection onto the ray exceeds the sampled $r$ by at least $cD$. Changing $y$ moves the perpendicular component by at most $C r' h_0/S=O(Du_0)$, since $r'\le S+D$, $h_0/T=o(u_0)$ and $h_0/S=o(u_0)$. Choosing $C$ large, the forward projection relative to every changed ray still exceeds every sampled $r$ by $c'D$. These facts give the stated bound.

Discard also every one of these sources for which $|v+e_3|\le u_0/4$ at some sample. Indeed then $r'\ge r+(1-o(1))d$. At that sample $u(v)\le u_0/4<u(\omega(y))$. Since $x'=r\omega(y)+d v$ is a positive sum of two vectors of directions in the same circular cone about $-e_3$ of small half-angle, we have $u(\omega')\le u(\omega(y))\le u_0+C h_0/S$. This cone is convex, for example by the inequality on transverse length by the axial projection times the tangent of its angle. Consequently throughout $B_{10\sqrt R}(x')$,
\[
             H(\nu)\le S\left(1+\frac{C\sqrt R}{S\kappa}\right)^{b_0}
                         \le S+C_{b_0}\sqrt R/\kappa=S+o(T)
\]
by (U8). The sample has $d\gg T$ with a sufficiently large fixed multiple, so the radius throughout that ball exceeds $H(\nu)$, and (U9) discards this source region. This verifies (U23)–(U24).

### 5.2. A square where the averaged value propagates

We record the transverse analyticity and quantitative bounds of $A_*$. They concern only the remote part (U23); no analyticity of the walls is used. Let $B>0$ be a fixed large constant to be chosen and put
\[
               s=B\log R/u_0 .
\]
Then $s=o(h_0)$, since $u_0 h_0\ge R^{0.001}$. Also $s=o(Tu_0)$ since $Tu_0^2\ge R^{0.002}$. Partition the plane into squares of side $s$. Among the squares meeting the disk of radius $h_0$ there is a square $E$ with
\[
                |\{A(y)=-1\}\cap E|\ge c_1 s^2                    \tag{U25}
\]
for a fixed $c_1>0$, by the area bound following (U22). Its center $y_*$ and the whole square are in $|y|\le2h_0$.

For every fixed $K>2$, $A_*$ extends holomorphically to the complex polydisk $|y_j-y_{*,j}|\le K s$, with
\[
                  |A_*|\le C R^{C_P} \exp(C u_0 K s) .              \tag{U26}
\]
To see this, use the bilinear dot product in the square roots defining $\omega$ and $d$, choosing the branches near their positive real values at $y_*$. The analytic changes of $r\omega$ are $O(Ks)$, which is $o(D)$. Thus $|d|\asymp D$ there and $v$ changes by $O(Ks/D)=o(u_0)$. The identity
\[
          \nabla_y\phi=-r(D_y\omega)^t(v+e_3)                     \tag{U27}
\]
gives $|\nabla_y\phi|\le C u_0$ on this polydisk since $r/S\to1$. The phase at the center is real, giving the exponential bound by integration along the segment from $y_*$. The $D^{-1}$ integral is polynomial by (U6), proving (U26) and justifying holomorphy under the integrals.

We show that
\[
                    \sup_{E}|1+A_*|=O(R^{-\infty}) .              \tag{U28}
\]
First, if a polynomial in two real variables has degree at most $n$ in each and modulus at most $M_0$ on a subset of relative area at least $c_1$ of a square, its supremum on the square is at most $C(c_1)^n M_0$ for $n\ge1$. Here is a short proof. On a unit interval with a subset of length at least $a$ choose $n+1$ points of the subset with pairwise separation at least $a/(4n)$ by successively removing intervals of that radius. After ordering, the $j$-th Lagrange denominator in modulus is at least $(a/(4n))^n j!(n-j)!$, $0\le j\le n$. Summing the interpolation bounds gives $(C/a)^n M_0$. In the square, at least a $c_1/2$ fraction of horizontal lines have a $c_1/2$ fraction of good points. Apply the interval result first on those lines and then on all vertical lines. This proves the square bound, also for complex coefficients.

Use the Taylor polynomial of $1+A_*$ at $y_*$ through degree $n$ in each variable. Its error on the square is bounded by $C R^{C_P+C K B}(2K)^{-n}$ by (U26) and the geometric series for the Cauchy coefficient bounds. Choose $K$ so large that the interpolation constant divided by $2K$ is at most $1/2$. For any target power take $n=\lceil C_2'\log R\rceil$ with $C_2'$ sufficiently large depending on this target, $P,B,K$. Then even after multiplication by the interpolation constant to power $n$ the error is below the target. On the set in (U25) the function $1+A_*$ is rapidly small by (U23), which absorbs this fixed polynomial interpolation loss. This proves (U28). This use of a square of logarithmic size in transverse frequency units is what permits positive relative occupancy, with no assumption of an open disk of directions on the wall.

### 5.3. The remote term has small angular average

In contrast to (U28), we construct a nonnegative probability density $\chi_R$ on $E$ such that
\[
                            \int_E\chi_R A_*\,dy=o(1).              \tag{U29}
\]
All choices of cutoff below are independent of $(r,x')$. At the real center of $E$, $|v+e_3|\ge c u_0$ and $|v+e_3|\le C u_0$. The component parallel to $e_3$ is $|v+e_3|^2/2=O(u_0^2)$ since $v$ is a real unit vector. The plane of $J$ has normal $\omega_0=-e_3+O(u_0)$ and $D_y\omega=J/S+O(h_0/S^2)$ there. By (U27), for each fixed $(r,x')$ there is one of the two coordinates with
\[
                        |\partial_{y_k}\phi|\ge c' u_0 .
\]
This choice may depend on $(r,x')$. On the complex polydisk of radius $3s$ around the center the same derivative changes by $O(s/D+s/S)=o(u_0)$, by the formulas in §5.2. Thus $b=(\partial_{y_k}\phi)^{-1}$ is holomorphic there with supremum at most $C/u_0$. The amplitude $a=(4\pi d)^{-1}$ has supremum at most $C/D$ there.

Take $n=\lfloor c_2 u_0 s\rfloor$, with $c_2>0$ fixed small. Use a product of two probability densities supported in the coordinate intervals of $E$ and satisfying
\[
            \|\partial_{y_k}^j\chi_R\|_{L^1}
                           \le (C n/s)^j,\qquad 0\le j\le n .
\]
For instance in each coordinate convolve $n+2$ identical normalized interval indicators of length $s/(n+2)$ and translate to the center. Each derivative can be assigned to a different factor and costs at most $2(n+2)/s$ in total variation, proving the estimate. The integration by parts can be taken on the whole real plane using these compactly supported functions.

For completeness the analytic coefficient bounds give, for this cutoff,
\[
       \left|\int_E e^{i\phi}a\chi_R\,dy\right|
                     \le \frac C D\left(\frac{C' n}{u_0 s}\right)^n .
                                                                    \tag{U30}
\]
At each integration by parts apply $f\mapsto\partial_{y_k}(bf)$, ignoring unit complex factors. After $j$ steps write the result as a sum of coefficients $a_{jl}$ times $\partial_{y_k}^l\chi_R$. The coefficients start with $a_{00}=a$ and obey
\[
                    a_{j+1,l}=(b a_{jl})'+b a_{j,l-1}.
\]
Use nested concentric polydisks with radii decreasing from $3s$ to $2s$ in $n$ steps. In the sum of coefficient suprema weighted by $(C n/s)^l$, differentiation costs $C' n/s$ by Cauchy's estimate on each smaller polydisk and the second term has the same cost from the weight. Multiplication by $b$ costs $C/u_0$. This proves (U30) by the $L^1$ bounds on the cutoff derivatives. The chosen coordinate can vary because the density has the required bounds in both coordinates.

Choose $c_2$ small so that the parenthesis is at most $1/2$. Thus the integral is bounded by $C D^{-1}\exp(-c u_0s)$. All constants here, including the positive $c$, are independent of the fixed $B$ for sufficiently large $R$ depending on it. Inserting in (U23), use the unit mass of $\eta_1$ and $\int_{\mathcal B}D^{-1}d|\beta|\le C R^{C_P}$ by (U6). Choosing $B$ sufficiently large proves (U29). But (U28) gives that this same probability average tends to $-1$. This contradiction excludes the oblique case.

## 6. Scope and endpoints

The two alternatives are exhaustive. Thus $N\le R^P$ on any sequence of matches approaching $\pi$ is impossible for each fixed $P$. Applying this with larger exponents and using $N\asymp\mathcal V\le C L^3$ proves (U1). For fixed $\gamma>0$, take the exponent larger than $1/\gamma$ in (U1). Then $L^{-\gamma}<\epsilon$ for sufficiently small $\epsilon$, and $W-\pi\ge c\epsilon$. Away from this range use $L\ge W>\pi$, and combine with (P1) by decreasing the constant to obtain (U2).

The transverse test in §5 is a consequence of the exact interior value $F^s=-p$ in the actual material. It separates directions which would be indistinguishable on a single ray. A mixture of additional incident waves would alter that value, the jump comparison and the pressure-to-volume estimates in polar.md. No auxiliary incident solution, finite collection of fitted moments, unrestricted analytic continuation of the physical field, or deformation of the walls is used. The proof permits arbitrary superpolynomial maximum radius even under the contradicted bound on $N$. It leaves open the case where $N$ itself grows faster than every fixed power of $R$, and makes no determination for general fixed widths.
