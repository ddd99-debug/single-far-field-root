# A supporting direction, angular transfer, and the two labels near the pole

This is an independent strengthening of the size estimate for positive radial half-turn graphs. It uses (P1)–(P5), (P8) and the localization (P2) of [polar.md](polar.md), plus elementary local estimates for the true chamber. It does not use a quantitative rate in a previous limit theorem, a Schrödinger maximal estimate or the other escape arguments. The key is to measure the incoming field **inside the actual material** by radial averages and recover it from the local illuminated conormal. The two chamber labels become incompatible on a connected disk about the axis.

## 1. Statement

Retain every original physical condition, including the sole coefficient-one incident unit-direction plane at the prescribed positive $k$, complete smooth Dirichlet boundaries and Sommerfeld outgoing corrections. Assume that the two legal materials are positive smooth radial graphs about a point on the half-turn axis parallel to the incident direction, with one material the half-turn of the other and with $0$ a regular value of the difference of the radii. Any number of transverse seams is permitted. In the normalized coordinates of polar.md, set
\[
   W=kW_{\rm phys}=\max |a-b|,\qquad L=kL_{\rm phys}=\max a,
      \qquad \epsilon=1-\pi^2/W^2,\qquad R=\epsilon^{-1}.
\]
For exact full-column equality $\epsilon>0$. Fix any $0<\delta<1/20$. We claim that, for all sufficiently large $R$ depending only on $\delta$,
\[
                           L>R^{3/2-\delta}.                           \tag{S1}
\]
In particular, combining with (P1), using a positive constant $c=c(\delta)$,
\[
     kW_{\rm phys}>\pi+c\left(
      \frac{|A_{\rm phys}|}{L_{\rm phys}^3}
                       +(kL_{\rm phys})^{-1/(3/2-\delta)}\right).         \tag{S2}
\]
The claim concerns a class of physical matches. No uniform lower bound above $\pi$ independent of the size and the volume fraction is asserted.

We argue by contradiction along a sequence with $R\to\infty$ and $L\le R^{3/2-\delta}$. All estimate constants and thresholds may depend on the fixed $\delta$. Write $\mathscr R$ for the half-turn, $O=A\cup B$, $b_*=\max(a,b)$, $Z$ for the common exterior total extended by zero, and
\[
       F^s=Z-p,\quad p=e^{iz},\quad
       \beta=(\Delta+1)Z,\quad
       w^\#=w+w\circ\mathscr R ,\qquad w=U_A|_{B\setminus\bar A}
\]
with the two rooms extended by zero. At each direction the two labels are disjoint, and the sum has at most one occupied radial interval, from $\min(a,b)$ to $b_*$. The length is at most $W\le4$. As in polar.md, $\beta$ is the actual pressure measure on the upper faces, with the material-outward orientation. The signed room measure $(\Delta+1)w^\#$ has upper term $-\beta$ and a lower term. No seam measure occurs. The two pressure fields are the real physical fields of this experiment, with complex values.

