# Logarithmic detection in shrinking seam windows and a paid path on one geometry

## HY1. Result

Keep the complete actual experiment with $C=i\,\mathrm{Id}$, fixed $O,\Sigma,g$ and moving $I$, in the graph class of [flow-log-descent.md](flow-log-descent.md) and [flow-window.md](flow-window.md). Impose the fixed regular phase rectangle with strict (HL.1) in the open buried face, and the circular edge hypotheses of HA1. In particular $H=O(u^3)$, $G$ never vanishes and each critical point of its local direction angle is nondegenerate. These are tests on different patches. The geometric assumptions admit the individual U type of anchors described in HS8 and HA1. We make no quantitative smallness assertion for any one such anchor.

At $\tau=\sqrt\Phi>0$ put
$$
         l=\lceil1+|\log\tau|\rceil,\qquad
         m=\|t/\tau\|_{H^{-1}(\Sigma)^2},\qquad H^{-1}=(H^1_0)^* .
$$
Let $r_0>0$ be a fixed sufficiently small dyadic scale in the rim chart. Choose a positive lower scale $r_-(\tau)$ tending to zero with
$$
                      \log(1/r_-(\tau))=o(l).
$$
One example is $\exp(-\sqrt l)$. Use all dyadic $r$ in $[r_-(\tau),r_0]$ and all angular centers of (HA.1). Let
$$
        T_{rj}(x,s)=\frac{r}{\tau}t(rx,(\vartheta_j+rs)/b),
       \qquad \mathcal W^2=\sum_{r,j}\|T_{rj}\|_{H^{-1}(D)^2}^2,
             \qquad D=(1,2)\times(-2,2).                          \tag{HY.1}
$$
Use all real and imaginary components. This extends the window test to a fixed outer radius. Its bounded-overlap estimate holds unchanged.

**Logarithmic window theorem.** There is $B_*<\infty$ such that from a sufficiently small positive starting loss with fixed geometric and finite regularity margins one can take actual smooth buried graph steps on this one experiment as long as
$$
                            m+\mathcal W\ \ge\ B_*/l .             \tag{HY.2}
$$
The updates can be chosen with costs summable in every fixed $C^k$ norm up to a finite or infinite stop, without requiring any advance bounds on higher derivatives of later states. A finite-order initial safety margin suffices. A finite zero or an infinite trajectory gives an actual legal mirror match with the original pure plane. At any positive stop the strict reverse of (HY.2) holds. Entry with a specific physical anchor and absence of positive stops are not established.

In particular a total $H^{-1}$ reading much smaller than $1/l$ does not by itself lead to a stop. A trace of scale $r$ can contribute in (HY.1) even if $r$ is far smaller than $1/l$. Multiple angular and radial windows, both phases, including fully transverse pressures, are allowed. Compared with HA1 the scaled visibility threshold can now tend to zero at rate $1/l$. The price is simultaneous use of the strict physical phase rectangle on a fixed buried patch.

## HY2. A local frequency estimate with a touching interior domain

We prove a uniform transfer in the scaled boxes of HA3. Use the physical coordinates of HA1 scaled isotropically by $1/r$ about the corresponding seam point, with any rigid frame from the chart at that point. The scaled box means the image of
$$
        \mathcal B'=\{0<x,z<4,\ |s|<4,\ (x^2+z^2)^{1/2}>1/4\}
$$
under this chart with $X=rx,\ Z=rz,\ \vartheta=\vartheta_j+rs$. In these coordinates the scaled field equation has the ordinary Euclidean Laplacian. The chart maps have bounded finite derivatives and inverse derivatives, uniformly nonsingular and close to rigid maps for small $r_0$. The bottom $z=0$ is on $\Sigma$ and the side $x=0$ on $I$. Surface and volume norms in the box and the Euclidean image are equivalent. The same applies to dual norms on $D$ by multiplication by the chart density and its inverse.

Let $W$ be a smooth real vector field solving the componentwise equation
$$
               (\Delta+r^2)W=0,\qquad W|_{x=0}=0
