Run_id: 20261221T023601Z_26fb2d50f469. Statement: Let $p=e^{iz}$ at wave number one in $\mathbb R^3$. A legal solid is a bounded nonempty path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) entire boundary and connected exterior. Write $U_A$ for the genuine total field solving the exterior sound-soft problem on the whole exterior with this single incident plane of coefficient one and outgoing scattered wave with asymptotic $e^{ir}F_A(\omega)/(4\pi r)+O(r^{-2})$. Write $M(x,y,z)=(-x,y,z)$. Show the following simultaneous assertion.

There exist $b>0,D>0$, fixed before the requested blocks, with these properties. Put $P=(0,0,b)$, $t=z-b$, $s=y$, $N=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. Use the single phase $\eta=1$ and $L_A=\Re\partial_x U_A$ on the visible mirror. At $j=2^m(2r-1)$ with $r\ge1$, $\lambda_m=\pi/[12(m+1)]$, $e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y$, take the two points
$$
 P+(D+(2j+v)^{1/3})^{-1} e_m,\qquad v=0,1.
$$
Given any fixed finite prefix length and any sequence of positive integers $k_n\to\infty$ indexed by $n\ge2$, there is **one** legal $A$ such that

* $A,MA$ meet transversely along just the circle $x=0$, $y^2+z^2=b^2$ of their walls, with the tangent wall at $P$ given by $N=0$, fluid on the $N>0$ side to first order. Their symmetric difference has positive volume, their common exterior is connected and $Q=MA\setminus\overline A$ is a connected bounded Lipschitz room with complete real Dirichlet multiplicity exactly two at eigenvalue one.
* Both components of $q(P)$ vanish for $q=\partial_\nu U_A$ with $\nu$ directed into the fluid. The first tangential pressure jet is $(1+i)u$ in orthogonal projection coordinates $(u,s)$. Every fluid-side $\partial_t^a\partial_s^c\partial_x\Re U_A(P)$ vanishes for $a,c\ge0$.
* All sample points are visible. The minus endpoints of the prefix are zeros of $L_A$. In addition there are disjoint consecutive blocks $J_n+1,\ldots,J_n+k_n$ beyond the prefix, with $J_n$ powers of two and $\sum k_n/J_n<\infty$, at which **both** endpoints are zeros. Each prescribed angle occurs infinitely often in those blocks.
* There is a point of the exposed reflected wall with $|U_A|>1/2$, and $F_A\ne F_{MA}$.

Give the nonlinear calibration and account for the common Blaschke factor in the finite-stage gains. Establish also that for a fixed smooth compact family as in the proof, with transverse cone and access uniformly maintained, passing every pair by a weak sign change up to $H$ forces $\|F_A-F_{MA}\|_2\le C H^{-c}$ for some positive family-dependent constants. This last estimate concerns a full initial segment, not just the sparse blocks. There is no claim of an equal-data pair or of a decision on uniqueness.
. Proof:
# theorem thm:actual-mirror-sparse

## statement
Let $p=e^{iz}$ at wave number one in $\mathbb R^3$. A legal solid is a bounded nonempty path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) entire boundary and connected exterior. Write $U_A$ for the genuine total field solving the exterior sound-soft problem on the whole exterior with this single incident plane of coefficient one and outgoing scattered wave with asymptotic $e^{ir}F_A(\omega)/(4\pi r)+O(r^{-2})$. Write $M(x,y,z)=(-x,y,z)$. Show the following simultaneous assertion.

There exist $b>0,D>0$, fixed before the requested blocks, with these properties. Put $P=(0,0,b)$, $t=z-b$, $s=y$, $N=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. Use the single phase $\eta=1$ and $L_A=\Re\partial_x U_A$ on the visible mirror. At $j=2^m(2r-1)$ with $r\ge1$, $\lambda_m=\pi/[12(m+1)]$, $e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y$, take the two points
$$
 P+(D+(2j+v)^{1/3})^{-1} e_m,\qquad v=0,1.
$$
Given any fixed finite prefix length and any sequence of positive integers $k_n\to\infty$ indexed by $n\ge2$, there is **one** legal $A$ such that

* $A,MA$ meet transversely along just the circle $x=0$, $y^2+z^2=b^2$ of their walls, with the tangent wall at $P$ given by $N=0$, fluid on the $N>0$ side to first order. Their symmetric difference has positive volume, their common exterior is connected and $Q=MA\setminus\overline A$ is a connected bounded Lipschitz room with complete real Dirichlet multiplicity exactly two at eigenvalue one.
* Both components of $q(P)$ vanish for $q=\partial_\nu U_A$ with $\nu$ directed into the fluid. The first tangential pressure jet is $(1+i)u$ in orthogonal projection coordinates $(u,s)$. Every fluid-side $\partial_t^a\partial_s^c\partial_x\Re U_A(P)$ vanishes for $a,c\ge0$.
* All sample points are visible. The minus endpoints of the prefix are zeros of $L_A$. In addition there are disjoint consecutive blocks $J_n+1,\ldots,J_n+k_n$ beyond the prefix, with $J_n$ powers of two and $\sum k_n/J_n<\infty$, at which **both** endpoints are zeros. Each prescribed angle occurs infinitely often in those blocks.
* There is a point of the exposed reflected wall with $|U_A|>1/2$, and $F_A\ne F_{MA}$.

Give the nonlinear calibration and account for the common Blaschke factor in the finite-stage gains. Establish also that for a fixed smooth compact family as in the proof, with transverse cone and access uniformly maintained, passing every pair by a weak sign change up to $H$ forces $\|F_A-F_{MA}\|_2\le C H^{-c}$ for some positive family-dependent constants. This last estimate concerns a full initial segment, not just the sparse blocks. There is no claim of an equal-data pair or of a decision on uniqueness.

## proof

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


**tail.md**

# Finite blocks tested on observations they never fit

Here is a uniform propagation estimate, including the angular loss. The shape is held fixed throughout each test. Take the compact radial budget of sector.md with $P=b e_z$, $D=1/4$ and a fixed phase. Let $\Lambda=\pi/12$. We may also use any compact smooth family with the same local cone margin and uniform access to infinity through common exterior balls. In the latter case choose the initial $D$ to fit the uniform cone and fix it before sampling.

**Bound.** If all pairs of the prescribed schedule through $N$ pass, then on a fixed real mirror disk away from the wall,
$$
 \sup|L_A|+\|F_A-F_{MA}\|_{L^2(S^2)}\le C N^{-c}
$$
with positive constants independent of $N$ and the member. The same estimate holds on any fixed compact subset of the common exterior, for the projected difference $\Re(\eta W)$ and any bounded number of its derivatives, provided there are uniform cleared paths. Only the real projection is claimed in the near field here. Omitting any fixed prefix changes the constants. With a different fixed schedule specified below one obtains $C\exp(-cN^{1/12})$ instead. In either case an independently certified lower bound on a test quantity gives a finite cap. These estimates do not supply such a lower bound for every class.