We use only polynomial global bounds at the assumed sizes:
\[
        \|w^\#\|_{H^1(\mathbb R^3)}+\|\beta\|_{\rm TV}
                                                \le C R^{C_1}.      \tag{S3}
\]
For the first, use (P2)–(P4) of polar.md, which give $\int |w|^2\le C\sqrt\epsilon N$, $N\le C\mathcal V\le C'L^3$, and the room energy equality. For the second, for either real component of a zero-extended room field, $(\Delta+1)|w_i|$ is nonnegative and dominates its absolute open-face conormal, as in §5.1 of polar.md. Thus for nonnegative tests
\[
 \int \psi\,d|\beta|
 \le C\int |w^\#|\,|(\Delta+1)\psi|\,dx,\qquad
 \int \psi\,d|\beta|
 \le C\int (|w^\#|\psi+|\nabla w^\#||\nabla\psi|)\,dx.             \tag{S4}
\]
One can sum the two separate labels and two real projections; the disjoint room interiors ensure the displayed bounds. Test by a cutoff equal to one throughout the housing for (S3). All pointwise identities are at fixed smooth geometry before estimates are taken. In particular there is the exact representation
\[
          F^s(x)=-\int \frac{e^{i|x-x'|}}{4\pi|x-x'|}\,d\beta(x'). \tag{S5}
\]
Indeed the right side has the same distributional image under $\Delta+1$ and the same radiation condition. The difference is a global homogeneous outgoing field. The continuous single-layer values agree also on the walls, by the piecewise smooth densities and Lipschitz faces at fixed geometry. No incident wave other than $p$ enters (S5).

## 2. A penalized supporting radius

Put
\[
   u(\omega)=|\omega+e_3|,\qquad q=\tfrac12-\delta/4,\qquad
   p_*=\tfrac12-\delta/100,\qquad \alpha=1-\delta/2.
\]
Choose $\omega_0$ maximizing
\[
              \frac{b_*(\omega)}{\max(1,R^q u(\omega))^\alpha}.
\]
Write $S=b_*(\omega_0)$ and $u_0=u(\omega_0)$. By (P2) some ray with $u\le C R^{-1/2}$ has $b_*\ge cR$. Its denominator is one for large $R$. Since $\alpha q>1/2-\delta/2$, we have
\[
          cR\le S\le R^{3/2-\delta},\qquad
                u_0\le C R^{-\delta/2}.                            \tag{S6}
\]
With $\kappa=\max(u_0,R^{-q})$, concavity and the Lipschitz bound on the chord distance imply
\[
          b_*(\omega')-S\le
               \alpha S|\omega'-\omega_0|/\kappa.                   \tag{S7}
\]
In particular, when $u_0\le R^{-q}$ one has $b_*(\omega')\le S$ on the entire cap $u(\omega')\le R^{-q}$, by the flat part of the weight.

We use two alternatives, with $T$ a physical radial averaging length.

* If $u_0\ge R^{-p_*}$ take $T=R^{1-\delta/100}$. Use directions with
\[
           S|\omega-\omega_0|\le C_2(T u_0+\sqrt R).              \tag{S8}
\]
On this region $u/u_0\to1$ uniformly, since $T/S=O(R^{-\delta/100})$ and $\sqrt R/(S u_0)=O(R^{-\delta/100})$. We also have $S|\omega-\omega_0|\le C T\kappa$.
* If $u_0<R^{-p_*}$ take $T=R^{1-\delta/4}$. Use the full disk
\[
                           u(\omega)\le C_2 R^{-p_*}.              \tag{S9}
\]
Here $u=o(\kappa)$ uniformly and $b_*\le S$ everywhere on this disk.

The fixed constant $C_2$ can be chosen arbitrarily large. Any fixed enlargement by transverse distances $O(\sqrt R)$ on the physical sphere of radius $S$ is included by increasing $C_2$. In either case $b_*\le S+C T$ on the stated region by (S7) or the flat part of the weight.

### 2.1. Removal of remote sources by radial averaging

Fix a nonnegative smooth function $\eta$ supported inside $(0,1)$ with integral one. For any fixed positive integer $j$ let
\[
     \eta_j(r)=T^{-1}\eta\big((S-r)/T-j-3\big),\qquad
     A_j^\lambda(\omega)=\int \eta_j(r)e^{i\lambda r} F^s(r\omega)\,dr .
\]
Use $\lambda=1$ on (S8) or (S9); we also allow $\lambda=-\omega_{0,3}$ at $\omega=\omega_0$. The source kernel in (S5) is
\[
       K_j^\lambda(\omega,x')=\int
              \eta_j(r)\frac{e^{i(\lambda r+|r\omega-x'|)}}
                                      {4\pi |r\omega-x'|}\,dr .     \tag{S10}
\]
For either choice of $\lambda$, all sources of $\beta$ with $|x'-S\omega|>C_j T$ have kernel $O_M(R^{-M})$ for every fixed $M$, with $C_j$ sufficiently large. All such rapid bounds are uniform on the indicated sets. To see this write
$d=|r\omega-x'|$, $n=(x'-r\omega)/d$. In the remote range $d$ is a sufficiently large multiple of $T$ on the support of the average. We claim
\[
                            \lambda-n\cdot\omega\ge c\kappa^2 .
\]
Otherwise $1-n\cdot\omega\le u_0^2/2+c\kappa^2$, so $|n-\omega|\le(1+\delta/10)\kappa$ after decreasing $c$. Thus $r'=|x'|\ge r+(1-o(1))d$ and $|\omega'-\omega|\le(1+o(1))|n-\omega|d/r'$ for $\omega'=x'/r'$. The last inequality follows from the perpendicular component and the small angle. In (S8), insert these bounds and the bound on $|\omega-\omega_0|$ into (S7), using $S/r'\le 1+o(1)$, to get $r'-S\le C T+(1-\delta/4)d$, impossible for the chosen multiple. In (S9) we have $u_0=o(\kappa)$, so we can ensure $|n-\omega|\le\kappa/2$. Thus $u(\omega')<\kappa=R^{-q}$, contrary to $r'>S$ by the flat part of the weight.

Write $D_1=\lambda-n\cdot\omega$. The derivatives of $D_1$ of order $m\ge1$ are bounded by $C_m(1-(n\cdot\omega)^2)d^{-m}$ by differentiation, starting with $\partial_r D_1=(1-(n\cdot\omega)^2)/d$. Here $1-(n\cdot\omega)^2\le 2(D_1+1-\lambda)\le C D_1$, since $1-\lambda\le\kappa^2/2$. Thus on the radial scale $T$ all derivatives of $D_1^{-1}$ are bounded by constants times $D_1^{-1}$. Each integration by parts gains $C/(T\kappa^2)\le C R^{-\delta/4}$, proving rapid decay.

There is a further localization for the test $\lambda=-\omega_{0,3}$ at $\omega_0$. Among the remaining sources, those with perpendicular distance $l=|x'-(x'\cdot\omega_0)\omega_0|$ larger than $C'_j(Tu_0+\sqrt R)$ also have rapidly small kernel. In the near range $d\le C''_j T$ and, for sufficiently large $C'_j$,
\[
         \lambda-n\cdot\omega_0\ge c l^2/d^2 .
\]
On smooth dyadic subintervals with $d\asymp D$ the derivatives of $d$ of order $m\ge2$ are $O_m(l^2 D^{-m-1})$, by differentiating $\sqrt{(r-x'\cdot\omega_0)^2+l^2}$. A smooth partition by $d/D$ has $m$-th radial derivative $O_m(D^{-m})$. Hence on a piece of length $O(D)$ each integration by parts costs $C D/l^2\le C T/R$. Summing the dyadic pieces preserves rapid smallness. By (S3), the discarded kernel integrals in both arguments are smaller than every inverse power of $R$.

## 3. Local transfer of the real pressure

In the angular metric multiplied by $S^2/R$ use area $dQ=S^2 d\omega/R$ and gradient norm $|\nabla_Q|=(\sqrt R/S)|\nabla_\omega|$. A disk of radius one has physical transverse radius $\sqrt R$ at $r=S$. Use disks $D_m$ of any fixed radius $m\ge1$ in these units, centered in the region under consideration. Every fixed enlargement is allowed, taking a slightly larger region. For a fixed integer $j$ put
\[
       M_{m,j}^2=\int_{D_m}\int_{r\ge S-jT}|w^\#(r\omega)|^2 dr\,dQ.
\]
The bound (S7) supplies a fixed upper cutoff $S+C T$ automatically on these disks. A larger fixed $m',j'$ can always be used for a local estimate, independently of $R$ and the center. We write $M_+$ for such an enlarged norm. A symbol $O(R^{-\infty})$ denotes estimates $O_M(R^{-M})$ for every fixed $M$. Fixed enlargements or polynomial factors preserve them.

### 3.1. Local energy and sine errors

For each label or their sum, denoted temporarily by $v$, one has
\[
 \int_{D_m}\int_{r\ge S-jT}
              (|v|^2+|v_r|^2+|\nabla_Q v|^2)\,dr\,dQ
                                              \le C M_+^2.          \tag{S11}
\]
Also on these angular disks, for rays whose occupied interval meets $r\ge S-jT$, the radial deficit
\[
     e^2=\int_{\rm ray}(|v_r|^2-\lambda_0 |v|^2)dr,\qquad
                                  \lambda_0=\pi^2/W^2,
               \qquad \int e^2\,dQ\le C R^{-1} M_+^2               \tag{S12}
\]
is nonnegative with the indicated bound. The ray integral is on the whole occupied interval. To prove both estimates choose a smooth product cutoff $\zeta=1$ on the indicated disks and intervals, vanishing outside a fixed enlargement, with $|\zeta_r|\le C/T$ and $|\nabla_Q\zeta|\le C$. Such cutoffs can be taken with a fixed extra $T$ of margin in each radial direction and a fixed angular margin. For $U=r v$ the equation tested by $\zeta^2\bar U$ gives
\[
 \int \left(|(\zeta U)_r|^2+r^{-2}|\nabla_\omega(\zeta U)|^2
                               -\lambda_0|\zeta U|^2\right)dr\,dQ
 =\int \left(R^{-1}\zeta^2+|\zeta_r|^2+
                               r^{-2}|\nabla_\omega\zeta|^2\right)|U|^2 dr\,dQ .
\]
The radial difference on the left is nonnegative on each ray by Dirichlet Poincaré. The right side is $O(S^2 R^{-1}M_+^2)$ since $r\asymp S$ and $T\gg\sqrt R$. This proves (S11) after division by the appropriate weights. On each contributing interval $r=b_*+O(1)$; the difference between the radial deficit of $U$ and $b_*^2 e^2$ is bounded by $CS\int(|v_r|^2+|v|^2)dr$. Since $S\ge cR$, this proves (S12). The argument applies to the two labels separately and adds over their disjoint interiors.

Choose smooth functions $\theta_j(r)$ between zero and one, equal to one for $r\ge S-jT$, zero below $S-(j+1)T$, with derivative at most $C/T$ in modulus. Put
\[
 m_j=\|\theta_j w^\#\|_{L^2(dr)},\qquad
           P_j=\frac1\pi\int e^{ir}\theta_j(r) w^\#(r\omega)\,dr .
\]
Write $m_j^{(1)},m_j^{(2)}$ for the two separate nonnegative norms, supported on disjoint sets. On $D_m$ these functions and $P_j$ have $H^1_Q$ norm at most $C M_+$, by (S11), the norm inequality and length at most four. Moreover
\[
 \left\|\ |P_j|-\frac{m_j}{\sqrt{2\pi}}\right\|_2
          +\|P_j-\theta_j(b_*)P_{j+2}\|_2\le C R^{-1/2} M_+.        \tag{S13}
\]
To see this, on an interval of length $h\ge\pi/2$ project onto its first sine $A\sin(\pi(r-a_*)/h)$, $a_*=\min(a,b)$. The orthogonal part has $H^1(dr)$ norm $\le C e$ by the second radial eigenvalue and $h\le4$. Also $(W-h)\|w^\#\|_{L^2(dr)}^2\le C e^2$. The modulus of the integral of the first sine against $e^{ir}/\pi$ is its radial norm divided by $\sqrt{2\pi}$ when $h=\pi$ and the ratio varies Lipschitzly on $[\pi/2,4]$. Thus the error is $O(e+R^{-1}\|w^\#\|_2)$ on the ray. Shorter intervals have radial norm bounded by $C e$. Freezing $\theta_j$ at $b_*$ costs $O(T^{-1}\|w^\#\|_2)$ and $\theta_{j+2}=1$ throughout a contributing interval. These facts and (S12) give (S13).

We will use a local supremum bound as well:
\[
                     \|m_j\|_{L^\infty(D_m)}\le C M_+.             \tag{S14}
\]
In fact for a smooth angular test, radial integration of the equation for $U=r w^\#$, multiplied by $\theta_j^2\bar U$, gives in distributions
\[
 -\tfrac12\Delta_Q m_j^2
 \le \frac R{S^2}\int (R^{-1}\theta_j^2+|\theta_j'|^2)
                                             r^2 |w^\#|^2\,dr
 \le C m_{j+2}^2 .
\]
Here $\Delta_Q=(R/S^2)\Delta_\omega$. The angular integration by parts produces the Laplacian of $m_j^2$ and a discarded nonnegative angular gradient term. The radial square is bounded below by $\lambda_0$ as before. There are no face terms by the Dirichlet condition. The right side has $L^2_Q$ norm at most $C M_+^2$ on a slightly larger disk, by (S11) and the planar $H^1$ to $L^4$ bound. Use conformal coordinates on a fixed disk of the scaled sphere, with uniformly bounded conformal factor and inverse. In these coordinates solve the inequality locally by subtracting the convolution of the right-hand bound, cut to a larger disk, with the fundamental solution of $-\Delta$. The potential is bounded by $C M_+^2$ since the logarithm is locally square integrable. The remaining subharmonic function has the local upper bound by its positive-part mean, proving (S14).

### 3.2. The averaged kernel at radial frequency one

Use $A_j=A_j^1$. We prove that for every complex angular $H^1_Q$ test $g$ supported on $D_m$ and vanishing where $b_*< S-(j+1)T$,
\[
 \left|\int g(A_j+P_{j+2})\,dQ\right|
      \le C\|g\|_{H^1_Q}
          \left(\Xi M_++O(R^{-\infty})\right),\qquad
   \Xi=R^{-1/4}+T/S+(\log R)^2\sqrt{T/R}.                           \tag{S15}
\]
The zero set condition on $g$ will be imposed by a chamber factor. No derivative of an angular occupancy indicator occurs.

Here are details of the kernel comparison. With $r'$ in the fixed enlarged range $|r'-S|\le C_3 T$, define
\[
       \mathcal K g(r',\omega')=
             r'^2\int K_j^1(\omega,r'\omega')g(\omega)\,d\omega .
\]
For the constant function, polar integration in $|r\omega-r'\omega'|$ gives
\[
 \mathcal K 1 =
     \int \eta_j(r)e^{ir}\,\frac{r'}{2ir}
                       (e^{i(r+r')}-e^{i|r-r'|})\,dr
   = \frac i2 e^{ir'}\int_{r<r'}\eta_j(r)\,dr + O(T/S+1/T).
                                                                    \tag{S16}
\]
For the error use $r'/r=1+O(T/S)$, and integrate the phase $2r$ by parts on each relevant interval, including the endpoint at $r=r'$.

Write $u=S|\omega-\omega'|$ temporarily. There is a nonnegative radial kernel $k_T(u)$ supported on $u\le 2\sqrt T\,R^\xi$ with $0<\xi<\delta/1000$ fixed, such that
\[
 |K_j^1|\le k_T(u)+O(R^{-\infty}),\qquad
  \int_0^\infty (1+u/\sqrt T)\, k_T(u)\,u\,du\le C(\log R)^2.      \tag{S17}
\]
Indeed for $u\le\sqrt T$ bound absolutely by
$C T^{-1}(1+\log_+(T/u))$ using $d^2=(r-r')^2+(rr'/S^2)u^2$. For $\sqrt T\le u\le C_4 T$ we have $d\ge c u$ and the first phase derivative is at least $c u^2/d^2$. Use the dyadic differentiation in §2.1, now with $l\asymp u$, to bound the kernel by $C_m T^{-1}(1+\log T)(T/u^2)^m$ for any fixed $m$. For $u>C_4 T$, $C_4$ sufficiently large relative to the radial windows, the first derivative is bounded below by a constant, since $r-r'\cos(\angle(\omega,\omega'))\ge r-r'$. This gives rapid decay by integration by parts. Use $m=3$ inside the indicated kernel radius and arbitrary $m$ beyond it. These estimates prove (S17). The same proof for a fixed larger $C_3$ only changes constants.

In particular the error of replacing $\mathcal K g$ by $g(\omega')\mathcal K1$ is dominated by the nonnegative angular function
\[
 B_g(\omega')= C S^2\int k_T(S|\omega-\omega'|)
                      |g(\omega)-g(\omega')|\,d\omega
\]
up to a rapid multiple of $\|g\|_2+|g(\omega')|$. The function $B_g$ is supported in a fixed enlarged disk since $\sqrt T\,R^\xi=o(\sqrt R)$. Its bounds in $dQ$ are
\[
   \|B_g\|_2\le C(\log R)^2\sqrt{T/R}\|\nabla_Q g\|_2,\qquad
        \|\nabla_Q B_g\|_2\le C(\log R)^2\|\nabla_Q g\|_2.           \tag{S18}
\]
For the first integrate the angular derivative along the short spherical arc, averaging over directions of the arc, and use (S17). Every intermediate point at a fixed fraction of the arc is uniformly distributed under uniform starting point and orientation, so Minkowski gives the $L^2$ estimate. For the second apply a common rotation to both variables of the integral and take difference quotients. The kernel is unchanged, and the difference of the moduli is bounded by the two differences of the values of $g$. Use the mass bound (S17) and the three infinitesimal rotation fields, whose squared derivatives sum to the squared spherical gradient. Rescale both sides by $\sqrt R/S$ for $\nabla_Q$. This proves (S18) by approximation as well.

Apply (S5) with the angular testing just described. For $r'$ outside $|r'-S|\le C_3 T$ the contribution is rapid by §2.1 for sufficiently large $C_3$. Incorporate a radial cutoff, one on this range and supported in a fixed enlargement. In the integral in $dQ$, the factor for $\mathcal K g$ is $-S^2/(R r'^2)$. Use (S16)–(S18) and (S4), with the nonnegative test $B_g$ times the radial cutoff for the angular error. The mass term costs at most $C\|B_g\|_2 M_+$ after division by $R$, since $dx/R=(r'/S)^2dr'\,dQ$ and the room length is bounded. The gradient terms cost at most
\[
               C M_+\big(T^{-1}\|B_g\|_2+
                                   R^{-1/2}\|\nabla_Q B_g\|_2\big)
\]
by (S11). For errors multiplying $g$ use (S4) with $|g|$ times the same cutoff. Rapid angularly global errors may use (S3). The conormal measure at fixed geometry has an absolutely continuous angular projection on each smooth graph, so angular almost everywhere identities suffice; equivalently first use smooth tests, then approximate at fixed geometry. Since $b_*\ge S-(j+1)T$ wherever $g$ is nonzero, the integral of $\eta_j$ through $r'=b_*$ equals one there. Consequently
\[
             \int g A_j\,dQ
       =-\frac{i}{2R}\int e^{ir'}g(\omega')\,d\beta
                      + O(\Xi M_++R^{-\infty})\|g\|_{H^1_Q}.         \tag{S19}
\]
Only contributions with $|r'-S|\le C T$ occur in the leading pairing by the support of $g$ and (S7).

### 3.3. Signed extraction of the upper trace

For the same tests as in (S15), we claim
\[
     \frac1R\int e^{ir}g\,d\beta =
          -2i\int gP_{j+2}\,dQ+
            O(R^{-1/4}+T/S)\|g\|_{H^1_Q} M_+ .                    \tag{S20}
\]
A cutoff following a moving wall could have large angular derivative. Instead use a bounded selector constructed from the room field, including weights to handle a test which is only in $H^1$.

Normalize $\|g\|_{H^1_Q}=1$. The case $M_+=0$ follows at once by (S4) on the relevant region. Otherwise take a smooth radial cutoff $\chi$ equal to one on every whole contributing interval, with support in a fixed enlargement of the radial window and derivative $O(1/T)$. This is possible by (S7) and the support condition on $g$. Define
\[
 H=\chi w^\#/M_+,\quad a_H=\|H\|_{L^2(dr)},\quad
 B=1+|g|,\quad \tau=R^{-1/4},\quad \gamma=\frac{\pi}{2\sqrt{2 W}},
\]
\[
 f(r,\omega)=
 \frac{\gamma\int_0^r |H(t,\omega)|\,dt}{\tau B+a_H},\qquad
      \ell=1-\frac{\gamma\int_0^\infty |H(t,\omega)|\,dt}{\tau B+a_H}.
\]
The lower radial endpoint value of $f$ is zero and the upper one is $1-\ell$. On a seam the interval is empty and no face integral is needed. We have
\[
 |f|+|\ell|+\|f_r\|_{L^2(dr)}\le C,\qquad
 |g|(|\nabla_Q f|+|\nabla_Q\ell|)
 \le C\left(\tau^{-1}\|\nabla_Q H\|_{L^2(dr)}
                                           +|\nabla_Q g|\right).   \tag{S21}
\]
These estimates follow by differentiation of the quotients, the length bound and $|g|\le B$. For the differentiations use zero extensions, whose first weak derivatives vanish almost everywhere outside the occupied interval on almost every ray. In particular $gf$ and $|g||\ell|$ are admissible after radial cutoff. The inequalities can first be used with bounded truncations of $g$ in the products and then by the indicated $L^2$ bounds. Their traces are the stated ray values, by absolute continuity on almost every radial line and the graph form of the walls at fixed geometry.

Where $g\ne0$, write $e_H=e/M_+$ for the deficit of the normalized whole interval. There
\[
                  |\ell| a_H\le C(\tau B+e_H).
\]
In fact $\gamma\int |H|=a_H$ for a pure first sine of length $W$. For $h\ge\pi/2$ the error is bounded by $C(e_H+(W-h)a_H)\le C'e_H$, by the projection in (S13). For the other intervals $a_H\le C e_H$. Thus (S4), tested with $\chi |g||\ell|$, gives
\[
  \frac1R\int |g||\ell|\,d|\beta|
    \le C M_+\left(\tau+R^{-1/2}+T^{-1}+R^{-1/2}\tau^{-1}\right).
                                                                    \tag{S22}
\]
Indeed the mass term uses $\int |g|B\,dQ\le C$ on the disk and (S12); the gradient terms use (S11) and (S21), with angular derivatives in physical space costing $O(R^{-1/2})$.

Pair $-(\Delta+1)w^\#$ with $R^{-1}\chi g e^{ir}f$. The lower face term vanishes. By (S22) the left side of (S20) differs from this pairing by $O(R^{-1/4} M_+)$. The angular gradient term costs at most $C R^{-1}\tau^{-1} M_+$ by (S11), (S21) and the interval length. Here $\nabla_Q g=0$ almost everywhere on $\{g=0\}$. On every contributing interval $\chi=1$. The radial term is
\[
 \int g\int_{\rm ray}
       (r/S)^2 \big[w^\#_r(e^{ir}f)_r-w^\#e^{ir}f\big]\,dr\,dQ .
\]
Replacing $(r/S)^2$ by one costs $O((T/S)M_+)$. On a long interval replace $w^\#$ by the first sine $A\sin(\pi(r-a_*)/h)$, keeping $f$ fixed. The error on the ray before multiplication by $g$ is $O(e)$ by (S21). Integration by parts gives
\[
     -\frac\pi h A e^{ib_*}(1-\ell)
          +O\big(|\pi^2/h^2-1|\,|A|\big).
\]
The error is $O(e+R^{-1}\|w^\#\|_{L^2(dr)})$. Dropping $\ell$ costs at most $C(\tau B M_++e)$ there. At $h=\pi$ the identity
\[
  -e^{i(a_*+\pi)}=-\frac{2i}{\pi}
                              \int_0^\pi e^{i(a_*+s)}\sin s\,ds
\]
fixes both the normalization and the sign. By Lipschitz dependence on $h\in[\pi/2,4]$ and the same error bounds, the result on the ray is $-2iP_{j+2}$ up to the indicated errors. The cutoff $\theta_{j+2}$ is one throughout that interval. On short intervals both the radial pairing and $P_{j+2}$ are $O(e)$. Integrating against $g$ and applying (S12) proves (S20). Together (S19) and (S20) give (S15).

## 4. The transfer recurrence

Whenever $m_j>0$ the support of the averaging interval lies strictly inside $O$. Thus (S5) gives the exact value
\[
      A_j(\omega)=-\int \eta_j(r)e^{i(1+\omega_3)r}\,dr .           \tag{S23}
\]
This identity is used only where a chamber factor is present. On (S8) the right side is rapidly small by smooth averaging, since
$T(1+\omega_3)=T u(\omega)^2/2\ge c R^{\delta/100}$. On (S9) it equals
\[
            -e^{i\Phi}+O(R^{-23\delta/100}),\qquad
     \Phi=S(1+\omega_3),\qquad |\nabla_Q\Phi|\le C R^{\delta/100},        \tag{S24}
\]
since $Tu^2\le C R^{-23\delta/100}$ and $\sqrt R\,u\le C R^{\delta/100}$.

Take $g=\zeta^2\overline{P_j}$ in (S15), where $\zeta$ is a fixed smooth angular cutoff equal to one on $D_m$, supported in a slightly larger disk, with uniformly bounded first derivatives in the scaled metric. Its $H^1_Q$ norm after multiplication by $\overline{P_j}$ is at most $C M_+$. By (S13), $0\le\theta_j\le1$ and Cauchy–Schwarz,
\[
 \operatorname{Re}\int \zeta^2\overline{P_j}P_{j+2}\,dQ
                 \ge \|\zeta P_j\|_2^2-C R^{-1/2}M_+^2 .
\]
The norm $\|\zeta P_j\|_2$ controls $M_{m,j}$ up to a fixed factor and a $C R^{-1/2} M_+$ error. In the first case $\Xi\le C R^{-\delta/250}$; in the second $\Xi\le C R^{-\delta/9}$. In the second case bound the incident term by $C_m\|\zeta P_j\|_2$ and absorb half the square. We obtain
\[
 M_{m,j}^2\le
 \begin{cases}
 C R^{-\delta/250} M_+^2+ O(R^{-\infty}), &\text{on (S8)},\\
 C_{m,j}+C R^{-\delta/9} M_+^2,          &\text{on (S9)}.
 \end{cases}                                                       \tag{S25}
\]
The rapid errors allow arbitrary polynomial factors by (S3). Iterate over successively larger fixed disks and fixed radial margins. For any target power only finitely many iterations are required, since the last norm has at most fixed polynomial growth by (S3) and $r\asymp S$. The center stays fixed and all enlarged regions are of the admitted form, possibly with larger constants in (S8) or (S9). Constants can depend on the finitely many choices, without changing the powers. Therefore all $M_{m,j}$ are rapidly small uniformly on (S8). On (S9) they are uniformly bounded for every fixed $m,j$, hence $m_j$ and $P_j$ are locally uniformly bounded by (S14) and the length bound.

## 5. The two labels on the polar disk

We now work in (S9). A disk about $-e_3$ containing this region and all its required fixed enlargements has scaled radius at most
\[
                  D=C(1+S R^{-p_*}/\sqrt R)
                    \le C' R^{1/2-99\delta/100}=o(T).
\]
Use conformal planar coordinates centered at the pole, normalized in the scaled metric. On a fixed multiple of this disk the metric and its inverse are uniformly bounded, since the unscaled angular radius tends to zero. The half-turn is negation in the plane. A fixed planar square lies in a disk of bounded scaled radius. Every local estimate above is uniform on each such square, with constants allowed to depend on its fixed side length.

For $0<\sigma<1$ and any fixed-size square $E$ in this enlarged region,
\[
 \int_{E\cap\{m_j>\sigma\}}
               |P_{j+2}-e^{i\Phi}|^2\,dQ
                       \le C R^{-\delta/12}\sigma^{-1}.             \tag{S26}
\]
Indeed take a smooth nonnegative cutoff $\zeta$ equal to one on $E$, supported on a slightly larger fixed disk, with uniformly bounded first derivatives, and use
\[
       g=\zeta\min(1,m_j/\sigma)\overline{(P_{j+2}-e^{i\Phi})}
\]
in (S15). Its $H^1_Q$ norm is at most $C R^{\delta/100}\sigma^{-1}$ by (S11), (S14), (S24) and the uniform local bounds just proved. On its nonzero set (S24) applies. The additional $O(R^{-23\delta/100})$ error is harmless, proving (S26).

Set $c_*=\sqrt{2\pi}$. By (S13) with index $j+2$ and (S26), for every fixed $\sigma>0$,
\[
      \left|E\cap\{m_j>\sigma,\quad m_{j+2}\le c_*/2\}\right|_Q
                                   =o(1) .                          \tag{S27}
\]
Indeed on this set either the modulus error in (S13) or $|P_{j+2}-e^{i\Phi}|$ is at least $1/4$. The estimate is uniform in the center of the square.

Work first with the first label $n=m_j^{(1)}$, $m=m_{j+2}^{(1)}$, so $0\le n\le m$. On $m>0$ define $s=n^2/m^2$. There is an important estimate without differentiating the position of either wall:
\[
    |\nabla_Q s|\le \frac{C}{T m}
       \|\nabla_Q w\|_{L^2(r\ge S-(j+3)T)}
                            \quad\hbox{a.e. on }\{m>c_*/4\}.        \tag{S28}
\]
At points with $n=0$ the weak derivative vanishes almost everywhere there. At other points the full occupied interval has $\theta_{j+2}=1$. The derivative of the ratio equals
\[
   \frac{2}{m^2}\operatorname{Re}\int
          (\theta_j^2-n^2/m^2)\bar w\,\nabla_Q w\,dr .
\]
Indeed $\bar w=0$ outside the interval, so the factor $\theta_{j+2}^2$ in the derivative of the denominator is one wherever it matters. The parenthesis on the interval is bounded by the oscillation of $\theta_j^2$ there, at most $C/T$ since the length is bounded. This proves (S28). In taking weak derivatives or line restrictions one can use $s$ with the denominator $m^2$ replaced by $\max(m,c_*/8)^2$.

We show that every local $M_{m,j}$ tends uniformly to zero. Suppose otherwise for some fixed radius and index. By the uniform supremum estimates and a finite cover, some square of side four in the above coordinates carries one label with $n$ bounded below on a set of planar measure bounded below by a positive constant along a subsequence. Use this label in (S28), renaming the labels if necessary. By disjointness, $m=m_{j+2}$ and $n=m_j$ wherever $n>0$. Thus by (S27) and the uniform bound on $m$, there are constants $s_0>0$ and $b_0>0$ such that
\[
           |\{m\ge c_*/2,\ s\ge s_0\}\cap E|\ge b_0              \tag{S29}
\]
on that square, using planar area. Take $b_0\le1$.

Here is a uniform propagation rule for adjacent squares. Allow a current threshold $v$ with $s_0/2\le v\le s_0$. Assume the square satisfies (S29) with $v$ in place of $s_0$. We claim that outside a set of area at most one in this square,
\[
                  m\ge c_*/2,\qquad s\ge v-C_0/T ,
\]
with $C_0$ independent of the square and $v$. In particular a square whose center differs by at most one in each coordinate satisfies (S29) with the new threshold, since their overlap has area at least nine.

To prove the rule, fix $\sigma>0$ so small that $m\ge c_*/4$ and $s\ge s_0/4$ imply $n>\sigma$. Consider the exceptional set
\[
                  E_{\rm bad}=\{n>\sigma,\ m\le c_*/2\}\cap E .
\]
Its area is uniformly $o(1)$ by (S27) and disjointness. Use horizontal and vertical lines in the square. In each orientation discard a set of line parameters of length at most $\eta$ where $\eta>0$ is a fixed sufficiently small number depending on $b_0$. On all remaining lines, writing $\partial_l$ for the line derivative, we can require
\[
 \int|\partial_l m|^2\le C_\eta,\qquad
 \int_{\{m>c_*/4\}}|\partial_l s|\le C_\eta/T,\qquad
                    |E_{\rm bad}\cap l|=o(1).
\]
The first two follow from (S11), (S28), Fubini and Markov's inequality, the last by discarding line sections larger than the square root of the exceptional area. The functions have absolutely continuous line restrictions on the retained lines. At fixed smooth geometry $m,n$ are continuous by the zero trace and the radial integral, so their line values agree at crossings. Alternatively one can select almost every line with the usual Sobolev representatives and use almost every crossing.

Select a retained horizontal line with a starting point as in (S29) at threshold $v$, possible since $4\eta<b_0$. Along this line $m$ cannot descend to $c_*/4$ in either direction. Before such a descent, $s\ge v-C_\eta/T\ge s_0/4$. Between the last value $c_*/2$ and the first $c_*/4$ the line would traverse $E_{\rm bad}$ on an interval of length at least $(c_*/4)^2/C_\eta$ by Cauchy–Schwarz, a contradiction. Thus $s\ge v-C_\eta/T$ along the whole line, and $m\ge c_*/2$ there except on a length $o(1)$. Start from this line along every retained vertical line except those with intersection in the omitted length. The same argument applies with a second loss $C_\eta/T$. On their union $s\ge v-2C_\eta/T$ throughout, and $m\ge c_*/2$ except on $E_{\rm bad}$. This union misses area at most $4\eta+o(1)$. Take $\eta$ small enough, then $R$ large. This proves the rule with $C_0=2C_\eta$.

Connect the initial square by a chain of $O(1+D)$ such squares to the square of side four centered at the pole, keeping all centers in the enlarged disk. The total threshold loss is $O((1+D)/T)=o(1)$. Neither an area error nor a radial index change accumulates, since the rule renews the same lower area bound at each step and always uses the same $j$. The terminal square therefore has $n>0$ except on area at most one. Yet the nonzero set of this label is disjoint from its half-turn translate, and negation preserves this square of area sixteen. This contradiction proves $M_{m,j}=o(1)$ uniformly on (S9) for each fixed radius and index. By (S14) and the length bound this also gives $m_{j+2}, |P_{j+2}|=o(1)$ locally in the supremum norm.

To upgrade to rapid decay, test (S15) with
\[
                       g=\zeta m_j e^{-i\Phi},
\]
where $\zeta$ is nonnegative and equals one on the local disk. The $H^1_Q$ norm is at most $C R^{\delta/100} M_+$. By (S24) and the supremum bound just proved, the negative real part of the left pairing is at least $\tfrac12\int\zeta m_j\,dQ$ for large $R$. Therefore
\[
            M_{m,j}^2\le C R^{-\delta/12} M_+^2+O(R^{-\infty}),
\]
using $m_j^2\le C m_j$ and the definition of the radial cutoff. Iteration as for (S25) proves uniform rapid decay on (S9) too.

## 6. Return to the supporting ray

Use $j=1,\lambda=-\omega_{0,3}$ at the maximizing direction. The measured value is exactly
\[
                   A_1^{-\omega_{0,3}}(\omega_0)=-1,              \tag{S30}
\]
since $r<S=b_*(\omega_0)$ on the entire averaging interval. In (S5), §2.1 allows us to keep only
\[
 |x'-S\omega_0|\le C T,\qquad
 |x'-(x'\cdot\omega_0)\omega_0|\le C(Tu_0+\sqrt R)
\]
at a rapid error. This set and its fixed physical enlargements have $r'=S+O(T)$ and $S|\omega'-\omega_0|\le C'(Tu_0+\sqrt R)$. In the oblique case this is included in (S8), and in the axial case $Tu_0\le R^{1/2-6\delta/25}$ and this is included in (S9). The local norms proved rapidly small cover this set by at most polynomially many fixed angular disks, with a fixed sufficiently large radial margin. Hence the physical $L^2(dx)$ norm of $w^\#$ on the set with margins is rapidly small too.

For clarity, the singular free-space kernel in (S5) costs no uniform curvature or slope assumption on either graph. A smooth nonnegative cutoff equal to one on the kept region and supported in a fixed physical enlargement, with first two derivatives uniformly bounded, gives a rapid bound for the pressure variation there by (S4). Such cutoffs follow by mollifying a slightly enlarged indicator. This handles distances at least one. For $x=r\omega_0$ on the averaging interval, test with a nonnegative smooth radial cutoff about $x$, one through distance one and zero from distance two, times
$(|x-x'|^2+\iota^2)^{-1/2}$. The balls used are in the same enlarged region, increasing the constants in its definition if necessary. In the first inequality of (S4) one can use the **positive part** of $(\Delta+1)\psi$ in place of the absolute value, directly by the nonnegative real-component Kato inequalities before estimating the integrals. The regularized Newton kernel has nonpositive Laplacian. Thus after letting $\iota\downarrow0$,
\[
 \int_{|x-x'|\le1} |x-x'|^{-1}\,d|\beta|(x')
 \le C\int_{|x-x'|\le2}|w^\#(x')|(1+|x-x'|^{-1})\,dx'
                                                  =O(R^{-\infty}).
\]
The final estimate uses the square integrability of the three-dimensional Newton kernel on fixed balls. It is uniform for the sampled $x$. The retained-source part of (S5) is therefore rapidly small in the average as well. This contradicts (S30), proving (S1).

To obtain (S2), in the small-$\epsilon$ range use $R=1/\epsilon$ in (S1) and $W-\pi\ge c\epsilon$. In the complementary range $W-\pi$ has a fixed positive lower bound while $L\ge W>\pi$. Combine with (P1) by using a smaller constant. The result is in the original physical units as indicated. No conclusion is drawn here for unboundedly larger aspect ratios or for the full half-turn question.
