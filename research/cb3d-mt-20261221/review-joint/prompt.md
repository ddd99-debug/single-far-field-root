Run_id: 20261221T045749Z_1f2916b1ff8f. Statement: Use the physical three-dimensional Dirichlet problem at wave number one with the single coefficient-one plane $p=e^{iz}$. A legal material $A$ is a nonempty bounded path-connected open set with compact connected one-sided smooth embedded complete boundary and connected exterior $G_A=\mathbb R^3\setminus\overline A$. Its total $U_A$ solves $(\Delta+1)U_A=0$ in $G_A$, with zero trace and $U_A-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\omega)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$ and $L_A=\Re\partial_x U_A$. For a marked point $P=(0,0,b)$ set
$$
 t=z-b,\quad a=(t-x)/\sqrt2,\quad Y=(u,s)=((t+x)/\sqrt2,y),\quad
 \lambda_m=\frac{\pi}{12(m+1)},\quad
 e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,\quad
 \alpha_m=\frac{\pi}{2\arcsin(\cos\lambda_m/\sqrt2)} .
$$
For every $j=2^m(2l-1)$, $l\ge1$, the two sample points are $X_j^v=P+(D+(2j+v)^{1/3})^{-1}e_m$, $v=0,1$.

Use $\gamma_m=\sin\lambda_m$. For any fixed $\lambda>1$, finite $N\ge0$ and finite integer $l\ge1$, there are fixed $b,D>0$, a sufficiently large fixed integer $M_0$, a sufficiently small fixed $r>0$ and **one** legal $A$ as follows. Form $\mathcal J_m$ by taking all integers $n\ge\exp(\max\{M_0^2,m^{5/4}\})$ and rounding
$$
       \tfrac12(\sqrt n/(r\gamma_m)-D)^3
$$
to the nearest positive index of progression $m$ (smaller in ties). The wall, field, room and independent checks satisfy the following statements.

The walls of $A,MA$ meet at right angles on a single smooth seam through $P$, their symmetric difference has positive volume, their common exterior is connected and the connected room $MA\setminus\overline A$ has a Dirichlet level at one of real multiplicity exactly two in its full space. The wall near $P$ is $a=H(Y)$ with fluid above it. It is analytic off $P$, its Taylor graph at $P$ is zero, and
$$
       |H(Y)|\le C\exp[-c/(|Y|\log^\lambda(e+|Y|^{-1}))].
$$
The true normal derivative into the fluid has first jet $(1+i)u$ and real quadratic part zero in the chart. The fluid-side $\partial_t^i\partial_s^l\partial_x\Re U_A(P)$ vanish for all $i,l\ge0$. The mirror segments $P+\tau(\cos\theta\,e_z+\sin\theta\,e_y)$, $0<\tau\le(D+1)^{-1}$, $0\le\theta\le\pi/12$, are in the common exterior and $L_A>1/2$ throughout their outer arc $\tau=(D+1)^{-1}$. For $j\le N$ the full complex derivative $\partial_x U_A(X_j^0)$ is zero. At an exposed reflected wall point in $G_A$, $|U_A|>1/2$. The complete far fields of $A,MA$ are different.

For every $m$ and every $j\in\mathcal J_m$ we have $L_A(X_j^0)=L_A(X_j^1)=0$. The other phase has
$$
       \partial_x\Im U_A(P+t e_z+s e_y)=t^{2l}/\sqrt2+O((|t|+|s|)^{2l+1})
$$
in the visible angular interval $0\le\theta\le\pi/12$. All these conclusions refer to the same material, fixed before counting:
$$
 \begin{aligned}
 W_m&=\sum_{j\in\mathcal J_m} j^{-\alpha_m/3},&
 0&<\inf_m W_m\le\sup_m W_m<\infty,&
 \lim_{m\to\infty}W_m&=2^{-1/3}\pi r^2,\\
 \#(\mathcal J_m\cap [1,H_1])&\sim 2^{2/3}(r\gamma_m)^2 H_1^{2/3}
                       &&(H_1\to\infty,\ m\ \text{fixed}).
 \end{aligned}
$$
In particular the squared sample radii have divergent sum on each ray. Define $V=\Re(U_A-U_A\circ M)$. For every compact $K\subset\{t>|x|\}$ with nonempty interior, in displacement coordinates,
$$
 \exp(-C_K/h^2)\le \sup_{X\in K}|V(P+hX)|\le C_K\exp(-c_K/h^2)
$$
for all sufficiently small $h>0$, with positive constants. The same holds for $L_A$ on every compact set with interior in the mirror half-plane $t>0$, and the upper bounds hold for all fixed physical derivatives (of the mirror reading along that plane), with possibly different constants.

Also prove the general obstruction of cost6-singular (J12), including weak successful pairs and counting multiple zeros as specified there. For **any** nonmatching physical pair $A,MA$ with the given right-angle tangent at a visible crossing, each fixed real projection has finite limsup of the separate critical weights $W_m^\#$ as $m\to\infty$ and each nonzero central angular Taylor coefficient has singular parameter at least $2^{1/3}\limsup W_m^\#$. In particular for the construction and its real projection the latter bound gives at least $2\pi r^2$. Prove also the lower bound (C1) and its mirror version at arbitrary transverse mirror openings with the corresponding exponent. No common compact family across choices of $N,l$ is asserted. The construction is a theorem on true simultaneous interpolation and sharp interior decay, with unequal far fields.
. Proof:
# theorem thm:simultaneous-critical-mass

## statement
Use the physical three-dimensional Dirichlet problem at wave number one with the single coefficient-one plane $p=e^{iz}$. A legal material $A$ is a nonempty bounded path-connected open set with compact connected one-sided smooth embedded complete boundary and connected exterior $G_A=\mathbb R^3\setminus\overline A$. Its total $U_A$ solves $(\Delta+1)U_A=0$ in $G_A$, with zero trace and $U_A-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\omega)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$ and $L_A=\Re\partial_x U_A$. For a marked point $P=(0,0,b)$ set
$$
 t=z-b,\quad a=(t-x)/\sqrt2,\quad Y=(u,s)=((t+x)/\sqrt2,y),\quad
 \lambda_m=\frac{\pi}{12(m+1)},\quad
 e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,\quad
 \alpha_m=\frac{\pi}{2\arcsin(\cos\lambda_m/\sqrt2)} .
$$
For every $j=2^m(2l-1)$, $l\ge1$, the two sample points are $X_j^v=P+(D+(2j+v)^{1/3})^{-1}e_m$, $v=0,1$.

Use $\gamma_m=\sin\lambda_m$. For any fixed $\lambda>1$, finite $N\ge0$ and finite integer $l\ge1$, there are fixed $b,D>0$, a sufficiently large fixed integer $M_0$, a sufficiently small fixed $r>0$ and **one** legal $A$ as follows. Form $\mathcal J_m$ by taking all integers $n\ge\exp(\max\{M_0^2,m^{5/4}\})$ and rounding
$$
       \tfrac12(\sqrt n/(r\gamma_m)-D)^3
$$
to the nearest positive index of progression $m$ (smaller in ties). The wall, field, room and independent checks satisfy the following statements.

The walls of $A,MA$ meet at right angles on a single smooth seam through $P$, their symmetric difference has positive volume, their common exterior is connected and the connected room $MA\setminus\overline A$ has a Dirichlet level at one of real multiplicity exactly two in its full space. The wall near $P$ is $a=H(Y)$ with fluid above it. It is analytic off $P$, its Taylor graph at $P$ is zero, and
$$
       |H(Y)|\le C\exp[-c/(|Y|\log^\lambda(e+|Y|^{-1}))].
$$
The true normal derivative into the fluid has first jet $(1+i)u$ and real quadratic part zero in the chart. The fluid-side $\partial_t^i\partial_s^l\partial_x\Re U_A(P)$ vanish for all $i,l\ge0$. The mirror segments $P+\tau(\cos\theta\,e_z+\sin\theta\,e_y)$, $0<\tau\le(D+1)^{-1}$, $0\le\theta\le\pi/12$, are in the common exterior and $L_A>1/2$ throughout their outer arc $\tau=(D+1)^{-1}$. For $j\le N$ the full complex derivative $\partial_x U_A(X_j^0)$ is zero. At an exposed reflected wall point in $G_A$, $|U_A|>1/2$. The complete far fields of $A,MA$ are different.

For every $m$ and every $j\in\mathcal J_m$ we have $L_A(X_j^0)=L_A(X_j^1)=0$. The other phase has
$$
       \partial_x\Im U_A(P+t e_z+s e_y)=t^{2l}/\sqrt2+O((|t|+|s|)^{2l+1})
$$
in the visible angular interval $0\le\theta\le\pi/12$. All these conclusions refer to the same material, fixed before counting:
$$
 \begin{aligned}
 W_m&=\sum_{j\in\mathcal J_m} j^{-\alpha_m/3},&
 0&<\inf_m W_m\le\sup_m W_m<\infty,&
 \lim_{m\to\infty}W_m&=2^{-1/3}\pi r^2,\\
 \#(\mathcal J_m\cap [1,H_1])&\sim 2^{2/3}(r\gamma_m)^2 H_1^{2/3}
                       &&(H_1\to\infty,\ m\ \text{fixed}).
 \end{aligned}
$$
In particular the squared sample radii have divergent sum on each ray. Define $V=\Re(U_A-U_A\circ M)$. For every compact $K\subset\{t>|x|\}$ with nonempty interior, in displacement coordinates,
$$
 \exp(-C_K/h^2)\le \sup_{X\in K}|V(P+hX)|\le C_K\exp(-c_K/h^2)
$$
for all sufficiently small $h>0$, with positive constants. The same holds for $L_A$ on every compact set with interior in the mirror half-plane $t>0$, and the upper bounds hold for all fixed physical derivatives (of the mirror reading along that plane), with possibly different constants.

Also prove the general obstruction of cost6-singular (J12), including weak successful pairs and counting multiple zeros as specified there. For **any** nonmatching physical pair $A,MA$ with the given right-angle tangent at a visible crossing, each fixed real projection has finite limsup of the separate critical weights $W_m^\#$ as $m\to\infty$ and each nonzero central angular Taylor coefficient has singular parameter at least $2^{1/3}\limsup W_m^\#$. In particular for the construction and its real projection the latter bound gives at least $2\pi r^2$. Prove also the lower bound (C1) and its mirror version at arbitrary transverse mirror openings with the corresponding exponent. No common compact family across choices of $N,l$ is asserted. The construction is a theorem on true simultaneous interpolation and sharp interior decay, with unequal far fields.

## proof
First we give the full physical and analytic preliminaries, through square.md. These include preliminary constructions on their own materials. The final material uses the replacement node list in cost6-joint and joint-close and the finite arc prescription in the excerpt from arbitrary.md, with no exact target at the central point on that arc. In the arc excerpt (U1) means convergence of the separate critical sum, and the angles and associated exponents are as in the statement. In the final list a large integer M is the parameter M_0 in the statement, distinct from reflection. Equation numbers are local to the named chapters. In particular J11 through J14 in joint-close have separate meanings from J11 through J14 in cost6-singular. We supply tracks sections 1 and 2 for the half-plane and sector bounds at the end. The proof of the general obstruction uses these and the physical equivalence only, without any receiver assumptions. All constructions use the one specified incident wave.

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
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. The relevant finite prescription will be specified in §4 of kelvin.md. Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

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



**kelvin.md**

# Infinite physical correction by weighted Kelvin moments

The actual wave is $e^{iz}$, $K=1$, $\eta=1$. At $P=(0,0,b)$ use orthonormal coordinates $a=(t-x)/\sqrt2$, $Y=(u,s)=((t+x)/\sqrt2,y)$, $t=z-b$. The wall will agree to infinite order with $a=0$ at this one point. No planar open piece will be frozen. Fix $\lambda>1$ and put
$$
 \Phi(R)=\int_0^R\frac{dv}{[\log(e+v)]^\lambda}.
$$
It is increasing, concave, subadditive and comparable to $R/\log^\lambda(e+R)$ by splitting at $\sqrt R$. Our target for the wall in these coordinates is
$$
              |H(Y)|\le C\exp[-c\Phi(1/|Y|)].                     \tag{K0}
$$
Constants may depend on $\lambda$. The estimates below are uniform over degrees and numbers of tests. They concern actual displaced walls and the true exterior radiation problem.

## 1. A polynomial space with uniform estimates

Fix an even integer $B\ge8$. For $\xi=(\xi_1,\xi_2)\in\mathbb R^2$, $R=|\xi|$, use
$$
 \Psi(R)=\Phi(\sqrt{1+R^2}),\qquad
 W^2=\xi_1^4 R^{B-3}e^{-2\Psi(R)},\qquad
 \|p\|_{\mathcal H}=\|Wp\|_{L^2(\mathbb R^2)} .
$$
In this section $p$ denotes a real polynomial. Take the real Hilbert completion. Write $v=(1+R)^{(B-3)/2}(1+|\xi_1|)^2e^{-\Psi(R)}$. We have
$$
 \|p\|_{\mathcal H}\asymp\|p\|_+:=\|vp\|_2,\qquad
 |p(\xi+i\theta)|\le C_M v(\xi)^{-1}\|p\|_{\mathcal H},
                        \quad |\theta|\le M .                    \tag{K1}
$$
Every element is represented by an entire function, and each fixed derivative satisfies such an inequality as well.

Take $1<\lambda'<\lambda$. On the frequency line take the infinite convolution of normalized interval indicators centered at zero with half lengths $a_n=c/(n\log^{\lambda'}(e+n))$, $n\ge1$. This probability measure exists by taking independent summands and using the summable absolute bound. Convolve it with the indicator of a sufficiently large centered interval so the result equals one near zero. For Fourier phase $-iy\xi$ its inverse transform is an entire sinc product times a constant. Each factor on complex argument $z$ is bounded by $e^{a_n|\Im z|}\min(1,(a_n|z|)^{-1})$ by the integral and sine formulas. At least $c_1|z|/\log^{\lambda'}(e+|z|)$ initial factors have $a_n|z|\ge2$ at large radius. Thus on bounded horizontal strips the transform is bounded by $C_M\exp[-c_2 |z|/\log^{\lambda'}(e+|z|)]$, and the cutoff is smooth by inversion. Use a product for two coordinates and call the resulting inverse transform $K_0$, with normalization $\int K_0=1$. Since the cutoff equals one near zero, all nonconstant monomial moments vanish. Hence $p=K_0*p$ for every polynomial, also by continuation in the complex arguments.

The ratio of $v$ at points a distance $s$ apart in either order is bounded by $C(1+s)^{(B+1)/2}e^{\Phi(s)}$, using subadditivity and the 1-Lipschitz inner radius in $\Psi$. This cost is absorbed by the faster kernel decay. Weighted Cauchy–Schwarz gives the pointwise bound of (K1) with $\|p\|_+$ initially. On the real plane the convolution gives $v|p|\le K_1*(v|p|)$ for a fixed nonnegative bounded rapidly decreasing kernel. By Cauchy–Schwarz with this kernel and integration, the mass of $v^2 |p|^2$ on the strip $|\xi_1|<\delta$ is at most $C\delta\|p\|_+^2$, since every translate of the strip has $K_1$ mass at most $C'\delta$. Outside that strip $v\le C_\delta W$. Taking a fixed small $\delta$ proves the norm equivalence, the reverse direction being immediate. Passage to the completion and differentiation follow by local normal convergence and Cauchy estimates. The entire representative agrees with the weighted $L^2$ limit almost everywhere and thus identifies the element. In particular the homogeneous pieces $p_j$ of a unit vector satisfy $\sup_{|\xi|\le 1}|p_j(\xi)|\le C_A A^{-j}$ on the complex unit ball for each fixed $A>1$.

## 2. The exact singular probes

Let $r$ be a small positive scale. Put $d_X=\sqrt{a^2+|Y|^2}$. For $p_{n-1}$ homogeneous of degree $n-1$, $n\ge1$, take the odd-in-$a$ homogeneous harmonic polynomial of degree $n$ with $\partial_a D_n(0,Y)=p_{n-1}(Y)$:
$$
 D_n(a,Y)=\sum_{j\ge0}\frac{(-1)^j a^{2j+1}\Delta_Y^j p_{n-1}(Y)}{(2j+1)!}.
$$
This finite sum gives a bound on the unit sphere by $C^n$ times the coefficient norm of $p_{n-1}$, directly or by Cauchy on a fixed polydisk. Use the real singular solution
$$
 H_{n,r}=r^n d_X^{-2n-1}D_n(a,Y) S_n(d_X),\qquad
 S_n(z)=\sum_{j\ge0}
 \frac{z^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)}.              \tag{K2}
$$
The radial ODE for $d_X^{-n-1}S_n(d_X)$ in degree $n$ gives at order $2j$ the multiplier $-2j(2n+1-2j)$, proving the formula. The absolute majorant is $\exp(|z|^2/2)$ since the odd factors have magnitude at least one. Use $H_{p,r}=\sum H_{n,r}$ for each finite test $p=\sum p_{n-1}$ only. No pole is inserted into the physical wave.

On $a=0$ use $\xi=rY/|Y|^2$, $R=r/|Y|$. Then
$$
 H_{p,r}(0,Y)=0,\qquad
 \partial_a H_{p,r}(0,Y)=r^{-2}R^3
          \sum_{k\ge0} p_k(\xi) S_{k+1}(r/R).                    \tag{K3}
$$
On $R\ge r^{1-\beta}$ for fixed $0<\beta<1$ write the sum as $p(\xi)+E_r p(\xi)$. The following is a norm estimate with characteristic functions of this range understood:
$$
              \|E_r p\|_+\le C r^{2\beta}\|p\|_{\mathcal H}.        \tag{K4}
$$
Indeed assume unit norm. For $R\le2$ use (K1), the bounds on the homogeneous pieces, and the absolutely convergent (K2) to get $C(r/R)^2$. For $R\ge2$ fix $j\ge1$ in (K2), put $k=n-1$, and first sum over $k\ge j$. The reciprocal product of odd factors equals
$$
          \frac{2^{-j}}{(j-1)!}\int_0^1 t^{k+1/2-j}(1-t)^{j-1}\,dt
$$
by integration by parts. Inside the integral use $p(t\xi)-\sum_{k<j}p_k(t\xi)$. For $0\le t\le1/R$ its magnitude is at most $C(tR)^j$ by the coefficient bounds. On $t\ge 1/R$ the removed polynomial sum is at most $C^jR^j t^j$. The separately omitted $k<j$ terms of the original sum have corresponding bound $C^jR^j$ before the radial factor. On $1/R\le t\le1/2$ use $|p(t\xi)|\le C e^{\Psi(R/2)}$ and $t^{-j}\le R^j$. On $1/2\le t\le1$, $v(t\xi)^{-1}\le C v(\xi)^{-1}$, so this part costs at most $C2^j v(\xi)^{-1}$. Multiplication by $(r/R)^{2j}/(2^j j!)$ and summation give
$$
 |E_rp(\xi)|\le C r^2\big(R^{-2}v(\xi)^{-1}+R^{-1}e^{\Psi(R/2)}\big).
$$
The latter term times $v$ is square integrable at infinity since $\Psi(R)-\Psi(R/2)\ge c R/\log^\lambda(e+R)$. This proves (K4).

The argument for $R\ge2$ remains valid with extra constants to the power $j$ for complex arguments at distance $\le c_0$ from real $\xi$, by (K1), using the bilinear square for the radial denominator. At smaller $R$ one uses neighborhoods of size $c_0 R$ and $r/R\le2r^\beta$, with harmless fixed enlargements of the range. For $0<|Y|\le r^\beta$ put
$$
 \delta_Y=c_0 r/[R(1+R)],\qquad V(\xi)=v(\xi)^{-1}.
$$
On a complex tangential ball about $Y$ of radius a fixed multiple of $\delta_Y$, (K3) is bounded by $C r^{-2}R^3 V(\xi)$ for unit norm. The inversion varies by $O(\min(R,1))$ there. By oddness and the Helmholtz equation the coefficient of $a^{2j+1}$ in the series in $a$ is $(-1)^j(\Delta_Y+1)^j\partial_a H_{p,r}(0,Y)/(2j+1)!$. Cauchy estimates on a smaller tangential disk give, reducing $c_0$ once, for $|a|\le\delta_Y$,
$$
 |H_{p,r}(a,Y)-a\partial_a H_{p,r}(0,Y)|
       \le C r^{-2}R^3 V(\xi)|a|^2/\delta_Y.                       \tag{K5}