$$
in this image with smooth local boundary values away from the rim, with
$$
      \|W\|_{H^1}^2+\|\partial_\nu W\|_{L^2(\text{bottom})}^2\le M^2 .
$$
All derivatives and normals in this estimate are in scaled Euclidean coordinates. Write
$$
    d=\|(\partial_\nu W,r\gamma W)\|_{H^{-1}(D)},\qquad
    \sigma=\sup_{\{x=0,\,1<z<2,\,|s|<1\}}|\partial_\nu W| .
$$
If $d>0$, then with constants independent of $r,j$ and the state,
$$
                       \sigma\ge c M \exp(-C M/d).                 \tag{HY.3}
$$
Here $M$ can be any stated upper bound. It is enough by scaling to prove this for $M=1$.

Choose a smooth interior test domain $D_0$ touching the bottom on an open neighborhood of $\bar D$, disjoint from all other boundaries of the box. In chart coordinates take, for instance,
$$
                 (z-1)^2+\xi(x)+\eta(s)<1
$$
with smooth nonnegative functions vanishing on $[3/4,9/4]$ and $[-5/2,5/2]$, respectively, strictly rising outwards off those intervals up to values exceeding $1$ before $x=1/2,3$ and $s=\pm 7/2$. Such functions follow by integration of positive flat cutoffs. Its boundary is smooth by the gradient test, and only the indicated flat portion touches the bottom. Use the image under the scaled chart. The inward normal flow of its closed smooth boundary is nonsingular on a uniform short interval, by the uniform chart bounds and closeness to the fixed coordinate domain.

We claim
$$
                  \int_{\partial D_0}|\nabla W|^2\le C .           \tag{HY.4}
$$
On the true bottom near the contact set the same estimate holds by the Rellich identity with vector field equal to a nonnegative cutoff times its outward unit normal. The boundary integral involves the difference of squared tangential and normal gradients, and the errors are bounded by the energy using the equation. The normal gradient on the bottom is bounded in $L^2$ by hypothesis. Away from the contact set the estimate follows by interior regularity. To pass through the transition start with $f=|\nabla W|^2$, so $-\Delta f\le 2r^2 f$ by differentiating the true Euclidean equation. Locally in the bottom chart the test surface has equation $z=\gamma(x,s)$ with $\gamma\ge0$ smooth and bounded derivatives. In physical scaled coordinates take the test
$$
               \Psi=\chi\min\{z,\gamma(x,s)+\epsilon\}
$$
with smooth nonnegative cutoff supported away from the other faces and equal to one in the smaller transition patch, $\epsilon>0$. The distribution $-\Delta\Psi$ has a positive surface part $\chi|\nabla(z-\gamma)|\,dS$ on $z=\gamma+\epsilon$, bounded below there on the patch, and a uniformly bounded regular part. This follows by taking the two normal derivatives of the continuous minimum across its interface. The bottom value of $\Psi$ is zero and its normal derivative is uniformly bounded. Hence
$$
      \int f(-\Delta\Psi)
          =\int\Psi(-\Delta f)-\int_{\text{bottom}} f\partial_\nu\Psi
          \le C .
$$
For these smooth local fields one can apply Green's identity on the two pieces directly. Letting $\epsilon$ tend to zero and using a finite cover proves (HY.4). This step avoids assuming a uniform pointwise derivative at the true bottom.

Let $D_s$ denote the remaining test domain after an inward motion by normal distance $s$, using $s$ here as flow parameter. Set
$$
       H(s)=\int_{\partial D_s}|W|^2+\int_{D_s}|W|^2,\qquad
       E(s)=\int_{D_s}(|\nabla W|^2+|W|^2).
$$
At zero,
$$
              H(0)\ge c d^2,\qquad E(0)\le C\sqrt{H(0)}.          \tag{HY.5}
