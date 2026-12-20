# Does one prescribed unit plane and the complete complex far field determine every legal three-dimensional Dirichlet obstacle?

## A common-exterior witness and the two signs of radial frequency

Author calculation, additional to the one reviewed result. Use [tilted-integrated.md](tilted-integrated.md) (D), the radius estimate of [directed.md](directed.md) §2 and [pressure-tilted-flux.md](pressure-tilted-flux.md) §7 (F). Neither (304) nor (316) is used.

### 1. Statement

Suppose distinct smooth positive radial graphs about a common center give identical complete complex data for the prescribed plane under all conditions of D §1. Take normalized coordinates, $R=(1-\pi^2/W^2)^{-1}$ large, and **any** winning point $x_*=Se$ of D §6 with $X=R$. Write $n$ for the unit vector in the direction of the score gradient, so $n\cdot e>0$. Use $F=Z-p$ with $Z$ the physical common total extended by zero, $w$ the room field and $\beta=(\Delta+1)Z$ as in D(1). Put
\[
 L=4096R^{5/2},\qquad b_L(x)=\exp[-(1+|x-x_*|^2/L^2)^{.075}],\qquad M=\|b_L w\|_2 .
\]
For each sign $\sigma=\pm1$ and sufficiently large fixed $K$,
\[
 M\ge1\quad\Longrightarrow\quad
       \|b_L\Pi_\sigma(D)Z\|_2\ge c\sqrt R\,M.                      \tag{325}
\]
Here $\Pi_\sigma$ equals one on $|\xi|\le 2K/\sqrt R,\ |\zeta-\sigma|\le2/R$, vanishes outside the doubled window and is a product of rescaled fixed Gevrey-2 cutoffs. Frequencies $\xi,\zeta$ are transverse and parallel to $e$. Both signs apply on the same field.

For a numerical $C_0$ we give a frequency cutoff $\Pi$ supported in
\[
             \{\,\big||v|-1\big|\le C_0/R,\quad n\cdot v\ge-C_0/\sqrt R\,\}       \tag{326}
\]
such that unconditionally at this match
\[
             \|b_{2L}\Pi(D)Z\|_\infty\ge\exp(c R^{.01}\log R).        \tag{327}
\]
In particular there is a point $x$ **in the common unbounded fluid** with
\[
        \log |Z(x)|> c' R^{.01}\log R+(|x-x_*|/(2L))^{.15}.          \tag{328}
\]
Here (328) uses a larger window than D(42). The filtered response and the physical one need not have the same witness point. The projection concerns frequencies of the solution, not the support of its radiation pattern.

### 2. Signed pressure in two caps

Write $Y=x-x_*=(y,z)$ along $e$. Use unitary transverse transform and vertical transform with kernel $e^{-iz\zeta}$. Take $M\ge1$. We prove
\[
 \left(\int_{|\xi|\le K/\sqrt R}
      |\widehat{b_L\beta}(\xi,\zeta)|^2\,d\xi\right)^{1/2}
            \ge cM\qquad(|\zeta-\sigma|\le R^{-1}).                 \tag{329}
\]
By §2 of directed.md, $N\le CS^3$ and $S$ dominates every fixed power of $R$. Thus (306) gives polynomial bounds in $S$ for room energy and pressure variation. Use the chart
\[
 \Theta(Y)=(S+z)(e\sqrt{1-|y|^2/S^2}+y/S)-Se,\qquad D_0=S^{.1}.
\]
Identify $y$ with a vector in $e^\perp$. Use a cutoff $\psi$ one through $D_0$, zero after $2D_0$, with gradient $O(D_0^{-1})$. Write $v=\psi(b_Lw)(x_*+\Theta(Y))$. Outside any fixed multiple of $D_0$, the $b_L$-weighted pressure variation, room norm and room gradient norm cost $O(S^{-m})$ for each fixed $m$. The chart displacement is $O(D_0^2/S)$ and derivative error $O(D_0/S)$. By the room equation $\|b_L\nabla w\|_2\le CM$. We have
\[
 \|v\|_2=(1+o(1))M,\qquad
 \|\nabla_y v\|_2^2+\int E(y)^2dy\le CM^2/R,\quad
 E^2=\int(|v_z|^2-\lambda_0|v|^2)\,dz,\quad \lambda_0=1-1/R.        \tag{330}
\]
Indeed apply D(13) with cutoff $\psi b_L$ since $|\nabla\log b_L|\le C/L$. Convert the angular metric at radius $S+z$ and use $\int|\partial_z((S+z)v)|^2=\int(S+z)^2|v_z|^2$ on each interval by zero traces. The $O(D_0/S)$ relative errors on the two energies separately cost $o(M^2/R)$. We also use (330) with an enlarged cutoff one through $4D_0$.