$$
The derivative of the difference in $a$ costs at most $C r^{-2}R^3 V(\xi)|a|/\delta_Y$. This series agrees with the actual finite test by analytic uniqueness. On any real shell $s_0\le d_X\le2s_0$ with $s_0$ small and $r/s_0$ small, (K2) gives
$$
 \|H_{p,r}\|_\infty+s_0\|\nabla H_{p,r}\|_\infty\le C r/s_0^2.      \tag{K6}
$$
Indeed use the coefficient bounds and differentiate by Cauchy on fixed relative balls avoiding the complex null cone. If $p$ has zero terms below degree $d$ the same bound has the extra factor $(Cr/s_0)^d$ for fixed $d$.

## 3. Which actual physical rows?

Suppose a wall graph is flat at zero. Every jet of a real total there is formally odd in $a$ by the zero trace and equation. Each finite jet resolves into regular spherical solutions with harmonic leading polynomials odd in $a$, truncated at the desired order. To see this, subtract the regular solution of the lowest harmonic degree repeatedly. The first nonzero term of each difference is harmonic and the radial Frobenius series with leading power $d_X^n$ has no resonance at higher even increments. Define
$$
 \mathcal B_{p,r}(U)=\lim_{\epsilon\downarrow0}
 \int_{|X-P|=\epsilon,\ X\in G_A}
 (H_{p,r}\partial_R\Re U-\Re U\,\partial_R H_{p,r})\,dS ,
$$
where $\partial_R$ points away from $P$. In computing the limit one may replace the domain of integration by the tangent hemisphere and the solution by a sufficiently long Taylor polynomial, since the test has only a finite pole and the wall is flat. Harmonics of different orders are orthogonal on the hemisphere by odd extension. The contribution at degree $n$ is $r^n(2n+1)$ times the hemisphere inner product of $D_n$ and the leading polynomial of the degree-$n$ regular solution, by the radial Wronskian.

At each $n$ allow $p_{n-1}$ to range over normal derivatives of all the corresponding odd harmonics orthogonal to the subspace invariant under interchange of $a,u$. The normal derivative map is an isomorphism by the harmonic formula. At $n=1,2$ include the **entire** space to retain the real leading term $au$. Our target is
$$
             \mathcal B_{p,r}(U_A)=\mathcal B_{p,r}(U_{\rm lead})   \tag{K7}
$$
for all such test polynomials. Here the right side evaluates the regular solution of degree two with leading polynomial $au$. It only specifies the first two homogeneous degrees and gives zero in all tested higher rows. No compatible higher harmonic coefficient is prescribed. The equations imply symmetry of the real field jet under $M$ and therefore exactly the desired real parity rows with the low normalization. Let $\mathcal P$ be the closed subspace of $\mathcal H$ generated by these tests. It contains all real polynomials of degree at most one, denoted by $\mathcal P_0$. Write $\mathcal P=\mathcal P_0\oplus\mathcal P_1$ orthogonally for the weighted inner product, not by degree.

## 4. Finite regular family and geometric coordinates

Use the central material of receiver.md with the three spectral controls **prior to the plates**. Its parametrization on the sphere with coordinates $(v,w,z_0)$ equals $b(v,w,z_0)/(1-v)$ near the seam $v=0$. We now change its circle to a smooth seam tangent to a line to all orders at just the marked point. Its first-order coordinates at the north pole are $Y^\circ=(\sqrt2 b v,bw)$. For a small $\tau>0$ put $d(z_0)=e^{-\tau/(1-z_0)}$, $f(1)=1$, $f'=d$, and take
$$
 A_*=\sqrt{z_0^2+w^2d^2+v^2d},\qquad
 X_*=b\big(v,\ w+v w d/A_*,\ f(z_0)+v z_0/A_*\big).               \tag{K8}
$$
Extend $d$ by zero at one. These functions are smooth on the sphere and analytic off its north pole. At $v=0$ the planar curve $(w,f(z_0))$ has nonzero tangent $(z_0,-w d)$, and its in-plane transverse velocity under $\partial_v$ before scaling by $b$ is the perpendicular unit vector $(w d,z_0)/A_*$. The $x$ velocity before scaling is one. This proves orthogonality of the mirror crossing. Near the north pole $X_*$ differs from the affine parametrization $P+(0,Y^\circ)$ in the $(a,Y)$ frame by terms bounded with every fixed number of derivatives by $C_j e^{-c_j/|Y^\circ|^2}$.

In a small collar $|v|<\epsilon$ interpolate from the old surface to $X_*$ by a smooth cutoff equal to one on its middle half. At $\tau=0$ use $d=1$, $f(z_0)=z_0$; this interpolation costs $O(\epsilon)$ in $C^1$ by first-order agreement on the seam. For $\tau\downarrow0$ one has $C^1$ convergence on the fixed collar. Indeed with $\rho_0=\sqrt{v^2+w^2}$ near the pole, $d,\rho_0\nabla d$ are bounded uniformly, and derivatives of $vwd,w^2d^2+v^2d$ cost $O(\rho_0)$ there, as does $\nabla f(z_0)$. Elsewhere convergence is smooth. The perturbed central pair is therefore still embedded and ordered, with connected common exterior and connected room by transverse stability. For precision, one may identify the two nearby domains by near-identity maps: in a collar of the rim take the two original defining heights and the angular coordinate along the rim as coordinates. Sending those heights to the corresponding new ones with the same angular coordinate identifies both sheets by a $C^1$-small map by the inverse function theorem and $C^1$ proximity of the graph defining functions. Off a smaller collar the faces are separated. Extend the correspondence there by a single graph map, interpolating its tangential reparametrization and normal coordinate displacement with the collar map in flattened boundary coordinates. The resulting $C^1$-small change suffices for the pulled-back energy forms and the original three parameter derivatives supported away from the collar. Thus the double level and controls persist by finite recalibration. The tangent at $P$ is unchanged, and the rays have a common cone. Fix $D$ for a new schedule in that chart.

Use the finite illumination and positive-width construction with this receiver. Choose a large fixed integer $m$ for the height exponent below and then $d_0\ge3m+20$. Initially prescribe the real pressure through degree $d_0$ so that the field satisfies (K7) through $n=d_0+1$ by the ordinary flat Cauchy recurrence. Compatible entries through that finite order can be chosen arbitrarily. As auxiliary targets take the three imaginary pressure entries of (R1), the spectral defect matrix and any fixed finite prefix of minus readings as independently variable over a small closed ball about their desired values, with zero target meaning imaginary pressure value zero and first term $u$, complete double level at one and zero prefix readings. Keep the independent reflected wall test with modulus above $1/2$ by a strict margin. The initial real pressure leading term is always $u$. No new plate is needed during the infinite correction.

Here the smooth finite family agrees with $X_*$ in a collar of the seam in the transported sphere coordinates. Approximate its difference from $X_*$ divided by $v^2d(z_0)$, extended by zero in that collar, by finite spherical polynomials with smooth control coefficients. Multiply back and add $X_*$. After arbitrary finite smooth accuracy including first parameter derivatives, recalibrate all the finite rows at this regular perturbation. Denote the result by $X_0$. It is analytic except possibly at $P$, with the same seam and right angle. The local difference from the affine chart has Gaussian flat bounds with each fixed number of derivatives.

For a real displacement parameter $p\in\mathcal P$ in the unit ball put
$$
 \xi^\circ=\frac{rY^\circ}{|Y^\circ|^2+d(z_0)},\qquad
 \mathcal D_p(\xi)=\xi_1^3 R^B e^{-2\Psi(R)}p(\xi),\qquad
 X_p=X_0+r^m\mathcal D_p(\xi^\circ)e_a.                           \tag{K9}
$$
Use zero displacement at the pole. This formula is analytic everywhere else, including the south pole where $d>0$. In particular $B$ is even and $\Psi$ uses the smoothed radius. It is flat at the north pole, and the cube keeps the seam and its first jet fixed. There is no requirement of a frozen open flat patch.

Here and below the fixed integer $m$ is chosen greater than $J+10$ where $J$ is a fixed finite differentiation order sufficient for the following local Lipschitz bound on the actual total $U_p$ pulled back to the reference exterior (bounded part) and pressure $q_p$ pulled back to the surface:
$$
 \|\Delta U\|_{C^3}+\|\Delta q\|_{C^2}
       \le C r^{m-J}\|p-p'\|_{\mathcal H}.
$$
Here $\Delta$ denotes a difference of two parameter values. Such a fixed $J$ is sufficient by the variational and boundary estimates in edge-exact.md, using collars of fixed width and smooth fixed-order norms. It is chosen before $m$ and does not depend on the finite Taylor order. To check the geometric size, near the pole $|\partial^j\xi^\circ|\le C_j r|Y^\circ|^{-1-j}$. At large $R$ any fixed polynomial losses in differentiating $\mathcal D$ are absorbed by the remaining exponential after (K1), and at small $R$ it has a zero of order at least $B+3$. Thus the physical $C^j$ displacement norm is at most $C_j r^{m-j}$, and away from the pole it is at most $C_j r^{m+B+3}$. The physical surface $L^1$ norm is at most $C r^{m+2}$ by rescaling $Y^\circ/r$ and integrating the tail of power $-(B+3)$. The same estimates for differences carry a factor $\|p-p'\|_{\mathcal H}$. Hence (K0) holds for each fixed $r$, with the actual tangential projection independent of $p$, since $\Phi(cR)\ge\min(c,1)\Phi(R)$ for fixed $c>0$. All these estimates apply uniformly on the finite parameter box. Embedding, topology, visibility, positive volume margin, the isolated spectral chart and the strict reflected wall test persist for small $r$.

## 5. Normalized physical moment map

For finite test polynomials $q$ from §3 set
$$
 \langle q,\mathcal T_r(p)\rangle=
       -r^{-m-1}\big[\mathcal B_{q,r}(U_p)-
                          \mathcal B_{q,r}(U_{\rm lead})\big].      \tag{K10}
$$
We prove three estimates, with all $o(1)$ uniform as $r\downarrow0$ on the finite parameter box:

* $\mathcal T_r(0)$ has norm $o(1)$ on $\mathcal P$.
* Restricted to $\mathcal P_0$ tests, the map $\mathcal T_r(p)-( \,\cdot\,,p)_{\mathcal H}$ has Lipschitz constant $o(1)$ on the full unit ball.
* On the subset satisfying exactly the three $\mathcal P_0$ equations this last estimate holds for all tests with the full dual norm. We will not need any bound in that norm for off-constraint inputs.

Take $S=r^\beta$ with small fixed $\beta>0$ and a smooth radial cutoff $\chi$ about $P$ equal to one up to $S/2$ and zero beyond $S$, with order-$j$ derivative cost $C_j S^{-j}$. On the fluid minus a vanishing ball, the divergence theorem, zero wall data and the inward radial normal to the hole give
$$
 \mathcal B_{q,r}(U_p)=
   -\int_{\partial A_p}\chi H_{q,r}\Re q_p\,dS_X
   -\int_{G_{A_p}}\nabla\chi\cdot
       (H_{q,r}\nabla\Re U_p-\Re U_p\nabla H_{q,r})\,dX .           \tag{K11}
$$
For each finite test the first integral is convergent by flatness. On the physical wall the fluid outward normal is minus the material normal. Indeed the integral of the divergence of $\chi(H\nabla\Re U-\Re U\nabla H)$ over this domain equals the shell integral without the minus sign, while its boundary integral is minus the wall integral minus $\mathcal B$.

The change in the second integral between inputs $p,p'$ is bounded by
$$
 C r^{m+2}S^{-C_1}\|q\|_{\mathcal H}\|p-p'\|_{\mathcal H}.          \tag{K12}