$$
Indeed the second follows by Green's identity and (HY.4). The first follows as in HTF2 of [flow-log-transfer.md](flow-log-transfer.md) on the smooth test domain. For a compactly supported test on $D$ extend it by zero on $\partial D_0$ and solve the shifted Dirichlet problem $(-\Delta+1)\Psi=0$ in $D_0$ with that trace. Its $L^2$ normal derivative and energy norm are bounded by the boundary $H^1$ norm by a trace lift and the Rellich identity with a normal field. Green's identity thus bounds the pairing of $\partial_\nu W$ with the test by $C\sqrt{H(0)}$ times that norm, using also the volume integral $(1+r^2)\int W\Psi$. The trace term in $d$ has the simpler $L^2$ bound. Density gives (HY.5).

For a fixed small $s_*>0$ the frequency estimate of HTF3 now gives
$$
                         H(s_*)\ge c d^2 e^{-C/d}.                \tag{HY.6}
$$
For clarity, $H>0$ by interior uniqueness if $d>0$. Normal flow has speed one and uniformly bounded differentiated densities. By Green's identity and the Rellich identity on $D_s$ with a uniformly bounded $C^1$ vector field equal to the outward normal,
$$
 \begin{split}
    H'&=-2E+O(H),\\
    E'&\le -2\int_{\partial D_s}|\partial_\nu W|^2+C E
        \le -2 E^2/H+C' E .
 \end{split}
$$
The last estimate uses
$\int_{\partial D_s} W\cdot\partial_\nu W=E-(1+r^2)\int_{D_s}|W|^2$
and the volume term in $H$. Thus $(E/H)'\le C''E/H$ and (HY.5) gives (HY.6). In particular no spectral exclusion on any of these domains has been used.

The closure of $D_{s_*}$ has uniform clearance from every face of the box. For $\sigma\le1$ it has $H(s_*)\le C\sigma^\beta$ with fixed $\beta>0$ by the interior part of HTF4. Explicitly, extend $W$ by zero across an interior subpatch of the measured side. In a small fixed-radius ball there the surface source has $H^{-1}$ norm at most $C\sigma$. Solve away the source with zero ball boundary by the small-ball Poincaré inequality. The remaining homogeneous solution is bounded in $H^1$ and of size $O(\sigma)$ in a smaller exterior ball. The harmonic lift $e^{r t}W$ in one extra coordinate for a homogeneous solution gives fixed-radius three-ball propagation, first through this ball for the corrected solution and then through the interior of the connected box for $W$. A finite uniform chain suffices since the test region has fixed clearance and the charts are uniformly close to the rigid ones. Caccioppoli on a slightly larger compact set and the trace theorem yield the bound on $H(s_*)$. Combining with (HY.6) and using $d\le C$ proves (HY.3), including $\sigma>1$ by decreasing the constant.

## HY3. The constant transverse pressure and the terminal strip

Use $Y=\Im v/\tau$, $P=\partial_\nu\Re v|_I$, $Q_0=\partial_\nu Y|_I$ and the positive quarter turn $J$ of HA1 and HA5. Choose the phase rectangles of HL2 on the fixed interior patch. For a small fixed $\eta_0>0$ as allowed by HL4–HL5, if
$$
            s_0=\min_{c\in\mathbb R}
                           \|Q_0-cJP\|_{C^0(K_0)}\ge\tau^{\eta_0},
                                                                     \tag{HY.7}
$$
use the step of HL2–HL5. Their proof from (HL.4) onwards uses just this inequality. In particular the validity and summability follow for these steps even interspersed with other monotone steps whose regularity costs are controlled. The strict phase rectangle stays in the prescribed neighborhood.

Otherwise take a minimizing $c$ in (HY.7) and set
$$
                     W=Y-cJ\Re v,\qquad Q_c=Q_0-cJP .
$$
Here $c$ is uniformly bounded by the regular rectangle assumptions and the uniform local estimates. It obeys two stronger estimates for fixed $C<\infty$, $\alpha>0$,
$$
             |c|+m\le C/l,\qquad
        \sup_{R_0/2\le y\le2R_0}|Q_c|\le \tau^\alpha .            \tag{HY.8}
