Run_id: 20261221T062857Z_5d8b14ee1e9c. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$

Use a real projection with phase exactly one. For $\lambda\in\mathbb R$ denote by $\mathcal R_\lambda$ the following one-point Taylor estimate on the graph $a=H(u,s)$ over its tangent plane, with the exterior locally above, $Y=(u,s)$:
$$
   |H(Y)-T_{n-1}H(Y)|\le C^{n+1}[n!\log^{\lambda n}(e+n)]^{1/2}|Y|^n
             \quad (|Y|<c,\ n\ge1).
$$


Prove the following simultaneous **whole closed seam** construction and its independent disproof of matching. There are fixed $b,D>0$ such that for each finite prefix length $N$ and $\lambda>1$ a single legal material has all of these properties, in the coordinates of (D1) in cost10-zone, with the scaled variables there distinguished from the physical ones.

* $A,MA$ have positive symmetric difference in volume, common exterior connected, exactly one complete smooth transverse closed seam through $P$ with orthogonal tangent planes there and along the whole seam. The room $MA\setminus\overline A$ is connected with eigenvalue one of multiplicity exactly two in its full real Dirichlet space. The exposed open side $x>0$ of the true wall is analytic without a planar open piece.
* The real part of the physical pressure $\partial_\nu U$ is zero **on the whole seam** with transverse derivative in the wall coordinate $U_{\rm coord}$ positive, greater than $1/2$. The imaginary pressure is zero at $P$. The wall has $\mathcal R_\lambda$ there with quadratic Taylor term $c_2u^2$, $c_2>0$. All the real mirror rows $\partial_t^i\partial_s^j\partial_x\Re U(P)$ vanish.
* Every prescribed pair up through $N$ has both complex readings $\partial_x U(X_j^v)$ exactly zero. The following additional infinite list gives real zeros at both endpoints, with no further omissions.
Fix $0<\mu<\lambda-1$. Keep the constants and frame of (P20), in particular $L=20$, and put
$$
  c_m=\cos\lambda_m,\quad \gamma_m=\sin\lambda_m,\quad
  a_m=c_m/\gamma_m,\quad
  \alpha_m=\pi/\arccos(\gamma_m^2).
$$
Here $a_m$ is a scalar, not the physical normal coordinate. Choose a large integer $M_0$ and set
$$
   n\in\mathbb N,\quad n\ge e^{M_0^2},\qquad
   m\in I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
$$
At $i=(n,m)$ choose the nearest positive index $j_i$ in progression $m$ to
$$
                   \tfrac12(\sqrt n/(\kappa\gamma_m)-D)^3
$$
using the smaller in a tie, with $\kappa=\delta r$ and $D$ the scalar positive shift of the schedule. For $v=0,1$ use
$$
       \rho_{iv}=\kappa[D+(2j_i+v)^{1/3}],\qquad
       w_{iv}=\gamma_m^2\rho_{iv}^2 .
$$
Writing $n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil$ and summing over $n\ge n_m$ on a fixed direction, we have
$$
 \begin{split}
  W_m&=\sum_{n\ge n_m} j_{(n,m)}^{-\alpha_m/3},\\
  0&<\inf_m W_m\le\sup_m W_m<\infty,\qquad
           \lim_{m\to\infty} W_m=2^{-1/3}\pi\kappa^2,\\
  \#\{n\ge n_m:j_{(n,m)}\le H\}
       &\sim 2^{2/3}(\kappa\gamma_m)^2 H^{2/3}
                                   \qquad(H\to\infty,\ m\ \mathrm{fixed}).
 \end{split}                                                        \tag{Z2}
$$

For some sufficiently large fixed $M_0$ and the fixed small $\kappa$, the selected indices are past the given finite prefix and every one has $\Re\partial_x U(X_{j_i}^v)=0$ for both $v=0,1$. Thus the squared physical distances have divergent sum on every direction, while the separate critical sums have the positive finite limit in (Z2). Unlike the complex conditions on the finite prefix, these simultaneous infinite endpoint conditions concern a fixed real component. 
Here the scales are the ones selected in the whole seam construction, with $\kappa=\delta r$, and $M_0$ sufficiently large. The readings are at actual visible points on an interior cone.
* The far fields are nevertheless **different**. Prove in particular the independent four-point obstruction for the selected chamber cluster. The construction has no prescribed strict lower bound on the real outer arc and does not require the imaginary pressure to vanish at other points of the seam.

Independently, on **other** single materials with the same finite prefix, right-angle full seam and chamber doublet, one can achieve zero **complex** pressure on the entire closed seam. Prove also the winding variation (TW1) and the obstruction (TW3) below. No infinite sample list, real Taylor jet or analytic open side is required for this separate two-phase conclusion.


Keep the cost10-zone tube and chosen smooth closed seam $\Gamma$ of length $\ell$. Let $p_0(S)$ be any fixed smooth map from the seam circle to the unit circle in $\mathbb C$, of **any degree**. There is no assumption of a periodic real lift. Keep the receiver and the full spectral controls of cost11. Prescribe the same finite prefix, both complex endpoints, and an accuracy $\epsilon_0>0$.

One can take a sufficiently large fixed real $G>0$ and a single physical body with all of the following properties:
* The closed seam is the specified one, with the right angle intact everywhere, on the same topological configuration of legal complete walls and connected difference room. The room at level one has multiplicity exactly two in its full real Dirichlet space. The finite endpoint equations are exact.
* Its **complex** pressure $q=\partial_\nu\mathcal U_{\rm phys}$ vanishes along the entire closed seam. In the graph chart with $U$ the physical signed transverse variable of cost10-zone and $S$ physical arclength on the seam,
$$
       \left\|\partial_U q(0,\cdot)-p_0\right\|_{C^1}<\epsilon_0,
       \qquad
       \left\|\tfrac12\partial_U^2 q(0,\cdot)-iG p_0\right\|_{C^0}
               <\epsilon_0 .                                    \tag{TW1}
$$
  In particular for small enough accuracy the transverse slope is nowhere zero and has the prescribed winding. For a degree one uniform rotation every constant real projection of the slope takes both signs. The four-point **common sign** contradiction is then unavailable.
* The complex far fields of this body and its reflection are different. This follows already from the second coefficient in (TW1) without appeal to a plate. No claim is made of all real mirror rows on this new body.

The sign test is not asserted to be the only spectral constraint. This result removes the constant-sign hypothesis in the construction for the complete seam pressure. It does not assert that the slopes agree exactly with the coefficients of a room eigenbasis. The prescribed map is fixed before $G$, the tube width $\delta$, the approximation accuracy and the actual finite array are chosen.

. Proof:
# theorem thm:closed-seam-physical-pressure

## statement
Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$

Use a real projection with phase exactly one. For $\lambda\in\mathbb R$ denote by $\mathcal R_\lambda$ the following one-point Taylor estimate on the graph $a=H(u,s)$ over its tangent plane, with the exterior locally above, $Y=(u,s)$:
$$
   |H(Y)-T_{n-1}H(Y)|\le C^{n+1}[n!\log^{\lambda n}(e+n)]^{1/2}|Y|^n
             \quad (|Y|<c,\ n\ge1).
$$


Prove the following simultaneous **whole closed seam** construction and its independent disproof of matching. There are fixed $b,D>0$ such that for each finite prefix length $N$ and $\lambda>1$ a single legal material has all of these properties, in the coordinates of (D1) in cost10-zone, with the scaled variables there distinguished from the physical ones.

* $A,MA$ have positive symmetric difference in volume, common exterior connected, exactly one complete smooth transverse closed seam through $P$ with orthogonal tangent planes there and along the whole seam. The room $MA\setminus\overline A$ is connected with eigenvalue one of multiplicity exactly two in its full real Dirichlet space. The exposed open side $x>0$ of the true wall is analytic without a planar open piece.
* The real part of the physical pressure $\partial_\nu U$ is zero **on the whole seam** with transverse derivative in the wall coordinate $U_{\rm coord}$ positive, greater than $1/2$. The imaginary pressure is zero at $P$. The wall has $\mathcal R_\lambda$ there with quadratic Taylor term $c_2u^2$, $c_2>0$. All the real mirror rows $\partial_t^i\partial_s^j\partial_x\Re U(P)$ vanish.
* Every prescribed pair up through $N$ has both complex readings $\partial_x U(X_j^v)$ exactly zero. The following additional infinite list gives real zeros at both endpoints, with no further omissions.
Fix $0<\mu<\lambda-1$. Keep the constants and frame of (P20), in particular $L=20$, and put
$$
  c_m=\cos\lambda_m,\quad \gamma_m=\sin\lambda_m,\quad
  a_m=c_m/\gamma_m,\quad
  \alpha_m=\pi/\arccos(\gamma_m^2).
$$
Here $a_m$ is a scalar, not the physical normal coordinate. Choose a large integer $M_0$ and set
$$
   n\in\mathbb N,\quad n\ge e^{M_0^2},\qquad
   m\in I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
$$
At $i=(n,m)$ choose the nearest positive index $j_i$ in progression $m$ to
$$
                   \tfrac12(\sqrt n/(\kappa\gamma_m)-D)^3
$$
using the smaller in a tie, with $\kappa=\delta r$ and $D$ the scalar positive shift of the schedule. For $v=0,1$ use
$$
       \rho_{iv}=\kappa[D+(2j_i+v)^{1/3}],\qquad
       w_{iv}=\gamma_m^2\rho_{iv}^2 .
$$
Writing $n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil$ and summing over $n\ge n_m$ on a fixed direction, we have
$$
 \begin{split}
  W_m&=\sum_{n\ge n_m} j_{(n,m)}^{-\alpha_m/3},\\
  0&<\inf_m W_m\le\sup_m W_m<\infty,\qquad
           \lim_{m\to\infty} W_m=2^{-1/3}\pi\kappa^2,\\
  \#\{n\ge n_m:j_{(n,m)}\le H\}
       &\sim 2^{2/3}(\kappa\gamma_m)^2 H^{2/3}
                                   \qquad(H\to\infty,\ m\ \mathrm{fixed}).
 \end{split}                                                        \tag{Z2}
$$

For some sufficiently large fixed $M_0$ and the fixed small $\kappa$, the selected indices are past the given finite prefix and every one has $\Re\partial_x U(X_{j_i}^v)=0$ for both $v=0,1$. Thus the squared physical distances have divergent sum on every direction, while the separate critical sums have the positive finite limit in (Z2). Unlike the complex conditions on the finite prefix, these simultaneous infinite endpoint conditions concern a fixed real component. 
Here the scales are the ones selected in the whole seam construction, with $\kappa=\delta r$, and $M_0$ sufficiently large. The readings are at actual visible points on an interior cone.
* The far fields are nevertheless **different**. Prove in particular the independent four-point obstruction for the selected chamber cluster. The construction has no prescribed strict lower bound on the real outer arc and does not require the imaginary pressure to vanish at other points of the seam.

Independently, on **other** single materials with the same finite prefix, right-angle full seam and chamber doublet, one can achieve zero **complex** pressure on the entire closed seam. Prove also the winding variation (TW1) and the obstruction (TW3) below. No infinite sample list, real Taylor jet or analytic open side is required for this separate two-phase conclusion.


Keep the cost10-zone tube and chosen smooth closed seam $\Gamma$ of length $\ell$. Let $p_0(S)$ be any fixed smooth map from the seam circle to the unit circle in $\mathbb C$, of **any degree**. There is no assumption of a periodic real lift. Keep the receiver and the full spectral controls of cost11. Prescribe the same finite prefix, both complex endpoints, and an accuracy $\epsilon_0>0$.

One can take a sufficiently large fixed real $G>0$ and a single physical body with all of the following properties:
* The closed seam is the specified one, with the right angle intact everywhere, on the same topological configuration of legal complete walls and connected difference room. The room at level one has multiplicity exactly two in its full real Dirichlet space. The finite endpoint equations are exact.
* Its **complex** pressure $q=\partial_\nu\mathcal U_{\rm phys}$ vanishes along the entire closed seam. In the graph chart with $U$ the physical signed transverse variable of cost10-zone and $S$ physical arclength on the seam,
$$
       \left\|\partial_U q(0,\cdot)-p_0\right\|_{C^1}<\epsilon_0,
       \qquad
       \left\|\tfrac12\partial_U^2 q(0,\cdot)-iG p_0\right\|_{C^0}
               <\epsilon_0 .                                    \tag{TW1}
$$
  In particular for small enough accuracy the transverse slope is nowhere zero and has the prescribed winding. For a degree one uniform rotation every constant real projection of the slope takes both signs. The four-point **common sign** contradiction is then unavailable.
* The complex far fields of this body and its reflection are different. This follows already from the second coefficient in (TW1) without appeal to a plate. No claim is made of all real mirror rows on this new body.

The sign test is not asserted to be the only spectral constraint. This result removes the constant-sign hypothesis in the construction for the complete seam pressure. It does not assert that the slopes agree exactly with the coefficients of a room eigenbasis. The prescribed map is fixed before $G$, the tube width $\delta$, the approximation accuracy and the actual finite array are chosen.


## proof
The preliminary chapters through the arc prescription supply the actual receiver, sector, finite continuation and radiation arguments. Edge-critical proves the necessary implication at the endpoint and includes the general crossing argument. Later chapters build the converse sharpness examples; the operative choices of geometry, incident wave and finite coordinates are specified in sharp-close. All constants and formula numbers are local to chapters. The references to (K2) use the exact series explicitly supplied in sp7-helmholtz, and sharp-plan denotes only the scaled coordinates used here. For the singular tests the statement about failure at the endpoint concerns finite coefficient functionals in §§1–7, not point evaluation. The proofs below use upper and lower bounds at the stated frequency, not a replacement of physical scattering by a static model.

The following sections retain file handles to make the cross-references unambiguous. The coordinate $N$ is distinguished from an integer truncation count by context. A "pair" passes if the product of its two real readings is nonpositive. All substantive scattering and planar estimates used below are included. For orientation, the planar symbol and its rotated real part agree with S. N. Chandler-Wilde and D. P. Hewett, Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens (paper_id and arXiv id 1407.6863, theorem_id 3.1 and 1.7). In the three-dimensional wave-number-one setting the exact multiplier on test densities and the energy bound used here are stated and derived in illumination.md. The differentiated exterior equation and boundary condition are derived in induction.md, compare A. Kirsch, The domain derivative and two applications in inverse scattering theory (paper_id DOI 10.1088/0266-5611/9/1/005, theorem_id 2.1, no arXiv identifier used). Neither supplies the calibration or an extrapolation to an infinite block.



**mirror.md**

# A fixed real observation of the true exterior total

Take coordinates in which $p=e^{iKz}$ with $K>0$, $M(x,y,z)=(-x,y,z)$, $B=MA$. Use the exact hypotheses of the statement, the actual total $U_A$ throughout $G_A$, and one fixed scalar $|\eta|=1$. Write $E$ for the unbounded component of $G_A\cap G_B$. Reflection preserves this component, since it permutes the components, preserves boundedness and fixes the unique unbounded end. It preserves the incidence, the whole physical boundary condition, the operator and the outgoing condition. Exterior uniqueness gives $U_B(X)=U_A(MX)$ on $G_B$ and $F_B(\omega)=F_A(M\omega)$ in FF4.

On $E$ put $W=U_A-U_B$. It is homogeneous and outgoing. On every nonempty relatively open mirror patch in $E$, $W=0$ and $\partial_x W=2\partial_xU_A$. If
$$
 L_A=\Re(\eta\,\partial_xU_A)=0
$$
there, then $\Re(\eta W)$ has zero Cauchy data there. Tangential differentiation and $\partial_x^2=-K^2-\partial_y^2-\partial_z^2$ on solutions give zero full jet, hence vanishing on connected $E$ by interior analyticity. Thus $\eta W$ is purely imaginary on the whole exterior of a large ball. On every enclosing sphere its flux $\Im\int\overline W\partial_r W$ is zero. In the outgoing expansion this flux tends to $K\|F_A-F_B\|_2^2/(16\pi^2)$, by Sommerfeld and FF4. Consequently $F_A=F_B$ on the whole sphere by continuity. Conversely that equality implies $W=0$ near infinity by Rellich and throughout $E$ by continuation, so $L_A=0$ for every constant phase on every such patch. One can also see the last implication from the spherical harmonic coefficients in the exterior of a large ball: outgoing coefficients are multiples of $h_l^{(1)}(Kr)$ and their leading far-field factors are nonzero.

If $|A\triangle MA|>0$, one successful patch therefore yields a counterexample. No symmetry in $y$ is needed. Only with an extra suitable symmetry (in particular $JA=A$ for $J(x,y,z)=(x,-y,z)$) does $MA=MJA$ give a half turn. The same argument on a hidden disk stops at the real projection in its own connected component. There is no outgoing end there. The comparisons use neither the envelope solution nor a mixed half-space solution with Neumann data stipulated on the test plane. The latter would give a spurious success identically.

At a transverse exposed intersection, continuity from $E$ gives one common gradient. The whole-wall zero of each smooth total makes this gradient orthogonal to both tangent planes, hence zero. Both real components of the physical pressure there must vanish. Taking a phase to kill its real component alone does not rectify a nonzero pressure. At a nonempty open subdomain of either own fluid the two quadratures of the true total are real-linearly independent. A nonzero real combination otherwise vanishes throughout the own exterior by continuation. This is impossible on a ray to infinity parallel to the incident direction, since the corresponding sinusoid of amplitude greater than zero cannot be $O(r^{-1})$.

For physical $k,d$ put $s=K/k$, choose $P\in SO(3)$ with $Pe_z=d$, and use $sP A,sP B$. Composition with $P^\top X/s$ gives the actual fields, still with unit incident coefficient. Substitution in FF4 gives $s F(P^\top\omega)$. The projected derivative in direction $Pe_x$ acquires factor $s^{-1}$. All smoothness, connectivity, visibility, and inequalities of positive volume difference persist.


**sector.md**

# An all-length sector and a uniform budget for the actual data

We use the conventions of mirror.md. For this calculation $K=\kappa=1$, $b>0$, $v=u_x$, $a(u)=b\exp(v+v^2 h(u))$, $|h|\le1$ (strict inequality for the ordered template including poles). Take $P=b e_z$, $e=\cos\lambda\,e_z+\sin\lambda\,e_y$, $|\lambda|\le\pi/12$. We can rotate $P,e$ together in the mirror, leaving the physical incidence fixed. All the estimates concern one physical solution at a time.

## The body and the cone

The solid is positive radial with $b e^{-2}\le a\le b e^2$, so it and its own exterior are path connected and its whole wall is a smooth embedded sphere bounding the solid on one side. At $v>0$,
$$
 \log\frac{a(u)}{a(Mu)}\ge 2v(1-v).
$$
The ratio is strictly greater than one at $v=1$ too for $\|h\|_\infty<1$. Thus the two walls meet only at the indicated circle, the common exterior is radial outside their maximum and is connected, and the two open differences are connected bands, each diffeomorphic to an open hemisphere times $(0,1)$ under strict ordering. The symmetric difference has volume at least
$$
 v_0=\frac{2\pi b^3 e^{-6}}3(e^{9/8}-1)
$$
by integrating the radius cubes on $1/4\le v\le3/4$ and its mirror. Here that half-band has area $\pi$. At $P$ the tangent equation is $t=x$ in the coordinates of the prompt. All the tested points over $t>0$ lie on the visible mirror outside the circle. Spherical graphs in this class obeying $\|h\|_\infty\le 1-\epsilon$ and $\|h\|_{C^r}\le H_r$ for each $r$ with fixed finite bounds form a compact set for smooth convergence, by diagonal Arzelà–Ascoli. Any further closed constraints preserve compactness. This specifies a possible budget before any iteration, not a claim that relevant shapes fit every choice of bounds.

Here the angle alone would give only a local sector. In fact for every $u_0>0$ the entire closed cylinder
$$
 P+(u_0+\sigma)e+V,\qquad |\sigma|\le u_0/200,\quad V\perp e,\quad |V|\le0.59u_0
$$
lies outside both solids. Indeed write $Y$ for this point, $r=|Y|$, $V=V_xe_x+V_\parallel(-\sin\lambda\,e_z+\cos\lambda\,e_y)$. We have $r\ge b\cos\lambda+0.995u_0$ and
$$
\begin{split}
 r\log(r/b)&\ge r-b\ge 0.995u_0\cos\lambda-|\sin\lambda||V_\parallel|,\\
 r\log(a(Y/r)/b)&\le (1+0.59/0.995)|V_x|.
\end{split}
$$
The second bound holds also for the reflection. The strict inequality
$0.59\sqrt{(1+0.59/0.995)^2+\sin^2(\pi/12)}<0.995\cos(\pi/12)$ proves the assertion.

## Complex radius

For $z=u_0+i\zeta$ with $|\zeta|\le u_0/\sqrt3$, put
$$
 Q=(P+ze-Y)\cdot(P+ze-Y)=(H+i\zeta)^2+\ell^2
$$
using a bilinear dot and the axial and orthogonal components $H,\ell$ (the latter a length) of $P+u_0 e-Y$, $Y$ any real point of the wall. The cylinder excludes $H=0,\ell\le|\zeta|$, so $Q$ avoids $(-\infty,0]$. Also
$$
 |Q|=\sqrt{H^2+(\ell-|\zeta|)^2}\sqrt{H^2+(\ell+|\zeta|)^2}\ \ge (u_0/200)^2.
$$
Indeed either $|H|>u_0/200$ or $\ell>0.59u_0$. For the principal $R=\sqrt Q$, $|\Im R|\le|\zeta|$ follows from $|Q|\le H^2+\ell^2+\zeta^2$. Moreover $|P+u_0e-Y|\le|R|+|\zeta|$ by taking real parts, so $|Y_x|\le (1+200/\sqrt3)|R|$.

Write $q=\partial_\nu U_A$ with $\nu$ pointing into the fluid. Extension by zero into the body has distributional Helmholtz source $q\,dS$ by Green's formula, so
$$
 U_A=p-\int_{\partial A}\frac{e^{iR}}{4\pi R}q(Y)\,dS_Y
$$
in the fluid with real distance $R$. Here and below we use the uniqueness of an entire outgoing homogeneous wave (Green flux and Rellich). The plane contributes zero to $\partial_x$. With the complex $R$ above the absolute derivative kernel is at most
$$
 (1+200/\sqrt3)\frac{e^{|\zeta|}}{4\pi}(|R|^{-2}+|R|^{-1}).
$$
Compact interior subsets allow holomorphic integration. Put $a_1(z)=\partial_x U_A(P+ze)$ using this continuation, and
$$
 f_e(z)=\tfrac12(\eta a_1(z)+\overline{\eta a_1(\bar z)}).
$$
This is holomorphic, with the required real values. With the right half-plane principal cube root and $\tau(w)=1/(D+w^{1/3})$, any $D>0$ works here. We fix $D=1/4$ for the initial graph experiment. Since $|\zeta|\le1/(2D)$, $u_0\ge\sqrt3|\tau|/2$, $|\tau|^{-1}\le D+|w|^{1/3}$ and $|1+w|\ge\max(1,|w|)$, we have
$$
 \left\|g_e=\frac{f_e(\tau(w))}{1+w}\right\|_\infty
 \le C_{\rm ker}\|q\|_{L^1},\quad
 C_{\rm ker}=(1+200/\sqrt3)\frac{e^{1/(2D)}}{4\pi}
 \left[\left(\frac{400(D+1)}{\sqrt3}\right)^2+\frac{400(D+1)}{\sqrt3}\right]. \tag{S}
$$
For a general transverse wall at this angle only the small-radius version is asserted. Uniform $C^2$ charts with a common housing free from other sheets give a cylinder of axial and radial sizes $u_0/200,0.59u_0$ as above for sufficiently small $u_0$, since even the worst tangent plane clearance divided by $u_0$ is at least
$(0.995\cos\lambda-0.59\sqrt{1+\sin^2\lambda})/\sqrt2>0$.
Then take $1/D$ smaller than that chart scale. Change the schedule explicitly if changing $D$. No critical angle for an oblique ray has been used.

## Flux bound with no inverse discretization

One explicit (large) choice uniform even at internal resonances is as follows. Put $R_0=b e^2+1$, $T=R_0+1$, choose radial $\chi=1$ below $R_0$, zero above $T$, with cubic $1-3s^2+2s^3$, $s=r-R_0$, in between. Set $V=U_A-p+\chi p$, so $(\Delta+1)V=F=(\Delta\chi)p+2\nabla\chi\cdot\nabla p$, $\|F\|_2\le(9+3/R_0)(4\pi(T^3-R_0^3)/3)^{1/2}$. Test with
$$
 \mathcal M V=X\cdot\nabla V+(1-i\max(|X|,T))V .
$$
The divergence of $2\Re(\overline{\mathcal M V}\nabla V)+X(|V|^2-|\nabla V|^2)$ equals $2\Re(\overline{\mathcal M V} F)$ plus $|\nabla V|^2+|V|^2$ inside $T$, and $|\nabla V-i\hat X V|^2$ outside. This follows by the product rule, integrating piecewise across the two spheres where the field and first derivatives are continuous. The flux at infinity vanishes since $\partial_r V-iV,\nabla_{\tan}V=O(r^{-2})$, $\Re(\bar V\partial_r V)=O(r^{-3})$. The inner flux density is $-(X\cdot\nu)|q|^2$. Bounding the forcing by $2(2T+1)\|F\|_2$ times the interior energy square root and completing the square gives
$$
 \int_{\partial A}(X\cdot\nu)|q|^2\le(2T+1)^2\|F\|_2^2,\qquad
 \|q\|_1\le (2T+1)\|F\|_2
 \left(\int_{S^2}a(1+|\nabla_{S^2}\log a|^2)\,d\omega\right)^{1/2}.
$$
The last formula uses $dS/(X\cdot\nu)=a(1+|\nabla\log a|^2)\,d\omega$. Only a first derivative bound enters the latter constant.

## Physical continuity and the nested quantifier

Here are the analytic facts about changing the solid used below. On any fixed smooth member cut the exterior at a larger fixed sphere. Impose the exact outgoing Dirichlet-to-Neumann condition on the scattered part there. The spherical harmonic multipliers of the condition are $K(h_l^{(1)})'(KR)/h_l^{(1)}(KR)$, well-defined by the Wronskian, with positive imaginary part and equal to $-(l+1)/R+O(1)$ at high angular order by the fixed-argument Hankel expansion. Thus the $H^1$ variational form on the truncated domain, constrained by zero inner trace, is coercive up to compact terms (compact volume and boundary $L^2$ embeddings). Its homogeneous kernel vanishes by the imaginary part, outgoing extension and continuation. Fredholm inversion therefore applies. Small smooth changes are pulled back by a smooth near-identity diffeomorphism, equal to the identity away from the wall, obtained in a tubular collar by extending the normal graph change with a cutoff. The forms then converge in norm, and the inverse persists by Neumann series. Interior and smooth-boundary elliptic regularity give smooth convergence on smaller charts after pullback, by bootstrapping the difference equation with coefficients converging at every order. The same argument gives smooth dependence to any fixed finite order in smooth parameters, and analytic dependence in analytic parameters with fixed smooth spatial charts and an analytic family of pullback coefficients. Observations on a fixed exterior compact set may use pullbacks equal to the identity there. This also gives uniform bounds at any fixed order over a compact family. These facts require no simplicity condition for a bounded complementary spectrum.

For $j=2^m(2r-1)$ use the prescribed ray $\lambda_m=\pi/[12(m+1)]$, endpoints $\tau(2j),\tau(2j+1)$. Suppose that in **one** such compact class the simultaneous sign requirements up to $N$ are met for unbounded $N$. Pass to a single smoothly convergent subsequence. At each fixed $j$ the product of the two readings is continuous, hence nonpositive in the limit. This still works with violations whose positive parts tend to zero for each fixed $j$. By the intermediate value theorem each such interval gives one real zero $\xi_j\in[2j,2j+1]$ in the half-plane variable of that ray. These intervals are disjoint.

For a bounded holomorphic function $g$ on the right half-plane and any finite selection of distinct real zeros $\xi>0$,
$$
 |g(w)|\le\|g\|_\infty\prod_{\xi}\left|\frac{w-\xi}{w+\xi}\right|.
$$
Map the half-plane to a disk. Each factor has modulus tending to one uniformly towards the disk boundary. Divide by the finite product, remove the singularities, use the maximum principle on concentric disks and pass to the limit. For any fixed $w$ in the half-plane,
$$
 1-\left|\frac{w-\xi}{w+\xi}\right|^2=\frac{4\xi\Re w}{|w+\xi|^2}.
$$
Thus divergence of $\sum 1/j$ for that ray forces vanishing identically. It diverges on each prescribed class at fixed $m$. At $w=1$ the factor is bounded by $j/(j+1)$. With $c\le |g(1)|$, $C\ge\|g\|_\infty$ and $c>0$, a successful set on this ray must satisfy $\sum\log(1+1/j)\le\log(C/c)$.

Consequently in the limit the actual real projection vanishes on every specified ray. For each sufficiently small fixed positive length it is real analytic in the mirror angle on a common open interval containing the angles and their interior limit. It vanishes on that interval by analytic uniqueness, giving a visible open patch. Apply mirror.md. Conversely any exact mirror match in this class satisfies all the rows using just itself. No sign gap at a row is propagated into the limit. A finite set of initial omissions changes nothing. Different shape budgets for different $N$, or successes on moving rows with no limit condition at fixed $j$, would not give this conclusion.



**illumination.md**


# Finite simultaneous control by reflecting plates and a single plane

This auxiliary construction is for a *finite start* of the induction. The only incident field on any actual material is $p=e^{iz}$. The plane superpositions below describe a limit on a fixed compact set. They are never used as incident data on a final body. The limiting ideal plates will be thickened and joined at fixed positive dimensions before any infinite iteration. The starting idea of focusing with a single tilted disk came from the spectrum subproblem. Here we use weak demodulation to treat a finite array, including all multiple scattering. We work with $K=1$, $d=e_z$, $M(x,y,z)=(-x,y,z)$ and fix a point $P$ on the mirror.

## Finite controls needed

Take a fixed smooth compact receiver solid $C$ with connected exterior and closed boundary. Allow $C$ to depend smoothly on parameters in a sufficiently small closed box by smooth diffeomorphisms supported in a fixed ball. The field to be observed is the total field of this receiver inside a second fixed ball, with both balls initially far from the plates. We want to set, jointly,

* any finite jet of its complex physical pressure at $P\in\partial C$ in surface coordinates (the receiver chart there is fixed),
* finitely many values of $\partial_x U$ at distinct fixed fluid points, and optionally finitely many pressure jets at other distinct fixed wall points.

The plane responses of the central receiver alone for illuminations $e^{i\ell\cdot (X-P)}$ span this complex coordinate space even when $\ell$ ranges only over an open cap. Here jet coordinates are derivatives of the scalar normal trace in two wall coordinates, with no repetitions. We give details to avoid a spectral assumption on $C$. A complex annihilator gives a wall distribution $T$ and first derivatives of point masses $D$ at the exterior observation points (signed so that pairing with a field gives the claimed functional). Let $Z$ be outgoing with $(\Delta+1) Z=-D$ and exterior Dirichlet trace $T$. This is the free convolution $\Phi*D$, $\Phi=e^{i|X|}/(4\pi |X|)$, plus the solution for the residual Dirichlet trace. For smooth data, Green's formula and the scattered plane give
$$
 F_Z(-\ell)=\langle T,\partial_\nu U_\ell\rangle+\langle D,U_\ell\rangle
$$
for incidence $e^{i\ell\cdot X}$, where $\nu$ points from the solid into the fluid and the products are bilinear. Indeed the far field due to a homogeneous exterior solution with boundary data $T$ is $\int(T\partial_\nu p_\ell-p_\ell\partial_\nu Z)$, and the outgoing correction to $p_\ell$ removes the second term. For a dipole source, applying the exterior Green formula to that correction gives the additional evaluation of the scattered part, with the same sign as the free dipole term. Translation of the incident phase only multiplies each column by a nonzero factor.

For clarity about distributional data, one may construct the homogeneous solution by transposition. For a test function $f$ smooth with bounded support up to the wall, solve $-(\Delta+1)Y_f=f$, zero wall and outgoing. The cut-ball variational construction in sector.md and local elliptic estimates bound every fixed wall derivative of $\partial_\nu Y_f$ by finitely many norms of $f$. Define the solution paired with $f$ by $\langle T,\partial_\nu Y_f\rangle$. For smooth $T$ this is exactly Green's formula. Smooth approximations converging to $T$ in a sufficiently negative Sobolev space therefore give distributional convergence up to the boundary, smooth interior convergence by elliptic estimates, and convergence of outgoing fields off an enclosing sphere by the exterior representation. If the resulting homogeneous solution is zero in the open fluid, then $T=0$. In fact for any smooth wall test $g$ construct a smooth compactly supported $Y$ in the closed fluid with zero trace, normal derivative $g$, and $(\Delta+1)Y$ flat on the wall. The normal Taylor coefficients follow successively from the equation, and Borel extension with a collar cutoff realizes them. Its forcing is approximable in every finite smooth norm by tests supported in the open fluid, simply cutting it off in a shrinking collar. Hence $\langle T,g\rangle=0$. This argument suffices also with the smooth trace of $\Phi*D$ subtracted.

A zero pairing on a cap gives zero far field by real analyticity, then zero field off the observation points by Rellich and continuation. The distinct dipole singularities cannot be removable unless every coefficient vanishes. Now $T=0$ as just proved. This proves the span assertion, with complex coefficients. The same proof permits value observations with independent monopole coefficients. All the smooth receiver responses vary smoothly in the parameters near the reference solid.

## A planar estimate with its proof

Use a planar ellipse of the form $c+l\mathcal E$, with $l=\sqrt{L}$ large, and $\mathcal E$ a fixed bounded open ellipse in a two-plane. Translation identifies the plane with $\mathbb R^2$. The single-layer trace is convolution with the restriction of $\Phi$ and has Fourier multiplier
$$
 \sigma(\xi)=\frac{i}{2\sqrt{1-|\xi|^2}},\qquad
 \sqrt{1-|\xi|^2}=i\sqrt{|\xi|^2-1}\quad(|\xi|>1).
$$
Indeed damping by replacing 1 by $1+i\epsilon$ in the wave number, the Fourier transform in the plane reduces the equation for the fundamental solution to a one-dimensional ODE with derivative jump $-1$ and decaying branches. The limit follows by local integrability of the square-root singularity and rapid decay of the test transforms. Use the unitary Fourier transform for Plancherel, with phase $-i \xi\cdot X$.

Use the closure of test densities compactly supported in the open ellipse, with energy norm squared
$$
 \|b\|_{\mathcal S}^2=\int |\sigma|\,|\widehat b|^2.
$$
It controls the ambient $H^{-1/2}$ norm with an absolute constant. For any fixed finite ellipse it is equivalent to that norm on the closure: at bounded frequencies the Fourier transform is controlled by testing against a smooth cutoff times an exponential over the support, and at high frequencies the weights are comparable. The form with multiplier $\sigma$ has real part after rotation by $e^{-i\pi/4}$ equal to the squared norm divided by $\sqrt2$. Thus the single-layer trace equation $S b=-f$ is invertible in this space by Lax–Milgram. Its field is the outgoing potential with density $b$ and trace $-f$ on the ellipse. To see the field interpretation, the sheet distribution is locally $H^{-1}$ by the trace inequality. Convolution gives a locally $H^1$ field by elliptic regularity (equivalently subtract the Yukawa kernel to bound the local singular part), and smooth density approximation gives the trace form above. There is no boundary condition beyond the rim. For a fixed smooth density or distribution in this space the field is outgoing by the free-space formula outside a large ball. For the variational interpretation at a rim, see the thickening argument below.

Let the prescribed incoming trace on the plate be
$$
 f(c+lZ)=e^{il\beta\cdot Z}a_l(Z),\qquad |\beta|\le1,
$$
where $\beta$ is tangential, and $a_l$ belongs to a precompact smooth family on a fixed neighborhood of $\overline{\mathcal E}$. A smoothly extended and cut-off test has ambient $H^1$ norm at most $C l$, so $\|b\|_{\mathcal S}\le C l$. For each fixed $|\gamma|<1$ in the plane and smooth test $B$ on a neighborhood of that ellipse, as $l\to\infty$,
$$
 l^{-2}\left\langle b(c+Y), e^{-i\gamma\cdot Y}B(Y/l)\right\rangle
 =-\mathbf1_{\gamma=\beta}\,\sigma(\gamma)^{-1}
   \int_{\mathcal E} a_l(Z)B(Z)\,dZ+o(1).                      \tag{I1}
$$
The error is uniform for precompact smooth families of amplitudes and tests. We use a bilinear pairing with the displayed negative exponential.

Here are the details. For a fixed ambient smooth compactly supported $B$, the left-hand side is bounded in absolute value in the limit by $C\|B\|_2$, since $l^{-1}$ times the $H^1$ norm of its modulated rescaling approaches $(1+|\gamma|^2)^{1/2}\|B\|_2$. It is also bounded uniformly by $C\|B\|_{H^1}$. Every distributional limit is thus $L^2$ supported on the closed ellipse, with no rim mass. For $B$ supported strictly inside, test the equation with this modulated function and replace the multiplier of the density by $\sigma(\gamma)$. The error is at most $\|b\|_{\mathcal S}/l$ times
$$
 \left(\int_{\mathbb R^2}
 \frac{|\sigma(\gamma+\xi/l)-\sigma(\gamma)|^2}{|\sigma(\gamma+\xi/l)|}
 |\widehat{\overline B}(\xi)|^2\,d\xi\right)^{1/2}.
$$
This tends to zero. Near $\gamma$ use smoothness and dominated convergence. Outside a fixed smaller neighborhood, bound the quotient by $2|\sigma|+2|\sigma(\gamma)|^2/|\sigma|$, rescale, and use rapid decay against the locally integrable singularity and at most linear growth at infinity. The incoming term tends to zero for $\beta\ne\gamma$ by integration by parts, and otherwise gives the displayed integral. Density and the lack of rim mass prove (I1). Precompactness proves the uniform version by subsequences. The argument also applies to finite sums of the indicated carriers. It requires nongrazing for the tested outgoing direction only.

## Arrangement and two transfers

Choose finitely many distinct $\omega_j$ in an open cap inside $\{\omega_x>0\}$, and write $\ell_j=-\omega_j$, $n_j=(d+\omega_j)/|d+\omega_j|$, $\mu_j=n_j\cdot d=n_j\cdot\omega_j>0$. With scalar controls $\delta_j$ in fixed bounded intervals, take
$$
 c_j=P+(L+\delta_j)\omega_j,\qquad
 \mathcal E_j=\{Z\perp n_j:|\Pi_{\omega_j^\perp}Z|^2<2\alpha_j\},\qquad
 0<\alpha_j\le\pi .
$$
All plates have the same scale $l=\sqrt L$. Use the generic conditions below. At plate $j$ allow outgoing unit directions
$$
 b_{j0}=-\omega_j,\qquad b_{jk}=(\omega_k-\omega_j)/|\omega_k-\omega_j|,\quad k\ne j,\ k\ne0 .
$$
All are nongrazing. The tangent projection of any $b_{jk}$, $k\ne0$, differs from the tangent projection of $d$. The tangent projection of any $b_{jk}$ (including $k=0$) differs from that of any incoming $-b_{ji}$, $i\ne0,j$. These conditions hold on an open dense set of the finite tuples. For fixed $\omega_j$, varying a different direction varies the chord direction over an open part of the sphere, and equality of projections to a fixed plane has at most two preimages on the sphere. For the return $k=i$ the excluded equality requires the chord normal to the plane. These are proper closed exceptional sets away from collisions. The conditions are compatible with arbitrarily small perturbations of any prescribed finite list, including repetitions. We can also require that the direction from plate $i$ to the mirror of the center of plate $j$ in scaled coordinates,
$$
 \frac{M\omega_j-\omega_i}{|M\omega_j-\omega_i|},
$$
be nongrazing and have different tangential projection from $d$ at $i$. For $i=j$ this direction is $-e_x$ and is nongrazing. The possible equal projection would require $\omega_j=e_x$ or $d=-e_x$, both avoided. For different indices the same varying-direction argument applies.

Use the maximum of $l^{-1}\|b_j\|_{\mathcal S}$ as the array norm. A density bounded in this norm sends to another plate an incident wave of the form used in (I1), with carrier the tangential projection of the chord direction **at the receiving plate**. Its envelope is uniformly bounded with all derivatives on a fixed larger ellipse. Indeed, with $\Delta=\omega_k-\omega_j$, $b=\Delta/|\Delta|$ and $Z,W$ in fixed bounded sets, expand the distance as
$$
 |c_k+lZ-c_j-lW|
  =L|\Delta|+l b\cdot(Z-W)+ b\cdot(\delta_k\omega_k-\delta_j\omega_j)
  +\frac{|\Pi_{b^\perp}(Z-W)|^2}{2|\Delta|}+O(l^{-1}).
$$
All fixed-order derivatives in $Z,W,\delta$ obey that remainder on bounded sets. Thus after factoring the receiving carrier, the pairing defining the envelope has exactly the test form in (I1), including the normalization $L^{-1}=l^{-2}$, with smooth bounded test factors; the ambient $H^1$ test estimate is enough for boundedness. The same holds for a compact receiver with carrier $e^{-i\omega_j\cdot (X-P)}$ and no spatial rescaling of $X$. Here the quadratic term uses just $W$. All finite derivatives in the observation variables are controlled.

Let $T$ be the operator sending the array of densities to the array of responses to the other plates, using the inverse isolated equations with the negative incident sign. It is bounded independently of $L$. Moreover $\|T^2\|\to0$. Indeed the intermediate density is driven by a finite sum of chord carriers with precompact envelopes. By (I1) its contribution to the next incident trace has envelope tending to zero in any fixed smooth norm, since every incoming-outgoing pairing at the intermediate plate has different tangential projections. The conclusion is uniform under a bounded sequence of starting densities, by the derivative bounds just proved and compactness. Applying the inverse once more proves the claim. Hence $I-T$ has uniformly bounded inverse for large $L$ by $(I+T)(I-T^2)^{-1}$.

Let $a$ denote the isolated responses to $p$. Then $Ta=o(1)$ in array norm by the unequal projections of $d$ and the interplate directions. The exact array response to $p$ differs from $a$ by $o(1)$. All these estimates, including the $o(1)$ assertions about $T^2$ and $Ta$, hold with one parameter derivative in $\delta$. Indeed differentiated interplate kernels have the same carriers and bounded smooth amplitudes because only the $O(1)$ shifts are differentiated; the isolated inverse on the translated reference plane is independent of the shifts. Apply (I1) separately to each differentiated term. These arguments prove array inversion, without neglecting the return to an earlier plate.

## Exact feedback with the receiver

On fixed observation balls, the contribution of isolated plate $j$ is, with all fixed smooth norms and one shift derivative,
$$
 e^{id\cdot P+i(L+\delta_j)(1+d\cdot\omega_j)}
       (e^{i\alpha_j}-1)e^{-i\omega_j\cdot(X-P)}+o(1).             \tag{I2}
$$
Indeed the test direction at the plate is now $-\omega_j$, with the same tangent projection as $d$. The factor in (I1) is $-\sigma^{-1}=2i\mu_j$. Projection of the ellipse to the perpendicular disk has area Jacobian $\mu_j$. The remaining integral including the outgoing normalization is
$$
 \frac{2i\mu_j}{4\pi\mu_j}\int_{|Y|^2<2\alpha_j}
        e^{i|Y|^2/2}\,dY=e^{i\alpha_j}-1.
$$
In particular the shift derivative of its coefficient is that coefficient times $i(1+d\cdot\omega_j)$. The sign corresponds to sound-soft reflection.

An array of bounded norm sends a bounded smooth incident field into the central ball. The central receiver sends its response back with array norm $O(L^{-1})$. In fact its outgoing scattered field and first derivatives on the distant plates have pointwise size $O(L^{-1})$ times the norm of the incoming field on a fixed larger ball by the bounded-domain inverse and Green representation on a surrounding sphere. Testing the smoothly cut-off incoming trace on each plate costs only $O(l/L)$ in $H^1$. These estimates include first shape or shift derivatives, by the smooth inverse for the central solid and the uniform kernel bounds. Consequently the array equation with this feedback is a norm-small perturbation of $I-T$ and remains uniformly invertible. The feedback from the direct receiver response to $p$ has the same order. Its total density array still differs from $a$ by $o(1)$, including one parameter derivative. By construction the superposed field is a genuine outgoing correction with zero trace on the receiver and the plates. These calculations also show the central incident field is $p$ plus the sum in (I2) up to $o(1)$, with the same convergence of all the finite central observations, after the response of the central solid is taken. At the mirror of a plate center the true total has modulus $1+o(1)$: the receiver contribution is $O(L^{-1})$, the isolated array contributions are $o(1)$ by the additional generic direction conditions in (I1), and the error in array norm is $o(1)$. This is a separate test of the field, far from the illuminated receiver.

## Choosing the finite controls

Select a complex basis of the target columns in the open illumination cap by the span argument. First allow repeated directions in the **algebraic** superposition. Express the desired target minus the direct response to $p$ in this basis. Split each coefficient into a finite sum of complex numbers of modulus at most two and nonzero, and add cancelling pairs in both real and imaginary directions. Each number is the coefficient in (I2) for some $0<\alpha_j\le\pi$ and some shift modulo $2\pi/(1+d\cdot\omega_j)$. The phase derivatives of two such cancelling groups per direction give full real rank. This algebraic control does not require bounding the number of plates uniformly for all possible targets. Now perturb directions to meet all the generic conditions. Keep the phase at the center of each control interval equal to its previous value by a bounded choice of the central shift depending on $L$, using the new period. In relative shift variables the limiting finite-dimensional system is a small $C^1$ perturbation of the full-rank system. For any sufficiently large fixed $L$ the true receiver and plate system has the same property by (I2) and feedback. One may append independent real equations on the central geometry whose Jacobian in central shape parameters is invertible in the limit, provided their values and first derivatives converge there and they have zero limiting derivative in the shifts. The block derivative is triangular, with no restriction on the feedback of the central shape into the field observations.

In this and subsequent uses, finite-dimensional persistence at an invertible zero follows as follows. Fix an invertible square minor $J$, fixing other parameters at their reference values. On a sufficiently small closed ball around the zero the derivative multiplied by $J^{-1}$ differs from the identity by at most $1/4$. Under sufficiently small $C^1$ perturbations the difference is at most $1/2$ and the new center defect multiplied by $J^{-1}$ is less than half the radius. Subtracting the preconditioned map from the identity gives a self-map contraction with a regular zero. Thus all the nonzero small tolerances above can be chosen *before* choosing a final positive thickness. This argument is for a fixed finite system only.


**receiver.md**

# A right-angle receiver, the complete eigenspace and a physical finite start

We keep $M(x,y,z)=(-x,y,z)$ and $p=e^{iz}$ with $\eta=1$. Here $b$ will be chosen once by a spectral scaling. The new schedule will use $P=(0,0,b)$, $e_s=e_y$, $e_t=e_z$ and a fixed sufficiently large $D$. This separate test is not the $b=4$ computation.

## The central receiver

Start with a unit crossing circle and a positive radial graph $r=\exp(v+v^2 h(v))$, $v=u_x$, with $\|h\|_\infty<1$ and with $r=(1-v)^{-1}$ near zero. This is possible by cutting off the smooth remainder $[-\log(1-v)-v]/v^2$ there. Thus near the seam $r-X_x=1$, a paraboloid. Arbitrary small smooth axial perturbations of the protruding positive side away from the seam are allowed. Write $C$ for this receiver, $Q=MC\setminus\overline C$ for the negative-side room. The room is connected, Lipschitz with a transverse right-angle rim, and has smooth wall elsewhere, including its two axis poles. See sector.md for the elementary ordering argument. On a true mirror match $U_C|_Q$ would vanish at its whole boundary: the inner face has the original condition and the outer face is adjacent to the connected common exterior. It belongs to $H^1_0(Q)$ by the trace theorem. Its two real components are linearly independent by mirror.md, so a double or higher Dirichlet eigenvalue at one is necessary. The same argument applies after the positive-side additions below since the common exterior remains connected.

There is a choice of the axial shape for which the first eigenvalue in azimuth $m=1$ (angle around the $x$ axis) has real multiplicity exactly two in the **full** room, separated from every other eigenvalue. Indeed in the meridian the form for $m\ge0$ has weight $\rho=(y^2+z^2)^{1/2}$ and potential $m^2/\rho^2$. Take the actual Fourier subspaces in $H^1_0(Q)$, including regularity at the axis. For $m\ge1$ the form domains for their radial factors agree: finite angular energy permits cutting off near $\rho=0$ at vanishing cost by the bound on $\int |f|^2/\rho$. Interior smooth functions away from that axis are a common core. Their ground levels increase strictly with $m\ge1$, since $\rho$ is bounded above. The meridian ground state is simple and positive there. Taking absolute value preserves its Rayleigh quotient, and the interior strong maximum principle gives strict positivity on the connected open meridian. A real ground state changing sign is therefore impossible, giving simplicity by orthogonality. Only $m=0$ can coincide.

Here is a way to remove even a multiple accidental coincidence with $m=0$. Use an outward axial bump on the outer cap of the room near its axis pole (induced from the protruding part of $C$). Let its speed there be $\chi(\rho/\delta)$ for a fixed smooth nonnegative cutoff, constant one near zero and supported below one. The first variation matrix on a normalized real eigenspace is
$$
 -\int h_{\rm out}\,\partial_n \phi_i\,\partial_n\phi_j\,dS .
$$
For use also below, this formula follows by pulling the Dirichlet energy and mass forms back under the moving diffeomorphism. Their difference at the eigenvalue differentiates to the integral of
$$
 (\operatorname{div}X)(\nabla\phi_i\cdot\nabla\phi_j-\lambda\phi_i\phi_j)
 -\nabla\phi_i\cdot(DX+DX^\top)\nabla\phi_j .
$$
Integrating the divergence of $X(\nabla\phi_i\cdot\nabla\phi_j-\lambda\phi_i\phi_j)
 -(X\cdot\nabla\phi_i)\nabla\phi_j-(X\cdot\nabla\phi_j)\nabla\phi_i$ gives the formula, as the motion is supported off the rim. A separated cluster is followed by the finite-rank contour projection of the pulled-back Dirichlet resolvent, smooth by inversion of the coercive shifted form and its resolvent on a fixed contour. Project the initial real basis and orthonormalize with the varying mass Gram matrix. On this space the derivative of the energy matrix is exactly the preceding form difference by differentiating the normalization. This proves the splitting formula (the eigenvalue slopes are the eigenvalues of the derivative matrix by the finite matrix norm estimate).

For $m=0$ the wall derivatives are constant plus $O(\rho^2)$ at the pole by smoothness and axial symmetry. Thus at most one magnitude of the negative bump matrix is of order $\delta^2$, all others are $O(\delta^6)$ by restricting to the kernel of evaluation of that constant. If the evaluation is nonzero, the largest magnitude is bounded above and below by positive multiples of $\delta^2$, by testing any eigenvector with nonzero value of that functional. For $m=1$ the normal slope has the nonzero leading form $a\rho\cos\phi$ or $a\rho\sin\phi$ at the pole. To justify nonvanishing, divide the positive meridian factor by $\rho$ and use
$$
 (\partial_x^2+\partial_\rho^2+3\rho^{-1}\partial_\rho+\lambda)(f/\rho)=0.
$$
The quotient is smooth even in $\rho$ up to this wall in the five-dimensional rotational lift. This follows by taking a smooth extension near the pole and projecting to angular order one, then Taylor expanding in $y,z$ to arbitrary order: only $\rho$ times even powers remain, with smooth remainders at every fixed derivative order. The meridian wall is a smooth graph in $\rho^2$ at the pole. The quotient is positive inside off axis, hence strictly positive inside also on axis by the strong minimum principle for a nonnegative superharmonic solution. Its outward derivative at the pole is nonzero by the interior-ball Hopf lemma. Consequently the common $m=1$ variation has magnitude comparable with $\delta^4$. Choose $\delta$ small and then a small nonzero bump magnitude. This separates $m=0$ without splitting the two angular partners. Scaling all lengths by $b=\sqrt{\lambda_1}$, where $\lambda_1$ is the selected post-bump $m=1$ level, puts that level exactly at one. We now fix the circle, point and axes.

There are three further real shape parameters on the protruding face, off the rim, giving a nonsingular derivative onto the three independent entries of the symmetric $2$ by $2$ matrix minus the identity. Take bumps close to points of a common nonpolar latitude with azimuths $0,\pi/4,\pi/2$, where the meridian normal derivative is nonzero by Hopf's lemma. The outer products of $(\cos\phi,\sin\phi)$ span the symmetric matrices for these angles. The same holds for the integrals of sufficiently concentrated smooth bumps. Reserve a separate attachment disk. This sets up full spectral control including splitting. Neither an isolated pair of trial vectors nor a Rayleigh approximation substitutes for the contour projection.

## Legal thickening and simultaneous calibration

Choose $D$ once, large enough for the common tilted-ray cylinder and for all measurements to remain in a protected chart outside the receiver; here $D$ is independent of the positions of the distant plates. Choose a finite prefix of the specified sample pairs. Calibrate, for example, both components of $\partial_x U$ at every minus endpoint in that prefix, setting them to zero. We can also require any fixed finite list of the *other* real readings at distinct fixed points. The requisite independence is proved in illumination.md. Prescribe the following complex jet in physical orthonormal coordinates on the tangent plane of the receiver:
$$
 N=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2,\qquad s=y,\qquad
 q(0)=0,\quad \partial_u q(0)=1+i,\quad \partial_s q(0)=0.          \tag{R1}
$$
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. The relevant finite prescription will be specified in §1 of sharp-close.md. Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

Take the finitely many plates at sufficiently large **fixed** $L$. The positive-side plates lie strictly on $x>0$ and outside the receiver. Join them to the positive protruding face by a finite smooth embedded tree of thin solid tubes there, avoiding the measurement chart, the three control patches at the initial design, and the opposite solid. For example take one trunk exiting from the positive $x$ pole and branches ending at interior points of the plate faces away from their centers. The ray out from the pole has space to turn before reaching any plate. The complement of finitely many disjoint flat disks in that half-space outside a large ball is path connected by detours around the rims, and the finitely many arcs can be separated by small perturbations. Use new attachment points at distinct regular disks of the trunk or replace branch nodes by small rounded hubs. Smoothly thicken each ellipse and round the joins in shrinking neighborhoods. The thickening can be nested between its closed plate and an arbitrarily small neighborhood, by using a smooth rounded slab that contains the plate and smoothing tube unions outwards. The material then contains the receiver. Each tube attaches two different ball-like pieces along end disks. Iterating along a tree leaves a smooth ball-like material with connected boundary. Reflect this entire construction to get the other solid. At the positive additions the original positive-side ordering is preserved. The common exterior is connected: the initial radial union is ball-like with a Lipschitz edge, and the new disjoint trees attach to it only by disks, so the boundary of the union remains one embedded topological sphere with a collar on each side. Equivalently one can reroute exterior paths around each attached ball-like piece along that part of its outer collar separate from the original wall. Likewise the room acquires connected negative-side appendages through attachments on its outer face. There is no hidden component. Smooth small control motions are realized by ambient diffeomorphisms, translating each plate in its own neighborhood, supported in the positive half-space away from the rim and from the reflected solid, and separately moving the receiver patches. At fixed $L$ these maps may be chosen independent of thickness. They transport the rounded connections too.

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

For the room, extend Dirichlet functions by zero in the enclosing ball. A weak $H^1_0$ limit is supported on the closed original room up to a volume-zero set (finite plates and tubes reduced to arcs). Hence it belongs to the original $H^1_0(Q)$ by the Lipschitz boundary. Every test compactly supported in $Q$ is eventually admissible. The resolvents of $-\Delta+1$ with zero extension therefore converge in operator norm on the fixed ball's $L^2$ space. Indeed any weakly converging bounded sequence of right sides has solutions bounded in $H^1_0$, each subsequential limit is identified by testing on compactly supported functions, and the convergence in $L^2$ is strong. Compactness of the limiting resolvent proves norm convergence by contradiction on arbitrary varying unit inputs. Contour projection at $1/2$ in this resolvent gives exactly two modes in a fixed isolating window, with the rest separated.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives. For the room, use the shifted coercive forms. Their solutions converge also strongly in $H^1_0$ by the energy identity even for weakly converging bounded $L^2$ inputs. Thus form-derivative times solution converges in the dual. The extra differentiated mass term on the input converges in the dual by compactness of the $L^2$ to $H^{-1}$ inclusion. This proves the corresponding operator norm convergence for the resolvent derivatives, hence $C^1$ convergence of the spectral matrices by the fixed contour and mass-normalized frames. Equivalently use the matrix of the inverse shifted operator in those frames with target $\tfrac12 I$, inverting its two-dimensional restriction to recover the energy matrix. The compact parameter sequence arguments give uniform convergence on small closed boxes. These assertions require no variational claim that the original room's fields converge to the *physical* solution there.

It follows by finite-dimensional persistence in illumination.md that the spectral and field conditions can be imposed together at a fixed positive width. Subsequent small smooth changes of the whole material retain a regular finite calibration by the same argument. The mirror of a point of the cap around a plate center belongs to the own exterior and lies on the reflected wall exposed to the common exterior. At the chosen large $L$ above, before thickening, the total has modulus greater than $3/4$ at such a reflected center, uniformly on the control box. The positive-thickness value at a corresponding exposed reflected wall point stays greater than $2/3$ for small thickness by uniform interior convergence and the clearance at the center on this side. Thus the finite system passes (R1) and the spectral test simultaneously, and a separate full-wall test fails.


Use here a fixed smooth parametrization by the sphere agreeing with the original radial map in a collar of the rim. The tree of additions replaces a disk by a smooth disk. A prescribed collar parametrization can be extended over a disk by interpolating increasing angular lifts to a rotation on a smaller concentric circle. Transport this same parametrization by the control diffeomorphisms.

**induction.md**

## The actual shape derivative and its scale

On a smooth wall with $\nu$ pointing toward the fluid, a real displacement field $\mathcal X$ induces speed $h=\mathcal X\cdot\nu$. For fixed fluid points the Eulerian derivative $V_h$ of the total is outgoing, solves the homogeneous equation and has whole-wall trace $-h q$. This follows by differentiating the pulled-back variational problem of sector.md, undoing the pullback at fixed interior points, and differentiating the zero trace. There is no incident derivative. In a height chart $N=H(u,s)$ a vertical variation $\delta H$ has $h=\delta H/\sqrt{1+|\nabla H|^2}$, and $dS$ cancels this denominator. Let $G(X,Y)$ be the outgoing zero-wall Green function with $-(\Delta_Y+1)G=\delta_X$, constructed by correcting the free kernel. The outgoing boundary term at infinity cancels in bilinear Green's formula; the outward normal of the fluid along the wall is $-\nu$. Thus
$$
 DL_X[\mathcal X]=-\Re\int_{\partial A} h(Y)q(Y)
                  \partial_{X_x}\partial_{\nu_Y}G(X,Y)\,dS_Y.          \tag{D1}
$$

**edge-exact.md**

## 1. True Green function and fixed-order estimates

Take $G$ satisfying $-(\Delta+K^2)G(\cdot,Y)=\delta_Y$, zero wall value and outgoing radiation. One can solve on a large truncated exterior with the exact outgoing spherical boundary operator. Its spherical harmonic multipliers at radius $R_*$ are $K(h_l^{(1)})'(KR_*)/h_l^{(1)}(KR_*)=-(l+1)/R_*+O(1)$. Indeed the outgoing radial solution is proportional to
$$
      \frac{e^{it}}{t}\sum_{j=0}^l
            \frac{i^j(l+j)!}{j!(l-j)!(2t)^j}
$$
by substitution. Dividing the sum by its last term gives coefficients of $(-it)^m/m!$ equal to $\prod_{j=0}^{m-1} 2(l-j)/(2l-j)$ for $m\le l$. They are at most one and tend to one at fixed $m$, giving convergence to $e^{-it}$ with first derivatives on compact intervals. The Wronskian with the conjugate rules out a positive real zero. Thus the form for $-\Delta-K^2$ on $H^1$ with zero inner trace is coercive plus compact, using the positive multiplier $(l+1)/R_*$ in the coercive part and compactness of the volume and trace embeddings into $L^2$. Its kernel is zero by outgoing flux and interior continuation. This gives the inverse bound for loads in the dual space. Inhomogeneous wall data use a lift. Green's function is obtained by correcting the free kernel, and $G(X,Y)=G(Y,X)$ by bilinear Green identity with cancellation of the outgoing flux at infinity.

The inverse bounds persist under small $C^1$ changes by pullback fixed near the outer sphere and the inverse perturbation series. Local fixed-order derivative bounds up to homogeneous walls on smaller charts follow from local $L^2$ bounds and fixed finite smooth chart bounds. In detail, flatten the wall, apply the energy estimate with a cutoff, then tangential difference quotients with the zero trace condition. The gradient of each quotient on a smaller patch is bounded by its $L^2$ norm and the previous energies times coefficient derivative bounds, by testing with the cutoff square times the quotient. The equation recovers the second normal derivative. Iteration and Sobolev embedding give the assertion at any fixed order with a finite increase in required smoothness. Smooth data can first be lifted with a vertical cutoff. For the actual total the forcing at the outer sphere is prescribed by the incident field. These estimates give in particular a uniform $C^2$ bound on that total. Pullbacks also give differentiability in finite smooth shape parameters by differentiating the form and its inverse.

Use scaled coordinates $X=(a,y)$ without changing the directions of the frame, $g(y)=H(ry)/r$, and $G_r(X,Y)=rG(P+rX,P+rY)$ in this frame. The scaled wave number is $Kr$. On fixed bounded **separated** sets in the scaled chart $G_r$ has uniform local $L^\infty$ bounds up to the wall. Indeed a scaled $L^2$ source of norm one in a bounded set corresponds to a physical load $r^{-2}f((\cdot-P)/r)$ of $L^{6/5}$ norm $O(r^{1/2})$. The inverse and Sobolev embedding give bounded scaled $L^6$ norm and Dirichlet energy for the solution. Local homogeneous estimates at separated targets give bounded evaluation. By duality this bounds the kernel in $L^2$ in the load variable. Use the homogeneous equation also in that variable by reciprocity to get pointwise bounds on smaller separated charts. The same argument with fixed physical separations controls kernels and their first derivatives at an enclosing sphere with an inner pole near $P$.





**arbitrary.md finite arc addition**


In addition to the complex prefix readings, take
$$
 \mathcal C=\{P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y):
                                         0\le\theta\le\pi/12\}.
$$
It is disjoint from the prefix, contained in the common visible chart, and at positive distance from the central wall and from its reflection. At the finite start we can ensure $\Re\partial_x U>3/4$ throughout $\mathcal C$ while keeping all the finite equations. Here are the details of the small addition to illumination.md.

For a fixed receiver, append to the finite complex pressure and point coordinates the entire restriction of $\partial_x U$ to $\mathcal C$, in the uniform norm. The span of the plane responses from the available open cap is dense in this product. In the annihilator proof of illumination.md an extra term is a finite complex measure on the arc applied to $\partial_x U$. The corresponding field is the integral of the source $x$ derivative of the Dirichlet Green function against this measure. It is locally integrable near the arc, since the free derivative singularity has order two in dimension three and the correcting term is smooth there. It gives the corresponding far-field pairing by the same Green identity. Rellich and continuation force the combined auxiliary field to vanish off the finite points and arc: removing a finite smooth compact arc and finitely many points leaves the connected three-dimensional exterior connected, by small polygonal detours or general position of paths. The point derivatives are therefore zero as in illumination.md. In a neighborhood of the arc the combined function is locally integrable and zero almost everywhere. Applying the operator distributionally implies the measure paired with $\partial_x$ is the zero distribution. Tests of the form $x f(y,z)$ times a cutoff, with $f$ arbitrary near the arc, give the zero measure. The wall part vanishes by the original argument. This proves the claimed density by separation.

Approximate the desired vector, including constant one on the arc, after subtracting the direct response. Correct the finite coordinates exactly by a previously chosen finite basis whose map into continuous arc functions is bounded. The further coefficient splitting, insertion of cancelling pairs for the finite derivative rank, and perturbation to generic positions use only finitely many directions. The response on the arc changes by arbitrarily little by continuity. In the plate limit and then in the positive-width construction, convergence on a fixed neighborhood of the arc controls the restriction uniformly. Thus retain the arc margin in the whole small finite calibration box. The independent failed reflected-wall test of receiver.md is also retained. The infinite small correction will leave $\Re\partial_x U>1/2$ on the arc. Here one may initially make the finite approximation error less than $1/16$.



**edge-critical**

# A real projected jet at the exact sector threshold

MT author manuscript. One physical Helmholtz experiment, not a claim of general CB uniqueness or a construction of equal traces. The historical input was HT spectrum-endpoint.md II. For the first estimate I use the cap idea in HT spectrum-germ.md §§2–4, spectrum-room.md §2, with details included here. I replace the large Carleman estimate by one complex line and fixed transverse derivatives. This proof does not use the factor-of-two improvement of HT I for a room with a controlled wall.

## 1. Statement and physical role

Let $P$ be an exposed transverse intersection of two smooth sound-soft walls with local common open fluid contained in the unbounded component $E$. Translate $P$ to zero. The tangent common wedge has opening $2\delta\in(0,\pi)$ and a unit bisector $e$ in the plane orthogonal to the edge. Set $\alpha=\pi/(2\delta)$. Assume for each wall that its graph $h$ over its tangent plane in inward-to-fluid coordinates satisfies, for some fixed $C,r_0>0$,
$$
 |h(Y)-T_{N-1}h(Y)|\le C^{N+1}
       [N!\,(\log(e_0+N))^N]^{1/\alpha}|Y|^N,
 \qquad |Y|<r_0,\quad N=1,2,\ldots.                       \tag{A1}
$$
Here $e_0=\exp(1)$, $T$ denotes the Taylor polynomial at the origin, and $h(0)=0,\nabla h(0)=0$. The constants for the two walls need not agree. Let $U_A,U_B$ be the **actual** totals for the same unit incident plane, fixed real $K>0$, homogeneous Dirichlet data and Sommerfeld scattering. For a fixed $|\eta|=1$ write $V=\Re(\eta U_A)-\Re(\eta U_B)$ in $E$.

**Claim.** Complete complex far fields agree if and only if the Cartesian jet of $V$ vanishes to every order at $P$. In the forward direction no (A1) is needed.

For the mirror $M$ in the question let $B=MA$, with $M$ preserving the incident plane. In coordinates $(x,t,s)$ centered at $P$ with $x$ the mirror normal, $t$ the bisector and $s$ tangent to the seam, the same criterion is
$$
 J_{ab}=\partial_t^a\partial_s^b\partial_x\Re(\eta U_A)(0)=0
                        \quad(a,b\ge0).                   \tag{A2}
$$
Indeed covariance gives $U_B=U_A\circ M$ on its own exterior. All even-$x$ derivatives of $V$ vanish at $P$, and every odd-$x$ jet is obtained from the jet of $2\partial_x\Re(\eta U_A)$ by applying powers of $-\partial_t^2-\partial_s^2-K^2$. Boundary jets here exist by smooth Dirichlet regularity of the two individual fluids. The argument uses the open common wedge only. No identity in hidden fluid has been used. When $2\delta=\pi/2$ the exponent is $\alpha=2$.

## 2. Approximate analytic caps for the real projections

Work first on just one true own side with scalar field $u=\Re(\eta U_D)$, $D=A$ or $B$. Take $n_j=2^j$ and
$$
 r_j=\epsilon[n_j\log(e_0+n_j)]^{-1/\alpha}
$$
for a sufficiently small constant $\epsilon$. Consecutive ratios $r_{j+1}/r_j$ are bounded below by a positive constant and above by a constant smaller than one. With $h_j=T_{n_j-1}h$, one has
$$
 \sup_{|Y|\le r_j,\ Y\text{ real}}|h-h_j|\le C_1 e^{-c n_j},\qquad
 |h_j(Y)|\le C_1|Y|^2 \quad(|Y|\le 4r_j,\ Y\in\mathbb C^2).       \tag{A3}
$$
For the first inequality apply (A1) and $n_j!\le n_j^{n_j}$. For the second, the homogeneous term of degree $m$ on the real unit sphere has bound $C^{m+1}(m\log(e_0+m))^{m/\alpha}$ by (A1) at order $m$ restricted to rays and a limit at zero. Real polarization and complexification increase the bound by at most $2^m m^m/m!$. For $m\ge2$ factor out $|Y|^2$, bound the remaining powers of $|Y|(m\log(e_0+m))^{1/\alpha}$ by powers of $4\epsilon$, and sum. The polynomial losses after factoring the two powers are harmless.

Write $a$ for normal distance in these coordinates, with own fluid $a>h(Y)$. Extend $u$ smoothly through its wall on a fixed small chart. Only three bounded derivatives of this extension are needed for the cap comparison. For example in the flattened variable $a-h(Y)$ use on the negative side the Taylor polynomial through order three of $u$ in this variable. Denote this $C^3$ extension by $\tilde u$. On $D_j=B_{r_j}\cap\{a>h_j(Y)\}$, $(\Delta+K^2)\tilde u$ has supremum at most $C e^{-c n_j}$, since it vanishes in the true fluid and the discrepancy strip has that width. The same bound holds for $b_j(Y)=\tilde u(h_j(Y),Y)$.

Solve the homogeneous Helmholtz Dirichlet problem on $D_j$ with boundary value $\tilde u-b_j(Y)$ and denote its solution by $v_j$. This datum is the trace of an $H^1$ function and vanishes on the cap graph. The form with principal term $-\Delta$ is coercive on $H^1_0(D_j)$ by zero extension and the Poincaré inequality on the ball for large $j$. Comparing both signs against a sufficiently large constant times $e^{-c n_j}(2-|X|^2/r_j^2)$ gives
$$
             |v_j-\tilde u|\le C e^{-c n_j}\quad\text{on }D_j .    \tag{A4}
$$
The barrier has positive $(-\Delta-K^2)$ image at least $c' r_j^{-2}$ before multiplication, and comparison uses the same coercivity on positive parts. This argument does not differentiate small positional errors of the wall.

Here are the analytic estimates for these particular Dirichlet caps. On scaling by $r_j$ and flattening by $a/r_j=t+g(Y')$, $g(Y')=h_j(r_jY')/r_j$, the field in a fixed small half-ball $t>0$ satisfies
$$
 Lv=(1+|\nabla g|^2)v_{tt}-2\nabla g\cdot\nabla_{Y'} v_t+
        \Delta_{Y'}v-(\Delta_{Y'}g)v_t+(Kr_j)^2v=0,\qquad v|_{t=0}=0 .
$$
The principal coefficients are uniformly small perturbations of the identity and all coefficient derivatives of order $m$ are bounded by $C_2^{m+1}m!$ by (A3) and Cauchy's formula. Squares in holomorphic expressions denote sums of squares without conjugation. The real form is also in divergence form. Interior-to-the-flat-face smoothness follows by tangential difference quotients and the equation, with a uniform first-order energy estimate from the bounded field. To specify, test against a cutoff square times the field on a larger half-ball for the first estimate. Testing the tangentially differenced equation against a cutoff square times the difference bounds its gradient in $L^2$ by the upper coefficient and derivative bounds and the previous local energy. Each tangential difference has zero trace on the flat face. Iteration and recovery of normal derivatives from $Lv=0$ give all fixed orders locally.

Let $\|\cdot\|_r$ be the $L^2$ norm on the concentric half-ball. For $r$ bounded below and $r+\lambda$ in a sufficiently small fixed half-ball and smooth $w$ vanishing on the flat face, 
$$
 \|D^2w\|_r\le C\big(\|Lw\|_{r+\lambda}+\lambda^{-1}\|Dw\|_{r+\lambda}
                   +\lambda^{-2}\|w\|_{r+\lambda}\big).
$$
Indeed cut off radially, extend oddly and apply $\|D^2\cdot\|_2=\|\Delta\cdot\|_2$ by Plancherel. The odd extension belongs to $H^2$ since the traces of the first derivatives match. Absorb the principal perturbation before expanding the cutoff.

Fix a small $R_0$. For $R_0/2\le r<R_0$, order $m$, and $p$ normal differentiations, the estimates just given yield
$$
 \|\partial_t^p\partial_{Y'}^\beta v\|_r
     \le A B^m H^p m! (R_0-r)^{-m},\quad p+|\beta|=m.          \tag{A5}
$$
First choose $H$ large, then $B$ large and $A$ for the initial two orders. Induct on $m$ then $p$. For $p\le1$ use the second derivative estimate on a tangential derivative of order $m-2$ with $\lambda=(R_0-r)/m$. The gap shrink in smaller orders costs at most $(1-1/m)^{-(m-1)}\le e_0$. Dividing by the right side of (A5), the cutoff terms cost at most $C H^2(B^{-1}+B^{-2})$. The commutator terms cost at most $C H^2\sum_{l=1}^{m-2}(C_2/B)^l$, since $\binom{m-2}l l!(m-l)!\le m!$ and the derivative of the solution has at most two normal differentiations. For $p\ge2$, isolate the term with $p$ normal differentiations in the corresponding derivative of $Lv=0$ of order $m-2$ having $p-2$ normal differentiations. Its coefficient is at least one. Other top derivatives have fewer normal differentiations and so cost at most $C/H$. Coefficients are independent of $t$, so the smaller orders contribute at most $C/B+C\sum_{l\ge1}(C_2/B)^l$. This closes (A5).

Sobolev embedding on a smaller fixed half-ball gives pointwise bounds $C^{m+1}m!$ for derivatives, absorbing the fixed factorial shifts and $H^p$. Taylor expansion at zero converges to the solution on a smaller real half-ball by the remainder bound and extends holomorphically to a complex ball. Returning to ambient coordinates by the analytic change and rescaling gives $v_j$ on $|X|\le a_0 r_j$ in $\mathbb C^3$ with uniform bounds for a fixed $a_0>0$.

## 3. Coherence and the common-fluid estimate

On a complex ball of radius $a_1r_j$ with a sufficiently small constant $a_1$ one has
$$
                  |v_{j+1}-v_j|\le C e^{-c_1 n_j}.              \tag{A6}
$$
To see this, rescale by $r_j$. The difference on a fixed complex ball is uniformly bounded and on a small fixed real box $\lambda([1,2]\times[-1,1]^2)$ it is exponentially small by (A4), with the first coordinate the fluid normal. A polynomial of degree $m$ has supremum on the complex ball of radius $\lambda$ at most $C_*^{m+1}$ times its real-box supremum, with $C_*$ independent of $\lambda$. For example expand in the three rescaled Chebyshev bases. Each coefficient is bounded by eight times the supremum by cosine integration, each term on the complex ball is exponentially bounded in $m$ by the recurrence, and the number of terms is polynomial. The Taylor polynomial of the difference through degree $m$ misses the difference on both sets by at most $C(C'\lambda)^{m+1}$ by Cauchy's estimate. First arrange $C_* C'\lambda<1/2$, then choose $m$ the integer part of a small fixed multiple of $n_j$ so multiplication of the real error by $C_*^{m+1}$ still leaves exponential decay. This proves (A6).

Telescoping (A6) with Cauchy estimates gives convergence of every fixed derivative at zero and uniform bounds through any fixed order in the smaller complex balls. These limits are precisely the true one-sided jets. Indeed evaluate the Taylor expansions of $v_j$ and $u$ through each fixed order at $X=r_j V_0$ with $V_0$ in a small real box strictly on the fluid side. The fixed derivative tails in the telescoping sum are $O_m(e^{-c' n_j})$, and (A4) holds on the box. Comparing successive powers of $r_j$ identifies the homogeneous terms as polynomials on the open box.

Apply this to both scalar caps and subtract in common coordinates, taking common scale constants for the two caps. Denote the difference by $d_j$. By hypothesis all its coefficients tend to zero. On $|X|\le a_1 r_j/4$ the degree-$l$ term has modulus at most
$$
                C\sum_{m\ge j}e^{-c_1 n_m}(r_j/(2r_m))^l
$$
by telescoping from infinity with the one-variable Cauchy bound on each complex line. For $l\le\epsilon_1 n_j$ this is $O(e^{-c_1n_j/2})$ with $\epsilon_1$ small, since $\log(r_j/r_m)\le C(m-j)$ while $n_m=2^{m-j}n_j$. The tail of higher degrees in $d_j$ is exponentially small by the uniform analytic bound on its own scale. Thus $|d_j|\le C e^{-c_2 n_j}$ on a fixed shrink. At real own-fluid points in that shrink where a cap comparison falls just outside $D_j$, the strip width is $O(e^{-c n_j})$ by (A3). Both the cap and the physical field vanish on their respective graphs and have bounded first derivatives there, by (A6) on the cap side. This gives the same exponential bound for the difference at such points.

For each small $r$ choose the largest $j$ for which $r$ fits inside the final shrink of $r_j$. Then $r\asymp r_j$, $n_j\asymp r^{-\alpha}/\log(1/r)$. We have proved
$$
    \sup_{E\cap B_r}|V|\le C\exp[-c r^{-\alpha}/\log(1/r)].      \tag{A7}
$$
Only the real scalar solutions underwent the cap and subtraction steps. Their real difference need not be outgoing.

## 4. The one-line argument at the endpoint

Write $x_0=\Re z,\ y_0=\Im z$ for a scalar complex parameter $z$. Take
$$
 z=(D+w^{1/\alpha})^{-1},\qquad \Re w>0,                       \tag{A8}
$$
on the principal branch. Then $|z|<D^{-1}$. The disk of possible real singularities of the complex Helmholtz kernel on the segment from $x_0 e$ to $z e$ is
$$
 \mathcal B_z=\{x_0 e+v:v\cdot e=0,\ |v|\le |y_0|\}.
$$
This follows from simultaneous vanishing of the real and imaginary parts of the complex squared distance. Each of the two tangent planes has inward normal $n$ satisfying $n\cdot e=\sin\delta$. On all of $\mathcal B_z$ both plane heights are at least
$$
 x_0\sin\delta-|y_0|\cos\delta
   =|z|^2(\sin\delta\Re(1/z)-\cos\delta|\Im(1/z)|)
   \ \ge\ D |z|^2\sin\delta,                                   \tag{A9}
$$
since $|\arg(w^{1/\alpha})|<\delta$. The two true walls differ from their tangent planes by $O(|z|^2)$ on $B_{2|z|}$. Hence for $D$ large the entire closed tube of radius $4|z|^2$ about the disk belongs to the local common fluid. This proves clearance at the critical angle, not just in strictly smaller subsectors.

Use the Green formula for $V$ in the tube of radius $2|z|^2$ about $\mathcal B_z$, with the free kernel $\exp(iK\sqrt Q)/(4\pi\sqrt Q)$, $Q=(X-Y)\cdot(X-Y)$ without conjugation. The tube is convex and piecewise smooth, and its area is bounded independently of $z$. At a boundary point $Y=x_0 e+d e+v$, $v\perp e$, and $X=(x_0+i\sigma y_0)e$ with $0\le\sigma\le1$,
$$
 |Q|=\sqrt{d^2+(|v|-\sigma|y_0|)^2}
      \sqrt{d^2+(|v|+\sigma|y_0|)^2}\ge 4|z|^4.
$$
In fact the squared distance misses the nonpositive real axis since such a value would place $Y$ on the closed disk. Use the principal square root. The same tube and branch remain valid for a neighborhood of the segment. Real Green representation near the starting point and analytic continuation along the segment identify the germ at the endpoint. Nearby choices agree because either tube also works along sufficiently nearby segments and the real starting germs agree. Thus every ambient derivative of the resulting germ at $z e$ is a well-defined holomorphic function of $w$. No analyticity of either true wall was used here.

For each fixed multi-index $\beta$, differentiating the kernel and its source normal derivative loses only a fixed power of $|z|^{-1}$. The field on the tube boundary has bound (A7) with $r=2|z|$ and the first derivatives lose at most a further factor $C|z|^{-2}$ by the interior estimate on balls. The latter follows, for instance, by lifting $V$ to the harmonic function $e^{Kq}V$ with one extra real coordinate $q$. Therefore for the holomorphic continuation $F_\beta(w)=(\partial^\beta V)(z e)$,
$$
 |F_\beta(w)|\le C_\beta |z|^{-m_\beta}
      \exp[-c' |z|^{-\alpha}/\log(1/|z|)] .
$$
This is bounded on $\Re w>0$, and for large $|w|$ it is at most $C_\beta \exp[-c''|w|/\log|w|]$. The constants need not be uniform in $\beta$.

Such a bounded holomorphic function is zero. Indeed, otherwise take a real $w_0>1$ where it is nonzero. Map the unit disk to $\Re w>1$ by $w=1+(w_0-1)(1+\zeta)/(1-\zeta)$. For the composed function $f$ let $C_0>\sup|f|$. Circular averages of $\log(C_0/|f|)$ at radii below one are at most $\log(C_0/|f(0)|)$, by the mean inequality for $\log|f|$ (or factor out the finitely many interior zeros at radii avoiding zeros). By Fatou applied to this nonnegative integrand the same finite bound holds in the limit on the unit circle away from $\zeta=1$. But at $\zeta=e^{i\theta}$ near one the integrand is bounded below by $c/(|\theta|\log(1/|\theta|))$, a contradiction.

All derivatives of $V$ thus vanish at the same interior real point of the bisector, so analytic continuation gives $V\equiv0$ in $E$. The complex difference of the totals is outgoing because the prescribed incident terms cancel. Its fixed real projection is zero. Evaluating its FF4 expansion along $Kr=2\pi n$ and $Kr=2\pi n+\pi/2$ and multiplying by $r$ gives both quadratures of the FF4 difference zero. Conversely equal far fields imply equality on $E$ by the outgoing spherical expansion outside a large ball and continuation. Every derivative then agrees at the crossing by the smooth one-sided limits. This proves the claim.

## 5. Threshold check

The logarithm actually enters the divergent circular integral. A stronger loss cannot be justified by the local scalar equation and smallness alone. In a straight sector with complex transverse coordinate $Z=t+ix$ and edge variable $s$, take $w=Z^{-\alpha}$, $|\arg Z|\le\delta$, and
$$
          u=\cos(Ks)\Im\exp[-w(\log w)^{-\epsilon}],
          \qquad 0<\epsilon<1 .
$$
For small $|Z|$ this is a nonzero real Helmholtz solution odd in $x$. Indeed the transverse part is harmonic. For $w=T e^{i\theta}$ in the closed half-plane and $T$ large, the argument in the exponent before the minus sign is $\theta-\epsilon\arctan(\theta/\log T)$. Its cosine is at least $c_\epsilon/\log T$, the worst case being $|\theta|=\pi/2$. The modulus is bounded by $\exp[-c_\epsilon |Z|^{-\alpha}/(\log(1/|Z|))^{1+\epsilon}]$, and differentiation loses only polynomial factors. Thus the scalar solution is flat at the edge. It illustrates a limitation of the local sector proof. It is not a physical reflected scattering field and gives no counterexample with a weaker wall hypothesis.

**sp7-wedge**

# Weighted continuation of three-dimensional harmonic polynomials from a cut half-space

The missing angular wedge has opening \(\pi/2\). We use a **single complex line** in the direction \((1,-1,0)\). The two sloping sides of the relevant complex domain can be estimated from real balls in the two measured half-spaces. This gives the exponent \(2\) and the logarithmic threshold \(\lambda>1\), without a subharmonicity claim for the logarithm of a harmonic function in three real dimensions.

## 1. The estimate, including removal of low angular modes

Write \(X=(a,u,s)\in\mathbb R^3,\ R=|X|,\ a=\rho\cos\phi,\ u=\rho\sin\phi\), and let \(S(a,u,s)=(u,a,s)\). Use either pair
\[
\begin{array}{lll}
 \Phi(R)=R^2/\log^\lambda(e+R),&
 \Psi(R)=R^2/\log^{\lambda-1}(e+R),&\lambda>1,\\[2mm]
 \Phi(R)=R^\beta,&\Psi(R)=R^\beta,&1<\beta<2 .
\end{array}                                                       \tag{W1}
\]
Fix any \(\gamma>0\) and any \(L\ge0\). Let \(P\) be a finite sum of homogeneous harmonic polynomials, real or complex, with \(P\circ S=-P\). More generally the same estimates hold with either exchange sign. For \(\rho>L\) set
\[
         I_{\rho,L}=\{\phi\pmod{2\pi}:\rho\cos\phi<-L\}.
\]
At fixed \(\rho,s\) let \(\Pi_L\) be orthogonal projection on this interval in \(L^2(d\phi)\) onto the restrictions of \(1,e^{i\phi},e^{-i\phi}\). The operator is well defined on each such nonempty interval. We impose **no** uniform conditioning assumption on a basis as \(\rho\downarrow L\). Suppose that on the full circle \(P\) has zero modes \(0,\pm1\), at every \(\rho,s\). Put
\[
   E=P-\Pi_L P\quad(a<-L),\qquad
   N_{\gamma,L}(P)=
       \left(\int_{a<-L}|E(X)|^2 e^{-2\gamma\Phi(|X|)}\,dX\right)^{1/2}.
                                                                    \tag{W2}
\]
Here \(dX=\rho\,d\rho\,d\phi\,ds\); a convention with weight \(e^{-\Phi}\) in the squared norm corresponds to \(\gamma=1/2\). Write \(D=\Omega(\Omega^2+1)\) with \(\Omega=a\partial_u-u\partial_a=\partial_\phi\).

**Theorem.** For \(B\ge0\), \(h=B+L+5\) and every multi-index \(\alpha\),
\[
 \sup_{|X|\le B}\left(|\partial^\alpha P(X)|+
                          |\partial^\alpha DP(X)|\right)
 \le C_\alpha\,\exp(C\Psi(h))\,N_{\gamma,L}(P).                  \tag{W3}
\]
The constants depend only on \(\gamma\), the choice in (W1), and for \(C_\alpha\) also the specified derivative. In particular they are independent of the polynomial degree, \(L\) and \(B\). If no projection is subtracted in (W2), the estimate for \(P\) holds without the missing-mode assumption on \(P\). Control of \(DP\) without a missing-mode assumption follows as well by the same proof. For the estimate of \(DP\) in the projected version it is not necessary to assume the missing modes on the full circle. Their absence is used only to recover \(P\).

### Recovering a differentiated harmonic polynomial on the measured side

The angular vector field commutes with the Euclidean Laplacian and reverses sign under exchange of \(a,u\). Hence \(Q=DP\) is a harmonic polynomial with the opposite exchange parity. In the open set \(a<-L\) one has
\[
                             Q=D E                              \tag{W4}
\]
distributionally. Indeed \(D\) differentiates only the angular variable, and kills all three discarded harmonics on the interval. A test function compactly supported in this open set has no endpoint terms in those angular integrations. The projected function is locally square integrable by the slice contraction of the orthogonal projections, without estimates on its three coefficients. Fubini thus proves (W4) even near thin angular intervals. The polynomial \(P\) itself need not be replaced by a globally projected harmonic function.

Choose a fixed radial \(\psi\in C_c^\infty(B(0,1))\) of integral one. For \(X_a<-L-1\), the real harmonic mean identity and (W4) give
\[
 \begin{split}
       Q(X)&=\int Q(Y)\psi(Y-X)\,dY
               =-\int E(Y)D_Y\psi(Y-X)\,dY,\\
       |Q(X)|&\le C(1+|X|)^3
             \exp\!\left(\gamma\sup_{|Y-X|\le1}\Phi(|Y|)\right)
                                                  N_{\gamma,L}(P).
 \end{split}                                                       \tag{W5}
\]
The sign follows from \(\operatorname{div}\Omega=0\), so \(D^*=-D\). The cost of differentiating the translated smooth kernel is at most cubic in \(1+|X|\), by the linear coefficients of \(\Omega\). Reflection gives the same bound on \(X_u<-L-1\) because \(Q\) has definite exchange parity. In the unprojected estimate for \(P\) itself take \(Q=P\) in the mean identity and omit \(D\) on the right. This proves the real-side estimates in both versions. In what follows write \(N\) for the corresponding norm. We can assume \(N>0\) by the mean identity and positivity, or use the argument with any positive upper bound in place of \(N\) and then let that bound decrease to zero.

## 2. Real ball estimate for one complex direction

If \(Q\) is any harmonic polynomial and \(e_0\) any real unit vector, then for a real center \(C_0\), radius \(T>0\) and \(|\zeta|<T\),
\[
       |Q(C_0+\zeta e_0)|
           \le C(T-|\zeta|)^{-3/2}\|Q\|_{L^2(B(C_0,T))}.         \tag{W6}
\]
Here the left side uses the complex polynomial extension. To see this, expand about \(C_0\) in homogeneous degrees \(H_n\). Each is harmonic by degree comparison. Their restrictions to \(S^2\) are mutually orthogonal in different degrees by Green's identity on the unit ball, since the outward derivatives are \(nH_n\). For each degree, the squared norm of point evaluation on the sphere is constant by rotational invariance, and its integral is the dimension by expanding in an orthonormal basis. The dimension is at most \(2n+1\), because the value and normal derivative on one coordinate plane, homogeneous of degrees \(n\) and \(n-1\), determine a harmonic polynomial by the Taylor recursion. Therefore
\[
 |H_n(e_0)|^2\le\frac{2n+1}{4\pi}\|H_n\|_{L^2(S^2)}^2,\qquad
 \|Q\|_{L^2(B(C_0,T))}^2
      =\sum_n\frac{T^{2n+3}}{2n+3}\|H_n\|_{L^2(S^2)}^2 .
\]
Cauchy–Schwarz for \(\sum_n\zeta^n H_n(e_0)\) now gives (W6), using
\(\sum_{n\ge0}(n+1)^2 t^{2n}\le C(1-t)^{-3}\), \(0\le t<1\).
The one-real-direction condition in (W6) is essential for this simple ball argument.

## 3. A complex line whose boundary is controlled by those real balls

For a point \(X_0=(a_0,u_0,s_0)\), \(|X_0|\le B\), let
\[
 F(z)=Q(a_0+z,u_0-z,s_0)/N,\qquad z=x+i y,\qquad
              \mathcal W_h=\{|x|<h+|y|\}.
\]
On the left boundary \(z=-h-|y|+i y\), choose the real ball of center and radius
\[
          C_-=(a_0-h-2|y|,u_0+h+2|y|,s_0),\qquad T=2|y|+1 .
\]
The complex point of evaluation differs from \(C_-\) by
\((|y|+i y)(1,-1,0)\), hence by \(\zeta e_0\) with
\(e_0=(1,-1,0)/\sqrt2\) and \(|\zeta|=2|y|\). The gap in (W6) equals one. The **whole** real ball lies in \(a<-L-1\) since its largest first coordinate is at most \(a_0-h+1\le-L-4\). On the right boundary \(z=h+|y|+i y\) use
\[
          C_+=(a_0+h+2|y|,u_0-h-2|y|,s_0)
\]
and the same radius. The displacement is \((-|y|+i y)(1,-1,0)\) and the whole ball lies in \(u<-L-1\). Thus (W5)–(W6), including the ball volume factor, imply
\[
           \log^+ |F(x+i y)|\le C\Phi(h+|y|)
                                     \quad (|x|=h+|y|).           \tag{W7}
\]
For detail, on both balls and their unit neighborhoods the norm of the real argument is at most \(C_0(h+|y|)\) for an absolute \(C_0\). For \(t\ge5\), \(\sup_{r\le C_0t}\Phi(r)\le C\Phi(t)\). In the logarithmic case this follows by splitting at \(\sqrt t\) and comparing logarithms above it. All logarithms of the remaining polynomial factors are \(O(\Phi(t))\). The bound is thus uniform in the initial polynomial and \(B,L\). The equality of the complex-line distance with \(T-1\), made possible by the tangential shift of each center, is what gives slopes exactly \(1\) and \(-1\).

## 4. A shifted-sector maximum principle, with the global growth bound

In the upper part of \(\mathcal W_h\) put \(w=h-i z\), so that \(\Re w=h+y,\ |\Im w|<\Re w\). In the lower part put \(w=h+i z\), with \(\Re w=h+|y|\). Use a holomorphic function on this closed sector away from zero given by
\[
  H(w)=
  \begin{cases}
     w^2[\operatorname{Log}(A+w)]^{-(\lambda-1)},
                           &\text{in the logarithmic case},\\
     w^\beta,              &\text{in the power case}.
  \end{cases}
\]
Use principal branches and a fixed sufficiently large \(A>1\) depending only on \(\lambda\). There are constants \(c,C>0\) such that throughout \(\Re w\ge5,\ |\arg w|\le\pi/4\),
\[
            c\Phi(|w|)\le \Re H(w)\le |H(w)|\le C\Psi(|w|).      \tag{W8}
\]
For the power case use \(\cos(\beta\pi/4)>0\). For the other case let \(\mu=\lambda-1>0\), \(\theta=|\arg w|\), and \(\delta=|\arg\operatorname{Log}(A+w)|\). The two arguments have the same sign and \(0\le\delta\le\theta/\log A\), since \(|\arg(A+w)|\le\theta\) and \(\log|A+w|\ge\log A\). Take \(\log A\ge\max(1,\mu)\), so \(|\arg H|=2\theta-\mu\delta\) lies in \([0,\pi/2]\). For \(\theta\le\pi/8\) its cosine is bounded below by a positive constant. For \(\theta\ge\pi/8\), \(|\arg(A+w)|\) has a positive lower bound depending on \(A\) on this range because \(|w|\ge5\) and \(|\Im w|\ge |w|\sin(\pi/8)\). Consequently \(\delta\ge c_A/\log(e+|w|)\) by the arctangent formula. The angle of \(H\) stays at least \(\mu\delta\) away from \(\pi/2\) in absolute angle, and the cosine is at least \(c_{\mu,A}/\log(e+|w|)\). Since \(|\operatorname{Log}(A+w)|\) is comparable to \(\log(e+|w|)\), (W8) follows.

Let
\[
                  M=\max_{|x|\le h}\log^+ |F(x)|.
\]
On the base \(y=0,\ |x|\le h\) of either half-domain, \(2h\Re(1/w)=2h^2/(h^2+x^2)\ge1\). On the slanted boundaries (W7) and (W8) give a majorant \(C_1\Re H(w)\). Therefore throughout each half-domain
\[
          \log^+ |F(z)|\le C_1\Re H(w)+2h M\Re(1/w).             \tag{W9}
\]
Indeed the left side is subharmonic in this **one complex variable**. The right side is nonnegative harmonic and majorizes it on the indicated edges. On a remote horizontal cut \(y=\pm Y\), \(|w|\) is between \(h+Y\) and \(\sqrt2(h+Y)\). The lower bound in (W8) dominates the logarithm of any fixed polynomial there as \(Y\to\infty\). The cut height may depend on the polynomial, but \(C_1\) does not. Apply the maximum principle in the truncated half-domain and let the cut move out. This proves (W9).

On \(|y|=3h\) inside \(\overline{\mathcal W_h}\) the second term of (W9) is at most \(M/2\), and the first is at most \(C_2\Psi(h)\). On the slanted sides of the bounded region \(\mathcal W_h\cap\{|y|<3h\}\), (W7) likewise gives at most \(C_3\Psi(h)\). Apply the maximum principle once more, now across the base in this bounded region. It gives
\[
                      M\le C_4\Psi(h)+M/2 .
\]
Thus \(|F(0)|\le\exp(2C_4\Psi(h))\), yielding (W3) for \(Q\) without derivatives. In particular the constant at a fixed real point does not depend on the degree. The mechanism uses the logarithmic improvement on the angular sides of the sector, where the real part of \(w^2\) itself vanishes.

## 5. Inversion of the angular multiplier and all derivative bounds

At a full real circle the multiplier of \(D\) in mode \(m\) is \(im(1-m^2)\). Under the missing-mode hypothesis the inversion formula for the finite Fourier polynomial \(P\) gives
\[
      \|P(\rho,\cdot,s)\|_\infty
       \le \left(\sum_{|m|\ge2}\frac{1}{|m|(m^2-1)}\right)
                                  \|Q(\rho,\cdot,s)\|_\infty .   \tag{W10}
\]
Each circle lies on a sphere centered at zero. The estimate therefore recovers the supremum of \(P\) on the entire ball with a constant independent of degree. At the axis use continuity. In particular the inversion is **after** continuation of \(Q\) to full circles. Restricted-arc inversion with uncontrolled low-mode constants has not been used.

For any fixed derivative, use the harmonic mean identity on a real unit ball with the smooth kernel in (W5), now moving the derivative to the kernel. This uses the established supremum on the ball of radius \(B+1\). Since \(\Psi(h+1)\le C\Psi(h)\) for \(h\ge5\), (W3) follows. In particular it holds on the portions with \(a\le-2L\) as well as anywhere in the missing quadrant.

There is also a single bound for derivatives of all orders. For \(n=|\alpha|\ge1\) put
\[
  T_n=\begin{cases}
     \sqrt n\,\log^{(\lambda-1)/2}(e+n),&\text{logarithmic case},\\
     n^{1/\beta},&\text{power case}.
  \end{cases}
\]
For \(V=P\) or \(Q\) as permitted above, one has
\[
 \sup_{|X|\le B}|\partial^\alpha V(X)|
       \le C^{n+1} n! T_n^{-n}\exp(C\Psi(h))\,N.                  \tag{W11}
\]
Indeed (W6) on the real ball of radius \(2T_n\) about \(X\) bounds the complex polynomial \(V(X+\zeta e_0)\) on \(|\zeta|=T_n\) by a constant times its real supremum on that ball. The volume factor cancels \(T_n^{-3/2}\). Apply Cauchy's estimate in \(\zeta\), and use
\(\Psi(h+2T_n)\le C(\Psi(h)+\Psi(T_n))\), \(\Psi(T_n)\le C n\). These inequalities follow by comparing the larger argument to at most three times itself and, in the logarithmic case, using \(\log(e+T_n)\ge c\log(e+n)\). For mixed derivatives the polarization identity for a symmetric \(n\)-linear form bounds its norm on unit vectors by \(n^n/n!\) times its diagonal supremum. Indeed sum the diagonal values on \(\sum_{i=1}^n\epsilon_i v_i\), with signs \(\prod_i\epsilon_i\), over \(\epsilon_i=\pm1\), and divide by \(2^n n!\). The loss is at most \(e^n\) and is absorbed into \(C^{n+1}\).

In the logarithmic case one can thus replace \(n! T_n^{-n}\) by the larger quantity \(\sqrt{n!}\log^{-(\lambda-1)n/2}(e+n)\). Under the missing-mode hypothesis \(P\) and its first transverse derivatives vanish on the axis, by the constant and first angular Fourier coefficients of its Taylor expansion there. Hence on any ball of radius \(B\), \(|P(X)|\le C \rho^2\exp(C\Psi(h))N\), by (W3) for second derivatives.

## 6. Ordinary dilations and the small-radius form

For \(t>0\) let \(P_t(X)=P(tX)\). Dilation preserves both harmonicity and the angular frequencies. The interval \(I_{\rho,L}\) equals \(I_{t\rho,tL}\), so the projections transform exactly. Define the rescaled weight norm
\[
    N^{(t)}_{\gamma,tL}(P)^2
       =\int_{a<-tL}|P-\Pi_{tL}P|^2
                      e^{-2\gamma\Phi(|X|/t)}\,dX.
\]
Then \(N_{\gamma,L}(P_t)=t^{-3/2}N^{(t)}_{\gamma,tL}(P)\). For \(V=P,DP\), (W3) becomes
\[
      \sup_{|X|\le tB}|\partial^\alpha V(X)|
        \le C_\alpha t^{-3/2-|\alpha|}\exp(C\Psi(B+L+5))
                                       N^{(t)}_{\gamma,tL}(P).   \tag{W12}
\]
The same formula without any projection holds in the ordinary version. Conversely replacing \(t\) by \(1/t\) gives the precise relation in the opposite direction.

For \(0<t\le1\) one has the ordinary logarithmic-weight comparisons
\[
 \frac{t^{-2}}{(1+\log(1/t))^\lambda}\Phi(R)
       \le \Phi(R/t)\le t^{-2}\Phi(R),\qquad
 N_{\gamma/t^2,tL}(P)\le N^{(t)}_{\gamma,tL}(P)
       \le N_{\gamma/[t^2(1+\log(1/t))^\lambda],\,tL}(P).
                                                                  \tag{W13}
\]
Indeed \(\log(e+R)\le\log(e+R/t)\le\log(e+R)+\log(1/t)\). For the power weight the exact coefficient is \(\gamma t^{-\beta}\). In either case, as \(t\downarrow0\) the right side norm in (W12) can be bounded by the ordinary norm \(N_{\gamma_0,tL}(P)\) for any fixed \(\gamma_0>0\), once \(t\) is sufficiently small. If only ordinary unscaled weights are needed, applying (W3) directly with \(B,L\) replaced by \(tB,tL\) has constants uniformly bounded as \(t\downarrow0\), without the dilation prefactor in (W12). For a fixed weight the measured norm at a smaller cutoff dominates the one at a larger cutoff, since the squared residual on each arc is the minimum squared error over the three low harmonics and the larger arc contains the smaller one.

For clarity, shrinking a near-origin **inverted** region is a different operation. With \(Y=X/|X|^2,\ r=|Y|\), set \(\widetilde P(Y)=r^{-1}P(Y/r^2)\). The cutoff \(a<-L\) becomes \(Y_a<-Lr^2\), which for \(L>0\) is a ball of radius \(1/(2L)\) tangent to the origin. The exact ordinary weighted integral is
\[
 N_{\gamma,L}(P)^2
  =\int_{Y_a<-Lr^2}
          |\widetilde P(Y)-\Pi_{Lr^2}\widetilde P(Y)|^2
                       r^{-4}e^{-2\gamma\Phi(1/r)}\,dY .         \tag{W14}
\]
Here the projection uses the transverse radius of \(Y\) and the indicated cutoff at fixed transverse radius and axial coordinate, hence fixed \(r\). Inversion preserves the azimuth. The factor follows from \(dX=r^{-6}dY\) and \(P(X)=r\widetilde P(Y)\). Thus a tangent ball of radius tending to zero corresponds to \(L\to\infty\), with the factor in (W3) at fixed \(B\) bounded by \(C\exp(C\Psi(L+5))\). The logarithmic weight in (W14) is exactly \(\exp[-2\gamma/(r^2\log^\lambda(e+1/r))]\). Fixed algebraic powers of \(r\) can be absorbed near zero by changing \(\gamma\) by an arbitrarily small positive amount, because \(\Phi(1/r)/\log(1/r)\to\infty\). Such absorption does not change the logarithmic exponent \(\lambda\).

## Scope

The preceding result is an estimate for harmonic polynomials and their limits in the specified spaces. It cannot by itself substitute for an argument relating those polynomials to actual Helmholtz boundary data. Missing modes of \(P\) are necessary for the projected norm to control \(P\) itself: \(a-u\) is already an antisymmetric harmonic counterexample without that hypothesis. The estimates do not assert the logarithmic weight conclusion at \(\lambda=1\).

**sp7-helmholtz**

# Anisotropic continuation and the exact radial Helmholtz factor in the projected norm

This note uses the real-ball complex-line and shifted-sector estimates (W6)–(W9) of **sp7-wedge.md**. The radial factor is exactly (K2) in **../mt-20261221/kelvin-01.md**, with its index \(n\) equal to the homogeneous degree. The test space, angular projection, transverse weight and radial cutoff are specified here independently.

## 1. Statement

Use coordinates \(X=(a,u,s)\), \(a=\rho\cos\phi,\ u=\rho\sin\phi,\ R=|X|\), and take either pair \((\Phi,\Psi)\) of (W1), in particular \(\Phi(R)=R^2/\log^\lambda(e+R)\), \(\Psi(R)=R^2/\log^{\lambda-1}(e+R)\), \(\lambda>1\). Fix \(\gamma>0\), including \(\gamma=1\). The measured region and weight are
\[
 \mathcal A=\{a<0,\ R\ge1\},\qquad
 w(X)=\exp\!\left[-\gamma\Phi(R)-\frac1{\sqrt\rho}
                                -\frac1{\sqrt{-\cos\phi}}\right].
                                                                  \tag{H1}
\]
On \(I=(\pi/2,3\pi/2)\) let \(\Pi\) be orthogonal projection in
\(L^2(I,e^{-2/\sqrt{-\cos\phi}}d\phi)\) onto the span of \(e^{im\phi}\), \(|m|\le2\). Let \(J=1-\Pi\), acting at each \(\rho,s\). For a function \(f\) on \(\mathcal A\) write
\[
                  \|f\|_w=\|w f\|_{L^2(\mathcal A,dX)},\qquad
                  \mathcal N(f)=\|J f\|_w.                       \tag{H2}
\]
Then \(J\) is a contraction in \(\|\cdot\|_w\). The angular measure and interval are fixed. For functions defined off the measured set as well, \(J\) commutes with positive dilation in the sense of the same angular operation at the dilated slice. A value of \(J f\) on an unmeasured slice is **not** controlled by (H2) without further argument.

Take any finite harmonic polynomial \(P=\sum_{n\ge0}P_n\) in \(\mathbb R^3\) with homogeneous terms of degree \(n\), satisfying
\[
             P(a,u,s)=-P(u,a,s),\qquad
        [e^{im\phi}]P(\rho,\phi,s)=0\quad(|m|\le2)
\]
on every **full** circle. All the \(P_n\) have the same parity and gap by scaling and degree comparison. The result holds equally for the other exchange sign. Define
\[
 \begin{split}
           \mathcal H_\kappa P(X)&=\sum_n P_n(X)S_n(\kappa/R),\\
              S_n(z)&=\sum_{j\ge0}\frac{z^{2j}}
                    {2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
 \end{split}                                                       \tag{H3}
\]
All the integer odd factors in the denominator are nonzero. The series is absolutely bounded by \(\exp(|z|^2/2)\).

**Theorem.** There are constants \(C,\kappa_0>0\), independent of the degree of \(P\), such that for \(|\kappa|\le\kappa_0\),
\[
 \begin{split}
       \mathcal N((\mathcal H_\kappa-1)P)&\le C|\kappa|^2\mathcal N(P),\\
 (1-C|\kappa|^2)\mathcal N(P)&\le\mathcal N(\mathcal H_\kappa P)
                              \le(1+C|\kappa|^2)\mathcal N(P),
                  \qquad C\kappa_0^2\le1/2 .                     \tag{H4}
 \end{split}
\]
In particular the measured norms are equivalent. For every multi-index \(\alpha\), every \(B\ge0\) and \(|\kappa|\le\kappa_0\),
\[
    \sup_{|X|\le B}|\partial^\alpha P(X)|
        \le C_\alpha e^{C\Psi(B+5)}\mathcal N(P)
        \le 2 C_\alpha e^{C\Psi(B+5)}\mathcal N(\mathcal H_\kappa P).
                                                                  \tag{H5}
\]
The estimates are for the original harmonic polynomial and the measured norm of the exact singular probe. They do not bound the singular probe through \(R=0\).

## 2. The near-axis estimate with an arbitrarily small loss in the axial exponent

Set \(N=\mathcal N(P)\). We first prove, for every \(\epsilon>0\),
\[
  |P(X)|+|Q(X)|\le C_\epsilon N
       \exp\big[(\gamma+\epsilon)\Phi(|s|)+C_\epsilon\Psi(\rho+5)\big],
       \quad Q=\Omega(\Omega^2+1)(\Omega^2+4)P .                   \tag{H6}
\]
The separation of \(|s|\) from \(\rho\) in this bound is essential.

The polynomial \(Q\) is harmonic with opposite parity, by the angular commutation and exchange rules in **sp7-wedge.md**. On the open part of \(\mathcal A\), it is the same fifth-order operator applied to \(J P\), in the sense of distributions, because the five discarded angular modes are killed on the open interval. No derivative of the angular weight enters this identity. As in (W5), testing with a unit-radius radial mean kernel in ordinary Lebesgue measure gives for \(a<-3\)
\[
   |Q(X)|\le C(1+\rho)^5
           \exp\!\left(\gamma\sup_{|Y-X|\le1}\Phi(|Y|)
                                     +C\sqrt{1+\rho}\right)N.     \tag{H7}
\]
Indeed on this ball \(Y_a<-2,\ |Y|>1\), and its transverse radius is in \([2,\rho+1]\). The two additional inverse weight exponents are bounded by \(1+\sqrt{(\rho+1)/2}\). Derivatives of the kernel with the angular vector field have cost \(C(1+\rho)^5\). Reflection gives (H7) also on \(u<-3\). In particular \(N=0\) forces \(Q=0\) and then \(P=0\) by the full-circle gap. Assume \(N>0\) below.

For fixed \(\epsilon>0\) the elementary radial inequality
\[
         \gamma\sup_{0\le v\le r+t}\Phi(v)
             \le(\gamma+\epsilon)\Phi(r)+C_\epsilon(1+\Phi(t)),
                         \qquad r,t\ge0,                          \tag{H8}
\]
holds for both weights. In the logarithmic case \(\Phi\) is eventually increasing, and
\(\Phi((1+\eta)r)\le(1+\eta)^2\Phi(r)\). The same inequality holds for the power case. Take \(\eta>0\) sufficiently small and split into \(t\le\eta r\) and \(t>\eta r\), using boundedness on the initial compact interval in the first case and \(r+t\le(1+\eta^{-1})t\) in the second.

For a target \(X_0=(a_0,u_0,s_0)\) set \(h=\rho_0+5\), \(\rho_0=\sqrt{a_0^2+u_0^2}\). Use the line \((a_0+z,u_0-z,s_0)\), \(z=x+i y\), and the balls of **sp7-wedge.md** §3 on \(|x|=h+|y|\). These balls are in \(a\le-4\) or \(u\le-4\), respectively. All their points and unit neighborhoods have transverse radius at most \(C_0(h+|y|)\) and norm at most \(|s_0|+C_0(h+|y|)\). Apply (W6) to \(Q\) and use (H7)–(H8). The complex polynomial
\[
           F(z)= e^{-(\gamma+\epsilon)\Phi(|s_0|)}
                                  Q(a_0+z,u_0-z,s_0)/N
\]
satisfies \(\log^+|F|\le C_\epsilon\Phi(h+|y|)\) on those sloping sides. In fact the polynomial factors, ball volume and extra \(C\sqrt{h+|y|}\) in the logarithm all fit this bound. The shifted-sector argument (W8)–(W9) now gives \(\log^+|F(0)|\le C_\epsilon\Psi(h)\). The inverse symbol of the fifth-order angular operator is
\[
          \frac{1}{im(1-m^2)(4-m^2)}\qquad (|m|\ge3),
\]
which is absolutely summable. As in (W10) the full-circle supremum of \(P\) is bounded by a constant times that of \(Q\), and the right side of (H6) is constant on that circle. This proves (H6) also on the axis by continuity.

Taking \(\epsilon=1\) gives the first bound of (H5) for the values. Use a differentiated smooth radial mean kernel for fixed derivatives. The all-order version (W11) also holds with \(N\) since its proof uses only the resulting real ball supremum estimates. For later use, on real arguments,
\[
                         |P_n(X)|\le C N (R/2)^n.                \tag{H9}
\]
Indeed apply (W6) on the ball of radius four centered at zero, using the just proved bound there, and Cauchy's estimate on \(|\zeta|=2\) along each real unit direction.

## 3. Dilations on the measured exterior, including the thin axial region

For \(0<t\le1\) and \(j\ge1\), we claim
\[
 \left\|\mathbf 1_{\{tR\ge1\}}\,R^{-2j} J[P(t\,\cdot\,)]\right\|_w
                            \le C t^{2j-1/2}N .                  \tag{H10}
\]
The indicator and all additional cutoffs used here depend only on \(\rho,s\) and thus commute with \(J\).

We use the radial gain, for some \(c_0>0,\ R_0\ge2\),
\[
            \gamma(\Phi(R)-\Phi(tR))\ge c_0(1-t)\Phi(R)
                           \quad(R\ge R_0,\ tR\ge1).              \tag{H11}
\]
Indeed \(\Phi(v)/v\) is eventually increasing for both weights. If \(tR\) is in that final range, \(\Phi(tR)\le t\Phi(R)\). Otherwise \(\Phi(tR)\) is bounded independently, and one takes \(R_0\) large enough to ensure \(\Phi(tR)\le\Phi(R)/2\) in this case.

Fix \(\eta=c_0/2>0\). First restrict to
\[
                   (t\rho)^{-1/2}\le \eta\Phi(R).
\]
Since the angular weight is unchanged, there is a uniform bound
\[
       \frac{w(X)}{w(tX)}
       =\exp\!\left[-\gamma(\Phi(R)-\Phi(tR))
                              +(1-\sqrt t)(t\rho)^{-1/2}\right]
       \le C t .                                                  \tag{H12}
\]
For \(R\ge R_0\) the exponent is at most \(-c_0(1-t)\Phi(R)/2\). This gives the desired bound at \(t\ge1/2\), and at \(t<1/2\) use \(R\ge1/t\) and \(e^{-c_0\Phi(R)/4}\le C/R\). For \(R\le R_0\) use the bounded exponent on the restricted set and \(t\ge1/R_0\). Changing variables to \(tX\) now gives (H10) on this part: the volume norm costs \(t^{-3/2}\), the radial power gains \(t^{2j}\) and (H12) gains \(C t\). The new points are in the measured region and \(J[P(t\,\cdot\,)](X)=(JP)(tX)\).

On the remaining set
\[
                   (t\rho)^{-1/2}>\eta\Phi(R),\qquad tR\ge1,
\]
the ratio in (H12) can be unbounded. Instead \(t\rho\) is bounded by a fixed constant, since \(\Phi(R)\) is bounded below positively for \(R\ge1\). The near-axis bound (H6) gives
\[
        |P(tX)|\le C_\epsilon N\,\exp((\gamma+\epsilon)\Phi(tR)).
\]
Here \(\Phi(t|s|)\le\Phi(tR)+C\) by eventual monotonicity. Choose \(\epsilon>0\) small depending on \(c_0,\eta\). At \(R\ge R_0\) and \(t\le1/2\), (H11) absorbs \(\epsilon\Phi(tR)\) with at least \(c_0\Phi(R)/4\) remaining, since \(\Phi(tR)\le\Phi(R)\). At \(R\ge R_0\) and \(t\ge1/2\) use
\[
                      \rho^{-1/2}=\sqrt t\,(t\rho)^{-1/2}
                                     >\eta\Phi(R)/\sqrt2 .
\]
This term in the original weight absorbs \(\epsilon\Phi(tR)\) with a positive multiple of \(\Phi(R)\) left. Thus, adjusting constants on \(1\le R\le R_0\),
\[
                       w(X)|P(tX)|\le C N e^{-c\Phi(R)} .         \tag{H13}
\]
The right side is square integrable in the three real variables uniformly in \(t\). The weighted angular projection \(J\) is a contraction on each such slice. As \(R^{-2j}\le t^{2j}\), this part is bounded by \(C t^{2j}N\), completing (H10). In particular no use of a pointwise bound with the full isotropic exponent \(\Psi(R)\) has been made at large \(|s|\) in the small transverse region.

## 4. Exact summation of the singular radial corrections

For \(j\ge1\), write \(P_{\ge j}=\sum_{n\ge j}P_n\), \(P_{<j}=P-P_{\ge j}\). We need the full range including \(tR<1\):
\[
                  \mathcal N(R^{-2j}P_{\ge j}(t\,\cdot\,))
                          \le C t^j N,\qquad 0<t\le1 .            \tag{H14}
\]
When \(tR<1\), (H9) gives \(|P_{\ge j}(tX)|\le C N(tR)^j\). When \(tR\ge1\), (H9) gives \(|P_{<j}(tX)|\le C N(tR)^j\), by summing the factors \(2^{-n}\). For each of these estimates multiply by \(R^{-2j}\), use \(R\ge1\), and apply angular contraction. The resulting \(\mathcal N\) bound is \(C t^j N\) since \(\|1\|_w<\infty\). The remaining full-polynomial term on \(tR\ge1\) is bounded by (H10) and \(2j-1/2\ge j\). This proves (H14).

For \(n\ge j\) the exact denominator identity, by \(j-1\) integrations by parts, is
\[
 \frac{1}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
   =\frac{2^{-j}}{(j-1)!}
          \int_0^1 t^{n-j-1/2}(1-t)^{j-1}\,dt .                 \tag{H15}
\]
The exponent is \(n-j-1/2\) because the degree in (H3) is \(n\) itself. Consequently the norm of
\[
             R^{-2j}\sum_{n\ge j}
                  \frac{P_n(X)}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
\]
is bounded in \(\mathcal N\) by
\[
       \frac{C\,2^{-j}}{(j-1)!}N
                \int_0^1 t^{-j-1/2}(1-t)^{j-1} t^j\,dt
                        \le\frac{2C\,2^{-j}}{(j-1)!}N .
\]
This uses Minkowski and (H14), all sums over \(n\) being finite. For \(n<j\) each reciprocal product has absolute value at most one, including when some odd factors are negative. By (H9) the absolute value of the corresponding sum times \(R^{-2j}\) is at most \(C N\) on \(R\ge1\), with a constant independent of \(j\). Its \(\mathcal N\)-bound is at most \(C' N\) by integrability of \(w^2\).

Finally multiply the two estimates by \(|\kappa|^{2j}/(2^j j!)\) and sum for \(j\ge1\). This bounds the exact projected error by \(C(\exp(|\kappa|^2/2)-1)N\). For a finite polynomial the radial series converges also in ordinary weighted \(L^2(\mathcal A)\), by its absolute bound for \(R\ge1\) applied to each of the finitely many pieces. Thus the series just estimated indeed equals the measured error, and the triangle inequalities give (H4). This finishes (H5) as well.

## 5. Scope of the norm equivalence

The map \(P\mapsto J\mathcal H_\kappa P\) into \(L^2_w(\mathcal A)\) extends to the completion in \(N\) with the same upper and lower bounds. This follows immediately from (H4) applied to differences. Its range there is closed. The fixed-ball estimates (H5) make each Cauchy sequence locally convergent with all derivatives to a harmonic representative. To see that the representative determines the element, convergence on bounded full circles implies convergence of \(J P\) in the weighted norm on each bounded part of \(\mathcal A\) by angular contraction and finite volume. Thus the \(L^2_w\) limit of \(JP\) agrees there with the projection of the representative, and these bounded regions exhaust \(\mathcal A\). The equivalence claims no surjectivity onto the full ambient \(L^2_w\) space. Neither (H4) nor the exponential weights alone establish the smoothness of a boundary potential for any particular physical geometry.

**sp7-exact-sharp §§1–7**

# Failure of finite coefficient estimates with the exact singular Helmholtz factors

This note concerns a **linear dual space** of finite harmonic tests. The radial multiplier is exactly (K2) of **../mt-20261221/kelvin-01.md**, as in (H3) of **sp7-helmholtz.md**. No part of **review-critical** or the earlier sector Carleman argument is needed. We give a direct complex-line proof using all fixed transverse derivatives along the bisector and the half-plane logarithmic mean inequality. We do not infer impossibility of a nonlinear physical calibration from failure of a uniform bound on this linear space.

## 1. Statement

Use \(X=(a,u,s)\), \(R=|X|\), \(S(a,u,s)=(u,a,s)\) and azimuth \(\phi\) about the \(s\)-axis, so \(a=\rho\cos\phi,\ u=\rho\sin\phi\). Fix any integer \(m\ge1\), including the intended \(m=3\). Let \(\mathcal V\) consist of real finite sums \(P=\sum_n P_n\) of homogeneous harmonic polynomials of degree \(n\), antisymmetric under \(S\), with no full-circle azimuthal modes of absolute index less than \(m\). The conditions hold degree by degree by real dilation. Use
\[
 \begin{split}
   \mathcal H_\kappa P(X)&=\sum_n P_n(X) S_n(\kappa/R),\\
   S_n(q)&=\sum_{j\ge0}
       \frac{q^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} ,
 \end{split}                                                       \tag{U1}
\]
with any fixed real \(\kappa\ne0\), including arbitrarily small nonzero values. We take \(\kappa>0\) by evenness. Fix \(\gamma>0,\ \lambda\le1\), and put
\[
  \mathcal A=\{a<0,\ R\ge1\},\qquad
  dM=\mathbf 1_\mathcal A e^{-2\gamma\Phi_\lambda(R)}\,dX,\quad
                    \Phi_\lambda(R)=R^2/\log^\lambda(e+R).
\]

**Theorem.** For every nonzero real linear functional \(\Lambda\) on \(\mathcal V\) supported on finitely many homogeneous degrees, there is **no** constant \(C\) such that
\[
                 |\Lambda(P)|\le C\|\mathcal H_\kappa P\|_{L^2(dM)}
                                     \quad(P\in\mathcal V).       \tag{U2}
\]
The same holds for a nonzero complex-valued real-linear functional by taking a real component after rotation of phase. In particular for each fixed finite collection of coefficients and any prescribed values in their algebraic range, there are finite tests attaining those values whose exact norm on the right tends to zero. This last assertion is justified in §7. No claim of an exact zero norm for a nonzero test is made.

The norm here is larger than the projected one in (H1)–(H2), since both additional weights are at most one and the projection is orthogonal in the angular weight. Thus the negative conclusion also holds for those projected norms. Further shrinking the measured region cannot repair (U2). The proof requires the indicated full testing space. Restricting that space by other conditions is a separate issue.

## 2. The representing measure and its physical-coordinate potential

Suppose (U2) holds. The Hilbert space representation of the induced functional on the closure of the range gives a real \(f\in L^2(dM)\) with \(\Lambda(P)=\int \mathcal H_\kappa P\, f\,dM\). The range is well defined since \(|S_n(q)|\le e^{|q|^2/2}\), by the nonzero odd factors. Use the antisymmetrized measure
\[
                \mu=\tfrac12(f\,dM-S_\#(f\,dM)).
\]
It is supported in \(R\ge1,\ a\le0\) or \(u\le0\), with \(R\ge1\) in both cases. For every degree-\(n\) real harmonic \(H_n\) with angular gap \(|j|\ge m\), including those without antisymmetry,
\[
       \int H_n(X) S_n(\kappa/R)\,d\mu(X)
              =\Lambda\big((H_n-H_n\circ S)/2\big).              \tag{U3}
\]
Moreover for \(g(T)=T^2/\log(e+T)\) and some \(c>0\),
\[
                          \int e^{c g(R)}\,d|\mu|<\infty          \tag{U4}
\]
by Cauchy–Schwarz, since \(\Phi_\lambda\ge g\).

Set \(Y=X/R^2\) and use the real Helmholtz kernel
\[
 V(Z)=\int \frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}\,d\mu(X),
                  \qquad Z\in\mathcal C=\{Z_a>0,\ Z_u>0\}.        \tag{U5}
\]
The kernel has no outgoing prescription. Its exact real branch is chosen to match (U1). The sources are at \(|Y|=1/R\le1\) outside \(\mathcal C\). The integral solves the Helmholtz equation, is analytic in \(\mathcal C\) and also is defined and analytic on \(|Z|>1\), where these definitions agree. This follows by uniform analytic bounds on neighborhoods of compact subsets away from the closed source set and finiteness of the measure.

At zero we use a **formal** series obtained by integrating the Taylor coefficients of the individual kernels. For fixed \(X\), in the variables \(W=RZ\), \(\widehat Y=RY\), the kernel in (U5) becomes
\[
              \frac{\cos\big((\kappa/R)
                             \sqrt{(W-\widehat Y)\cdot(W-\widehat Y)}\big)}
                         {\sqrt{(W-\widehat Y)\cdot(W-\widehat Y)}} .
\]
The dot product is complex bilinear and the square root near \(W=0\) is positive there. This is uniformly bounded and holomorphic on \(|W|<1/4\), since \(|\widehat Y|=1\) and \(\kappa/R\) is bounded. Each fixed derivative at zero is thus bounded by a constant times a fixed power of \(R\), integrable by (U4). The coefficientwise series solves the formal Helmholtz equation.

For any homogeneous harmonic \(H_n\), the exact derivative formula is
\[
   H_n(\partial_Z)\frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}
                          \bigg|_{Z=0}
             =(2n-1)!! H_n(X) S_n(\kappa/R),                    \tag{U6}
\]
with \((-1)!!=1\). In fact \(H_n(\partial_Z)h(r)=H_n(Z-Y)(r^{-1}\partial_r)^n h(r)\) for \(r=|Z-Y|\). In differentiating a function of \(r^2\), every term with an index contraction vanishes against the trace-free symmetric tensor of the harmonic polynomial, leaving exactly the displayed radial operator. At zero the sign \((-1)^n\) arises from \(H_n(-Y)\). Apply the operator to each term of \(\cos(\kappa r)/r\). After removal of \((2n-1)!!r^{-2n-1}\) the coefficient of \((\kappa r)^{2j}\) is
\[
     \frac{(-1)^j\prod_{\ell=0}^{n-1}(2\ell+1-2j)}
             {(2j)!(2n-1)!!}
       =\frac{1}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
\]
For example the equality follows by taking the ratio at \(j+1\) and \(j\), equal on both sides to \(1/[2(j+1)(2n-1-2j)]\), and using value one at zero. Finally \(H_n(Y)=R^{-2n}H_n(X)\), \(r=1/R\), proving (U6).

## 3. Removing the untested angular modes and constructing the comparison wave

For each \(n\) choose the real spherical harmonic \(A_n\) of degree \(n\), antisymmetric under \(S\) and in the full angular gap \(|j|\ge m\), representing the functional in (U3) times \((2n-1)!!\) under the unit sphere inner product. More precisely for every real homogeneous harmonic \(H_n\) of that degree in the angular gap,
\[
         \int_{S^2} H_n(\omega) A_n(\omega)\,d\omega
                    =(2n-1)!!\,\Lambda((H_n-H_n\circ S)/2).
\]
This is finite-dimensional representation; the symmetric subspace is perpendicular to the antisymmetric one by invariance of area. Only finitely many \(A_n\) are nonzero, and some \(A_n\) is nonzero by assumption. Put
\[
             A(\omega)=\sum_n(i\kappa)^{-n}A_n(\omega),\qquad
             U_*(Z)=\int_{S^2} e^{i\kappa Z\cdot\omega}
                                                A(\omega)\,d\omega .
\]
This auxiliary entire Helmholtz solution is real on real \(Z\), by \(A(-\omega)=\overline{A(\omega)}\). It is used solely to represent the putative finitely supported functional. Orthogonality of different harmonic degrees gives
\[
           H_n(\partial_Z)(V-U_*)(0)=0
                   \quad \text{formally for all }H_n
                              \text{ in the angular gap},        \tag{U7}
\]
by (U3) and (U6).

Let \(\Omega=Z_a\partial_{Z_u}-Z_u\partial_{Z_a}\) and
\[
           D=\Omega\prod_{j=1}^{m-1}(\Omega^2+j^2),
                      \qquad W_0=D(V-U_*).
\]
This angular differential operator commutes with the Laplacian. For the pairing at zero,
\[
                 H_n(\partial)(D F)(0)=-(D H_n)(\partial)F(0).
\]
Indeed for a rotation by \(\theta\) in the transverse plane, replacing \(F\) by \(F\circ R_\theta\) replaces \(H_n\) by \(H_n\circ R_{-\theta}\) on the other side. Differentiate at zero and use oddness of the polynomial in \(\Omega\). The polynomial \(D H_n\) is harmonic of the same degree and has the required angular gap, so (U7) gives zero for every harmonic pairing with \(W_0\). The entire formal Taylor series of \(W_0\) vanishes. Otherwise its first nonzero homogeneous term would be harmonic by the Helmholtz equation, and pairing with that term would give the positive sum of squared real coefficients times multi-index factorials. The argument is coefficientwise; no convergence of the series of \(V\) at zero has been assumed.

## 4. Complexification along the bisector and the critical bound

Use orthogonal real coordinates
\[
              t=(Z_a+Z_u)/\sqrt2,\qquad x=(Z_a-Z_u)/\sqrt2,
                         \qquad s=Z_s .
\]
For each fixed pair of transverse derivative orders \(\alpha=(\alpha_x,\alpha_s)\) consider
\[
                 F_\alpha(t)=\partial_{x,s}^\alpha W_0(t,0,0).
\]
We will continue this function in the one variable \(t\). The use of **all** transverse derivatives is important, since one line trace alone would generally be insufficient.

For fixed \(b>0\), consider
\[
           \mathcal D_b=\{t\ne0:\Re t>|\Im t|+b|t|^2\}.
\]
The two roots of the complex squared distance to \(Y\) on the bisector are
\[
                      Y_t\pm i\sqrt{Y_x^2+Y_s^2} .
\]
Both are outside the sector \(\Re t>|\Im t|\), because \(Y_t\le|Y_x|\). For \(t\) in the closure of \(\mathcal D_b\) other than zero, each root is at distance at least \(b|t|^2/\sqrt2\), by the two supporting lines. The squared distance has a holomorphic square root on the larger open sector, fixed by the positive square root on the positive real axis, since the sector is simply connected and the roots are absent. All the indicated derivatives of each kernel at \((t,0,0)\) have this same continuation: differentiate the function of the squared distance near a positive real \(t\) and use the chosen square root in the resulting finite expressions. The angular operator contributes only polynomial coefficients. For \(t\in\overline{\mathcal D_b}\setminus\{0\}\), \(|t|\le1/b\), and the roots remain bounded, so for some constants depending on \(b,\alpha,m,\kappa\),
\[
 \left|\partial_{x,s}^{\alpha}D
             \frac{\cos(\kappa|Z-Y|)}{R\,|Z-Y|}
                               \bigg|_{(t,0,0)}\right|
                    \le C_\alpha(1+|t|^{-M_\alpha}) .            \tag{U8}
\]
Here and below the complex notation denotes that continuation. This follows by the two root distance bounds, the bounded numerator and its fixed derivatives in the squared distance, and \(1/R\le1\). The bound is uniform in \(X\). On compact subsets of the open sector the distance to the roots is bounded away from zero, so the integrals define holomorphic functions there. In particular they are continuous at the finite nonzero boundary points of \(\mathcal D_b\).

For the differentiated kernel in (U8), denote its Taylor coefficients on the bisector at zero by \(c_l(X)\). The scaled expression used in §2 shows that
\[
                |c_l(X)|\le C_\alpha R^{|\alpha|}(C_0 R)^l       \tag{U9}
\]
for a fixed \(C_0>1\). The angular operator has degree zero under dilation, and the fixed transverse derivatives cost \(R^{|\alpha|}\). Cauchy estimates on a smaller common ball in the scaled variables give (U9) and convergence to the individual kernel for \(C_0 R|t|<1\), consistently with the chosen branch. The corresponding coefficients of \(\partial_{x,s}^\alpha D U_*\) are obtained by integrating these \(c_l\), by the vanishing formal Taylor series of \(W_0\).

We claim that for some positive constants, for all sufficiently small \(t\) in the closed domain other than zero,
\[
                          |F_\alpha(t)|
                    \le C_\alpha e^{-c_\alpha g(1/|t|)}.         \tag{U10}
\]
Here is the remainder estimate. Put \(T=1/|t|,\ \delta=1/(2C_0)\), and \(N=\lfloor \eta g(T)\rfloor\) for a sufficiently small fixed \(\eta>0\). Subtract the Taylor polynomials through degree \(N-1\) from the individual differentiated kernels and from the corresponding differentiated comparison wave. Their integrated polynomial difference is zero by §3. The entire comparison wave has remainder \(O_\alpha(2^{-N})\) for \(|t|\le1/2\), by Cauchy on the unit circle. For \(R\le\delta T\), (U9) gives an individual remainder at most \(2C_\alpha R^{|\alpha|}2^{-N}\), integrable with this same exponential factor by (U4).

For \(R>\delta T\), the actual kernel in (U8) is bounded by \(C_\alpha(1+T^{M_\alpha})\). The truncated polynomial is bounded by
\[
             C_\alpha R^{|\alpha|}N
                        \max\!\left(1,(C_0 R/T)^N\right).
\]
There is \(c_\delta>0\) such that for all large \(T\) and \(R>\delta T\),
\[
          g(R)\ge c_\delta g(T)\big(1+\log^+(C_0R/T)\big).
\]
Indeed on \([\delta T,T]\) use \(g(\delta T)\ge\delta^2 g(T)\), and on \([T,\infty)\) use that \(g(R)/R\) increases and the linear ratio dominates the logarithm. Choose \(\eta\) small enough that \(\eta/c_\delta<c/4\), using the constant in (U4). The last maximum is then at most \(e^{c g(R)/4}\). The fixed powers of \(R,T\) and \(N\) are bounded jointly by \(C e^{c g(R)/4}\) since \(T<R/\delta\). Thus both high-\(R\) contributions integrate to at most \(C e^{-c g(\delta T)/2}\) by (U4). This proves (U10) for every fixed pair \(\alpha\).

## 5. Critical flatness forces a true identity on the open wedge

The map \(t=1/(b+\sqrt\zeta)\), with the principal square root, sends \(\Re\zeta>0\) into \(\mathcal D_b\). Indeed \(\Re(1/t)> b+|\Im(1/t)|\) is exactly the defining inequality. Therefore
\[
                         H_\alpha(\zeta)
                            =F_\alpha(1/(b+\sqrt\zeta))
\]
is bounded holomorphic in the right half-plane with continuous boundary values at all finite points. At large boundary parameter \(|v|\), (U10) gives
\[
             |H_\alpha(iv)|\le C\exp(-c'|v|/\log(e+|v|)).
\]
It follows that \(H_\alpha=0\). To verify this step, if \(H_\alpha\) were nonzero choose \(A_0>0\) with \(H_\alpha(A_0)\ne0\), and normalize by a constant so \(|H_\alpha|\le1\). Apply the subharmonic logarithmic mean inequality to \(H_\alpha(A_0(1+z)/(1-z))\) on circles \(|z|=r<1\). Fatou's lemma for the nonnegative negative logarithm as \(r\uparrow1\) gives
\[
   \int_\mathbb R -\log|H_\alpha(iv)|
                       \frac{A_0\,dv}{\pi(A_0^2+v^2)}
                          \le -\log|H_\alpha(A_0)|<\infty .
\]
But the boundary estimate forces divergence by the integral of \(1/(v\log v)\) at infinity. This proves the asserted vanishing.

Consequently \(\partial_{x,s}^\alpha W_0(t,0,0)=0\) on \(0<t<1/b\) for every \(\alpha\). Differentiating in real \(t\) gives the full jet zero at each of those interior points. Real analyticity in the true open wedge \(\mathcal C\) gives \(D V=D U_*\) on a nonempty open subset and then throughout \(\mathcal C\). Since the sources in (U5) lie in the closed unit ball, the equality continues to the entire connected exterior \(|Z|>1\), which meets \(\mathcal C\) in an open subset. This step concerns only the auxiliary potential of (U5).

## 6. Incompatible incoming and outgoing coefficients

For \(r\to\infty,\ \omega\in S^2\), expansion of the distance in (U5) gives
\[
   D V(r\omega)
       =\frac{e^{i\kappa r} B(\omega)+e^{-i\kappa r}B(-\omega)}
                    {2r}+O(r^{-2}),\qquad
       B(\omega)=D_\omega\int e^{-i\kappa\omega\cdot Y}\,\frac{d\mu(X)}R .
                                                                    \tag{U11}
\]
Indeed \(|r\omega-Y|=r-\omega\cdot Y+O(r^{-1})\) and the expansion after removal of \(r\) is uniform with any fixed number of angular derivatives, by the smooth Taylor expansion in \(1/r\) for \(|Y|\le1\). The angular rotation derivative commutes with the antipodal map. This proves the **plus** relation in (U11) also after applying \(D\).

In the sphere integral defining \(U_*\), the rotation derivative transfers to \(A\) by rotating the variable of integration together with the observation point. Write \(C(\omega)=D_\omega A(\omega)\). Then
\[
          D U_*(r\omega)
          =\frac{2\pi}{i\kappa r}
                \left[e^{i\kappa r} C(\omega)
                              -e^{-i\kappa r} C(-\omega)\right]
                                         +O(r^{-2}).             \tag{U12}
\]
For a direct proof, in the sphere integral use \(\tau=\omega\cdot\omega'\) and integrate \(C(\omega')\) first around the latitude, with azimuthal measure \(d\varphi\). The result is a polynomial in \(\tau\), since \(C\) is a polynomial restricted to the sphere and odd powers of the transverse displacement integrate to zero. Its endpoint values are \(2\pi C(\pm\omega)\). Two integrations by parts in \(\tau\in[-1,1]\) give (U12).

Comparing the two coefficients in (U11)–(U12) is legitimate since \(\kappa\ne0\): one may take sequences with \(\kappa r\equiv0\) and \(\pi/2\pmod{2\pi}\). The plus and minus relations force \(C=0\) on the sphere. This is impossible since \(A\ne0\) and all its modes satisfy \(|j|\ge m\), on which the multiplier of \(D\) is nonzero. This proves failure of (U2) for the exact (U1).

## 7. Simultaneously prescribing finitely many rows with arbitrarily small norm

Let \(L:\mathcal V\to E\) collect finitely many real homogeneous coefficient functionals, and take \(E\) to be its range. Write \(\|P\|_*=\|\mathcal H_\kappa P\|_{L^2(dM)}\). Define \(p(y)=\inf_{LP=y}\|P\|_*\). This finite seminorm on \(E\) must be identically zero. If \(p(y_0)>0\), the nonzero linear functional on the span of \(y_0\) taking \(y_0\) to \(p(y_0)\) extends to \(E\) dominated in absolute value by \(p\), by real Hahn–Banach. Composing with \(L\) would contradict (U2). Thus each fixed list in the range has exact finite-test realizations with norms tending to zero. Equivalently tests with any prescribed finite initial block deleted are dense in the full test completion. This density is in the dual test norm; it is **not** an assertion that any physical data can be calibrated with small changes.

**cost8-axis**

# 由缝上零法导恢复四次壁迹的解析性

## 1. 结论

在实半盒
\[
     0<a<1,\quad |u|<1,\quad |s|<1
\]
内令 \(F\) 为 \((\Delta+\kappa^2)F=0\) 的解，\(|\kappa|\le\kappa_*\)。在闭底面局部连续，且 \(M=\|F\|_\infty<\infty\)。假定
\[
        F(0,u,s)=u^4 b(s)-d\,u^3,\qquad
        F_a(0,0,s)=0\quad (|s|<1),                                  \tag{A1}
\]
其中 \(d\) 为常数（可取 \(d=\delta c\)）。第二式只须按 \(a\downarrow0\) 的单侧导数理解。实解或复解均可。

有 \(r_*,C>0\)，只依赖固定盒和 \(\kappa_*\)，使每个 \(|s_0|\le1/2\) 处 \(b\) 解析延拓到 \(|s-s_0|<r_*\)，\(F\) 解析延拓到
\[
                |a|,|u|,|s-s_0|<r_*
\]
的整复盘，且这两个延拓的模和 \(|d|\) 都不超过 \(C M\)。特别地，不需要预先控制 \(b\) 的任何高阶导数，也不需要独立控制 \(F\) 的高阶范数。对固定尺寸的其他内外半盒，只改变常数。结论对 \(\kappa=0\) 一致有效，且所有构造为线性。

## 2. 消去 \(u\) 和初始界

以下各步在固定内盒完成，允许有限次固定缩小，最后保留 \(|s|\le1/2\)。先把 \(F\) 关于 \(a\) 奇延拓为分布 \(F^o\)。则
\[
                    W=\partial_u^5 F^o
\]
在整盒满足同一齐次方程。为验证，不必假设 \(b\) 光滑。对测试函数 \(\phi\) 在正半盒取
\(\psi(a,u,s)=\partial_u^5[\phi(a,u,s)-\phi(-a,u,s)]\)，故底面处 \(\psi=0\)。乘一维截断 \(\chi_\varepsilon(a)\)，在 \(a\le\varepsilon\) 为零，\(a\ge2\varepsilon\) 为一，第 \(j\) 阶导数至多 \(C_j\varepsilon^{-j}\)。用齐次方程配对 \(\chi_\varepsilon\psi\)。交换项
\(2\chi_\varepsilon'\psi_a+\chi_\varepsilon''\psi\)
为 \(O(\varepsilon^{-1})\)，支撑于厚 \(O(\varepsilon)\) 的条带。它与 \(F(0,u,s)\) 的积分精确为零，因每项带五次 \(u\) 导数。与 \(F(a,u,s)-F(0,u,s)\) 的积分由连续性趋零。于是 \(\int_{a>0} F(\Delta+\kappa^2)\psi=0\)，这正是所需断言。

\(W\) 有统一的解析估计，仅用 \(M\)。具体地，将 \(W\) 乘 \(e^{\kappa y}\) 加一个实变量成为调和分布。在任一固定内球上与固定小的光滑径向单位平均核卷积，即得该分布本身。可先对分布光滑化用球平均，再取分布极限。将五个导数移到核上便得函数模至多 \(C M\)。再用内球调和 Poisson 核的解析性，在更小的固定复球内也有模界 \(C M\)，所有固定阶导数有同型界。下文对其他有限阶分布也使用同一论证。


在 \(a>0\) 上 \(\partial_u^5 F=W\)。故
\[
       F(a,u,s)=\sum_{j=0}^4 c_j(a,s)u^j+
                   \int_0^u \frac{(u-v)^4}{4!} W(a,v,s)\,dv .
\]
取内区间五个互异的固定 \(u\)，解固定插值矩阵，得 \(c_j\) 都连续至底面，模不超过 \(C M\)。\(W\) 为奇函数，在 \(a=0\) 为零，故底面上的系数就是 (A1) 的系数。特别地 \(|d|\le C M\)。

在 \((a,s)\) 平面写
\[
 D=\partial_s^2+\kappa^2,\qquad L=\partial_a^2+D,\qquad
 \begin{array}{ll}
   g=F(a,0,s),& P=Lg=-\partial_u^2F(a,0,s),\\
   Q=L^2g=\partial_u^4F(a,0,s),&
   R=L^3g=-\partial_u^6F(a,0,s)=-W_u(a,0,s).
 \end{array}
\]
这些等式在正侧由原方程给出。\(g,P,Q\) 连续至边界，模不超过 \(C M\)，\(R\) 已解析跨界且有统一复界。底面有
\[
             g=g_a=P=0,\qquad Q=24b .                                 \tag{A2}
\]

## 3. 降六阶为二阶

在正侧定义
\[
             Z=4Dg_a-2a D P+\tfrac a2 Q-\tfrac{a^2}2 Q_a .
\]
则
\[
 \boxed{\displaystyle
         LZ=-\tfrac32 aR-\tfrac12 a^2R_a=:\mathcal R,\qquad
          Z(0,s)=0,\qquad Z_a(0,s)=12 b(s).}                           \tag{A3}
\]
确实 \(L(4Dg_a)=4D P_a\)，第二项给 \(-4D P_a-2a DQ\)，第三项给 \(Q_a+aR/2\)，最后一项给 \(-Q_a-2aQ_{aa}-a^2R_a/2\)。合并用 \(LQ=R\)。边界上 \(g_{aa}=P-Dg=0\)，代入 \(Z,Z_a\) 即得。右端 \(\mathcal R\) 的解析界已知，未对 \(b\) 作任何无界除法。

以下补充低正则性时的边界解释。若最初解光滑到壁，可直接跳到第 4 节。首先 \(g\) 的奇延拓在二维上满足
\(L g^o=P^o\)，
用第 2 节的薄条带论证，此时 \(g(0,s)=0\)。因此 \(\Delta g^o=P^o-\kappa^2 g^o\) 有界，\(g^o\) 至少 \(C^1\)。具体地，截取局部右端与二维对数核卷积，一阶核局部可积，平移在局部 \(L^1\) 中连续，故获得连续梯度；剩项调和。这保证原来在 (A1) 给的单侧 \(g_a\) 点值也就是其分布迹。


其次对任何紧支光滑 \(\varphi(s)\)，\(Q_\varphi(a)=\int Q(a,s)\varphi(s)\,ds\) 满足
\(Q_\varphi''=R_\varphi-Q_{D\varphi}\)，右端连续至 \(a=0\)。故 \(Q_\varphi\) 为至界 \(C^2\)。同理 \(P_\varphi,g_\varphi\) 有所需的单侧各阶，依次用
\(P_\varphi''=Q_\varphi-P_{D\varphi}\)，
\(g_\varphi''=P_\varphi-g_{D\varphi}\)。
因此 (A3) 的边界等式按 \(s\) 分布成立。上述迹连续依赖测试函数，可在任一固定小正 \(a\) 取初值，按这些一维等式积分至零。对分离变量测试函数核实的分布式也给一般测试函数，例如在包含支撑的矩形上对光滑函数作 Fourier 展开并在两变量分别加紧支截断。

## 4. 解析特解与奇延拓

令
\[
   Z_0(a,s)=\sum_{j\ge0}
       \frac{(-1)^j}{(2j+1)!}
           \int_0^a (a-v)^{2j+1} D^j \mathcal R(v,s)\,dv .
\]
这是 \(L Z_0=\mathcal R\) 的解析特解，零值、零法导给在 \(a=0\)。积分沿直段，逐项两次 \(a\) 微分给方程。由 \(\mathcal R\) 的已知解析界，固定缩小 \(s\) 盘后有
\(\|D^j\mathcal R\|\le C M C_1^{2j}(2j)!\)，
故在固定小复盘上级数正规收敛，模至多 \(C M\)。

\(Z-Z_0\) 有零值，因此它的奇延拓是分布齐次解。这可先在 \(s\) 测试后用 (A3) 的一维迹验证，零值消去一阶跳跃的分布项，跨界法导相等。要使常数不依赖高阶导数，记 \(g^e,P^e,Q^e\) 为三个连续函数的偶延拓；则
\[
       Z^o=4D\partial_a g^e-2a D P^e
                        +\tfrac a2 Q^e-\tfrac{a^2}2 \partial_a Q^e .
\]
这是精确分布恒等式，因为一阶微分连续偶延拓时没有附加面测度。右侧仅为固定阶数的、系数有统一模界 \(C M\) 的分布。对 \((Z-Z_0)^o\) 作第 2 节同样的调和提升、径向卷积和 Poisson 核估计，得到统一解析界 \(C M\)。于是 \(Z\) 解析跨界。由 (A3)，\(b(s)=Z_a(0,s)/12\) 在固定稍小复盘解析且有上界 \(C M\)。若先按分布取迹，连续性给逐点相等。


## 5. 整个解的解析恢复

设 \(f(u,s)=u^4 b(s)-d u^3\)，按上节已有固定复域估计。取
\[
       F_0(a,u,s)=\sum_{j\ge0}
             \frac{(-1)^j a^{2j}}{(2j)!}
                     (\partial_u^2+\partial_s^2+\kappa^2)^j f(u,s).
\]
同样由 Cauchy 估计和几何求和，在固定小复盘上给出解析齐次解，模至多 \(C M\)。真实 \(F-F_0\) 有平面零迹，其奇延拓按第 2 节的截止证明为分布齐次解。由调和提升的统一内解析界，即得所求的 \(F\) 解析延拓与模上界。所有固定缩小次数有限，依赖的是盒的内余量与 \(\kappa_*\)，对 \(|s_0|\le1/2\) 一致。

上述代价没有使用 \(\kappa\) 的下界，没有把有限阶 \(C^m\) 常数当作解析常数，也不假设存在全空间出射延拓。这里用 (A1) 的三次项系数为常数：第 3–4 节仅凭第五次 \(u\) 导数的消去、二阶平面迹为零和轴上条件就能恢复 \(b\)，而第 5 节恢复整个 \(F\) 时还需另一个系数也解析。

**cost8-root**

# 体势的单点估计及其非负零面

沿用 sharp-plan 的缩放坐标 \(X=(a,u,s)\)，局部缝为 \(a=u=0\)。取固定的 \(\lambda>1\)，记
\[
   \Phi(t)=t^2/\log^\lambda(e+t),\qquad
   M_n=[n!\log^{\lambda n}(e+n)]^{1/2},\quad M_0=1,\qquad
   L_n=\sqrt{n\log^\lambda(e+n)}\quad(n\ge1).
\]
下述估计只在原点取 Taylor 多项式，不由所有阶在整个邻域内的 Gevrey 导数上界推出。

## 1. 势的估计

设实源 \(q\) 支撑在固定球内，积分在 \(a'<0\) 上取，\(Y=(a',u',s')\)。记 \(d_Y=|a'|\)，\(R=|Y|\)。假设有 \(\gamma>0\) 使每个固定 \(j\) 的
\[
                A_j=\int |q(Y)|\,d_Y^{-j}
                            e^{\gamma\Phi(1/R)}\,dY <\infty .          \tag{H1}
\]
允许随固定的 \(j\) 改变常数。若指数写为 \(\Phi(r/R)\) 且尺度 \(r>0\) 已经固定，也有 (H1)，只需将 \(\gamma\) 下调到依赖该尺度的正数。本文不要求这个指数在尺度趋零时仍保持正下界。

令 \(V=\Gamma_\kappa*q\)，
\(\Gamma_\kappa(X)=\cos(\kappa|X|)/(4\pi|X|)\)，
整体负号亦可，\(|\kappa|\le \kappa_*\)。在半盒 \(a\ge0\) 中 \(V\) 光滑到界，流体中满足 \(\mathcal L V=(\Delta+\kappa^2)V=0\)。对每个固定的多重指标 \(\sigma\)，\(p=|\sigma|\)，都有
\[
 \begin{split}
 \left|\partial^\sigma V(X)-T_{n-1}\partial^\sigma V(X)\right|
           &\le C_p^{n+1} A_{p+1}\, M_n |X|^n,\qquad n\ge1,\\
 \left|[\partial^\sigma V]_n(Z)\right|
           &\le C_p^{n+1} A_{p+1}\, M_n |Z|^n,\quad Z\in\mathbb C^3 .
 \end{split}                                                         \tag{H2}
\]
第一行的 \(X\) 为真实半盒中的点，\([\,]_n\) 表示在原点的第 \(n\) 次齐次项。关键是 \(A_{p+1}\) 的指标与 Taylor 阶数 \(n\) 无关。

确实，对实 \(a\ge0\) 有 \(|X-Y|\ge d_Y\)，故每个固定阶核导数至多为 \(C_p d_Y^{-p-1}\)。可逐阶受控微分直至边界。对每个源点，核在以原点为心的复球 \(|Z|\le c_0R\) 中有固定平方根支，因为
\[
       |(Z-Y)\cdot(Z-Y)-R^2|
                    \le(2c_0+c_0^2)R^2 .
\]
取小 \(c_0\)，在该球的稍小球上 \(\sigma\) 阶核导数至多 \(C_p R^{-p-1}\)，由 Cauchy 在固定比例的球上求导即可。以一复变量限制于直线，得第 \(j\) 次齐次项界
\[
                   C_p R^{-p-1}(C|Z|/R)^j .
\]
当 \(|X|\le c_1 R\) 时用几何余项；其余点用真实核界和上述前 \(n\) 项的和，注意此时 \(|X|/R\ge c_1>0\)。合并后，核的整段 Taylor 余项有上界
\[
                 C_p^{n+1}d_Y^{-p-1} (|X|/R)^n .
\]
故只须估计
\[
                 \sup_{t>0} t^n e^{-\gamma\Phi(t)}
                                        \le C^{n+1}M_n .             \tag{H3}
\]

当 \(t\le L_n\)，用 \(L_n^n\le e^{n/2}M_n\)。当 \(t=L_n v,\ v\ge1\)，由
\[
 \log(e+L_n v)\le C_\lambda\log(e+n)\log(e+v)
\]
得 \(\Phi(L_n v)\ge c_\lambda n v^2/\log^\lambda(e+v)\)。函数
\(v\exp[-\gamma c_\lambda v^2/\log^\lambda(e+v)]\)
有界，故 (H3) 成立。把核余量乘 \(|q|\) 积分并使用 (H1)、(H3)，就得到 (H2)。复齐次项的界由同一估计给出，零阶直接用实核界。

## 2. 根的准确范围

取实场 \(F=P+V\)，\(P\) 在原点实解析，\(F\) 在正半盒满足 \(\mathcal L F=0\)。例如在 cost8-axis 的条件下，\(P\) 的解析性也可由该处的轴向引理获得。于是 (H2) 的两条界对 \(F\) 也成立，右边的 \(A_{p+1}\) 可换成 \(A_{p+1}+\|P\|_{\rm an}\)，其中后者是在固定小复球上的上确界，并允许调整 \(C_p\)。

假设所有小 \(s\) 上
\[
 P(0,u,s)=u^4 b(s)-\delta u^3,\qquad P_a(0,0,s)=0,\qquad
 V=V_a=V_u=V_{uu}=0\quad (a=u=0).
\]
于是 \(F=F_a=F_u=F_{uu}=F_{aa}=0\) 于该缝，最后一项由方程与 \(F_{ss}=0\) 得。记
\[
  A=F_{uuu}(0)/6=-\delta+V_{uuu}(0)/6,\qquad
  B=F_{au}(0),\qquad h_*=-A/B .
\]
所需横截条件是 \(B\ne0\)。在计划中的高频源下，\(V_{au}(0)=0\)，因此 \(B=P_{au}(0)=1+O(\delta)\)。具体说，对负半空间外按零延拓的源，假设每个 \((\rho,s)\) 上角模 \(0,\pm1,\pm2\) 均为零。中心在缝上的 \(\partial_a\partial_u\Gamma_\kappa\) 核仅有二阶角模，故该导数积分为零。亦可仅要求 \(V\) 在 \(C^2\) 中足够小。若只给出列明的四条轴零式，混合导数应另核实，因二次齐次项 \(au\) 本身就满足这些轴零式。

若 \(h_*>0\)，则原点附近有光滑非负零图 \(a=H(u,s)\)，经过原点且与平面相切。在计划的尺度上，若 \(|V_{uuu}(0)|\le C(\delta r+\delta^2)\)，取 \(r,\delta>0\) 充分小即满足此正性。更一般地，若已给定经过原点的光滑非负零图，即使 \(h_*=0\)，下述估计仍对它成立。结论是在一个固定小实圆盘内，常数 \(C\) 与 \(n\) 无关，
\[
         |H(u,s)-T_{n-1}H(u,s)|
                    \le C^{n+1}M_n |(u,s)|^n,\qquad n\ge1 .       \tag{H4}
\]

事实上，对有界的 \(h\ge0\)，令
\[
 \begin{aligned}
 J(u,s,h)={}&\tfrac12\int_0^1 (1-v)^2 F_{uuu}(0,vu,s)\,dv\\
 &+h\int_0^1 F_{au}(0,vu,s)\,dv\\
 &+u h^2\int_0^1 (1-v)F_{aa}(vu^2h,u,s)\,dv .
 \end{aligned}                                                     \tag{H5}
\]
先沿 \(a\) 做二阶积分展开，再用缝上的消失式展开前两项，严格得到
\[
          F(u^2h,u,s)=u^3J(u,s,h),\qquad J(0,0,h)=A+Bh .
\]
这个等式对 \(u\) 两种符号成立，定义右端不涉及除以 \(u\)。当 \(h_*>0\) 时直接在 \(h_*\) 邻域用光滑隐函数定理得正根 \(h(u,s)\)，令 \(H=u^2h\)。

任一已给定的光滑非负零图经过原点时，\(\nabla H(0,0)=0\)。缩小邻域使 \(|H_u|\le1/2\)。事实上 \(H(0,s)=0\) 对所有小 \(s\) 成立。否则令 \(d=H(0,s)>0\)，代入 \(u=d\) 得 \(d/2\le H(d,s)\le3d/2\)。而缝上逐 \(s\) 展开给出
\[
         F(a,u,s)=F_{au}(0,0,s)au+O((a+|u|)^3),
\]
其系数在小邻域中绝对值有正下界，余项一致，故 \(F(H(d,s),d,s)\ne0\) 于足够小的 \(d\)，矛盾。由非负性还得 \(H_u(0,s)=0\)，沿 \(u\) 用积分余项可写 \(H=u^2h\)，\(h\ge0\) 光滑。由连续性 \(J(u,s,h(u,s))=0\) 包括 \(u=0\)，故 \(h(0,0)=h_*\)。

## 3. 由场估计到零图估计

对每个 \(N\ge1\)，用各自原点的 \(T_{N-1}\) 替换 (H5) 的三个场导数，所得多项式记为 \(J_N\)。令 \(z=(u,s)\)。对小实 \(z\) 与有界实 \(h\ge0\)，三个积分中的评价点均有范数 \(\le C|z|\)，于是 (H2) 给出
\[
               |J(z,h)-J_N(z,h)|\le C^{N+1}M_N|z|^N.                \tag{H6}
\]
这里 \(p\le3\)，只消耗固定的 \(A_3,A_4\) 与解析场界。尤其没有 \(|z|/|u|\) 的损失。

在复区域 \(|h-h_*|\le2,\ |z|\le c/L_N\) 有
\[
             |J_N(z,h)-(A+Bh)|\le C|z|                            \tag{H7}
\]
且 \(c\) 可与 \(N\) 无关。因为对 \(1\le j<N\) 有 \(M_j\le L_j^j\le L_j L_N^{j-1}\)，三个场导数的正次齐次项代入后由 (H2) 分别至多为
\[
             C^2|z|\sum_{j=1}^{N-1} L_j(C|z|L_N)^{j-1}\le C'|z|
\]
只要 \(Cc\le1/2\)。第三项的常数系数也乘 \(u h^2\)。在 \(|h-h_*|\le1\) 内，用 Cauchy 对 \(h\) 求导，得 \(|\partial_h J_N-B|\le C'|z|\)。再减小 \(c\)，映射 \(h\mapsto h-J_N(z,h)/B\) 在该闭盘内自映且压缩率至多 \(1/2\)，从而有一致有界的全纯根 \(h_N(z)\)，实输入时为实。取固定实圆盘使 \(|h(z)-h_*|\le1\)，再令 \(c/L_1\) 小于该盘半径。对实 \(|z|\le c/L_N\)，由 (H6) 和压缩率得到
\[
             |h(z)-h_N(z)|\le 2|B|^{-1}|J_N(z,h(z))|
                         \le C^{N+1} M_N |z|^N .                     \tag{H8}
\]
这里仅对真根 \(h(z)\) 使用 (H6)，故即使 \(h_N\) 取负值也没有把真实场延续到负半空间。

(H8) 说明 \(h_N\) 和 \(h\) 的 \(T_{N-1}\) 完全相同。沿复直线用 Cauchy 估计，当 \(|z|\le c/(2L_N)\)，\(h_N\) 的 Taylor 余项至多为 \(C(L_N |z|/c)^N\)。当 \(|z|\ge c/(2L_N)\) 仍在所取小实圆盘内，真根 \(h\) 有界，而上面相同的 Taylor 多项式至多为
\[
    C\sum_{j<N} (L_N|z|/c)^j\le C^{N+1}(L_N|z|)^N .
\]
用 \(L_N^N\le e^{N/2}M_N\) 即证 \(h\) 有 (H4) 的同型估计。乘上 \(u^2\)，阶数平移两位，并用 \(M_{n-2}\le M_n\)，即可得 (H4)，\(n=1,2\) 直接由有界性得出。

以上传递证明只要求势已满足 (H1)，不提供产生该源的逆算子，也不宣称临界指数的源必定存在。

## 4. 混合导数的反检验

单就真实体势而言，四条轴零式确实没有强迫 \(V_{au}\) 小。以 \((a',u')=\rho(\cos\theta,\sin\theta)\)，在 \(\cos\theta<0\) 的一个严格内子弧，取非负光滑权 \(\chi\) 紧支且在小段上正。令 \(T\) 为 \(\sin(2\theta)\) 在带权内积下投到 \(1,\cos\theta,\sin\theta,\cos(2\theta)\) 的投影。令
\[
  q(Y)=w(\rho,s')\,\chi(\theta)(\sin(2\theta)-T(\theta)),
\]
其中非负非零光滑 \(w\) 紧支在靠近零的小环带和短轴段内，避开 \(\rho=0\)。于是 (H1) 成立。在缝上计算前述四个量，核的角依赖属于被消去的四维空间，故它们都为零。而混合导数在原点的核为
\[
  \frac{\rho^2}{2}\left(\frac{\Gamma_\kappa''(R)}{R^2}
                    -\frac{\Gamma_\kappa'(R)}{R^3}\right)\sin(2\theta).
\]
圆括号以 \(3/(4\pi R^5)\) 为首项，环带足够小时为正。角积分为 \(\|\sin(2\theta)-T\|_{L^2(\chi)}^2>0\)，因三角多项式在开弧上的恒等即为全局恒等。故 \(V_{au}(0)\) 非零，缩放源即可指定任意实值。此例解释了为何须保留计划中的二阶正弦模消去或独立小量界，未否定退化根可由其他条件处理。

**sharp-axis**

# Solving on the actual line where the plane derivative changes sign

In this chapter all lengths are scaled, with small wave number $\delta>0$. We write $X=(a,u,s)$, $Y=(u,s)$ and
$$
  T_2=au,\qquad T_3=-a^3-u^3+3au^2+3a^2u,\qquad
  T_3^o=-a^3+3au^2 .
$$
For the half-space $a>0$ use the **real** Poisson integral
$$
    \mathscr P_\delta g(a,Y)=
      \int_{\mathbb R^2}
      \frac{a(\cos(\delta R)+\delta R\sin(\delta R))}{2\pi R^3}
                     g(y)\,dy,\qquad R^2=a^2+|Y-y|^2.               \tag{E20}
$$
It solves Helmholtz and has boundary value $g$. The assertions follow by differentiating the real free fundamental solution and by the approximate identity at $\delta=0$, the extra kernel bounded on fixed sets by $C\delta^2 a/R$. For smooth compact data this is smooth to the wall. For instance on bounded sets the supremum is bounded by $C\|g\|_\infty$ for a fixed support box; lift the trace and use local equation estimates on smaller boxes. This also bounds each prescribed finite derivative norm by a fixed larger norm of the data. Its normal derivative at a point where $g$ vanishes to order at least three is
$$
  \int K_\delta(Y-y)g(y)\,dy,\qquad
  K_\delta(v,z)=\frac{\cos(\delta\sqrt{v^2+z^2})
           +\delta\sqrt{v^2+z^2}\sin(\delta\sqrt{v^2+z^2})}
                    {2\pi(v^2+z^2)^{3/2}},                       \tag{E21}
$$
by dominated convergence for the difference quotient. No hypersingular integral at a general nonzero trace will be used without subtraction.

## 1. Input and scope

Fix an even smooth cutoff $\psi$ with $0\le\psi\le1$, equal to one for $|u|\le1$ and zero for $|u|\ge2$. We will choose a fixed large $L$ below. Take a smooth cutoff $\chi(s)$ between zero and one, equal to one on $|s|\le L$ and zero for $|s|\ge2L$. Fix also $0\le\theta(u,s)\le1$ supported in $|u|,|s|<1/2$ and identically one for $|u|,|s|<1/4$. Other cutoffs below can all be taken even, using fixed smooth profiles with rescaled arguments for the large intervals.

Take a smooth real Helmholtz solution $B$ on a box containing $0\le a\le 2,\ |u|\le 5,\ |s|\le4L$, zero on the planar bottom. Assume
$$
       \|B-T_2-\delta T_3^o\|_{C^{m+3}}\le C_0\delta^2,\qquad m=20 .       \tag{E22}
$$
Here and below constants may depend on $L,C_0$. In applications we have the same bounds at every fixed order. Take another smooth real solution $V$ on this closed half-box with
$$
  \partial_a^i\partial_u^j V(0,0,s)=0\quad (i+j\le2).
$$
Assume $\|V\|_\infty\le A$ on the half-box and that the trace $v_0=V(0,\cdot)$ has $C^{m+4}$ bound $C_1 A$ on the part of the box separated from the smaller central region $\{|u|,|s|<1/8\}$. No high derivative bound near $P$ in terms of $A$ is assumed.

There exist smooth $w,b$ supported respectively on $|s|<4L$ and $|s|<L$, $w=0$ for $|s|\le3$, with
$$
             \|w\|_{H^m}+\|b\|_{H^{m-3}}\le C(\delta^2+A),           \tag{E23}
$$
whenever $\delta,A$ are sufficiently small. Put $v=u-w(s)$ and
$$
 \begin{split}
        g(u,s)&=\psi(v)\big(-\delta\chi(s)v^3+v^4 b(s)\big)
                              +\theta(u,s)v_0(u,s),\\
        F&=B+\mathscr P_\delta g .
 \end{split}                                                       \tag{E24}
$$
The equations to be solved are
$$
                    F_a(0,w(s),s)=0\qquad (|s|\le 2L).             \tag{E25}
$$
These are equations for the pressure on the **reference plane**. On that plane $F=g$, which need not be zero. Smooth dependence in the fixed-order data used below in particular gives continuity of the selected solutions in (E23). If the data converge in every smooth norm on the indicated compact sets, the selected solutions converge in every fixed smooth norm as well.

## 2. The inverse to first order

The translation-invariant operator for the fourth power term at $\delta=0,w=0$ is convolution on the $s$ line by
$$
             K(z)=\int v^4\psi(v) K_0(v,z)\,dv .
$$
This integrable function has symbol $p(\xi)$ satisfying
$$
      c\langle\xi\rangle^{-3}\le p(\xi)\le C\langle\xi\rangle^{-3},
             \qquad |p'(\xi)|\le C\langle\xi\rangle^{-4}.           \tag{E26}
$$
Use the Gamma integral for $(v^2+z^2)^{-3/2}$ and the Fourier transform of a Gaussian to obtain, up to a positive factor,
$$
        \int_0^\infty e^{-\xi^2/(4t)}
              \int_{\mathbb R} v^4\psi(v)e^{-tv^2}\,dv\,dt .
$$
The inner integral is comparable to $(1+t)^{-5/2}$. Integration on $t\ge1+\xi^2$ proves the lower bound; substitution on the remaining part gives the upper bound. Differentiation for $|\xi|\ge1$ gives the extra decay. At bounded frequencies use $zK(z)\in L^1$.

Use a circle of period $16L$ with representatives $-8L\le s<8L$ and unnormalized Lebesgue measure. Let $S$ denote convolution by the periodization of $K$, so its multipliers are $p(\xi)$ on the frequency lattice. It is uniformly bounded invertible from $H^{m-3}$ to $H^m$ by (E26). Use the ordinary derivative norms or their equivalent Fourier norms. Choose $\gamma(s)$ equal to one for $|s|\le3$, zero for $|s|\ge4$. Choose $\chi_1$ equal to one for $|s|\le L/2$, supported on $|s|<L$. Let $\tau$ equal one on $|s|\le 3L$, supported on $|s|<4L$. Set for a single unknown $y\in H^m$,
$$
                  w=\tau(1-\gamma)y,\qquad
                  b=\chi_1 S^{-1}(\gamma y).                       \tag{E27}
$$
Let $\zeta$ equal one on $|s|\le 2L$ and be supported in $|s|<3L$. Solve on the circle
$$
         \mathscr E(y)=y+\zeta(s)\{ F_a(0,w(s),s)-y\}=0.           \tag{E28}
$$
The physical fields in (E28) are evaluated only on that support; the physical integrals still use the line and the compactly supported representatives.

At $\delta=0,A=0,B=au,y=0$, the derivative is the identity plus an error of operator norm $O(1/L)$ on $H^m$. Indeed $w+S S^{-1}(\gamma y)=y$ where $\zeta\ne0$. Put $\omega=2\pi/(16L)$. For $B_1=S^{-1}(\gamma y)$,
$$
 \|(e^{i\omega s}-1)B_1\|_{H^{m-3}}\le C L^{-1}\|y\|_{H^m}.
$$
To verify this, commute the factor past $S^{-1}$. The difference of the reciprocal symbols at neighboring frequencies is bounded by $C\omega\langle\xi\rangle^2$ by (E26). On the support of $\gamma$ the factor and all its required derivatives are $O(\omega)$. Since the factor is bounded away from zero at $|s|\ge L/2$, the loss on multiplying $B_1$ by $\chi_1$ is $O(1/L)$ in operator norm. Finally the periodic images of $K$ omitted for the integral against $b$ on $|s|\le3L$ cost $O(L^{-2})$ there in $H^m$. Indeed their kernels and all fixed derivatives are bounded by $C_j L^{-3}$ in sum on these separated intervals by (E21), with an $O(L)$ factor between the two $L^2$ norms. The cutoffs are uniformly bounded multipliers on these integer Sobolev spaces. Fix $L$ so the total linear error is less than $1/8$.

## 3. The moving-axis estimate without derivative loss

We give the nonlinear mapping details because a bound on arbitrary gradients of an extension of the datum on the plane would lose derivatives here. Let $p_0=3$ or $4$, and let $f$ denote the corresponding coefficient $-\delta\chi$ or $b$ on the circle. The contribution to (E21) on the support of $\zeta$ can be written
$$
 \int\int \sigma(z)\,v^{p_0}\psi(v)
        K_\delta\big(v-w(s)+w(s-z),z\big) f(s-z)\,dv\,dz,         \tag{E29}
$$
with $\sigma$ supported inside $|z|<8L$ and equal to one on $|z|\le5L$. This expression on the circle uses the physical integral on $|s|\le3L$, since the supports of $f$ there give no images. Indeed the smallest distance to a nontrivial image is at least $11L$. It is analytic for $w$ in a small ball of $H^m$ as a function with values in the bounded operators $H^{m-p_0+1}\to H^m$. This assertion uses analytic dependence on $w$ in (E29), not on $s$.

To prove it, expand in $w(s)-w(s-z)$. The order $j$ kernel is
$$
           K_j(v,z)=\sigma(z)v^{p_0}\psi(v)
                     (-1)^j\partial_v^j K_\delta(v,z)/j!.
$$
For any fixed $l\ge0$ and $d=(v^2+z^2)^{1/2}>0$ in the supporting box,
$$
             |\partial_z^l K_j(v,z)|
                \le C_l^{\,j+1} d^{p_0-3-j-l}.
$$
Indeed on a sufficiently small fixed relative complex polydisk the squared distance is separated from zero and the real kernel formula is holomorphic with bound $C d^{-3}$. Cauchy and the fixed cutoffs give the estimates, also with an extra factor $O(\delta^2)$ for the change from $K_0$ in the meaning of (E21). For small Lipschitz norm of $w$ the Taylor expansion converges under the integral since the $j$ differences compensate $d^{-j}$. We show convergence in operator norm as well.

For $j$ functions $w_i$ use frequencies $\xi_i$ and let $\eta$ be the frequency of $f$. Omitting harmless fixed period factors the multiplier is
$$
 \int\int K_j(v,z)e^{-i\eta z}\prod_{i=1}^j(1-e^{-i\xi_i z})\,dv\,dz .
$$
If $\sum_i|\xi_i|\le|\eta|/2$, use
$1-e^{-i\xi z}=i\xi z\int_0^1 e^{-it\xi z}dt$. The remaining phase has frequency of magnitude at least $|\eta|/2$. On each dyadic annulus $d\asymp h$ the $L^1$ bound for $K_j z^j$ with a smooth annular cutoff is $C^{j+1}h^{p_0-1}$. Each of up to five $z$ derivatives gives an extra $h^{-1}$ with polynomial factors in $j$ absorbed into $C^{j+1}$. Integration by parts up to five times and dyadic summation bound the multiplier by
$$
               C^{j+1}\langle\eta\rangle^{1-p_0}
                                      \prod_i|\xi_i| .
$$
This also handles $j=0$. Weight the output by $\langle\eta+\sum\xi_i\rangle^m$ and use the Fourier $\ell^2$ norm with $m-p_0+1$ derivatives on $f$, and $\ell^1$ with one derivative on each $w_i$. Convolution and Cauchy–Schwarz give the assertion on this frequency region.

Otherwise $j\ge1$ and some $|\xi_i|$ is maximal among these $j$ frequencies, at least $|\eta|/(2j)$. Use the bound two for this one difference and $|\xi_k z|$ for the others. The integrable majorant on each annulus now costs $C^{j+1}h^{p_0-2}$. After summation the output weight is at most $(1+3j)^m\langle\xi_i\rangle^m$ times a fixed constant. Put the full $\ell^2$ weight on this $w_i$ and the remaining factors, including $f$, in $\ell^1$. Summing over the possible maxima still costs only $C_m^{j+1}$. These estimates of absolute convolutions prove norm convergence and the same operator estimates with an $O(\delta^2)$ loss for the kernel change. In particular one has a continuous derivative and the small perturbation of the derivative needed for (E28).

## 4. The remaining terms and smoothness

The term from $B$ in (E28) is
$$
         w+3\delta w^2+O(\delta^2)
$$
in $H^m$ on the cutoff interval, with the same bound for the derivative of the error, by (E22), the chain rule and the algebra property of $H^m$. The cubic term in (E29) is zero at $w=0$ by oddness, even for nonzero $\delta$.

The contribution of $\theta v_0$ on the axis is smooth with $H^m$ size at most $C A$, and its dependence on $y$ costs at most $C A$ in first derivative. Near $|s|<1/8$ use $w=0$ and subtract $V$ from $\mathscr P_\delta(\theta v_0)$. The difference has zero plane trace there and in a fixed larger box, so it extends oddly as a homogeneous solution. Its supremum is bounded by $C A$, and interior estimates bound every required derivative on a smaller box. The subtracted $V_a(0,0,s)$ is zero. For clarity, throughout the fixed transition away from the center one can use the odd extension on $|s|<3/16$ and the fixed-order bound on $v_0$ on the part $|s|>1/8$, with local boundary estimates on separated boxes. For example a $C^{m+4}$ bound on the trace controls $m+1$ derivatives there by lifting in $H^{m+4}$ and using integer Sobolev embedding; on a fixed overlapping middle interval within $|s|<1/4$ the odd extension and the zero axis derivative suffice. Whenever $w$ can be nonzero, $|s|>3$ and the actual integral is separated from the support of $\theta v_0$. Thus its composition with $w$ is a bounded smooth map in the small Sobolev ball. These arguments also give corresponding bounds with a fixed finite number of extra derivatives whenever needed and available.

Consequently on a small fixed ball the derivative of (E28) differs from identity by less than $1/2$, after reducing the parameters. Its value at zero has size at most $C(\delta^2+A)$. The iteration $y\mapsto y-\mathscr E(y)$ on the ball of twice this bound supplies a solution and (E23), with continuous dependence. We record why this solution is smooth for smooth inputs, even if the smallness was only imposed at one Sobolev order. Translate all the fixed coefficient functions of $s$, cutoffs and data by a common small amount on the circle. In particular when the high term is regarded as the given smooth plane function $\partial_a\mathscr P_\delta(\theta v_0)(0,u,s)$ evaluated at $u=w(s)$, translate that entire given function in $s$. Extend the coefficients smoothly off the relevant cutoff intervals before doing this. Formula (E29), $S$ and $S^{-1}$ commute with translations in the corresponding variables. The translated equation depends smoothly on the translation parameter in the same Banach spaces, by the estimates just proved and ordinary composition with the given smooth coefficients. Its derivative in the unknown is invertible at the solution. By the implicit function theorem and local uniqueness the translated solution is the translate of $y$, and is smooth in the translation parameter in $H^m$. Thus $y$ has every distributional derivative in $H^m$. The same argument with converging smooth data and implicit differentiation proves the last continuity assertion in §1. This completes the axis solve.

**sharp-high**

# Paying all mirror-odd moments and preserving the axis equations

## 1. Actual singular tests with a gap in azimuth

In this chapter $(a,u,s)$ are still scaled, the wave number is $\delta>0$, and $r$ is another small number, chosen independently of sufficiently small $\delta$. Fix $\lambda>1$. Use the variables $\xi$, $R=|\xi|$, $\rho=(\xi_a^2+\xi_u^2)^{1/2}$, $\phi$ in the $(a,u)$ plane, and the weight $w_*$ given by $w$ in (H1) of sp7-helmholtz, with $\gamma=1$. It is unrelated to the axis shift $w(s)$ of (E27). Use that chapter's measured set $\mathcal A$, angular projection $J$ off modes $|m|\le2$ and Hilbert space
$$
     \mathcal D=J L^2(\mathcal A,w_*^2\,d\xi;\mathbb R).
$$
For $x\in\mathcal D$, use the **auxiliary** real potential
$$
 V_x(X)=\int_{\mathcal A}
   \frac{r\cos(\delta|X-Y|)}{R |X-Y|}\,x(\xi)w_*^2(\xi)\,d\xi ,
             \qquad Y=r\xi/R^2 .                                 \tag{H20}
$$
All sources satisfy $Y_a<0$, $|Y|\le r$. This is an ordinary signed volume density after the real inversion (and absorption of a constant $4\pi$ for the fundamental solution convention). We only evaluate on $a\ge0$. For every fixed nonnegative integer $p$,
$$
       \|V_x\|_{C^p(a\ge0,\ |X|\le C_0)}
                   \le C_p r^{-p}\|x\|_{\mathcal D}.                \tag{H21}
$$
Indeed $|X-Y|\ge |Y_a|=r \rho|\cos\phi|/R^2$, and all fixed powers of $R,\rho^{-1},|\cos\phi|^{-1}$ are absorbed in the squared integral by the weight. Apply Cauchy–Schwarz. Even the additional weight $\exp(c\Phi(r/|Y|))$ for some fixed $c>0$ on the absolute density times any fixed $|Y_a|^{-j}$ is admissible. Here $\Phi(R)=R^2/\log^\lambda(e+R)$; constants may depend on $r$ in the individual integral estimates. Away from a fixed neighborhood of the origin every fixed derivative is bounded by $C_p r\|x\|$ for small $r$, by separation. For each fixed $r$ the potential map sends weak convergence on bounded Hilbert balls to smooth convergence on fixed closed half-boxes by these uniform bounds and pointwise weak continuity.

At each axis point $(0,0,s)$ all derivatives with at most two transverse differentiations vanish exactly. The kernel there is independent of source azimuth, and differentiating it up to twice transversely introduces angular powers of order at most two. These integrals vanish by angular orthogonality in $\mathcal D$. At the origin the same argument says that the harmonic coefficients of the formal jet have no modes $|m|\le2$ (use the differentiation formula below).

For any homogeneous harmonic polynomial $P_n$ of degree $n$ use $P_n(\partial)$ for its constant coefficient differential operator. Then
$$
  \frac{r^n}{(2n-1)!!}\,P_n(\partial_X)V_x(0)
     =\left\langle x,J(P_n S_n(\delta r/R))\right\rangle_{\mathcal D},   \tag{H22}
$$
with the entire radial series of (H3) of sp7-helmholtz. The formula holds also for $n=0$ with the empty factorial one. To verify it, contraction with a trace-free symmetric tensor gives
$$
 P_n(\partial_X) h(|X-Y|)
     =P_n(X-Y)(d^{-1}\partial_d)^n h(d),\qquad d=|X-Y|.
$$
Terms with a pair of contracted indices drop out. Apply this to each term of $\cos(\delta d)/d$ at $X=0$. The leading radial coefficient with the sign from $P_n(-Y)$ is $(2n-1)!!d^{-2n-1}$. After removing this factor, successive coefficients of $(\delta d)^{2j}$ have ratio $1/[2(j+1)(2n-1-2j)]$ by the differentiated powers. Substitution of $Y=r\xi/R^2$ gives (H22). This computation has not discarded any regular or singular Helmholtz order.

## 2. Solving for the high modes of an analytic input

For a homogeneous Helmholtz jet the scalar derivatives $P_n(\partial)$ for all homogeneous harmonics determine the jet. Indeed after subtracting terms of lower degree, the next difference is harmonic and the pairing with itself is a sum of factorial-weighted coefficient squares on real polynomials. The pairing is invariant under orthogonal changes of variables by tensor contraction. In particular the mirror-odd part is tested by the antisymmetric harmonics alone. To see the separation by angular order without any spectral assumptions, apply the rotations of $(a,u)$ and Fourier project this finite polynomial identity.

Let $E$ be a real analytic Helmholtz solution in a fixed ball, with holomorphic bound $C_E$ on a fixed complex neighborhood of zero. Suppose its antisymmetric formal part under $a,u$ interchange has no modes $|m|\le2$. On the finite test space of sp7-helmholtz define
$$
       \mathscr L_E(P)=
             -\sum_{n\ge3}\frac{r^n P_n(\partial)E(0)}{(2n-1)!!}.          \tag{H23}
$$
On the unit ball of $\|J\mathcal H_{\delta r}P\|_w$ its contribution from $n\ge j$, $j\ge3$ fixed, is at most $C_j r^j C_E$ for small $r$. In fact (H5) gives a uniform bound of $P$ on a fixed ball. The homogeneous coefficients are bounded by $C^{n+1}$ from the harmonic ball Poisson formula at complex arguments in a small polydisk, followed by Cauchy. Likewise every order-$n$ derivative of $E$ has size at most $C^{n+1} n! C_E$, and $n!\le(2n-1)!!$. The number of monomials grows polynomially. Thus the series of bounds is geometric for small $r$. For a bound $D_3$ on the third homogeneous antisymmetric coefficients we obtain a norm bound
$$
        \|\mathscr L_E\|\le C(r^3D_3+r^4 C_E).                     \tag{H24}
$$
The $C_E$ here can always be computed after subtracting any analytic symmetric function.

The Riesz representative $x'$ of (H23) on the closure in $\mathcal D$ of the vectors $J\mathcal H_{\delta r}P$ exists and obeys (H24). The map is well-defined by the lower bound (H4) and the harmonic estimates (H5). It uses real scalars. By (H22) the jet of $E+V_{x'}$ is mirror symmetric. The weights, measured set and projection are fixed as $\delta r$ is chosen, and we will use continuity for fixed $\delta,r$ only. Convergence of each Taylor coefficient of $E$ with uniform analytic bounds implies norm convergence of $x'$ by the geometric series just proved.

## 3. The analytic input actually supplied by the axis solve

Use the axis construction (E22)–(E25) with $V=V_x$. Use $A=C_2\|x\|$ in that construction by (H21) and separation. Define
$$
                E=F-V_x=B+\mathscr P_\delta g-V_x .
$$
In a fixed central half-box, $E(0,u,s)=u^4 b(s)-\delta u^3$ and $E_a(0,0,s)=0$. Thus the analytic recovery of cost8-axis applies. Moreover $E$ vanishes on the axis and there its first transverse derivatives and both pure transverse second derivatives vanish by the trace, the equation and the axis condition. The antisymmetric part has zero transverse Taylor terms through degree two, because the mixed term $au$ is symmetric. This gives precisely the required angular gap: for transverse order $m$ the coefficients of the mode are determined by the coefficient of its lowest power $\rho^{|m|}$ as an analytic function of $s$. The successive powers $\rho^{|m|+2j}$ are obtained by applying $-(\partial_s^2+\delta^2)$ to the preceding coefficient and dividing by $4j(j+|m|)$ by the equation. This proves the gap for the whole jet.

We now check the estimate at order three separately. Let $B_*$ be the analytic solution with zero planar value and normal derivative $u+3\delta u^2$ on the plane. Its odd Cauchy series converges uniformly on each fixed box by the factorial denominators, since the tangential operator consists of $\partial_u^2+\delta^2$ on polynomials of degree at most two. It differs from $T_2+\delta T_3^o$ by $O(\delta^2)$ on fixed real and complex boxes. Put
$$
               E_*=B_*+\mathscr P_\delta(-\delta\chi(s)u^3\psi(u)).
$$
The Poisson term is odd in $u$ and even in $s$. Its normal derivative along the axis vanishes and its trace in the central box is $-\delta u^3$. It has no terms of degrees below two: oddness leaves only a possible linear $u$, excluded by the trace. Its degree-three term is exactly $\delta(-u^3+3a^2u)$ by the harmonic equation at that degree and the trace, with no other possible monomials by these parities. The degree-two term is a multiple of $au$. Thus the third jet of $E_*$ is symmetric. The analytic estimate of cost8-axis applied to the Poisson term gives a complex bound $C\delta$ there. In particular $E_*-T_2$ has size $O(\delta)$ in that fixed analytic neighborhood.

On a fixed real half-box,
$$
                   \|E-E_*\|_\infty\le C(\delta^2+\|x\|).           \tag{H25}
$$
Indeed $B-B_*$ is $O(\delta^2)$ by (E22). The change in the data for the Poisson term has that stated bound by (E23), (E24), (H21), and the real supremum estimate for (E20) suffices. The difference $E-E_*$ again has the trace and derivative required by cost8-axis, with $d=0$ there; hence (H25) holds on a fixed smaller **complex** ball. In (H24) one may take $D_3=C(\delta^2+\|x\|)$ and $C_E=C(\delta+\|x\|)$, by subtracting $T_2$. This is where the cubic term of the chosen sign and the second order pressure of $B$ enter. In particular
$$
               \|x'\|\le C r^3(\delta^2+\|x\|+r\delta) .          \tag{H26}
$$
All constants are uniform in the indicated small parameters for fixed bounds in (E22). Choose $M_1>4C$ and the ball
$$
                  \|x\|\le M_1 r^3(\delta^2+r\delta).
                                                                  \tag{H27}
$$
Choose $r$ sufficiently small first, then $\delta$ sufficiently small. The map to $x'$ stays inside (H27). For fixed $\delta,r$, weak convergence of $x$ on this ball and smooth convergence of $B$ give norm convergence of $x'$, by (H21), the continuity of the axis construction, (H25), and (H23). For the analytic convergence one may also take subsequences on the fixed complex ball and use identity on the real half-box. This proves compactness and continuity of this part of the map. No uniform convergence issue over a varying number of harmonic tests remains.

## 4. The full displaced graph on the reference piece

We need a genuine graph on the whole measured support of (E24), not just its germ. In the following estimates $r$ is already fixed small, with $\delta$ subsequently small. For $v=u-w(s)$, $|s|\le2L$, $|v|\le 3$, write
$$
                     g(u,s)=v^3 C_*(u,s).
$$
By (E23)–(E24), (H21), (H27),
$$
 \begin{gathered}
             C_*\le0,\qquad \|C_*\|_{C^j}\le C_{r,j}\delta
                       \quad (0\le j\le 9),\\
             C_*\le-\delta/2\quad (|u|,|s|\le1/4).
 \end{gathered}                                                     \tag{H28}
$$
In fact $w=0$ on the support of $\theta$, where $\psi=\chi=1$. The quotient of the last term by $u^3$ is bounded by $C r^{-3}\|x\|\le C M_1(\delta^2+r\delta)$ by the exact zero through order two and Taylor's integral formula. Take $r$ and then $\delta$ small enough to make this at most $\delta/4$. The $b$ correction is supported where $\chi=1$ and has $|v b|\le\delta/4$ by (E23). The remaining regions have just the nonpositive cubic factor times cutoffs. Derivatives follow by using the same integral formula and (H21), with $r$ fixed. The function $C_*$ is smooth to all orders by the axis result. The field $F$ is $O_r(\delta)$ close to $au$ in $C^5$ on a fixed smaller half-box still containing the support (allowing small positive $a$), by (E20),(E22) and the corresponding bounds through sufficiently many orders on $g$. In particular the needed $C^5$ bound uses at most nine derivatives of the datum by the local lift and Sobolev estimate.

To find the graph, put $a=v^2 h$. The exact equation after removing $v^3$ is
$$
 0=C_*+h\int_0^1 F_{au}(0,w(s)+\sigma v,s)\,d\sigma
           +v h^2\int_0^1(1-\sigma) F_{aa}(\sigma v^2 h,u,s)\,d\sigma .
                                                                  \tag{H29}
$$
This uses (E25), and holds through $v=0$ as a smooth equation. Its derivative in $h$ is at least $1/2$ for sufficiently small $h\ge0$, and its value at zero is nonpositive. There is a unique small nonnegative root, with $C^2$ norm $O_r(\delta)$ by implicit differentiation. Smoothness, including at the zero root, follows by the ordinary implicit theorem using smooth extension from the closed half-box for this purpose only. No actual value in the physical field is needed below the reference plane. Put
$$
                            H(u,s)=v^2 h(u,s)\ge0 .
$$
The root is zero where $C_*=0$. In particular the smooth compactly supported extension by zero to the whole plane is valid. Across $|s|=2L$ the derivatives tend to zero to every order because $C_*$ has this property, the coefficient functions in (H29) have bounded derivatives up to that edge, and the implicit derivative is separated from zero. Equivalently extend the right-hand side smoothly, continuing the displayed integral formula for its coefficients, and solve where the constant term has become identically zero. At $|v|=3$ there is already an open zero collar. The dependence on converging data for fixed $r,\delta$ is continuous in $C^2$ and, for smooth convergence, to every fixed order. This proves a true zero graph $F(H,u,s)=0$ above the entire reference piece.

Near zero $H=u^2 h$ and $h(0,0)>0$, with upper and lower bounds by fixed positive multiples of $\delta$. The representation $F=E+V_x$ satisfies all hypotheses of cost8-root, by (H20), the weight estimate after (H21), and (H25). Its $F_{au}(0)$ is $1+O_r(\delta)$ and $F_{uuu}(0)/6<0$ by (H28). Therefore on a fixed small real disk for the chosen parameters
$$
        |H(Y)-T_{N-1}H(Y)|
         \le C^{N+1}[N!\log^{\lambda N}(e+N)]^{1/2}|Y|^N,\qquad N\ge1 .
                                                                  \tag{H30}
$$
The constants are permitted to depend on the chosen $r,\delta$ but not on $N$.

**sharp-close**

# Return to the one physical plane wave

## 1. The finite chart and the two length scales

Use the central receiver before the plates with its full spectral controls. Flatten a small disk of the wall in the $(a,u,s)$ chart at $P$ exactly onto $a=0$, using a smooth cutoff on a disk twice as large. A smooth height and its first derivatives vanish at $P$, so this changes the embedding by arbitrarily little in $C^1$ as the disk shrinks. Transverse stability, spectral separation and the three independent derivatives of the full spectral matrix persist by the pullback and transverse-chart argument above; the derivatives are supported away from this disk. Recalibrate the spectral entries. The reference disk is an auxiliary interface for the two different real domains below. On a neighborhood of the marked point the final wall will have a nonzero quadratic term.

Specify a fixed $D$ in the common visible chart. Include both endpoints of the prescribed finite prefix and the outer arc as in the finite construction. At the **reference** wall, with physical coordinates in model units and pressure toward the fluid, prescribe the real pressure up to degree two as
$$
                           u+3u^2 .
$$
For the imaginary pressure prescribe its value and first jet initially as $u$. Include in the regular finite system the three real entries for the full room spectral defect, and both components of the complex readings at both endpoints. Each is an independent finite coordinate by the supplied receiver and illumination proofs, with the arc handled by the measure argument. Thus these prescriptions are possible, even though the quadratic coefficient is not part of the initial (R1). The leading term is still $(1+i)au$. We retain a finite regular family with this real pressure fixed through degree two, using the other listed outputs minus their targets as local coordinates
$$
                           z=(z_0,z_*) .
$$
Here $z_0$ is the real number giving the imaginary pressure value at $P$. The remaining coordinates $z_*$ include its first derivatives minus target, spectral entries and the prefix, all real coordinates. The open planar disk is fixed for this reference family. No use is made of analytic approximation on this disk. Choose a small closed parameter box inside the chart and retain strict margins above $1/2$ for the real reading on the whole arc and for the field modulus at an exposed reflected point. The finite geometry, all widths, positions, schedule, and this chart are fixed before the new small length scales.

Write $U^0=F^0+iG^0$ for the true reference field at $z$ in the box. The real and imaginary parts extend analytically through the plane by odd reflection. After the scaling $X_{\rm model}=P+\delta X$, here in the indicated orthonormal frame, put
$$
                      F^0_\delta(X)=\delta^{-2}F^0(P+\delta X).
$$
It satisfies (E22) with $B=F^0_\delta$ uniformly by Taylor's theorem and the equation. Indeed the order-three coefficient is the unique harmonic with zero trace and pressure $3u^2$, namely $T_3^o$. All fixed scaled boxes fit in the reference chart once $\delta$ is small. Choose also a fixed scaled ball about zero containing the closed boxes of the axis argument in its interior. As input use
$$
                             B=F^0_\delta+R_{\rm in},              \tag{R20}
$$
where $R_{\rm in}$ is real, odd in $a$, solves the scaled equation throughout that ball and is bounded by $\delta^2$ there. Interior estimates show that (E22) holds with a fixed enlarged $C_0$. We restrict $|z_0|\le\delta^{3/2}$ and $|z_*|\le\delta^{1/2}$ (Euclidean norm in the second group).

Use (H27) and the constructions of sharp-axis and sharp-high, with the constants now fixed by this input box. Choose $r$ sufficiently small for all required estimates, and then $\delta$ sufficiently small depending also on $r,N$ and the finite chart. We are free to require the whole physical location of the graph change separated from every finite endpoint and from the outer arc. In the reference chart replace $a_{\rm model}=0$ by
$$
          a_{\rm model}=\delta H(u_{\rm model}/\delta,s_{\rm model}/\delta).
                                                                  \tag{R21}
$$
The rest of the boundary is unchanged at this $z$. Equation (H29) gives $H\ge0$ with $\|H\|_{C^2}\le C_r\delta$, so the new exterior is a subset of the reference exterior, and the displacement has size $O_r(\delta^2)$, first derivative $O_r(\delta)$, with bounded second derivatives. All higher derivatives exist, with no uniform assertion as $\delta\downarrow0$. The prescribed transversal tangent and point remain unchanged. The room, legal domains, complete walls, connected exteriors and single seam stay in the same topological class by the small $C^1$ change. The visible cone can be kept uniform: on the changed chart the slope is small, and the corresponding mirror directions have a positive angular margin. This gives clearance as well for the entire segments to the fixed arc, using compactness off a small chart. A closed ball strictly in the room supplies a positive volume margin.

## 2. Coupled radiation with the correct real wall at a fixed point

For this computation only, use the reference exterior for a real component $F^b$ and the new exterior for an imaginary component $G^b$. Both solve the real Helmholtz equation, with real boundary values
$$
       F^b|_{\rm ref}=\delta^2 g(u_{\rm model}/\delta,s_{\rm model}/\delta),
                     \qquad G^b|_{\rm new}=0 .                    \tag{R22}
$$
The first datum is zero away from the scaled chart. On one fixed outer sphere use the **single complex** exterior radiation operator for $F^b+iG^b$ with forcing exactly that of $e^{iz_{\rm model}}$. This means splitting the usual complex truncated equation into its real and imaginary components with the same real test spaces in the undeformed case. Only the second domain is changed inside, so one can use a graph pullback for it equal to identity near the outer sphere, and the same two real components of the outer operator. At zero change the real matrix operator is exactly the invertible complex operator as a real system. The matrix therefore remains invertible with uniform inverse, since the modified volume form differs by $O_r(\delta)$ in operator norm. This step supplies neither another experiment nor a freedom in the incoming amplitude.

Pull back the second component by vertical displacement (R21) in a collar of thickness comparable with $\delta$, with a smooth cutoff equal to one at the wall, denoting the result by $\widetilde G^b$. In the truncated reference domain,
$$
       \|F^b-F^0\|_{H^1}+\|\widetilde G^b-G^0\|_{H^1}
                               \le C_r\delta^{7/2}.              \tag{R23}
$$
In fact the real datum has a lift with this bound by (E24),(H27),(H28): its value is $O_r(\delta^3)$, its gradient $O_r(\delta^2)$ in a volume $O(\delta^3)$. The imaginary form change against $G^0$ has the same dual bound. Its coefficient has size $O_r(\delta)$ there and the old gradient is $O(\delta)$ by zero trace, $|z_0|\le\delta^{3/2}$ and the bounded old derivatives. Thus (R23) follows from the joint inverse. This estimate includes the interaction between both real components at the sphere.

Define in the real reference half-chart
$$
 R_{\rm out}(X)=\delta^{-2}(F^b-F^0)(P+\delta X)
                                  -\mathscr P_\delta g(X).       \tag{R24}
$$
It has zero value on the plane by (R22), so it extends oddly as a homogeneous scaled solution across the **entire fixed physical planar chart**, with no corner imposed at the edge of the support of $g$. Its supremum on the fixed scaled ball of (R20) is at most $C_r\delta^{5/2}$. To see this in physical coordinates before the division by $\delta^2$, the subtracted half-space Poisson integral there is the frequency-one integral with datum $\delta^2 g(\cdot/\delta)$ by scaling (E20). In a fixed physical half-ball its $L^2$ norm is $O_r(\delta^{9/2})$: in a ball of radius $C_L\delta$ use the $O_r(\delta^3)$ bound and outside twice the support radius use $C_r\delta^5/|X_{\rm model}-P|^2$ from (E20) and the area $O(\delta^2)$. The other term in physical coordinates has $L^2$ norm $O_r(\delta^{7/2})$ by (R23). Odd extension, interior estimates and vanishing on the plane give an extra factor $\delta$ on the scaled ball, proving the assertion. Thus this return is in the input ball for small $\delta$. In particular no analytic extension of an exterior field across the new graph has been posited.

## 3. Return of all finite constraints and passage to the physical problem

For the finite coordinates use the following trial readings. For $z_0$ and the two imaginary first derivatives take the actual normal derivative of $G^b$ on the new wall and its chart derivatives. For the prefix take the complex derivative of $F^b+iG^b$ at the unchanged interior points. For the room matrix use the actual new room, with the same reference contour and projected basis in the same nearby spectral chart as for $z$. Call these outputs minus targets $Z^b$. There are uniform bounds
$$
           |Z^b_0-z_0|\le C_r\delta^2,\qquad
           |Z^b_*-z_*|\le C_r\delta.                              \tag{R25}
$$
For the pressure, in scaled variables subtract the reference imaginary field in the pulled-back equation. The difference divided by $\delta^3$ has bounded local $L^6$ and gradient $L^2$ by (R23), as follows by the $H^1$ Sobolev bound and change of variables. Its scaled source is bounded through the fixed orders needed for two derivatives, since the scaled coefficients differ by $O_r(\delta)$ and $G^0(P+\delta X)=O(\delta^2)$ with all required scaled derivatives. More explicitly (H29) and (E24) give scaled $C^5$ bounds $O_r(\delta)$ on $H$: $C_*$ is controlled through order nine, the field through order seven by lifting the available smooth datum ($b$ in $H^{17}$ suffices by embedding), and (H29) differentiates only up to second order in the field before implicit differentiation. Local scaled estimates with the zero trace now give the stated derivative bounds for the pulled-back difference. Undoing the coordinate differential and differentiating the normal gives the same $O_r(\delta^2)$ and $O_r(\delta)$ physical bounds: in scaled coordinates the induced unit normal and first derivatives differ from the old ones by $O_r(\delta)$ and the old scaled field has size $O(\delta^2)$. The fixed interior point bounds follow directly from (R23) and local estimates. To verify the spectral bound, the two transverse defining heights give a pullback of the room differing by $O_r(\delta)$ in $C^1$, using the chart of the initial pair. This holds in fixed coordinates as well: inverse differentials are uniformly bounded, the changed functions differ by $O_r(\delta^2)$ in value and $O_r(\delta)$ in first derivative and the unchanged reference has bounded second derivatives. Off the rim use the separated graph charts. The form perturbation and the resolvent identity on the fixed contour thus give the bound for the full matrix. These comparisons can all use one fixed transported chart from the finite receiver.

Use the return map
$$
     (x,R_{\rm in},z)\longmapsto
                 (x',R_{\rm out},z-Z^b).                          \tag{R26}
$$
It maps the closed convex product of (H27), the odd solution ball in (R20) and the chosen finite balls into itself by (H26), (R24), (R25). Use the norm on $\mathcal D$, the topology of uniform convergence on compact subsets of the open scaled ball on solutions, and the Euclidean topology on finite parameters. The odd solution ball is compact there by interior estimates. For completeness one can instead take the topology of uniform convergence on a slightly smaller closed ball still containing all the required boxes, with the same bounded extensions to the larger ball. This gives a compact convex subset of a Banach space: by analytic uniqueness a limit determines any extension uniquely, and the normal-family argument supplies the extension with the same bound.

The map is continuous and has relatively compact image. Indeed from any sequence in the input balls take a weakly convergent subsequence of the real Hilbert coordinates, a normally converging subsequence of the analytic coordinates and a convergent finite subsequence. By (H21) the potentials converge smoothly on the closed half-boxes for these fixed scales. The axis solution then converges smoothly as proved in §4 of sharp-axis. The analytic estimates in §3 of sharp-high give norm convergence of $x'$ and the graph constructions give smooth convergence of the embeddings. The coupled inverses, the pressure and interior estimates, the fixed contour projection and the odd extension estimates now give convergence of the other returns. The same argument gives continuity for norm-convergent inputs. Thus the fixed point theorem for a continuous compact self-map of a nonempty closed convex subset applies. One can see the needed version directly by approximating the compact closure of the image by finite nets in it and sending a point to a convex combination of the net points with weights proportional to the positive parts of twice the mesh minus their distances. The approximate map has a fixed point in the finite convex hull by Brouwer. A convergent subsequence of their images has the same limit as the approximate fixed points, giving (R26) exactly.

At that fixed point the scaled **actual** real component equals $F$ of (E24) throughout the reference half-box by (R20),(R24). Its value is zero on (R21) by (H29), and zero elsewhere on the final wall by (R22). The full new exterior is contained in the reference exterior by nonnegativity of $H$. Therefore $F^b+iG^b$ restricted to the whole new exterior, with the exterior continuation supplied by the single sphere operator, solves the original complex problem with zero trace everywhere, incidence $e^{iz_{\rm model}}$ of coefficient one and an outgoing difference. By uniqueness this is precisely its true total. The sources in (H20) have not entered the new exterior. The return did not set a pressure independently of this solution.

The identity $x=x'$ and (H22)–(H23) say that the actual real field has its entire symmetric jet there. The evaluations at the fixed wall point are valid from the fluid side since the real field on the larger reference region is smooth to the plane and the new wall touches it at that point. All mirror-normal rows vanish, by the elementary Cauchy recursion for the difference odd under the exchange. The physical chart after (R21) obeys the required one-point bounds by (H30), with the fixed rescaling absorbed into its constants. The quadratic coefficient of $u_{\rm model}^2$ is $h(0,0)/\delta>0$. The value and slope of the imaginary pressure are the exact prescribed ones by $Z^b=0$. The real pressure value is zero; its $s$ derivative is zero because the axis gradient vanishes, and its $u$ derivative is $F_{au}(0)=1+O_r(\delta)>1/2$ by (H25),(H21) and the scaling. The matrix has zero defect. The separated two-dimensional spectral space remains the entire space at one by continuity on and inside the isolating contour. The prefix is exact. The arc and independent wall test keep their strict margins by (R23) and local regularity on the unchanged cleared regions. The differing fields at the reflected-wall test or the real arc therefore exclude a physical mirror match.

This construction tests the regularity threshold. It is not used as a candidate for equality after the strict independent checks. In particular the auxiliary reference uses a planar disk and the local displacement is cut off; there may be unchanged planar parts outside the calibrated disk. No inference about realizability of a mirror match with that restriction is drawn. The assertion about the Taylor weight is local at the **changed** point on an actual smooth complete body, for which a fixed purely planar Taylor jet would miss this range of weights. The finite starts, analytic radii and the final scales need not remain uniform as $\lambda\downarrow1$. Restoring arbitrary $k,d$ by $X_{\rm phys}=P_* X_{\rm model}/k$ with $P_*e_z=d$ changes the FF4 amplitude to $k^{-1}F_A(P_*^T\omega)$; the incident coefficient remains one, derivatives rescale by the appropriate powers and the chamber level becomes $k^2$.


**Global change of the finite construction.**

Keep the target and arc margins. In the following chapters we also require analyticity of the entire exposed open side. They use the same estimates proved above with the listed changes in input, central pressure and the return map. All necessary antecedents are supplied in this manuscript. References to filenames indicate the corresponding chapters. The optional replacement in the last section is an interface for subsequent work.

**cost9-start**

# 在全体外露开面实现解析性：有限实参考体

本组作者稿沿用同轮 ../mt-20261221 下的 illumination、receiver、sharp-axis、sharp-high、sharp-close，以及 ../mt-spectrum-20261221 下的 sp7-helmholtz。以下只替换 sharp-close 中全局几何与辅助实迹的选择。其余命题以前述各章证明成立为前件。记 \(M(x,y,z)=(-x,y,z)\)，物理模型保持 \(k=1,p=e^{iz}\)，局部直角坐标
\(a=(z-b-x)/\sqrt2,\ u=(z-b+x)/\sqrt2,\ s=y\)；
指向流体的导数记为 \(\partial_\nu\)。

**范围。** 对任意固定的 \(\lambda>1\) 和有限前缀，在 sharp-end 的实物构造上可以附加下列结论：整个连通外露开面 \(\partial A\cap\{x>0\}\) 实解析，无一个平面开片。物理外域的两相仍使用同一入射。这里的“外露”取 receiver 中的开面，不含横截缝。隐藏侧和缝仍只保证完整光滑性。高阶单点权仍是
\[
      M_n=(n!\log^{\lambda n}(e+n))^{1/2}.
\]
该取法本身不适合作为等场候选。中央缝还有独立非零压力，远板镜像处的非零读数也没有消除。固定非零外弧可从目标中删去，不影响机制。并未给出 \(\lambda=1\) 的特殊目标可解性。

分工如下。本文建立有限实参考族，cost9-ring 处理远端零压曲线的无损解析反演，cost9-close 完成真实域、尾迹和闭合。三个文件共用同一有限几何和其小参数族。参考面可以在 \(P\) 附近暂时含一个平面盘。

## 1. 有正号控制的中央体

取 sharp-close 的中央有限参考体和保谱变量，先不接板。把中央平面开片取足够小，保证 \(u=0\) 在该盘上就是缝，\(x=u/\sqrt2\)。取小常数 \(c>0\)，其与轴逆参数的次序见 cost9-close。把实压力二阶目标改为
\[
                    q_{\rm tar}=u+3u^2+c s^2 .                   \tag{A1}
\]
在整块中央壁上给光滑实压力目标，近 \(P\) 等于 (A1)，在中央体的闭正侧除 \(P\) 外严格正。用非负截断插值到常数一即可。接管位置远离缝。虚压力仍在 \(P\) 取原来的零值和线性项 \(u\)，可任意光滑延拓。相应地要求参考实压力满足
\[
 \begin{split}
 q^0(0,s)&\ge (c/2)s^2,\qquad
 \partial_u q^0(u,s)>3/4 \quad\text{在充分小的固定盘内},\\
 q^0&>0 \quad\text{在中央缝其余部分和靠缝正侧}.                 \tag{A2}
 \end{split}
\]
后一个要求只在远离接管的紧区域保留。第一行由保二阶 jet 和有界的三阶余项保证。

这里可同时要求任意固定有限精度的压力逼近。事实上 illumination 首节的对偶证明直接给出代数平面响应在
\(C^m(\partial C;\mathbb C)\times\mathbb C^d\)
中稠密，其中 \(d\) 包含所有互异有限流体读数，取 \(m\ge4\)，\(C\) 是中央体。消去所有列的连续复对偶是一个壁上有限阶分布 \(T\) 和有限点源组合，恰由该节的转置解、Rellich、点奇性和零解蕴含 \(T=0\) 的证明消除。以实空间看，允许复系数也给出同一稠密性。先减去原单平面的列，逼近目标。再以一组固定有限列小校正，使各指定 jet 和有限读数完全准确。这些是有限坐标的独立读数。稠密逼近的误差可先选到足以支付该固定逆矩阵。

若同时指定任意的外弧严格裕量，用 arbitrary 首节的测度论证再加入该弧的连续函数空间。整壁分布不影响弧附近的源奇性，弧与端点又相离。然后应用 illumination 的代数重复、成对抵消补秩、移位、散射传递和 receiver 的真实连管加厚。只在极限的代数模型上使用平面叠加。选足够大但固定的盘距和足够小但固定的正厚度，保留 (A2) 及同一有限方程的正规零点。后一步仅需在远离接管的中央紧壁片上有 \(C^3\) 收敛，已由 receiver 的固定片边界估计给出。

因此所有其余正侧实压力零点，都在远离缝和中央调整区的一个紧集 \(K\) 的内部。以后可在 \(K\) 上用实解析参考嵌入。取初始球面参数化，和由各有限控制运输得到的邻近族。对所需任意高但有限的空间 \(C^j\) 范数连同一次参数导数，以球谐有限和近似，固定光滑截断使其在 \(K\) 的较大邻域等于近似，在整缝和中央片附近等于原嵌入。可同时在远离中央的隐藏壁作这种近似。重新校准有限方程。小扰动保住 (A2)、拓扑、参考压力 jet、有限雅可比和双重谱位，因各域的变分拉回、局部边界估计、横截室的轮廓投影在这些范数下连续。分离区可以留出多层缓冲带，使一切非解析拼合都避开 \(K\)。有限参数小闭盒上 \(K\) 内的解析图有一致的复邻域，因球谐和的次数已经固定。

## 2. 远端实压力的横截化

即使参考体正侧远离缝之处有实压力零，也可使其全都为正则零，且不损失任何有限条件。这里给出细节，以免把复压力无零假设加给真实单向波。

暂时固定刚才校准后的参考体。记 \(U^0\) 为其真实总场，
\(q^0=\partial_\nu\Re U^0\)。在 \(K\) 上，\(q^0\) 实解析。所需解析边界正则性也可由 cost9-ring 第一节的局部切向参数法和 Cauchy 初值递推得到。它不可能在任何开壁片恒零，否则实部以零 Cauchy 数据跨界零延拓，在连通外域恒零，和入射实部加 \(O(|X|^{-1})\) 的远处渐近矛盾。故在任一零点 \(Q\in K\) 取正交切向坐标 \(y\) 且 \(y(Q)=0\)，有有限首项
\[
                q^0(y)=q_l(y)+O(|y|^{l+1}),\qquad q_l\ne0
\]
其中 \(q_l\) 为 \(l\) 次齐次多项式。取 \(h\in C_c^\infty(1<|y|<2;\mathbb R)\) 使次数 \(\le l\) 的多项式矩全零，且
\[
                  \int h(y)\,q_l(y)|y|^{-3}\,dy\ne0 .            \tag{A3}
\]
确有这种 \(h\)，因为 \(q_l(y)|y|^{-3}\) 不是环上的多项式。限制到经过一个非零值的直径两段即可看出，若 \(l\ge3\) 则次数 \(l-3\) 的齐次多项式与其反向奇偶性冲突。

用实法速 \(h_\sigma(y)=h(y/\sigma)\)，其支撑环不动 \(Q\) 本点。其余有限等式的一阶变化均为 \(O(\sigma^{l+3})\)。确实，每个场读数形导等于对边值 \(-h_\sigma \partial_\nu U^0\) 的固定出射解读数。核在 \(Q\) 邻域光滑，因为全部压力读数和流体点读数均分离。三个谱矩阵导数亦为光滑核，使用 receiver 的精确重谱变分式，在反射后移动外壁或直接移动内壁，支撑远离交棱。面元和压力因子都包含在光滑核中。Taylor 展至 \(l\) 次后用消矩即得该界。考虑形导中由纯虚边值 \(-i h_\sigma\Im\partial_\nu U^0\) 产生的解，它在一固定远球上连同一阶导数也按同一消矩为 \(O(\sigma^{l+3})\)。该解的实部在壁上为零，取截断球上的出射算子，其剩余外球强迫同阶小。因此由固定逆与局部零迹估计，实部在 \(Q\) 的法导亦为 \(O(\sigma^{l+3})\)。

实边值 \(-h_\sigma q^0\) 的出射解记 \(W_\sigma\)。在 \(Q\) 平移转正并按 \(\sigma\) 吹起，以 \(\sigma^l\) 除解，得极限为上半空间边值 \(-h q_l\) 的实调和 Poisson 解。为核对极限，原边值有 \(H^1\) 提升范数 \(O(\sigma^{l+1/2})\)，由在厚度 \(\sigma\) 的管内乘截断直接得到。固定截断球的有界逆给出解的同阶 \(H^1\) 和 \(L^6\) 界。吹起后在扩大区域上梯度 \(L^2\) 和函数 \(L^6\) 一致有界。每个固定半球上图和边值光滑收敛，缩放波数趋零，局部椭圆估计给出子列光滑收敛到界。极限在全半空间保持上述能量和 \(L^6\) 界，其唯一性由零迹差的奇延拓和整空间调和 \(L^6\) 唯一性得出。由 Poisson 核
\[
 \partial_\nu\Re W_\sigma(Q)=
 -\frac{\sigma^{l-1}}{2\pi}\int h(y)q_l(y)|y|^{-3}dy
                       +o(\sigma^{l-1}).
\]
在已固定的有限校准变量中，取唯一选定方阵修正以保持所有旧方程，所需速度 \(O(\sigma^{l+3})\)，对 \(Q\) 的导数影响同阶。即使校准还移动 \(Q\)，在固定参数化上跟踪即可。因此校准后的实压力值在 \(Q\) 有独立非零参数导数。

选每个零点一个这样的参数方向，靠连续性、紧性只须有限个。合用隐函数定理保持原有限等式，在所有零点上参数和壁变量联合的实压力映射横截零。外侧紧余集有正离零裕量。在参数与壁变量乘积中的零流形上，向参数空间投影，Sard 定理给出任意近的正则值；在该参数处，壁变量方向的梯度不为零。这是光滑有限参数的应用。此时环速可能破坏解析性，故再对这一个选定小扰动及其余正规有限族在 \(K\) 上做一次上述解析近似和校准。横截性在 \(C^1\) 下开，全部零曲线仍留在原紧集内部。

## 3. 固定零曲线坐标

以校准中心为 \(z=0\)，保实压力二阶 jet (A1) 恒定，\(z\) 用 sharp-close 的其余坐标。在 \(z=0\) 的正侧远区实压力零集为有限条互离的实解析闭曲线（也允许为空）。这是紧的一维正则流形，可由有限个连通流形图覆盖。各曲线有实解析环管坐标 \((t,v)\)，\(t\in\mathbb R/\ell\mathbb Z\)，\(v\) 取沿壁上压力梯度的坐标，使
\[
                      q^0_{z=0}(t,v)=v .                         \tag{A4}
\]
例如取解析弧长参数和 \(\nabla q^0/|\nabla q^0|^2\) 的流。各管互离且缩到仍在解析区内。对邻近参考族用同一抽象坐标，经嵌入运输，保持管和稍大邻域的统一解析界。在 \(|v|\le4d\) 上可要求 \(\partial_v q_z^0>3/4\)，在 \(|v|\ge d\) 的管内符号仍为 \(v\) 的符号。取 \(d>0\) 充分小，固定之。空间法向管和所有使用的小邻域也可一致选择。至此所有有限几何选择、解析常数和非退化裕量固定，再选高阶校准的小尺度。

**cost9-ring**

# 真实参考壁上零压曲线的解析位移

沿用 cost9-start 的实解析壁管 \((t,v)\)，\(t\) 周期为 \(\ell\)，\(|v|<4d\)。固定位于整个管及稍大空间管外侧的截断大球和自由外球算子。记 \(P_A\) 为整个参考外域的复出射 Dirichlet 解算子，
\(\Lambda=\partial_\nu\Re P_A\) 作用在实数据上。只需处理任意有限个互离的上述管。所有常数允许依赖固定族。

## 1. 局部解析性与同时位移下的核

先说明所用正则性。在小解析壁图写空间管
\[
           X(t,v,n)=B(t,v)+n\,\nu(t,v).
\]
对两个壁参数作小常量平移，用支在图内、与平移量无关的光滑截断，使在更小图上恰为真实平移，延伸到空间管并在外球附近等于恒等。位移可在参数内乘只依赖原点位置的固定截断。由于 \(X\) 对变量解析，在有限个固定阶 \(C^j\) 范数下，拉回映射、雅可比及其逆对于平移量在一个小复盘内全纯且一致有界。对每个实际平移这是一张保持参考域的微分同胚。拉回的散射变分式是原可逆式的范数小解析扰动，故逆在该复盘内全纯，主部保持小扰动的强椭圆性。

对零迹壁片上的原齐次 Helmholtz 解，若其它强迫在平移支撑外，则拉回解随平移量在 \(H^1\) 中解析，由局部零迹估计在更小图上有 \(C^j\) 一致界。特别其法导在壁参数中解析。局部解也满足此结论，只需先在更大图中乘一个截断并在变化支撑外产生体源；该截断解就是具有此体源的出射解。若给定壁值解析，直接在更小图的拉回解用解析变化的迹并提升，或先由 Cauchy–Kowalevski 构造解析的局部同迹解相减。最后，有解析值迹及法导迹的齐次解，依 Cauchy–Kowalevski 跨界，和真实解之差具零 Cauchy 数据，由跨界零延拓和唯一延拓为零。此处不从光滑 Dirichlet 数据单独推断一般解的跨界解析性。

取 \(\alpha(v)=1\) 对 \(|v|\le d/4\)，支于 \(|v|<d/2\)。在空间管实现
\[
                 (t,v)\longmapsto(t+\tau,v+p\alpha(v))          \tag{B1}
\]
在 \(|v|\le3d\) 内的平移，外面截断。用 \(K(t,v;t',v')\) 表示 \(\Lambda\) 离对角的核，源端按参数 Lebesgue 测度写，已经含真实壁面积因子。则
\[
 \mathcal K(\tau,p;t,t',v)
 =K(t+\tau,p;t'+\tau,v+p\alpha(v))(1+p\alpha'(v))
\]
对实 \(\tau,p\) 可同时延为一致小复盘上的全纯函数，且
\[
             |\mathcal K(\tau,p;t,t',v)|
         \le C D^{-3},\qquad D=(|t-t'|_\ell^2+v^2)^{1/2}>0 .        \tag{B2}
\]
若 \(\Lambda\) 含取实部运算，先取复出射算子的全纯参数族，再将它与参数共轭反射后的共轭族平均。空间实输入时与所需实核一致。

以下给出核界的验证。两个固定拉回边界点 \(X,Y\) 的距离与 \(D\) 可比，在小 \(D\) 时只需同一图，较大 \(D\) 用固定分离常数。对复参数拉回式，取 \(X\) 附近支在半径 \(\eta D\) 以内的光滑边界近似点源，\(L^1\) 范数有界，\(\eta\) 小且固定。其解在 \(Y\) 附近半球有 \(L^2\) 范数 \(\le C D^{-1/2}\)。事实上，对任意 \(L^2\) 范数至多一且支在该半球的源，以双线性转置零迹式解，源在 \(H^{-1}\) 中的范数由 \(H^1\to L^6\) 及体积界至多 \(CD\)，故反解的 \(H^1\) 范数至多 \(CD\)。在 \(X\) 附近用局部齐次零迹边界估计，转置解法向通量的上确界至多 \(C D^{-3/2}\cdot CD\)。此式由尺度 \(D\) 缩放、零迹 Poincaré 和单位半球上的固定阶椭圆正则性得到。与上述近似点源配对，转置公式就给出了所述 \(L^2\) 界。再在 \(Y\) 取零迹边界导数，其大小至多 \(C D^{-5/2}D^{-1/2}\)。所有局部估计常数对小复参数一致，因为实强椭圆式仅受小复扰动，缩放系数通过任意需要的固定阶有界。法向通量、参数面元及法导之间的换算因子解析有界。对每个实参数让源趋向点源，得到离对角光滑核，其存在亦由上述转置估计对光滑源逐阶微分和分离正则性给出。近似核的局部有界全纯性、正规族和实参数上的唯一极限，给出 (B2) 的全纯性和界。交换两点的记号即可把 \(X\) 取作源端。

还需说明代入三阶消失数据时确实只用离对角核。对 \(C^3\) 数据在评价点消失至二阶，靠近该点乘半径 \(\eta\) 的截断，能量提升为 \(O(\eta^{7/2})\)，在该尺度的边值除以 \(\eta^3\) 后固定 \(C^3\) 有界。缩放和局部估计给出的法导 \(O(\eta^2)\) 趋零。余下数据核公式按 (B2) 绝对收敛，取极限即得无附加局部项的普通积分。

## 2. 环上算子无损

令 \(\beta(v)\) 为光滑截断，\(0\le\beta\le1\)，在 \(|v|\le d\) 等于一，在 \(|v|\ge 2d\) 为零。取实 \(p(t)\) 于 \(H^m(\mathbb R/\ell\mathbb Z)\) 的小球，\(m=20\)。本节 \(p\) 指曲线位移，不是照射。令
\[
     b_p(t,v)=\beta(v)(v-p(t))^3,\qquad
     \mathscr T(p)(t)=(\Lambda b_p)(t,p(t)).
\]
则 \(\mathscr T\) 是小球内 \(H^m\to H^m\) 的实解析映射。且将输入函数和输出同时作周向平移时，对应的共轭算子关于平移量亦为实解析。后一个性质不要求每个试验输入都解析。

事实上用源变量 \(t'=t-z,\ v'=v+p(t)\alpha(v)\)，由 \(\beta(v')=\beta(v)\)，得对应同时平移 \(\tau\) 后的算子
\[
 \mathscr T_\tau(p)(t)
 =\int\!\!\!\int
 \mathcal K(\tau,p(t);t,t-z,v)\,\beta(v)
       [v+p(t)\alpha(v)-p(t-z)]^3\,dv\,dz .                       \tag{B3}
\]
即若 \(S_\tau p(t)=p(t+\tau)\)，则
\(\mathscr T_\tau(S_\tau p)=S_\tau\mathscr T(p)\)。
注意 (B1) 在核中只代入一个标量 \(p(t)\)，没有把整条未知曲线当作解析嵌入。

把 (B2) 在第二参数展开，Cauchy 估计及 \(t,t-z\) 的同时平移给出其 \(j\) 次系数和该系数至多 \(m\) 次 \(t\) 导数的上界 \(C_m^{j+1}D^{-3}\)。在近对角区括号为 \(v+p(t)-p(t-z)\)。对至多 \(m-2\) 阶的 \(t\) 导数，每一这样的因子在上确界中仍为 \(O(D)\)，因为 \(H^m\) 嵌入 \(C^{m-1}\)。对总计至多 \(m\) 次微分，至多一个因子接受 \(m-1\) 或 \(m\) 个导数，把该因子放 \(L^2(dt)\)，无需其保留 \(D\) 的小量。其余低阶因子放上确界，至少两次消失仍在。因而积分的 \(H^m\) 界由可积的 \(D^{-1}dv\,dz\) 支配，系数只损失 \(C_m^{j+1}\) 及可吸收的 Leibniz 多项式。离对角区无奇性。这些估计逐个多线性因子成立，给出小球上幂级数和一切较小球上的导数收敛。关于 \(\tau\) 的解析性来自同一估计在稍小复盘上的一致性。

## 3. 闭零环与真实根

设 \(Q(t,v)\) 为给定解析实函数，在共同复邻域内接近 (A4) 或其充分小的一致解析扰动，取 \(\partial_v Q>2/3\)。用小常数 \(\epsilon>0\) 解
\[
                 Q(t,p(t))-\epsilon\mathscr T(p)(t)=0.           \tag{B4}
\]
当 \(Q\) 充分接近 \(v\) 时左边对于 \(p\) 的导数在小球上接近恒等，减去左端得收缩，唯一小解对 \(Q\) 及核连续。把 \(Q\) 改成 \(Q(t+\tau,v)\) 并用 (B3) 后，映射随 \(\tau\) 在同一 Banach 空间解析。由解析隐函数定理及局部唯一性，解恰为 \(S_\tau p\) 并对 \(\tau\) 解析，故 \(p(t)\) 在整个圆上实解析。实解析半径只需对最终已选解为正。

在实际联合方程中，\(Q\) 为除本环源 \(-\epsilon b_p\) 之外的所有试验项的实法导。其余环的贡献与本环分离，故对前者的未知也有有界连续的导数。若还有与本环分离的非解析尾迹，先在联合小球上用 Lipschitz 收缩解出所有未知，再把其余试验项冻结重用上段论证即可。此时 \(Q\) 在 \(|v|<d/2\) 上解析足够，所需的统一界由第一节的局部解估计给出。

设最后试验实场 \(F\) 在 \(|v|<d\) 的迹为 \(-\epsilon(v-p(t))^3\)，法导 \(q(t,v)\) 满足 \(q(t,p(t))=0\) 且 \(\partial_v q>1/2\)。取指向流体的真实法坐标 \(n\)。迹、壁均解析，故 \(F\) 在近环处跨界解析。令 \(w=v-p(t)\)，以 \(n=w^2 h\) 代入，消去三次得
\[
     -\epsilon+h\int_0^1 \partial_v q(t,p(t)+\sigma w)\,d\sigma
       + w h^2\int_0^1(1-\sigma)F_{nn}(t,v,\sigma w^2h)\,d\sigma=0.
\]
系数均解析，\(h\) 方向导数在小解处有正下界，故有实解析小正解 \(h=O(\epsilon)\)。由固定阶估计，其前五阶导数均为 \(O(\epsilon)\)，只需 \(F\) 的相应固定阶界和 \(p\) 的 \(H^{20}\) 界。该零图在 \(w\ne0\) 时严格位于参考外域。在 \(w=0\) 处虽与参考相切，仍由上述方程得到解析性。环外若另加不解析的光滑尾迹，先令尾迹在 \(|v|\le d\) 恒零，起用它时 \(q\ne0\) 且已有严格正位移，故只须在内点对真实场作解析隐函数。整个环的构造只用了参考实部的一个标量迹，没有增加入射相位。

**cost9-close**

# 实迹尾项、三组小方程及同一真实外域

本文依赖 cost9-start 与 cost9-ring，使用 sharp-axis、sharp-high、sharp-close 的原记号。这里只写替换及其估计。以 \(A=A_z^0\) 表示有限校准参考体，以 \(X=(a,u,s)\) 表示缩放变量，物理模型坐标加下标 \({\rm ph}\)。在平面盘上有 \(Y_{\rm ph}=\delta (u,s)\)。\(X\) 的原点是 \(P\)。参考体的指向流体法向管长度记 \(n\)，平面盘内 \(n=a_{\rm ph}\)。固定的有限参数 \(z\) 如 (R20) 所述，\(P_A\) 为真实出射的边值解算子，\(R_A\) 为零迹出射的 \(\Delta+1\) 体源逆。

## 1. 一个任意光滑的小尾迹

在所有参考体共有的紧抽象壁上选一列非负光滑函数 \(\psi_j\)，使每个点的每个邻域中都有一个支在该邻域且在该点为正的 \(\psi_j\)。例如用一组可数基和嵌套的平滑截断。取 \(c_j>0\) 使各固定阶 \(m\) 的 \(\sum_j c_j\|\psi_j\|_{C^m}\) 均有限。定义
\[
  \phi(t)=\begin{cases}e^{-1/t},&t>0,\\0,&t\le0,\end{cases}
 \quad
 W(q)=\sum_j c_j\psi_j
   \{\phi(\min_{\operatorname{supp}\psi_j}q)
        -\phi(\min_{\operatorname{supp}\psi_j}(-q))\}.
\]
这是连续实函数空间至任意固定 \(C^m\) 的有界 Lipschitz 映射，因为最小值算子 \(1\)-Lipschitz 且 \(\phi'\) 有界。\(q\ne0\) 处 \(W(q)\) 具有同一严格符号。在每个点、每阶空间导数都有
\[
                   |\partial^j W(q)|\le C_j\phi(|q|),            \tag{C1}
\]
因每个出现的最小值不超过该点的相应带号值。若 \(q\) 光滑，则 \(W(q)/q^3\) 以零填补 \(q=0\) 之后非负且光滑。事实上在 \(q\ne0\) 处逐阶求导仅损失 \(|q|^{-1}\) 的固定幂和 \(q\) 的有限阶范数，所有导数趋零；在零集上用 \(|q(Y)|\le C|Y-Y_0|\) 对差商归纳即可。此除法对有界的任意固定光滑范数族有对应的一致界和连续性。它不要求 \(q\) 的零是正则零。

取 \(\epsilon=\delta^{100}\)。取壁上的 \(\mu_\delta\in[0,1]\) 如下。

* 在中央 \(\max(|u|,|s|)\le1/8\) 为零，在 \(\max(|u|,|s|)\ge1/4\) 的中央外圈为一。
* 在各远端实压力管 \(|v|\le d\) 为零，\(|v|\ge3d/2\) 为一。选 \(\beta>0\) 直至 \(|v|<2d\)。
* 其它位置为一。中央用固定缩放截断，故在原坐标每个固定 \(C^j\) 范数至多 \(C_j\delta^{-j}\)。

这里允许在中央核心及各远环各自的过渡带 \(\mu_\delta\) 取零，因为已有核心迹在那里保持严格立方符号。全壁的附加实迹定义为
\[
               g_e=-\epsilon\mu_\delta W(q).
\]
稍后 \(q\) 将是整个试验实场的真实参考壁法导，而非指定目标。

## 2. 一套全局试验实场

取包含所有材料、测点和作图管的固定大球，在截断球内的余隙选一个包围它的自由环带 \(J\)。输入除 (R20)、(H27) 所用的有限 \(z\) 及高阶变量 \(x\) 外，改用
\[
             f\in L^2(J;\mathbb R),\qquad\|f\|_2\le\delta^{13/4}.
\]
该变量代替原局部奇解析返回。把 \(x\) 的输入球改成
\[
             \|x\|_{\mathcal D}\le M r^3(\delta^2+c\delta+r\delta).     \tag{C2}
\]
取 \(V_x\) 如 (H20)，其 \(\|\,\cdot\,\|_\infty\le C\|x\|\)，每固定 \(C^j\) 范数 \(\le C_jr^{-j}\|x\|\)。中央变量 \(y\)、\(w,b\) 由 (E27) 给出，中央缩放迹 \(g\) 用 (E24)，物理参考壁上的 \(g_c=\delta^2g(Y_{\rm ph}/\delta)\) 以零延拓。远环上的 \(p_i\) 为 cost9-ring 的未知，令 \(g_d=-\epsilon\sum_i b_{p_i}\)。取
\[
 \begin{split}
       g_{\rm all}&=g_c+g_d+g_e,\\
       F_{\rm tr}&=F^0+\Re P_A g_{\rm all}+\Re R_A f,\\
             q&=\partial_\nu F_{\rm tr}.
                                                                    \tag{C3}
 \end{split}
\]
这里 \(F^0=\Re U_A\)。实场在全体作图管内齐次。它将在固定点等于真实实部。未对 \(F_{\rm tr}\) 单独施加一个替代出射条件。

对给定的 \(y,p_i\)，先在 \(C^0\) 上用收缩解 (C3) 的最后一式，即将 \(g_e\) 中的 \(q\) 作为迭代变量。固定参考族有 \(\|\partial_\nu P_A g_e\|_{C^0}\le C\|g_e\|_{C^4}\)，差值的 Lipschitz 常数为 \(O(\epsilon\delta^{-4})\)。各个给定项连续，故唯一可解。对于 \(y,p_i\) 的小固定 Sobolev 球，\(q\) 的依赖一致 Lipschitz，例如 \(g_c\) 在物理 \(C^4\) 范数的差至多 \(C_r\delta^{-2}\|\Delta y\|_{H^m}\)，故 \(q\) 的 Lipschitz 界至多 \(C_r\delta^{-2}\)；此处不需小量。实迹 \(g_e\) 的物理 \(C^j\) 范数为 \(O(\epsilon\delta^{-j})\)，差值至多 \(C_{r,j}\epsilon\delta^{-j-2}(\|\Delta y\|+\sum_i\|\Delta p_i\|)\)。以下所需 \(j\) 不超过 32，即使再损失缩放因子 \(\delta^{-2}\) 各估计也远小于 \(\delta^3\)。较高阶只在尺度固定后使用。高阶项对于 \(y\) 的低阶估计可取与 \(r\) 无关的常数，因为 \(w=0\) 在 \(\theta\) 的支撑上。

## 3. 中央方程和远环方程的联合求解

在中央平盘，写
\[
        F(X)=\delta^{-2}F_{\rm tr}(P+\delta X)
              =B(X)+\mathscr P_\delta g(X)+T_e(X),                 \tag{C4}
\]
其中 \(T_e=\delta^{-2}\Re P_A g_e(P+\delta X)\)，其余项归入 \(B\)。

\(B\) 在整个固定物理平面盘上零迹，齐次并可奇延拓。对 \(B-F_\delta^0\) 用下列估计。

1. \(\Re R_A f\) 有物理 \(H^1\) 界 \(C\delta^{13/4}\)。奇延拓、内部估计和零迹使在固定缩放盒内、除 \(\delta^2\) 后的各固定 \(C^j\) 界为 \(C_j\delta^{9/4}\)。远环项在平盘分离并零迹，界为 \(C\epsilon/\delta\)。
2. 对 \(\Re P_Ag_c\) 减掉平面半空间积分，用 (R24) 相同的物理 \(L^2\) 和奇延拓估计。对 \(y\) 在小球上的差，物理提升有 \(H^1\) 范数 \(\le C\delta^{5/2}\|\Delta y\|_{H^m}\)，因为值的差 \(O(\delta^2\|\Delta y\|)\)，一阶导差 \(O(\delta\|\Delta y\|)\)，支撑体积 \(O(\delta^3)\)。相应物理平面积分的 \(L^2\) 范数 \(\le C\delta^{7/2}\|\Delta y\|\)，按 (R24) 的远近分解直接得出。因此缩放后 \(B\) 对 \(y\) 的 Lipschitz 常数为 \(C_j\delta^{3/2}\)。在 \(y=0\) 及最终 \(\|y\|=O(\delta)\) 时，\(g\) 的 \(C^1\) 范数为 \(O(\delta)\)，原 (R24) 的 \(O(\delta^{5/2})\) 缩放估计成立。这里 (C2) 及 (H21) 给 \(V_x\) 的 \(C^1\) 界，\(r\) 先固定。
3. 未扰动场满足
\[
 F^0_\delta=T_2+\delta T_3^o+c\delta(as^2-a^3/3)+O_{\rm ref}(\delta^2)
\]
在全部所需缩放盒和各固定阶成立，由 (A1) 和调和三次递推即得。

中央仍解 (E28)，其中 \(F\) 改用 (C4)，即强制
\(q(P+\delta(0,w(s),s))=0\) 于 \(|s|\le2L\)。同时各环解 (B4)，其中 \(Q\) 为从 (C3) 扣掉该环自己的贡献后的实际法导。远环相互分离，环上中央项及其关于 \(y\) 的差分别有 \(O(\delta^{5/2})\) 和 \(O(\delta^{5/2})\|\Delta y\|\) 的所需固定阶界，直接用分离处零迹估计。半径区 \(|v|\le d/2\) 内尾迹也分离。故所有远环方程减去 \(p_i\) 后在 \(H^m\) 小球上的 Lipschitz 常数可取 \(<1/8\)，包括对中央变量的依赖。它们在 \(y=p_i=0\) 处的缺陷趋零，由 (A4) 及 \(z\to0\) 即得。

按 sharp-axis §§2–4，(E28) 的左端可写成
\[
    y+\mathscr A_L(\gamma y)+\zeta(s)c\delta s^2+\mathscr E_{\rm rem},
        \qquad
      \|\mathscr A_L(\gamma y)\|_{H^m}\le (C/L)\|\gamma y\|_{H^m}.       \tag{C5}
\]
确切地说 \(\mathscr A_L\) 是 (E27) 中 \(b\) 的截断和周期像误差。sharp-axis §2 的交换子界只用输入 \(\gamma y\) 支在 \(|s|\le4\)，故其误差用 \(\|\gamma y\|\) 而非整圈 \(y\) 范数控制。余项在足够小固定球上有小 Lipschitz 常数，包含对所有远环变量的依赖。这来自上述 \(B\) 变化界、尾迹界和 sharp-axis §3，特别是其核估计保持 \(H^{m-3}\to H^m\) 而无导数损失。明确地，在解处
\[
    \|\mathscr E_{\rm rem}\|
       \le C_L\|x\|+O_{{\rm ref},L,r}(\delta^2)
                 +C_L(\delta+\|y\|)\|y\| .                        \tag{C6}
\]
这里 \(V_x\) 的贡献按该章 §4 只要 \(O(\|x\|)\)，不把中心的高导数损失放入 \(C_L\)。\(T_e\) 用小 \(C^{m+2}\) 界即可，毋须在试验 \(w\) 上预先假设其迹消失。

用积空间最大范数或有限等价加权范数，减去各方程左端是收缩，获得唯一小解，
\[
               \|y\|\le C_L(c\delta+\|x\|)+O_{{\rm ref},L,r}(\delta^2).
\]
这一估计也可在所有远环变量的小盒上直接先由 (C5) 得到。解在所有输入上连续。光滑性不需要 \(W\) 对函数可微：在解处冻结已经得到的尾迹 \(g_e\)、返回 \(B\) 和 \(T_e\)，重用 sharp-axis §4 的平移论证即得 \(y\) 光滑。各环则冻结其它实际贡献，用 cost9-ring §3 得 \(p_i\) 解析。固定尺度下对应的光滑收敛也从同样的冻结论证得到。事实上 \(q\) 在 \(C^0\) 收敛已使 \(W(q)\) 在任意固定阶收敛。

## 4. 常数次序、正侧压力与高阶校准

先取 \(L\) 足够大，选 (C2) 的 \(M\)（本章此字母指半径常数），再取 \(c>0\) 小，然后固定有限体，先小 \(r\)，最后小 \(\delta\)。以下给出各次序所需的界。由 (C5) 乘 \(\gamma\) 并吸收 \(C/L\) 项，
\[
      \|\gamma y\|\le C_1 c\delta + C_L\|x\|
                                   +O_{{\rm ref},L,r}(\delta^2).
\]
\(C_1\) 可与 \(L\) 无关，因 \(\gamma\) 的固定支撑。由一维嵌入和 (C5)
\[
   |y(s)+c\delta s^2|\le (C_2/L)c\delta+C_L\|x\|
       +O_{{\rm ref},L,r}(\delta^2)\qquad(3\le |s|\le 2L).
\]
各固定 \(\|x\|/(c\delta)\) 的上界可按 (C2) 用先 \(r\) 后 \(\delta\) 任意缩小。因此 \(w=0\) 于 \(|s|\le3\)，且 \(w\le0\) 于 \(|s|\le2L\)。这一符号是试验解本身的可证性质。

在物理平面小固定盘内有 \(\partial_{u_{\rm ph}}q>1/2\)，因为 (A2) 以及 (C4) 中平面 Poisson 项的物理二阶导数至多 \(O_r(\delta)\)。后者在缩放支撑附近用局部估计，远离两倍缩放支撑直接微分核。其它项用奇延拓或尾迹小界。故 \(|s|\le2L,\ u>0\) 时 \(q>0\)。对 \(|s|\ge2L\) 仍在物理小盘内，再看 \(u=0\)。把平面迹拆成未平移的奇三次项、该项的平移差及其余两项。仅对第一项和后两项在该轴点用 (E21)，对平移差使用一般边界正则性。未平移的奇三次项对 \(u=0\) 的贡献恰为零，\(|w|\le C_L\delta\) 导致的缩放法导误差至多 \(O_L(\delta^2)\)，因平移后的三次项之差在所需固定阶范数即为此量。\(b\) 项支在 \(|s|<L\)，其 \(L^2(ds)\) 范数至多 \(C c\delta\)，由 (E27)、(E26) 和 \(\gamma y\) 的界可取与 \(L\) 无关的 \(C\)。故它在 \(|s|\ge2L\) 的物理法导贡献至多 \(C c\delta^2 L^{-5/2}\)，由距离至少 \(L\)、核界 \(CL^{-3}\)、\(L^1\) 花费 \(O(\sqrt L)\) 和缩放因子 \(\delta\) 得到。此处物理距离有界，(E21) 的余弦因子不增阶。高阶小迹的同一贡献至多 \(C\delta\|x\|L^{-3}\)。剩余物理返回和尾迹为 \(o(\delta^2)\)。这些误差小于 (A2) 给出的 \(c\delta^2s^2/2\)，故 \(q(0,s)>0\)。中央正侧的其余闭区域由原正裕量处理。最终在全部正侧参考壁，除远端的各个解析零环外，\(q\) 不消失。

高阶校准用 \(E=F-V_x\)。中央 \(\max(|u|,|s|)\le1/8\) 内，\(g_e\) 恒零，
\[
               E(0,u,s)=-\delta u^3+u^4 b(s),\qquad
               E_a(0,0,s)=0 .
\]
因此 cost8-axis 仍给出固定小球的解析恢复，并和 sharp-high §3 一样排掉全部低角模。以该章的同一个 \(E_*\) 为比较，在固定缩放小盒内实上确界的误差是
\[
              C_L(c\delta+\|x\|)+O_{{\rm ref},L,r}(\delta^2).
\]
这是由 (C4)、(C6) 和 Poisson 的上确界界得出。差的迹和轴条件满足 cost8-axis，因此同一界在更小固定复球上成立。高阶逆 (H24)–(H26) 遂给
\[
            \|x'\|\le C_L r^3(c\delta+\|x\|+r\delta)
                              +O_{{\rm ref},L,r}(r^3\delta^2).     \tag{C7}
\]
取 \(M>8(C_L+1)\)，可先取 \(c\) 使 \(M c\) 和 \(C_Lc\) 足够小，不依赖后面有限族中的常数。取 \(r\) 使 \(M r\) 和 \(M r^3(c+r)/c\) 足够小，再由 \(\delta\) 吸收具有固定常数的二阶项到 \(c\delta\) 中，故 \(x'\) 落在 (C2)。这也同时实现了前面关于 \(\|x\|/(c\delta)\) 的要求。

## 5. 非负零图在全壁拼合

在中央，设 \(v=u-w(s)\)。由以上小量，sharp-high (H28) 仍成立：\(|v b|\le\delta/4\)，且高阶项在 \(w=0\) 时除以 \(u^3\) 的绝对值至多 \(Cr^{-3}\|x\|\le\delta/4\)。因此 \(g/v^3\le0\)，并在中心盒内 \(\le-\delta/2\)。在 \(|s|\le2L\) 及中央支撑的稍大 \(u\) 区间，\(q/(\delta v)\) 光滑且有正下界，因为轴方程和 \(\partial_{u_{\rm ph}} q>1/2\)。由 (C1)
\[
      \frac{\delta^{-2}g_e}{v^3}
              =-\epsilon\delta^{-2}\mu_\delta
                 \frac{W(q)}{q^3}\left(\frac{q}{v}\right)^3\le0 .
\]
缩放所需 \(C^j,\ j\le9\) 范数远小于 \(\delta\)，用 \(q=\delta F_a\) 及缩放 \(F\) 的有限阶有界性和 (C1) 逐阶微分即可。于是 (H29) 用总迹代替 \(C_*\)，给 \(a=H=v^2 h\)，\(h\ge0\)，\(\|H\|_{C^5}\le C_r\delta\)；这里 \(a,H\) 均为缩放坐标。其法向导数除以 \(v\) 的积分因子仍有正下界。若需在 \(|s|=2L\) 周围写在同一开盒上，可把 (E28) 的 \(\zeta\) 一开始取到 \(|s|\le 2L+1\) 恒一。其支撑仍在 \(|s|<3L\)，所有估计不变。

在各远环的 \(|v|\le d\) 用 cost9-ring §3，\(|v|\ge d\) 的远环过渡带上 \(q\) 非零，主迹与尾迹的符号均与 \(q\) 相反。只要 \(\mu_\delta=0\)，主迹就保持严格符号。在其它仅有尾迹之处用真实物理法坐标 \(n\)，令 \(n=q^2 h\)。方程写成
\[
     -\epsilon\mu_\delta W(q)/q^3+h+
                  qh^2\int_0^1(1-\sigma)
                        \partial_n^2F_{\rm tr}(\sigma q^2h)\,d\sigma=0.
                                                                  \tag{C8}
\]
这在任意零集上也光滑。二阶系数在所需作图管内一致有界：在中央附近由平面 Poisson 物理二阶估计，其它位置由分离正则性。故有唯一小非负解。高阶微分不会影响小解的存在。具体地在固定物理管内，\(F_{\rm tr}\) 至七阶导数按固定 \(r\) 至多 \(C_r\delta^{-8}\)，更精确地用平面核、局部提升和奇延拓可取第 \(j\) 阶 \(\le C_r\delta^{-j}\)（\(j\le 10\)）。\(q\) 的第 \(j\) 阶可取 \(C_r\delta^{-j}\) 因一阶已经有界，在缩放图亦然。把空间尺度缩为 \(\delta\)，所有 (C8) 的系数在该尺度至五阶有界，因 \(\partial_n^2F_{\rm tr}\) 在该尺度同样有界到五阶，且 \(q\) 和 \(W(q)/q^3\) 亦如此。隐函数中若同时对 \(h\) 求导，每次至多再损失 \(\delta^{-1}\)。等价地先置 \(h=\epsilon b\) 后除以 \(\epsilon\)，该损失被 \(\epsilon\) 吸收。因此 \(q^2h\) 的物理 \(C^5\) 范数为 \(O_r(\epsilon\delta^{-5})\)。远环过渡带直接由 \(q\) 有正的绝对值下界得 \(O_r(\epsilon)\)。

这些图在重叠处相同。远管交叠区压力有固定离零界。中央的交叠可选在 \(g_c\) 已为零的开领，在那里 \(q/(\delta v)\) 有正下界；(C8) 的小根转换到中央 \(H=v^2h\) 变量仍为小根，因 \(q/(\delta v)\) 同时有上界。在 \(v=0\) 处由连续性拼合。各处的非负图均在真实参考外域的闭包内，局部非负根方程在 \(h=0\) 若使用光滑延拓作隐函数，评价原场只用 \(h\ge0\)。

新壁的每个 \(x>0\) 点都实解析。中央 \(x_{\rm ph}=\delta(u-H)/\sqrt2>0\) 必有 \(u>0\)，因此 \(q>0\)，\(v>0\)，且主迹或尾迹至少一个严格负，故 \(H>0\)。远环压力零点由解析根处理。其它正侧在 \(q\ne0\) 时也有严格正位移。所有这些严格正位移根均为参考流体内实解析 \(F_{\rm tr}\) 的正则零：中央真实法向导数为 \(\delta v\) 乘 (H29) 的 \(h\) 导数，(C8) 对应 \(q\) 乘其 \(h\) 导数，远环同理。故物理零面作为内点解析子流形，与用于参数化的光滑参考面是否解析无关。需补核对负侧参考点能否因位移变成正侧。离缝固定距离者不能；缝上除中央小盘外 \(q\) 在参考两侧的一个共同邻域严格正，尾迹严格负，故即使跨越也在上述内点论证内。中央使用准确的 \(x_{\rm ph}\) 公式。因而没有漏掉缝附近的新外露点。

近原点 \(F=E+V_x\) 且 \(F_{au}(0)>1/2\)，真根 \(H=u^2h\) 有 \(h(0,0)>0\)。cost8-root 直接给出 (H30)。由于正侧连通而且接近 \(P\) 的正侧上有非零的二次弯曲，解析恒等定理排除该正侧任何平面开片。这里并不声称沿整条接缝解析。

## 6. 返回真实波

将 (R22) 中实迹改为 \(g_{\rm all}\)，虚部分量在上述新壁取零，外球仍为原单一复出射算子及系数一的平面波强迫。由 (C8) 估计，中央核心外的附加位移可用固定物理厚度或厚度 \(\delta\) 拉回，范数损失均远小于 \(\delta^{7/2}\)。在中央用原厚度 \(\delta\) 的拉回，两者用固定缩放分割函数拼合，交叠处仅有超小尾迹位移。真实法向管在平面处就是原竖直拉回。总体 \(C^1\) 小量 \(O_r(\delta)\)，位移 \(O_r(\delta^2)\)。附加实迹有物理 \(C^1\) 界 \(O_r(\epsilon\delta^{-1})\)，故可在固定壁管提升。于是 sharp-close §2 的可逆性和 (R23) 不变，§3 的压力、流体内测点和全谱矩阵估计 (R25) 不变。其关键局部假设仍是 \(G^0(P+\delta X)=O(\delta^2)\) 和缩放 \(H\) 至五阶为 \(O_r(\delta)\)。壳室、拓扑和射线净空均由同一小 \(C^1\) 扰动保持。

记耦合解为 \(F^b,G^b\)，令
\[
       E_0=F^b-F^0-\Re P_A g_{\rm all},\qquad
       f'=[\Delta,\chi]E_0 ,
\]
其中 \(\chi\) 在 \(J\) 内侧为一、外侧为零，过渡紧支于 \(J\)。\(E_0\) 在截断球内解齐次方程并在参考壁上零迹。(R23) 和实迹提升使其 \(H^1\) 范数至多 \(C_r\delta^{7/2}\)，故 \(f'\) 落回输入球，且由环带内点正则性有紧像。以
\[
                     (x,f,z)\longmapsto(x',f',z-Z^b)
\]
替代 (R26)。连续性和紧像仍成立。对有界输入列分别取 \(x,f\) 的弱收敛子列和 \(z\) 的收敛子列。\(V_x\) 在各固定闭半盒上光滑收敛，\(\Re R_A f\) 在所有参考壁管上光滑收敛（体源分离、固定图拉回、弱唯一极限）。联合收缩与冻结论证给所有构造量的光滑收敛，特别参考零迹根在任意零集上的连续性由 (C1) 和 (C8) 保证。中央 \(E\) 在缩小的固定复球有一致解析界，且实 Taylor 系数逐个收敛，从而高阶返回按 sharp-high §2 依范数收敛。此处无需假设整个参考壁上的场都解析。其余各项同 sharp-close。由闭凸球上的紧映射不动点得到真实闭合。

在固定点，由零迹、紧截及出射唯一性
\[
                         R_A f'=\chi E_0 .
\]
因此在所有作图管内有 \(F_{\rm tr}=F^b\)。每个实际零图的法位移都非负，新外域是参考外域子集。于是实部限制到新外域、与 \(G^b\) 合并，正是给定唯一入射的真实总场。虚拟体源和环带坐标均不属于该总场的方程。全部实镜面行、近临界单点权、虚压力有限读数、完整室双重谱、单体合法性和有限前缀按 sharp-close 最后两段得出。

**独立反检验。** 原构造的远板测试在此仍可保留，读数点随壁移动，由分离和局部估计仍有严格模长裕量。另在固定平盘中选择 \(s_{\rm ph}\ne0\) 小且与 \(\delta\) 无关，(A2) 给出横截缝附近严格正实压力。交缝移动趋零，真实实部法导在该区仍有正裕量。若实际镜像同场，则此横截交缝上的真实总场梯度必须为零：从共同外侧两个独立零壁的切平面导数在交缝同为零，切平面之和张成三维空间。故本加强构造没有排除这些独立物理障碍。其严格新增点只在于，保持上述全部校准及 \(\lambda>1\) 同阶代价时，能用同一真实单体去掉外露面上的所有平面开片，并使该开面处处解析。

## 7. 替换高阶返回时的接口

本章可将 (H23) 的特定 Riesz 返回换成另一个返回，条件如下。

* 输入 \(x\) 的势仍满足 (H20)–(H22) 的全部使用性质，包括低角模消去、弱收敛到闭半盒上的光滑收敛、各固定阶界和 cost8-root 所需的负半空间指数矩。若不改变 (H20)，这些性质自动保留。
* 对本章的实际解析输入 \(E\)，返回 \(x'\) 使 \(E+V_{x'}\) 的全镜像奇 jet 为零，并有 (C7) 的量级。影响 \(c\delta\) 首项的常数在选 \(c\) 和有限参考族前须可界定，允许依赖预先固定的高阶方案。允许把另一个 \(o(\delta)\) 误差放进 (C7) 的括号，只要在固定 \(L,M,c,r\) 后对整个输入球一致。高阶返回还须在 §6 的紧化列上依范数收敛。若其只依赖 \(E\)，已有的逐项收敛加一致解析界足够检验相应的连续性。
* 若需附加实流体读数，要求返回同时精确消除这些读数。特别地，若都在中央固定缩放小球内，满足 \(a>0\) 且在最终壁上方，则应直接对场 \(E+V_{x'}\) 的线性读数操作。在不动点该场等于真实缩放实部。在 (C3) 的试验阶段不应将 \(E+V_{x'}\) 和 \(E+V_x\) 混同。
* 较远有限读数仍须按 (R25) 处理，且与变化盘保持独立的物理正距离。靠近 \(P\) 的新增无限读数不由那里的内点估计自动支付。若附加读数涉及真实虚部或其他额外输入，须另核对其对应的实现、代价与紧性。

在这些前件下，§§1–3 只计算当前输入，§4 的最后一步只用上述上界使返回留在 (C2)，§5 只用输入球估计，§6 再用返回紧性和不动点等式。因此该替换保留本组作者稿的外露开面解析性，不要求附加读数的线性逆在全体非解析场上有界。

**Strengthening with a positive limiting weight.**

Use the following chapters with $l=\lambda$. The harmonic Green pole construction is given first in its basic form. Section 4 of direct-joint uses a stronger regularization at the same poles. Equations (D20)–(D27) below are applied with that strengthened test and the indicated list. $D$ used for an angular derivative operator is distinct from the positive scalar in the schedule. On each fixed material the physical coordinates of an endpoint relative to $P$ are $\delta r e_i/\rho_i$.
The following chapters use the variables $Z=X/r$ of (H20), i.e. physical coordinates $P+\delta r Z$. The scaled wave number is $\kappa=\delta r$. Write $M$ for exchange of $a,u$, $t=(a+u)/\sqrt2$, $x=(u-a)/\sqrt2$. Here $\rho$ without a subscript will denote a large pole distance, not the transverse radius in (H1). Put
$$
 \Phi_l(v)=v^2/\log^l(e+v),\qquad l>1.
$$
Use densities $f=x_0 w_l^2$ where $w_l$ is (H1) with $\gamma=1,\lambda=l$ and $x_0$ is in its projected real Hilbert space (the $x$ of H20). Set
$$
 \|f\|_{[l]}=\|f/w_l\|_2,\qquad
 {\cal V}_f(Z)=\int_{\mathcal A}
 \frac{\cos(\kappa |Z-\xi/R^2|)}{R|Z-\xi/R^2|}\,f(\xi)\,d\xi .           \tag{D1}
$$
The five angular moments of $f$ vanish on almost every measured semicircle, using ordinary angular integration. This condition and the norm characterize the density space. Increasing $l$ gives a contraction inclusion, since the angular factor is unchanged and the radial weight increases. Multiplication by a radial factor commutes with $J$.


# Keeping all the old moments and all earlier probes

## 1. Exact normal kernels and their harmonic representatives

Continue the conventions of (D1). Fix $1<l_0\le l\le l_*$, with $l_0,l_*$ fixed, and take $0<\kappa\le1$ sufficiently small for (H4) at $l_0$. All the radii below are at least $100$, with polar directions $e=e_\theta$ on the specified arc. A point is denoted $i=(\rho_i,e_i)$, distinct points having distinct locations. Write
$$
 \begin{split}
 K_i^\kappa(\xi)&=
 \left.\partial_{Z_x}\frac{\cos(\kappa|Z-\xi/R^2|)}
                             {R|Z-\xi/R^2|}\right|_{Z=e_i/\rho_i},\\
 K_{\rho,e}^0(\xi)&=\frac{\rho^3 \xi_x}{|\xi-\rho e|^3},\\
 Q_i(\xi)&=K_i^0(\xi)+\int_0^1 L_{\rho_i}(v)K^0_{\rho_i/v,e_i}(\xi)\,dv,
 \quad
 L_\rho(v)=\sum_{j\ge1}
       \frac{(-\kappa^2/(4\rho^2))^j}{j!(j-1)!}\,
               v^{3/2}(1-v)^{j-1}.                              \tag{D7}
 \end{split}
$$
Here $R=|\xi|$, $\xi_x=(\xi_u-\xi_a)/\sqrt2$. The harmonic kernel follows by direct differentiation at zero frequency and the inversion formula for distance. All kernels change sign under $M$. The harmonic representative $Q_i$ is well defined off the ray from $\rho_i e_i$ to infinity in direction $e_i$, by local uniform convergence with derivatives. On $\mathcal A$, $|Z-\xi/R^2|\ge c(\rho_i^{-1}+R^{-1})$ at the indicated evaluation, by positive angular separation from every measured direction. Hence $|K_i^\kappa|\le C(1+R)$ and its measured norm is bounded independently of the node.

For a finite high-mode antisymmetric harmonic test polynomial $P$ as in (H3), take real $b_i$ on a finite node list. Set
$$
 Q=P+\sum b_iQ_i,\qquad Q^\kappa=\mathcal H_\kappa P+\sum b_i K_i^\kappa,
 \qquad D=\Omega(\Omega^2+1)(\Omega^2+4),\quad
 \Omega=a\partial_u-u\partial_a .
$$
Then, with $Q_n$ the harmonic homogeneous Taylor terms of $Q$ at zero,
$$
         Q^\kappa(\xi)=\sum_n S_n(\kappa/R)Q_n(\xi)
                 \qquad(0<R<20).                                 \tag{D8}
$$
Here are details of this transfer. In the variables $Z,\xi/R^2$ the smaller radius on the stated range is the radius of $Z$. In the expansion of $\cos(\kappa |Z-Y|)/|Z-Y|$ in unit-sphere harmonics of degree $n$, the Newton term is multiplied by
$$
       T_n(\kappa|Z|)S_n(\kappa|Y|),\qquad
       T_n(y)=\sum_{j\ge0}\frac{(-y^2/4)^j}{j!(n+3/2)_j},
$$
where the subscript denotes the rising factorial. Indeed projection in the two angles couples only equal degrees by the spherical harmonic addition formula. The radial equation in the smaller radius has only its regular branch, with the stated factor by coefficient recursion. Its leading coefficient as a function of the larger radius satisfies the other radial equation. Expansion of the cosine in powers of distance shows only powers $-1-n+2j$ there, by taking the homogeneous degree $n$ in the smaller vector. Its leading singular term is the Newton one. The regular branch beginning at $n$ has the opposite parity of powers and cannot enter. The singular series is (H3) by the radial equation. All projections and differentiations here can be done at a strict ratio below $1/4$, by convergent Taylor expansion in the smaller vector or the geometric decay of the Newton angular coefficients with bounded radial multipliers for fixed radii. Differentiation at $Z=e_i/\rho_i$ in $x$ is tangential. For the Newton kernel the result after division by $R$ is $K_i^0$, so its Taylor components in $\xi$ acquire exactly these two factors. The beta integral for $(n+3/2)_j^{-1}$ and $K^0_{\rho,e}(v\xi)=vK^0_{\rho/v,e}(\xi)$ give the $v^{3/2}$ in (D7), proving (D8).

Under $D$, the identity (D8) holds termwise by angular invariance of radial multipliers. Write $U=DQ$, $U_n=DQ_n$ and $U^\kappa=DQ^\kappa$. On each ray in $a<0$ we can continue (D8) for $U^\kappa$ to all $R>0$ in the following form:
$$
 U^\kappa=U+
 \sum_{j\ge1}\frac{(\kappa^2/2)^j R^{-2j}}{j!}
 \left[
 \sum_{n<j}\frac{U_n}{\prod_{h=0}^{j-1}(2n-1-2h)}
 +\frac{2^{-j}}{(j-1)!}\int_0^1
        v^{-j-1/2}(1-v)^{j-1}
          (U(v\xi)-\sum_{n<j}U_n(v\xi))\,dv\right].               \tag{D9}
$$
This is (H15) on the small ball. On any compact radial subinterval take a complex neighborhood small enough for the full dilation segment to avoid all the rays of (D7). The Taylor remainder in the integral is bounded by $C^{j+1}v^j$ there, using convergent Taylor expansion near zero, and elsewhere a geometric bound on the subtracted terms and boundedness of $U$. This gives locally normal convergence, justifying continuation. Evaluation at $u<0$ follows also by exchange. No convergence of the homogeneous expansion at a radius beyond a pole is required.


# A harmonic Green test whose prescribed poles cost only the admissible logarithm

In this chapter $\xi=(a,u,s)=(t,x,s)$ in the two orthonormal frames related by $a=(t-x)/\sqrt2,u=(t+x)/\sqrt2$. Use the wedge
$$
            \mathcal W=\{a,u>-L\},\qquad L=20,
$$
and any target $X=(t_X,x_X,s_X)$ with $|X|\le5$. Reflection $M$ changes the sign of $x$. Keep $D=\Omega(\Omega^2+1)(\Omega^2+4)$ with $\Omega=t\partial_x-x\partial_t$ as in (D7)–(D9). Write
$$
               \Phi_l(r)=r^2/\log^l(e+r).
$$
Fix $0<\mu<l-1$ and $A>0$. We first construct a real even function $W_X$ whose distributional Laplacian in $\mathcal W$ is
$$
                 -2\pi(\delta_X+\delta_{MX}).                     \tag{P20}
$$
Uniformly in the target, the function and all fixed derivatives decay on the closed wedge at least as $C e^{-c\Phi_{1+\mu}(|\xi|)}$ at large radii. In addition, the integral of $|W_X|+|\nabla W_X|$ on both faces against $\exp(C_1\Phi_l(|\xi|))$ is bounded uniformly for every fixed $C_1$. Below we give its additional estimates along complex directions. All constants may depend on the fixed exponents.

## 1. Regular part and the location of the poles

Take a large constant $C_0>1$ to be fixed and use principal logarithms and powers. Define
$$
       H(Z)=Z/[\operatorname{Log}(C_0+Z)]^\mu,\qquad
       c_*=\left(\int_0^\infty e^{-A H(v^2)}\,dv\right)^{-1}>0,
       \qquad
       R_0(Z)=-c_*\int_0^1 e^{-A H(y^2 Z)}\,dy .
$$
This regular part is holomorphic wherever the scaled segments encounter no cut for $H$. In particular it is regular near zero. Put
$$
         Z_X(t,s)=(t-t_X)^2+(s-s_X)^2+x_X^2.
$$
The proposed function is
$$
 W_X(\xi)=\tfrac12\left(\frac1{|\xi-X|}+\frac1{|\xi-MX|}\right)
       +\partial_x\left[x\,\mathrm{avg}_{\omega\in S^2}
             R_0(Z_X(t+i x\omega_1,s+i x\omega_2))\right] .        \tag{P21}
$$
The average here is understood by the contour below. Near $x=0$ the ordinary average suffices. For a holomorphic input $G(t,s)$ the corresponding expression
$\partial_x[x\operatorname{avg}G(t+i x\omega_1,s+i x\omega_2)]$ is harmonic at small $x$, with trace $G$ and zero $x$ derivative. In fact its series is
$$
      \sum_{j\ge0}\frac{(-1)^j x^{2j}}{(2j)!}
                  (\partial_t^2+\partial_s^2)^jG(t,s),
$$
by integration of powers of a linear form against the normalized sphere measure, whose one-coordinate marginal is uniform on $[-1,1]$. The odd powers vanish. The computation applies locally by convergence of the Taylor series and also proves evenness.

For $x\ge0$, parametrize $(\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)$ with $0\le h\le1$; its radial measure is $h\,dh/\sqrt{1-h^2}$ times normalized angular measure. Use the complex contour $\varphi+i\chi(\varphi)$ with $\sinh\chi(\varphi)=\sin\varphi$ and the differential factor $1+i\chi'(\varphi)$. For $x<0$ use evenness. With $b=xh$, the two arguments $t',s'$ on the contour satisfy
$$
 \Re t'=t+b\sin^2\varphi,\qquad
 (\Re t')^2-(\Im t')^2-2(\Im s')^2
                         =t^2-b^2+2b(t-b)\sin^2\varphi .          \tag{P22}
$$
For the limiting wedge $t\ge|x|$ this implies $\Re(t'^2+s'^2)\ge |s'|^2$. Moreover $|t'^2+s'^2|\asymp(t+|s|)^2$ there: on the compact set $t+|s|=1$ a zero forces $s'=t'=0$, hence $t=0$ and $b=0$, a contradiction.

In the actual closed wedge $t\ge |x|-\sqrt2 L$, for large $r=|\xi|$ we therefore have
$$
            |Z_X(t',s')|\asymp r^2,\qquad
                       \Re Z_X(t',s')\ge-C r .                    \tag{P23}
$$
For example shift $t$ by $\sqrt2 L$ before applying the preceding comparison. The shifts and target change the quadratic by $O(r+1)$. These bounds apply also with small fixed complex perturbations of $t,x,s$ near their real values. On the remaining compact set all these arguments have bounded size. Take $C_0$ sufficiently large for this compact part. For large $r$ the rays of (P23) have arguments at most $\pi/2+O(1/r)$ in absolute value, and the entire segments from zero to them avoid both cuts in $H$ (increase $C_0$ if needed). Thus the deformed expression is analytic locally across the whole closed wedge. For small positive $x$ one may deform from the original angular circle by contour integration, since on each compact set of $t,s$ the arguments stay near the real nonnegative axis as $x$ goes to zero. Periodicity cancels the vertical ends. Harmonicity, reality and the even extension of the regular part now hold throughout the wedge by real analytic continuation. Consequently (P20) holds, including for coincident poles. No singular integral over a complex pole needs a boundary prescription.

## 2. The cancellation at infinity

On positive real $Z$ the full trace is
$$
       G_*(Z)=\frac1{\sqrt Z}+R_0(Z)
          =\frac{c_*}{2\sqrt Z}
             \int_0^\infty e^{-A H(Z+y)}(Z+y)^{-1/2}\,dy .       \tag{P24}
$$
This formula with a **horizontal** integral continues to the large arguments of (P23) by the identity theorem, using the open slit plane. In fact in this region
$$
    \Re H(Z)\ge \frac{c|Z|}{\log^{1+\mu}|Z|},\qquad
    \Re H'(Z+y)\ge\frac{c}{\log^\mu(e+|Z|+y)}\quad(y\ge0).
$$
For the first bound use the argument of $Z$ diminished in absolute value by $\mu|\arg\operatorname{Log}(C_0+Z)|$ near either imaginary ray. If $|\arg Z|\ge\pi/4$ this diminution is at least $c_\mu/\log |Z|$, exceeding the $O(|Z|^{-1/2})$ possible excess. On the remaining angles the cosine is bounded below. For the second bound differentiate $H$; the multiplier after removing the inverse logarithmic power is $1-\mu (Z+y)/[(C_0+Z+y)\operatorname{Log}(C_0+Z+y)]$, tending uniformly to one. Also $|Z+y|\asymp |Z|+y$. Equation (P24) thus gives
$$
              |G_*(Z)|\le C(1+|Z|)^C\exp[-A\Re H(Z)].            \tag{P25}
$$
Indeed the portion $0\le y\le |Z|$ costs at most a polynomial, and on $y\ge |Z|$ the additional decay in the exponent is at least $cy/\log^\mu(e+y)$.

For $|t|+|s|$ large in the shifted wedge, one may evaluate the **whole** expression (P21) using the same deformed average with $G_*(Z_X(t',s'))$ alone. At $x=0$ this gives the Newton trace plus its regular correction. The average of the first term $Z_X^{-1/2}$ gives the Newton pair for small $x$ by its Cauchy series, and the identity continues along the entire segment from $0$ to $x$ because (P23) holds there with large radius, and the poles are avoided. The large-radius estimate now follows from (P23)–(P25) by Cauchy on the fixed small complex neighborhoods, with polynomial losses absorbed into the indicated decay. On bounded portions of the faces the poles have distance at least $L-5$, so uniform bounds there follow directly from (P21). This proves the weighted face bound because $\mu+1<l$.

## 3. Input on each oblique ray

Take $c_m=\cos\lambda_m,\ d_m=\sin\lambda_m$ for $\lambda_m=\pi/[12(m+1)]$, $e_m=(c_m,0,d_m)$ and $\psi_m=\arcsin(c_m/\sqrt2)$. Then $\cos(2\psi_m)=d_m^2>0$. For any fixed translation $T_m>0$, along the complex parameter $\sigma$ with $|\arg\sigma|\le\psi_m$ and $|\sigma|$ sufficiently large,
$$
 \begin{split}
    F_X(\sigma-T_m,e_m)
       &=(\partial_x D W_X)((\sigma-T_m)e_m),\\
    |(\sigma\partial_\sigma)^j F_X(\sigma-T_m,e_m)|
       &\le C_{m,j,A'}\exp[-A'\Re H(\sigma^2)]\qquad(0<A'<A).
                                                                  \tag{P26}
 \end{split}
$$
This is a holomorphic continuation from positive real parameters. Indeed (P24) supplies the trace there with $Z_X=\sigma^2+O_m(|\sigma|+1)$, with the same error on fixed complex neighborhoods of the two tangential arguments. All derivatives in $x$ at zero are obtained by harmonic recursion, the odd ones vanishing. Thus every displayed derivative uses just finitely many tangential derivatives and polynomial factors. For large $\sigma$ we have $\Re H(\sigma^2)\ge c_m'\Phi_\mu(|\sigma|)$ and $|H(Z_X)-H(\sigma^2)|\le C_m(|\sigma|+1)$ by the formula for $H'$. This absorbs all these losses by (P25) and Cauchy. The constants are uniform over the target ball. The angular strictness used here is particular to each oblique direction. A uniform strictly positive lower bound for $d_m$ is not assumed.


**direct-joint**

# Positive limiting angular weight without moving the starts after choosing the nodes

We replace the shifted-tail correction by a simultaneous one. This matters because the freedom to discard infinitely many initial finite segments, one on each direction, can remove the entire nonzero limit of the critical weights. The proof retains the weight of the material at exponent $\lambda>1$ in (H30). It uses the differentiated tests of (D20), not the undifferentiated face data of a planar-wall calibration.

## 1. The exact schedule and its weight

Fix $0<\mu<\lambda-1$. Keep the constants and frame of (P20), in particular $L=20$, and put
$$
  c_m=\cos\lambda_m,\quad \gamma_m=\sin\lambda_m,\quad
  a_m=c_m/\gamma_m,\quad
  \alpha_m=\pi/\arccos(\gamma_m^2).
$$
Here $a_m$ is a scalar, not the physical normal coordinate. Choose a large integer $M_0$ and set
$$
   n\in\mathbb N,\quad n\ge e^{M_0^2},\qquad
   m\in I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
$$
At $i=(n,m)$ choose the nearest positive index $j_i$ in progression $m$ to
$$
                   \tfrac12(\sqrt n/(\kappa\gamma_m)-D)^3
$$
using the smaller in a tie, with $\kappa=\delta r$ and $D$ the scalar positive shift of the schedule. For $v=0,1$ use
$$
       \rho_{iv}=\kappa[D+(2j_i+v)^{1/3}],\qquad
       w_{iv}=\gamma_m^2\rho_{iv}^2 .
$$
All statements hold for $0<\kappa\le1$ sufficiently small with $\kappa D\le1$, and for sufficiently large $M_0$, uniformly if $M_0$ is increased. Directly,
$$
        |w_{iv}-n|\le C\kappa^3 2^m\gamma_m^3/\sqrt n
                         \le C\kappa^3 n^{-1/4},\qquad
        \rho_{i1}-\rho_{i0}\asymp\kappa^3/\rho_{i0}^2.             \tag{Z1}
$$
Indeed rounding changes the index by at most $2^m$, and $2^m\le n^{1/4}$ for all large $n$ here. The mean-value theorem gives the estimates. In particular the indices do not repeat because the progressions are disjoint and the $w$ intervals in the same direction are disjoint. They can all start past any prescribed finite prefix. All nodes are in the central cone region for the calculation (D27) by enlarging $M_0$.

Writing $n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil$ and summing over $n\ge n_m$ on a fixed direction, we have
$$
 \begin{split}
  W_m&=\sum_{n\ge n_m} j_{(n,m)}^{-\alpha_m/3},\\
  0&<\inf_m W_m\le\sup_m W_m<\infty,\qquad
           \lim_{m\to\infty} W_m=2^{-1/3}\pi\kappa^2,\\
  \#\{n\ge n_m:j_{(n,m)}\le H\}
       &\sim 2^{2/3}(\kappa\gamma_m)^2 H^{2/3}
                                   \qquad(H\to\infty,\ m\ \mathrm{fixed}).
 \end{split}                                                        \tag{Z2}
$$
In fact $j_{(n,m)}\sim n^{3/2}/(2(\kappa\gamma_m)^3)$ uniformly as $n\to\infty$. For every $m$, $\alpha_m>2$. As $m\to\infty$, $p_m=\alpha_m/2-1\sim 2\gamma_m^2/\pi$ and $p_m\log n_m\to0$. The integral test gives $\sum_{n\ge n_m} n^{-1-p_m}\sim1/p_m$, yielding (Z2). In particular the sum of squared physical sampling distances diverges in each direction, but this is below the necessary Blaschke exponent.

## 2. A weighted interpolator of the differentiated trace

Take $B>\sqrt2 L+10$ fixed. For an analytic function $G(t,s)$ define
$$
           W_G=-\partial_x[x\,\mathrm{avg}_{S^2}
                               G(t+i x\omega_1,s+i x\omega_2)] .
$$
Here we will use the ordinary contour on the entire shifted wedge. The expansion at $x=0$ from (P21), with the opposite sign, proves evenness and harmonicity where this integral is analytic by continuation. Put
$$
       \mathcal B G=(\partial_x D W_G)(t,0,s).
$$
Then
$$
       \mathcal B=t^5(\partial_t^2+\partial_s^2)^3
                      +\sum_{j=1}^5 t^{j-1} B_j(\partial_t,\partial_s),
                                                                    \tag{Z3}
$$
with homogeneous constant coefficient $B_j$ of degree $j$ or zero. In $\partial_xD$ the coefficients of derivatives of order $j$ are homogeneous of degree $j-1$ in $(t,x)$. At $x=0$ the order-six term is just $t^5\partial_x^6$, which gives the stated sign after the harmonic recursion. Odd normal derivatives vanish.

Use
$$
   T=t+B,\quad Z=T^2,\quad w=s^2,\quad
   E(t,s)=\exp[-A Z-b w-H(Z)],\qquad H(Z)=Z/\operatorname{Log}^{\mu}(C_0+Z)
$$
as in (P24) with large $C_0$. Fix $b>0$, and $A$ sufficiently large depending on $b$ and the integer $p=16$ used below. We use the interpolation variables
$$
  z_{nm}=(a_m\sqrt n+B)^2,\qquad
  P_{nm}(Z)=\prod_{l\in I_n,\ l\ne m}
        \frac{Z-z_{nl}}{Z+z_{nl}}
        \frac{z_{nm}+z_{nl}}{z_{nm}-z_{nl}} .
$$
They have $P_{nm}(z_{nl})=\delta_{ml}$ and, for $\Re Z\ge-1$,
$$
                    \sum_{m\in I_n}|P_{nm}(Z)|
                           \le C_\epsilon n^\epsilon              \tag{Z4}
$$
for any fixed $\epsilon>0$. Indeed $a_m\asymp m+1$ with derivative comparable to one as a real function of $m\ge0$. The real node ratios satisfy
$|z_{nm}-z_{nl}|/(z_{nm}+z_{nl})\ge c|m-l|/(m+l+2)$.
With $K=\lfloor(\log n)^{4/5}\rfloor$, the constant product is bounded by $(C K)^K/(m!(K-m)!)\le e^{C'K}$. The other factors cost at most $1+2/(z_{nl}-1)$ each, with bounded product by $z_{nl}\gtrsim n(l+1)^2$. This proves (Z4).

Choose $p=16$. Define the entire functions
$$
  \chi(z)=\left(\frac{\sin\pi z}{\pi z}\right)^p,\qquad
  b_0(z)=\chi(z)T_7(1/\chi)(z),\qquad b_1(z)=z\, b_0(z)
$$
where the Taylor polynomial is at zero. Through order seven their jets at zero are those of $1,z$ respectively, and at every other integer they vanish to at least order $p$. For data $(\mu_i,\nu_i)$ use the real Banach norm $N_*=\sup_{i=(n,m)} n(|\mu_i|+|\nu_i|)$. Set
$$
  H_*(Z,w)=\sum_{n\ge e^{M_0^2}}\sum_{m\in I_n}
       P_{nm}(Z)[\mu_{nm} b_0(w-n)+\nu_{nm} b_1(w-n)],
         \qquad G(t,s)=E(t,s) H_*((t+B)^2,s^2).
$$
For $\epsilon=1/8$ and $\Re Z\ge-1$,
$$
 |H_*(Z,w)|\le C N_* e^{p\pi|\Im w|}
       \sum_n\frac{n^{-1+\epsilon}}{(1+|w-n|)^8}
            \le C' N_* e^{p\pi|\Im w|}.                         \tag{Z5}
$$
These follow from (Z4) and the degree at most eight in the entire factors. The series converges locally normally. On $|w-n|\le 2$ the sum is bounded by $C n^{-1+\epsilon}$ by splitting at $n/2$.

In the real shifted wedge use $t+i x\omega_1$, $s+i x\omega_2$. Then $\Re Z=T^2-x^2\omega_1^2\ge x^2\omega_2^2$ and
$$
      -A\Re Z-b\Re w+p\pi|\Im w|
       \ \le -(A-b-2p^2\pi^2/b)\Re Z-b s^2/2 .
$$
Take $A>b+2p^2\pi^2/b+1$. The additional $-\Re H(Z)$ supplies a negative multiple of $\Phi_{1+\mu}(T)$ by the argument bound of (P25), since $|Z|\asymp T^2$ at these points and $\Re Z\ge0$. The same estimates with bounded additive losses hold on complex disks of radius $c/(1+|\xi|)$ in the three coordinates for sufficiently small $c$, because $Z,w$ change by bounded small amounts. Fixed-order derivatives cost only fixed powers. The analytic even harmonic function $W_G$ and each of its fixed derivatives on the wedge thus have bound
$$
               C N_*\exp[-c\Phi_{1+\mu}(|\xi|)].                 \tag{Z6}
$$
This gives the weighted face bound required for (D23). The construction is linear over the reals.

## 3. The six derivatives and the true pair difference quotients

Use $E_0=\mathcal B E$, $R_i=\sqrt n/\gamma_m$. On the complex disk $|w-n|\le1$ of each node write
$$
       s=\sqrt w,\quad t=a_m\sqrt w,\quad
           Z=(t+B)^2,\quad \rho=\sqrt w/\gamma_m
$$
with the positive-real square root on the center. Uniformly there for large $M_0$,
$$
  E_0/E=t^5\big[4A^2(t+B)^2+4b^2 s^2\big]^3(1+o(1)),
                 \qquad |E_0/E|\asymp R_i^{11}.                 \tag{Z7}
$$
Indeed the logarithmic derivative of $E$ in $t$ is $-2(t+B)(A+H'(Z))$ with $H'(Z)=O(\log^{-\mu}|Z|)$, and the $s$ derivative is $-2bs$ in logarithmic form. All derivatives of $\log E$ of orders two through six are bounded there by direct differentiation or Cauchy for $H$ on disks of radius comparable to $|Z|$. In (Z3) only the terms with six first logarithmic derivatives can have size $R_i^{11}$ after division by $E$. The two squared quantities in (Z7) have arguments $O(1/n)$ so do not cancel. The same proof is uniform in the larger disk $|w-n|\le c_1 n$ for fixed small $c_1$, with arguments $O(c_1)$ instead, and at every point $(t/v,s/v)$, $0<v\le1$, with scale $R_i/v$.

By the product rule write
$$
 \frac{\mathcal B G}{E_0}=
     H_*+\sum_{1\le a+b'\le6} C_{ab'}(t,s)\,
                              \partial_Z^a\partial_w^{b'} H_* . \tag{Z8}
$$
The coefficients are bounded uniformly on the larger disks just specified, so their derivatives with respect to the ray variable $w$ at $w=n$ cost $O(1/n)$. Indeed each of the $j$ derivatives in a term of (Z3) costs at most $C R_i$ after factoring $E$, counting a derivative landing on $Z$ or $w$ at its chain rule cost. The prefactor $t^{j-1}$ gives at most $C R_i^{11}$, and (Z7) applies. The same uniform coefficient bound holds on the dilated disks with $R_i/v$.

At $w=n$ the value and first derivative with respect to **the ray parameter** of (Z8) are
$$
             \mu_i+C_{01}(a_m\sqrt n,\sqrt n)\nu_i,\qquad \nu_i
                                                                        \tag{Z9}
$$
up to errors $\le C n^{-2+\epsilon} N_*$ in each component. Here is the detailed derivative check. On the disk $|w-n|\le1$, Cauchy in $Z$ on a disk of radius $cR_i^2$ gives bounds $C_a R_i^{-2a}n^{-1+\epsilon}N_*$ for the needed derivatives of $H_*$ including any fixed number of $w$ derivatives, by (Z5). Terms with $a\ge1$ therefore have the required error size, also after one total differentiation because $|dZ/dw|\le C R_i^2/n$. For terms with $a=0$ the same derivative of $Z$ gives an $O(n^{-2+\epsilon}N_*)$ error, and the coefficient derivative costs $O(1/n)$. The pure $w$ derivatives of orders through seven at fixed $Z=z_{nm}$ give exactly the jet of $\mu_i+\nu_i(w-n)$ by the chosen cardinal functions and (Z4). This proves (Z9). On $|w-n|\le1/2$ the second total derivative of (Z8) is bounded by $C n^{-1+\epsilon}N_*$ by Cauchy. Thus at $w_{i0}$ and in the forward difference divided by $w_{i1}-w_{i0}$ the error in (Z9) is at most
$$
       C N_* n^{-1+\epsilon}(n^{-1}+\kappa^3 n^{-1/4}).
$$
The block triangular maps in (Z9) and their inverses have uniformly bounded norm. This step retains the cost of the six derivatives even though the pair spacings tend to zero.

Use now the actual measurement
$$
 \mathcal V_G(\rho,e_m)=
    \mathcal B G(t,s)+\int_0^1 L_\rho(v)v^{-3}
                               \mathcal B G(t/v,s/v)\,dv .
$$
We divide both terms by $E_0(t,s)$ before taking the ray differences. The preceding estimate was for the first term. For $|w-n|\le1/2$, (Z5)–(Z8) and Cauchy on fixed small $Z,w$ disks at the dilated arguments give
$$
     \left|\frac{\mathcal B G(t/v,s/v)}{E_0(t,s)}\right|
       \le C N_* v^{-11}
               \exp[-cR_i^2(v^{-2}-1)+p\pi|\Im w|/v^2].
$$
To verify the sign of the radial decay, the real parts of $(t/v+B)^2-(t+B)^2$ and of $w/v^2-w$ are at least $c|t|^2(v^{-2}-1)$ and $c n(v^{-2}-1)$ respectively. The difference in $H$ is bounded in modulus by $C(\log R_i)^{-\mu}R_i^2(v^{-2}-1)$ by the derivative estimate along the segment in $Z$. This verifies the asserted bound. The term in $|\Im w|$ is absorbed by halving the decay constant and inserting a fixed factor. As $|L_\rho(v)|\le C\kappa^2 R_i^{-2}v^{3/2}$, the normalized integral is holomorphic on this disk and has bound $C\kappa^2 R_i^{-4}N_*$ there. Indeed integrating any fixed power of $v^{-1}$ against $\exp[-c R_i^2(v^{-2}-1)]$ costs at most $C R_i^{-2}$ by the substitution $1/v^2-1$. Cauchy gives the same bound for the first derivative on the smaller disk of radius $1/4$.

It follows that the operator sending the data to the negative-endpoint value and the pair difference quotient of $\mathcal V_G/E_0$ is boundedly invertible on the sequence space with norm $N_*$. Its distance to (Z9) is at most
$$
          C\sup_{n\ge e^{M_0^2}}
           ( n^{-1+\epsilon}+\kappa^3 n^{-1/4+\epsilon}
                                         +\kappa^2 n^{-1}).
$$
Choose $M_0$ large, with $0<\kappa\le1$. Compose with the uniformly bounded triangular inverse and use the norm-convergent Neumann series. The inverse norm is bounded independently of all larger starts and smaller $\kappa$. This is an operator on the full infinite list. Real data give real functions.

## 4. The prescribed poles and the true material

In (P21) replace $A H(Z)$ everywhere in the regularization, including the normalizing constant, by
$$
                         A_* Z+ H(Z),
$$
where $A_*$ is fixed and larger than $10(A+b+1)$. Call the resulting pole test $\widetilde W_X$. The argument of (P20)–(P25) is unchanged: on the deformed contour $\Re Z_X\ge-C|\xi|$ and the extra possible growth is absorbed by $\Phi_{1+\mu}$. The real part of the derivative of the new exponent on the horizontal tail has the additional positive constant $A_*$. Thus the decay, weighted face bound and singular normalization hold. In the complex disks $|w-n|\le1/2$ used above we have
$$
                  Z_X(t/v,s/v)=\rho^2/v^2+O(R_i/v+1)
$$
uniformly, and $\Re(\rho^2)\ge (1-1/n)R_i^2$. The trace in (P24) and harmonic recursion give
$$
 \left|
  (\partial_xD\widetilde W_X)((\rho/v)e_m)
 \right|\le C\exp[-A_* R_i^2/(2v^2)].
$$
For the fixed derivatives use Cauchy on unit tangential disks at the indicated arguments and absorb the polynomial factors. Hence dividing the Volterra-corrected reading by $E_0(t,s)$ gives a function bounded by $C e^{-c R_i^2}$ on the disk by (Z7) and the choice of $A_*$. The same holds for its first derivative on a smaller disk. The negative of its values and normalized forward differences therefore have bounded $N_*$ norm uniformly in the target and all the fixed small parameters. Invert the preceding operator on these data. Then
$$
               W=\widetilde W_X+W_G
$$
has (P20), the uniform weighted face bound for (D23), and exactly zero corrected readings on every scheduled point in (Z1), since the two tests have the same normalization at each point. The omitted $\rho^3$ factor multiplies a vanishing sum. No direction-dependent deletions have occurred.

Therefore (D20)–(D27) apply directly to this list, with the same uniformity in $\kappa$. In the physical parameter choices of cost9-close §7, fix the modified constants in (D26) in advance, then $c$, the finite family, $M$, $r$ and $\delta$, as for the general tails. Take $M_0$ large enough throughout and the list beyond the finite prefix, using the fixed $\kappa=\delta r$. Every selected point lies over the changed wall in the central half-box by the cone margin. The resulting single physical body has the near-critical wall estimate, the entire analytic exposed open side, all real mirror rows, the finite complex prefix on both endpoints, the isolated doublet and the two independent strict checks, and also **both real endpoint zeros** of every pair in (Z1), with the limit in (Z2). This is not a proof of the desired divergent weights. The nonzero arc precludes such divergence in every fixed direction.


# A uniform bound for every finite combination on the retained tails

Use the polynomial and node kernels in (D7)–(D9) with $l=\lambda>1$, and the modified tests in §4 of direct-joint satisfying (P20) with their prescribed corrections. The measured region and projection are (H1)–(H2) with $\gamma=1$. All constants may depend on $l$ and auxiliary fixed weights. They do not depend on the finite combination, its number of directions or nodes, the target $|X|\le5$, or sufficiently small $\kappa>0$. We will choose starts depending on $\kappa$ and on the lists, **before** taking any combination or applying the physical return map. The frequency smallness bound must be independent of the starts.

Write $U=DQ$ for the auxiliary symmetric harmonic function and $U^\kappa=DQ^\kappa$ (neither denotes the physical total here). Put
$$
       d=\|w_l JQ^\kappa\|_2,\qquad
       S=\sup_{|\xi|\le5}|U(\xi)|.
$$
We prove directly
$$
                            S\le C d .                            \tag{D20}
$$

## 1. From measured data to the two shifted faces

The homogeneous terms at zero satisfy
$$
                   |U_n(\xi)|\le C S (R/3)^n.                     \tag{D21}
$$
Indeed $U$ is harmonic on the ball up to radius five since all poles have radius at least $100$. Orthogonality on its boundary gives a bound by $\sqrt{2n+1} S(R/5)^n$ by the spherical harmonic addition formula.

In a neighborhood of the face $a=-L$, $L=20$, choose a point $\xi$ with $|a+L|\le1$, $R=|\xi|$. On the radial segment $X=y\xi/R$, $2\le y\le R$, the measured norm gives
$$
           |U^\kappa(X)|\le C d e^{C\Phi_l(R)}.                    \tag{D22}
$$
To see this, $X_a\le-19y/R$. A ball of radius $1/(4R)$ about it stays in the measured set, with transverse radius and $-\cos\phi$ both bounded below by $c/R$. Its inverse weight is at most $\exp(C\Phi_l(R)+C\sqrt R)$ by (H1). On the open measured region $U^\kappa=D(JQ^\kappa)$ in distributions, since $D$ differentiates only in azimuth and kills exactly the five discarded modes there. To convert this distribution bound to a value, take the Kelvin transform $|Y|^{-1}Q^\kappa(Y/|Y|^2)$, which solves the constant coefficient Helmholtz equation away from the poles and zero by (D7), (H3) and radial recursion. Rotation derivatives commute with the transform. In the transformed neighborhood, test its $D$ derivative with a smooth radial averaging kernel of mass one supported in a ball of radius $c'/R^3$ about the transformed center. This average is the value times the average of $\sin(\kappa r)/(\kappa r)$ by the spherical mean equation, hence its factor is bounded away from zero for $0<\kappa\le1$ and small $c'$. Move $D$ onto the test kernel and undo inversion. Only fixed powers of $R$ are lost by derivatives, Jacobians and multipliers: the two radii of the centers are in $[2,R]$ and $[1/R,1/2]$. The discarded angular modes pair to zero. Cauchy–Schwarz with the measured norm gives (D22), absorbing the polynomial and $e^{C\sqrt R}$ costs. This argument needs no bound on the individual coefficients in the finite combination.

Set $S_1=\sup_{2\le y\le R}|U(y\xi/R)|$. Apply (D9) at the point $X$ with radial variable $y$. For $n<j$ the finite sum multiplied by $y^{-2j}$ is at most $C S$ by (D21). In the integral, when $vy\le2$, the Taylor remainder is bounded by $C S(vy)^j$ by summing (D21). When $vy\ge2$, the bound is $S_1+C S(vy)^j$, using the full value and the subtracted polynomial. Multiplication by $y^{-2j}$ gives at most $C(S+S_1)v^j$ on both parts. The remaining $v^{-1/2}$ is integrable. Thus (D22) and absolute summation give
$$
       S_1\le C d e^{C\Phi_l(R)} + C\kappa^2(S+S_1).
$$
Choose a fixed upper bound for $\kappa$ sufficiently small to absorb the last $S_1$ term. We have the estimate for $U$ in this strip, and by harmonic interior estimates also for its gradient on the middle face. Exchange gives the other face. In particular
$$
  |U|+|\nabla U|\le C(d+\kappa^2 S)\exp(C_1\Phi_l(R))
                     \qquad(a=-L\text{ or }u=-L).                \tag{D23}
$$
The constants are fixed prior to choosing the tail thresholds.

## 2. The singular Green formula

Use the corrected test $W$ for the target $X$ in the ball, keeping the full list. It has the poles (P20), is even, and obeys
$$
  q_i(W)=\rho_i^3\left[(\partial_x D W)(\rho_i e_i)
       +\int_0^1 L_{\rho_i}(v)v^{-3}
                         (\partial_x D W)((\rho_i/v)e_i)\,dv\right]=0
$$
for every included point. Its weighted face integral of $|W|+|\nabla W|$ with exponent $C_1\Phi_l$ is bounded uniformly. We need rapid decay of individual tests at infinity only for each finite sum.

Apply Green's formula for $U=DQ$ and $W$ in $\mathcal W$. The polynomial contributes no source. For each static kernel, $\Delta K^0_{\rho,e}=4\pi\rho^3\partial_x\delta_{\rho e}$, and $D$ commutes with the Laplacian and is formally skew for Lebesgue integration. Thus the source paired with $W$ for $D K^0$ is $4\pi\rho^3(\partial_x D W)(\rho e)$. These formulas may be applied by distributional differentiation near the point and ordinary integration by parts elsewhere. The pole sets are disjoint, so near each pole the other function is smooth. There is no additional term at the wedge edge, where all functions are smooth, or at infinity by rapid decay against each fixed polynomial or static kernel. The same calculation applies separately to all dilated kernels in (D7) before averaging. On the faces the distance to $\rho_i e_i/v$ is at least $c(R+\rho_i/v)$ since both normal components of $e_i$ are bounded below and the face coordinate is negative. Values and fixed derivatives of $D K^0_{\rho_i/v,e_i}$ there grow at most polynomially in $R$ uniformly in $v$. Thus the boundary integrals converge absolutely against $L_{\rho_i}(v)=O(v^{3/2})$. The source integrals converge by decay on the rays, and the evaluations on the target ball are uniformly bounded before multiplication by the fixed coefficients. This justifies integration in $v$ without Green's formula across a line singularity.

All node terms therefore cancel. The contribution from (P20) is $-4\pi U(X)$ by symmetry. Taking absolute values in the face integrals gives
$$
                   4\pi |U(X)|\le C'(d+\kappa^2 S).
$$
By the uniform choice of starts and weighted face bound, $C'$ does not depend on $\kappa$ or on the finite combination. Reducing the fixed upper bound on $\kappa$ and taking the supremum proves (D20). In particular no estimate growing with the number of earlier rows has been iterated here.


# One bounded linear return for the sharp jet and the entire prescribed tails

## 1. The functional including all endpoints

Retain (H20) with the Hilbert space of sharp-high, $l=\lambda>1$, $Z=X/r$, $\kappa=\delta r$. Thus (H20) at $X=rZ$ is (D1), the potential integral with kernel $\cos(\kappa|Z-\xi/R^2|)/(R|Z-\xi/R^2|)$ and density $x_0 w_l^2$ for a Hilbert coordinate $x_0$. This chapter uses $x_0$ rather than the spatial variable $x$ for that coordinate. Its $Z_x$ derivative at $e_i/\rho_i$ is the pairing with $J K_i^\kappa$ from (D7).

Let $E$ be the analytic input of sharp-high §2 at frequency $\delta$. Suppose as there that its antisymmetric part under $M$ has no transverse modes of orders $0,\pm1,\pm2$. Denote that part by $E^-$, with normalization $(E-E\circ M)/2$. We replace the test space for (H23) by the linear span of **all** $JQ^\kappa$ of (D7) for the retained lists, each vector a finite sum. Define on the combinations
$$
  \mathscr L_E^*(Q)
       =-\sum_{n\ge3}\frac{r^n Q_n(\partial)E^-(0)}{(2n-1)!!}.      \tag{D24}
$$
For clarity, (D1) in this chapter refers only to the displayed potential after rescaling. There is no norm assumption on $E$ besides its fixed analytic radius and bound.

This is the desired functional. For the polynomial part it is (H23). For the single kernel $K_i^\kappa$ the value is
$$
              -\left.\partial_{Z_x} E(rZ)\right|_{Z=e_i/\rho_i}.
                                                                    \tag{D25}
$$
To verify it, decompose the analytic solution $E^-(rZ)$ into its regular spherical expansion $\sum_n A_n(Z)T_n(\kappa|Z|)$, with homogeneous harmonics $A_n$. The coefficients are the harmonic parts of its degree $n$ Taylor terms. This follows by angular projection and the regular radial ODE, or successive subtraction of harmonic leading terms continued by $T_n$ in (D8). For any homogeneous harmonic $P_n$, the contraction $P_n(\partial)$ at zero kills terms divisible by $|Z|^2$ in degree $n$ by trace-freeness. Thus $P_n(\partial)A_n=P_n(\partial_Z)E^-(rZ)|_{Z=0}$. The expansion converges with derivatives on fixed balls $|Z|\le1$ for sufficiently small $r$: for instance on a sphere of radius two the projection bounds are uniform, $T_n(2\kappa)$ is bounded away from zero by its series for small $\kappa$, and the ratio of radii suppresses all polynomial derivative factors.

The homogeneous term in $\xi$ of degree $n$ in the expansion of $|\widehat{\xi}-R Z|^{-1}$ is
$$
           C_n(\xi,Z)=R^n|Z|^n\mathrm P_n(\widehat\xi\cdot\widehat Z)
$$
with $\mathrm P_n$ the Legendre polynomial (by the generating series). Its contraction against $A_n$ is $(2n-1)!! A_n(Z)$: the highest term in $\mathrm P_n$ has coefficient $(2n-1)!!/n!$ and all other terms have traces. The derivative $\partial_{Z_x} C_n$ at the node is precisely the homogeneous term of $K_i^0$, since the undifferentiated Newton kernel after division by $R$ is the displayed generating function. As proved in (D8), the harmonic representative $Q_i$ multiplies this term by $T_n(\kappa/\rho_i)$. The derivative is tangent and gives no derivative on $T_n$. This proves (D25), since the symmetric analytic part has zero mirror derivative.

## 2. Uniform cost and the retained physical constraints

Let $\widehat Q_n$ denote the full-circle part with modes $|m|\ge3$. Only this part contributes to (D24), by angular orthogonality of the coefficient contraction. Inverting $D$ on the full circle costs an absolute constant in supremum norm by the summable Fourier coefficients $[im(1-m^2)(4-m^2)]^{-1}$ for $|m|\ge3$. Thus (D20)–(D21) bound $\widehat Q_n$ on the unit ball by $C d\,3^{-n}$. It is a harmonic polynomial, so its monomial coefficients are bounded by $C^{n+1}d$ using the ball Poisson formula on a fixed complex polydisk and Cauchy. For a fixed analytic bound $C_E$ on $E^-$ its derivatives have size $\le C^{n+1}n!C_E$, and $n!\le (2n-1)!!$. Writing $D_3$ for a bound on the cubic coefficients of $E^-$, we have for sufficiently small $r$
$$
      |\mathscr L_E^*(Q)|\le C d(r^3 D_3+r^4 C_E).                 \tag{D26}
$$
The constants depend on the analytic neighborhood and the fixed exponents. In particular they are independent of all the finite row counts, of the choice of sufficiently small $\kappa$, and of the prior schedules after the indicated starts. The series converges absolutely, and $d=0$ forces its value to be zero, so it gives a functional on the measured projected vectors.

Use the real Riesz representative on the closed span of these vectors. This **single** linear return $x_0'$ has the same bound (H24) with a new constant, and the norm continuity under uniform analytic bounds and coefficientwise convergence used in (H26)–(H27), by the geometric tail of (D24). Equations (H22), (D24) and (D25) give
$$
 \begin{split}
      &E+V_{x_0'}\text{ has a mirror-symmetric jet at zero},\\
      &\partial_x(E+V_{x_0'})(r e_i/\rho_i)=0
                                    \qquad\text{for all retained nodes}.
 \end{split}                                                       \tag{D27}
$$
The derivative in the second line is in the scaled physical coordinates $X$; multiplication by $r$ gives the $Z$ derivative. These are simultaneous identities, including all earlier rows, with no smallness deduced from a common Blaschke factor in the response and the gain. The norm bound is for auxiliary controls and the real graph and physical response will be returned by the nonlinear construction. It is not a uniform bound for arbitrary endpoint values in a normal-velocity norm.

**Whole closed seam and joint list.** The preceding auxiliary constructions provide lemmas and conventions. The following chapters replace the low step, geometry and closure as indicated. Use the direct-joint linear return (D26)–(D27) in the last high step. Filenames denote chapters and equation numbers are scoped by their chapters, in particular (D1) now denotes the geometry.

**cost10-zone**

# 全交缝实零压方案一　固定几何和三阶平滑逆

**范围。** 本组作者稿按 cost10-zone、cost10-light、cost10-low、cost10-pay 排列。沿用 receiver、illumination、sharp-axis、sharp-high、sharp-close、cost8-axis、cost8-root 及 cost9-start、cost9-ring 的已写论证，给出对 cost9 的一种替换。以下均在 \(k=1\)、\(p=e^{iz}\)、\(M(x,y,z)=(-x,y,z)\) 的模型坐标。用 \(\partial_\nu\) 表示指向流体的法导。

对每个 \(\lambda>1\) 及每组固定有限前缀，目标是同时在一个真实合法体实现以下性质。

* 正侧外露开面 \(x>0\) 实解析，横截缝是一条完整闭曲线 \(\Gamma\)，沿全缝正交。室、共同外域、非零体积差、有限板和全空间室双重谱沿用 receiver 的设置。
* **全缝** \(\partial_\nu\Re U=0\)。在 \(P\) 另有 \(\partial_\nu\Im U=0\)，\(\partial_u\partial_\nu\Re U>1/2\)。不指定 \(P\) 虚压力的斜率。
* 在 \(P\) 有所有实镜像行、(H30) 的单点权和正的二次弯曲，指定固定前缀的两端实际复法导读数为零。满足末章替换条件的额外实读数可以代入同一高阶逆。

这里只移除先前在交缝的指定实压力不匹配。没有取得全缝虚压力零，也未消除真实远板镜像读数。下文不给出等场反例。

## 1. 正交参考管

按 receiver 先备好有完整隔离双重谱及三处远端保谱变量的中央体 \(C\)。取单位法向 \(n(s)\) 指向镜面内的外侧，\(\Gamma(s)\) 是镜面内近圆的弧长参数，周期 \(\ell\)，经过 \(P\)。选择 \(\Gamma\) 在 \(P\) 附近有一条以 \(e_y\) 为切向的直线段，\(n(0)=e_z\)。沿整圈把参考壁选成
\[
 X(A,U,S)=\Gamma(S)+\big((U-A)e_x+(U+A)n(S)\big)/\sqrt2 ,
                     \qquad A=0.                                \tag{D1}
\]
此处 \(U\) 在坐标内表示横坐标，作为场时仍用 \(U\) 或 \(U^0\)。正 \(A\) 指向该壁的流体，\(A\) 为法距，\(M\) 交换 \(A,U\)。缩放变量为 \(A=\delta a,\ U=\delta u,\ S=\delta s\)。在直段中心就是 sharp-close 使用的正交坐标。取 \(\gamma(S)\) 使 \(n'=\gamma\Gamma'\)，则管的度量为
\[
          dA^2+dU^2+\left(1+\gamma(S)(U+A)/\sqrt2\right)^2dS^2 .
\]

先沿原圆在很小固定宽度内把壁换成同一切平面的直母线面，原差为二阶，乘截断的 \(C^1\) 代价趋零。再在 \(P\) 把圆的一短段展直，以固定光滑截断拼回，位置差 \(O(h^2)\)，切向差 \(O(h)\)，曲率有界，取所改管宽 \(O(h)\)。用相同尺度在两侧平滑接回，仍只有 \(O(h)\) 的 \(C^1\) 代价。管中直母线片只要求最后在更小的正宽度上准确成立。由两横截图拉回、室轮廓投影及三处远端导数的连续性，仍有合法性、单缝和双重谱的精确校准。再固定此几何，不在以后让这个初始直段长度趋零。接管口、保谱片与此管闭包分离。所有有限流体测点和规定的外弧均可取在管外，前缀固定后必要时缩小所用的管。

## 2. 中央体实 Dirichlet-to-Neumann 核

记 \(P_C\) 为中央体的复出射 Dirichlet 解算子，\(\Lambda_C=\partial_\nu\Re P_C\) 用于实值边界数据。把核的源端测度写成 \(dU\,dS'\)。在 \(\Gamma(S)\) 评价，近对角核为
\[
       \frac{1}{2\pi (U^2+(S-S')^2)^{3/2}}+E(S,U,S'),\qquad
   |\partial_S^j(\partial_S+\partial_{S'})^l E|
              \le C_{jl}D^{-2-j}, \quad
   D=(U^2+|S-S'|_\ell^2)^{1/2}.                                  \tag{D2}
\]
可用主项的整周期化，差吸收进 \(E\)。所有固定 \(j,l\) 成立，常数只依赖固定的中央体。只在至少三阶消失的输入上用离对角的普通积分。

给出细节。先看复 \(\partial_\nu P_C\) 本身，cost9-ring §1 的变分拉回、两分离半球的对偶估计同样给出核界 \(CD^{-3}\)。此处壁未必解析，所以对共同 \(S\) 移位只求每个固定阶的导数。对拉回式分别微分到该阶，他们在固定空间中有一致的 \(H^1\) 逆估计。更明确地，对支在距离 \(D\) 处半球上的 \(L^2\) 单位源，转置零迹解的能量为 \(O(D)\)，对移位参数求任一固定阶导数后仍为 \(O(D)\)，因为除固定源外，右端由有界的微分后系数作用于前面各次解产生。在另一端的缩放半球上，零迹椭圆估计逐阶用于这个三角系统，源是前阶光滑解和一致有界的缩放系数及其导数。于是对近似点源的解仍有分离端 \(L^2\) 界 \(C_lD^{-1/2}\)。再在该端用局部零迹估计，附加 \(j\) 次观测点切导数仅多损失 \(D^{-j}\)。这证明
\[
      |\partial_S^j(\partial_S+\partial_{S'})^l K_P|
                     \le C_{jl}D^{-3-j}.
\]
它也适用两点都在稍大壁管的情形，\(D\) 换成两点的距离。单个移位取同一固定管内的 \(S\) 加法，在更远处平滑截断，不需全域旋转。

为确定主项，取 \(\Phi(X)=e^{i|X|}/(4\pi |X|)\)，
\(D_0g=2\int\partial_{\nu_Y}\Phi(X-Y)g(Y)\,dS_Y\)。
其流体侧迹是 \(g+K_0g\)，\(K_0\) 为把同一普通核限制在壁上所得的弱奇异积分。这也可由切平面的 Poisson 近似单位得出：法向高度项给出总质量一，其余受 \(C/D\) 局部可积核控制，因壁与切面为二阶接触。于是 \(P_C g=D_0 g-P_C(K_0g)\)。第一项法导在离对角处的主项即 (D2)，因为
\[
 |X(0,0,S)-X(0,U,S')|^2=D^2+O(D^3),\quad
 \nu_X\cdot\nu_Y=1+O(D^2),\quad
 \nu_X\cdot(X-Y),\,\nu_Y\cdot(X-Y)=O(D^2).
\]
面元 \(1+O(D)\)，这些 Taylor 界对同时平移微分没有损失，对单变量每阶损失一幂。故直接微分得 (D2) 中的余阶。

最后 \(K_0(X,Y)\) 及两点同时移位的各阶导数为 \(O(D^{-1})\)，单变量微分每阶损失一幂。估计 \(\partial_\nu P_C K_0\) 的 \(Y\) 列，先在观测点 \(X\) 的 \(D/4\) 邻域截取 \(K_0(\cdot,Y)\)，有 \(H^1\) 提升界 \(C D^{-1/2}\)，缩放后的迹有各阶界 \(C_jD^{-1}\)。局部边界估计给法导 \(C D^{-2}\)，另求 \(j\) 阶观测导数得到 \(C_jD^{-2-j}\)。截断在当前估计时固定，只用于在该观测点取导。余部积分只在 \(|Z-X|\ge cD\) 上，绝对界由
\[
     C_j\int_{|Z-X|\ge cD}|Z-X|^{-3-j}|Z-Y|^{-1}dS_Z
                            \le C'_jD^{-2-j}
\]
给出，按与 \(X\) 的距离分环即可。对同时移位微分，在同一拉回坐标中作这些估计，截断固定，核及其共同移位导数保持相同阶数。若要解释奇异列的作用，可先把 \(Y\) 源平滑化再在两个分离部分取极限。取实部即得 (D2)。对三阶消失输入，截去观测点小盘的法导误差趋零，证明见 cost9-ring §1。

## 3. 长周期上的一致逆

取 sharp-axis 的偶截断 \(\psi\)，固定 \(m=20\)。用未归一的 \(H^m\) 范数，周期为 \(\ell/\delta\)。对
\[
 g_4(0,U,S)=\delta^2\psi(u)u^4 b(s),\qquad
 g_3(0,U,S)=-\delta^3\psi(u)u^3
\]
定义
\[
  S_\delta b(s)=\delta^{-1}(\Lambda_C g_4)(\Gamma(\delta s)).
\]
由 (D2)
\[
 \begin{split}
      \|S_\delta-S\|_{H^{m-3}\to H^m}&\le C\delta,\\
      \|\delta^{-1}(\Lambda_C g_3)(\Gamma(\delta\cdot))\|_{H^m}
                                      &\le C\delta^{3/2},          \tag{D3}
 \end{split}
\]
其中 \(S\) 是 (E26) 核在该周期的周期化卷积。确实，缩放余核的界为
\(C_{jl}\delta (u^2+|s-s'|_{\ell/\delta}^2)^{-(2+j)/2}\)，
含 \(j\) 次单点导和 \(l\) 次同时移位导。四次项先对输出求至多三次单点导，在其余导数上改用 \(s'=s-z\)，将其分到共同移位和输入 \(b\)。最坏奇性 \(C\delta |u|^4(u^2+z^2)^{-5/2}\) 仍可积，远处有 \(O(\delta/(1+|z|^2))\) 界。由周期卷积的 \(L^1\) 界得第一式。积分微分亦可先截近对角盘，截断导数在最坏阶只产生 \(O(\eta)\) 的环误差，其中 \(\eta\) 为缩放截断半径。三次项主核积分为零，所有输出导数只作用在共同平移上，余量点态 \(O(\delta^2)\)，长圈 \(L^2\) 损失 \(\delta^{-1/2}\) 给第二式。

(E26) 在所有频率的双边界给 \(S:H^{m-3}\to H^m\) 一致同构，因此 \(S_\delta\) 同样成立。圆周增长时一维 \(H^j\to C^{j-1}\) 嵌入常数一致，可在单位区间用局部嵌入。对每个固定 \(\delta\)，共同平移参数下的共轭算子在这些空间上光滑，证明就是上述共同移位导数估计。因而若右端光滑，解光滑：对平移后的方程用逆的光滑性，得到平移轨道在同一 Sobolev 空间光滑。对应的光滑收敛也成立。

## 4. 交棱局部室谱代价

在 (D1) 处，室的截面是 \(A>0,\ U<0\)。未变形的全室中，单位归一、特征值有界的本征函数 \(\varphi\) 在一处固定的较小棱管有统一 \(H^2\) 界。因为度量对角，散度型系数和体积权在两个变量中各偶延拓为 Lipschitz 函数，解延拓为双奇函数。按四个象限反射测试，零迹给出真实弱解。局部 \(H^2\) 估计（或差分商检验）只需固定系数的 Lipschitz 界和本征函数 \(H^1\) 界。没有要求延拓后的系数光滑。由 \(\partial_A\varphi\) 在 \(U=0\) 上为零、\(\partial_U\varphi\) 在 \(A=0\) 上为零，\(\partial_S\varphi\) 在两边都为零，一维积分不等式给
\[
            \|\varphi\|_{H^1(|A|,|U|\le c_0\delta)}\le C\delta. \tag{D4}
\]

若整圈正交根是 \(A=\delta H(u,s)\)，\(H(0,s)=H_u(0,s)=0\)，支在 \(|u|\le2\)，\(\|H\|_{C^1}\le C\delta\)，则室与镜面室可用同一个环境变形拉回，其微分差 \(O(\delta)\)，支撑在上述 \(O(\delta)\) 管。在 \(|A|,|U|\le3\delta\) 先用两个新定义函数 \(A-\delta H(U/\delta,S/\delta)\) 和 \(U-\delta H(A/\delta,S/\delta)\) 作为逆图，远处乘各法向截断，导数差仍为 \(O(\delta)\)。这是两片精确边界拉回。能量和质量形式的变化在归一化旧本征空间上的矩阵元为 \(O(\delta^3)\)，作为到形式对偶的算子作用于单个旧本征向量为 \(O(\delta^2)\)，均由 (D4) 得到。以下使用的旧二重簇允许被附近控制小幅分裂。

更精确地，先取旧的质量正交二元标架，再投影到新簇，作正的质量 Gram 逆平方根归一化。记新旧能量矩阵分别为 \(D_1,D_0\)，旧簇已满足 \(\|D_0-I\|=O(\delta^3)\)。用离簇固定距离的轮廓和有界形式逆，投影之差在旧标架上的 \(H^1\) 范数为 \(O(\delta^2)\)：将变分 resolvent 恒等式作用到旧簇，右端是一项形式变化在旧簇上的作用。质量形式变化也满足同样估计。新标架 \(W\) 与旧 \(V\) 的距离 \(O(\delta^2)\)。在计算矩阵时用能量减质量的形式 \(L\)，则
\[
     D_1-D_0=(L_1-L_0)(W,W)+2\,{\rm sym}\,L_0(V,W-V)+L_0(W-V,W-V).
\]
第一项 \(O(\delta^3)\)，中项含因子 \(D_0-I\)，末项 \(O(\delta^4)\)。

以后用单位方向的控制导数，设旧形式、标架导数有界，新旧形式差的导数支在该管、系数界 \(C\delta^{-3/2}\)。则
\[
       \|D_1-D_0\|\le C\delta^3,\qquad
       \|\dot D_1-\dot D_0\|\le C\delta^{1/2}.                    \tag{D5}
\]
确实，差投影公式再微分，得到 \(\|\dot W-\dot V\|_{H^1}=O(\delta^{-1/2})\)。最坏的直接微分是 \(\delta^{-3/2}\) 乘旧向量在管内的 \(O(\delta)\) 范数；微分新 resolvent 作用在原 \(O(\delta^2)\) 误差上更小。Gram 归一化同界。上式第一项直接微分形式差得 \(O(\delta^{-3/2}\delta^2)\)，微分标架得 \(O(\delta\cdot\delta^{-1/2}\delta)\)。中项按 \(L_0(V,\cdot)=(D_0-I)\,{\rm mass}_0(V,\cdot)\) 微分，末项按范数估计即可。上述证明所需统一性只涉及簇隔离、固定交棱局部管和沿旧控制的有界变化。对外围尺寸可能变大的情形，后文先在固定中央体证明 (D5)，再以固定 \(\delta\) 的正宽材料通过有限精度传递这些严格不等式。


**cost10-light**

# 全交缝实零压方案二　预选带宽后的真实固定参考材料

要在棱管宽度 \(\delta\) 已选定后才作有限板逼近。如果只逼近压力，未必控制附近实场；如果只知道每个固定几何上的散射逆有界，常数可能随有限逼近失控。这里规定所需局部范数，先在固定中央体 \(C\) 上给出统一界，再对每个固定 \(\delta\) 传递。

## 1. 一段真正的齐次解

在 (D1) 中令源波数为一。给 \(A=0\) 上 Cauchy 形式数据
\[
                  F=0,\qquad F_A= U+3U^2 .                       \tag{E1}
\]
这里 \(U\) 是 (D1) 的带号坐标。因为 \(A\) 是正交法向，方程逐次唯一决定任意有限阶的 \(A\) Taylor 系数，它们在固定管内光滑。截到足够高阶得实多项式 \(P(A,U,S)\)，使任意事先给定的有限阶 \(j\) 上有
\[
             |\partial^j(\Delta+1)P|\le C_j A^N
\]
其中 \(N\) 可预先取任意大。只需将截断阶取大于 \(N+j+2\)。在 \(0<A<9\delta,\ |U|<9\delta\) 的周期管内解零 Dirichlet 残差方程，得 \(F_{\rm loc}=P+V\) 严格齐次。由 \(A\) 方向 Poincaré，形式一致正定，\(\|\nabla V\|_2\le C\delta\|(\Delta+1)P\|_2\)。在缩小到 \(8\delta\) 的管上，缩放半球和内球估计给出 \(V\) 在所有预选固定阶的物理导数上为 \(O(\delta^{10})\)，只须 \(N\) 足够大。这里只用直径 \(\asymp\delta\) 的光滑底边图，不使用人工边角正则性。以下可预先要求至 40 阶。

因此得到一个真正的局部实齐次场，在整圈底面精确零迹，物理 \(C^{40}\) 有界，法压和 (E1) 相差 \(O(\delta^{10})\)。在 \((a,u,s)\) 的固定缩放盒中，场除以 \(\delta^2\) 后为 \(au+O(\delta)\)（沿整个长圈作局部估计）。在 \(P\) 的直角平盘处是
\[
         au+\delta(-a^3+3au^2)+O(\delta^2)
\]
并有相应的固定阶估计。在三处保谱片连同微分同胚控制的较大空间支撑上，另指定局部齐次场为零。选这三个支撑充分小、两两分离且远离接管和棱管。

## 2. 控制这些局部场

固定小 \(\delta\) 后，照射所用开帽内的中央体平面响应的有限复线性组合，能在 \(7\delta\) 的闭管、保谱支撑的小邻域上以任意 \(C^{40}\) 精度逼近这些局部解。可以同时给指定前缀的各个流体点复导数任意目标（这里取零）。所有支撑远离这些点，连同稍大的邻域都可取使外部余集连通。

具体做法是在略大于 \(7\delta\)、仍小于 \(8\delta\) 的半管和几个略大的壁半球 \(\mathcal O\) 上先作 \(L^2\) 逼近。这些紧壁管的去除不隔断中央外域，可在流体法管内把路径推过人工顶面再绕边，互离有限点的去除也不隔断。取消去所有列的 \(L^2\) 对偶 \(f\) 和有限点导数组合，以 \(-f\) 和相应点分布为源解零壁出射方程。由 illumination 的 Green 恒等式，它在开帽的反方向的远场为零。由解析性、Rellich 和余集连通，解在 \(\overline{\mathcal O}\) 外除有限点外为零，故点源系数全零。对偶解支在 \(\overline{\mathcal O}\)，把各局部齐次解乘支在其定义域内、在相应闭集附近为一的截断，仍有真实零壁迹，代入 Green 恒等式即得 \(f\) 对该局部解亦为零。此对偶论证给联合逼近，局部零迹估计再给所需闭集上的 \(C^{40}\) 逼近。逼近 \(F_{\rm loc}+i0\) 而不是分别使用两个入射。在代数极限中保留入射 \(e^{iz}\) 的原项，补足其与目标的差。

用固定的一小组额外代数照射列做有限精确校正，它们可在选 \(\delta\) 前固定。读数为 \(\Im\partial_\nu U^0(P)\) 和所有指定前缀的复导数，满秩来自 illumination 的联合压力及流体点证明。用逼近时把误差取到足以使校正后所有上述局部误差仍小于 \(\delta^{10}\)。三处保谱控制变动时，场在其支撑附近的初始范数很小。将固定微分同胚拉回，原解的变化由紧支形式差作用到原解产生，在接收体上的扰动逆一致有界，故控制一阶导数在远离这些支撑的相应固定壁管上有统一的 \(C^{40}\) 界。这一估计对整个小参数盒成立：对支撑内的解差先估计 \(H^1\)，再用有界逆直接对拉回式微分。其余预留移位变量只改变一组固定光滑列的系数，故也有相同的统一界。这里允许其它不动的代数入射项数及各项之和在未指定区域很大。

用三处谱变量和预留相位移位变量选固定方阵。有限目标坐标为
\[
      z=(D_0-I,\ \Im\partial_\nu U^0(P),\
                    \text{指定前缀实际复读数}) .                    \tag{E2}
\]
\(D_0\) 为未做新根之前全室的二维簇能量矩阵，取其独立三项，用 receiver 所述固定轮廓和质量正交标架。极限时谱方程不依赖移位，保谱导数可逆。其余列用固定代数列的相反对消组获得，选择相位使实导数张满，所需几何移位相对于中心的参数盒和逆矩阵界与 \(\delta\) 无关。大批代数逼近项无须可调。前述拉回界也给出在小盒中保持这一有限雅可比接近基准的估计。例如控制移动保谱片时对远处场的变化只依赖该支撑附近的小场以及大小与活动移位成正比的固定列。故在任意预选固定 \(B>0\) 下，足够小 \(\delta\) 时可沿 \(|z|\le B\delta^3\) 使用这些坐标。

## 3. 对固定宽度作真实板和正厚连接

照 illumination 的实际移位和传播证明，扰动有限方向，选远距，再如 receiver 取正厚度和连管。各逼近精度可依已经固定的 \(\delta\)，但必须保留下面的统一估计。所有管和控制支撑到接管有固定间隔，取连管从单独的远端口离开。以下 \(A_z\) 表示这一个真实参考族，\(U^0_z=F^0_z+iG^0_z\) 表示其唯一单位平面波真实总场。取 \(N\) 为指定有限组的长度，所有常数允许依赖 \(N\) 及中央体。

1. 在 \(6\delta\) 管上 \(U^0_0\) 和 §1 的 \(F_{\rm loc}\) 有物理 \(C^{35}\) 差 \(O(\delta^{9})\)，有限控制导数一致有界。因此
\[
 \|G^0_z\|_{C^{35}}\le C_B\delta^3,\qquad
 \|F^0_z-F_{\rm loc}\|_{C^{35}}\le C_B\delta^3,\qquad |z|\le B\delta^3 .
                                                                  \tag{E3}
\]
在 \(P\) 直段的固定缩放小盒中，\(F^0_z/\delta^2\) 的误差仍为 \(O_B(\delta^2)\)，因为还有零迹。在测点附近使用 (E2) 本身，不要求整个参考场在那里一致有界。
2. 对在固定中央棱管内的实或复 Dirichlet 数据 \(g\)，取支在稍大固定管的提升 \(L_g\)。对支在同一固定管的体积对偶源 \(j\)，取 \(H^1\) 零壁空间上的局部对偶范数。可具体把 \(j\) 写成 \((j_0,\mathbf j_1)\in L^2\times L^2(\mathbb R^3;\mathbb C^3)\) 的固定管内分量，作用为 \(\int j_0 v+\mathbf j_1\cdot\nabla v\)，范数用分量平方和。记 \(P_{A_z}g,R_{A_z}j\) 为出射解，后者的源约定为截断变分式的右端。则在稍小的**固定**中央管内，
\[
 \|P_{A_z}g\|_{H^1}+\|R_{A_z}j\|_{H^1}
       \le C(\|L_g\|_{H^1}+\|j\|).                                \tag{E4}
\]
同样成立于各指定流体点附近，且包含一次有限控制导数，保持输入不变。于是 \((P_{A_z}-P_C)g\)、实数据的 \(\Im P_{A_z}g\)、实源的 \(\Re R_{A_z}(ij)\) 在固定棱管内均有 \(C^{35}\) 的同阶界，直接使用齐次方程、零迹和分离边界估计。这里 \(P_C\) 是 (D2) 用的固定中央体算子。
3. 对 (D4)–(D5) 采用的隔离谱簇，在物理室上有共同的隔离间隙。控制导数下的形式系数、质量归一化标架与所需轮廓逆的界均可一致取定。

第 1 项是 illumination 在固定接收球上的传递和 receiver 在加厚时的局部收敛，再把准确度选足。有限坐标的雅可比及逆界也由同一 \(C^1\) 小扰动保留。下面详细核对第 2、3 项以区分实际局部有界逆与全域常数的潜在增长。

对第 2 项，理想板阵的照射先改成只有中央源或提升。中央体的初始出射解在固定接收球内受 (E4) 右端控制，在远板处的值和固定阶导数由球外表示为 \(O(L^{-1})\) 乘此界，这里 \(L\) 表示板距。按 illumination 的阵列范数和反馈估计，板返回中央球的场及其固定阶导数为 \(O_{\delta}(L^{-1})\) 乘同一界，连同固定移位的一阶导数。因阵列在此时已有限固定，可以把该项取到小于一。由此得理想阵列的 (E4)。

固定该阵列及所有尺度后加厚。零延拓和 receiver 的强恢复论证对支在固定中央管的源和提升同样成立。为说明是算子界，令输入在相应范数的单位球内任意弱收敛，有限参数亦取收敛子列。在固定截断球内有该阵列对应的一致能量界，弱极限对强恢复的试验函数满足极限方程；非零迹先减去同一中央管内的提升即可。较小中央管内的加厚解减去对应同一输入、同一参数的理想阵列解，具有精确零迹且齐次，弱极限为零，故光滑趋零。在测点附近同理。变化有限控制时用 receiver 的宽度无关拉回，固定输入管和测点处等于恒等。变分微分后，右端增加有界形式的一阶导数作用于原解，弱解列与强试验列的配对仍收敛。因而导数差也在上述分离区光滑趋零。这说明可把真实局部算子界取成理想界加一，未将厚度极限与 \(\delta\to0\) 交换。

第 3 项的谱隔离由 receiver 的全室范数 resolvent 收敛保证。变分逆在固定轮廓上从形式对偶到 \(H^1_0\) 的界只取决于轮廓与谱的相对距离，这可在 Dirichlet 本征基上用 \(\sup_\lambda(1+\lambda)/|\lambda-\xi|\) 直接验证。三处中央控制的微分同胚固定，只有有限个预留移位组需要实际移动，每个可在远距已经分离的板邻域整体平移并在更大邻域截断，截断宽度可大于固定常数。把接管的相应部分一起运输。由此移动形式系数的导数一致有界，且固定中央棱管不动。标架按基准谱投影和 Gram 归一化微分，得同样一致界。故 (D4)–(D5) 直接适用于真实加厚族。

以后所用的量词如下。先从固定中央几何和有限预留列获得上述局部常数，再选 \(B\) 和足够小的 \(\delta\)，之后把实际有限装置选到上述界均成立。维持这些界所需的远板数、距离、正厚度和接管均可依赖 \(\delta\)，在任何无限维校准及收敛过程中都保持固定。


**cost10-low**

# 全交缝实零压方案三　先求物理低阶正则基体

沿用 (D1)–(D5)、(E1)–(E4)。先不加高阶势，也不作远端解析环变形。此步给出整圈真实实压力零的物理基体及可逆的局部方程。压力和全室谱是同一真实解和同一几何的条件。

## 1. 整圈线性方程

令 \(j\) 为支在固定中央管内的实 \(L^2\) 分量源（见 (E4)），\(\|j\|\le\delta^3\)。设 \(|z|\le B\delta^3\)，参考材料 \(A=A_z\)。对实迹 \(g=g_3+g_4\) 用 (D3) 的定义，考虑
\[
 F_{\rm tr}=F^0_z+\Re P_A g+\Re R_A(ij),\qquad
         \partial_\nu F_{\rm tr}(\Gamma(S))=0\quad(S\in\mathbb T_\ell).
                                                                    \tag{F1}
\]
实部整个管内齐次。\(R_A\) 取出射变分弱式右端的逆，\(j\) 仅用于真实虚分量拉回造成的形式差，后文由固定点确定。

以 \(\delta^{-1}\) 乘 (F1) 法导式，在 \(\ell/\delta\) 长圈上解 \(b\)。线性部 \(\delta^{-1}\Lambda_A g_4\) 比 (D3) 的 \(S_\delta\) 多一个范数为 \(O(\delta^{1/2})\) 的算子。事实上物理 \(H^1\) 提升界为 \(C\delta^2\|b\|_{H^{m-3}}\)，因为物理值 \(\delta^2\) 倍、梯度 \(\delta\) 倍、体积 \(O(\delta^2)\)。由 (E4)，\(\Re(P_A-P_C)g_4\) 在固定管上至 \(m+1\) 阶有此界，故除 \(\delta\) 并计入长圈 \(L^2\) 的 \(\delta^{-1/2}\) 后得所称范数。同一计算对 \(g_3\) 的提升为 \(C\delta^3\)，给出 \(O(\delta^{3/2})\) 的右端，和 (D3) 一致。\(\partial_\nu F^0_z\) 的轴值和返回项用 (E3) 和 (E4)，得到同阶。因此
\[
 \|b\|_{H^{m-3}}\le C_B\delta^{3/2},\qquad
 \|D_{j,z} b\|_{\rm op}\le C_B\delta^{-3/2}.                      \tag{F2}
\]
导数按 \(j\) 的上述分量范数、\(z\) 的欧氏范数计，负幂来自除以 \(\delta\) 和长圈长度。各给定输入的轴右端光滑，(D3) 的最后一段同样给光滑 \(b\)：\(P_A-P_C\) 的光滑性使这项在已解的 \(b\) 处也可移到右端。固定 \(\delta\) 后对光滑右端的每个固定阶依赖连续，参数微分同理。

## 2. 非负整圈零图

在 \(|u|\le 3,\ 0\le a\le2\) 上令 \(F=\delta^{-2}F_{\rm tr}(X(\delta a,\delta u,\delta s))\)。在每个单位缩放盒内
\[
       \|F-au\|_{C^8}\le C\delta,\qquad
       \|D_{j,z}F\|_{C^8}\le C_B\delta^{-3/2}.                     \tag{F3}
\]
第一项由 (E3) 及 \(F_{\rm loc}\) 的 Taylor 估计、零迹光滑返回和下面的局部边值估计给出。

为避免把体积能量估计直接当成局部上确界，在固定小管 \(0<A<h,\ |U|<h\) 上另作比较。\(g\) 的物理上确界 \(O(\delta^3)\)，\(H^1\) 提升同阶。人工侧和顶离支撑固定，用 (E4) 和局部齐次估计给同阶上确界。管内可取 \(\cos(2A)>1/2\) 作正严格上解，因度量给出的漂移系数固定有界，取 \(h\) 小即有 \((\Delta+1)\cos(2A)<0\)。以它作除子用最大值原理，得 \(\Re P_Ag\) 在管内 \(O(\delta^3)\)。对导数，\(Dg\) 的物理上确界及提升界 \(O_B(\delta^{1/2})\)，同法处理；几何参数变化项在该固定管上零迹。缩放局部边界估计再给 (F3)，用 \(b\in H^{17}\) 足以控制所需缩放迹。对 \(\Re R_A(ij)\) 用 (E4) 的零迹界，缩放时再获一幂 \(\delta\)。特别地 (F3) 的首个常数可在 \(B\) 选定以前确定，只须最后令 \(\delta\) 充分小使 \(C_B\delta^{1/2}\) 小。

整圈 \(F_a(0,0,s)=0\)，在 \(a=0\) 有迹 \(u^3 C_*\)，
\(C_*=\psi(u)(-\delta+u b(s))\le0\)。精确方程为
\[
      0=C_*+h\int_0^1F_a(\tau u^2h,u,s)\,d\tau/u,\qquad H=u^2 h .
                                                                    \tag{F4}
\]
轴上商取积分延拓，即
\[
 F_a(\tau u^2h,u,s)/u
 =\int_0^1 F_{au}(0,\sigma u,s)d\sigma
  +\tau u h\int_0^1F_{aa}(\sigma\tau u^2h,u,s)d\sigma .
\]
故 (F3) 给出小根导数下界 \(1/2\)，唯一小非负解，\(H\) 支在 \(|u|\le2\)，
\[
         \|H\|_{C^5}\le C\delta,\qquad
             \|D_{j,z}H\|_{C^5}\le C_B\delta^{-3/2}.               \tag{F5}
\]
在截止处 \(C_*\) 平坦到零，取隐函数的光滑延拓得全局光滑。新壁 \(A=\delta H\) 仍经过同一条整缝，其一阶切平面不变。在管内参考实法导已沿整条缝为零，真零图上沿缝实部梯度为零，因为 \(g\) 也消失到二阶。新外域是参考外域子集。

## 3. 虚分量真实返回

如 sharp-close §2，实分量仍在参考外域且取真实边值 \(g\)，虚分量在新外域且零迹。用
\(A\mapsto A+\delta H(U/\delta,S/\delta)\chi(A/\delta)\)
拉回虚分量，\(\chi=1\) 于零，支在 \([0,2)\)。两个分量在同一大球用一个复出射条件和入射 \(e^{iz_{\rm ph}}\)。用 \(K_H\) 表示拉回前后虚部的体积形式之差，本处符号约定为**原式减拉回式**。对实函数 \(V\) 采用确定分量 \(K_H V\)，即把质量差乘 \(V\) 及导数系数差乘 \(\nabla V\) 作为 (E4) 的两个分量。其支在厚度与宽度均 \(O(\delta)\) 的整圈管 \(T_\delta\)，系数在缩放单位盒上 \(C^4\) 界 \(C\delta\)，控制导数 \(C_B\delta^{-3/2}\)，由 (F5) 及管坐标直接可得。

设
\[
 \begin{split}
      W&=G_z^0+\Im P_Ag,\qquad
      j'=K_H[W+\Im R_A(ij')],\\
      F^b+i\widetilde G^b&=U_z^0+P_Ag+R_A(ij').                   \tag{F6}
 \end{split}
\]
这是上述唯一复截断变分式的直接重写。第二分量带波浪号表示拉回。由于 (E4)，第一行的线性反馈在管源分量范数上至多 \(C\delta\)，所以唯一解存在。此处不要求截断大球上的完整逆常数对所有阵列一致。由 (E3) 和 (E4)，\(W\) 在 \(T_\delta\) 上有 \(C_B\delta^3\) 的物理 \(C^8\) 界，控制导数有 \(C_B\) 界。这使用 \(\Im P_Ag\) 在整个固定管上解齐次零迹问题。
于是，因 \(T_\delta\) 体积 \(O(\delta^2)\)，
\[
                  \|j'\|\le C_B\delta^5,\qquad
                  \|D j'\|_{\rm op}\le C_B\delta^2.               \tag{F7}
\]
后式中微分 \(K_H\) 花费 \(C_B\delta^{-3/2}\) 乘 \(O_B(\delta^4)\)，微分 \(W\) 花费 \(C\delta\) 乘 \(O_B(\delta)\)，逆的直接参数微分受 (E4) 控制。

再看在 \(P\) 的虚压力。拉回的微分在 \(P\) 恰为恒等。记 \(V=\Im R_A(ij')\)，在 \(P\) 的固定缩放小半球内
\[
                \|V\|_{C^2_{\rm scaled}}\le C_B\delta^{9/2},
      \qquad    \|D V\|_{C^1_{\rm scaled}}\le C_B\delta^{3/2}.     \tag{F8}
\]
此处只缩放自变量，不除解的值。由 (F7)、(E4)、局部零迹 Poincaré，缩放 \(H^1\) 范数至多 \(\delta^{-1/2}\) 乘物理能量，恰为这两个量级。把含 \(V\) 的反馈项并到左端，得到一致椭圆的小扰动方程。

右端为系数差作用在 \(W\) 上。缩放 \(W\) 的一阶及更高固定阶导数 \(O_B(\delta^4)\)，且质量项有 \(\delta^2\) 因子，故原右端在固定低阶光滑范数为 \(O_B(\delta^5)\)。先用局部零迹估计得到 \(V\) 到缩放 \(H^4\) 同阶于所述 \(H^1\) 界，必要时略缩半球。微分后的右端包括系数变化乘前一步 \(V\)，其阶为 \(O_B(\delta^3)\)；乘 \(W\) 的变化项至多 \(O_B(\delta^2)\)。由此得 (F8)。故该返回项对物理压力值的影响 \(O_B(\delta^{7/2})\)，对控制导数 \(O_B(\delta^{1/2})\)。另一项 \(\Im P_Ag\) 的物理法导值是 \(O(\delta^3)\)，对控制导数 \(O_B(\delta^{1/2})\)，直接用固定管估计。

## 4. 有限坐标和精确回归

记 \(Z\) 为 (E2) 用新室矩阵、\(\widetilde G^b\) 的 \(P\) 法导和 (F6) 在未移动前缀点的复导数算出的目标误差。标架选择依 (D5)，在零变形时与参考一致。则
\[
              |Z-z|\le C_*\delta^3+O_B(\delta^{7/2}),\qquad
              \|D(Z-z)\|\le C_B\delta^{1/2}.                      \tag{F9}
\]
这里 \(C_*\) 表示常数，与 (F4) 的函数区别使用。谱项用 (D5)；其首项仅用 \(\|H\|_{C^1}\le C\delta\)，涉及 \(\|D_0-I\|\le B\delta^3\) 的额外乘积是 \(O_B(\delta^5)\)。定点观测项直接由 (E4)、提升界和 (F7) 得到。压力项见上文。由此 \(C_*\) 可以在 \(B\) 前固定。先取 \(B>2(C_*+1)\)，再取 \(\delta\) 小，按 cost10-light 取一份真实有限体。

以 \(j'\) 和 \(z-Z\) 作为联合返回，由 (F7)、(F9) 在上述闭球上严格内映并压缩。得到唯一小固定点，且目标方程对 \(j,z\) 的导数有有界逆。所有真实几何和尺度现在固定。此时 (F6) 实部精确等于 (F1)，在完整新壁上为零。在两域外球处没有变化，故把实部限制到较小的完整新外域，与撤回变形后的虚部合并，得到原单一平面波、原复辐射的物理总场。所有 (E2) 目标达到，室本征空间在一处为恰二重，整圈真实实压力为零。没有通过给壁独立赋压来替换实际散射。

本步的方程只在有限尺度的参数附近使用。未宣称对任意大形变有解。在下一步可以保留 (F1) 的 \(b\) 逆和 (F7)、(F9) 的联合正则性，在不改变这一个有限几何的条件下加入高阶变量与整壁极小尾项。


**cost10-pay**

# 全交缝实零压方案四　整圈约束下的解析外露面与高阶支付

本章在已经完成 (F1)–(F9) 的实际有限体上工作。先在没有高阶势时作有限个横截调整，再选 \(r\) 和全壁尾迹强度 \(\epsilon\)。不会让板数、位置尺度或接管宽度随无限校准过程变化。下述所有坐标均沿用前三章。

## 1. 在整圈等式内把远端实压力变成正则

固定 (F7)、(F9) 的严格收缩点。在 (D1) 中 \(|u|\le3\) 有 \(\partial_uF_a(0,u,s)>3/4\) 和 \(F_a(0,0,s)=0\)，故除了轴外参考实压力与 \(u\) 同号，且物理零图上的实法导也不消失（见 (F4) 的根导数）。正侧其余可能的零点都在一个紧集 \(K\Subset\{x>0\}\) 内，避开 \(|u|\le 5/2\) 的管。这里可以令 (F6) 的 \(j\) 空间只支在 \(|u|\le 2,0\le a\le2\) 的闭管，因拉回的变化就支在那里。\(K\) 与这个支撑和作图支撑均严格分离。在 \(K\) 上辅助与实际壁相同。

按 cost9-start §1 以球面参数上的解析近似在 \(K\) 稍大邻域解析化参考族。此操作和其后代数校准可固定 \(\delta\) 后选到任意小有限光滑精度，完整整圈管 \(|u|\le 5/2\) 保持不动。需要时将 (F3) 的使用宽度 3 略缩，在 \(2<|u|<3\) 仍有不变领，正侧其余部分依靠有限精度开条件保持符号。所有等式由 (F1) 线性逆和 (F7)、(F9) 的隐函数定理重新成立。解释如下。新的参考体相对原体只在远离交棱的小扰动区改变，(F1) 的算子变化在该固定 \(\delta\) 下有光滑核，因边值支和观测圈均远离改形，故 \(H^{m-3}\to H^m\) 小。其余解由截断式拉回及图的光滑依赖得出，谱矩阵由轮廓投影给出。微分这些公式即得有限控制方向的连续性。保持所有必要估计至多损失固定因子二。之后的标架也可沿该邻近支采用同一固定局部选择。

现在 \(K\) 上的**真实**实压力解析。可以在保持整个低阶系统的条件下使 \(K\) 上实压力的零点全正则。用 cost9-start §2 的环速度 \(h_\sigma\) 于一个可能的奇零 \(Q\)，首非零阶为 \(l\)。核对它对无限约束的影响如下。在 \(b,j,z\) 保持试验基准值时，参考场
\[
                        U^0_z+P_Ag+R_A(ij)
\]
在 \(Q\) 邻域等于物理总场，在该环上零迹，体源和给定迹的支撑全分离。远处改形产生的 Euler 导数仍是出射解，边值为 \(-h_\sigma\partial_\nu U\)，没有变化的体源。对固定的整圈管和各固定读数，其影响在任意预先固定阶为 \(O(\sigma^{l+3})\)，由同一光滑核消矩。故 (F1) 的 \(H^m\) 右端变化、解 \(b\) 和图 \(H\) 的所需固定阶变化均为此量级。

再对 (F6) 的源方程微分。保持 \(j'\) 不动的直接导数由同一个出射解及上述图变化给出，因基准点 \(j=j'\)，在 \(T_\delta\) 为 \(O(\sigma^{l+3})\)。由线性反馈逆，\(j'\) 的变化仍是同阶。\(Z\) 的场读数同理，室谱矩阵的直接形变项在**新室**的准确重谱处由支撑远离棱的光滑 Hadamard 密度给出，也是 \(O(\sigma^{l+3})\)。因此 (F7)、(F9) 中的联合逆把所需校准代价保持在该阶。所有这些估计允许常数依赖已固定的 \(\delta\)。校准后的 \(Q\) 点真实实压力仍有 cost9-start (A3) 后的非零 \(\sigma^{l-1}\) 首项，因其直接变分就是实际总场的环形导，其余运动为上述高阶小量。用有限覆盖、Sard 和一次新的有限精度解析近似再校准，完成横截化。真实压力的这些零环遂有 cost9-start (A4) 的解析坐标 \((t,v)\)，校准点的实际实压力恰为 \(v\)。它们全在 \(K\) 的内部。之后固定所有上述材料与参数族。

## 2. 添加两个小量时不再要求对高阶图求形导

用 \(x\in\mathcal D\) 表示 (H20) 的高阶输入，在 \(P\) 的直片段中加入实际参考迹
\[
               g_x=\delta^2\theta(u,s)V_x(0,u,s)
\]
其中 \(\theta\) 支在 \(|u|,|s|<1/2\)，在 \(|u|,|s|<1/4\) 为一，\(V_x\) 是 (H20) 的势，波数为 \(\delta\)。这里 \(s\) 用 \(P\) 附近的周期代表。取球
\[
                   \|x\|\le M r^3\delta^{3/2},
                   \qquad 0<r\ll\sqrt\delta.                     \tag{G1}
\]
\(M\) 在选 \(\delta\) 前由后面的高阶上界确定。另设 \(\epsilon>0\)，按 cost9-close §1 定义全壁光滑尾迹及 cost9-ring 的远环迹
\[
        g_e=-\epsilon\mu W(q),\qquad
        g_d=-\epsilon\sum_i\beta(v)(v-p_i(t))^3 .
\]
各远环用原来同一 \(\mu\) 截断。在整圈管上改成 \(\mu=0\) 于 \(|u|\le1\)，\(\mu=1\) 于 \(|u|\ge3/2\)，其余均为一。选择 \(\psi>0\) 直至 \(|u|<2\)。实迹总和
\[
                   g=g_3+g_4+g_x+g_d+g_e .
\]
此后 (F1) 的 \(F_{\rm tr}\) 和 (F6) 都使用这个 \(g\)。

用一个固定空间的额外实源分量 \(j_e\) 表示远离中央带的虚部体积式变化。具体地在整个截断参考域上取两个 \(L^2\) 分量，按参考有限族的固定坐标拉回，以 \(J=j+j_e\) 替代 (F1) 中的 \(j\)。实虚源的分解按作用在实试验上的实分量理解。其返回按如下方式固定：虚分量的法管变形取在全壁上，中央用 (F6) 同一截断，在稍远处用固定法管厚度，中间光滑拼合。在已定整圈支撑 \(|u|\le2,0\le a\le2\) 内把 \(K_H\widetilde G^b\) 的分量归给 \(j'\)，其余归给 \(j'_e\)，可用示性函数分割。这是分量的 \(L^2\) 分割，没有在方程中另作界面微分。在 \(\epsilon=0\) 时外部变化精确为零。

取 \((j,z)\) 在上节低阶正规点的小闭球内，\(j_e\) 在零的小闭球内。所有以下小邻域先按固定 \(\delta\) 选，之后让 \(r,\epsilon\) 更小。给定上述输入，可联立求

1. \(q=\partial_\nu F_{\rm tr}\) 在全参考壁上的实际值，
2. (F1) 的整圈零压方程，
3. \(q(t,p_i(t))=0\) 的远环方程。

第一个用 cost9-close §2 的 \(C^0\) 收缩，因 \(W\) 对连续函数到任何固定 \(C^m\) Lipschitz，\(\epsilon\) 可任意小。第二个用 (F2) 的固定逆。尾迹和远环迹在整条缝附近零，因而在该式中只以核分离的 \(O_\delta(\epsilon)\) Lipschitz 项进入。第三个用 cost9-ring 的 \(H^m\) 收缩，其它变化在该管内是分离效应，或对实 \(J\) 是齐次的零迹实部 \(\Re R_A(iJ)\)。后者在局部各阶界由固定参考逆给出。近基准参数时，扣掉本环源后的 \(Q\) 在近环管上接近 \(v\)，见 (B4)。上述方程确实能同时求解：先固定各 \(p_i\) 并用第一式解 \(q\)，把它代入第二式，除原线性可逆部外依赖 \(b\) 的 Lipschitz 常数为 \(O_\delta(\epsilon)\)。所得 \(b\) 对各 \(p_i\) 的依赖也是 \(O_\delta(\epsilon)\)，故代入第三式仍为收缩。这里 \(g_x\) 对给定的线性轴方程是一个已知项。它在 \(r\to0\) 时对该方程的 \(H^m\) 影响一致趋零：\(V_x\) 的 \(C^2\) 界至多 \(C r^{-2}\|x\|\to0\)。在 \(P\) 的中央半盒减掉 \(V_x\)，差场有零平迹而可奇延拓；\(V_x\) 本身在轴上的法导为零。在外侧区域各阶小量由支撑分离及 (H21) 后的估计给出。这里与 sharp-axis §4 相同，在局部重叠小盒分别使用奇延拓和远离中心的数据估计。

因此当 \(r,\epsilon\to0\) 时，\(b\) 在 \(H^{m-3}\) 趋于同一低输入的未加高阶解，且 \(q\) 在 \(C^0\) 一致趋近。固定 \(r,\epsilon\) 时，光滑性由 (D3) 末段及 cost9-ring §3 的冻结论证，各远环 \(p_i\) 解析。\(W\) 的非光滑泛函依赖不参与该微分。\(Q\) 的局部解析界由 cost9-ring §1 给出。

## 3. 物理根、解析性和压力读取的拓扑

在 (F4) 的整圈缩放图用新的 \(F=\delta^{-2}F_{\rm tr}\)。轴法导仍精确为零，根方程保持不变，只把 \(C_*\) 改成总迹除以 \(\delta^2 u^3\)。在 \(|u|\le1\) 的中央层，额外 \(V_x/u^3\) 连续延拓的上界至多
\[
                   C r^{-3}\|x\|\le C M\delta^{3/2}<\delta/4,
\]
因为 (H21) 和轴上二阶消失。\(b\) 仍与 (F2) 同阶，故中心严格立方符号保留。\(1<|u|\le 3\) 的过渡和重叠上，\(q\) 有 \(u\) 的符号及固定离零界（固定 \(\delta\)），因此 \(-\epsilon\mu W(q)\) 同样有正确符号。远环用 cost9-ring 的真根，其余壁用 cost9-close (C8) 的 \(q^2 h\) 表达式。非负图在重叠处由小根唯一拼合，交圈的切平面和交角不变。所有正侧新壁点均正则并在参考内部流体中，或属于解析远环附近的解析零图。此处“正则”只指前一种内点图，其证明为 (F4) 对 \(h\) 求导。确切地说在 (D1) 里 \(x_{\rm ph}=\delta(u-H)/\sqrt2>0\) 蕴含 \(u>0\)，因此 \(q>0\) 且有严格负迹的贡献。缝的整个邻域都用该式。其余负侧点距镜面有正间隔，在小形变下不会成为正侧点。因此新壁整个正侧开面解析。该结论不跨越整条缝。

下面核对 \(r\downarrow0\) 时的连续性，因为对高阶球没有统一的 \(C^5\) 估计。在固定 \(\delta\) 下 \(V_x\) 于正半盒 \(C^2\) 趋零，\(C^3\) 一致有界。靠 \(P\) 写
\[
                       F=E+V_x .
\]
\(E\) 的迹恰为 \(-\delta u^3+u^4 b(s)\)，轴法导零，故由 cost8-axis 在更小球有一致解析界。其对比低输入之差用同一轴引理，因实半盒上确界差趋零，所有固定阶导数在中心收敛。半盒外 \(V_x\) 远区项光滑趋零。因此在整圈 \(F\) 至少 \(C^2\) 趋于未加高阶的场，且 \(C^3\) 有界。这里的低输入包含同一小 \(j_e\)，而 \(\epsilon=0\) 时 \(j_e\) 返回为零。

对 \(|u|<1\) 固定有界 \(h\)，在 (F4) 中对 \(u,s,h\) 作总阶 \(k\le2\) 的微分，系数界 \(C_\delta |u|^{-k}\)。第一项由 \(F(0,u,s)\) 的 \(C^3\) 界和全轴三阶消失直接得到（分子在 \(j\) 次微分后仍有 \(O(|u|^{3-j})\)）；第二项使用 \(F_a(\tau u^2h,u,s)=O(|u|)\) 及其至二阶有界导数。隐函数的 \(h\) 导数是 \(F_a(u^2h,u,s)/u\)，由 \(F_{au}\) 正且 \(F_{aa}\) 小、\(h\) 小得正下界。

更精确地 \(h\) 微分不损失 \(|u|^{-1}\)：二次 \(h\) 导数为 \(uF_{aa}(u^2h,u,s)\)，一次空间一次 \(h\) 导数至多 \(C_\delta/|u|\)。故 \(h\) 的空间导数至二阶分别为 \(O_\delta(|u|^{-1})\)、\(O_\delta(|u|^{-2})\)，于是 \(H=u^2h\) 有统一 \(C^2\) 界。图在每个 \(u\ne0\) 点收敛，在 \(u=0\) 恒为零。由紧性或插值，整壁图在任意 \(C^{1,\alpha}\)、\(0<\alpha<1\) 中收敛。对小输入球该收敛一致，因为 \(|H|\le C_\delta u^2\) 和在 \(|u|\ge\eta>0\) 上的根估计可统一使用。对每个固定 \(r\) 的所有输入，单个图仍为 \(C^\infty\)。

因此 (F6) 的联合返回在低阶基点附近保持可逆，具体指由 \(K_H\) 作用的**线性**源方程可逆。在仅中央变形的基点，扩展到 \(j,j_e\) 的直和后，外部源方程是恒等，中央对角块由 (F7) 可逆；耦合到中央的外部源常数只需对固定 \(\delta\) 有限。\(C^1\) 小扰动在分量范数中是算子范数小扰动。压力值也收敛，不需二阶压力观测。为说明这点，在固定 \(\delta\) 下 \(\widetilde G^b\) 在局部图上满足齐次散度型方程和真实零迹，系数一致 \(C^{0,\alpha}\)，拉回已给 \(H^1\) 收敛。局部边界 \(C^{1,\beta}\) 估计（\(0<\beta<\alpha\)）给梯度的紧性与一致收敛。亦可利用图的统一 \(C^2\) 界，先作局部边界 \(H^2\) 估计，再将 Lipschitz 系数展开为非散度型；右端由一阶导数的 \(L^6\) 界控制，局部边界 \(W^{2,6}\) 给相同的梯度紧性。两种方法都只用工作半球内的一致界和稍大半球的能量，没有把 (F8) 的高导数假设带到 \(r\to0\)。

## 4. \(P\) 的全阶返回及联合不动点

低阶基体在 \(P\) 的固定缩放小半盒上有
\[
          \|F-E_*\|_\infty\le C_B\delta^{3/2},                    \tag{G2}
\]
其中 \(E_*=B_*+\mathscr P_\delta[-\delta\psi(u)u^3\chi_0(\delta s)]\)，\(B_*\) 是 sharp-high §3 的奇 Cauchy 比较场，\(\chi_0\) 是固定**物理**偶截断，在 \(S=0\) 附近等于一，支在平面段内部。此处不能随意换成固定缩放截断，因两种三次项的 Poisson 积分之差一般可达 \(O(\delta)\)。

验证 (G2)。固定物理小图上的平面 Poisson 项有 \(C\delta^3\) 的上确界，因为真实物理支撑有界，(E20) 的核绝对值不超过常数倍的 Laplace Poisson 核。对应 \(\Re P_Ag_3\) 也有此界，且两项在固定物理小平面盘上同迹。故它们的差奇延拓后有一阶导数界 \(C\delta^3\)。在固定缩放半盒除 \(\delta^2\) 后该差为 \(O(\delta^2)\)。\(g_4\) 项则由 (F2) 和 (F3) 证明中的比较估计给 \(O_B(\delta^{3/2})\) 的缩放上确界。其余项用 (E3)、(E4)，参考三次 jet 的误差 \(O_B(\delta^2)\)。以上先针对 cost10-low 的原低阶解。若 §1 的解析近似只在距 \(P\) 约若干 \(\delta\) 以后开始，则先在近似前证明整个低阶 (G2)，再以固定 \(\delta\) 的连续性保持 (G2)，无须对近似后的图保留与 \(\delta\) 无关的物理平盘。

比较 Poisson 项在缩放小半盒有 \(O(\delta)\) 的上确界，且奇于 \(u\)、偶于 \(s\)，轴法导零。由 cost8-axis 和 sharp-high §3 的三次项计算，\(E_*-au\) 在固定小复球有 \(O(\delta)\) 界，其三次项对交换 \(a,u\) 对称。近低阶基点取小邻域，并令 \(r,\epsilon\) 足够小，则 \(E=F-V_x\) 在固定小实半盒相对 \(E_*\) 的误差仍至多 \(C_B'\delta^{3/2}\)，由 §3 的收敛即可。二者的差有平迹 \(u^4 b(s)\) 且轴法导为零，故 (G2) 在更小固定复球对这一差成立。全部低角模中的反交换部分依 sharp-high §3 为零。

使用 (H20)–(H24) 的逆，得到使 \(E+V_{x'}\) 的反交换 jet 全零的返回
\[
             \|x'\|\le C_\lambda r^3(C'_B\delta^{3/2}+r\delta).
                                                                    \tag{G3}
\]
其中比较解析球半径和常数在初选 \(\delta\) 前可固定。按前章次序先选 \(B\)，再定 \(M>4 C_\lambda(C'_B+1)\)，再选 \(\delta\)，最后 \(r<\sqrt\delta\) 充分小，(G3) 将输入映回 (G1)。上述小量收敛不需要让 \(M\) 随 \(r\) 增大。若使用其它增加实读数的线性返回，只须其代价满足同阶 (G3)（可另加 \(o_{r\to0}(r^3)\)，固定 \(\delta\) 后在输入球一致），且对实际解析输入有 §5 所用的强收敛。新读数在不动点时用 \(E+V_{x'}=E+V_x\)，加入的点还须位于上述真实小半盒内及实际新流体中。对趋向 \(P\) 的规定可见锥，\(H=u^2 h\) 和 \(h\) 有界即给统一的顶点净空。

## 5. 选球、紧性及实际闭合

取 \((j,z)\) 围绕已经横截化的低阶固定点的小闭球，保持原返回的压缩率小于 \(1/2\)，并保持 (G2) 及各处必要裕量。再取 \(j_e\) 的充分小闭球，利用低阶时对此分量的连续有界依赖，使 \((j,z)\) 的返回仍有严格内裕量。旧的外部源返回为零。最后取 \(r,\epsilon>0\) 充分小，§§2–3 的一致收敛保证
\[
        (j,z,j_e,x)\longmapsto (j',\,z-Z,\,j'_e,\,x')
\]
是该闭凸积和 (G1) 的自映射。外部参考墙改变后 (F6) 用全部分量，\(Z\) 的定义仍为新物理壁和实际室的那些测量。谱位置、完整二重簇、固定点读数的稳定只需 \(C^1\) 拉回；压力值已在 §3 独立核对。这里利用低阶收缩提供严格余量，高阶返回本身无须压缩。

对固定全部尺度，取 \(j,j_e,x\) 的弱收敛及 \(z\) 的收敛子列。参考解中 \(\Re R_A(iJ)\) 在整个内壁管包含壁面都光滑收敛，因实部在管内严格齐次且零迹，有限参数拉回、弱唯一性及离外球的局部估计即可。\((H21)\) 给 \(V_x\) 的光滑收敛。整圈逆和环方程依 §2 给所有固定阶的光滑收敛。故真实图收敛，(F6) 的可逆线性方程给 \(j',j'_e\) 的范数收敛；其系数和右端只通过已经收敛的图、参考解与实迹改变。\(Z\) 收敛，\(x'\) 以 sharp-high (H24) 的几何尾估计和逐项收敛得到强收敛。以上亦给映射连续，故紧不动点定理适用。

在固定点，(F6) 的实分量恰等于 \(F_{\rm tr}\)，在全部小根图上为零。非负位移使新外域包含于参考外域，故两分量合并就是系数一的唯一入射真实总场。没有任何体源或可选边值留在物理外域。整个 \(\Gamma\) 的 \(u=0\) 处有 \(H=H_u=0\)，\(F_a=0\)，迹及其切导数也为零，故**整条交缝的真实实压力为零**。在 \(P\) 的虚压力值由 \(Z=0\) 给出。\(F_{au}(0)>1/2\)，因全梯度为零而这就是真实压力的 \(u\) 方向导数。真图在 \(P\) 附近满足 cost8-root 的所有前件，源来自 (H20)，有 (H30) 的同阶单点余项。全体实镜面行由对称 jet 的 Cauchy 递推得到。正侧解析性见 §3；正二次项和连通性排除该侧任何平面开片。全部几何在合法小扰动中，原单缝的局部转向和没有新交缝由 (D1) 内的两个小 Lipschitz 图以及远区分离保证。完整双重谱及有限前缀已由 \(Z=0\) 得到。恢复任意指定的 \(k,d\) 如 sharp-close 的末段。

**边界。** 该证明没有解全缝的虚分量，也未控制所有反射零壁读数。特别是可以保留远板中心的独立反证。在取固定的 \(\delta\) 后选择实际远板距离时，对支在中央固定管内的任意有界源，向各个反射远板中心的贡献一致 \(o(1)\)：中央直射项按 Green 表示为 \(O(L^{-1})\)，其照射阵列的范数亦为 \(O_\delta(L^{-1})\)，阵列到反射中心的核界同 illumination。固定阵列后加厚按 cost10-light §3 的弱序列论证，反射点与源、真实壁分离。故允许取到原 (F6) 的实迹和中心源变化均不破坏相应非零裕量；随后的固定尺度小调整也保留它。这样得到的加强样本仍不能作完整等场候选。结论消去的是**整圈一相**及 \(P\) 的全实阶局部压力检查，不能把它当成临界 \(\lambda=1\) 的支付。


**cost10-sign**

# 交缝二次主系数的独立反检验

cost10 在整条缝实现一个固定相位的压力零，但这一相的下一项在全缝同号。这里证明该性质与 receiver 选取的 \(m=1\) 双重簇仍冲突。可预先保证这个检验的余量。该限制依赖所选谱簇及相邻几何，未推广到一般室。

## 1. 右角棱上主系数的连续性

在单位四分球 \(D=\{x_1,x_2>0,\ |x|<1\}\) 设有零平面迹的弱解
\[
             -\operatorname{div}(A\nabla v)=a v ,
 \quad A(0)=I,\quad |A(x)-I|\le C|x|^\alpha,\quad |a|\le C ,
\]
\(0<\alpha\le1\)，\(A\) 一致椭圆。则有唯一实数 \(b\)，满足对小 \(r\)
\[
 r^{-7/2}\|v-bx_1x_2\|_{L^2(D_r)}
                \le C' r^\beta\|v\|_{L^2(D)},\qquad 0<\beta<\alpha ,
                                                                    \tag{S1}
\]
其中 \(D_r=rD\)。只需有一个正 \(\beta\)。特别，参数一致时，若真实坐标中归一后的拉回解在固定四分球 \(L^2\) 收敛，则主系数收敛。这从先固定小 \(r\) 求 \(x_1x_2\) 的最小二乘系数，再用 (S1) 一致逼近得到。

证明如下。记 \(v_r(X)=r^{-2}v(rX)\)，在 \(D\) 上写
\[
       v_r=b_r X_1X_2+e_r,\qquad
       E_r=\|e_r\|_2
\]
为最佳分解。球内 Caccioppoli 不等式仍可到两平面，因 \(v\) 零迹，故 \(\|\nabla v_r\|_{L^2(D_{1/2})}\le C(|b_r|+E_r)\)。以 \(h\) 代替 \(v_r\) 在 \(D_{1/2}\) 内作同迹调和解。能量检验差式给
\[
           \|h-v_r\|_{L^2(D_{1/2})}
                        \le C r^\alpha(|b_r|+E_r).
\]
\(h-b_r X_1X_2\) 双奇延拓到整半径球，故其 Taylor 以 \(c X_1X_2\) 起始，余项至多 \(C|X|^3\) 乘其 \(L^2\) 范数，\(|c|\) 至多 \(C\) 倍同一范数。固定 \(0<\theta<1/8\)，比较 \(v_{\theta r}\) 即得
\[
 E_{\theta r}\le C\theta E_r+C_\theta r^\alpha(|b_r|+E_r),\qquad
 |b_{\theta r}-b_r|\le C E_r+C_\theta r^\alpha(|b_r|+E_r).
\]
取 \(\theta\) 使 \(C\theta\le\theta^\beta/4\)。在半径 \(r_j=r_0\theta^j\) 上先取任意有限段，记 \(B=\max |b_{r_j}|\)，令 \(r_0\) 足够小，第一递推给
\(E_{r_j}\le C_\theta\theta^{\beta j}(E_{r_0}+ r_0^\alpha B)\)。
第二式求和即可吸收 \(B\) 的小倍数，得到统一有界性和 \(b_{r_j}\) 的几何收敛率。夹在相邻半径间取大半径的限制给出 (S1)。

## 2. 原始圆形室的符号和小扰动

在 receiver 的圆形交圈室取第一角阶的正子午本征因子 \(f\)。在交点附近 \(\rho\) 离轴有正下界，\(\sqrt\rho f\) 满足有界零阶势的二维 Laplace 方程。其右角二次系数严格正。首先把两正交弧拉直到象限，(S1) 同样适用于二维，归一幂 \(7/2\) 改为 \(3\)，系数非负。若系数为零，在一内含窄扇形中取顶角 \(\gamma<\pi/2\) 充分接近 \(\pi/2\)，使
\(\pi/\gamma<p<2+\beta\)。\(r^p\sin(\pi\theta/\gamma)\) 在小扇形中为正下解，因为 Laplace 项为 \((p^2-(\pi/\gamma)^2)r^{-2}\) 倍原函数，压倒有界势。外圆弧上真解有正下界，两直边下解为零。用小域正定性比较得 \(\sqrt\rho f\) 至少为该下解的正常数倍，与系数零时的 (S1) 矛盾。故原始双重簇中每个归一化实解在四点方位 \(0,\pi/2,\pi,3\pi/2\) 的 \(x_1x_2\) 系数为某一固定正数乘
\[
                 (A,B,-A,-B),\qquad A^2+B^2=1 .
\]
三维拉回也是此系数，因为子午估计乘以角向因子，额外角向变化在小球中是 \(O(r)\) 的相对误差。四点中必有正有负且可取一致裕量。

在 (D1) 的初始改图中可保证拉直坐标具有统一 \(C^{1,\alpha}\) 界。切线接触的截断在尺度 \(h\) 代价二阶有界。把圆展直时曲率的一阶变化 \(O(h^{-1})\) 被宽 \(O(h)\) 的法坐标抵消。取各处两片壁的带号距离与沿缝坐标作拉直图；在正交棱点其微分是正交矩阵，统一 \(C^{1,1}\) 壁图给一致小管和 \(C^{1,1}\) 距离坐标。故四处均适用 (S1)，可使改图后符号性质保持。严格说若有失败序列，取归一化室解沿域拉回的强 \(L^2\) 收敛子列，极限属原二重簇，四点系数依 (S1) 收敛，矛盾。初始的远端三个谱重调不改变这四个局部管。

对固定中央体和每个后选 \(\delta\)，还可在 cost10-light 取最终厚度时预先要求未改根的整个二维谱投影与中央体的 \(L^2\) 投影距离 \(o(1)\)（例如小于 \(\delta\) 加有限控制误差），按 receiver 的压缩 resolvent 证明即可，在全空间零延拓比较。这一选择可依赖阵列与 \(\delta\)，不需所有板阵有共同包围球。固定中央管内的系数界不变。改根时用 \(C^1\) 小映射和共同谱隙，谱投影差仍趋零。在 (F5) 阶段，新壁物理二阶界一致，因为 \(H\) 的缩放 \(C^2\) 界为 \(C\delta\)。高阶和尾项阶段可在每个固定 \(\delta\) 后把新增位移取到在物理 \(C^{1,\alpha}\) 范数任意小，见 cost10-pay §3。此时可直接用 (D5) 前的两个定义函数拉直，在棱上导数仍正交，系数满足 (S1) 的一致界，无需高阶后的统一二阶界。经过平移至对应四点，各局部 \(L^2\) 收敛由全空间谱投影估计和这些近恒等图得到。故在所选足够小参数条件下，四点主系数必变号，适用于最终室中每个归一化实本征函数。

## 3. 对实跨缝匹配的后果

在 (D1) 中室内取 \(x_1=A,\ x_2=-U\) 为一阶坐标。若实际镜像匹配，由共同外域和原壁零迹，\(\Re U_{\rm total}\) 限制到室中是非平凡的实 Dirichlet 本征函数。非平凡性来自连通自身外域上的唯一延拓及远处实平面渐近。由于真实场在自身壁上光滑，零梯度和两个零面强迫二次主项仅为 \(x_1x_2\) 的倍数；系数恰为负的整圈实压力向 \(U\) 方向导数。照 (F3)、(F4) 和 cost10-pay 在固定 \(\delta\) 的 \(C^2\) 场收敛，可使这个导数在全缝大于 \(1/2\)，因为轴上一阶切面不动，梯度为零，沿全缝直接取 \(F_{au}\) 即可。这与上节的必变号性质冲突。因而即使离开远板读数，整圈一道压力为零本身仍留有局部独立障碍。该证明没有排除压力斜率本就变号的几何，也不排除其它类型的谱簇。

**Application of the strong return.** On the fixed straight part at $P$ the transverse pressure, trace and analytic decompositions of cost10-pay §4 give exactly the input of (D24) with $D_3\le C'_B\delta^{3/2}$ and $C_E$ for the antisymmetric input bounded by $C\delta$ on the fixed smaller ball. Apply (D26), using direct-joint and its pole tests, to get (G3) with the constant of this return, uniform as $r,\delta$ decrease. This uses the same space and the same (H20), so none of the estimates on $V_x$ or the closed seam change. Choose $M$ for this enlarged constant before $\delta,r$. At fixed scales the list and its Hilbert subspace are fixed. Strong convergence for analytic inputs required in cost10-pay §5 follows from (D26) applied to differences on the smaller common complex ball, where the convergence follows from normal families and real convergence. Increase $M_0$ if necessary for visibility and to separate the prefix as in (Z1). Then (D27) at the fixed point proves all the claimed additional readings. The material is a single output of that fixed point, with the four-point sign conclusion of cost10-sign. In particular the extension has not adjusted the phase or any geometric scale as a function of the number of rows.


**Separate complex pressure constructions.**

**cost11-profile**

# 全缝复压力一　形变和三行主算子

**本组范围。** 沿用 cost10-zone 的参考几何、cost10-light 的局部逼近和 illumination、receiver 的有限板极限。先在此证明形变空间及三行导数的主部可逆，再由 cost11-field 和 cost11-real 闭合两相真实轴方程。波数 \(1\)，入射 \(e^{iz_{\rm ph}}\) 的系数为一，\(M\) 为 \(x\) 反射。沿用
\[
 X(A,U,S)=\Gamma(S)+((U-A)e_x+(U+A)n(S))/\sqrt2 ,
 \qquad A=\delta a,\quad U=\delta u,\quad S=\delta s .
\]
大写是模型物理坐标，\(S\) 的周期为 \(\ell\)，小写缩放周期 \(T=\ell/\delta\)。\(A=0\) 为当前参考壁，\(A>0\) 指向流体。可以保留 \(P=\Gamma(0)\) 的直段。以下 \(U\) 只表示坐标，真实场另用字母。

固定有限前缀的两个端点的复导数和完整室二重谱目标。可在**同一个**合法真实材料上达到
\[
          \partial_\nu \mathcal U_{\rm phys}=0\qquad \text{在整个闭缝 }\Gamma .
\]
同时交角保持正交，實压力沿 \(U\) 的导数可取大于 \(1/2\)。这里没有给出 \(P\) 的全阶实镜像行，也不要求整张外露开面解析。该方案专门处理完整缝上的复零值，不能当作等场构造。末章列出独立反检验。

## 1. 三个自由函数

固定整数 \(m=8\)，\(\beta=1/2\)。\(C^{j,\beta}\) 均指经典 Hölder 空间，长圈用最短弧长距离和上确界，长度 \(T\ge1\)。取偶光滑 \(\psi\) 支在 \((-2,2)\)，在 \([-1,1]\) 为一，非负。以 \(P_{\rho,\mu}\) 表示切向热乘子 \(e^{-\mu \rho^2 \xi^2}\)，\(\xi=2\pi k/T\)。令 \(0\le\chi\le1\) 为偶光滑频率截断，在 \(|\xi|\le1\) 为零、\(|\xi|\ge2\) 为一。置
\[
 B\in C^{m,\beta},\quad C,d\in C^{m-1,\beta},\qquad
 D=\chi(D_s)d,\qquad
 \alpha(S)=-\delta^2[(1-\chi)(D_s)d](S/\delta).
\]
这里 \(D_s\) 只标识 Fourier 乘子。物理位移及其空间内延拓为
\[
 \begin{split}
 H(a,u,s)&=\psi(\rho)\{u^2 P_{\rho,1}B(s)
                   +u^3 P_{\rho,1}C(s)+u^3 P_{\rho,2}D(s)\},
       \qquad \rho=(a^2+u^2)^{1/2},\\
 \mathfrak h(A,U,S)&=\delta^2 H(A/\delta,U/\delta,S/\delta).
                                                                    \tag{J1}
 \end{split}
\]
用 \(A\mapsto A+\mathfrak h\) 作真实拉回。位移允许任意小的正负变化，全缝位移和一阶导数为零。这里的 \(\alpha\) 只是分解试验场用的实函数，不改变任何入射。它在每个固定 \(\delta\) 只含有限频率。

\(H\) 在整个缩放管属于 \(C^{m+2,\beta}\)，并在 \(\rho>0\) 的球 \(B_{\rho/8}\) 有
\[
 \|\partial^{m+2+j}H\|_\infty+
          \rho^\beta[\partial^{m+2+j}H]_\beta\le C\rho^{\beta-j},
                   \qquad j=1,2,3.                              \tag{J2}
\]
右端省略了输入范数的线性因子。常数与长圈无关。证明可把周期热核写成实线上高斯核对周期延拓的作用。对 \(C^{k,\beta}\) 输入，在当前 \(s_0\) 减其 \(k\) 次 Taylor 多项式。余项对距 \(s_0\) 为 \(O(\rho)\) 的点求任意 \(l\) 阶空间导数，受 \(C_l\rho^{k+\beta-l}\) 控制，因为缩放核导数为高斯乘多项式，Taylor 余量可按整线距离控制。多项式经热核仍是 \((s-s_0,\rho^2)\) 的多项式，以 \(\rho\) 为一次时总次数不超过 \(k\)。乘 \(u^p,\ p=2,3\) 后次数不超过 \(k+p=m+2\)。于是有 (J2)，且轴上各阶导数可取这些 Taylor 多项式的相应系数。验证最高阶 Hölder 界时，距离小于两点到轴距离最大值的 \(1/8\) 用高一阶导数，反之比较各自投影到轴的值和轴上 Hölder 界。低阶逐次差商由同一 Taylor 估计给出。光滑固定截断不影响结论。

## 2. 四个实标量乘子

先用平半空间 leading kernel 书写归一化的形变导数，下一章核实余项。记
\[
 \begin{split}
 p_\mu(\xi)&=\frac1{2\pi}\int\!\!\int
  \frac{\psi(u)u^4 e^{-\mu u^2\xi^2-i\xi z}}{(u^2+z^2)^{3/2}}\,du\,dz,\\
 t_\mu(\xi)&=\frac1{2\pi}\int\!\!\int
  \frac{3\psi(u)u^6 e^{-\mu u^2\xi^2-i\xi z}}{(u^2+z^2)^{5/2}}\,du\,dz ,
                  \qquad \mu=1,2 .                              \tag{J3}
 \end{split}
\]
记相同符号表示其算子。则
\[
 (B,C,d)\longmapsto
 \big(p_1 C+p_2\chi d,\quad p_1 B,\quad
        t_1 C+[t_2\chi-(1-\chi)]d\big)                            \tag{J4}
\]
是从 §1 的积空间到
\(C^{m+2,\beta}\times C^{m+3,\beta}\times C^{m+2,\beta}\)
的一致同构。

证明如下。令 \(t=|\xi u|\)，对 \(z=|u|v\) 积分，两个横向核分别为正因子 \(\psi(u)|u|^2e^{-\mu t^2}/(2\pi)\) 乘
\[
       P(t)=2\int_0^\infty e^{-\lambda-t^2/(4\lambda)}d\lambda,
\qquad Q(t)=4\int_0^\infty \lambda e^{-\lambda-t^2/(4\lambda)}d\lambda .
\]
公式由 Gamma 积分和实线 Gaussian 变换得到。

\(Q/P\) 是相应概率测度下 \(\lambda\) 均值的两倍，随 \(t>0\) 严格递增。对 \(t_2>t_1\) 其密度比正比于 \(\exp[-(t_2^2-t_1^2)/(4\lambda)]\)，严格随 \(\lambda\) 增，故均值严格增长（把协方差写成两独立副本的差积即可）。对 \(\xi\ne0\)，用正测度 \(\psi(u)|u|^2 e^{-t^2}P(t)du\) 再作一次此比较，因额外因子 \(e^{-t^2}\) 严格递减，得
\[
                         t_2/p_2<t_1/p_1 .
\]
故奇行的行列式为
\(\chi(p_1t_2-p_2t_1)-(1-\chi)p_1<0\)，包括 \(\xi=0\)。仅取两个奇形变量而不加 \(\alpha\) 会在零频退化。

当 \(|\xi|\to\infty\) 用 \(u=v/|\xi|\) 换元，\(p_\mu,t_\mu\) 均为 \(|\xi|^{-3}\) 乘一个收敛到严格正常数的量，上述严格行列式不等式在极限仍成立，因为此时正测度用 \(\psi=1\)。故逆矩阵每项和 \(1/p_1\) 均至多 \(C\langle\xi\rangle^3\)。在 \(|\xi|\ge1\) 换元后逐阶求导，导数每阶多损失一负幂，逆也满足相应的阶三符号界。靠零原积分可微一次，因一阶 \(z\) 矩绝对可积，固定低频截断后各符号属于 \(H^1(\mathbb R)\)。

为明确长周期一致性，对高频作平滑二进分解。频带 \(R\asymp 2^j\) 上，阶 \(l\) 符号乘带截断的实线逆变换有 \(L^1\) 范数至多 \(C R^l\)，由缩放及两次分部积分。低频利用紧支撑 \(H^1\) 及 Cauchy–Schwarz 得同样有界，周期化不增加 \(L^1\) 范数。非整数 \(k+\beta\) 的 Hölder 范数与低频上确界加各频带 \(R^{k+\beta}\) 倍上确界的上确界等价，常数一致。一个方向在每个高频卷积中减 Taylor 多项式，用核的消矩；反向对低于两点距离倒数的部分多微分一次后求和，高于该倒数的直接求和，用带宽导数界即可，该界又由稍宽的平滑截断卷积得到。故阶 \(l=\pm3\) 对应恰好的三阶损益，证明 (J4)。乘子结论不要求输入 Fourier 多项式在原 Hölder 范数下稠密，可先在分布意义相乘，再由这些界恢复 Hölder 范数。


**cost11-field**

# 全缝复压力二　约束试验场上的无损方程

本章用 cost11-profile (J1) 的真实壁位移。目标是同时消去整圈两个压力值。若在任意非零轴压态直接微分 \(U^2 B\) 法速，常数压力项只提供一阶平滑，不能直接套 (J4)。这里把局部试验场也作为未知量，让它在**每个迭代态**都具有指定的轴消失，在完整方程中归还所有约束行。

## 1. 局部空间

在 \(0\le A\le3\delta,\ |U|\le3\delta\) 的闭周期管记
\(\mathcal X=C^{m+3,\beta}\times C^{m+4,\beta}\)，每个分量在 \(A=0\) 为零。这里用物理 Hölder 范数。记 \(\mathcal X_0\) 为满足
\[
    F_A=0,\qquad W_A=W_{AU}=W_{AA}=0 \quad(A=U=0)                \tag{K1}
\]
的闭子空间，\(\mathcal Y\) 为只要求第二分量 \(W_{AA}=0\) 在轴上成立的闭子空间。于是 \(\nabla F\) 消失一阶而 \(\nabla W\) 消失二阶，因底边零迹和 (K1) 也使所需的 \(S\) 导数为零。令 \(b_0(S)=\gamma(S)/\sqrt2\)，度量见 (D1)。在轴上齐次方程和零迹给 \(Y_{AA}+b_0Y_A=0\)。

试验场记
\[
              \mathcal V=F+i(W+\alpha F),\qquad
                        (F,W)\in\mathcal X_0 .
\]
\(\alpha\) 总用 (J1) 的低频部分，在 \(A,U\) 方向常数延拓。它没有增加入射的自由度。投影行选为 \(\mathcal Y\) 中第一分量的 \(A\) 导数和第二分量的 \(A,AU\) 导数在轴上取值，以
\(\delta^{-2},\delta^{-3},\delta^{-2}\)
分别归一化，写成 \(s=S/\delta\) 的周期函数。记此有界映射为 \(\Pi_\delta\)，目标为 (J4) 的值域。其核为 \(\mathcal X_0\)，有有界右逆。用 \(A P_{\rho,1}\) 乘轴上两个 \(A\) 导数数据，用 \(AU P_{\rho,1}\) 乘 \(AU\) 数据，再作管内固定截断即可，另乘相应的尺度因子。因为热参数为 \(\rho^2\)，\(AA\) 导数在轴上为零。正则性同 (J2)。此后任何固定阶间的物理和缩放范数换算至多耗费 \(\delta^{-1}\) 的一个固定幂。

## 2. 精确拉回式

目前取有固定棱管的中央参考体，允许远端有限控制 \(z\)，入射在本章可为固定有限代数叠加。用 \(\mathcal U^0_z\) 表示未改壁的复总场，\(R_z\) 为 cost10-light 意义的复出射零迹逆。把 (J1) 的法移位拉回，插入管外用恒等，\(K_H\) 记旧的能量减质量形式与拉回后之差。它对复试验 \(\mathcal V\) 的作用是对称实二阶散度型形式差加实质量差，支在 \(\rho<2\)。记
\[
           Y=\mathcal U^0_z+R_z K_H\mathcal V,\qquad
           Y_*=\Im Y-\alpha\Re Y .                              \tag{K2}
\]
\(Y_*\) 只需在局部管内定义。所有变量均有真实物理含义或在 (K2) 的最终等式中消去。

有如下映射性质：
\[
       (\Re Y,\ e^{A b_0(S)/2}Y_*)\in\mathcal Y.                  \tag{K3}
\]
该映射对 (J1) 的三个输入及 \((F,W)\in\mathcal X_0\) 在小形变条件下解析，对有限参数有与原族相应的光滑性。固定 \(\delta\) 即可定义在开邻域。

为核对增益，记 \(p=m+1\)。由 (J2) 和乘积求导，\(K_H\) 的系数 \(L\) 在缩放变量中属 \(C^{p,\beta}\)，并在离轴小球上满足
\[
 \|\partial^{p+j}L\|_\infty+\rho^\beta[\partial^{p+j}L]_\beta
            \le C_\delta\rho^{\beta-j},\quad j=1,2 .
\]
真实拉回仅用 \(H,DH\) 的代数运算、雅可比的逆和 (D1) 的管度量。后一度量随 \(A\) 的变化是一次式及其倒数，不需要 \(\Gamma\) 解析。上述加权范数连同全局 \(C^{p,\beta}\) 范数构成乘法代数，固定低阶导数有界，最高两阶中一次乘积至多一个因子超过 \(p\)。故小球上系数的逆以 Neumann 级数收敛，或对有界离零分母直接微分。所有差系数轴值为零，因 \(H,DH\) 在轴均为零。

若 \(Z\in C^{p+l,\beta}\) 消失到阶 \(l\)，即在轴上所有次数低于 \(l\) 的导数为零，\(l=1,2\)，则
\[
                         LZ\in C^{p+l,\beta}.                   \tag{K4}
\]
事实上 Leibniz 公式中至多 \(p\) 次微分系数的项都有该最高阶所需的 Hölder 界。若有 \(p+j\) 次落在系数上，则至多 \(l-j\) 次落在 \(Z\) 上，后者有 \(O(\rho^j)\) 界。在半径 \(\rho/8\) 的球上这一因子的 Hölder 半范数至多 \(C\rho^{j-\beta}\)，乘积最高导数为 \(O(\rho^\beta)\) 且 Hölder 半范数有界。赋轴值零后远近两点比较如 (J2)。逐阶导数确为此延拓，可相对轴取差商，或沿避开轴的平行线积分再用连续性取极限。此乘法是所述空间上有界双线性操作。

实部分量的形式作用在 \(F\) 上，其通量差 \(L\nabla F\) 经 (K4) 属 \(C^{m+2,\beta}\)，质量差项至少同阶，故局部零迹椭圆估计给 \(\Re Y\in C^{m+3,\beta}\)。对 \(Y_*\) 在局部管的强方程中，源除 \(K_H W\) 外只有 \([K_H,\alpha]F\) 与旧算子和 \(\alpha\) 对易作用在 \(\Re Y\) 上的项，符号随弱式约定。\(K_H W\) 的通量差用 \(l=2\)，属 \(C^{m+3,\beta}\)；第一对易项至多含
\(\operatorname{div}(L F\nabla\alpha)\)
和 \(L\nabla F\cdot\nabla\alpha\)，前者因 \(F\) 消失二阶、后者因 (K4) 的 \(l=1\)，均有 \(C^{m+2,\beta}\) 界。

旧算子对易项只含 \(\Re Y\) 的一阶导数，故也在此空间。由于 \(\alpha\) 带限，其所有有关固定有限阶范数都可用 \(d\) 的输入范数乘 \(\delta^{-1}\) 的固定次幂界定。故 \(Y_*\in C^{m+4,\beta}\)。局部估计可取到闭管的人工侧和顶，因为源系数消失在其邻域，反解在更大的真流体管内存在。若使用解析依赖，可先从小球的 \(H^1\) 拉回式及上述局部强式右端的收敛幂级数得到每个所需空间的收敛。这里没有让不够光滑的两个高阶量单独取导再相减。

在轴上 \(K_H\mathcal V\) 的强源为零，因差系数和试验场的一阶导均为零。两个实分量均满足 \(Y_{AA}+b_0Y_A=0\)，\(Y_*\) 也满足同一式，因为 \(\alpha\) 只依赖 \(S\)。故 (K3) 中乘指数后的第二分量 \(AA\) 导数为零。精确场的残差取
\[
        \mathscr E_{\rm fld}=( F-\Re Y,\
                      e^{A b_0(S)/2}(W-Y_*))\in\mathcal Y .        \tag{K5}
\]
若它为零，则 \(\mathcal V=Y\) 在整个管中，包含全部形式差的支撑。因此 (K2) 实际解了新域的完整复拉回问题，真实压力在整圈为零。特别地 \(\alpha\) 未在物理方程中产生附加源。

## 3. 有限次精度和尺度常数的约定

在下文中用“至多多项式损失”表示上界为 \(C\delta^{-q}\)，其中 \(q\) 是仅由本证明的固定正则阶数和有限次操作确定的有限数，**独立于**局部近似所取的任意精度阶 \(N_0\)。\(C\) 可依赖先选定的 \(N_0\)。说明 (K3)–(K5) 的范数和所需前两次导数确实具有这种界。

(D1) 的所有需要坐标图在固定中央体上平滑有界，\(\delta\) 缩放每次微分只花一幂，固定阶的 Hölder 半范数至多另花一幂。\(1-\chi\) 及热乘子用 (J2) 的有限阶估计，(K4) 在统一缩放小盒内有固定常数。反解先用固定中央体及其远处小控制下的一致变分逆，再在管中覆盖半径为 \(\delta/10\) 的球和半球作固定阶 Schauder 估计，缩回花费固定幂。两不同小盒上的 Hölder 商若未落入同一较大图，直接用上确界及 \(O(\delta^{-\beta})\)。二次参数导数重复至多两次相同估计。输入只在固定阶单位球附近考虑，若需把形变拉回系数范数取得足够小，仅须把形变参数球缩至某一固定 \(\delta\) 幂。对有限谱目标取固定隔离轮廓，质量归一化空间由有限 Gram 逆平方根确定，逐次微分至二阶同样只涉及上述固定次数的操作。后文会在中央代数模型上作定量反演，实际有限板和加厚只在已固定正 \(\delta\) 后作 \(C^1\) 小扰动。


**cost11-real**

# 全缝复压力三　真实线性化、有限谱与不动点

用 (J1)–(J4)、(K1)–(K5) 的空间和曲线控制。记 \(\mathscr Z\) 为**新室完整二重簇的三项矩阵误差**和 (K2) 的 \(Y\) 在指定互异有限端点的复镜面导数。测点离所有拉回支撑有固定距离。只在真实解处将其解释为新域物理量。下面证明联合方程
\[
                     \mathscr E_{\rm fld}=0,\qquad \mathscr Z=0. \tag{L1}
\]
在零位移参考体上，旧坐标 \(z\) 只包括相应的未变形三项谱误差和端点读数，不另包含 \(P\) 的压力。故 \(H=0\) 时 \(\mathscr Z=z\)。

## 1. 代数中心和大精度参数

初始几何选 cost10-zone §1 的固定中央 \(C\)，其原始室准确二重。先在中心接收体的代数照射模型上工作，原平面波加有限个辅助平面响应，按 cost10-light §2 和 illumination 的步骤取定活动移位列及三处谱控制。活动方向和相位导数的矩阵在 \(\delta\) 前固定。现在两相局部目标形式 Cauchy 数据为
\[
          F_*=W_*=0,\qquad (F_*)_A=U,\qquad (W_*)_A=U^2
                         \quad(A=0).                            \tag{L2}
\]
用 cost10-light §1 的高阶 Taylor 多项式作为 \(F_*, W_*\)，并非任意延续所得的真实解。它们在 (K1) 的空间内，因 \(U^2\) 的零值和一阶零值使轴上的 \(AA,AU\) 导数为零。取任意高精度整数 \(N_0\)，使它们的方程残差在 \(9\delta\) 半管至 40 阶为 \(O(\delta^{N_0})\)，且在 \(A\) 上有至少 \(N_0\) 阶的消失，所说消失也可要求在 40 次固定微分之后保持。实现方法是多取有限阶 Taylor 项。先用零边误差方程改为局部真解，再 Runge 逼近该真解，取误差时预留足够幂次，从而
\[
      \|\mathcal U^0_0-(F_*+iW_*)\|_{C^{30}(6\delta\text{ 管})}
                           \le C_{N_0}\delta^{N_0}.               \tag{L3}
\]
同时代数中心处的有限端点读数精确为零，保谱片附近按 cost10-light 取到同一精度的零场。要用后者保证远处谱控制运动不把未控制的代数叠加大振幅传回工作管。有限活动列的变化和前两次导数在工作管一致有界。第二次导数同 cost10-light 的第一次：拉回中央移动片，原场的变化只由固定分离片的有界场驱动，形式再微分一次，移动片与工作管仍分离。故 (K5) 的残差在
\((F,W)=(F_*,W_*),\ B=C=d=z=0\)
为 \(O(\delta^{N_0})\)，(L1) 的有限部分为零。这里 \(C=0\) 表示第三节会用的奇控制函数取零，不是中央体为空。

## 2. 对试验局部场的真实形变导数

在此中心，(K5) 对 \((F,W)\) 的导数为
\[
            (f,w)\longmapsto(f,e^{A b_0/2}w).
\]
这是 \(\mathcal X_0\) 到 \(\ker\Pi_\delta\) 的同构，因为 \(K_0=0\)（这里指零位移的形式差）。\(\mathscr Z\) 在这两列的导数为零。故只需核对三条轴行和有限行对 \((B,C,d,z)\) 的方阵。

沿形变方向 \(h=\mathfrak h\) 记 \(T=F_*+iW_*\)，\(q_*=U+iU^2\) 在支撑上。则 (K2) 的形导满足
\[
        \dot Y=h\,\partial_A T-P_C(h|_{A=0}\,q_*)+\mathcal E_h.   \tag{L4}
\]
对三个轴行和有限点，误差算子范数为 \(O(\delta^{N_0-q})\)，其中 \(q\) 有 (K5) 后约定的有限不依赖 \(N_0\) 的上界。确实，若真局部场的方程残差为 \(f\)，将其合成 \(A\mapsto A+\tau h\)，微分拉回强式的密度形式，除去 \(h\partial_A T\) 的旧强式外只有旧形式系数的微分和
\(\operatorname{div}(f h\,\nu)\)
一项，其中 \(\nu=\partial_A X\)。把微分后的形式移项，\(R_C\dot K_h T\) 与 \(h\partial_A T\) 之差在边上值为 \(-h q_*\)，体源至多为该散度，故得 (L4)。这只在 \(h\) 支撑及其邻域用到 \(T\)；\(h\partial_A T\) 以零延伸。即使 \(h\) 本身仅有 \(C^{m+2,\beta}\)，\(f\) 高阶消失，按 (J2) 和 (K4) 同样的乘法证明可在 \(C^{m+3,\beta}\) 控制 \(fh\) 且保留 \(\delta^{N_0}\) 至固定幂损失的界。所得误差在两相都到 \(C^{m+4,\beta}\) 足够。注意这是试验空间中从局部形式中心作的导数，不把实际有限逼近后尚非零的 \(q^0(0,S)\) 当成零。

在轴上 \(h\partial_A T\) 的 \(A,AU\) 两导数为零，因 \(h\) 有 \(U^2\) 因子。指数归一化对 \(A,AU\) 两行也没有作用。由 \(Y_*=\Im Y-\alpha\Re Y\) 在第三行产生的附加项为 \(- (1-\chi)d\) 加 (L3) 的小误差：在 (K5) 中其符号为正的 \(\dot\alpha\)，而 \(\delta^{-2}\dot\alpha=-(1-\chi)d\)，旧 \(\partial_{AU}\Re Y\) 为一加小误差。第二行同类项只乘旧轴上实压力值，因此仅为小误差。

## 3. 轴行算子范数

在两相的 \(P_C\) 项中，先用 \(\Re\partial_\nu P_C\) 的实核。由 cost10-zone (D2) 主部是
\[
                 \frac1{2\pi (U^2+(S-S')^2)^{3/2}},
\quad            \frac{3U}{2\pi (U^2+(S-S')^2)^{5/2}}
\]
分别用于法导和 \(U\) 方向的法导导数。后一个式子的源坐标为 \(U\)，观测点在零；余项比前式多损失一幂距离，即 \(O(D^{-3})\)。其证明就是对 (D2) 的观测点再求一次 \(U\) 导数：距离平方的导数为 \(-2U+O(D^2)\)，双层核的次阶项、组合层修正和同时移位估计均多损失至多一幂。同样可以把主核按周期化使用。三阶消失数据用于法导，四阶消失用于混合导，可直接用普通核积分，近点截断验证与 cost9-ring §1 相同（多一次导数有多一阶消失抵消）。

缩放后壁值 \(h q_*\) 的实部为 \(\delta^3 u H(0,u,s')\)，虚部为 \(\delta^4u^2 H(0,u,s')\)。面积贡献 \(\delta^2\)，两个核分别 \(\delta^{-3},\delta^{-4}\)。故 \(\Pi_\delta\) 的归一化后恰好 (J3) 的三个输出，奇被积项在实线 \(u\) 上相消；再加 §2 的低频项，合为 (J4)。没有丢弃实际墙不同位置的相对位移。

给出余项到相应 Hölder 空间的核对。令 \(p\) 表示输入的 \(u\) 幂，\(j\) 为输出比输入多的整数导数。归一化余核对 \(i\le j\) 次输出微分和任意需要的固定次同时平移微分，由 (D2) 界为
\[
                 C\delta (u^2+|s-s'|_T^2)^{-(e+i)/2}.
\]
在前两行 \(e=2\)，第三行 \(e=3\)。表内给出 \((p,j)\)：
\[
\begin{array}{c|cc}
        & B & C,D\\ \hline
 F_A    &(3,2)&(4,3)\\
 W_A    &(4,3)&(5,4)\\
 W_{AU} &(4,2)&(5,3).
\end{array}
\]
每组均有 \(p-e-j\ge-1\)，所以在 \((u,s-s')\) 二维积分中最坏小距离代价可积，远区亦可积。先用 \(j\) 次输出导数，其余改用 \(s'=s-z\) 后作共同平移导数及输入导数。Hölder 差商也用共同平移，核因有再一阶共同平移界而可直接估计。热平滑和输入微分、平移交换，在上确界及 Hölder 半范数均为压缩。近点截断后求导的误差与 (D3) 同理趋零。因此各余项算子范数为 \(O(\delta)\)，包括 (J4) 中主项为零的各个交叉项。

还需检查 \(\Im\partial_\nu P_C\) 的相间耦合。对实数据 \(g\)，\(P_Cg\) 在固定远球的各个需要导数由 \(C\|g\|_{L^1}\) 控制，因核分离。其虚部在壁上零迹，外球剩余出射强迫同阶，因此固定中央逆和零迹估计给出 \(\Im P_Cg\) 在工作壁上的每个固定阶界 \(C_j\|g\|_{L^1}\)。\(h q_*\) 在支撑上的物理 \(L^1\) 范数 \(O(\delta^4)\)。故经最坏 \(\delta^{-3}\) 的归一化和长圈 Hölder 范数，仍只有 \(O(\delta)\)。这里使用上确界与空间 Hölder 半范数，未损失长圈长度。因此
\[
             \Pi_\delta D_{B,C,d}\mathscr E_{\rm fld}
                   =\text{(J4)}+O(\delta)+O(\delta^{N_0-q}).       \tag{L5}
\]

## 4. 有限行的同时消元

\(\partial_z\mathscr Z=I\)，而 \(\Pi_\delta\partial_z\mathscr E_{\rm fld}\) 至多 \(C\delta^{-3}\)，见 §1 的活动列及分离控制估计。对各个分离流体端点，(L4) 给
\(\partial_{B,C,d}\mathscr Z=O(\delta^4)+O(\delta^{N_0-q})\)
的相应分量，仍用 \(L^1\) 的核界。对室矩阵需好于 \(O(\delta^3)\)，如下核对。

在中央体右角棱的固定小四分球中，对任一归一化室模，(S1) 及其证明给
\(\|\varphi\|_{L^2(D_r)}\le C r^{7/2}\)。
此处 (S1) 只用局部齐次正交拉直估计，见 cost10-sign §1，不用任何符号论断。也可直接重复其四分球调和比较。局部系数因 (D1) 平滑一致，密度与欧氏体积可比。Caccioppoli 给半径缩一半后梯度 \(L^2\) 界 \(C r^{5/2}\)。用 \(O(\delta^{-1})\) 个这样的球覆盖工作管，得
\[
           \|\varphi\|_{H^1(T_{c\delta})}\le C\delta^2 .
\]
形变引起的两定义函数拉回微分差至多 \(C\delta\) 乘 (J1) 的输入范数，支在此管。由准确二重谱的形式一阶变分，室能量矩阵的形导至多 \(C\delta^5\)。只在中央体的代数中心作此估计。

于是用有限方阵消去 \(z\) 时，(L5) 的扰动至多再加 \(O(\delta)+O(\delta^{N_0-q-3})\)，依 (J4) 仍可逆。用 \(\Pi_\delta\) 的有界提升先处理轴行，再用 §2 的约束场同构处理其余函数分量，就得到 (L1) 联合导数为同构。其逆至多有 §1 所述的多项式损失，因除明确列出的逆之外只用有限个固定阶有界算子及尺度转换。

## 5. 非线性方程与转回唯一入射

为明确选择次序，把 §§1–4 及 cost11-field 里的有限幂上界统取某个整数 \(Q\ge2\)，增大使以下各项都成立（每项均只需求前两次微分）。

* 所需小参数、图和场邻域含半径 \(c_{N_0}\delta^Q\) 的球。
* 在该球上二阶微分和中心导数的逆均有界于 \(C_{N_0}\delta^{-Q}\)，所有先前的残差次幂损失均不大于 \(Q\)。
* 在此球上真实壁嵌入、横截角和正体积差保持，且 \(P\) 处及整圈实压力横导数的连续评价在这些范数受相同类型的有限幂控制。

这些估计中的 \(Q\) 与目标精度 \(N_0\) 无关，理由是 (K5) 后的尺度说明、(J4) 的统一逆和固定中央支撑上的二阶参数界；提高 \(N_0\) 时只多取Taylor 项，需估计的 Hölder 范数次数不变。若把 \(\beta\) 换成 \(1/4\)，以上所有估计也成立，统取同一个 \(Q\)。现在选 \(N_0>10Q+20\)，最后选充分小的 \(\delta\)。以中心导数的逆为预条件，减去 (L1) 左端的迭代在半径 \(\delta^{3Q+2}\) 球上导数范数小于 \(1/4\)，中心缺陷小于半径四分之一。故有正规小解。还可以保留小半径内各点的相同导数裕量，便于逼近。由此没有把大振幅代数场的非局部范数吸收入需要在选 \(\delta\) 前受控的某个常数。

现在固定 \(\delta>0\)，将代数照射模型换为实际有限板，最后正厚连管。用 illumination 选有限方向和实际移位组，先取足够近的方向，再取足够远的阵列。最后用 receiver 在不动工作管的条件下加厚。仅需 (L1) 和一阶导数在上述小球上作严于预留裕量的近似。以下说明这种近似为何对无限维列也成立。

1. 未变形场、有限控制变化及其规定流体读数的逼近由 cost10-light §3 第 1 项同一论证给出，这里只改变局部目标和删去一个旧有限读数。始终使用原有限参数的同一小盒；可先把物理坐标拉回该盒，不要求实际未改域在近似前有严格零点。
2. (K2) 的源是同一固定管中的形式源。理想阵列与中央体之差在此管和分离流体点上齐次，在壁上零迹。cost10-light §3 第 2 项证明中的阵列反馈随距离消失，故局部差算子在所有需要的有限光滑范数趋零。加厚到理想阵列的差亦如此，见该节的任意弱收敛单位输入论证，包含一次有限参数导数。因此 (K2) 及 (K5) 在两个 Hölder 指数上的映射和导数都可任意接近。所有管中几何系数及 (K1) 约束在更换阵列时完全不变。
3. 对室的变化，固定的有限理想盘和零粗细管在室中只改变一个零体积集的外加部分，移位控制在中央室上不动。加厚时的范数谱投影及导数收敛用 receiver 的证明。要在本小球的全部 \(H\) 上一致，只须注意 (J2) 使这些图和单位方向在 \(C^1\) 中相对紧，且始终在固定棱管内。用 (D5) 前的定义函数拉回，变化的形式系数及其一次方向导数对 \(C^1\) 收敛连续，体积和质量一致可比。任取图和单位方向的收敛子列，原零延拓、强恢复和能量恒等式证明适用于收敛的形式及其导数，给相应的 resolvent 与一阶导数的范数收敛，故为一致近似。标架取投影相同的中央基准向量及 Gram 归一化。

以上顺序是先固定所有代数参数及工作宽度，再选阵列和厚度，独立于以后函数空间的任何截断次数。同一收缩遂在合法正厚材料上有正规零点。两种 Hölder 指数上均可保持裕量，且较强范数球包含的解在较弱范数时也近同一中心，必要时在较弱空间取固定倍半径。

## 6. 光滑性和真实读数

还需排除只得到有限正则性。将 \(s\) 平移 \(\tau\) 后共轭整个方程。在工作管由 \(S\mapsto S+\delta\tau\) 实现，再在更大不动管中用平滑截断回到恒等，对室和两片壁采用关于 \(A,U\) 对称的截断，保持两片参考壁和反射。测点和外球不动。三个位移乘子与平移交换；轴约束 (K1)、\(\mathcal Y\) 也保持。联合方程的共轭算子对于 \(\tau\) 在较弱 \(\beta=1/4\) 空间光滑：在变分式中把解和参数输入一起拉回后，变化只出现在光滑的固定几何、度量、基准投影、局部固定场及有限控制上，未对未知的有限正则函数求额外平移导数。谱投影基准向量可从一开始用两个光滑紧支中央向量作种子投影，投影独立性由对原簇基的 \(L^2\) 逼近保证，故平移这些种子也光滑。所有拉回式仍用 (K4) 的同样乘积，系数随平移的任意固定阶导数保持其条件。因拉回的共轭方程是在原方程输入上先作逆平移、输出上再正平移，所以原解的平移必是其解。该平移轨道从 \(1/2\) 指数连续进入 \(1/4\) 指数，避免在同一个大 Hölder 空间误用平移强连续性。由弱空间上可逆的一阶导数、隐函数定理和局部唯一性，平移轨道在弱空间中光滑。故 \(B,C,d\) 有所有阶周向导数。(J2) 的证明逐阶给出真实位移的 \(C^\infty\) 性。

在此零点，(K2) 的支撑上有 \(\mathcal V=Y\)，完整变分式就是实际新域在唯一初始平面波下的复散射方程。撤回变形得到实际总场。其壁值为零。在 \(\Gamma\) 上由 (K1) 有
\[
          \partial_A \mathcal V=F_A+i(W_A+\alpha F_A)=0 .
\]
形变的一阶微分在缝上为恒等，故整圈真实复压力恰为零。实部的 \(\partial_{AU}\) 值在整圈大于 \(1/2\)：在中心为一，小解在物理 \(C^2\) 中可任意近，二阶坐标变化中乘以梯度的项因零梯度消失。由 \(\mathscr Z=0\)，实际完整室是严格的双重谱，所有指定有限端点是复读数零点。室的全谱隔离、横截拓扑和合法性由预留开裕量保证。任意预定 \(k,d\) 按 sharp-close 的刚性旋转和尺度复位恢复。

**反检验。** 这里的两相实际缝压值已经都为零，但下一阶实压力的沿壁横导数在整圈同号。可保留 cost10-sign §2 的四点变号限制：对未改中央室先取四点严格余量；新室微分扰动趋零，局部 \(C^{1,\alpha}\) 界由 (J2) 给出，加厚后可再把完整簇的零延拓投影取到任意接近改形中央室。故该条件仍排除本族的真实镜像等场。另仅凭有限端点和整圈零值不推出任何一个实镜像行的无限阶消失。本组结论是两相的整圈压力检查可以在同一实际单体内精确实现。


# A prescribed winding of the transverse complex pressure slope

This refinement is for the complete physical seam calculation of cost11. It addresses the sign obstruction of cost10-sign on that receiver. It still has an explicit independent failure of the second sheet, identified below. Model frequency one, incident coefficient one, fixed mirror $M$. We do not use a moving projection in the mirror observations.

## 1. Claim and order of choice

Keep the cost10-zone tube and chosen smooth closed seam $\Gamma$ of length $\ell$. Let $p_0(S)$ be any fixed smooth map from the seam circle to the unit circle in $\mathbb C$, of **any degree**. There is no assumption of a periodic real lift. Keep the receiver and the full spectral controls of cost11. Prescribe the same finite prefix, both complex endpoints, and an accuracy $\epsilon_0>0$.

One can take a sufficiently large fixed real $G>0$ and a single physical body with all of the following properties:
* The closed seam is the specified one, with the right angle intact everywhere, on the same topological configuration of legal complete walls and connected difference room. The room at level one has multiplicity exactly two in its full real Dirichlet space. The finite endpoint equations are exact.
* Its **complex** pressure $q=\partial_\nu\mathcal U_{\rm phys}$ vanishes along the entire closed seam. In the graph chart with $U$ the physical signed transverse variable of cost10-zone and $S$ physical arclength on the seam,
$$
       \left\|\partial_U q(0,\cdot)-p_0\right\|_{C^1}<\epsilon_0,
       \qquad
       \left\|\tfrac12\partial_U^2 q(0,\cdot)-iG p_0\right\|_{C^0}
               <\epsilon_0 .                                    \tag{TW1}
$$
  In particular for small enough accuracy the transverse slope is nowhere zero and has the prescribed winding. For a degree one uniform rotation every constant real projection of the slope takes both signs. The four-point **common sign** contradiction is then unavailable.
* The complex far fields of this body and its reflection are different. This follows already from the second coefficient in (TW1) without appeal to a plate. No claim is made of all real mirror rows on this new body.

The sign test is not asserted to be the only spectral constraint. This result removes the constant-sign hypothesis in the construction for the complete seam pressure. It does not assert that the slopes agree exactly with the coefficients of a room eigenbasis. The prescribed map is fixed before $G$, the tube width $\delta$, the approximation accuracy and the actual finite array are chosen.

## 2. Local coordinates only

Set the desired **physical** pressure of the local comparison solution to
$$
                   p_0(S)(U+iG U^2) .                           \tag{TW2}
$$
The solution itself has zero trace. The formal transverse Cauchy polynomial and the exact small-tube Dirichlet repair of cost10-light give this local solution to the same arbitrary fixed order of accuracy, with bounded derivatives through every prescribed finite order. Use the Runge approximation, spectral coordinates, fixed finite correction columns and reserved opposite pairs of cost11 with this local solution in place of its original one. The constants for the local data may depend on $p_0,G$. The frequency and unique physical incident term were not changed by that choice of comparison solution. At the end one uses the same finite real plate realization.

In (K1)–(K5) use
$$
  \mathcal V=p_0(S)[F+i(W+\alpha F)],\qquad
  Y_{\rm rot}=\overline{p_0(S)}\,Y,\qquad
  \alpha=-G\delta^2(1-\chi)(D_s)d,
$$
and in the field output replace $\Re Y$ and $Y_*$ by $\Re Y_{\rm rot}$ and $\Im Y_{\rm rot}-\alpha\Re Y_{\rm rot}$. Here $Y$ itself is still the unrotated complex field in (K2) with the indicated trial $\mathcal V$. Apply the rotation only inside the tube. In particular no extension of a degree-one map to a disk or to the whole exterior is used. The support of the form difference lies strictly inside the tube apart from the actual wall. Divide the normalized second and third axis rows also by $G$. This is a fixed isomorphism on those two output spaces.

We check (K3) for this change. In the tube the original equation and the form difference have scalar real principal parts acting on complex components. Conjugation by $p_0$ introduces only commutators of order at most one. For the form difference with coefficients $L$ these terms are linear combinations, with smooth multipliers, of $\operatorname{div}(L \mathcal Z\nabla p_0)$, $L\nabla\mathcal Z\cdot\nabla p_0$ and terms of order zero, where $\mathcal Z=F+i(W+\alpha F)$. By (K1), $\mathcal Z$ vanishes to second order and its gradient to first order along the seam. The multiplication estimate (K4) thus puts the commutator source in $C^{m+2,\beta}$. Commuting the unperturbed smooth operator costs one derivative of $Y$, already in $C^{m+3,\beta}$ by the first regularity step for both components. The improved $C^{m+4,\beta}$ bound for the second projected component follows as in (K3). The source is still zero on the seam. Because $p_0$ depends on $S$ only and $Y$ has zero bottom trace, the same $AA$ relation and the exponential factor of (K3) still apply. The new bounded factors and their derivatives preserve the finite-power losses allowed in $\delta$. When the field equation vanishes, multiplication back by $p_0$ gives $\mathcal V=Y$ on the full tube. All exterior Cauchy data and the far field are evaluated in the original unrotated coordinates.


## 3. Quantitative inverse

Use the perpendicular coordinates of (D1); write $z=s'-s$ using a shortest lift for local estimates. In the differentiated equation (L4) the multiplier of the boundary datum $h$ is (TW2) at $S'$. For the real DN kernel in the two rotated components use
$$
 c+i b=\overline{p_0(\delta s)}p_0(\delta s'),\qquad
 \sigma(S)=\Im[\overline{p_0(S)}p_0'(S)] .
$$
Use the real kernels $k_0=(u^2+z^2)^{-3/2}/(2\pi)$, $k_1=3u(u^2+z^2)^{-5/2}/(2\pi)$ in the normalized coordinates. Thus in row 1 with $k_0$ replace the multiplier $u$ of $H$ by
$$
                  c u-G\delta b u^2,
$$
and in rows 2,3 with $k_0,k_1$ replace $u^2$ by
$$
                   c u^2 + b u/(G\delta).
$$
The additional third row from the low frequencies of $\dot\alpha$ is unchanged with the new normalization. At order three in the input jet to the last kernel the relative imaginary part of the real-kernel datum vanishes because $b=0$ on the diagonal. Thus the extra derivative uses a fourth-order vanishing exactly as in (L4)–(L5). One can justify this at each observation point by holding its rotation fixed when differentiating transversely. The $A$ and $AU$ derivatives of $h\partial_A T$ still have zero axis values. For the imaginary part of the outgoing DN kernel, before any rotation use the actual physical $L^1$ bound $O_G(\delta^4)$ in (L5); the same argument with the output multipliers gives $O_G(\delta)$ after normalization.

Here are details bounding the displayed changes to (J4). For the full periodic leading kernels unfold to the real $z$ line. The potentially large term is
$$
                  (\sigma(\delta s)/G)\, z u H k_i .
$$
Without the smooth prefactor this gives a uniformly bounded map into the corresponding row spaces. Indeed for each $H$ input with power $u^l$, $l=2,3$, the convolution symbol is the integral of
$z u^{l+1} \psi(u) k_i e^{-\mu u^2\xi^2+i\xi z}$.
On $|\xi|\ge1$, scaling $u,z$ by $1/|\xi|$ gives order $-(l+1-i)$ with the corresponding derivative bounds, since $\int |z k_i|\,dz\le C |u|^{-1-i}$ and differentiation after the scaling only affects the prefactor and cutoff. At low frequency one may compose a fixed smooth cutoff with the finite measure convolution itself, obtained by integrating tangential heat kernels against the absolutely integrable weights. Its low-frequency localized derivatives have bounded $L^1$ norm of any fixed order. The dyadic proof of (J4) now applies, including for the composed $\chi$. Multiplication by the prefactor costs at most $C(p_0)/G$.

The remaining leading-kernel changes cost $O_{G,p_0}(\delta(1+|\log\delta|))$. To verify it, allow any fixed number of simultaneous tangential shifts in scaled coordinates. For $|z|\le1/\delta$ use
$$
 |c-1|+|b|\le C\delta |z|,\qquad
 |b/\delta-\sigma(\delta s)z|\le C\delta |z|^2 .
$$
After $j$ derivatives in the output at fixed input, the same bounds hold with $|z|^a$ changed to $|z|^{a-j}$ on this range, by Taylor's formula and ordinary differentiation. Near zero, compared with the unmodified table in (L5), each coefficient change therefore gives an extra distance power (for the last change, $z^2 u$ replaces $u^2$). Consequently the worst singularity after the required extra derivatives is $C_G\delta (u^2+z^2)^{-1/2}$, integrable. For $1<|z|\le1/\delta$ with $|u|\le2$, the worst tail is $C_G\delta/|z|$. For $|z|>1/\delta$, the changes and required derivatives are bounded by $C_G(1+|z|)$ after removing the $u$ factors; integration against the kernel costs $O_G(\delta)$. As in (L5), all remaining derivatives and the Hölder comparison use simultaneous translation, and the heat kernels are contractions.

For the scaled remainder in (D2) and its transverse derivative one works on the circle itself. In the old estimates only the term with $b/\delta$ in place of one $u$ requires comment. Its derivatives satisfy the corresponding $C|z|^{1-j}$ bounds up to the fixed half period, with constants depending on $\ell,p_0$. This preserves the integrable local order and gives at worst the same logarithm in the far integral, since the $k_0$ remainder has decay $C\delta/|z|^2$. These are operator estimates, independent of the number of frequencies.

Therefore the projected differential equals (J4) up to
$$
    C(p_0)/G+C_{G,p_0}\delta(1+|\log\delta|)
                 +C_{G,p_0,N_0}\delta^{N_0-q}.
$$
The Schur correction from the finite rows obeys (L5) §4, since the physical boundary products are still $O_G(\delta^4)$ in $L^1$ and the room calculation is unchanged. First fix $G$ large enough for the term independent of $\delta$ to cost less than a quarter of the reciprocal inverse bound in (J4). The rest is small with the original choice order. The trial-field differential on $\ker\Pi_\delta$ and the lifting used there are unchanged. The proof after (L5), with $p_0$ among the fixed translated coefficients, now gives a true smooth finite body. Its local field and graph are arbitrarily close in physical $C^3$ to the comparison jet and the reference wall. On the wall the normal derivative of a zero-trace field is its graph-coordinate $A$ derivative times a smooth metric factor equal to one on the seam; the shape pullback is also arbitrarily close in $C^3$ to the identity. This gives (TW1), including the indicated tangential derivative. In particular the degree is preserved by a nonvanishing straight-line interpolation of the slopes.

## 4. The independent obstruction

Suppose the far fields agree. The physical exterior field then agrees with its reflection on the common exterior. At every seam point the full Taylor series is invariant under $A\leftrightarrow U$, by smooth one-sided differentiation from the visible sector. Write the wall as $A=\beta(S)U^2+O(U^3)$. The field is zero there and has zero gradient on the seam. Its expansion through transverse order three is
$$
 h A U+d(A^3+U^3)+e(A^2U+AU^2),\qquad d=-\beta h.
$$
Indeed there are no pure squares by the wall and symmetry. In the metric (D1), the coefficient of $A+U$ in the equation now gives $6d+2e+b_0 h=0$; all tangential terms are of order at least two. Thus $e=(3\beta-b_0/2)h$. Graph normalization of the normal derivative contributes a factor $1+O(U^2)$, and substituting the graph into the $A$ derivative yields $q=hU+eU^2+O(U^3)$. Consequently
$$
          \Im\!\left(\overline{\partial_U q}\,
                               \tfrac12\partial_U^2 q\right)=0
                             \quad\text{on }\Gamma .              \tag{TW3}
$$
But (TW1), with the approximation as accurate as necessary for fixed $G$, makes this expression strictly positive at every seam point. This is independent of any condition at a far plate or any choice of real projection. In particular the preceding winding construction alone cannot give a match.


Use AGENTS.md to verify the above proof for the statement.