$$
Indeed on the straight segment of parameters split the geometric velocity by a smooth cutoff supported below $S/4$ and one up to $S/8$. Suppress the parameter distance. The complementary velocity is $O_j(r^{m+B+3} S^{-C'_j})$ in each required fixed norm since $\xi^\circ=O(r/S)$ there, with the same type of estimate on extending by collar maps of thickness a small constant times $S$. Its contribution follows from fixed-order pullback estimates. The inner motion has surface $L^1$ norm $O(r^{m+2})$ and its extension can vanish near the cutoff shell. Its effect on the shell field in $C^1$ is at most $C r^{m+2}S^{-C_2}$ by the shape derivative with Green kernel at separation at least $S/4$. In detail, the boundary datum is minus the normal velocity times the pressure. The normal derivative in the source of the Dirichlet Green kernel, with at most one observation derivative, costs at most a fixed power of $1/S$ there by the separated estimates of edge-exact.md. These estimates require only fixed smooth bounds, also up to the wall in the observation variable. Differentiation of the pulled-back integral, (K6) with its fixed-order differentiated form on the shell and integration along the segment give (K12).

At $p=0$ the first integral in (K11) is smaller than every power of $r$ for unit tests: (K3)–(K5) give this by the Gaussian bound on the height on $|Y|\le S$, absorbing powers and $e^{\Psi(r/|Y|)}$. For the full defect split $q$ into homogeneous pieces through degree $d_0$ and the tail. The projection is bounded by (K1) for fixed $d_0$, and the low defect is exactly zero by finite calibration. The tail has zero target and contributes to the shell at most $C r S^{-C_4}(Cr/S)^{d_0+1}$ by (K6). Take $\beta$ sufficiently small for both this bound and (K12) to become $o(1)$ after division by $r^{m+1}$, using $d_0\ge3m+20$.

Evaluate the first integral in coordinates $Y=Y^\circ+E_T(Y^\circ)$, independent of $p$, with height
$$
 a_p(Y)=E_a(Y)+r^m\mathcal D_p(\xi^\circ(Y)).
$$
Here all $E$ terms are Gaussian flat. On $0<|Y|\le S$ replacing $\xi^\circ$ in the height by $\xi=rY/|Y|^2$ costs smaller than any power of $r$ after integration, also for Lipschitz differences. Indeed the coordinate difference is bounded by a polynomial in $r^{-1},|Y|^{-1}$ times $e^{-c/|Y|^2}$, and the same is true of its effect on the displacement by (K1) with enlarged polynomial and decreased $c$. The derivative in the parameter has the same bound for this error. One can thus use (K5) with $|a_p|<\delta_Y/2$ by the estimates on the height. For clarity the pressure, area and cutoff are still evaluated on the actual wall. The error in replacing $H_{q,r}$ by its linear term in $a$ for unit $p,q$, normalized as in (K10), is bounded by
$$
 C r^{m-2}\int_{\mathbb R^2}(1+R)|\xi_1|^6R^{2B}
        e^{-4\Psi(R)}V(\xi)^3\,d\xi
$$
plus smaller than any power. Use (K5), $dY=r^2 R^{-4}d\xi$ and $|\mathcal D_p|\le C|\xi_1|^3 R^B e^{-2\Psi}V$. The integral is finite. The derivative estimate in (K5) gives the same Lipschitz bound, since the other factors are bounded and Lipschitz with bounded constant, including $\chi$ by $O(r^m/S)$ for its differences.

Write $Q_p(Y)=\Re q_p(Y)\sqrt{1+|\nabla a_p(Y)|^2}$. Thus up to errors with Lipschitz constant $o(1)$ the change from zero parameter in (K10) is
$$
 \int_{R\ge r/S}\chi(a_p(Y),Y)\,\xi_1^3R^{B-1}e^{-2\Psi(R)}
       p(\xi)[q(\xi)+E_r q(\xi)]\,\frac{Q_p(Y)}r\,d\xi .            \tag{K13}
$$

On the exact low constraint, $Q_p=Y_1+O(|Y|^2)$ and $|Q_p-Q_{p'}|\le C r^{m-J}|Y|^2\|p-p'\|_{\mathcal H}$ by $C^2$ Taylor expansion. Replace $Q_p/r$ by $\xi_1/R^2$ with Lipschitz cost $O(r)$, using
$$
 r|\xi_1|^3 R^{B-3}e^{-2\Psi}\le C r v^2
$$
and Cauchy–Schwarz with (K1),(K4). Replace $\chi$ by one and fill the missing domain in the main term, using (K1) on $R\le3r/S$ and the Lipschitz bound for $\chi$. Drop $E_r q$ at cost $O(r^{2\beta})$ by (K4). This leaves exactly $\int W^2 p q$. When testing just by $q\in\mathcal P_0$, allow general $p$ and use instead $Q_p-Y_1=O(|Y|^2)+O(r^{m-J}\|p\|_{\mathcal H})$, separating $Q_0-Y_1$ and $Q_p-Q_0$ with the latter Lipschitz. This costs an extra $O(r^{m-J-1})$ since $q+E_r q$ now grows at most linearly on the range and (K1) for $p$ leaves exponential decay. No unbounded multiplier on the high test space was used. This proves all three estimates, extending bounded functionals from the finite tests by density.

## 6. Solving the nonlinear system

Use Riesz identification. For $p_1\in\mathcal P_1$ with norm at most $1/3$ solve the low equations in the closed ball of radius $1/3$ of $\mathcal P_0$. Subtract the low output at $p_0+p_1$ from $p_0$. By the low estimate this is a contraction into the ball, since the linear part of the output is $p_0$ by orthogonality and the initial low error is zero. Thus $p_0(0)=0$ and $p_0(p_1)$ has Lipschitz constant $o(1)$ by subtraction of the fixed point equations. On this precise chart subtract the high output from $p_1$. The high estimate and the norm $o(1)$ at zero make this again a contraction into the ball. Its fixed point solves (K7) simultaneously for every degree.

The result depends continuously in norm on the initial auxiliary parameters. For fixed $p_1$ the low solution is continuous by uniform contraction and ordinary finite-jet continuity. On this low graph use (K13) and retain the cancellation $Q_p-Y_1=O(|Y|^2)$, continuous with that weight by $C^2$ continuity. Together with (K1)–(K4) this gives dual norm continuity for the main term. The Gaussian and (K5) remainder estimates have uniformly integrable majorants with tails tending to zero uniformly over unit tests. On compact punctured annuli the tests and their needed derivatives are uniformly bounded by (K3)–(K5) and Cauchy estimates. On the cutoff shell use (K6) for fixed $r$, and at the initial parameter $p=0$ use the same finite low subtraction. Thus the full high output on this graph is continuous in norm. The uniform contraction gives the asserted continuous dependence.

Finally fix $r$ sufficiently small. On the auxiliary ball the actual spectral matrix, prefix and imaginary pressure targets change by a continuous error of size less than half its radius by the uniform small physical displacement. Brouwer applied to the negative error gives a simultaneous zero. The resulting one finite material satisfies the real rows (9), true pressure with first jet $(1+i)u$, the full isolated double level, the chosen finite prefix and (K0). The independent reflected test still has modulus above $1/2$. Thus these exact equations do not give (1).

## 7. The endpoint on this formal class

There is a direct failure at $\lambda=1$ in (K0) on these geometries. More generally suppose that a legal wall is tangent to $a=0$ to infinite order at $P$, with fluid on the $a>0$ side, and
$$
 |H(Y)|\le C\exp[-c/(|Y|\log(e+|Y|^{-1}))].                         \tag{K14}
$$
Suppose the real total has zero jet on the inward-to-fluid normal ray, meaning that its restriction to this ray has zero Taylor series at the foot. Then the actual real total is identically zero on the initial open normal interval. This suffices for a contradiction if that ray runs to infinity in the fluid and the real part of the prescribed plane does not tend to zero along it. For the present family the direction is $e_a=(-e_x+e_z)/\sqrt2$. Before modifying the radial receiver it is free since the radius on $x<0$ is less than $b$ and the ray has radius greater than $b$ off the foot. The strict local slope, compact clearance on every fixed intermediate interval and absence of added material in $x<0$ away from the receiver preserve this property for all sufficiently small changes above. There is no issue at infinity since the bodies stay bounded. The jet vanishing follows already from (9): the real field is zero formally on the plane $a=0$ and is invariant under swapping $a,u$ to all orders, hence vanishes formally on $u=0$. The incident real part is $\cos(b+t/\sqrt2)$ along the ray at distance $t$, so decay there is impossible.

Here is a proof of the assertion, with the logarithmic endpoint included. Use the real Helmholtz solution $V=\Re U_A$ in the fluid, extended by zero. Near $P$ the distributional source $(\Delta+1)V$ is the real pressure times surface area. Subtract the reflection of this zero extension in the plane $a=0$. Along the positive normal the resulting difference equals $V$ near zero. In a smaller ball it is a real analytic homogeneous Helmholtz term plus a difference of free potentials (up to sign) with the same bounded density and source points $(H(Y),Y)$ and $(-H(Y),Y)$ over a small disk. Indeed use the real fundamental solution $\cos|X|/(4\pi|X|)$ on the disk and subtract off the sources there. The remaining distribution solves the homogeneous equation locally, hence is analytic. The density includes the smooth graph Jacobian. No linearization of the displaced sources has been made.

Along the complex normal $t=1/(D_1+w)$, $\Re w>0$, with $D_1$ sufficiently large, the potentials have a holomorphic branch. To see this put $s=|Y|$, write the source's first coordinate as $a'$ between the two heights and consider
$$
       Q=(t-a')^2+s^2=(t-a'-is)(t-a'+is).
$$
If $s\le 2|t|$, then $|a'|\le C_1s^2$ and $\Re t>D_1|t|^2$ give $\Re(t-a')\ge c_1|t|^2$. Each factor has modulus at least $c_1|t|^2$. If $s>2|t|$, then $|\Im t|<s/2$ and each factor has modulus at least $s/2$. In both cases $Q$ avoids the cut $(-\infty,0]$. These bounds control the kernel and its first $a'$ derivative by $C |t|^{-M}$ for a fixed $M$ on shrinking the disk. Thus the difference of kernels is bounded by $C|H(Y)|\,|t|^{-M}$.

For each $s>0$ the Taylor coefficients in $t$ of that difference at zero obey
$C |H(Y)| s^{-M}(C_2/s)^j$
by Cauchy on $|t|=s/3$ (increase $M$ if necessary). After truncation just before degree $k$, the remainder on the curved half-plane above has bound
$$
     C |H(Y)|\, |t|^{-M} s^{-M}
             (C_3 |t|/s)^k,\qquad k\ge1 .
$$
For $|t|<s/6$ this is geometric summation, and elsewhere it follows by the direct bound and summing the finite Taylor terms with $C_3$ enlarged. All coefficients are integrable by (K14). For a fixed $k$ one can truncate an additional $M+2$ terms to identify the integrated coefficients uniquely with the one-sided expansion on the real line. The analytic remainder from the local representation has an ordinary geometric Taylor bound. Thus if the full ray jet vanishes, integrating the remainder gives
$$
 |V_{\rm ray}(t)|\le C^{k+1}|t|^{k-M}
                        [k\log(e+k)]^k.                         \tag{K15}
$$
For the estimate, set $x=1/s$, $y=x/\log(e+x)$ so $x\le C y\log(e+y)$ for large $x$. The supremum of $x^{k+M}e^{-c y}$ is bounded by $C^{k+1}[k\log(e+k)]^k$. Indeed for $y\le k$ use the bound at $k$ without the exponential, and for $y=k t'$, $t'\ge1$, use $\log(e+k t')\le t'\log(e+k)$ and boundedness of $(t')^{2(1+M)}e^{-ct'}$. Fixed polynomial factors in $k$ are absorbed in $C^k$.

Optimizing (K15) with $k=\lfloor c_2/(|t|\log(1/|t|))\rfloor$ for small $c_2$ gives
$$
             |V_{\rm ray}(t)|\le C'\exp[-c'/(|t|\log(1/|t|))].
$$
The composed function is bounded holomorphic in the right half-plane. A nonzero such function cannot satisfy this bound there. For example map the unit disk by $w=w_0(1+z)/(1-z)$ for a positive point $w_0$ with nonzero value. Jensen's inequality bounds the mean of the negative logarithm of its modulus (after normalizing to unit supremum) on concentric circles. On arcs as the radius tends to one the displayed lower bounds on that negative logarithm have limit at least $c''/(|\theta|\log(1/|\theta|))$ near $\theta=0$, whose integral diverges. Fatou gives a contradiction. This proves the ray assertion. It gives a sharp logarithmic divide for the specified one-point interpolation problem with planar jet and unobstructed normal, **not** for arbitrary formal walls at a transverse intersection.

**lattice.md**

# Simultaneous real jets and a lattice of genuine pairs

Use all conventions of kelvin.md. We retain $\lambda>1$. The following refinement adds exact zeros at both endpoints of many intervals. The scale $r$ is chosen only once at the end. All required estimates are uniform for sufficiently small $r$, including for arbitrarily many pairs. The points used are exactly on the prescribed physical schedule. At the end of this section all statements involving the scale $r$ are for one fixed choice.

## 1. The actual schedule on a perturbed lattice

Let $i\ge i_0$ be an integer, and $m_i$ the exponent of 2 dividing $i$. Write
$$
 \theta_m=\pi/[12(m+1)],\qquad c_m=\cos\theta_m,\quad s_m=\sin\theta_m,
 \qquad e_m=(a_m,a_m,s_m),\quad a_m=c_m/\sqrt2
$$
in the $(a,u,s)$ frame. Use
$$
 X_i^\pm=P+(r/\rho_i^\pm)e_{m_i},\qquad
 \rho_i^- = r(D+(2j_i)^{1/3}),\qquad
 \rho_i^+= r(D+(2j_i+1)^{1/3}).
$$
Choose $j_i$ in the progression $2^{m_i}(2l-1)$, $l\ge1$, so that $z_i^-=c_{m_i}\rho_i^-$ is as near $i$ as possible (choose the smaller index at a tie). Write $z_i^+=c_{m_i}\rho_i^+$ and $d=(i,\pm)$ for an individual node. Uniformly for $i\ge i_0$, with small $r$ and $rD\le1$,
$$
    |z_i^\pm-i|\le C r^3/i,\qquad
    \Delta_i=\rho_i^+-\rho_i^-\asymp r^3/i^2 .
$$
Indeed the ideal real index is comparable to $(i/r)^3$, and rounding changes it by at most $2^{m_i}\le i$. Apply the mean value theorem. All groups are disjoint because different directions have disjoint progressions and for the same direction there is unit separation in the unperturbed $z$ lattice. The first selected index is past any fixed prefix for sufficiently small $r$. For every fixed $m$ there are at least
$$
                 C_m H_1^{1/3}                                    \tag{L1}
$$
selected $j_i\le H_1$ with $m_i=m$ when $H_1$ is sufficiently large. This follows by counting $i\le c r H_1^{1/3}$ in the corresponding arithmetic progression. Constants can depend on the one final material. Indeed in each direction $\sum_i 1/\rho_i^-$ diverges, but $\sum_i(\rho_i^-)^{-1-\epsilon}<\infty$ for every $\epsilon>0$, and $\sum_i 1/j_i<\infty$. The first divergence is not the required Blaschke condition.

## 2. Actual interior source tests and the inverted-plane data

Translate $P$ to zero in this calculation. Let $J$ negate $a$ and keep $Y=(u,s)$. For each node let $Z_d=e_{m_i}/\rho_d$, so the physical source is at $rZ_d$. Use the real test
$$
 H_d(X)=r\,\partial_{X'_x}\left[
       \frac{\cos |X-X'|}{4\pi|X-X'|}
       -\frac{\cos |X-JX'|}{4\pi|X-JX'|}\right]_{X'=r Z_d}.
                                                               \tag{L2}
$$
The derivative acts on the source variable, including through $J$. Its direction is $e_x=(-1,1,0)/\sqrt2$. This test is odd in $a$, has one pole in the fluid and its image in the material, and is regular at zero. All real fluid points in question are strictly in the stated cone. Their images are strictly below the actual wall, since their negative $a$ coordinate has size comparable to their distance to zero. Both points lie under the region where the cutoff is one in (K11).

For $A>0$, $V\in\mathbb R^2$ write
$$
 P_0(A,V;\xi)=\frac{A}{2\pi(A^2+|\xi-V|^2)^{3/2}},\qquad
 Q_\rho^0(\xi)=\rho^3\left.\partial_{e_x}^{(A,V)}
                    P_0(A,V;\xi)\right|_{(A,V)=\rho e_m}.
$$
The direction $m$ is held fixed when the radius varies. Use the real-analytic function on the inverted plane
$$
 Q_d(\xi)= Q_{\rho_d}^0(\xi)+
  \int_0^1 L_{\rho_d}(t) Q_{\rho_d/t}^0(\xi)\,dt,\qquad
 L_\rho(t)=\sum_{j\ge1}
 \frac{(-r^2/(4\rho^2))^j}{j!(j-1)!}\,t^{3/2}(1-t)^{j-1}.         \tag{L3}
$$
In particular the integral is uniformly convergent, even on a complex strip of small fixed width, since $Q_\rho^0$ is a uniformly bounded function of $\xi/\rho$ there. The equation connecting (L2) and (L3) is that the expansion in (K2) of $H_d$ outside its pole sphere uses exactly the homogeneous Taylor coefficients of $Q_d$ at the origin as the $p_k$.

First work in the variable $X/r$ at wave number zero, with test multiplied by $r$. Kelvin inversion of the odd difference of Newton kernels with source $Z$ gives the odd difference with source $Z/|Z|^2$, times $|Z|^{-1}$. This follows from the exact inversion formula for distance. The original source derivative after scaling is $\partial_{Z_x}$, tangent to the sphere at $Z=Z_d$. Hence the prefactor derivative is zero and the source change is $\rho_d^2 e_x$. Taking the $a$ derivative on the plane of the inverted variable gives precisely $Q_{\rho_d}^0$, since the normal derivative of the odd Newton difference is $P_0$. The homogeneous Taylor terms therefore give the harmonic multipoles in (K2) with $S_n=1$.

For nonzero wave number the angular coefficient of order $n$ is multiplied by $S_n(|X|)$ at the outer radius and by
$$
 T_n(r/\rho)=\sum_{j\ge0}\frac{(-r^2/(4\rho^2))^j}{j!(n+3/2)_j}
$$
at the source, with rising factorial notation. To see this directly, project the fundamental solution onto a unit spherical harmonic. As a function of the two radii it is regular at the smaller radius zero and solves the radial homogeneous equation away from equality. The regular solution normalized by the leading power of the radius has the displayed multiplier by the radial recurrence. At the larger radius the singular solution is exactly the one in (K2): the Taylor expansion in the smaller source variable, homogeneous of order $n$ there, has only powers $-1-n+2j$ of the larger radius by the cosine series, so cannot have the regular component starting at $n$ and increasing by two. Here one may first take the order-$n$ harmonic moment in the source angle: the zonal distance kernel pairs equal angular degrees only, by orthogonality (equivalently the addition formula for spherical harmonics). Its leading outer singular coefficient agrees with the Newton coefficient by that same series. Thus both multipliers, and no extra term, occur. This also follows from NIST DLMF 10.60.1. The source derivative is tangential, so it does not differentiate the regular radial multiplier. These expansions converge normally at least when the radius ratio is sufficiently small, by the Taylor series in the vector source and the harmonic bounds of §2 of kelvin.md. For $k=n-1$, the identity
$$
 \frac1{(k+5/2)_j}=\frac1{(j-1)!}\int_0^1 t^{k+3/2}(1-t)^{j-1}\,dt
$$
and $Q_\rho^0(t\xi)=Q_{\rho/t}^0(\xi)$ prove (L3).

## 3. The dual from an antisymmetric harmonic function

We need the estimates (K1) uniformly on **all finite sums**
$$
                 q=q_{\rm pol}+\sum_d b_d Q_d,                    \tag{L4}
$$
where $q_{\rm pol}$ is an arbitrary polynomial. The precise paired bound we prove is
$$
          |b_i^-+b_i^+|+|\Delta_i b_i^+|
                      \le C e^{C_0 i}\|q\|_+.                    \tag{L5}
$$
This avoids the inverse separation of the two nodes. The auxiliary harmonic calculation below concerns only the norm of this system of *test functions*. The exact Helmholtz correction (L3) is retained.

### 3.1. A decaying factor in the seam direction

Use $1<\lambda_0<\lambda$. Choose $p_j=c/[j\log^{\lambda_0}(e+j)]$, $j\ge1$, with $c>0$ so small that $\sum p_j<1/4$. Use
$$
 \phi(s)=e^{is}\prod_{j\ge1}
         \frac{\sin(p_j s+i)}{(p_j s+i)\sinh(1)} .
$$
Here and in complex arguments $i$ as the imaginary unit will be clear from context. This product is entire by normal convergence. The individual sinc factor is the characteristic function at $p_js$ of a probability on $[-1,1]$ with density proportional to $e^{-y}$. Hence $\phi$ has frequencies supported in $[3/4,5/4]$ by summing independent bounded variables. The integral bound and sine formula give
$$
 |\phi(s+i b)|\le C\exp(C|b|-c' |s|/\log^{\lambda_0}(e+|s|))
                           \qquad(s,b\in\mathbb R).               \tag{L6}
$$
Indeed each factor costs at most $e^{p_j|b|}\min(1,C/(p_j|s|))$, and the first $c'|s|/\log^{\lambda_0}(e+|s|)$ factors gain a fixed factor for large $|s|$. Thus every polynomial moment in $s$ vanishes, also for each fixed imaginary translation, by the frequency gap. In a fixed strip $|\Im s|\le2$ the function has no zeros and $|\phi'/\phi|\le C$. This follows from the logarithmic derivative of the sinc factors as $1+p_j\Im s\ge1/2$ and $\sum p_j<\infty$. Consequently $|\phi(s)|\ge e^{-C|s|}$ on the real axis.

### 3.2. How the true poles act

For an entire function $g$ satisfying
$$
        |g(t+i b)|\le C_g \exp(-A t+2\pi|b|),
                             \quad t\ge0,\ b\in\mathbb R,         \tag{L7}
$$
where $A$ is a sufficiently large **fixed** constant, set
$$
 W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
           g(t+i x\omega_1)\phi(s+i x\omega_2).
$$
This auxiliary $W$ is unrelated to the physical outgoing difference. The sphere average has total mass one. It is harmonic in $(t,x,s)$, with value zero and $x$ derivative $g(t)\phi(s)$ at $x=0$. Indeed expand the entire functions in $x$ on compact sets. The sphere average of $(\omega_1 X+\omega_2 Y)^{2l}$ is $(X^2+Y^2)^l/(2l+1)$ by rotation and integration, as an identity of polynomials. Thus the coefficient of $x^{2l+1}$ is $(-1)^l(\partial_t^2+\partial_s^2)^l[g(t)\phi(s)]/(2l+1)!$, and the even coefficients vanish. This proves the equation. The function is antisymmetric under $a\leftrightarrow u$. In the quadrant $a,u\ge0$, so $|x|\le t$, it is bounded by
$$
 C C_g \exp[-c t-c|s|/\log^{\lambda_0}(e+|s|)]
$$
by (L6)–(L7) and the large choice of $A$.

Let $h(u,s)=W(u/\sqrt2,u/\sqrt2,s)$ for $u\ge0$, extended oddly in $u$. This is continuous, since $W$ has the factor $x$. We have $\|h/v\|_2\le C C_g$ by the decay and $\lambda_0<\lambda$, and all polynomial moments vanish by the $s$ frequency gap and Fubini. Let $V$ be the Poisson integral with data $h$ in $a>0$. It is bounded harmonic, continuous to the boundary, odd in $u$. Then
$$
              V(a,u,s)-V(u,a,s)=W(t,x,s)
                     \qquad(a,u>0).
$$
Both sides have the same values on the two faces of the quadrant. Uniqueness of bounded harmonic functions here follows by odd reflections through both faces, then Liouville. Indeed one can first reflect across a face away from the edge and then across the other plane, where the reflected function has continuous zero values including at the edge. These are harmonic Dirichlet reflections, with no extension of the physical wall being posited.

The point $(a,u,s)=\rho e_m$ is on the diagonal. It follows that
$$
     \int h Q_\rho^0=\rho^3(\partial_x V)(\rho e_m)
                         =\tfrac12\rho^3g(c_m\rho)\phi(s_m\rho).
$$
Put $\beta_i=s_{m_i}/c_{m_i}$, $c=c_{m_i}$ in any formula for group $i$. In view of (L3),
$$
  \int h Q_i^\pm =
     \tfrac12(\rho_i^\pm)^3 \phi(\beta_i z_i^\pm)
                         \mathcal L_i g(z_i^\pm),                 \tag{L8}
$$
where
$$
 \mathcal L_i g(z)=g(z)+\int_0^1 L_{z/c}(v')\, (v')^{-3}
        \frac{\phi(\beta_i z/v')}{\phi(\beta_i z)}\,g(z/v')\,dv' .
$$
The integrals interchange directly, for instance by the uniform bound on $Q_{\rho/v'}^0$ and integrability of $h$. In estimating the analytic perturbation of the identity near a pair we use
$$
 \left|\frac{\phi(\beta_i z/v')}{\phi(\beta_i z)}\right|
        \le C \exp\big[C |z|(1/v'-1)\big],
                    \qquad |z-i|\le1/4,\quad 0<v'\le1 .            \tag{L9}
$$
To see this, compare along the segment using the bounded logarithmic derivative when $|\beta_i z(1/v'-1)|\le1$ or the whole segment stays in the strip. Otherwise leaving the strip requires $1/v'-1$ bounded below by a fixed large constant. Now use (L6) for the numerator and the strip lower bound for the denominator.

### 3.3. Uniform interpolation at the perturbed integer pairs

Use the entire function
$$
 B(z)=\sin^2(\pi z)
             \prod_{j\ge i_0}\frac{(z-z_j^-)(z-z_j^+)}{(z-j)^2}.
$$
For $|z-j|\ge1/8$ for all those integers, the product is bounded above and below in modulus by fixed positive constants. Indeed the sum of $C r^3/(j|z-j|)$ is uniformly bounded, by Cauchy–Schwarz and the integer spacing, and each ratio change is small. The product converges normally off the centers. The removable values and the maximum principle on disks give $|B(z)|\le C e^{2\pi|\Im z|}$ everywhere. Write
$$
       D_i(z)=(z-z_i^-)(z-z_i^+),\qquad B_i(z)=B(z)/D_i(z).
$$
On $|z-i|\le1/4$, $B_i$ has modulus bounded above and below by positive constants by the same product with the $i$ factor removed and the sine divided by its central zero.

Seek an entire function of the form
$$
 g(z)=e^{-A z}B(z)\sum_{j\ge i_0}
       \frac{\alpha_j+\delta_j(z-z_j^-)}{D_j(z)},\qquad
       \|b\|_*=\sup_j j(|\alpha_j|+|\delta_j|)<\infty .            \tag{L10}
$$
All singularities are removable. Outside the disks of radius $1/8$ the sum converges normally and is bounded by $C\|b\|_*$, using again $\sum1/(j|z-j|)$. The maximum principle on those disks applied before multiplying by $e^{-Az}$ proves (L7) with $C_g=C\|b\|_*$.

For each $i$ divide $\mathcal L_i g(z)$ by $e^{-Az}B_i(z)$ near the pair. Report its value at $z_i^-$ and its divided difference between the two nodes with denominator $z_i^+-z_i^-$. The term from $g$ alone gives exactly $(\alpha_i,\delta_i)$ since all other terms vanish at those two points. The normalized integral is holomorphic for $|z-i|<1/4$ and bounded there by
$$
                       C r^2 i^{-2}\|b\|_* .
$$
Indeed $|L_{z/c}(v')|\le C r^2 i^{-2}(v')^{3/2}$ and (L7) and (L9), with $A$ fixed sufficiently large, leave exponential decay $C\exp[-c' i(1/v'-1)]$ after division by $e^{-A z}B_i(z)$. Cauchy bounds the divided difference by the same type of bound independently of the tiny spacing. The sequence map is identity plus an operator of norm $O(r^2)$ in the displayed norm. It is invertible by the Neumann series.

For a given group $k$, prescribe (L8) equal to $1,1$ there, or respectively $0,\Delta_k$, and zero elsewhere. After division by $\tfrac12(z/c)^3\phi(\beta_i z)e^{-Az}B_i(z)$ the resulting value and difference sequence has norm at most $C e^{C_0 k}$. Indeed on the target disk the prescribed values come from either $1$ or $(z-z_k^-)/c_{m_k}$, and the lower bounds and Cauchy apply. Thus (L10) supplies $g$ satisfying (L7) at this cost. Integrating (L4) against the two resulting $h$ and using weighted Cauchy–Schwarz proves (L5).

## 4. The enlarged estimates without loss in the number of nodes

Return to (L4). The precise high-frequency bound underlying the construction is, for $|\zeta|\ge1$,
$$
 |\widehat Q_\rho(\zeta)|+
       |\partial_\rho\widehat Q_\rho(\zeta)|
       \le C (1+\rho|\zeta|)^C e^{-c\rho|\zeta|}.                  \tag{L11}
$$
Here $Q_\rho$ means (L3) at fixed $m$. For $Q_\rho^0$ this follows by differentiating $e^{-\rho a_m|\zeta|-i\rho(a_m,s_m)\cdot\zeta}$ in the source, then multiplying by $\rho^3$. In (L3) use $|L_\rho|+|\partial_\rho L_\rho|\le C t^{3/2}$ and absorb any fixed powers of $t^{-1}$ in the stronger exponential with $\rho/t$. Formula (L5) now applies, because the contributions of each group are exactly
$$
 (b_i^-+b_i^+) Q_i^-+(\Delta_i b_i^+)\,\frac{Q_i^+-Q_i^-}{\Delta_i}.
$$
For any fixed strip width, choose a sufficiently large compact Fourier cutoff equal to one on a disk of radius $T_0$, with the faster decay kernel of (K1). Then
$$
             q=K_0*q+q_{\rm high},\qquad
 \sup_{|\Im\xi|\le M}|q_{\rm high}(\xi)|\le C_M\|q\|_+             \tag{L12}
$$
for $M$ fixed below a small constant times $i_0$. Indeed the polynomial part has no high frequencies. For the other terms use the mean value theorem in $\rho$ in (L11) and take $T_0$ large enough to absorb $e^{C_0 i}$. The resulting Fourier integrals with factor $e^{M|\zeta|}$ are summable over all groups. This argument works for arbitrarily many groups at once.

The proof of (K1) now applies to $q$ instead of a polynomial. The extra term is bounded in the strip by (L12), hence also by $C_M v(\Re\xi)^{-1}\|q\|_+$ since $v$ is bounded. Its squared mass with weight $v^2$ in $|\xi_1|<\delta$ is at most $C\delta\|q\|_+^2$. Taking $\delta$ small as there gives the equivalence of norms and the same evaluation and fixed derivative estimates. In the completion the representatives need be holomorphic only in a fixed strip. Choose $i_0$ so that the strip includes the complex ball of radius 100 about zero, increasing this fixed constant if needed. The coefficient estimates there hold with any fixed smaller radius. The proof of (K4) uses just such a fixed radius, since the subtraction of the $k<j$ terms is made with $tR\le1$ for the small-argument Taylor bound, and the individual coefficients on the unit disk suffice on the remaining range.

For a finite combination let $H_{q,r}$ be the sum of the corresponding multipoles and (L2). Equations (K3)–(K6) hold in their stated ranges and with the same type of constants. To clarify continuation in (K3), use the integral formula in the proof of (K4) for each $j\ge1$, including the separately treated $k<j$ terms, and use $q(\xi)$ for the order-zero radial sum. This defines a real analytic function on the real punctured annulus in question, also in the small complex neighborhoods used in (K5) by the same normal convergence estimates. Near the low-$R$ end the homogeneous series converges and gives (K3) by the exterior expansion of (L2). Hence throughout the annulus this representation equals the actual plane derivative by real analytic continuation. The $a$ series for (K5) is valid because the Cauchy data are analytic there, and reducing the fixed $c_0$ if needed the real neighborhoods are away from all poles: each pole is at normal distance comparable to its own full radius. Formula (K6) follows directly from the exterior expansion at $r/S$ small, with bounded Taylor coefficients of $q$ on a fixed disk. In particular all bounds with low Taylor terms removed hold in the enlarged space.

## 5. The true simultaneous equations

Replace $\mathcal P$ in §3 of kelvin.md by the closed span of its original tests and all $Q_d$. Each homogeneous Taylor term of a new test satisfies the original test-space condition. In fact, in degree $n$ its harmonic pairing with a regular odd-in-$a$ harmonic polynomial is proportional to the source derivative of that polynomial at the node, by the Newton expansion and reflection in the plane $a=0$. Equivalently integrate the harmonic Green form on a large half sphere containing the node, where only degree $n$ contributes, and use the odd images and zero trace on the plane. The source multiplier $T_n(r/\rho_d)$ depends only on the radius and does not affect this assertion. The direction $e_x$ is normal to the mirror, so this derivative annihilates every harmonic invariant under interchange of $a,u$. This is why the low Taylor subtraction of §5 is still legitimate. The weighted orthogonal decomposition still takes out the entire space of polynomials through degree one first.

For each $Q_d$ replace the flux in (K7) by the **actual** functional $r\,\partial_x\Re U(P+rZ_d)$. That is the correct term in (K11): the distribution $-(\Delta+1)H_d$ pairs against a smooth function as $r$ times its source derivative in the physical fluid, since the image is outside the fluid. Integrating the cutoff divergence, or excising the pole, adds this functional to the left side of (K11) and does not change its right side. The regular target with leading polynomial $au$ is symmetric on the mirror, so the target for $Q_d$ is zero. Finite polynomial test relations remain the original jet equations. These assignments are unambiguous by (L5).

Keep the chart (K8) and finite calibration, including the initially prescribed imaginary pressure and complex prefix. Choose $i_0$ large, independent of the small $r$. The estimates just proved replace the polynomial-only estimates of §§1–2. They are uniform in $r$ and the allowed homogeneous terms of every new test through $d_0$ are exactly among the calibrated ones. Thus the center defect estimate follows with the very same subtraction and (K6), even though the center was **not** calibrated separately at the new points. The remaining estimates in §§4–6 use only strip analyticity of controls, those uniform bounds, the exact Green formula and the two lowest polynomial levels. For fixed small $r$ the completion and node list do not depend on the auxiliary parameters. Therefore the same two contractions followed by the auxiliary Brouwer step give one physical material with the jet, low pressure, entire two-dimensional eigenspace, fixed prefix and independent strict mismatch of kelvin.md, and in addition
$$
                 \partial_x\Re U_A(X_i^-)=
                 \partial_x\Re U_A(X_i^+)=0\quad\text{for every }i.
$$
The displacement is still smooth and analytic off $P$, obeys (K0) and preserves the seam. The uniform bounds are for all node counts at one fixed scale, and at no point was a decaying point value treated as an exact zero. Each solution pays both members of every selected pair. Count (L1) is still below the threshold required to force identity. The obstruction at a point of the reflected wall is unchanged.

**square.md**

# A quadratic count on each of the specified oblique rays

We keep all the physical conventions of kelvin.md and the exact probes (L2)–(L3) of lattice.md. For clarity the word “quadratic” refers to **inverse physical distance**, not to the index $j$. The new construction will achieve at least $c'_m H_1^{2/3}$ actual pairs with index at most $H_1$ in each fixed direction of the question, for all sufficiently large $H_1$. All estimates used before choosing $r$ are uniform in sufficiently small $r$ and the size of the test list. Fix any $\lambda>1$ for the wall and $1<\lambda_0<\lambda$ for the faster auxiliary cutoffs.

## 1. The perturbed square lattice

Use the same notation as in lattice.md §1 but for each integer $i\ge i_0$ set
$$
 m_i=\begin{cases}
 \operatorname{ord}_2(i),&2^{\operatorname{ord}_2(i)}\le i^{1/4},\\
 0,&\text{otherwise}.
 \end{cases}
$$
For every fixed $m$, all sufficiently large $i$ with $\operatorname{ord}_2(i)=m$ still have that assignment. Use the progression $j_i=2^{m_i}(2l_i-1)$ as before but choose the index for which
$$
 w_i^-=(s_{m_i}\rho_i^-)^2
$$
is nearest to $i$ (smaller index for a tie). Put $w_i^+=(s_{m_i}\rho_i^+)^2$, $\rho_i=\rho_i^-$, $\Delta_i=\rho_i^+-\rho_i^-$. This time it matters that every $s_m=\sin(\pi/[12(m+1)])$ is positive. Uniformly,
$$
 |w_i^\pm-i|\le C r^3 i^{-1/4},\qquad
 \rho_i\asymp\sqrt i/s_{m_i},\qquad
 \Delta_i\asymp r^3/\rho_i^2.                                    \tag{S1}
$$
Indeed the ideal real index has size comparable to $(\sqrt i/(r s_{m_i}))^3$ and has a comparison index within $2^{m_i}$ on rounding in the progression. Compare to that index for the bound on $w_i^-$ by minimality, and use monotonicity to bound the selected index up to a fixed factor. Apply the mean value theorem twice, using $rD\le1$. The $w$ groups are disjoint, and so are the physical index pairs by the progression assignment. We choose the first integer $i_0$ large and then $r$ small, so all follow the prescribed finite prefix.

Counting $i\le c (r s_m H_1^{1/3})^2$ in each fixed progression proves the claimed lower count. Also $j_i\ge c i^{3/2}/r^3$, so the upper count even across the entire list is $O(H_1^{2/3})$. Thus on each fixed ray the squared lengths of the selected schedule sum to infinity by comparison to $\sum_{\operatorname{ord}_2(i)=m}1/i$, and across the entire list the powers $2+\epsilon$ are summable for every $\epsilon>0$. In particular the reciprocal index sum is finite. This is not the critical sector sum for any one of the specified oblique rays.

## 2. Coefficient estimates with the full Helmholtz corrections

Take a real finite test
$$
 q=q_{\rm pol}+\sum_{i,\pm} b_i^\pm Q_i^\pm .                     \tag{S2}
$$
Use the polynomial tests of kelvin.md §3, **enlarged through degree two**. Thus degrees $k=0,1,2$ are unrestricted. For higher $k$, $D_{k+1}$ is odd in $a$ and orthogonal on the hemisphere to the odd-in-$a$ harmonics invariant under swapping $a,u$. Put
$$
 T_y=1+|y|,\quad
 v_*(y)=(1+|y|)^{(B-3)/2}(|y_1|+T_y^{-1})^2e^{-\Psi(|y|)},\qquad
 \|q\|_*=\|v_*q\|_2 .
$$
Here $y=(y_1,y_2)$ is a point on the inverted real plane. For $\|q\|_*\le1$ we claim
$$
 |b_i^-+b_i^+|+|\Delta_i b_i^+|\le C e^{C_0\rho_i^2},\qquad
 |[u]q_{\rm pol}|+|[us]q_{\rm pol}|\le C.                         \tag{S3}
$$
In coefficient notation $(u,s)$ denote the two polynomial variables. The second bound is important because the Fourier test used later will annihilate all other allowed polynomial terms.

### 2.1. Boundary data of an auxiliary harmonic difference

Use an entire function $G(t,s)$ and form
$$
 W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
                     G(t+i x\omega_1,s+i x\omega_2).
$$
This is an auxiliary harmonic function by the spherical expansion of lattice.md §3.2 (which works for any entire function in two variables). It is antisymmetric under $a\leftrightarrow u$ with $\partial_x W(t,0,s)=G(t,s)$. We use functions with rapid decay on the entire quadrant $a,u\ge0$, that is $t\ge|x|$, including first derivatives. Extend
$$
              h(u,s)=W(u/\sqrt2,u/\sqrt2,s),\quad u\ge0,
$$
oddly in $u$. By quadrant uniqueness as in lattice.md, with the odd-in-$u$ Poisson integral of $h$,
$$
 \begin{split}
   \int h Q_\rho^0&=\tfrac12\rho^3G(c_m\rho,s_m\rho),\\
   \int h Q_\rho&=\tfrac12\rho^3
       \left[G(c_m\rho,s_m\rho)+
       \int_0^1 L_\rho(v') (v')^{-3}
                     G(c_m\rho/v',s_m\rho/v')\,dv'\right].         \tag{S4}
 \end{split}
$$
Here $Q_\rho$ denotes (L3) at fixed $m$. The second line uses the actual multiplier, with no approximation of the wave equation.

Such $h$ integrates to zero against the permitted polynomials except possibly their $u$ and $us$ coefficients. Even terms in $u$ give zero. The odd-in-$u$ part of a test harmonic in a constrained degree is odd in both variables $a,u$, and is antisymmetric under interchange: its symmetric part is exactly its orthogonal projection on the swap-invariant odd-in-$a$ harmonics, since the swap preserves inner products on this odd-odd subspace by extension to the sphere. Green's identity with this harmonic and $W$ on the quadrant gives zero boundary pairing. The polynomial vanishes on both faces and the two integrals of its normal derivatives against $W$ agree by the antisymmetries. Truncation at infinity is justified by rapid decay. This proves the assertion because the integral on the full plane is twice that on the positive side. This argument works for all rapidly decaying smooth harmonic differences antisymmetric in the quadrant, not just the entire spherical means.

### 2.2. A paired inverse in the $s^2$ coordinate

Use the entire product $B_*(w)$ of lattice.md §3.3 with the pairs $w_j^\pm$ from (S1) in place of $z_j^\pm$, and similarly $D_j(w)=(w-w_j^-)(w-w_j^+)$ and $B_{*,j}=B_*/D_j$. The same upper and lower bounds hold. In the product estimate replace the sum there by $C r^3\sum j^{-1/4}/|w-j|$ outside the disks. This is uniformly bounded by splitting at $|w|/2$ and $2|w|$, using a harmonic sum on comparable indices where the bound is $C |w|^{-1/4}\log(e+|w|)$ for large $|w|$. The product converges normally, and $B_*(w)$ is bounded by $C e^{2\pi|\Im w|}$. On $|w-j|\le1/4$, $B_{*,j}$ has upper and positive lower bounds.

Use large fixed real constants $A,B_1>0$ independent of the groups, and put
$$
 G(t,s)=e^{-t-A t^2-B_1s^2}
       B_*(s^2)\sum_{j\ge i_0}
              \frac{\alpha_j+\delta_j(s^2-w_j^-)}{D_j(s^2)} ,
 \qquad \|b\|_{\rm seq}=\sup_j j(|\alpha_j|+|\delta_j|).
$$
The symbol $b$ for the auxiliary sequence does not denote the coefficients in (S2). The entire product times the sum in variable $w$ is bounded by $C\|b\|_{\rm seq} e^{2\pi|\Im w|}$ as in (L10). On the spherical arguments in the quadrant the resulting exponent apart from $-t$ is at most
$$
  -A(t^2-x^2\omega_1^2)-B_1 s^2+B_1 x^2\omega_2^2+
                                       4\pi |s x\omega_2| .
$$
Since $t^2-x^2\omega_1^2\ge x^2\omega_2^2$, choosing $B_1>0$ fixed and $A>B_1+8\pi^2/B_1+1$ leaves at most $-B_1s^2/2$. The same decay with polynomial losses holds for derivatives by differentiating the Gaussians and using Cauchy in $w$ on disks of radius one. In particular $\|h/v_*\|_2\le C\|b\|_{\rm seq}$.

For group $i$ set $s=\sqrt w$ near $w=i$, $\rho=s/s_{m_i}$, $t=c_{m_i}\rho$. Divide the right side of (S4) by
$$
                    \tfrac12 \rho^3 e^{-t-At^2-B_1s^2}B_{*,i}(w).
$$
Report its value at $w_i^-$ and its divided difference between the two members with denominator $w_i^+-w_i^-$. The direct term yields $(\alpha_i,\delta_i)$. For $|w-i|\le1/4$ the normalized integral is holomorphic and bounded by
$$
 C r^2\rho_i^{-2}\|b\|_{\rm seq}
    \int_0^1 (v')^{-3/2}e^{-c\rho_i^2((v')^{-2}-1)}\,dv'
 \le C r^2 i^{-1}\|b\|_{\rm seq}.
$$
Indeed $\Re(At^2+B_1s^2)\ge c\rho_i^2$ and the extra exponential in the entire product is at most $e^{2\pi|\Im w|/(v')^2}$, which is absorbed with a constant and a decrease of $c$. The estimate on $L_\rho$ is as in (L8)–(L10). Cauchy controls the divided difference at the same cost. This proves invertibility in the indicated sequence norm by a Neumann series.

Prescribe the pair of pairings in (S4) to be $1,1$ or $0,\Delta_k$ at a selected group $k$ and to vanish elsewhere. On the target disk these values come from the analytic functions $1$ or $\sqrt w/s_{m_k}-\rho_k$. After the same normalization the sequence norm costs at most $C e^{C_0\rho_k^2}$ by the disk bounds and Cauchy, enlarging $C_0$ for the polynomial factors. Write $M$ for the sum of the two exceptional polynomial coefficient moduli in (S3). Integration of (S2) against these duals proves
$$
           |b_i^-+b_i^+|+|\Delta_i b_i^+|
                           \le C e^{C_0\rho_i^2}(1+M).            \tag{S5}
$$
The rate and constants can be taken independent of increasing the starting index $i_0$, since all product, separation and sequence estimates only used uniform upper bounds on the indicated sums and the perturbation sizes.

### 2.3. Removal of the two exceptional moments

Use two more means with
$$
 G(t,s)=e^{-t-A_0 t^2-B_1(s-s_0)^2},\qquad s_0=0,1 .
$$
Take $A_0$ sufficiently large after $C_0$ is fixed. The two $u$ moments coincide and are nonzero. Indeed after integrating in $s$ the translated Gaussian contributes a common nonzero factor, also on the complex shifts by contour translation. The remainder is a nonzero constant times
$$
   \frac12\int_{-1}^1\!\int_0^\infty
       t^2\exp[-(1+i b)t-A_0(1+i b)^2t^2]\,dt\,db
 = \left(\tfrac12\int_{-1}^1(1+i b)^{-3}db\right)
           \int_0^\infty t^2e^{-t-A_0t^2}\,dt .
$$
The parenthesis is $1/4$ and the rotation is valid up to angle $\pi/4$ by the linear decay. The $us$ moments differ by the common $u$ moment, so the matrix is invertible. Against each of these $h$, (S4) and its $\rho$ derivative are bounded by $C e^{-c A_0\rho^2}$ with $c>0$ independent of $A_0$, since $c_m\ge\cos(\pi/12)$. Differentiation under the integral costs just polynomial factors in $\rho/v'$ absorbed with a decrease of $c$. By (S5) the total $Q$ contribution is bounded by
$$
      C(1+M)\sum_{i\ge i_0} e^{-(c A_0-C_0)\rho_i^2}.
$$
Use the group combination
$(b_i^-+b_i^+)Q_i^-+(\Delta_i b_i^+)(Q_i^+-Q_i^-)/\Delta_i$
here and throughout. Choose $c A_0>C_0+1$, then increase $i_0$ so that the coefficient of $M$ after matrix inversion is less than $1/2$. As $\|h/v_*\|_2$ is finite, this proves (S3). The bounds are homogeneous in $\|q\|_*$ by the same calculation, giving uniqueness of representation even for a zero sum.

## 3. A uniform analytic estimate for a smoothed Fourier transform

Use Fourier phase $-i(ku+l s)$ and let $F(k,l)$ be the Fourier transform of the finite $Q$ sum in (S2). In formulas for complex $k$ extend the multiplier in (L11) with $D(k,l)=\sqrt{k^2+l^2}$ on the branch of positive real part (this symbol is local to the present argument). More precisely the multiplier before (L3) is
$$
 \rho^3\frac{D(k,l)-ik}{\sqrt2}
        \exp[-a_m\rho D(k,l)-i\rho(a_m k+s_m l)].                 \tag{S6}
$$
This is the result of the source derivative in the direction $e_x=(-1,1,0)/\sqrt2$. The continuation and differentiation in $\rho$ of (L3) are on regions of absolute convergence.

Fix a even nonnegative smooth cutoff $\chi$ supported on $[-1,1]$ of integral one, positive near zero, with
$$
        \|\chi^{(j)}\|_\infty
              \le C^{j+1}j!\log^{\lambda_0 j}(e+j).
$$
Use the convolution construction of kelvin.md §1 with the exponent $\lambda_0$. For real $L$, fixed real $y=(y_1,y_2)$, put
$$
 \mathcal A(z)=\int_{\mathbb R^2}\chi(b)\chi(d)
        e^{i(b y_1+d y_2)} F(z+b,L+d)\,db\,dd.                    \tag{S7}
$$
We will work in either of the two closed regions
$$
 \begin{array}{ll}
 \Re z\ge K_*,\quad\Im z\le0, &\text{all }L,\\
 \Im z\le0,\quad |z|\le |L|/2,\quad |L|\ge 4K_* .&
 \end{array}                                                       \tag{S8}
$$
Here $K_*$ is a sufficiently large fixed constant. Set $T=|z|+|L|$. Throughout these regions $D(z+b,L+d)$ has real part bounded below by a fixed positive constant, also in fixed small complex neighborhoods of the real $b,d$ square. Indeed for $k=X+iY$, $l=P+iQ$, $X>|Q|$ one has
$$
             \Re\sqrt{k^2+l^2}\ge \sqrt{X^2-Q^2}.
$$
To see this, $(\Re D)^2$ is the larger root of
$w^2-(X^2-Q^2+P^2-Y^2)w-(XY+PQ)^2=0$.
Substitution of $X^2-Q^2$ gives $-(XP+YQ)^2$. This proves the first region estimate and rules out the branch cut there. For the second use the dominance of $|l|$. With **real** $b,d$ one also has
$$
             \Re D(z+b,L+d)-\Im z\ge cT .
$$
Use $\Re D\ge|\Re(z+b)|$ when $L+d$ is real and, when $|L|\ge 3 |z|$ with $|L|$ large, use $\Re D\ge c |L|$. Thus the multiplier (S6), its $\rho$ derivative and the transformed (L3) using it are bounded by $C e^{-c T\rho}$. All such bounds hold for large fixed $K_*$ and $\rho\ge1$. The analytic continuations extend locally to open neighborhoods where strict decay persists.

The estimate that uses cancellation between the different radii is
$$
                |\mathcal A(z)|\le M_y
                     :=C(1+|y|)^C e^{\Psi(|y|)} .                 \tag{S9}
$$
Indeed on the quadrant $a,u>0$ take the harmonic function
$$
 V(a,u,s)=\int \chi(b)\chi(d)e^{i(b y_1+d y_2)}
      e^{-aD(z+b,L+d)-i(z+b)u-i(L+d)s}\,db\,dd.
$$
Use $W=V(a,u,s)-V(u,a,s)$ and its odd boundary extension $h$ as in §2. The same quadrant uniqueness argument of lattice.md §3.2 gives
$$
         \int h Q_\rho^0=\rho^3(\partial_x V)(\rho e_m)
$$
since $2\partial_x V=\partial_x W$ on the diagonal. Thus $\mathcal A$ is precisely the integral of $h$ against the $Q$ part, including (L3).

To bound the functional, write $\Phi_0(R)=R/\log^{\lambda_0}(e+R)$. On the first face $a=0,\ u>0$, $V$ is bounded by
$$
 C e^{-c\Phi_0(|u-y_1|)-c\Phi_0(|s-y_2|)} .
$$
On the other face, for $V(u,0,s)$ the bound is
$$
 C e^{-cu} e^{-c\Phi_0(|s-y_2|)} .
$$
In fact the factor $e^{-aD}$ is bounded by $e^{-ca}$ on the fixed complex neighborhoods of $b,d$. Multiplying the cutoffs by this factor preserves their derivative estimates with this exponential factor and enlarged constants by Cauchy and Leibniz. Integrate by parts in $b,d$, optimizing derivative orders as in (K1). This also proves rapid decay throughout the quadrant including first derivatives at fixed $z,L$, with the extra factors $D,k,l$ bounded for fixed parameters. The same arguments hold with $y$ complex at distance at most a fixed constant from the real plane, using the real parts in the spatial bounds and including bounded exponential factors in the cutoff. Subadditivity of $\Phi$, $\lambda_0<\lambda$ and polynomial losses from $1/v_*$ give $\|h/v_*\|_2\le M_y$ with enlarged constants. Pair with $q$ and subtract the two bounded exceptional polynomial moments as proved in §2. This proves (S9).

## 4. Removing the high-radius tail by a complex frequency estimate

The crude coefficient bound in (S3) grows faster than the individual exponential damping in (S6) at any fixed frequency. We will use analytic estimates for the **whole smoothed sum**, without attempting to bound the high-radius coefficients one by one after that damping.

In (S7) group each pair as at the end of §2. Denote its contribution by $a_i(z)$. The bounds (S3), (S6) and the mean value theorem imply
$$
          |a_i(z)|\le C\exp(C_0\rho_i^2-cT\rho_i).
$$
The constants are independent of $y$ real, and the same holds at bounded complex distance as above. Take $S=(1+|z|^2+L^2)^{1/2}$, and let $\vartheta$ be a smooth real function equal to zero up to 1 and one above 2. For sufficiently small fixed $\epsilon>0$ consider
$$
        \mathcal T(z)=\sum_i \vartheta(\rho_i/(\epsilon S))a_i(z).
$$
The potentially very large terms are all retained, so the estimates in (S8) give
$$
 |\mathcal T-\mathcal A|\le C e^{-cT},\qquad
 |\bar\partial_z\mathcal T|\le C e^{-cT^2},\qquad
 |\mathcal T|\le C M_y.                                          \tag{S10}
$$
Indeed for $\rho_i<2\epsilon S$ one absorbs $C_0\rho_i^2$ in $cT\rho_i$ and sums using $\rho_i\ge c\sqrt i$. The cutoff derivatives are supported where $\rho_i$ is also bounded below by $\epsilon S$, and the $a_i$ are holomorphic. Since the sum for each finite test is finite, $\mathcal T$ vanishes outside a bounded set that can depend on that test. The estimates do not depend on the radius of this set.

On the first region in (S8) put $\zeta=z-K_*$. Multiply $\mathcal T$ by $\exp(i d_0\zeta^2)$ with sufficiently small fixed $d_0>0$ (unrelated to the Taylor degree). The log modulus of this weight is $2d_0\Re\zeta(-\Im\zeta)$, zero on both edges and at most $d_0|\zeta|^2$. The $\bar\partial$ derivative of the product is therefore bounded by $C e^{-c' T^2}$. Extend just this derivative by zero to the plane, and convolve with $1/(\pi z)$. The Cauchy transform is continuous, bounded by a fixed constant by the local integrability of $1/|z|$ and the integrable majorant at infinity, and tends to zero at infinity. By the fundamental solution identity for $\bar\partial$ (integration by parts on punctured disks), subtracting this transform leaves a holomorphic function in the quadrant. The maximum principle on truncated quadrants and (S10) on the edges yield
$$
        |\mathcal T(z)|\le C M_y
                   \exp[-2d_0(\Re z-K_*)(-\Im z)].                \tag{S11}
$$

There is a corresponding estimate for $|\Re z|\ll |L|$ near the real axis when $|L|$ is large. On the lower half disk $|z|\le |L|/2$ take $h_0$ harmonic on the lower unit half disk with boundary values given by a smooth nonnegative nonzero bump on the arc strictly inside $\{\Re w>1/4,\ \Im w<-1/4\}$ and zero elsewhere. It can be obtained by odd extension of the data and disk Poisson integration. It has a smooth harmonic conjugate on the closed half disk. For $|w|\le1/2,\ \Im w\le0$ it is bounded below by $c(-\Im w)$: subtract the two reflected Poisson kernels on the bump, whose denominator product stays comparable to one there. Use the exponential holomorphic weight with log modulus $d_1 |L|^2 h_0(2z/|L|)$. On the arc where this is positive (S11) pays its cost for small $d_1>0$. On the rest of the boundary use (S10). Decrease $d_1$ also to preserve the Gaussian bound for the weighted $\bar\partial$ derivative. The same Cauchy transform argument gives
$$
        |\mathcal T(z)|\le C M_y e^{-c |L|(-\Im z)}
                                   \quad(|z|\le |L|/4,\ \Im z\le0).
$$

For the negative real side use conjugation of (S7) with $z\mapsto-\bar z$, $L\mapsto-L$, using real $q$, even cutoffs and real $y$ (conjugate $y$ as well in the optional complex version). All analytic expressions are the continuations from the real axis. Thus for $z=k-i d$, $0\le d\le1$, $k\in\mathbb R$, $T'=|k|+|L|$ sufficiently large,
$$
        |\mathcal A(k-i d)|\le C M_y e^{-cT' d}.                   \tag{S12}
$$
In fact if $|k|\ge |L|/8$ use (S11) or its reflection, and otherwise use the half disk. The small discarded portion of (S10) also satisfies this bound. The analytic branch used here is consistent across the strip pieces since $\Re\sqrt{(k-i d+b)^2+(L+d')^2}>0$ for the unit translations in the real frequency variables at such high frequencies. The half-disk argument is needed for (S12) to hold uniformly, including near $k=0$.

## 5. Return to a weighted analytic estimate on the inverted plane

Write $\psi(t)=\int\chi(b)e^{-ibt}\,db$ and, for fixed real $y$,
$$
              f_y(\xi)=q(\xi)\psi(\xi_1-y_1)\psi(\xi_2-y_2).
$$
For each finite test this is a Schwartz function. Its ordinary Fourier transform at $(k,L)$ equals $\mathcal A(k)$ at high frequencies, by (S7), evenness of $\chi$ and the fact that the polynomial part contributes only on the fixed unit square. Choose an even real smooth function $\gamma$ on the line equal to one on $[-1,1]$ and zero outside $[-2,2]$, with the same derivative bounds as $\chi$, by convolution. Use the square Fourier cutoff $\Gamma(\xi)=\gamma(\xi_1)\gamma(\xi_2)$ and at scale $S_0$ set $\Gamma_{S_0}(\xi)=\Gamma(\xi/S_0)$. The differences $\Gamma_{2S_0}-\Gamma_{S_0}$ are supported where $S_0\le\max(|k|,|L|)\le4S_0$.

We first prove that for $S_0\ge C_* T_y$ and real or complex $w$ with $|w|\le c_*$ the inverse transform of such a difference times $\widehat f_y$, at $y+w$, has modulus at most
$$
                       C M_y e^{-c S_0}.                          \tag{S13}
$$
Here $C_*$ is large enough and $c_*$ small enough. For fixed real $L$ deform only the $k$ integral from the real axis to $\Im z=-1$. In the frequency multiplier difference replace its $k$ dependence $g(k)$ by the Taylor polynomial
$$
                 \widetilde g(k-i d)=
                 \sum_{j=0}^{J}\frac{(-i d)^j}{j!}g^{(j)}(k),
                      \qquad J=\lfloor S_0\rfloor .
$$
This extension has the same projected real support. It is bounded uniformly and $|\bar\partial\widetilde g|\le C e^{-C' S_0}$ for any fixed $C'$ at sufficiently large $S_0$, because only the last differentiated term remains and the derivative bound gives a polynomial factor times
$(C\log^{\lambda_0}(e+J)/S_0)^J$.
All terms in the real square surrounding zero where (S12) would not be valid vanish identically. Thus the deformation by Green's formula uses only the holomorphic continuation on the support, with no branch crossing. The factor $e^{i z(y_1+w_1)+iL(y_2+w_2)}$ costs at most $e^{d(|y|+c_*)+8c_* S_0}$. On the lower line (S12) pays this by choice of $C_*,c_*$. In the area error use also the $\bar\partial$ bound just proved. Integration over the support and absorption of polynomial factors prove (S13).


Set $S_0=C_* T_y$. Sum (S13) over its dyadic enlargements. These entire frequency shells give a normally convergent high part on $|w|\le c_*$, agreeing on real points with the actual high part of $f_y$. On $|w|\le c_*/S_0$ the inverse kernel of the remaining $\Gamma_{S_0}$ is bounded by
$$
      C S_0^2\exp[-c\Phi_0(S_0|y-\xi|)]
$$
at $y+w-\xi$, by the derivative estimates or the sinc product proof of (K1). Since $\psi(0)=1$, we can divide by both $\psi$ factors near $y$. This gives analytic control of $q$ there. In fact
$$
    \sup_{|w|\le c_*/S_0} v_*(y)|q(y+w)|
       \le C\int K(y,\xi) v_*(\xi)|q(\xi)|\,d\xi+C e^{-c S_0},
 \qquad
    K(y,\xi)=T_y^2 (1+T_y|y-\xi|)^{-8}.                           \tag{S14}
$$
Indeed $v_*(y)/v_*(\xi)\le C(1+T_y|y-\xi|)^C e^{\Phi(|y-\xi|)}$ by the zero-line factors and subadditivity. The latter cost is absorbed by the faster $\Phi_0$ decay. In the high part $M_y v_*(y)$ is only polynomial by (S9). This proves (S14) after enlarging constants. In particular the left side is at most $C T_y$ by Cauchy–Schwarz.

As in (K1) the mass near the zero line is uniformly small. For precision put $E_\delta=\{|y_1|\le\delta/T_y\}$. One has $\sup_y\int K(y,\xi)d\xi<\infty$ and
$$
                \sup_\xi\int_{E_\delta} K(y,\xi)\,dy\le C\delta .
$$
On $|y-\xi|\le T_\xi/2$ the scales are comparable and this follows by integrating the rescaled kernel on the strip. On the complement $|y-\xi|\ge1/2$, bound $K$ by $C(1+|y-\xi|)^{-8}$ and the width by $2\delta$. Squaring (S14) by weighted Cauchy–Schwarz and integrating gives $\int_{E_\delta} v_*^2 |q|^2\le C\delta$, also for the exponentially small error. Outside this strip $v_*\le C_\delta W$ where $W^2=y_1^4 |y|^{B-3}e^{-2\Psi(|y|)}$ is the original weight (not the auxiliary harmonic function). Choosing a fixed sufficiently small $\delta$ proves, by homogeneity,
$$
 \|q\|_*\asymp\|q\|_{\mathcal H},\qquad
  \sup_{|w|\le c/T_y}|q(y+w)|\le C T_y v_*(y)^{-1}\|q\|_{\mathcal H}.
                                                                  \tag{S15}
$$
This estimate has no dependence on the number of point pairs.

## 6. Returning to the actual displaced physical wall

We give the details that change in (K1)–(K13). Close the space (S2) in the original $\mathcal H$ norm. Evaluation and differentiation on compact sets follow from (S15) by normal convergence. On the real plane every fixed derivative of an element of the unit ball is bounded by a fixed polynomial in $1+|y|$ times $e^{\Psi(|y|)}$. At zero the homogeneous coefficients on the unit disk have bounds $C C_1^j$ from a **small** fixed complex disk. This suffices for (K6), since there $r/S$ is arbitrarily small, including the gain for a fixed number of deleted homogeneous degrees. The physical probes are (L2) and the multipoles (K2), and the expansion and analytic continuation in §4 of lattice.md apply with the following adjusted estimates.

In the proof of (K4), write $\xi=y$, $R=|\xi|$, and suppress a unit test norm. Use the ordinary homogeneous expansion for $R$ smaller than a fixed small number $b_0>0$ inside the disk of convergence from (S15). There the correction is $O((r/R)^2)$ as before. For $R\ge b_0$, split the dilation integral in the proof of (K4) at $t=b_0/(4R)$ and $t=1/2$, taking $b_0$ sufficiently small. On the first part the Taylor tail from degree $j$ costs $(C tR)^j$ with a fixed extra factor. On the next part the removed terms after multiplication by $t^{-j}$ cost $C^j(1+R)^j$, and the value term costs $C^j(1+R)^{j+C} e^{\Psi(R/2)}$. On the final part $1/2\le t\le1$, use
$$
       v_*(\xi)/v_*(t\xi)\le C,\qquad
       \|v_*(\cdot)q(t\,\cdot)\|_2\le C\|q\|_* .
$$
Both follow by monotonicity of $\Psi$ and comparison of the polynomial factors, then the change of variables. Thus the value term there after multiplication by $t^{-j}$ costs $C2^j$ in the star norm. The removed terms and directly omitted lower degrees in (K2) have the same polynomial costs as above. After multiplication by $(r/R)^{2j}/(2^j j!)$ the high-radius pieces are summable at cost $C r^2$ in the star norm, by the gap $\Psi(R)-\Psi(R/2)$ and $R\ge b_0$. Consequently (K4) holds with $v_*$ replacing $v$ and the same power $r^{2\beta_{\rm cut}}$ for $S=r^{\beta_{\rm cut}}$.

For complex arguments near $\xi$ of radius $c\min(R,(1+R)^{-1})$, the same formulas give pointwise bounds by $C(1+R)^C e^{\Psi(R)}$ for the entire corrected sum of (K3) on $r/S\le R$ in this local continuation. Indeed (S15) applies at $t\xi$ as well, with the perturbed argument multiplied by $t$. The bilinear radial square remains comparable in modulus to $R^2$. The earlier bounds on the three intervals hold with additional constants to power $j$ and with the final value term estimated by (S15). The small-$R$ Taylor calculation can be used on a slightly smaller fixed disk if needed. Thus (K5) and its derivative estimate hold with
$$
  V(\xi)\text{ replaced by }C(1+R)^C e^{\Psi(R)},\qquad
             \delta_Y=c\, r/[R(1+R)^2].
$$
Indeed the change of the inverted variable on the associated tangential disks has precisely the preceding size, and the Cauchy recurrence in $a$ is unchanged. These continuations agree with the actual tests by the exterior series and real analytic uniqueness, as established in lattice.md. No entire-function estimate independent of the real base point is used.

Use the same $X_0$ family of §4 of kelvin.md, now prescribing at the finite start also the zero real quadratic pressure coefficients. Take all prescribed moment equations through $d_0$ there, with compatible higher coefficients through this finite order still free. Add one independent complex finite observation at the central point $P+(D+1)^{-1}e_z$, with target $\partial_x U_A=1$. This point is different from every prescribed tilted point and lies in the protected chart. Its independence is exactly the finite observation result of illumination.md. Include it among the auxiliary parameters for the final Brouwer step. This makes the failure on the central ray explicit.

For (K7) retain **all** polynomial tests through $n=3$. The target remains the degree-two regular solution with leading polynomial $au$. On the enlarged space define the physical reading for a pole by (L2) and the cutoff Green identity in lattice.md §5, namely $r\,\partial_x\Re U(P+r Z_d)$. The target is zero on every pole. For any finite combination the homogeneous Taylor tests through any order are allowed because of the harmonic pairing argument of lattice.md §5. The center estimate after finite low subtraction is therefore valid with no extra finite point constraints in the pre-calibration.

Apply (K9) with the new closed test space. It is still analytic off $P$ and smooth everywhere, with (K0), all the stated $C^j$ displacement costs and the same physical $L^1$ cost. The derivative estimates from (S15) give only polynomial losses against the remaining exponential. In particular $|a_p(Y)|<\delta_Y/2$ uniformly for $0<|Y|\le S$ for small $r$: at large $R$ the height is $O(r^m)$ times a fixed polynomial times $e^{-\Psi}$ plus the Gaussian term, while at $R\le1$ the displacement has the high-order zero in (K9). The shell estimate, including its Lipschitz version, and (K11)–(K13) follow unchanged in order. The quadratic error from (K5) now costs extra powers of $1+R$, harmless as the integrand has at least one remaining $e^{-\Psi}$ and the same small-radius behavior. The Gaussian replacements absorb the new polynomial losses too.

Let $\mathcal P_0$ now be all real polynomials through degree two and $\mathcal P_1$ its weighted orthogonal complement in the enlarged space. On the exact low graph, the true wall factor in (K13) satisfies
$$
 Q_p(Y)=Y_1+O(|Y|^3),\qquad
 |Q_p-Q_{p'}|\le C r^{m-J}|Y|^3\|p-p'\|_{\mathcal H}.
$$
Indeed the true pressure through degree two is exactly $u$ in its real part by the regular harmonic resolution and the flat wall jet. Use $C^3$ pressure bounds here, choosing the fixed order $J$ before $m$ to cover this one additional derivative and the corresponding pullback estimates. Thus the cost in (K13) of replacing $Q_p/r$ by $\xi_1/R^2$ is Lipschitz $O(r^2)$, because
$$
        r^2 |\xi_1|^3 R^{B-4} e^{-2\Psi(R)}\le C r^2 v_*^2 .
$$
For $R\ge1$ the quotient after removing $r^2$ is bounded by $C/(R(|\xi_1|+(1+R)^{-1}))$; for $R\le1$ use $B\ge8$. This is the reason to keep the extra low degree. For low tests on the whole input ball the off-constraint perturbation still costs $O(r^{m-J-1})$ by the preserved exponential, since the low tests are polynomials of fixed degree at most two. Equations (K4), (S15) and $W\le v_*$ for the weight give the remaining leading inner product and small Lipschitz errors as in kelvin.md. The two contractions and the auxiliary finite-dimensional calibration therefore work with this one changed low subspace. For continuity on the low graph use the same proof with the continuous $C^3$ pressure remainder and the new domination displayed above.

The result is one legal material for each fixed finite initial prescription with the whole pressure and spectral conditions, (9), (K0), the finite complex prefix, the prescribed nonzero central derivative and **both** exact real readings zero at every selected pair in §1. It retains the strict failed reflected wall test, so there is no equality of complex far fields. There is no assertion of a common family for growing initial prescriptions. The inverse-frequency estimate used the tilted component $s_m\ne0$ in the choice of pairs, and does not justify making the divergent second-power count on the central ray.


**arbitrary.md §1**

## 1. The nonzero arc and the exact exponent

In addition to the complex prefix minus readings, take
$$
 \mathcal C=\{P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y):
                                         0\le\theta\le\pi/12\}.
$$
It is disjoint from the prefix, contained in the common visible chart, and at positive distance from the central wall and from its reflection. At the finite start we can ensure $\Re\partial_x U>3/4$ throughout $\mathcal C$ while keeping all the finite equations. Here are the details of the small addition to illumination.md.

For a fixed receiver, append to the finite complex pressure and point coordinates the entire restriction of $\partial_x U$ to $\mathcal C$, in the uniform norm. The span of the plane responses from the available open cap is dense in this product. In the annihilator proof of illumination.md an extra term is a finite complex measure on the arc applied to $\partial_x U$. The corresponding field is the integral of the source $x$ derivative of the Dirichlet Green function against this measure. It is locally integrable near the arc, since the free derivative singularity has order two in dimension three and the correcting term is smooth there. It gives the corresponding far-field pairing by the same Green identity. Rellich and continuation force the combined auxiliary field to vanish off the finite points and arc: removing a finite smooth compact arc and finitely many points leaves the connected three-dimensional exterior connected, by small polygonal detours or general position of paths. The point derivatives are therefore zero as in illumination.md. In a neighborhood of the arc the combined function is locally integrable and zero almost everywhere. Applying the operator distributionally implies the measure paired with $\partial_x$ is the zero distribution. Tests of the form $x f(y,z)$ times a cutoff, with $f$ arbitrary near the arc, give the zero measure. The wall part vanishes by the original argument. This proves the claimed density by separation.

Approximate the desired vector, including constant one on the arc, after subtracting the direct response. Correct the finite coordinates exactly by a previously chosen finite basis whose map into continuous arc functions is bounded. The further coefficient splitting, insertion of cancelling pairs for the finite derivative rank, and perturbation to generic positions use only finitely many directions. The response on the arc changes by arbitrarily little by continuity. In the plate limit and then in the positive-width construction, convergence on a fixed neighborhood of the arc controls the restriction uniformly. Thus retain the arc margin in the whole small finite calibration box. The independent failed reflected-wall test of receiver.md is also retained. The infinite small correction will leave $\Re\partial_x U>1/2$ on the arc. Here one may initially make the finite approximation error less than $1/16$.

Conversely for a smooth wall with the indicated tangent and a visible radial segment to that arc, nonvanishing at its point on the $m$th ray precludes even the weak pair condition on a list violating (U1). For precision we give the sharp angular argument, distinct from the uniform narrower sector of sector.md. Use the real holomorphic projection described there and a parameter
$$
 z=(D_1+w^{1/\alpha_m})^{-1},\quad \Re w>0
$$
with $D_1$ sufficiently large for this one wall. If $z=x+i y$, then
$$
       |y|<\tan\psi_m(x-D_1|z|^2),\qquad x\asymp |z|.
$$
For a real wall point $Y$ write $Y-P=l e_m+V$ with $V\perp e_m$ and $e_m=(a_m,a_m,\gamma_m)$ in the orthonormal frame. When $|Y-P|\le C |z|$ the graph and $e_m\cdot e_a=a_m$ give
$$
         |V|\ge \tan\psi_m\, l-C'|z|^2.
$$
Indeed the tangential-to-$e_m$ component of $e_a$ has length $\cos\psi_m$. The two linear factors of $(z-l)^2+|V|^2$ are bounded below by $c|z|^2$: use $|x-l|\ge |z|^2$ or the displayed margin with $D_1$ large. At $l=x$ the squared distance avoids the negative real cut. Farther sources satisfy the elementary distance bound by the triangle inequality for the two factors when $C$ is large. Hence the genuine layer potential and its derivative have a holomorphic branch of at most fixed power growth in $1/|z|$, as in sector.md. Division by a sufficiently high power of $1+w$ gives a bounded holomorphic function. On the real tail each successful disjoint pair gives a distinct zero with
$$
        w=(1/z-D_1)^{\alpha_m}\asymp j^{\alpha_m/3}.
$$
Blaschke requires (U1), since identity on the small radial interval would continue to the nonzero arc reading. This is necessity under the nonzero arc test only.

**cost6-joint.md**

# 同一壁同时支付每个方向的正临界权

以下是 square 第 1 节和第 2.2 节的替代构造，仍然使用原题每个指定的 \(2\)-进方向、真实两端点和波数 \(K=1\) 的完整 (L3)。不同方向将大量使用同一段 \(s^2\) 整数；以 \(t^2\) 的半平面有理插值同时区分它们。这里 \(t,s\) 为倒置空间的坐标，\(x\) 是镜面法方向，\(a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\)。

## 1. 同时的无限清单与承重有限块

用 arbitrary 的记号
\[
 \lambda_m=\pi/[12(m+1)],\quad \gamma_m=\sin\lambda_m,\quad
 c_m=\cos\lambda_m,\quad \psi_m=\arcsin(c_m/\sqrt2),\quad
 \alpha_m=\frac{\pi}{2\psi_m},\quad \kappa_m=c_m^2/\gamma_m^2 .
\]
有 \(2<\alpha_m\le\alpha_0<3\)，
\(\alpha_m-2\le C/(m+1)^2\)，
\(\gamma_m\asymp (m+1)^{-1}\)，
\(\kappa_m\asymp(m+1)^2\)。
取充分大的固定正整数 \(M\)，**独立于小尺度 \(r\)**。定义组
\[
                i=(n,m),\qquad
        n\ge e^{M^2},\qquad 0\le m\le(\log n)^{4/5},\qquad n,m\in\mathbb Z .        \tag{J1}
\]
每个方向包含所有足够大的整数 \(n\)，每个 \(n\) 对应的方向集记为 \(I_n\)。

取 \(r>0\) 足够小，\(rD\le1\)。在 \(j=2^m(2\ell-1),\ \ell\ge1\) 中取最接近正实数
\[
                     \frac12\left(\frac{\sqrt n}{r\gamma_m}-D\right)^3
\]
的整数，等距时取较小者，记 \(j_i\)。取原观测点
\[
 \rho_i^\pm=r(D+(2j_i+v)^{1/3}),\quad
 X_i^\pm=P+(r/\rho_i^\pm)e_m,\qquad v=0,1 ,
\]
依次为负、正端点，\(e_m=c_m e_t+\gamma_m e_s\)。记
\[
 w_i^\pm=\gamma_m^2(\rho_i^\pm)^2,\qquad
 \rho_i=\rho_i^-,\qquad \Delta_i=\rho_i^+-\rho_i^- .
\]
则
\[
 \begin{split}
 |w_i^\pm-n|&\le C r^3 2^m\gamma_m^3/\sqrt n
                         \le C r^3 n^{-1/4},\\
 \rho_i&\asymp\sqrt n/\gamma_m,\qquad
 j_i\asymp n^{3/2}/(r\gamma_m)^3,\qquad
 \Delta_i\asymp r^3/\rho_i^2 .                                      \tag{J2}
 \end{split}
\]
这是因为实目标指标与 \(n^{3/2}/(r\gamma_m)^3\) 可比，圆整至多移动 \(2^m\)，且 \(2^m\le e^{C(\log n)^{4/5}}\)。用中值定理先估 \(\rho\) 增量再估 \(w\) 即得。增大 \(M\) 使第一行远小于 \(1/8\)。每方向的 \(n\) 不同保证格点不同，异方向由进位数区分。全部格点可由减小 \(r\) 置于预选的固定有限前缀之后。计数有
\[
                \#\{i:\rho_i\le T\}\le C T^2\sum_m\gamma_m^2
                                              \le C' T^2 .           \tag{J3}
\]
不要求不同方向的 \(w\) 坐标互相分离。


每个方向的有限块 \(e^{(m+M)^2}\le n\le e^{2(m+M)^2}\) 都在 (J1) 清单内。记该块的权为 \(W_m^{\rm blk}\)，全选中方向临界权
\[
                 W_m=\sum_{i=(n,m)}j_i^{-\alpha_m/3}
\]
满足
\[
        0<c_M r^{\alpha_0}\le W_m^{\rm blk}\le W_m\le C_M r^2,\qquad 0<r\le1.          \tag{J4}
\]
事实上由 (J2) 权与
\((r\gamma_m)^{\alpha_m}\sum_n n^{-\alpha_m/2}\)
可比。在所取有限块内，
\(e^{-C M^2}\le n^{-(\alpha_m-2)/2}\le1\)，
\(\sum_n1/n\asymp(m+M)^2\)，
\(\gamma_m^{\alpha_m}\asymp(m+1)^{-2}\)。
这给出下界。上界用 \(\alpha_m-2\asymp (m+1)^{-2}\) 及 \(\sum_{n\ge1} n^{-\alpha_m/2}\le 1+2/(\alpha_m-2)\)。此处指数差的双向比较由 \(\arcsin(c_m/\sqrt2)\) 在 \(c_m=1\) 附近的一阶展开与 \(1-c_m\asymp(m+1)^{-2}\) 得到。这给 (J4)。所以对一件最终选定的真材料，权下界是正数，不依赖方向。下界不要求在任意趋零的尺度中保持。如果只考察每方向有限成功行，只数上述有限块已足够。

## 2. 最终需要的系数界

令 \(Q_i^\pm\) 是 lattice (L3) 对以上实际参数的探针，且
\[
 q=q_{\rm pol}+\sum_{i,\pm} b_i^\pm Q_i^\pm,\qquad
 \|q\|_*=\|v_* q\|_2 .
\]
只对有限组合证明统一界。多项式、\(v_*\) 按 square 第 2 节，即 \(T_y=1+|y|\)，允许所有二次以下及二次项，高阶只允许谐延拓满足相应正交的项。目标是同一 (S3)：
\[
 \begin{split}
  |b_i^-+b_i^+|+|\Delta_i b_i^+|
                   &\le C e^{C_0\rho_i^2}\|q\|_*,\\
  |[u]q_{\rm pol}|+|[us]q_{\rm pol}|
                   &\le C\|q\|_* .                                  \tag{J5}
 \end{split}
\]
常数独立于小 \(r\)、足够大的 \(M\)、有限组合及方向。此处使用成组范数，若单独取 \(|b_i^+|\) 必须保留 \(\Delta_i^{-1}\)；对固定 \(r\) 此损失可并入指数，后续运算仍用成组界。

### 2.1 同一 \(n\) 的有理插值

当 \(I_n\) 非空，记 \(z_{nm}=n\kappa_m\)。取
\[
 P_{nm}(Z)=
 \prod_{\ell\in I_n,\ \ell\ne m}
    \frac{Z-z_{n\ell}}{Z+z_{n\ell}}
    \frac{z_{nm}+z_{n\ell}}{z_{nm}-z_{n\ell}} .
\]
于是 \(P_{nm}(z_{n\ell})=\delta_{m\ell}\)。并且
\[
      \sup_{\Re Z\ge-1}\sum_{m\in I_n}|P_{nm}(Z)|
                          \le e^{C(\log n)^{4/5}}\le C_\epsilon n^\epsilon
                                    \qquad(\epsilon>0).               \tag{J6}
\]
为证此式，把 \(\kappa_m=\cot^2(\pi/(12(m+1)))\) 在实 \(m\ge0\) 上微分，其导数与 \(m+1\) 可比。因此
\[
       \frac{|\kappa_m-\kappa_\ell|}{\kappa_m+\kappa_\ell}
          \ge c\frac{|m-\ell|}{m+\ell+2}.
\]
以 \(L_n=\lceil(\log n)^{4/5}\rceil\) 计，右端的倒数乘积由将所有 \(0\le\ell\le L_n,\ \ell\ne m\) 补齐后得到的
\((C L_n)^{L_n}/(m!(L_n-m)!)\le e^{C'L_n}\)
控制。\(\Re Z\ge-1\) 上变量部分每因子模至多 \(1+2/(z_{n\ell}-1)\)，乘积一致有界。再吸收 \(I_n\) 的个数即得。


### 2.2 两个坐标合成的调节函数

对每个组指定系数 \(\mu_i,\nu_i\)，用范数
\(\|b\|_{\rm seq}=\sup_{i=(n,m)} n(|\mu_i|+|\nu_i|)\)，
这里 \(b\) 为插值输入，不是 (J5) 中的探针系数。记
\[
 \begin{split}
   B_n(w)&=\left(\frac{\sin\pi(w-n)}{\pi(w-n)}\right)^4,\\
   H(Z,w)&=\sum_{n\ge e^{M^2}} B_n(w)
        \sum_{m\in I_n}P_{nm}(Z)\,[\mu_{nm}+\nu_{nm}(w-n)] .
 \end{split}
\]
选择 \(\epsilon=1/8\)。在 \(\Re Z\ge-1\) 有
\[
 |H(Z,w)|\le C\|b\|_{\rm seq} e^{4\pi|\Im w|}
                    \sum_{n\ge e^{M^2}}\frac{n^{-1+\epsilon}}{(1+|w-n|)^3}
             \le C'\|b\|_{\rm seq}e^{4\pi|\Im w|}.                    \tag{J7}
\]
这是 (J6) 和正弦在小盘及其外的直接估计。级数局部正规收敛，关于 \(w\) 整，关于 \(Z\) 在所需半平面全纯。对整数 \(n\ge e^{M^2}\)，\(|w-n|\le1\) 时首界中的和不超过 \(C n^{-1+\epsilon}\)：指标至少 \(n/2\) 时直接提权，低指标部分由 \(C n^{-3+\epsilon}\) 控制。

对 \(i=(n,m)\) 写 \(h_i(w)=H(\kappa_m w,w)\)。在 \(|w-n|\le1/2\)，其到二阶导数至多 \(C n^{-1+\epsilon}\|b\|_{\rm seq}\)，由 Cauchy 即得。且
\[
          h_i(n)=\mu_i,\qquad
          |h_i'(n)-\nu_i|\le C n^{-2+\epsilon}\|b\|_{\rm seq}.
\]
事实上 \(B_n'(n)=0\)，其余 \(B_k\) 有四阶零，误差仅来自
\(\partial_w\sum_{\ell\in I_n} P_{n\ell}(\kappa_m w)\mu_{n\ell}\)
在 \(n\) 的值，此处可在 \(|w-n|\le n/2\) 用 (J6) 和 Cauchy。故直接读出
\[
               h_i(w_i^-),\quad
             \frac{h_i(w_i^+)-h_i(w_i^-)}{w_i^+-w_i^-}
\]
的序列算子在上述范数中与恒等相差至多
\(C\sup_{n\ge e^{M^2}}(n^{-1+\epsilon}+r^3 n^{-1/4+\epsilon})\)。
用的是二阶导数和 (J2)，两端点的微小间距没有产生额外损失。

### 2.3 调和差与精确 Helmholtz 读数

取固定 \(B_1>0\)，再取固定 \(A>B_1+32\pi^2/B_1+1\)。令
\[
   G(t,s)=e^{-t-At^2-B_1s^2}H(t^2,s^2),\qquad
   W(t,x,s)=x\,\mathop{\rm avg}_{\omega\in S^2}
                     G(t+i x\omega_1,s+i x\omega_2).
\]
\(G\) 不必在第一个变量为整函数。对 \(t\ge|x|\)，第一变量平方的实部至少零，由 (J7) 在整个积分集的一邻域内全纯。对于每个有界实紧集可取一个统一邻域，故 \(W\) 实解析。于 \(x=0\) 附近逐项展开，得到
\[
     W=\sum_{\ell\ge0}\frac{(-1)^\ell x^{2\ell+1}}{(2\ell+1)!}
                         (\partial_t^2+\partial_s^2)^\ell G .
\]
由此为调和函数，恒等定理给整个开象限 \(t>|x|\) 内调和。交换 \(a,u\) 即 \(x\to-x\)，所以 \(W\) 反对称。


(J7) 给出的指数除 \(-t\) 外不超过
\[
     -A(t^2-x^2\omega_1^2)-B_1s^2+B_1x^2\omega_2^2
                            +8\pi |sx\omega_2|\le -B_1s^2/2 .
\]
这里用 \(t^2-x^2\omega_1^2\ge x^2\omega_2^2\) 和上述 \(A\)。一阶导数也仅多项式损失，因在 \(Z,w\) 各取半径 \(1/4\) 的 Cauchy 盘即可。照 square 第 2.1 节，以
\(h(u,s)=W(u/\sqrt2,u/\sqrt2,s)\)
在 \(u>0\) 定义并沿 \(u\) 作实奇延拓，有
\(\|h/v_*\|_2\le C\|b\|_{\rm seq}\)。由该节的象限 Green 恒等式，它对所有允许多项式的积分均为零，至多除去 \(u,us\) 两个系数。所需光滑性和衰减在上面已验证。

以下用真实 \(K=1\) 的 (L3)，
\[
 Q_\rho=Q_\rho^0+\int_0^1 L_\rho(v) Q_{\rho/v}^0\,dv,\quad
 L_\rho(v)=\sum_{j\ge1}
     \frac{(-r^2/(4\rho^2))^j}{j!(j-1)!}\,v^{3/2}(1-v)^{j-1}.
\]
按 square (S4)，与 \(h\) 配对得
\[
 \int h Q_\rho=\tfrac12\rho^3
   \left[G(t,s)+\int_0^1 L_\rho(v)v^{-3}G(t/v,s/v)\,dv\right],
       \quad (t,s)=\rho(c_m,\gamma_m).                                 \tag{J8}
\]
其对 \(Q_\rho^0\) 的等式来自半空间 Poisson 积分 \(V_h(a,u,s)\) 与象限调和差的一致性，
\(V_h(a,u,s)-V_h(u,a,s)=W(t,x,s)\)。
两边有相同的两个面值，均有界，故零面差奇延拓成有界整调和函数而为零。在 \(x=0\) 的 \(x\) 导数给两倍因子。(J8) 的第二项是对原探针完整核的积分，未将物理 Helmholtz 问题换成静态问题。

在 \(|w-n|\le1/4\) 取 \(s=\sqrt w,\ \rho=s/\gamma_m,\ t=c_m\rho\)，正轴正支。把 (J8) 除以
\[
                      \tfrac12\rho^3 e^{-t-At^2-B_1s^2}.                \tag{J9}
\]
直项正是 \(h_i(w)\)。归一化积分项在此盘全纯，由 \(|L_\rho(v)|\le C r^2\rho_i^{-2}v^{3/2}\)、(J7) 及
\(\Re(At^2+B_1s^2)\ge c\rho_i^2\)
知其模至多
\[
 C r^2\rho_i^{-2}\|b\|_{\rm seq}
       \int_0^1 v^{-3/2}e^{-c'\rho_i^2(v^{-2}-1)}\,dv
                      \le C r^2 n^{-1}\|b\|_{\rm seq}.
\]
其中 \(e^{4\pi|\Im w|/v^2}\) 由大 \(n\) 吸收，只留下固定常数。在半径 \(1/8\) 的小盘上用 Cauchy，其一阶导数有同型界。故以 \(w\) 为差商变量，积分项的两读数算子范数为 \(O(r^2)\)。先取 \(M\) 充分大，再取 \(r\) 小，合并第 2.2 节的直项估计，整个归一化读数算子由 Neumann 级数可逆，逆范数至多 2。


### 2.4 系数和两个例外矩

归一 \(\|q\|_*\le1\)，记 \(M_1=|[u]q_{\rm pol}|+|[us]q_{\rm pol}|\)。固定一组 \(i\)，要 (J8) 在其两点取 \(1,1\) 或 \(0,\Delta_i\)，在其余全部组取零。相应目标由 \(1\) 或 \(\sqrt w/\gamma_m-\rho_i\) 在目标盘上给出。除以 (J9) 后，目标的值和差商在序列范数至多 \(C e^{C_0\rho_i^2}\)：在半径 \(1/4\) 的盘上普通上界和 Cauchy 足够，所有固定多项式因子均吸收。由上面的逆构造 \(h\)，与整个 \(q\) 配对得
\[
                |b_i^-+b_i^+|+|\Delta_i b_i^+|
                         \le C e^{C_0\rho_i^2}(1+M_1).                \tag{J10}
\]
常数独立于增加 \(M\) 或减小 \(r\)。

用 square 第 2.3 节的两个固定函数
\(G(t,s)=e^{-t-A_0t^2-B_1(s-s_0)^2}\)，\(s_0=0,1\)，
作同样的球平均。两个 \(u\) 矩相同，均为非零常数倍的
\[
             \left(\tfrac12\int_{-1}^1 (1+i v)^{-3}dv\right)
                       \int_0^\infty t^2 e^{-t-A_0t^2}dt>0 .
\]
两者的 \(us\) 矩之差等于共同的 \(u\) 矩。因此矩阵可逆。两平均的 (J8) 及其 \(\rho\) 导数在每组之间均至多 \(C e^{-c A_0\rho_i^2}\)，因为 \(c_m\ge\cos(\pi/12)\)，原 \(L_\rho(v)\) 及其导数只带多项式损失。把探针和写成
\[
             (b_i^-+b_i^+)Q_i^-+
                       (\Delta_i b_i^+)(Q_i^+-Q_i^-)/\Delta_i.
\]
由 (J10) 选择固定 \(A_0\) 使 \(c A_0>C_0+1\)，再增大固定 \(M\)，由 (J3) 与 \(\rho_i\gtrsim e^{M^2/2}\) 使
\(\sum_i e^{-(cA_0-C_0)\rho_i^2}\)
任意小。两式解回 \(M_1\)，吸收 \(M_1\) 的系数，得到 \(M_1\le C\)，再代回 (J10) 并齐次化即为 (J5)。

## 3. 接回物理校准

在 square 第 3 节以后沿用其 \(T_y=1+|y|\) 和 \(v_*\)。其系数输入 (S3) 已在 (J5) 证明，且 (J3) 足以逐处求和。具体地，将组按 \(\rho_i\) 非降排序，若并列任意打破并列，则 \(\rho_i\ge c\sqrt{i}\)（此处 \(i\) 表示新顺序），排序不改变任何观测点或方向。各个 \(s_m=\gamma_m,\ c_m=\cos\lambda_m\)、\(\rho_i\)、\(\Delta_i\) 满足该稿的统一方向和实际组间距假设。该稿的 Fourier 尾估计用的仅为 (S3)、这个排序下界和 (L3)；切勿对相异方向假设同一 \(w\) 排列仍成立。后续物理结论还依赖 square 的全链、Kelvin 非线性校准与有限基体，它们未在此稿独立审核。

若按 arbitrary 第 1 节同时保留一条非零外弧，则其有限反查给每个方向权的统一**上界**。上述 (J4) 给同一尺度下的统一正**下界**，二者相容。没有任何固定方向的临界和发散，因而不由本构造推出真匹配。

**joint-close.md**

# Putting the common positive weights on one physical wall

## 1. Measurement set and total cost

We use precisely the nodes of cost6-joint (J1)–(J2) including both endpoints. The common $M$ is chosen large before $r$ and the final physical $r>0$ small afterwards. These are parameters of the proof; the actual physical schedule is the one stated, with $P,D,e_m$ unchanged. For the selected set of indices $\mathcal J_m$, the weight is
$$
 W_m=\sum_{j\in\mathcal J_m} j^{-\alpha_m/3}.
$$
It has a useful precise asymptotic in addition to (J4):
$$
                 \lim_{m\to\infty} W_m=2^{-1/3}\pi r^2 .          \tag{J11}
$$
Indeed as $m\to\infty$, uniformly on that entire selected direction,
$$
 j_i^{-\alpha_m/3}
        =(1+o(1)) 2^{\alpha_m/3}(r\gamma_m)^{\alpha_m} n^{-\alpha_m/2}.
$$
This follows directly from rounding and $n\ge\exp(m^{5/4})$. The exponent satisfies $\alpha_m=\pi/\arccos(\gamma_m^2)=2+(4/\pi)\gamma_m^2+O(\gamma_m^4)$. Write $b_m=\alpha_m/2-1$, and $N_m=\lceil\exp(\max(M^2,m^{5/4}))\rceil$. The integral bound on the sum from $N_m$ to infinity is $N_m^{-b_m}/b_m+O(N_m^{-1-b_m})$. Here $b_m\log N_m\to0$, $\gamma_m^2/b_m\to\pi/2$ and $(r\gamma_m)^{2b_m}\to1$. This proves (J11). Even if one takes only $N_m\le n\le\exp(m^3)$ for all sufficiently large $m$, the same limit holds, since $b_m m^3\to\infty$.

For fixed $m$, as $H_1\to\infty$,
$$
          \#(\mathcal J_m\cap[1,H_1])
                    \sim 2^{2/3}(r\gamma_m)^2 H_1^{2/3}.          \tag{J12}
$$
This is the same rounding estimate at fixed $m$ with $n\to\infty$, counting the successive integers starting at $N_m$. Thus even the sum of **squared** physical radii on each ray diverges, whereas none of the separate critical sums diverges. In fact (J3) gives $\#\{i:j_i\le H_1\}\le C(1+r^2 H_1^{2/3})$ over all directions together.

## 2. Simultaneous physical correction and a freely postponed second-phase failure

We specify the changes to square.md. Use its §2 polynomial test space and weight, replacing its §§1–2.2 group selection and inversion by (J1)–(J10). The harmonic dual formula itself is valid as proved there with (J7)–(J8). The exception removal in §2.3 uses exactly the two Gaussian functions retained in cost6-joint. By (J5) the entire bound (S3) holds independently of sufficiently small $r$. By (J3) the sums over groups ordered by increasing $\rho_i$ have $\rho_i\ge c\sqrt i$ in that order. Thus square §§3–6, including the common smoothed transform (S7), the cutoff at $\epsilon S$ in (S10) and the inverse (S15), apply to these groups. To check possible dependencies: the derivatives for a difference of the two terms of a group are on its one direction, and $\rho$ throughout the difference lies between its two endpoints and is comparable to the first by (J2). The exponential damping of (S6) is uniform for that entire interval since $c_m\ge\cos(\pi/12)$ and $s_m=\gamma_m$ is real. Neither that estimate nor the quadrant test uses spacing of the $s^2$ values of different groups. Grouping is used **before** each estimate on the coefficients. The radial dilation and the nonlinear estimates of square §6 are for the whole test norm, so the number of groups per integer $n$ causes no further loss.

For the finite start, replace the special central reading of square by the nonzero arc in arbitrary §1; that proof uses only the finite prefix, pressure coordinates, independent reflected test and finite receiver construction. The square proof uses no exact central target in its infinite correction. Retain the same auxiliary finite-dimensional spectral matrix, the same three real low pressure levels of the Kelvin correction and the full finite prefix of complex minus readings. The wording "three levels" here means degrees $0,1,2$ of the pressure, not three real numbers.

Here is additional freedom in this finite step. Let $l\ge1$ be any fixed integer. In the $Y$ chart let $q_A$ be the physical pressure into the fluid. We can impose exactly, after the final correction,
$$
     T_{2l}(\Im q_A-\Re q_A)=\sigma_l u^{2l},\qquad
              \sigma_l=\sin(l\pi/2)-\cos(l\pi/2)\in\{1,-1\}.    \tag{J13}
$$
Here $T_{2l}$ includes degree $2l$. Use all coefficients on the left as auxiliary coordinates, in place of the original imaginary constant and first derivatives. At the finite regular start, first take the real pressure prescription of §4 of kelvin.md with the square modification through degree two and finite order $d_0>2l$. This is compatible with the leading $au$ jet. Indeed the regular radial solution with this leading harmonic has the required parity and its pressure has no term of degree two. Then prescribe the imaginary coefficients to be the chosen real ones plus the target polynomial, allowing small independent changes in the auxiliary coordinates. The finite pressure response and plate spanning proof works with all these complex pressure coordinates, by including the independent monomials through $d_0$ and projecting to the required real and imaginary entries. Passing to the differences is a fixed invertible triangular change before projection. The arc correction and the finite spectral shifts do not reduce this rank. This leaves (J13) as a final constraint on the **actual difference**, allowing the higher compatible real entries to change in the infinite correction.

Choose the fixed regularity order for the geometric estimates first, large enough also for the physical pressure in $C^{2l}$, using the fixed-order elliptic and pullback bounds of edge-exact. Choose the wall height power $m_{\rm wall}$ larger than this differentiation loss plus ten. Then choose $d_0\ge3m_{\rm wall}+20$ also above $2l$. The exponent called $m$ in the Kelvin wall correction is $m_{\rm wall}$ here, never the ray index. Initial finite calibration and the analytic approximation off the pole use these fixed orders. By (S15) and the differentiated Kelvin height formulas, the infinite displacement in each required initial fixed norm of order $j$ is $O(r^{m_{\rm wall}-j})$ on the control ball. Thus the errors of the actual auxiliary coordinates, including the **difference** in (J13), are small uniformly there. Their dependence at the contracted solution is continuous by the same fixed-order convergence and the continuous parameter argument of the Kelvin proof. The true low real graph and error estimates of square §6 only use the initial real rows. The final finite Brouwer step therefore resets exactly the new auxiliary variables together with the spectrum and prefix. The arc margin and independent reflected test persist.

This gives one legal material satisfying all the indicated equalities, for one sufficiently small positive $r$. The entire schedule and both endpoints are used in the infinite contraction at once. No constant from a choice of a new material as $m$ increases enters (J11). The shape has its complete smooth wall and connected own exterior, and a single exposed orthogonal crossing curve, so its mirror has positive symmetric difference from it. All the other real receiver properties follow on precisely this body by the supplied finite and infinite physical arguments.

To read the independent phase, the pressure in the flat chart has the same Taylor series as $\partial_a U_A$ there. The field $\Im U_A-\Re U_A$ is zero formally on $a=0$. By (J13) its first nonzero homogeneous term is
$$
             \sigma_l\,\frac{\Im(u+i a)^{2l+1}}{2l+1}.
$$
The expression is harmonic and has the specified Cauchy polynomial, and the Helmholtz recursion determines all lower orders. On the mirror $a=u=t/\sqrt2$, applying $\partial_x=(\partial_u-\partial_a)/\sqrt2$ gives $t^{2l}/\sqrt2$, since $\sigma_l^2=1$. Using the complete formal real zero, we obtain
$$
       \partial_x\Im U_A(0,t,s)
           =t^{2l}/\sqrt2+O((|t|+|s|)^{2l+1}).                    \tag{J14}
$$
Here $t$ and $s$ are physical displacements from $P$. In particular the other phase is strictly positive with a uniform multiple of the radius to power $2l$ throughout all sufficiently small real samples in the aperture $0\le\lambda\le\pi/12$. The size of this small neighborhood may depend on the fixed finite prefix and $l$. The complex mirror-normal derivative jet vanishes through order $2l-1$, and fails at order $2l$. The construction uses this choice to stress-test the real rows. No additional incident wave, or point-dependent phase rotation, has been made.

**tracks.md §§1–2**

# What one exposed side alone must pay

The result concerns arbitrary pairs with an exposed crossing. It does not require mirror symmetry, star-shapedness, a genuine seam of fixed shape, or any two-sided remainder estimate. First we state a one-dimensional fact with the precise normalization for the application. We use only the ordinary disk Jensen inequality, elementary harmonic representations and the subharmonic maximum principle.

## 1. A real-axis cost for a half-plane function

Let $F$ be nonzero and holomorphic on $\Re z>0$, bounded by one. Its zeros $\zeta$ with multiplicity have
$$
               \sum_\zeta\frac{\Re\zeta}{1+|\zeta|^2}<\infty,
$$
and there is a finite constant $b_F\ge0$ such that
$$
 \lim_{R\to\infty}\int_1^2
     \left|\frac{-\log|F(Rx)|}{R}-b_F x\right|\,dx=0.          \tag{P1}
$$
We recall the proof, including control of zeros on the segment itself. Map the disk by $z=x_*(1+\xi)/(1-\xi)$ with $x_*>0$ a nonzero reading point. Jensen's inequality gives disk summability of $1-|\xi_\zeta|$, equivalent to the stated sum. The Green terms
$$
             G(z,\zeta)=\log\left|\frac{z+\bar\zeta}{z-\zeta}\right|
$$
have increasing partial sums dominated by $-\log|F|$, by division by finite disk Blaschke products and the maximum principle. Away from zeros they sum locally normally as harmonic functions by positivity and Harnack, or by the summability. Subtraction removes the logarithmic singularities at the zeros. The remainder is positive harmonic (possibly zero) and is a disk Poisson integral of a finite positive measure: use the positive boundary values on circles increasing to the boundary with uniformly bounded total mass by the mean value formula, take a weak limit and apply the Poisson formula. Its atom at $\xi=1$ contributes $b_F\Re z$. At $z=Rx$ the remaining Poisson kernels divided by $R$ are bounded uniformly for $1\le x\le2$ and converge to zero at each other boundary point. Dominated convergence applies.

For each zero one has, for $R\ge 1$,
$$
        R^{-1}\int_1^2 G(Rx,\zeta)\,dx
                  \le C\,\frac{\Re\zeta}{R^2+|\zeta|^2}.
$$
After scaling to $a=\zeta/R$, use $G(x,a)=\tfrac12\log(1+4x\Re a/|x-a|^2)$ when $|a|$ is outside $[1/2,4]$, or when $\Re a<1/2$. In the remaining compact range the integrable logarithmic singularity is uniform by translation along the real line. This proves the bound and then (P1) by summation and dominated convergence. In particular the real-axis cost has a limit, not merely a limsup. The assertion is an integral one and allows isolated arbitrarily deep drops.

## 2. The true geometry and the trajectories

Fix an exposed transverse crossing $P$ of two legal bodies $A,B$. Use coordinates at $P$ with orthonormal vectors $(e_a,e_u,e_s)$ where $e_a$ is the normal to $A$ into its fluid and $e_s$ is tangent to the intersection. Choose $e_u$ so that the unit normal to $B$ into the fluid is
$$
         \nu_B=\cos\beta\, e_a+\sin\beta\,e_u,\qquad 0<\beta<\pi .
$$
Let $e=\sin\beta\,e_a-\cos\beta\,e_u$ be the unit direction tangent to $B$ pointing into the fluid of $A$. Put $\Pi=\operatorname{span}(e,e_s)$ through $P$. Graph $B$ over it by the height $h(t,s)$ in direction $\nu_B$ at $P+t e+s e_s$. Let $h_0(t,s)$ be any fixed real analytic comparison graph with the same value and first derivatives at zero as $h$. It may be the zero graph. Set
$$
        \alpha=\frac{\pi}{2\arcsin(\sin\beta)},\qquad
        X(t,s)=P+t e+s e_s+h_0(t,s)\nu_B .
$$
Take any real analytic function $s_0(t)=O(t^2)$, fixed $l\ge2$ integral, and any fixed bounded closed real interval $I$ of positive length. We use
$$
             s_\lambda(t)=s_0(t)+\lambda t^l,\qquad\lambda\in I .
$$
For small positive $t$ both $X(t,s_\lambda(t))$ and the corresponding actual $B$ wall point are in $G_A$. The latter is on the boundary of the unbounded common exterior $E$ locally. Indeed the two signed defining functions of the walls and a seam coordinate are a nonsingular smooth coordinate system. The common positive quadrant in a small coordinate box is connected and meets $E$ since $P\in\partial E$. Only this quadrant is used in bringing in the measured data.

For any fixed real projection $V=\Re(\eta U_A)$, let
$$
             f_\lambda(t)=V(X(t,s_\lambda(t))).
$$
There are constants $D_0,p,C>0$, with $p$ integral, such that
$$
 F_\lambda(z)=C^{-1}(1+z)^{-p}f_\lambda((D_0+z^{1/\alpha})^{-1})
                                                        \tag{P2}
$$
is bounded by one and holomorphic on $\Re z>0$ uniformly for all $\lambda\in I$. We prove this with the exact half-angle even when $\beta=\pi/2$. Represent $V$ by Green's formula on a small box in its own exterior using the real fundamental kernel $\cos(k|X-Y|)/(4\pi|X-Y|)$. The data on its faces are bounded. The arguments below use the kernel's analytic continuation, never the real part of a holomorphic function at a complex point.

Write $\tau=1/(D_0+z^{1/\alpha})=x+iy$, $\psi=\pi/(2\alpha)$ and $\delta=|\tau|$. The physical trajectory extends to $P+\tau e+O(\delta^2)$ in complex Euclidean coordinates, with a uniform constant independent of $D_0$. We have $x>D_0\delta^2$ and, when $\psi<\pi/2$, $|y|<\tan\psi\,(x-D_0\delta^2)$. For a real source $Y$ with $|Y-P|\le 6\delta$ on the actual $A$ wall, the real part of the observation point lies above its tangent plane, relative to that source, by at least
$$
                      x\sin\psi-C_1\delta^2.
$$
Here the plane used is the fixed plane tangent at $P$ and $\sin\psi=\sin\beta$. We verify a lower bound for the complex squared distance $Q$ formed with the bilinear scalar product. Let $\xi$ be the real displacement from the source and $v$ the imaginary part of the observation point. If $|y|\le c_1\delta$ for sufficiently small $c_1>0$, then $|\xi|>|v|+c_2\delta$ and $\Re Q\ge c_3\delta^2$. Otherwise $|v|\ge c_1\delta/2$ and the unit vector $v/|v|$ is within $O(\delta)$ of $\pm e$. If $|\xi\cdot v/|v||\ge\delta^2$, then $|\Im Q|\ge c_1\delta^3$. In the remaining case $\xi\cdot e=O(\delta^2)$, and hence
$$
                 x\sin\psi\le |\xi|\cos\psi+C_2\delta^2.
$$
For $\psi=\pi/2$ this is impossible for $D_0$ sufficiently large. For $\psi<\pi/2$ it gives $|\xi|>|v|+c_4\delta^2$ by choosing $D_0$ large, so $\Re Q\ge c_5\delta^3$. Farther sources, including the artificial faces, have $\Re Q>c|Y-P|^2$ after reducing the radius. In all cases $Q$ avoids the nonpositive real cut. The principal square root and the Green kernels and their first source derivatives are thus holomorphic with at most a fixed power loss in $\delta^{-1}$. This proves (P2).

**cone.md**

# A sharp physical decay scale on proper interior cones

The zero count on a ray and the order of decay strictly inside the visible opening are different measurements. Here we treat the true difference, and keep the real projection fixed. In particular a real-quadrature measurement on the mirror is not a measurement of both phases on the wedge.

## 1. An obstruction for any tangent opening

Let $A$ be a legal body, $B=MA$ with $M$ a plane reflection preserving the given unit plane wave, and suppose $P$ on the mirror is an exposed transverse crossing. Choose orthonormal coordinates $(x,t,s)$ there, with $M$ reversing $x$ and the actual fluid tangent region $t>\kappa x$, $\kappa>0$, reversing the sign of the coordinate $x$ if needed. Thus the common tangent opening is
$$
     \mathscr C=\{t>\kappa |x|\},\qquad
     \psi=\arctan(1/\kappa),\quad \alpha=\pi/(2\psi).
$$
Take any one constant $|\eta|=1$, write
$$
     V(X)=\Re\{\eta(U_A(X)-U_A(MX))\},\qquad
     f(t,s)=\partial_x V(0,t,s)/2 .
$$
Let $K$ be any compact subset of the open cone $\mathscr C$ containing a nonempty open set. With origin at $P$, set
$$
              m_K(h)=\sup_{X\in K}|V(hX)|.
$$
All these small scaled compact sets lie in the true unbounded common fluid. This follows by transversality as for the positive quadrant in tracks §2. If the far fields differ then for all sufficiently small $h$
$$
                    m_K(h)\ge \exp(-C_K h^{-\alpha}).             \tag{C1}
$$
There is also a corresponding estimate for
$$
              m_I(h)=\sup_{(t,s)\in I}|f(ht,hs)|
$$
on every compact $I\subset\{(t,s):t>0\}$ with nonempty interior. Constants may depend on the body, frequency, phase and the selected set.

We give the proof and spell out the continuation used in both directions. If the far fields differ the fixed real projection $V$ cannot vanish on a fluid ball, and $f$ cannot vanish on a visible open patch by the Cauchy and flux argument in mirror.md. There is a fixed nonnegative integer $j$ such that
$$
        F(\tau)=\frac{d^j}{d\lambda^j}
            f(\tau\cos\lambda,\tau\sin\lambda)\Big|_{\lambda=0}
$$
is not identically zero for small positive $\tau$. Otherwise the angular Taylor series gives a zero patch. On
$\tau=(D'+z^{1/\alpha})^{-1}$, $\Re z>0$, $D'$ sufficiently large, $F$ is holomorphic of at most polynomial growth in $|z|$. For clarity, the critical-sector proof in tracks §2 applies to the straight line $s=0$ with direction $e=e_t$ and $e\cdot\nu_A=\sin\psi$. Use the Green representation of the real field of the single material on its local graph box, analytically continuing the real kernel. A fixed number of observation derivatives costs at most a fixed additional power since the same squared distance has the lower bound $c|\tau|^3$ and avoids the cut. Multiplication by powers of $\tau$ from the angular derivatives causes no loss. Division by $C(1+z)^p$ thus gives a nonzero disk-bounded function on the right half-plane.

It follows from tracks §1, (P1), that for each small $h$ the values of $F$ on $[h,2h]$ have supremum at least $\exp(-C h^{-\alpha})$. Indeed one can take $R=(1/(2h)-D')^\alpha$ and $x\in[1,2]$, since $2^{1/\alpha}<2$. The integral bound in (P1) supplies an $x$ where the normalized negative logarithm before division by $R$ is at most $C R$. Restoring the polynomial factors preserves the lower bound with an enlarged constant.

On compact subsets of $\mathscr C$ the functions $V(hX)$ are uniformly bounded and solve Helmholtz with frequency $kh$. Smallness on a fixed ball propagates to any fixed compact in this cone up to fixed positive powers and constants independent of small $h$. Indeed adjoining a variable $v$ with the factor $e^{kh v}$ gives a four-dimensional harmonic function, and the squared spherical mean on balls is a sum with nonnegative coefficients in even powers of radius by homogeneous harmonic orthogonality. Log-convexity in log radius and the interior mean estimate propagate a positive power over each ball of a finite overlapping chain. Such chains with enlarged balls in the cone exist by compactness and connectivity. Fixed derivatives obey the same bounds on smaller balls. Applying this from an interior ball of $K$ to a neighborhood of $(0,t,0)$ for $1\le t\le2$ gives
$$
                \sup_{h\le\tau\le2h}|F(\tau)|
                           \le C h^{-1} m_K(h)^\delta
$$
for some $\delta>0$: the $x$ derivative costs $h^{-1}$ and the other derivatives are angular derivatives in fixed scaled coordinates. This proves (C1).

## 2. A uniform passage from real mirror disks to interior balls

To start with $m_I(h)$ we explain the needed real-to-complex estimate. On a fixed smaller real bidisk in the interior of $I$, $f(ht,hs)$ extends holomorphically to fixed complex polydisks with a polynomial bound $C h^{-N}$. For instance the scaled harmonic lift of $V$ on an interior ball is given by its ball Poisson formula; the kernel extends to a fixed smaller complex ball by its explicit power denominator and is uniformly bounded there after scaling to a ball of fixed size. Differentiation and the factor $h^{-1}$ give the claim.

For a one-variable holomorphic function bounded by $M$ on a disk of radius $R$ and by $0<\epsilon\le M$ on its central real segment $[-R/8,R/8]$, the supremum on the disk of radius $R/8$ is at most $C M^{1-\delta}\epsilon^\delta$ for some fixed $\delta>0$. For example interpolate at $l+1$ equally spaced points in the segment. On this smaller disk the interpolation polynomial costs $C_1^{l+1}\epsilon$ by the factorial products of the gaps, while Cauchy's contour on radius $3R/4$ bounds the remainder by $C M(2/5)^{l+1}$. Balancing by a choice $l+1$ proportional to $1+\log(M/\epsilon)$ proves the estimate. Use this twice with the other variable fixed, shrinking the real and complex neighborhoods if necessary. The case $\epsilon=0$ follows by uniqueness.

Now on a smaller complex bidisk,
$$
             |f(ht,hs)|\le C h^{-N'} m_I(h)^{\delta'} .
$$
The $x$-series for $V(hX)$ starts with zero constant term, the linear term $2h x f(ht,hs)$, and has successive terms given by
$$
          2h \frac{x^{2l+1}}{(2l+1)!}
                    (-\partial_t^2-\partial_s^2-k^2h^2)^l f(ht,hs).
$$
Cauchy estimates on a still smaller bidisk bound their sum for sufficiently small fixed $|x|$ by $C h^{-N''} m_I(h)^{\delta'}$. The series there is the true field by its equation and analyticity. This provides an initial ball and proves the claimed mirror version of (C1) as well.

In the other direction, if $f(ht,hs)$ is bounded by $C\exp(-c h^{-\alpha})$ on even one such fixed real bidisk, then the same bound, with changed positive constants, holds for $V(hX)$ on **each** compact subset of the interior cone. Combine the two-variable estimate, the $x$-series and ball propagation. All fixed derivatives (in physical coordinates as well) satisfy estimates of this type. This deduction only transfers a real near-field bound; it does not establish a global zero. The constants can deteriorate without bound as the compact sets approach the faces.

## 3. What scale can force equality

Consequently if on one such $K$ or $I$ the quantity $h^\alpha\log(1/m(h))$ has infinite limsup as $h\downarrow0$, the physical columns agree. Conversely agreement makes each such reading identically zero by Rellich. The criterion permits a sequence of scales. Changing the measurements on a single radius to measurements on a compact set with interior is essential to the proof.

In the right-angle construction, the common opening is $\pi/2$. The collective angular estimate below will give
$$
                  |f(ht,hs)|\le C e^{-c/h^2}
$$
on a fixed bidisk about $(1,0)$. Thus (C1) is sharp even for one actual exterior total under the coefficient-one plane, the true room doublet, a fixed phase, and one positive-volume asymmetry. The constructed field has unequal far fields. In particular even the critical exponential rate on **every proper interior cone** with all fixed derivatives, in addition to (9), must not replace the complex-sector or uniform wall hypotheses in an endpoint theorem.

**cost6-singular.md**

# 联合临界权的精确常数和全部中心角导数

镜面为 \(x=0\)，沿用 cost6-joint 的方向、\(P,\lambda_m,\gamma_m,\alpha_m\)。壁的指向流体法向在 \(P\) 为 \(\nu=(e_t-e_x)/\sqrt2\)，只用光滑真实壁及局部可见锥，不要求壁在邻域内平面化。唯一实验为 \(K=1,\ p=e^{iz}\)，同一证明适合固定正波数及固定相位 \(\eta\)。设
\[
   f(\lambda,\tau)=\Re(\eta\partial_x U_A(P+\tau e(\lambda))),
       \qquad e(\lambda)=\cos\lambda\,e_t+\sin\lambda\,e_s
\]
先取实变量，后用真实核全纯延拓这一实投影。中心角是 \(\lambda=0\)，不等于首个列表方向 \(\lambda_0\)。

## 1. 两个权与结论

每个指定的 \(j=2^m(2\ell-1)\)，在
\(\tau=(D+(2j+v)^{1/3})^{-1},\ 0\le v\le1\)
上选若干已证实的实零点，计重数 \(k_{mj}\)，不同 \(j\) 的区间互不相交。每个弱符号成功行至少可记一，完整两端点都为零时可记二。置
\[
                   W_m^\#=\sum_j k_{mj} j^{-\alpha_m/3}.
\]
另以 \(W_m\) 表示仅逐成功行计一次的权。只关心 \(m\to\infty\)，因为此时 \(j\ge 2^m\)，必进入固定小图。允许每方向只数有限选中行，或取其单调极限。

取充分大的固定 \(D_1\)，并写中心变量
\[
 \tau=(D_1+\sqrt w)^{-1},\qquad
 h_p(w)=\frac1{p!}\partial_\lambda^p f(\lambda,\tau)|_{\lambda=0}.
\]
这些函数在 \(\Re w>0\) 全纯，至多幂次增长。若 \(h_p\) 非零，记 \(b_p\) 为其除以常数及 \((1+w)\) 的充分高次幂，化成模不超过一的半平面全纯函数后，右半平面无穷远处的奇异内因子参数。即 \(-\log\) 模的正调和余项中边界原子贡献为 \(b_p\Re w\)；若 \(h_p\equiv0\)，记 \(b_p=+\infty\)。该数不依赖上述多项式归一化，由 tracks 第 1 节的 (P1) 等价表征
\[
  \lim_{R\to\infty}\int_1^2
    \left|\frac{-\log|h_p(Ru)|}{R}-b_p u\right|\,du=0                 \tag{J11}
\]
对所有非零 \(h_p\) 成立。

若镜像的完整复远场不同，则有
\[
                2^{1/3}\limsup_{m\to\infty} W_m^\#
                           \ \le\ \inf_{p\ge0} b_p\ <\infty.           \tag{J12}
\]
即使临界权只在极稀子列上有统一正下界，每个固定中心角系数也要含有同一正下界的奇异内因子。若逐方向只选有限行，(J12) 特别给 \(\sup_m W_m<\infty\)，这里的常数可依赖该真材料和有限例外行。单方向恒零时，计其任意有限子集仍不影响联合极限。


## 2. 真实核与联合复域

先证统一界。给实方向 \(\lambda_m\) 用
\(\tau=(D_1+z^{1/\alpha_m})^{-1}\)，\(\Re z>0\)。
此时 \(a_m=\nu\cdot e(\lambda_m)=\sin\psi_m\)，\(\psi_m=\pi/(2\alpha_m)\) 在 \((0,\pi/2)\) 的固定紧区间。若 \(X=\tau e(\lambda_m)=U+iV\)，直接用
\(\tan\psi_m\,(\Re\tau-D_1|\tau|^2)\ge|\Im\tau|\)
得到
\[
                \nu\cdot U-|\nu\times V|\ge cD_1|\tau|^2,
                          \qquad \nu\cdot U\ge c|\tau|.               \tag{J13}
\]
这一步使用每个方向自己的临界指数。

再取中心变量 \(\tau=(D_1+\sqrt w)^{-1}\)，记 \(a=\Re w>0\)，允许复角满足
\[
               |\lambda|\le c_0
                  \left(\frac{1+a}{1+|w|}\right)^{1/2}.               \tag{J14}
\]
\(X=\tau e(\lambda)=U+iV\) 仍满足 (J13)。事实上
\[
  (\nu\cdot U)^2-|\nu\times V|^2
     =|\nu\cdot X|^2-|V|^2
     =\tfrac12|\tau|^2(\cos(2\arg\tau)-|\sin\lambda|^2),
\]
且
\[
 \cos(2\arg\tau)=
 \frac{D_1^2+2D_1\Re\sqrt w+a}{|D_1+\sqrt w|^2}
       \ \ge\ c\left(D_1|\tau|+\frac{1+a}{1+|w|}\right).
\]
最后一式用 \(D_1\ge1,\ \Re\sqrt w\ge |w|^{1/2}/\sqrt2\) 及 \(a\le|w|\)。取 \(c_0\) 充分小则 \(\nu\cdot U\ge c|\tau|\) 并得 (J13)。

核验层势的统一域。以 \(P\) 为原点，真实壁源点记 \(Y\)，局部 \(|\nu\cdot Y|\le C|Y|^2\)。固定 \(D_1\) 充分大。对远于 \(C_2|\tau|\) 的点，\(C_2\) 取充分大，有 \(\Re Q\ge c|Y|^2\)，其中
\(Q=(X-Y)\cdot(X-Y)\) 用双线性积。近点由 (J13) 有
\[
         \nu\cdot(U-Y)\ge |\nu\times V|+c'|\tau|^2,\qquad
         \nu\cdot(U-Y)\ge c'|\tau| .
\]
若 \(|V|<c'|\tau|/2\)，直接有正实部下界 \(c''|\tau|^2\)。其余情形只须考虑 \(|\Im Q|\le c_3|\tau|^3\)，此时 \(U-Y\) 沿 \(V\) 的分量模至多 \(C c_3|\tau|^2\)。把它从第一个不等式中扣除，\(c_3\) 小时得
\[
         |\nu\times V|\,|U-Y|/|V|
                         \ge |\nu\times V|+c''|\tau|^2 .
\]
故 \(|U-Y|\ge |V|+c''|\tau|^2\)，从而 \(\Re Q\ge c'''|\tau|^3\)。这同时证明无负实切口且 \(|Q|\gtrsim|\tau|^3\)。


取主平方根，真实层势及其 \(x\) 导数由压力有界、壁紧致及上述下界得到全纯评价和固定幂次增长。取投影时对复变量同时用该场和其参数全共轭后的反射全纯式，即
\((\eta g(\lambda,\tau)+\overline{\eta g(\bar\lambda,\bar\tau)})/2\)。
因此有共同 \(C,N_0\) 使
\[
 \begin{split}
  |f(\lambda_m,(D_1+z^{1/\alpha_m})^{-1})|
                &\le C(1+|z|)^{N_0},\\
  |f(\lambda,(D_1+\sqrt w)^{-1})|
                &\le C(1+|w|)^{N_0}\quad\text{在 (J14) 内},\\
  |h_p(w)|&\le C^{p+1}(1+|w|)^{N_0}
                   \left(\frac{1+|w|}{1+\Re w}\right)^{p/2}.          \tag{J15}
 \end{split}
\]
最后一式为 Cauchy。若所有 \(h_p\) 恒零，则小实镜面内一开片有零法导，按 mirror 的真实镜像等价得匹配，矛盾。同理恒零的列表方向只有有限个，否则实角内部聚点再次给出开片。

## 3. 逐中心导数的共同费用

对足够大的 \(m\)，所选实零点在对应的 \(z\) 半平面内转为
\[
          \xi_{mj}=(D-D_1+(2j+v)^{1/3})^{\alpha_m},
   \qquad \xi_{mj}^{-1}
          =(1+O(2^{-m/3}))\, 2^{-\alpha_m/3} j^{-\alpha_m/3}.
\]
每个零点可有各自的 \(v\)，重复次数照计。除以固定常数及 \((1+z)^{N_0}\) 后用有限 Blaschke 乘积界，并可取单调极限。对实 \(0<z<\min\xi_{mj}\)，利用
\(\log((1+x)/(1-x))\ge2x\) 得
\[
 \log|f(\lambda_m,(D_1+z^{1/\alpha_m})^{-1})|
   \le C+N_0\log(1+z)-
       2z(1-O(2^{-m/3}))\,2^{-\alpha_m/3} W_m^\#.                     \tag{J16}
\]

取任意趋于无穷的子列使 \(W_m^\#\to W_*\)，允许暂为正无穷。设 \(R_m=A\log(m+1)\)，其中 \(A>0\) 固定。在 \(1\le u\le2\) 取 \(w=R_m u\), \(z=w^{\alpha_m/2}\)，此时 \(\tau\) 在两种表示中严格相同。由于 \(\alpha_m-2=O(m^{-2})\)，\(z/w\) 一致趋一，且 \(\min\xi_{mj}\) 至少指数增长，故 (J16) 适用。若 \(W_*=0\) 结论直接成立，否则该左侧取负并除以 \(R_m\)，其下极限一致至少为 \(2^{1/3} W_* u\)。


反过来，沿更小子列，这个归一化负对数几乎处处收敛至
\[
                     \min_{p\ge0}\{b_p u+p/A\} .                     \tag{J17}
\]
选某个 \(b_{p_0}<\infty\)。取有限整数 \(P_1>p_0\) 使
\(P_1/A>2b_{p_0}+p_0/A+1\)。
由 (J15) 在正实轴上对小角展开至 \(P_1-1\) 阶，余项绝对值至多
\(C_{P_1}(1+R_m)^{N_0}\lambda_m^{P_1}\)，其代价至少 \(P_1/A-o(1)\)。对前面的有限非零项由 (J11) 可再取一子列使所有归一化负对数几乎处处收敛。因 \(-\log\lambda_m/R_m\to1/A\)，每一项 \(\lambda_m^p h_p(R_m u)\) 的代价极限恰是 (J17) 中相应直线。不同 \(p\) 的直线截距不同，只有有限个 \(u\) 可让最小值不唯一。其余点唯一最小项在模上指数压过其他项与余项，三角不等式的两面给出 (J17)。这一处理不要求角系数同相，也不将小读数逐阶求导。

于是 \(W_*<\infty\)，且对每个 \(p\) 有
\(2^{1/3}W_*u\le b_p u+p/A\) 几乎处处。取任意大的固定 \(A\) 即有 \(b_p\ge2^{1/3}W_*\)。此论证只用了一个任意达到极限的子列。对上极限施用即得 (J12)。

## 4. 统一的复角估计和实锥内的真实场

若 \(b=\inf_p b_p>0\)，则有常数 \(C_b,c_b>0\)，在
\[
  |\lambda|\le c_b\left(\frac{1+\Re w}{1+|w|}\right)^{1/2}
\]
上成立
\[
 |f(\lambda,(D_1+\sqrt w)^{-1})|
     \le C_b(1+|w|)^{N_0}
            \exp\{-b\,\Re w+C_b|\lambda|^2(1+|w|)\}.                  \tag{J18}
\]
证明如下。对每个非零 \(h_p\)，把半平面右移至 \(\Re w>p\)。由 (J15)
\[
 \frac{(1+p)^{p/2}h_p(v+p)}
        {C_4^{p+1}(1+v+p)^{N_0+p/2}}
\]
在 \(\Re v>0\) 模至多一。其无穷远奇异参数仍是 \(b_p\)，因 (J11) 在实轴平移固定长度及除以固定多项式型模后不变。为核对平移，将移后的积分区间拆在原来的 \([R,2R]\) 与 \([2R,4R]\) 上直接用 (J11) 即可。由 tracks 第 1 节的正调和余项表示，以上函数在整个半平面内的模至多 \(e^{-b_p\Re v}\)。


因此 \(p<\Re w\) 的角项模之和至多
\[
 C(1+|w|)^{N_0}e^{-b\Re w}
     \sum_{p\ge0} \frac{(C_5 e^b|\lambda|\sqrt{1+|w|})^p}{\sqrt{p!}} .
\]
级数由 Cauchy–Schwarz 插入 \(2^{p/2},2^{-p/2}\) 控制为所需指数。对于 \(p\ge\Re w\)，用 (J15) 及 \(C c_b<e^{-b}/2\) 的几何级数即得 (J18)。右移量依赖 \(p\) 是为消去直接 Cauchy 的高阶损失。

真实镜像差的投影
\[
          V=\Re\big(\eta (U_A-U_A\circ M)\big)
\]
在一小实锥 \(0<t<t_0,\ |x|+|s|<\epsilon t\) 中满足
\[
                        |V(P+x e_x+t e_t+s e_s)|\le C e^{-c/t^2}.       \tag{J19}
\]
确实，在复盘 \(|T-t|,|S|<\epsilon_1 t\) 内用
\(\tau=(T^2+S^2)^{1/2}\)、\(\lambda=\arctan(S/T)\)、\(w=(1/\tau-D_1)^2\)
近正轴的解析支，得到 \(\Re w\asymp|w|\asymp t^{-2}\)，\(|\lambda|\le C\epsilon_1\)。取 \(\epsilon_1\) 小，(J18) 即给法导函数 \(F(T,S)=f(\lambda,\tau)\) 的 \(C e^{-c/t^2}\) 界。镜面上 \(V=0\) 且 \(\partial_x V=2F\)。故在更小锥内有
\[
      V=2x\,\mathop{\rm avg}_{\omega\in S^2}
              F(t+i x\omega_1,s+i x\omega_2)\cos(K x\omega_3).
\]
展开球平均即给第 \(2j+1\) 次系数
\(2(-1)^j(\partial_t^2+\partial_s^2+K^2)^jF/(2j+1)!\)，与真实 Cauchy 递推一致。两者在该区间解析，故相等。这个指数界只在内部窄锥，不能直接变成真实壁的 (10)，也不推出镜像匹配。

## 5. 真实临界块所迫出的奇异参数

取 cost6-joint (J1) 整张表，单行权记为 \(W_m\)。对最终固定的 \(r>0,D>0\)，有
\[
                      \lim_{m\to\infty} W_m=2^{-1/3}\pi r^2 .           \tag{J20}
\]
实际上 \(m\) 给定后所有 \(n\ge n_m=\lceil\exp(\max(M^2,m^{5/4}))\rceil\) 都在表中。在这个全尾上 (J2) 的圆整和 \(D\) 平移误差相对主项一致趋零，所以
\[
      W_m=(1+o(1))\,2^{\alpha_m/3}
              (r\gamma_m)^{\alpha_m}
                        \sum_{n\ge n_m} n^{-1-\delta_m},\qquad
       \delta_m=\alpha_m/2-1.
\]
由 \(\psi_m=\pi/4-\lambda_m^2/2+O(\lambda_m^4)\) 得
\(\delta_m=2\lambda_m^2/\pi+O(\lambda_m^4)\)，故
\(\delta_m\log n_m\to0\)。积分比较给级数为 \((1+o(1))/\delta_m\)，且
\((r\gamma_m)^{\alpha_m}=(1+o(1))r^2\lambda_m^2\)，即得 (J20)。


如只保留 \(n_m\le n\le\exp((m+M)^3)\)，每方向仅剩有限行，仍有同一极限，因 \(\delta_m(m+M)^3\to\infty\)。不同于 cost6-joint (J4) 只取其中更短的一块，这次截断保留了全尾的极限常数。每行两端都精确归零时 \(W_m^\#\ge2 W_m\)。因此经真实非匹配构造得到的每个非零中心角系数必须有
\[
                            b_p\ge2\pi r^2 .                          \tag{J21}
\]
这是由同一真场的同时有效读数推出的奇异内因子下界，不声称该下界就是实际参数。非零弧提供的方向统一权上界与 (J20) 相容。真实物理存在部分还依赖 cost6-joint 和相应 Kelvin 全链，本稿单独给出的是必要条件与指定清单的权重计算。


Use AGENTS.md to verify the above proof for the statement.