$$
Choose the small fixed $R_0$ as in HA4–HA5. Indeed on a fixed transported patch inside $K_0$ the conormal of $W$ is at most $\tau^{\eta_0}$. In HTF2, $\sqrt{h_0}=(\|\gamma W\|_2^2+\|W\|_{L^2(Q)}^2)^{1/2}$ controls both $|c|$ and $m$ by the real transpose symmetry of the actual two-phase responses. Retain $\sqrt{h_0}$ in place of $m$ in the starting frequency of HTF3. Equations (HTF.5)–(HTF.6) give
$$
                c_1 h_0 \exp(-C_1/\sqrt{h_0})
                                      \le C_2\tau^{\eta_0\gamma}.
$$
Since $h_0$ is bounded, taking logarithms gives $\sqrt{h_0}\le C/l$ for small $\tau$. This proves the first estimate. The terminal strip is separated from the interface by a fixed positive distance. The continuation proof of HTF4, using odd reflection in the smooth zero wall and fixed interior chains, gives a positive power bound in volume there. Local homogeneous Dirichlet estimates on a slightly larger strip give the second estimate after reducing the power. All constants here can depend on the fixed placements of the two patches.

## HY4. Selecting a true window and a contrast

Assume (HY.2) and failure of (HY.7). On $\Sigma$,
$$
        \gamma W=\Im t/\tau-cJ\Re t,\qquad
        \partial_\nu W=-\Re t/\tau-cJ(g+\Im t).
$$
Let $W_{rj}$ denote the scaled physical field in HY2 without an amplitude change. Use there
$$
 d_{rj}=\|(\partial_\nu W_{rj},r\gamma W_{rj})\|_{H^{-1}(D)},\qquad
 M_{rj}^2=\|W_{rj}\|_{H^1}^2+
                      \|\partial_\nu W_{rj}\|_{L^2(\text{bottom})}^2 .
$$
Use chart functions in the dual norm and the Euclidean scaled conormal, equal to $r$ times the physical conormal. Since $W$ vanishes on $I$ and its energy and bottom Neumann norms are bounded, the proof of HA2 applies to it. By the summation of HA3,
$$
                      \sum M_{rj}^2\le C .
$$
The rescaled contributions of the terms containing $c$ in the bottom data have square-sum of $L^2$ norms bounded by $C|c|^2$ by bounded overlap, using $g\in L^2$ and $\|t\|_2=\tau$. By (HY.8), for sufficiently large $B_*$ independent of the state,
$$
                         \left(\sum d_{rj}^2\right)^{1/2}
                                      \ge B_* /(2l).               \tag{HY.9}
$$

There is a window with $M_{rj}\ge r/l^2$ and $d_{rj}\ge c_0 B_* M_{rj}/l$ for a fixed $c_0>0$. In fact the sum of $d_{rj}^2$ in windows with $M_{rj}<r/l^2$ is $O(l^{-4}\sum r)=O(l^{-4})$ since $d_{rj}\le C M_{rj}$ and the number of angular centers is $O(1/r)$. The sum where $d_{rj}<c_0 B_* M_{rj}/l$ is at most $C c_0^2 B_*^2/l^2$. This proves the selection by (HY.9).

By (HY.3) the selected scale satisfies
$$
             \sup_{\{r<y<2r\}} |Q_c|
                    \ge c_1 l^{-2} \exp(-C_1 l/B_*) \ge \tau^\eta
                                                                     \tag{HY.10}
$$
on choosing $B_*$ sufficiently large after a small positive $\eta$. Indeed the measured side has scaled normal derivative $r Q_c$. We take $\eta<\min(\alpha/2,1/4)$ and allow further smallness restrictions below. Choose $r_0<R_0/8$.

Use nested closed circular strips
$$
       L_i=\{r(1-i/(2l))\le y\le R_0(1+i/(2l))\},
                          \qquad 0\le i\le l .