Set $A_\zeta(y)=\int e^{-i\zeta z}v(y,z)\,dz$. Each ray has one occupied interval of length at most four, possibly empty. By D(16)
\[
    \left|\,|A_\zeta(y)|-\sqrt{\pi/2}\|v(y,\cdot)\|_2\right|
         \le C(E(y)+R^{-1}\|v(y,\cdot)\|_2).
\]
For the first sine at length $\pi$ this is exact in modulus at $\zeta=\sigma$. For lengths $h\ge\pi/2$ rescale the sine, remove the unit phase at the lower endpoint, use Lipschitz dependence and $(W-h)\|v\|_2\le CE$ on the ray. For shorter intervals the full norm is controlled by $E$. Since derivatives vanish almost everywhere off the intervals,
\[
 \|A_\zeta\|_2\ge c M,\qquad \|\nabla_y A_\zeta\|_2\le CM/\sqrt R.
\]
Thus Plancherel gives norm at least $cM$ on the disk $|\xi|\le K/\sqrt R$ for $K$ large.

To transfer this estimate to pressure, use an arbitrary transverse test $G$ of norm one in $L^2$ with spectrum in the disk. We need
\[
 \int b_L(x)G(y)e^{-i\zeta z}\,d\beta(x)
         =\frac{2i\sigma}{\pi}\int G A_\zeta\,dy+o(M) .             \tag{331}
\]
All errors are uniform over these tests and both intervals of $\zeta$. There is a positive majorant $D_1$ such that
\[
 |G|+\sqrt R|\nabla G|\le C_K D_1,\qquad
        \|D_1\|_2\le C,\qquad |\nabla D_1|\le C R^{-1/2}D_1 .
\]
Convolve $|G|$ with $R^{-1}(1+|y|^2/R)^{-3}$ and use a slightly enlarged smooth reproducing multiplier. This also gives bounded suprema. In the pressure integral insert $\psi$ in chart coordinates at cost $O(S^{-m})$. The $Ge^{-i\zeta z}$ factor can then be evaluated at $Y$ instead of $\Theta(Y)$ at cost $O(D_0^2/S)M$, by D(2) with the majorant $Cb_L D_1$ times an enlarged cutoff pulled back to space. Its integral against $|\beta|$ is bounded by $CM$ by Cauchy–Schwarz, the gradient estimates and the interval length. This uses the pushed conormal measure, not projected surface area.

For clarity here is the full face extraction. Use $v_1$ with the enlarged cutoff and $E_1$ its deficit from (330), and put
\[
 a_1(y)=\|v_1(y,\cdot)\|_2,\quad \tau=R^{-1/4},\quad
 J_1=\frac{c_W\int_{-\infty}^z|v_1(y,t)|dt}{a_1+\tau M D_1},\qquad
 l=1-J_1(y,\infty).
\]
On complete intervals meeting the test the traces are zero below and $1-l$ above. By D(16) and differentiation of the norm,
\[
 \begin{split}
   |J_1|+|l|+\|\partial_z J_1\|_2 &\le C,\qquad
          a_1|l|\le C(\tau M D_1+E_1),\\
   D_1(|\nabla_y J_1|+|\nabla_y l|)
        &\le C\left(\|\nabla_y v_1(y,\cdot)\|_2/(\tau M)+|\nabla D_1|\right).
 \end{split}
\]
In the last inequality differentiate the numerator over at most four units of length and use $D_1/(a_1+\tau M D_1)\le1/(\tau M)$. The right side has transverse norm $O(R^{-1/2}/\tau)$. These are admissible tests by weak differentiation and positive denominators on the compact chart. In the upper pairing the missing factor $l$ costs $O((\tau+R^{-1/2}/\tau)M)$ by D(2) applied to the absolute product. Indeed $\|\partial_z v_1(y,\cdot)\|_2\le a_1+E_1$, so the terms with no transverse test derivative use $\|a_1 l\|_2+\|E_1\|_2$. Terms with such a derivative use the last display and (330), with the block diagonal chart metric. Derivatives of $b_L$ and of the cutoff cost $O((L^{-1}+D_0^{-1})M)$.