## More angular room near the crossing

The key is to keep the original interval lengths but weigh their zeros in a wider sector. We use the strictly subcritical half-angle $\pi/5$. For all $0\le\lambda\le\Lambda$ and small enough $u_0>0$ the cylinder used in sector.md with $0.59$ replaced by $0.75$ stays in the exterior, since
$$
 0.995\cos\Lambda-0.75\sqrt{1+\sin^2\Lambda}>0,\qquad \tan(\pi/5)<0.75-1/200.
$$
Taylor's estimate with a uniform quadratic bound on the local graph proves this statement. Choose $D'>D$ sufficiently large once and for all. As before, now
$$
 \widetilde g_\lambda(w)=\frac{f_{e_\lambda}(1/(D'+w^{2/5}))}{1+w}
$$
has a common bound $C_0$ on the right half-plane, since $4/5<1$. For a passed pair with $j$ sufficiently large its positive real zero in this **new** coordinate lies between
$$
 \big[(2j)^{1/3}+D-D'\big]^{5/2},\qquad
 \big[(2j+1)^{1/3}+D-D'\big]^{5/2}.
$$
These intervals are distinct, of location comparable with $j^{5/6}$. Every such zero costs at least $c_1 j^{-5/6}$ in the negative logarithm of the Blaschke factor uniformly on $|w-1|\le1/4$. If the whole block $N/2\le j\le N$ passes, the tested angle $\lambda_m$ has at least $c N2^{-m}$ such zeros for $2^m\le N/16$ and large $N$. On a fixed complex disk about $\ell_*=(D'+1)^{-1}$ in length,
$$
 |f_{e_{\lambda_m}}(\ell)|\le C_2\exp(-c_2 N^{1/6}2^{-m}).                 \tag{T1}
$$
This argument uses no smallness in a boundary trace.

## Interpolation and propagation

The points $P+\ell_* e_0^*$ with $e_0^*=e_z$ have uniform fluid clearance. Complexify both mirror variables in a fixed small polydisk by the layer formula and its Schwarz conjugate. The bounds from sector.md, or compactness of the pulled-back solutions, give a uniform bound $C_3$ there. Thus after shrinking the length disk the functions in (T1) are holomorphic with this bound in $|\lambda|\le a$ for some $a>0$. Ignore a fixed number $m_0$ of early angles so that the remaining ones have $|\lambda_m|\le a/8$. Use $M=\lfloor(\log_2 N)/12\rfloor$ consecutive angles starting at $m_0$. On $|\lambda|\le a/8$ the Lagrange polynomial has modulus at most
$$
 C M(C'(m_0+M)^2)^M \exp(-c N^{1/12})
$$
because the minimum gap is bounded below by $c'/(m_0+M)^2$. The holomorphic interpolation error is bounded by $C (2/7)^M$, from Cauchy's formula on $|\lambda|=a$ with the product of the node differences in the numerator and the corresponding contour differences in the denominator. This proves the power bound on a fixed complex mirror bidisk by the inverse function theorem for polar coordinates at $\ell_*>0$.

Write $V=\Re(\eta W)$, so $V|_{x=0}=0$, $\partial_xV|_{x=0}=2L_A$. Its series in $x$ has term
$2x^{2l+1}(-\Delta_{\parallel}-1)^l L_A/(2l+1)!$. On a smaller mirror bidisk of clearance $d_*$ the Cauchy bound on the numerator's differentiated part is at most $C N^{-c}3^l(2l)!\max(1,d_*^{-2l})$. Thus on a fixed small ball $|V|\le C' N^{-c}$. Continue over a chain of balls in the fluid from that ball to an annulus enclosing the solids. For radial graphs the ray along $e_z$ to infinity and a full annulus suffice. A fixed compact portion of the path has positive uniform clearance by compactness, so the number and radii may be fixed. For detail, $e^s V(X)$ in four real variables is harmonic. The squared spherical mean at radius $r$ is a sum of nonnegative multiples of $r^{2l}$ by the orthogonality of homogeneous harmonic degrees, hence logarithmically convex in $\log r$. Applying this at three nested radii, then bounding the supremum on a smaller ball by the mean on a larger sphere by the Poisson formula, propagates a fixed positive power of the small bound per step using a uniform bound on the largest ball. Fixed smaller-ball derivatives obey the same estimate. Compactness bounds both parts of $W$ on the annulus. On a sphere there, writing $Z=\Im(\eta W)$, the conserved flux is
$$
 \frac{\|F_A-F_{MA}\|_2^2}{16\pi^2}=\int (V\partial_r Z-Z\partial_r V)\,dS.
$$
The asserted conclusion follows after reducing $c$. No complex near-field estimate was inferred by continuing one part as the other.

## Alternative schedule (distinct from the main experiment)

For the dyadic interval $[2^n,2^{n+1})$ cycle through $M_n=2^{\lfloor n/12\rfloor}$ equally spaced points of $[0,a_*)$ with spacing $a_*/M_n$, where $0<a_*<\min(a/8,\Lambda)$. Reserve the even indices within each block for these cycles and the odd ones for the original 2-adic prescription applied to $(j+1)/2$ (retain the weights and endpoints of the actual $j$). This scheme is fixed once. The odd subschedule gives harmonic divergence for every original direction, so the limiting criterion of sector.md holds without alteration. In any sufficiently large full block the even subschedule has at least $c\,2^n/M_n$ successes per grid point. In (T1) this gives $\exp(-c 2^{n/12})$. Reduce the grid by taking every $2^q$-th node for a fixed large $q$. For $M=M_n/2^q$ the Lagrange growth bound is now only $C_4^M$, with $C_4$ independent of $q,n$. Indeed the denominator at node $i$ is $(a_*/M)^{M-1}i!(M-1-i)!$, and the numerator is at most $(a/4)^{M-1}$. Take $q$ large enough to absorb this growth. The contour error is still $O((2/7)^M)$. The subsequent propagation preserves the exponential form, changing constants. Use the last complete block for arbitrary $N$. No existence of a sequence paying either schedule is inferred.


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
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. Its trace-generating rule is given in induction.md. We shall need only (R1). Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

Take the finitely many plates at sufficiently large **fixed** $L$. The positive-side plates lie strictly on $x>0$ and outside the receiver. Join them to the positive protruding face by a finite smooth embedded tree of thin solid tubes there, avoiding the measurement chart, the three control patches at the initial design, and the opposite solid. For example take one trunk exiting from the positive $x$ pole and branches ending at interior points of the plate faces away from their centers. The ray out from the pole has space to turn before reaching any plate. The complement of finitely many disjoint flat disks in that half-space outside a large ball is path connected by detours around the rims, and the finitely many arcs can be separated by small perturbations. Use new attachment points at distinct regular disks of the trunk or replace branch nodes by small rounded hubs. Smoothly thicken each ellipse and round the joins in shrinking neighborhoods. The thickening can be nested between its closed plate and an arbitrarily small neighborhood, by using a smooth rounded slab that contains the plate and smoothing tube unions outwards. The material then contains the receiver. Each tube attaches two different ball-like pieces along end disks. Iterating along a tree leaves a smooth ball-like material with connected boundary. Reflect this entire construction to get the other solid. At the positive additions the original positive-side ordering is preserved. The common exterior is connected: the initial radial union is ball-like with a Lipschitz edge, and the new disjoint trees attach to it only by disks, so the boundary of the union remains one embedded topological sphere with a collar on each side. Equivalently one can reroute exterior paths around each attached ball-like piece along that part of its outer collar separate from the original wall. Likewise the room acquires connected negative-side appendages through attachments on its outer face. There is no hidden component. Smooth small control motions are realized by ambient diffeomorphisms, translating each plate in its own neighborhood, supported in the positive half-space away from the rim and from the reflected solid, and separately moving the receiver patches. At fixed $L$ these maps may be chosen independent of thickness. They transport the rounded connections too.

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

For the room, extend Dirichlet functions by zero in the enclosing ball. A weak $H^1_0$ limit is supported on the closed original room up to a volume-zero set (finite plates and tubes reduced to arcs). Hence it belongs to the original $H^1_0(Q)$ by the Lipschitz boundary. Every test compactly supported in $Q$ is eventually admissible. The resolvents of $-\Delta+1$ with zero extension therefore converge in operator norm on the fixed ball's $L^2$ space. Indeed any weakly converging bounded sequence of right sides has solutions bounded in $H^1_0$, each subsequential limit is identified by testing on compactly supported functions, and the convergence in $L^2$ is strong. Compactness of the limiting resolvent proves norm convergence by contradiction on arbitrary varying unit inputs. Contour projection at $1/2$ in this resolvent gives exactly two modes in a fixed isolating window, with the rest separated.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives. For the room, use the shifted coercive forms. Their solutions converge also strongly in $H^1_0$ by the energy identity even for weakly converging bounded $L^2$ inputs. Thus form-derivative times solution converges in the dual. The extra differentiated mass term on the input converges in the dual by compactness of the $L^2$ to $H^{-1}$ inclusion. This proves the corresponding operator norm convergence for the resolvent derivatives, hence $C^1$ convergence of the spectral matrices by the fixed contour and mass-normalized frames. Equivalently use the matrix of the inverse shifted operator in those frames with target $\tfrac12 I$, inverting its two-dimensional restriction to recover the energy matrix. The compact parameter sequence arguments give uniform convergence on small closed boxes. These assertions require no variational claim that the original room's fields converge to the *physical* solution there.

It follows by finite-dimensional persistence in illumination.md that the spectral and field conditions can be imposed together at a fixed positive width. Subsequent small smooth changes of the whole material retain a regular finite calibration by the same argument. The mirror of a point of the cap around a plate center belongs to the own exterior and lies on the reflected wall exposed to the common exterior. At the chosen large $L$ above, before thickening, the total has modulus greater than $3/4$ at such a reflected center, uniformly on the control box. The positive-thickness value at a corresponding exposed reflected wall point stays greater than $2/3$ for small thickness by uniform interior convergence and the clearance at the center on this side. Thus the finite system passes (R1) and the spectral test simultaneously, and a separate full-wall test fails.

## Removing local symmetries before the infinite induction

There is no need to keep any flat plate, round join, circular patch of revolution or prescribed artificial interface in the exposed face. Before using this start take a fixed smooth parametrization by $S^2$, equal to the original radial parametrization in a collar of $v=0$. Such parametrizations exist because the attached trees replace a disk by a smooth disk, with the collar unchanged. One can extend the collar parametrization by a disk diffeomorphism on each side (an orientation-preserving boundary circle diffeomorphism can be interpolated to a rotation on a smaller concentric circle by interpolating increasing lifts). Use the same parametrization transported by the control diffeomorphisms. A useful analytic comparison parametrization in this collar, continued separately to each side, is
$$
 H_*(u)=\frac{b\,u}{1-v+v^2 \exp(-1/v^2)}.
$$
Its series at the seam agrees with the receiver's. The parametrization difference is flat there, in all controls as well. Multiply its quotient by a cutoff equal to zero near $v=0$ and one outside a slightly larger collar, with divisor $\exp(-1/\sqrt{|v|})$ off $v=0$. This smooth function (extended by zero) can be approximated to arbitrary fixed finite smooth accuracy, including first control derivatives, by polynomials in the sphere coordinates with smooth control dependence, for example by spherical harmonic partial sums. Multiplying back by $\exp(-1/\sqrt{|v|})$ and adding $H_*$ gives arbitrarily close families since the discarded original difference is flat. They are real analytic on each open hemisphere and have identical parabolic jets at the seam. Choose the approximations with some nonzero component in the radial direction of the polynomial at $P$ uniformly on a small control box. This can be done by adding a small multiple of $u$ after approximating a cutoff quotient identically zero near the seam. In particular the exposed wall differs from the exact paraboloid arbitrarily near $P$. 

Smooth embeddings with the exhibited ordering, clearance away from the seam and transversal intersection there retain all these properties under sufficiently small changes with the fixed jets. For instance in the seam charts the two heights differ by $2x+O(x^2)$ with uniform constants, while away from them the two compact parts are separated. Small families also preserve the topology of both differences and common exterior by ambient isotopy: in each chart flatten the two transverse sheets by their defining functions, or equivalently solve both normal-velocity constraints locally on their overlap and use a partition of unity and the flow of the resulting smooth ambient velocity. For the spectral form argument one needs only a uniformly small $C^1$ pullback. The new receiver pair and its true observations therefore have a regular calibrated point by persistence once again. No open patch is kept from a prescribed local round or planar model. The whole exposed face is connected and analytic. Suppose a nonzero infinitesimal rotation is tangent on a nonempty open patch of that exposed face. The analytic tangency identity extends over the entire connected open face. For each point of the rim the identity and all its derivatives in both wall variables therefore vanish from the exposed side. Since the parametrization agrees to infinite order with the paraboloid there, the tangency function for the analytic paraboloid has identically zero jet, and by analyticity vanishes on the whole paraboloid. Tangency at the rim alone would not suffice: $(z,0,b-x)$ is tangent to the parabolic tangent planes along the circle. Having obtained tangency everywhere on the paraboloid, the rotation flow preserves that closed surface by local invariance and continuation of the flow. It fixes the unique vertex of maximal Gaussian curvature, since for the graph $x=(y^2+z^2-b^2)/(2b)$ that curvature is $b^{-2}(1+(y^2+z^2)/b^2)^{-2}$. It also preserves the normal line there. This forces a rotation about the $x$ axis. Such a rotation is excluded by choosing generic plate positions: the orbit of a positive plate center about that axis contains a point separated from the finite plates, tree and receiver. The same separation holds at a nearby exposed wall point, and persists under the final perturbations. This observation only checks the absence of an accidental rotational patch.

The nonzero polynomial component above allows a direct check on (10) for this particular stress family. In the exposed wall the graph differs from its convergent Taylor paraboloid by a quantity of order $\exp(-1/\sqrt v)$ along the positive meridian near the marked point, up to nonzero bounded factors. Indeed the radial component at the seam may be chosen along $u$ with the other components of the polynomial there arbitrarily smaller, hence with a nonzero projection on the wall normal. The parametrization-to-graph conversion is transverse. The collar correction of $H_*$ itself is exponentially smaller. Such a lower bound is incompatible with (10), as shown in induction.md. Separately, the unfitted wall value obstructs a physical mirror match independently of this choice of exposed flat term. These examples are for testing the reach of successive genuine calibrations; they are not proposed as final matching bodies.


**induction.md**

# A nonlinear induction at one physical crossing

## Statement of the intermediate result

Use the coordinates and finite start of receiver.md. It is possible on **one** legal smooth solid, for $p=e^{iz}$, $\eta=1$, to have all of the following simultaneously.

1. The mirror mate has just one transverse circle of contact, with positive symmetric difference, connected common exterior and a connected Lipschitz difference room with full Dirichlet multiplicity exactly two at 1. Both phases of the true pressure satisfy (R1).
2. Every real row $J_{ab}=\partial_t^a\partial_s^b\partial_x\Re U_A(P)$ is zero, using fluid-side derivatives. No model values are imposed on the free high-order coefficients.
3. In addition to a fixed finite prefix, there are blocks of **consecutive** pairs of the prompt schedule, with lengths tending to infinity, on which both endpoints are exact zeros of the true real reading. Each prescribed direction occurs infinitely often. For any list of finite block lengths tending to infinity, the lengths can be those on the list. Their starting indices are chosen in the construction and may be very large. The available weight in this result is summable. We make no claim about arbitrary block locations.
4. At an exposed point of the reflected wall the actual total has modulus greater than $1/2$. The far fields differ. This is a physical countertest for inferring a match from the unweighted infinite successes or from the full real jet without the point remainder. We do not use these plates as a candidate after that test.

The induction step applies also from other regular finite starts with the same formal seam and local solvability of the specified finite rows. For the stress version we use *one* start with its own fixed controls and bounds. All further changes near the marked point are on the buried side. We give the cost with stage-dependent constants. The statement does not assert a uniform inverse across jet orders.

## The independent rows in three dimensions

Let $x,t=z-b,s=y$ be the physical coordinates near the marked point. The tangential coordinates of the tangent plane of the wall are $(u,s)$ and the normal is $N$, as in (R1). Reflection exchanges $u,N$. Zero of all $J_{ab}$ is equivalent to zero of the whole jet of $V=\Re(U_A-U_A\circ M)$: the value on the mirror plane vanishes to all orders, the first $x$ derivative has jet twice the specified rows, and the Helmholtz equation determines higher normal derivatives successively. All comparisons are between one-sided jets computed from the corresponding smooth fluids. No continuation across the wall has been assumed.

The formal boundary is the paraboloid $|X|-x=b$ to every order at $P$. The actual surface need not be that paraboloid on either side. For a formal solution with zero boundary trace, the pressure jet through degree $n$ in the two tangential variables determines the field jet through degree $n+1$ and conversely. Indeed in graph coordinates the coefficient of the second normal derivative in the equation is positive, and the zero trace and true normal derivative determine the coordinate Cauchy data. Differentiating successively gives the assertion, with the differences at the first new degree given by the flat homogeneous harmonic Cauchy problem. At each step all reference geometry jets are fixed.

There is a possible extension obstruction: a partial symmetric jet might cease to admit symmetric extensions at higher degree. We verify explicitly that it does not occur for this *formal* wall. Use
$$
 x=(S^2-T^2)/2,\quad (z,y)=ST(\cos\phi,\sin\phi),
 \qquad S=\sqrt b+\xi,\quad T=\sqrt b+\zeta .
$$
Then the wall has formal equation $\zeta=0$, the mirror swaps $\xi,\zeta$, and $(u,N,s)$ at first order are $(\sqrt{2b}\,\xi,\sqrt{2b}\,\zeta,b\phi)$. For $F=\sqrt{ST}\,U$ the Helmholtz equation becomes
$$
 (\partial_\xi^2+\partial_\zeta^2+V(\xi)+V(\zeta))F=0,\qquad
 V(a)=(\sqrt b+a)^2+(\sqrt b+a)^{-2}(\partial_\phi^2+1/4).
$$
This follows by first removing $\rho^{-1}\partial_\rho$ with the square root of $\rho=ST$ and then multiplying the planar Laplacian equation by $S^2+T^2$.

Write $D_c(a)$ for the formal solution operator of
$(\partial_a^2+V(a)+c)D_c=0$, $D_c(0)=0$, $D'_c(0)=1$.
Its coefficients are polynomials in $\partial_\phi^2,c$ and commute. Hence for $j,l\ge0$
$$
 [c^{2j}]\,D_c(\xi)D_{-c}(\zeta)\phi^l
$$
is a symmetric formal solution with zero trace. Its least total degree is $4j+2+l$, with first transverse degree $4j+2$. To see this, a term $c^p\partial_\phi^{2q}$ in one factor requires power at least $1+2p+2q$ by the ODE recurrence. The term of degree $1+2p$ at $q=0$ has coefficient $(-1)^p/(2p+1)!$ for $c^p$. The transverse monomial $\xi^{4j+1}\zeta\phi^l$ therefore has nonzero coefficient and there is no lower total degree.

Conversely at homogeneous degree $d_0$ a harmonic polynomial symmetric under the swap and zero on the tangent wall is zero on both coordinate planes. Decompose by powers of $s$. At its least transverse degree $m$ the coefficient is harmonic in $(u,N)$, hence proportional to $\Im(u+iN)^m$ after imposing zero on $N=0$. Swapping $u,N$ preserves precisely the even degrees $m\equiv2\pmod4$ among the sines also zero on $u=0$. Equivalently the missing mirror-odd factor in the angular coordinates of the question is $\cos(m\pi/4)$. The formal elements above supply each allowed leading term with $l=d_0-m$. Subtract the corresponding leading homogeneous polynomial and repeat at larger transverse degree. This gives a basis including all the three-dimensional corrections forced by the $s$ derivatives. By subtracting the full formal solutions one degree at a time, any partial symmetric field jet satisfying the equation and wall to that order extends formally. In particular at stage $n$ (field degree $n+1$) there are
$$
 p_n=n+1-\lfloor(n+3)/4\rfloor
$$
new real independent rows. Subtract the extension selected linearly from the already symmetric lower degrees, then project the degree $n$ real pressure to a complement of the allowed leading subspace. Denote this map by $F_n$. Extend the linear row definitions to all lower jets by any fixed linear splitting. On changes with zero lower jet, its principal map is a surjective linear map $T_n$ on homogeneous real pressure polynomials of degree $n$. This construction lets every compatible free coefficient respond to the actual plane. The only extra low equations here are the finite start (R1), which includes both phases.

## The actual shape derivative and its scale

On a smooth wall with $\nu$ pointing toward the fluid, a real displacement field $\mathcal X$ induces speed $h=\mathcal X\cdot\nu$. For fixed fluid points the Eulerian derivative $V_h$ of the total is outgoing, solves the homogeneous equation and has whole-wall trace $-h q$. This follows by differentiating the pulled-back variational problem of sector.md, undoing the pullback at fixed interior points, and differentiating the zero trace. There is no incident derivative. In a height chart $N=H(u,s)$ a vertical variation $\delta H$ has $h=\delta H/\sqrt{1+|\nabla H|^2}$, and $dS$ cancels this denominator. Let $G(X,Y)$ be the outgoing zero-wall Green function with $-(\Delta_Y+1)G=\delta_X$, constructed by correcting the free kernel. The outgoing boundary term at infinity cancels in bilinear Green's formula; the outward normal of the fluid along the wall is $-\nu$. Thus
$$
 DL_X[\mathcal X]=-\Re\int_{\partial A} h(Y)q(Y)
                  \partial_{X_x}\partial_{\nu_Y}G(X,Y)\,dS_Y.          \tag{D1}
$$
The observation points and the angle schedule are fixed. At a single stage the parameter chart will include a finite set of old calibration controls and profiles on a shrinking patch.

Let $n\ge2$ be fixed for the moment. Assume the previously imposed finite system is a regular zero in old real parameters $a$ near $a=0$. The old system includes (R1), the complete spectral equations, all $F_j$ for $2\le j<n$ and any previous endpoint equations. The old chart is smooth, with identical full wall jets at $P$. Any earlier local patches at a positive distance from $P$ can be avoided by going to a smaller radius. Use coordinates $Y=(u,s)$ in the tangent plane, with a fixed open disk $B_*$ compactly contained in
$$
 \{1<|Y|<2,\ u<-1/2\}.
$$
In the old wall height chart add
$$
 \delta H(Y)=r^n h(Y/r),\qquad h=\sum_{i=1}^m t_i h_i,\qquad
       h_i\in C_c^\infty(B_*;\mathbb R).                           \tag{D2}
$$
Here $t_i$ are real controls, independent of the physical length variable. The support is on the buried side since $x=(u-N)/\sqrt2<0$ there, with clearance of order $r$ from the other wall. The amplitudes range over any fixed bounded set. The chart is exactly the old chart near $P$ for each fixed $r$. It preserves the seam and its tangent data without adding dependent equations.

A useful precaution is to rescale the old outputs **before** solving for their correction. Choose the old parameters themselves to be the old outputs minus their targets, using an invertible minor. Split $a=(a_0,a_*)$ with $a_0$ the two real entries of $q(P)$ before adding (D2). Set
$$
 a_0=r^n c_0,\qquad a_*=r c_* .                                 \tag{D3}
$$
On every fixed bounded set in $(c_0,c_*,t)$ the old field, without (D2), in scaled coordinates $(X-P)/r$ divided by $r^2$ tends smoothly on bounded charts to $(1+i)Nu$. Indeed the scaled linear term is $O(r^{n-1})$, the quadratic term follows from (R1), and the smooth old solution family controls the Taylor remainder. This convergence holds with two parameter derivatives (the limit is independent of the parameters). We also use these letters $N,u,s$ for the orthonormal scaled coordinates when no confusion results.

We claim that the *change* in the field, after division by $r^{n+1}$, converges in the scaled half-space to the harmonic Poisson extension
$$
 Z_h(N,u,s)=-\frac{1+i}{2\pi}\int_{B_*}
          \frac{N\,Y_1 h(Y)}{(N^2+|(u,s)-Y|^2)^{3/2}}\,dY .         \tag{D4}
$$
The convergence is smooth near zero up to the unchanged wall under flattening, and on interior compact sets disjoint from the support. It holds with two derivatives in the bounded parameters of (D2)–(D3). The change at any fixed old observation away from the patch, including fixed field derivatives at interior points, is $O(r^{n+3/2})$. We give details because source multiplication by the *true* pressure and control of nonlinear interactions matter here.

Pull the new solution back to the old domain by the vertical translation (D2) times a cutoff in $(N-H(Y))/r$ equal to one at zero and supported in a fixed scaled collar. The map differs from the identity by $O(r^n)$ with first derivative error $O(r^{n-1})$. The difference of the pulled-back and original fields has zero wall value. Its equation in the fixed enclosing ball has right side the negative form difference applied to the old field. In the support of volume $O(r^3)$ that field is $O(r^2)$ with gradient $O(r)$, and the coefficients of the form difference are $O(r^{n-1})$. Hence the right side is $O(r^{n+3/2})$ in the energy dual. The inverses are uniformly bounded by a norm-small perturbation of the old inverses. This gives the asserted energy bound and the fixed-point estimates away from the support by local regularity. For parameter derivatives one may first identify the old domains by smooth maps equal near the marked point to the height difference with a fixed collar cutoff. All old height differences and their parameter derivatives are flat at zero. In these coordinates the moving support has the same scaled smooth bounds; the form differences and their derivatives up to any fixed order are $O(r^{n-1})$ and the differentiated old fields obey the same size estimates. Differentiation of the inverse, whose coefficient derivatives are bounded, proves the same energy bound through two parameter derivatives, and through three if needed for compactness.

After scaling and division by $r^{n+1}$ the pulled-back difference has bounded gradient in $L^2$ and bounded $L^6$ norm on the expanding truncated domain. The latter follows by the fixed-ball Sobolev inequality after zero extension through the old wall. In scaled charts the uniformly elliptic equations have bounded smooth coefficients at every fixed order and smooth bounded right sides in divergence form: the coefficient differences divided by $r^{n-1}$ have this property, the remaining factor is the scaled old solution divided by $r^2$. Ordinary local estimates including zero Dirichlet boundary estimates give smooth compactness. This holds also after differentiation in the parameters, using the undifferentiated estimates first. Write $X_h$ for the limiting scaled displacement field, $h$ times the normal coordinate direction with the collar cutoff, and $U_2=(1+i)Nu$. Subtract $X_h\cdot\nabla U_2$ from any limit of this pulled-back difference. The result is harmonic in the open half-space: on compact interior sets this is the ordinary fixed-point difference, by Taylor expansion undoing the pullback. Its boundary trace is $-(1+i)u h$, and it still has finite gradient energy and finite $L^6$ norm. The unique such solution is (D4). Indeed the difference from that Poisson solution extends oddly across the plane to a globally harmonic $L^6$ function, which is zero by the mean value bound. The same limit and derivatives follow by compactness with higher parameter derivatives and uniqueness. In the unchanged charts no subtraction term is present. This also derives the sign independently of (D1). In particular the degree $j$ pressure terms change by
$$
 r^{n-j}\big([\partial_N Z_h(0,\cdot)]_j+o(1)\big),                \tag{D5}
$$
where brackets mean the homogeneous Taylor component in the tangent variables. The normalizing graph metric tends to the flat one in scaled smooth norms. Formula (D5) applies to $j\le n$ and includes two parameter derivatives with the scales in (D3).

The change in the three full spectral entries is $o(r)$ with the same derivatives. To check the borderline case $n=2$, pull back the old room with the localized map on its inner face, taking the identity on the outer face. More precisely the map from the old room to the new one agrees with the height change at the buried part of the $A$ wall and is cut off a small fixed multiple of $r$ into the room. It is the identity away from that collar. The reflected patch is at $x>0$ strictly inside $A$, hence does not move the boundary of $Q=MA\setminus\overline A$. The uniform angular separation on the support ensures such a collar fits. The supports of the changed coefficients lie in shrinking neighborhoods of $P$. The coefficients change in $L^\infty$ by $O(r^{n-1})$ as do all fixed parameter derivatives in the chart. For a selected old resolvent solution on the contour with a fixed smooth reference input, this form difference applied to the solution is $o(r^{n-1})$ in the dual: the old solution has vanishing local $H^1$ norm on the shrinking support, uniformly by compactness of the old solutions in $H^1$. This applies to each fixed parameter derivative and contour point, uniformly on the compact contour. The old family is identified by smooth maps also for the room; one may choose maps flat at $P$ relative to the identity by solving the two height constraints in the transverse coordinate chart. Invert the perturbed form by a small operator perturbation on the contour. Subtraction and differentiation now give $o(r^{n-1})$ in $H^1$ for the changes of the projected reference vectors. The explicit energy and mass integrals on these vectors change by the same bound. In making this comparison define the room matrix in the transported frame obtained by projecting the same fixed reference vectors after pullback; no differentiation of an arbitrarily rotating basis is needed. After normalization this proves the assertion.

## Eliminating the entire old system

Divide the old pressure value row by $r^n$ and all other old rows by $r$ in the coordinates (D3). On bounded parameter sets the resulting map is
$$
 (c_0,c_*)+B h+o(1)
$$
in $C^2$, with fixed finite linear $B$. Indeed only (D5) at $j=0$ for the first group and at $j=n-1$ for the other group can survive. The endpoint and spectral changes obey the smaller bounds above. For any fixed bounded ball of $t$ choose a sufficiently large ball of $c=(c_0,c_*)$. Persistence or the uniform contraction solving for $c$ gives $c(t)=-B h+o(1)$ in $C^2$. This is an exact old-system chart, with $a=O(r)$ including its first two derivatives. In particular $q(P)=0$ before the new motion up to an error $O(r^n)$, a condition that would be lost by replacing all controls indiscriminately by $O(r)$.

On that chart
$$
 F_n^{\rm new}=F_n^{\rm old}+T_n\big([\partial_N\Re Z_h(0,\cdot)]_n\big)+o(1),
                                                                    \tag{D6}
$$
with the same $C^2$ convergence, where “old” on the right means the original member at $a=0$. For a new point $P+r\ell e_\lambda$ with $\ell$ near one, its scaled real reading has the form
$$
 r^{-n}L_{\rm new}(P+r\ell e_\lambda)
 =\ell^n A_\lambda
 +\mathcal R_n(\partial_x\Re Z_h)(\ell e_\lambda)+o(1).             \tag{D7}
$$
In this formula $\mathcal R_n$ subtracts the mirror Taylor polynomial through degree $n-1$ at zero before evaluation, and $A_\lambda$ is the original degree $n$ coefficient in that direction. The scaled $\partial_x$ on the right is $(\partial_u-\partial_N)/\sqrt2$. To verify (D7), the *new* reading's Taylor polynomial through $n-1$ vanishes by the exact old rows. Apply the subtraction to both the old smooth family at $a$ and the scaled change (D4); the former has uniformly bounded higher derivatives so only its limiting degree $n$ term remains. The formula holds with every fixed finite number of length derivatives near one and two parameter derivatives. Thus clustered readings must be tested as divided differences, not treated as independent copies of their common limit.

## Why the limiting matrix is onto

The row kernels in (D6) are independent functions on $B_*$. After division by the common never-zero $Y_1$ there, they are selected combinations of the derivatives of order $n$ of $|Y|^{-3}$. All those derivatives are independent. For example decompose their homogeneous differential polynomial over $\mathbb C$ into the basis $(\partial_1+i\partial_2)^k(\partial_1-i\partial_2)^{n-k}$. Acting on $|Y|^{-3}=(z\bar z)^{-3/2}$ locally gives distinct angular characters times nonzero constants at the same radial power, using complex derivatives with $z=Y_1+iY_2$. The projection $T_n$ is surjective.

Add any finite list of distinct angles in the prescribed interval and the evaluation and successive length derivatives through any fixed finite multiplicity at $\ell=1$ in (D7). They remain independent together with (D6). In the complexified tangent source plane put
$$
 (N_\lambda,u_\lambda,s_\lambda)
   =(\cos\lambda/\sqrt2,\cos\lambda/\sqrt2,\sin\lambda),\quad
 Q_{\lambda,\ell}(Y)=|Y|^2-2\ell(u_\lambda Y_1+s_\lambda Y_2)+\ell^2 ,
$$
where $|Y|^2$ now denotes the bilinear polynomial. Each $Q_{\lambda,1}=0$ is a smooth irreducible conic, since its translated quadratic has nonzero constant $N_\lambda^2$. These conics are distinct, and none is a component of $|Y|^2=0$. The singular part of the kernel before the Taylor subtraction is $\partial_x(N Q^{-3/2})$ evaluated at $(N,u,s)=\ell(N_\lambda,u_\lambda,s_\lambda)$. Its highest singular coefficient on that conic is a nonzero constant times $N_\lambda Y_1$, since $\partial_x Q=-\sqrt2 Y_1$ on the mirror. The $d$-th length derivative has highest exponent $-5/2-d$ with additional factor a nonzero constant times $(\partial_\ell Q)^d$ there. None of the indicated linear factors vanishes identically on the conic. Taylor subtractions have singularities only on $|Y|^2=0$.

Any linear relation valid on the real open disk continues as a local analytic identity along paths avoiding this finite union of algebraic curves. Such paths to a punctured neighborhood of a generic point of any selected conic exist, for instance via complex lines avoiding the curves except at finitely many points. Continue the square roots along the path and approach that point transversely. The highest exponent present for that conic cannot be canceled. Descend the exponents and then apply the previous pressure argument. This proves real linear independence, without assuming any complex physical sources. Testing against real smooth profiles supported in $B_*$ therefore gives a square invertible matrix on some finite family $h_i$: the image is a subspace of a finite real space with zero annihilator.

## Exact blocks on the actual schedule

At stage $n$ let $k_n$ be the requested finite length. Take $J$ a sufficiently large power of two, larger than $2 k_n$ and all earlier indices. For $1\le i\le k_n$ take both endpoints of $j=J+i$. The direction of $j$ is exactly that of $i$. Choose
$$
 r=\tau(2J),\qquad \ell_{i,v}=\tau(2(J+i)+v)/r,\quad v=0,1 .
$$
All scaled lengths tend to one, and within each ray they are distinct. For fixed stage their pairwise gaps are comparable with $r^3$, by differentiating $\tau$. Within each ray replace successive scaled readings (D7) by their Newton divided differences in $\ell$, including the initial value. Their common zero is equivalent to zero of all the supplied readings. By the integral formula for a divided difference (iterate the fundamental theorem of calculus on the simplex), these rows converge in $C^2$ of the profile parameters to the corresponding length derivatives divided by their factorials. This uses precisely the length derivative convergence in (D7), with no precision loss from nearly equal nodes in the proof.

Thus the new equations consisting of (D6) and these divided differences, in the **exact old chart**, have form
$$
 b_n+M_n t+o(1) \quad\text{in } C^2
$$
on each fixed bounded ball, where $M_n$ is a square invertible real matrix of the limiting kernels just proved. Both the old-chart solution and these estimates hold on the ball of radius $2+2\|M_n^{-1}\|(|b_n|+1)$ by taking $r$ sufficiently small after fixing $n,k_n$ and the profiles. A quantitative version is useful. Around $-M_n^{-1} b_n$ take a ball of radius one. Require the error and its first two derivatives there to be less than $1/(8(1+\|M_n^{-1}\|))$. The contraction from illumination.md then solves the exact equations with an invertible derivative and quadratic remainder at most $\|t-t'\|^2/(16(1+\|M_n^{-1}\|))$ after linearization at $t'$. The old corrections stay $O_n(r)$ in their old coordinates, and the shape remainder from their reparametrization is bounded by $C_n r\|t-t'\|^2$ on that chart. The added graph has $C^a$ norm at most $C_{n,a}r^{n-a}$ for every fixed $a$. Constants include the chosen profiles, length, receiver and previously calibrated family. Regularity for the next stage follows from the invertible old block and this invertible reduced block, undoing all nonsingular rescalings and divided differences. The proof selects a finite $J$ at each step and does not allow the body to grow with it.

## Actual gain, dual distance and weak signs

Here is more detailed cost accounting for one extra row in such a block. It also specifies a norm for which the row comparison has two-sided bounds. Use as coordinates on the finite family the pre-motion old outputs scaled as in (D3) and the profile coefficients $t$, with the Euclidean norm on parameter velocities. These give a norm on the associated real normal speeds: the derivative of the complete equations in these parameters is invertible in the stated neighborhoods for small $r$, so no nonzero velocity has zero normal field. This is a stage-dependent, explicitly parametrized norm. Its physical $C^a$ consequences are the bounds above. Retaining old outputs, $F_n$ and any earlier rows in this block restricts the tangent to the kernel of their differentials. The gain in an independently scaled new divided-difference coordinate is between two strictly positive finite constants depending only on this stage, uniformly for all sufficiently large choices of $J$. Indeed the full rescaled differential and its inverse are bounded: first use the old block in the $c$ variables, then the reduced $M_n+o(1)$ in $t$. For this comparison the new differences need only be differentiated **on** the old constraint chart. Equivalently extend them constantly in transverse old output coordinates; adding multiples of retained rows changes no gain. The coordinate changes from $(c,t)$ to (scaled old outputs, $t$) have bounded derivatives and inverses. The dual distance statement for any differential row $b'$ is
$$
 \sup_{\|v\|\le1,\ DF\,v=0}|b'v|
   =\inf_\lambda\|b'-\lambda DF\|_*.
$$
In the chosen norm this is orthogonal projection onto the kernel. More generally a norm-preserving Hahn–Banach extension from the kernel gives the equality for finite retained rows on a real normed space. The upper estimate follows by the bounded row norm in the reduced chart, the lower by applying the bounded inverse to a coordinate vector. Rank alone would not give the bounds after rescaling.

Suppose $d_0$ length nodes on this same direction in the current block are retained at exact zero, and the other retained nodes on that direction are from earlier fixed stages. Use $w=2j+v$ for the new endpoint and let $B_{\rm old}$ be the finite half-plane Blaschke product over these retained nodes. Each earlier-stage factor tends in modulus to one at the new node. Each current-block factor is comparable to $r^3$, as is each corresponding scaled length gap. With previous values zero the undivided new value equals the divided difference times the product of its scaled length gaps, and exactly the same identity holds upon tangent differentiation. Therefore, writing $g=f(\tau)/(1+w)$ as in sector.md, for the restricted family,
$$
 \left|\frac{g(w)}{B_{\rm old}(w)}\right|\le C_n r^{n+3},
 \qquad
 c_n r^{n+3}\le
 \sup_{\|v'\|\le1,\ DF\,v'=0}
 \left|\frac{Dg(w)[v']}{B_{\rm old}(w)}\right|
 \le C_n r^{n+3}.                                                \tag{D8}
$$
Here $v'$ denotes a parameter velocity. The result uses $1/(1+w)\asymp r^3$ and exact zeros at fixed endpoints. The letter $F$ in this formula includes all retained constraints, in particular the full spectral conditions. The constants for earlier-stage products may be made uniform in the current $J$ by enlarging its threshold. The same scaling is explicit before division, with the extra $r^{3d_0}$. If needed, the quotient of the first variation is genuinely holomorphic after division: the derivative field with smooth boundary data has the usual exterior Green representation on the real smooth wall, and its layer potentials extend along the same strict sector, with at most extra polynomial growth. Zeros at the retained real points are removable after division. No uniform $H^\infty$ bound on its derivatives is assumed in (D8).

In particular this estimate is not a claim that the row price tends to zero in profile coordinates. To exhibit a nonzero price on an actual material, operate in the regular inverse chart about the simultaneous zero, retaining all earlier rows and prescribing the scaled next divided difference to be a fixed small real $\epsilon\ne0$. The same contraction bounds on a smaller ball give an actual material at this value, and the left side of (D8) is then comparable to $|\epsilon|r^{n+3}$. Its linear price $|b|/G$ lies between $c_n'|\epsilon|$ and $C_n'|\epsilon|$, and the nonlinear chart returns to exact zero at profile displacement $O_n(|\epsilon|)$ with the stated $C^a$ costs multiplied by $|\epsilon|$. The gain is paid physically by the shrinking graph height and old recalibration, not by a common factor in the quotient. At $b=0$ the row needs no payment. A positive residual with $G=0$ would have no finite linear price, a case excluded here by the row proof. Vanishing $G$ at a zero would in general give no regularity conclusion.

The stronger endpoint equalities also give feasible weak signs in these blocks. For a direct local sign test one can prescribe sufficiently small values of either sign to all endpoints at each fixed finite step: the divided-difference change of coordinates is invertible, so take a cube small enough that its image fits the inverse chart. For example for $m_*$ the largest count of nodes on one ray in this block, a raw-reading cube of radius $c_n r^{n+3(m_*-1)}$ suffices by the gap bound. An opposing choice on each pair has nonnegative oriented readings. At the zero, no nonzero nonnegative combination of the signed rows vanishes on the tangent to the earlier equality system, by the same full-rank proof. The curvature control supplies genuine feasible points; no permanent strictly positive sign margin is used. For the infinite statement take exact zeros on both ends.

## One legal limit and the lost weight

At the finite start choose positive tolerances in a fixed finite smooth norm (large enough to include $C^2$) for embeddings, chart radius, angle margin, compact housing, positive-volume difference, connected topology, spectral isolation and the independent reflected wall test. Existence follows by the transverse chart estimates and fixed-solid continuity above. For instance choose the volume lower bound as half the positive starting volume difference and retain the reflected value above $1/2$. Work in embedding coordinates on a single abstract sphere. At each step keep a bounded control chart as specified above, make earlier changes by moving its finite parameters, and insert the additional height in the common physical coordinates. Earlier supports can be kept disjoint from the new annulus. All old families preserve the same wall jet at $P$. The estimates imply that for each $n$ one can impose arbitrarily small $C^a$ increments for all integers $0\le a<n$, including the old-family correction, by choosing $J$ sufficiently large. There is a minor point about early stages if the fixed tolerance uses order $a\ge n$. Only small $C^1$ is needed for embedding, ordering, volume, spectral isolation and the reflected test: for the latter the variational pullback and interior estimates suffice. For the uniform cone use the $C^1$ tangent slope margin and a common chart, not a small second derivative change. Thus choose summable $C^1$ tolerances from the start, and from step $n$ require also a bound $2^{-n}$ in every $C^a$, $a<n$, decreasing these numbers by a fixed factor as needed. Every fixed higher order has just finitely many initial exceptions, all smooth. After any step the remaining freedom consists of its regular finite old controls and the real profiles on a smaller buried disk. No growth in the number of plates, the diameter or the number of handles occurs. All distances used by the earlier fixed readings have positive clearance in the limit by the uniform cone. We have a convergent sequence in every smooth norm, in particular a compact family formed by the sequence and its limit. The same summability may be imposed throughout the bounded correction balls at each step.

The limit is legal, and all the exact equations persist individually by smooth dependence and the spectral contour argument. At each stage the exposed face is modified only through the original finite design variables, since every new annulus lies on the buried side. Those original variables may be kept in a closed interior box by requiring their increments summably small as well, which is possible by (D3) in each previous finite chart. This retains the exposed-side properties of receiver.md. The reflected test point can be followed in that family. Finally impose $k_n/J\le2^{-n}$ and disjointness of the blocks. For each fixed $m$, $i=2^m$ occurs for all sufficiently large $n$ with the required direction. But $\sum_j1/j$ on the selected intervals is finite, even summed over all directions. If all passing intervals of some subset of directions accumulated with divergent weights on a set of angles having an interior limit, sector.md would contradict the independent reflected test. In fact, by tail.md this compact family cannot even pass arbitrarily late *complete* dyadic blocks. Continuity and compactness give a strictly positive infimum of the complete mirror far-field norm since the full-wall test remains separated.

In this proof (10) means the following estimate in tangent graph coordinates at $P$, with one constant $C>0$, on one fixed disk for all integers $N\ge1$:
$$
 |H(Y)-T_{N-1}H(Y)|\le C^{N+1}\sqrt{N!\,(\log(e+N))^N}\, |Y|^N.     \tag{10}
$$
Here $T_{N-1}$ is the Taylor polynomial at zero through degree $N-1$. Put $r=|Y|$ and $N=\lfloor c/(r^2\log(1/r))\rfloor$. For all sufficiently small $r$, $N\ge c/(2r^2\log(1/r))$ and $\log(e+N)\le3\log(1/r)$. With $N!\le N^N$ the bound is at most $C(C\sqrt{3c})^N$, hence at most $C2^{-N}$ if $c$ is small enough. The convergent paraboloid graph has Taylor tail bounded by $C_0(C_0 r)^N$ on a smaller disk by analyticity. Its jet is identical to this wall's. Thus (10) would force a bound $C'\exp[-c'/(r^2\log(1/r))]$ for their difference. Along the positive meridian $r$ is comparable with $v$ by the immersion and the difference has a lower bound $c_0\exp(-1/\sqrt v)$ by the nonzero normal component proved in receiver.md. This contradicts the forced bound. Only this direct proof of failure of (10) on the constructed body is used here. Neither the fixed-stage $o(1)$ errors nor the constants in (D8) supply the simultaneous critical estimate. The mechanism proves a nonlinear physical all-orders result with a specific loss.

The prefix in the construction uses the first alternative (complex derivative zero at each minus endpoint). The choice of $b$ and the local chart for $D$ precede that step. In all later perturbations we keep the uniform clearance by the strict slope margin. In the absence of the stated point-remainder hypothesis an infinite formal symmetry alone has not been promoted to a mirror match. This proves the asserted simultaneous example and the finite-block bound.


Use AGENTS.md to verify the above proof for the statement.