$$
Let $s_i=\|Q_c\|_{C^0(L_i)}$ here, distinct from the rectangle quantities above. The first is at least $\tau^\eta$ and the last at most $C r^{-C}$ by local regularity. Since $\log(1/r)=o(l)$ uniformly, some $i<l$ has $s_{i+1}\le C' s_i$ with an absolute choice such as $C'=4$ at small $\tau$. Use
$$
          s=s_i,\qquad Z_0=Q_c/s,\qquad
          D_*=2+l+1/r+\|Z_0\|_{C^{k_0}(L_{i+1})}.                 \tag{HY.11}
$$
Here $k_0$ is a fixed sufficiently large integer for the same finite calculations as in HL2–HL4 and HA4–HA7. This measured choice, made on the actual geometry and pressure, uses no unknown higher bound. On $L_{i+1}$ we have $\|Z_0\|_\infty\le4$. On $L_i$ its maximum is one, attained below $y=R_0/2$ since on the terminal part $Z_0=O(\tau^{\alpha-\eta})$ by (HY.8).

## HY5. A negative direction on the selected strip

Take $N=\lceil D_*^b\rceil$ for a sufficiently large fixed integer $b$ in the control construction, distinct from the physical circle radius. We prove the bounds for a genuine step
$$
 \begin{split}
             \Phi-\Phi_{\rm new}&\ge c\tau^2 s^2 D_*^{-p_0},\\
                  \|\xi\|_{C^k}&\le C_k\sqrt{\tau s}\,D_*^{p_1(k+1)}
                              \qquad(k\ge0)
 \end{split}                                                       \tag{HY.12}
$$
with fixed finite $p_0,p_1$. We first work under $N\le\tau^{-1/100}$, verified in HY6. Also $s\le C r^{-C}=\tau^{-o(1)}$.

Use the pressure estimates (HA.7)–(HA.9) on $r/4\le y\le2R_0$. Their proof still holds for the selected scales, using the stated lower scale and a sufficiently small fixed $R_0$. The phase $\psi$ of $P$ has $|\nabla_I\psi|\ge c y$ and its levels run upwards from any point of $L_i$ below $R_0/2$ to $R_0$ with uniformly bounded length, remaining in $L_i$. The proof in HA5 works unchanged from any such starting height. Decompose
$$
                  Z_0=A JP+F P
$$
with real coefficients. Here $A$ denotes only the transverse coefficient. Derivatives of $A$ up to the needed fixed order are bounded by fixed powers of $D_*$ since $|P|\ge c r$ and HA4 bounds the pressure derivatives by fixed powers of $1/r$. On $y=R_0$, $|A|\le C\tau^{\alpha-\eta}$.