Test the room equation $-(\Delta+1)w=\beta+\mu_{\rm low}$ by the pulled back $\psi b_L G e^{-i\zeta z} J_1$. The lower term vanishes. The transverse derivatives in the weak volume integral cost $o(M)$ by the same bounds. Move $\psi b_L$ to the room field in the radial terms. The two commutator terms involve its first derivative only, bounded by $C(L^{-1}+D_0^{-1})b_L$, and cost $o(M)$ by the gradient bound and the pointwise vertical $L^2$ bound on $\partial_z J_1$. Replacing the volume factor by one costs $O(D_0/S)M$. What remains, before multiplying by $G$ and integrating in $y$, is
\[
            \int (v_z\partial_z(e^{-i\zeta z}J_1)-v e^{-i\zeta z}J_1)\,dz .
\]
Replace $v$ by its first projection $A\sin(\pi(z-t_a)/h)$ on $[t_a,t_b]$ of length $h\ge\pi/2$, at cost $CE$. Integration by parts yields
\[
  -(\pi/h) A e^{-i\zeta t_b}(1-l)
        +(\pi^2/h^2-1)\int v_{\rm first}e^{-i\zeta z}J_1\,dz.
\]
The last term costs $C(E+R^{-1}\|v\|_2)$ on the ray by D(16). The $l$ term integrates at cost $o(M)$ by the estimate on $a_1 l$. At $h=\pi,\zeta=\sigma$ the remaining term is exactly $(2i\sigma/\pi)$ times the integral of the sine against $e^{-i\sigma z}$. Changing the length and frequency after removing the initial unit phase costs $C(E+R^{-1}\|v\|_2)$, as does restoring $v$. Shorter intervals cost $CE$ throughout. This proves (331), including its opposite signs with no conjugation of the original field. Duality now gives (329).

### 3. Transfer to the physical field

Let $Q_\sigma$ be a Gevrey multiplier equal to one on the cap of (329) and supported where $\Pi_\sigma=1$, with fixed rescaled profiles. By Plancherel in all three variables,
\[
                 \|Q_\sigma(D)(b_L\beta)\|_2\ge c R^{-1/2}M .
\]
One may commute the weight through this projection at cost $C_K(R/L)M$. Here are details since $\beta$ is a measure. Let $k$ denote the kernel. Its absolute value and first derivatives have bounded integrals and first absolute moments $O_K(R)$ even with factor $\exp(C(|Y|/L)^{.15})$, by product scaling and the Gevrey decay in directed-tail.md §3. This first-derivative estimate includes differentiating the unit modulation. We have
\[
 \frac{|b_L(x)-b_L(x')|}{b_L(x')}
       \le C\frac{|x-x'|}{L}\exp(C(|x-x'|/L)^{.15}).
\]
Pair the commutator with an arbitrary unit $L^2$ test, and apply D(2) to the absolute value of its transposed integral. This integral divided by $b_L(x')$, and its gradient in $x'$ divided by $b_L(x')$, have norm $O_K(R/L)$ by Young's inequality, using also $|\nabla\log b_L|\le C/L$ when differentiating the difference. The pressure is compactly supported at fixed geometry, so smooth approximations and cutoffs suffice. The cost follows by $\|b_L\nabla w\|_2\le CM$.

Finally $Q_\sigma(D)\beta=Q_\sigma(D)(\Delta+1)\Pi_\sigma(D)Z$. The kernel for the first two operators in this composition has weighted $L^1$ norm $O_K(R^{-1})$, since
$1-\zeta^2-|\xi|^2$ on the scaled cap is $R^{-1}$ times a polynomial with bounded coefficients in $\sqrt R\,\xi,R(\zeta-\sigma)$. Weighted Young therefore gives
\[
        c R^{-1/2}M\le C_K(R/L)M+C_K R^{-1}\|b_L\Pi_\sigma(D)Z\|_2 .
\]
This proves (325).

### 4. Removing the room alternative

Use (F18) from §7 of pressure-tilted-flux.md with $\rho=b_{R^2}$,
$\gamma=R^{-1/2}$ and $\delta=R^{-2}$ there. It gives
\[
       \|\rho(F-P_1(D)F)\|_\infty\le C R^8\|b_Lw\|_\infty ,
       \qquad P_1=(1-\chi_-)\Psi_\delta .                           \tag{332}
\]
Here $P_1$ is supported where $\big||v|-1\big|\le2R^{-2}$ and $n\cdot v\ge-2R^{-1/2}$. The proof of that estimate requires only D(1)–(3), the single interval, the outgoing prescription and the ineligible-disk contraction D(22), using $\|b_Lw\|_\infty$ as the initial envelope. In particular it does not invoke a bound on $Z$ or a uniform positive lower bound on $n\cdot e$.

Choose $\Pi$ equal to one on both the support of $P_1$ and that of $\Pi_+$, supported as in (326). This is possible since on the positive cap $n\cdot v\ge -4K/\sqrt R$ by $n\cdot e>0$ and $\big||v|-1\big|\le C_K/R$. For example take a product of a radial cutoff at scale $C_0/R$ and an increasing cutoff in $n\cdot v$ at scale $C_0/\sqrt R$, both with half-size plateaus and $C_0$ sufficiently large. Write $J=\|b_{2L}\Pi(D)Z\|_\infty$. The norm $\|b_L/b_{2L}\|_2\le C L^{3/2}$. Since $\Pi_+=\Pi_+\Pi$, (325) with $\sigma=+1$ and the bounded weighted kernel norm of $\Pi_+$ give
\[
                  M\le 1+C L^{3/2}R^{-1/2}J .
\]
The local submean estimate for the lifted room field in D §10 yields $\|b_Lw\|_\infty\le C M$.

Both $P_1$ and $\Pi$ have inverse kernel norms at most $CR^6$ in $L^1$ with factor $\exp(C(|Y|/(2L))^{.15})$. In fact both have bounded frequency support away from zero and derivatives of order $j$ bounded by $C(CR^2)^j(j!)^2$, using the analytic radial map on that support. Integration by parts as in §3 of directed-tail.md gives the pointwise kernel bound $C\exp(-c\sqrt{|Y|/R^2})$. Thus $P_1(D)F=P_1(D)\Pi(D)Z-P_1(D)p$, with the last term zero for large $R$ since $P_1(d)=0$ by $n\cdot d=-2/\sqrt5$. Since $\rho\le b_L\le b_{2L}$ we deduce
\[
      \|\rho Z\|_\infty+\|\rho w\|_\infty
           \le C(1+R^8 M+R^6 J)\le C R^{12}(1+J).                  \tag{333}
\]
The left side is at least $c\exp(c_*R^{.01}\log R)$ by D(42), as every own total off the walls is either the common total or a room field. This proves (327). Finally $J\le C R^6\|b_{2L} Z\|_\infty$ by the same weighted kernel test. Since $Z=0$ in $O$ and on its boundary, this gives (328), after decreasing $c'$. The common fluid here is connected by radial paths.

### 5. Checks and limit of the argument

* The upper conormal in D(1) is taken in the same direction as the outgoing normal from the room. For $\sigma=+1$ at length $\pi$, $\int_0^\pi e^{-it}\sin t\,dt=-i\pi/2$, giving $+1$ when multiplied by $2i/\pi$. For $\sigma=-1$ both factors change sign. The two pressures are obtained by testing the same solution. Taking the conjugate scattered field as another outgoing solution would be incorrect.
* The thin radial frequency width in (325) is $O(1/R)$. This is on the scale of the squared angular aperture. Reducing the straight longitudinal width $|\zeta-\sigma|$ to $O(1/R^2)$ without narrowing $\xi$ would not give the same gain. The width in (F18) is used only for a component already inside (326).
* The argument eliminates the alternative in (F17) in which the room pays for the whole response and the enlarged projected exterior norm is small. It leaves actual upward and grazing amplitudes unrestricted. Free upgoing packets and the planar grazing pair in pressure-tilted-flux.md §§4, 8 test why a sign argument does not bound them. They do not give a physical realization. What would contradict (327) is for example an upper bound $\|b_{2L}\Pi(D)Z\|_\infty\le R^C$ uniform over exact matches as $R\to\infty$. No such estimate is known here. Even obtaining it would still leave radial differences bounded away from $\pi$, and the remaining nonradial geometries.