Consider a middle strip $L'$ halfway between $L_i$ and $L_{i+1}$. If
$$
                     \sup_{L'} |P\cdot Z_0|\ge N^{-20},            \tag{HY.13}
$$
a disk of radius $c N^{-21}$ inside $L_{i+1}$ gives $-\Phi'\ge c'\tau s N^{-62}$ as in HA6. Indeed the margins are at least $c r/l\ge c D_*^{-2}$, the derivative bounds are polynomial in $D_*$, and $P\cdot Q_0=sP\cdot Z_0$. The second derivative on a small segment has absolute bound $C N^{42}$ by the supported extension in HA6. The step $c''\tau s N^{-104}$ thus gives a decrease of at least $c'''\tau^2 s^2 N^{-166}$ and the fixed bump estimates imply the desired cost.

Otherwise $|F|\le C r^{-2}N^{-20}$ on $L'$. For a fixed sufficiently large $K$ some point of $L_i$ and unit tangent $w$ satisfy
$$
                            (w\psi)(w A)<-D_*^{-K}.               \tag{HY.14}
$$
Indeed the determinant argument of HA5 under failure of this strict test bounds the level derivative by
$$
                  C D_*^{-K/2+C_2}
$$
with fixed $C_2$, using the lower gradient margin $c r$ and the polynomial bounds on derivatives of $A$. Integrate from a point where $|Z_0|=1$ along its level to $R_0$. Then $A=o(1)$ at that point by (HY.8) and the choice of $K$. The small longitudinal bound and the uniform upper bound on $|P|$ contradict the maximum there. This proves (HY.14). The upper bound $|P|\le C$ here also follows directly from (HA.7).

Use a disk of radius $c D_*^{-K'}$ in $L'$ about the witnessing point and a linear carrier phase $\phi$ with gradient of unit size perpendicular to $w$ at that point. By increasing the fixed $K'$ after $K$ and the derivative bounds, one has a fixed gradient margin on the disk and
$$
                   (e_2\psi)(e_2 A)\le-D_*^{-K}/2
$$
there, with $e_2$ the tangent to the $\phi$ levels. As in HA6–HA7 use the smooth scaled bump $\chi$, the array of carriers $\chi\cos(N_j\phi)/|P|$ with $N_j=N+j\lfloor\sqrt N\rfloor$, $1\le j\le\lfloor N^{1/3}\rfloor$, and smooth the reference speeds at scale $N^{-64}$. Here are the bounds with the changed normalization. By (HW.7)–(HW.8), before smoothing the diagonal entries of the cross form with $A JP$ are at most
$$
                -c N^{-1}D_*^{-K-2K'}+C D_*^{C_3}N^{-2}.
$$
The off-diagonal entries are $O(D_*^{C_4}N^{-6})$. These polynomial constants follow exactly by the construction in HA6 with $1/r$ and the scaled bump derivatives bounded by powers of $D_*$. Use the inward cutoff at depth $c'D_*^{-K'}$. The required derivatives of $Z_0$ are included in $k_0$ before choosing $K,K',b$. The number of differentiations in the normal expansion and in the off-diagonal estimates does not depend on these powers. The normal projection and support separations have the bounds of HA6. Thus by increasing $b$ one obtains the negative bound $-c' N^{-2}$ on the real coefficient sphere, and the smoothed reference speeds satisfy (HA.14). The error from smoothing is $o(N^{-3})$ as there, since the fixed polynomial losses in this argument are now powers of $D_*$. So is the $F P$ term by its sup norm and the local $L$ estimate, keeping $L$ on $hP$.

For the actual coefficient combination with normal speed $h$, the subtracted $c JP$ contributes exactly zero since $\int_I h JP\cdot L(hP)=0$ by real symmetry. Thus
$$
       \int_I h Q_0\cdot L(hP)\le -c_3 s N^{-2},\qquad
        |\mathcal R|\le C\tau s N^{-12}
$$
in (HS.5), where the latter bound uses failure of (HY.13). Apply the cube-average selection of HA7 with the actual smoothed speeds, using $10l$ layers in the physical ball of radius $c r$ away from $\Sigma$ around the carrier disk. It yields
$$
                   \|\gamma w_{hP}\|_2\le C2^{-10l}r^{-C_5}N^4
                                                    \le \tau^2 .
$$
The count $O(l^4)$ is allowed by $b\ge20$. The inequality follows by the stated upper bound on $N$ and the lower scale rule. The other field obeys $\|\gamma w_{hQ_0}\|_2\le C N^5$ by a scaled lift and the original polynomial bounds in $1/r$ from HA4. Since $s\ge\tau^\eta$ and $\eta<1/4$, (HS.5) gives
$$
                    \Phi''\le-c_4\tau s N^{-3},\qquad
                        \|t'\|_2\le C\tau N^5 .
$$
Take the favorable sign of the real coefficients and $z=\sqrt{\tau s}\,N^{-30}$ for the step. The true trace expansion bounds the error after the quadratic loss terms by $C(\tau z^3N^{15}+z^4N^{20})$. Dividing by $\tau s z^2 N^{-3}$ gives a bound by $C(\sqrt{\tau/s}N^{-12}+N^{-37})=o(1)$. Consequently the actual decrease is at least $c_5\tau^2 s^2 N^{-63}$. The movement bounds of (HA.14) and the bump case prove (HY.12), for instance with $p_0=170b$ and $p_1=70b$ after enlarging fixed constants.

## HY6. All fixed orders of payment

For any available uniform graph bound through order $M\ge M_0$ on a sequence the pressure estimates give
$$
          \|Z_0\|_{C^{M-d_0}(L_{i+1})}\le C_M r^{-C_M}/s
$$
with a fixed derivative loss $d_0$ as in HL2, increasing $d_0$ if necessary. In fact one works in balls of radius comparable to $r$ away from the interface, using the energy bounds for $Y,\Re v$ and homogeneous local Dirichlet estimates in scaled charts. At each fixed order the resulting scale loss is polynomial. The fixed $d_0$ follows from differentiating boundary coefficients in flattened coordinates and taking a fixed number of extra derivatives for the sup norm as in HL2. Interpolate with the uniform sup norm $4$ on these circular strips. Their widths are bounded below independently of $r$ by the choice of $r_0$ and $R_0$. Hence for $M_0$ sufficiently large relative to $k_0,d_0$,
$$
     D_*\le C_M\big(2+l+1/r+(r^{-C_M}/s)^{k_0/(M-d_0)}\big)
                      \le C'_M\tau^{-3 k_0\eta/M}.                \tag{HY.15}
$$
The last estimate uses $s\ge\tau^\eta$ and $r^{-C_M}=\tau^{-o(1)}$ for each fixed $M$. Also $\sqrt{s}\le C r^{-C}=\tau^{-o(1)}$. The constants may depend on $M$ and its bound. No higher bound is used to define an update.

Choose all carrier exponents first, then $M_0$ sufficiently large and $\eta_0$ as required in HL5. The terminal power $\alpha$ of (HY.8) is now fixed. Choose $0<\eta<\min(\alpha/2,1/4)$ so small that $3 b k_0\eta/M_0<1/100$ and
$$
           1/2-2\eta-3k_0\eta\big(p_0/M_0+3p_1\big)>0 .            \tag{HY.16}
$$
This is independent of $B_*$, which can now be chosen to ensure (HY.10). Equation (HY.15) at $M_0$ proves the upper bound on $N$ used in HY5 after taking the initial threshold sufficiently small.

On each dyadic range $a/2<\tau\le a$ telescoping the decreases in (HY.12) bounds the number of HY5 steps by $C_M a^{-2\eta-3k_0\eta p_0/M}$, including a possible last step leaving the range. Their total cost in $C^k$ is at most
$$
            C_{M,k} a^{1/2-2\eta-
                    (3k_0\eta/M)(p_0+p_1(k+1))-o(1)} .             \tag{HY.17}
$$
The $o(1)$ is for each fixed $M,k$. The other steps, under (HY.7), cost at most (HL.14) with $\eta_0$ and its own fixed powers. The counts use only monotonicity and the corresponding individual gains. With $M=M_0$ the exponents are positive for $k\le2 M_0$ by (HY.16) and (HL.13). The starting threshold can be taken sufficiently small to keep total movement through $M_0$ below half the prescribed safety margins and the single-step bounds within the remaining ones. This proves the continuation of the estimates by induction. The sum through $2M_0$ is finite. Since the starting graph is smooth, we now have a uniform graph bound through $2M_0$ along this same sequence. Use that bound on the same actual choices in (HY.15) and (HL.11). The same argument doubles the order again and hence gives all fixed orders. The boundedness needed at each stage follows before it is used. Constants in later estimates can depend on already obtained bounds.

If the updates continue indefinitely the dyadic counts force $\tau\to0$. The graph then converges smoothly, retains the complete seam jet and the fixed envelope, and stays legal with an asymmetric room by the original margins. The real inputs and the fixed impedance have not changed during the motion. Continuity and (R1) give the legal pure-plane mirror match in this event, as also at any finite zero. This proves HY1.

## HY7. A weighted derivative check and an unresolved scale issue

One may include a second dyadic grid with radii multiplied by $\sqrt2$ and the same spacing rule and bounds on the radii. Every summation and selection above only uses bounded overlap and the angular counts. Use both grids in $\mathcal W$ for the following formulation. Let $d_\Gamma$ be a fixed smooth positive function on the open $\Sigma$ comparable to $u$ in the rim chart and bounded above and below off that collar. For every smooth test $\varphi$ supported where $u\ge4r_-(\tau)$ in the collar,
$$
  |\langle t/\tau,\varphi\rangle|
      \le C(m+\mathcal W)
       \big(\|\varphi\|_2+\|d_\Gamma\nabla_\Sigma\varphi\|_2\big).   \tag{HY.18}
$$
Indeed use a smooth partition subordinate to the windows and a fixed far region $u>c r_0$. A core of each radial interval $(r,2r)$ with a fixed fractional margin still covers together with the shifted grid, since the ratio between successive radii is $\sqrt2$. The angular centers supply the same cover with a fixed margin. Normalizing the sum of the scaled bumps gives cutoff derivatives bounded by $C/r$ and bounded overlap. Each window pairing in chart coordinates is that of $T_{rj}$ with the scaled cutoff test times $r$ and the smooth area density. The $H^1_0(D)$ norm of this test is bounded by the local $L^2$ norms of $\varphi$ and $r\nabla_\Sigma\varphi$. Cauchy–Schwarz proves (HY.18), using $m$ in the fixed far region.

In particular at a positive stop, for every fixed $a>0$, if
$$
                 \|t\|_{L^2(\Sigma\setminus\{u<8r_-\})}\ge a\tau ,
$$
then
$$
                  \|d_\Gamma \nabla_\Sigma t\|_2
                                   \ge c_a l\tau                 \tag{HY.19}
$$
for all sufficiently small $\tau$, with $c_a>0$ depending also on the fixed data. To see this test (HY.18) against $t/\tau$ times a cutoff zero on $u<4r_-$ and one on $u\ge8r_-$ with gradient bounded by $C/r_-$. Density suffices, since the Robin trace is in $H^1_0$ by G2. The left side is at least $a^2$. Use the strict reverse of (HY.2) and absorb the lower order term at large $l$. Thus failure requires oscillation even in units of the local distance to the seam or substantial mass closer to the seam than the tested lower scale.

There is a partial control of the latter mass directly from the physical trace. Under a graph bound of order $M$ the true $f_A=U_A|_\Sigma$ has uniformly bounded $H^{M-d_0}$ norm by ordinary single-wall regularity, with fixed extra loss $d_0$ as needed, and $\|f_A\|_2\le C\tau$ by (G1). Therefore for $L=M-d_0>1$,
$$
          \|t/\tau\|_{H^1_0(\Sigma)}\le C_M\tau^{-1/L},\qquad
           \|t/\tau\|_{L^2(u<r)}\le C_M r\,\tau^{-1/L}.           \tag{HY.20}
$$
Indeed ordinary interpolation bounds $\|f_A\|_{H^1}$ by $C_M\tau^{1-1/L}$. The trace vanishes along the seam, so extension by zero to $\partial E$ has the same $H^1$ bound. The actual exterior Dirichlet-to-Neumann estimate (G4) bounds the flux difference of $U_A$ and $U_O$ by this quantity in $L^2$. As in G5, the two room differences of the real components of $U_A$ and the Robin solutions have zero data on $I$ and Robin inputs bounded by the same quantity. The mixed $H^1$ trace estimate of G2 then gives the first part of (HY.20), and the second follows by integrating from the zero trace at $u=0$.

For a fixed $M$ this controls concentration below sufficiently small powers such as $\tau^{2/L}$. It does not yield the stronger lower scale restriction used in (HY.15). Substituting a power of order $1/M$ for $\log(1/r)/|\log\tau|$ in the present proof would introduce at least the term $1/r$ in $D_*$. Its cost bound in (HY.12) through order $2M$ would no longer have the positive exponent ensured by (HY.16). The hypothesis $\log(1/r_-)=o(l)$ or another way of handling these scales is material to this payment argument. Neither persistence of the window charge nor exclusion of (HY.19) has been proved from the actual plane. Status of the full construction remains OPEN.
