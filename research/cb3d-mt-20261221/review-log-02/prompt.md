Run_id: 20261221T092738Z_c886954d788f. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$. Let the wall of $A$ in a full tube of the circle $x=0,\rho=b>0$ with $z+iy=\rho e^{i\theta}$ be the smooth graph $a=H(u,\theta)$, $H(0,\theta)=H_u(0,\theta)=0$ and fluid above, $u=(\rho-b+x)/\sqrt2,\ a=(\rho-b-x)/\sqrt2$. The small positive diagonal belongs to the unbounded common exterior.

Show that for a physical mirror match every nonempty open arc contains a nonempty open subarc on which the exposed graphs divided by $u^2$ have the bounded holomorphic continuation (NC1). Prove (ND1) there for each nonidentical difference of two such profiles or one profile and an analytic germ with the same zero tangent. Prove the physical far-field inequality and the geometric properties for (ND2) and the specific modification with slower buried side in the last section. Include the comparison with the explicit two-sided bound (G1) in this text. This does not assert disjointness from every previous exclusion, or any general CB decision.
. Proof:
# theorem thm:actual_normal_graph_logarithmic_law

## statement
Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$. Let the wall of $A$ in a full tube of the circle $x=0,\rho=b>0$ with $z+iy=\rho e^{i\theta}$ be the smooth graph $a=H(u,\theta)$, $H(0,\theta)=H_u(0,\theta)=0$ and fluid above, $u=(\rho-b+x)/\sqrt2,\ a=(\rho-b-x)/\sqrt2$. The small positive diagonal belongs to the unbounded common exterior.

Show that for a physical mirror match every nonempty open arc contains a nonempty open subarc on which the exposed graphs divided by $u^2$ have the bounded holomorphic continuation (NC1). Prove (ND1) there for each nonidentical difference of two such profiles or one profile and an analytic germ with the same zero tangent. Prove the physical far-field inequality and the geometric properties for (ND2) and the specific modification with slower buried side in the last section. Include the comparison with the explicit two-sided bound (G1) in this text. This does not assert disjointness from every previous exclusion, or any general CB decision.

## proof
# A fixed real observation of the true exterior total

Take coordinates in which $p=e^{iKz}$ with $K>0$, $M(x,y,z)=(-x,y,z)$, $B=MA$. Use the exact hypotheses of problem.md, the actual total $U_A$ throughout $G_A$, and one fixed scalar $|\eta|=1$. Write $E$ for the unbounded component of $G_A\cap G_B$. Reflection preserves this component, since it permutes the components, preserves boundedness and fixes the unique unbounded end. It preserves the incidence, the whole physical boundary condition, the operator and the outgoing condition. Exterior uniqueness gives $U_B(X)=U_A(MX)$ on $G_B$ and $F_B(\omega)=F_A(M\omega)$ in FF4.

On $E$ put $W=U_A-U_B$. It is homogeneous and outgoing. On every nonempty relatively open mirror patch in $E$, $W=0$ and $\partial_x W=2\partial_xU_A$. If
$$
 L_A=\Re(\eta\,\partial_xU_A)=0
$$
there, then $\Re(\eta W)$ has zero Cauchy data there. Tangential differentiation and $\partial_x^2=-K^2-\partial_y^2-\partial_z^2$ on solutions give zero full jet, hence vanishing on connected $E$ by interior analyticity. Thus $\eta W$ is purely imaginary on the whole exterior of a large ball. On every enclosing sphere its flux $\Im\int\overline W\partial_r W$ is zero. In the outgoing expansion this flux tends to $K\|F_A-F_B\|_2^2/(16\pi^2)$, by Sommerfeld and FF4. Consequently $F_A=F_B$ on the whole sphere by continuity. Conversely that equality implies $W=0$ near infinity by Rellich and throughout $E$ by continuation, so $L_A=0$ for every constant phase on every such patch. One can also see the last implication from the spherical harmonic coefficients in the exterior of a large ball: outgoing coefficients are multiples of $h_l^{(1)}(Kr)$ and their leading far-field factors are nonzero.

If $|A\triangle MA|>0$, one successful patch therefore yields a counterexample. No symmetry in $y$ is needed. Only with an extra suitable symmetry (in particular $JA=A$ for $J(x,y,z)=(x,-y,z)$) does $MA=MJA$ give a half turn. The same argument on a hidden disk stops at the real projection in its own connected component. There is no outgoing end there. The comparisons use neither the envelope solution nor a mixed half-space solution with Neumann data stipulated on the test plane. The latter would give a spurious success identically.

At a transverse exposed intersection, continuity from $E$ gives one common gradient. The whole-wall zero of each smooth total makes this gradient orthogonal to both tangent planes, hence zero. Both real components of the physical pressure there must vanish. Taking a phase to kill its real component alone does not rectify a nonzero pressure. At a nonempty open subdomain of either own fluid the two quadratures of the true total are real-linearly independent. A nonzero real combination otherwise vanishes throughout the own exterior by continuation. This is impossible on a ray to infinity parallel to the incident direction, since the corresponding sinusoid of amplitude greater than zero cannot be $O(r^{-1})$.

For physical $k,d$ put $s=K/k$, choose $P\in SO(3)$ with $Pe_z=d$, and use $sP A,sP B$. Composition with $P^\top X/s$ gives the actual fields, still with unit incident coefficient. Substitution in FF4 gives $s F(P^\top\omega)$. The projected derivative in direction $Pe_x$ acquires factor $s^{-1}$. All smoothness, connectivity, visibility, and inequalities of positive volume difference persist. 

## Boundary nonflatness
 边界非平坦性的局部证明

这里记录下面传播时用的事实，避免把解析性误用到光滑边界外。任一连通流体中的非零实 Helmholtz 解，在一张光滑零壁上光滑到界，就不能在该壁一点全部单侧导数为零。

把场乘 \(e^{k\tau}\) 加一个变量，得四维调和函数。取壁上的局部坐标和有符号法距坐标，保留额外坐标 \(\tau\)，并使微分在原点正交。变换后方程为 \(\operatorname{div}(A\nabla f)=0\)，系数为体积 Jacobian 乘逆度量，法向及切向混合块恒零。关于法距奇延拓 \(f\)，偶延拓各系数，得跨平面的弱解。由于零迹，延拓解 \(C^1\)、分侧光滑，通量相合。实对称矩阵场 \(A\) 一致正定、Lipschitz，\(A(0)=I\)。本节 \(A\) 只记矩阵。

在坐标球内记维数 \(\ell=4,\ \nu=X/|X|,\ \mu=\nu\cdot A\nu,\ Z=AX/\mu\)，则 \(Z=X+O(|X|^2),\ DZ=I+O(|X|)\) 几乎处处。令
\[
 D(r)=\int_{B_r}\nabla f\cdot A\nabla f,\qquad
 F(r)=\int_{\partial B_r}\mu f^2 .
\]
两者在小半径严格正。若能量为零则解局部常零，若面项为零亦由能量分部积分得到同一结论，均与原流体内解析性矛盾。分部积分有 \(D=\int_{\partial B_r} f\,\nu\cdot A\nabla f\)，且几乎处处
\[
 F'=\left(\frac{\ell-1}{r}+O(1)\right) F+2D,\qquad
 D'=\left(\frac{\ell-2}{r}+O(1)\right)D+
  2\int_{\partial B_r}\frac{(\nu\cdot A\nabla f)^2}{\mu}.
\]
第一式对切向场 \(\mu\nu-A\nu\) 与 \(\nabla(f^2)\) 的球面积分分部，该场是 \(O(r)\) 且切散度有界。第二式对
\(Z(\nabla f\cdot A\nabla f)-2(Z\cdot\nabla f)A\nabla f\)
取散度，内部得到 \((\ell-2)\nabla f\cdot A\nabla f+O(r)|\nabla f|^2\)，球面上 \(Z\cdot\nu=r\)。分两侧计算时界面项相消。于是 Cauchy 不等式给 \((rD/F)'\ge-CrD/F\)。局部绝对连续性使 \(rD/F\) 在趋零时有上界，积分 \(F'/F\) 得 \(F(r)\ge c r^M\)，\(M\) 有限。若原解在该点平坦，则提升、换坐标和奇延拓后函数值仍超任意幂衰减，矛盾。

## The wave formula used in normal continuation

For a Helmholtz solution $G$ at a real center $X$ and an orthonormal frame $e,e_1,e_2$, write $Q=\omega_1 e_1+\omega_2 e_2$. The analytic continuation to $X+iqe$ is given by
$$
  \operatorname{avg}_{S^2}e^{q\omega_3}\big[
   (1+q\omega_3)G(X+qQ)+q(Q+i e)\cdot\nabla G(X+qQ)\big] .\tag{LV5}
$$
Here all real disks through radius $|q|$ must stay in the fluid. Indeed in the two tangential variables with one extra variable $v$, use the three-dimensional spherical mean on the initial data $e^vG$, $ie^v\partial_eG$. Differentiating the product of $q$ and the first mean and adding $q$ times the second gives the displayed expression. Directly its Taylor expansion is the desired one: the spherical mean in three dimensions of analytic data $g$ has coefficients $\Delta^m g/(2m+1)!$ at $q^{2m}$ by averaging the homogeneous expansion, as is also seen by testing exponentials. The tangential Laplacian plus $\partial_v^2$ here acts as $-\partial_e^2$. This proves the Cauchy–Riemann equations near $q=0$ with respect to the normal center coordinate and $q$. Real analyticity extends these equations as far as the real disks stay in the fluid. Apply the same formula to any derivative. This justifies (LV5) locally without assuming analytic extension of the physical wall.

## 1. The exposed wall as a holomorphic function of the normal coordinate

We return to the exact physical comparison. Suppose, hypothetically, there is a true mirror match at the circular seam geometry, and at every point of the circle the quadratic transverse leading term of the full physical field is $P(\theta)au$, with $|P|\ge p_*>0$. The real component of $P$ need not have fixed sign.  Then the exposed graph $a=H(u,\theta)$, $u>0$, is the real restriction of
$$
      H(u,\theta)=u^2 Z(u,\theta),\qquad
        Z(\,\cdot\,,\theta)\ \text{bounded holomorphic on}\
                       \Re u>D|u|^2 .                           \tag{NC1}
$$
Here $D$ can be chosen uniformly on the circle. The domain is a disk internally tangent at zero to the imaginary axis. This is a **necessary** condition for full matching. It has exponent one, because the reflected exposed arm approaches the true wall in its normal direction. It is distinct from the critical exponent two at the positive diagonal of the common fluid. In deriving it the complex field is used after physical equality, not as a replacement for real observations before equality.

Indeed the reflected field $U_A\circ M$ solves Helmholtz on $u>H(a,\theta)$ near the circle. It vanishes on the positive arm of the actual graph by continuity from the unbounded common fluid, since this arm is in the open reflected fluid except at its end. The assumption about accessibility of the diagonal suffices: for each small $u>0$ increase $a$ from $H(u,\theta)$ to $u$ in the local band, always remaining in $u>H(a,\theta)$. Freeze $\theta$ and use the physical **linear** coordinates of that meridian based at its seam point. The reflected fluid has inward normal $e_u$. Its local defining graph over the full two-dimensional tangent plane is $O(|y|^2)$ where $y$ has the two tangential coordinates.

For any fixed large $C$ and $D$ sufficiently large, the reflected field $Y$ has a holomorphic continuation to
$$
       \Re u>D|u|^2,\qquad |a|<C |u|^2
$$
in these two variables, with uniformly bounded derivatives through any one fixed order selected in advance. We supply details since the full disk in (NC1) is important. First continue in the normal coordinate alone. Write $u=p+iq$. The two tangential variables are in a disk of radius $|q|$ about the seam meridian center when using the wave formula (LV5) in the $e_u$ direction. The distance to the true reflected wall of every such evaluation point is at least $c(p-C_0 q^2)$. On the indicated region this is comparable to $p$ for large enough $D$. The same construction permits real tangential center shifts of size a sufficiently small multiple of $p$ and the same clearance. The wave formula for any fixed derivative uses only bounded derivatives one order higher, since the true solution is smooth up to its own wall. As in (LV5) it is holomorphic in the normal coordinate. At points of clearance $c p$ each such derivative and the next one have extensions in the tangential coordinates to radius $c' p$ with uniform bounds. This follows by lifting the derivative times an exponential in one extra variable to a harmonic function and expanding the ball Poisson kernel on a fixed smaller complex ball after scaling. Thus integrate the wave formula also at complex tangential shifts of size $c''p$. The extension is holomorphic there, and the Cauchy–Riemann equations in $u$ persist by uniqueness from the real tangential shifts locally. Differentiating the continued field agrees with continuing the differentiated fields by the same uniqueness and the wave formula, first around real $u$ and then on the connected disk with its small fibers. This proves the assertion since $C|u|^2\le Cp/D$.

On a parabolic path $(s u,s^2 u^2 z)$, $0<s\le1$ and $|z|<C$, these derivatives tend to their genuine wall values at zero. Indeed the evaluation points converge, the imaginary tangential shift is a bounded fraction of the clearance and the shift error tends to zero by the next derivative bound. In the wave formula all terms with the explicit imaginary factor tend to zero. Integrate Taylor's formula on that path through degree three with the next derivative bounds. Uniformly for $|z|\le C/2$,
$$
           u^{-3} Y(u,u^2 z;\theta)=P(\theta)z+B(\theta)+O(|u|),
                                                                    \tag{NC2}
$$
where $B$ is the pure normal cubic coefficient. Choose $C/2>2+\sup|B/P|$ and large enough to include the bounded real wall quotient uniformly. Increase $D$ further. Rouché's theorem on that circle in $z$ gives a unique simple root. It depends holomorphically on $u$ and continuously on real $\theta$, by the implicit function theorem or the contour integral. For small real $u>0$ the actual wall is that root. This proves (NC1).

# Closing the parabolic case

Here (PC1) simply refers to the smooth orthogonal circular graph in the statement. At the least transverse degree $j$ on an open arc lower terms vanish as functions of the angle. Thus in the equation
$$
 \partial_x^2+\partial_t^2+(b+t)^{-1}\partial_t+
      (b+t)^{-2}\partial_\theta^2+1,\qquad t=\rho-b,
$$
only the first two terms contribute at degree $j-2$. In $(u,a)$ these give the ordinary planar Laplacian. The zero trace on $a=H=O(u^2)$ makes the leading harmonic polynomial vanish on $a=0$. This proves its indicated form, including at $j=1$ by linearity.

## 1. Extension at an unknown leading order

Keep the visible orthogonal full circular seam with smooth graph of (PC1). Assume a hypothetical physical mirror match. Write $H_\theta(u)=H(u,\theta)$. In **every** nonempty open arc $I$ of the seam there is a smaller nonempty open arc $I'$ on which all $H_\theta/u^2$ extend as in (NC1), with common bounds and a common disk. There is no prescribed pressure or order hypothesis here.

To see this take a single real component of the total, say the real part. It is nonzero by the incident wave. Among transverse coefficients as functions on $I$ take the least degree $j$ with a coefficient not identically zero. If there were none, all angular derivatives would also vanish at every interior point, contrary to boundary nonflatness. The leading term in the unweighted field is $p(\theta)\Im (u+ia)^j$, by the same leading equation used above. This is also the leading term of the reflected real component $Y$, by the match. Restrict to an arc with compact closure in $I$ where $|p|\ge c>0$. Apply the normal continuation proof above, now using derivative bounds through $j+3$, available from smoothness on a uniform tube. Its Taylor calculation with $a=u^2 z$ gives
$$
       u^{-j-1}Y(u,u^2 z;\theta)
                 = j p(\theta) z+B_j(\theta)+O(|u|).
$$
Indeed all orders below $j$ vanish and the pure normal term of degree $j$ is zero. All terms of degree $j$ with two or more tangential factors cost at least two further powers. To use Taylor's formula one can integrate the derivative of each partial derivative on the parabolic path, or Taylor expand in its real parameter from zero with derivatives through $j+2$. For the latter the derivative of the first coordinate is $u$ and the two possible nonzero derivatives of the second coordinate have size $O(|u|^2)$, giving a remainder of order $j+2$. Rouché as in (NC2) gives the assertion.

# The remaining flat defect has one absolute exponential rate in logarithmic mean

The continuation in (NC1) yields a sharper quantitative test for the same positive graph problem. For a bounded holomorphic function $Z$ on $\Re u>D|u|^2$, not identically zero, there is a finite constant $\beta\ge0$ with
$$
       \lim_{r\downarrow0}\int_r^{2r}
             \left|\log|Z(u)|+\frac{\beta}{u}\right|\,du=0 .       \tag{ND1}
$$
The same holds with $u^\ell Z(u)$ for any fixed integer $\ell$, since the integral of $|\log u|$ tends to zero. In particular **the entire dyadic logarithmic loss** has a limit $\beta\log 2$ on the positive real axis. This is stronger than boundedness or an estimate along selected radii. Isolated zeros, of any allowed multiplicity, use the ordinary integrable logarithm.

Here is a proof. Compose with $u=1/(D+w)$ on the right half-plane, increasing $D$ to be positive, and normalize the resulting nonzero $f$ to have norm at most one. Let $z=a+ib'$ run over its zeros with multiplicity. By the disk Jensen formula after a Cayley map,
$\sum a/(1+|z|^2)<\infty$.
Remove their Blaschke product. In detail, in disk coordinates the factors for nonzero zeros $\zeta$ are
$(|\zeta|/\zeta)(\zeta-\xi)/(1-\bar\zeta\xi)$,
differing from one by at most $C_K(1-|\zeta|)$ on compact sets $K$ in the disk. Use $\xi$ for a zero at the origin. The product thus converges locally with exactly the specified zeros. Each finite quotient has norm at most one by the maximum principle on increasing disks, so the limiting analytic quotient has norm at most one and is zero-free. Consequently on the positive real axis
$$
       -\log|f(s)|=h(s)+
             \sum_z \log\left|\frac{s+\bar z}{s-z}\right|
$$
for a nonnegative harmonic $h$ on the right half-plane, including the zero case for $h$. For $s\to+\infty$, $h(s)/s\to\beta\ge0$. Indeed in disk coordinates $\xi=(s-1)/(s+1)$ a nonnegative harmonic function is a Poisson integral of a finite positive measure. This follows by taking a weakly converging subsequence of the measures given by its values on concentric circles times normalized arc measure, with total mass fixed by the center value. Divide the Poisson kernel by $s$ to get
$(1-\xi)^2/|\zeta-\xi|^2$ on the unit circle. For positive $\xi$ this is bounded by one and tends to the indicator of $\zeta=1$, proving the limit.

For $R\ge1$ the integral of one logarithmic factor over $[R,4R]$ divided by $R^2$ is at most $C a/(1+|z|^2)$ and tends to zero for each fixed zero. Indeed the factor is
$\tfrac12\log(1+4sa/|s-z|^2)$.
If $|z|>8R$ use separation and $\log(1+x)\le x$. For $|z|\le8R$ and $a\le R/2$ use $|s-z|\ge R/2$. In the remaining case use the integral bound $CR$ by rescaling, since the positive logarithmic singularity at $a/R$ is uniformly integrable and the numerator is at most $12R$ in the original ratio. Here $a/(1+|z|^2)\gtrsim1/R$. Summing and using dominated convergence proves a vanishing normalized integral for the entire sum. Now $s=1/u-D$ for $r\le u\le2r$ belongs to $[R,4R]$ with $R=1/(4r)$ for small $r$, and $|du/ds|\le R^{-2}$. The harmonic limit, the vanishing integral and the harmless normalizing constants prove (ND1).

This applies to a difference of the indicated graphs by first using a common smaller disk. For an analytic comparison graph with vanishing constant and linear term its quotient by $u^2$ is bounded there as well. Write $H_{\rm par}$ for the graph through zero of $\rho^2=b^2+2bx$ in these coordinates, called (PA1) below. It exists by the implicit function theorem and has vanishing constant and linear term. In the radial graph, squaring $R=b+Rv=b+x$ and subtracting $x^2$ gives exactly this equation near the seam when $R=b/(1-v)$.

## A nonrotational, analytic-sided stress example

Here is a direct physical exclusion without assuming angular agreement on any subarc, a path of full circles, or a second contact condition in the proof. Write $\xi\in S^2,\ v=\xi_x$. For $h>0$ put
$$
 f(h)=\exp[-(2+\tfrac12\sin\log(1/h))/h].
$$
Set $f(0)=0$ and use the radial body of radius
$$
      R(\xi)=\frac{b}{1-v+c f(|v|)(1+\xi_z/2)},\qquad c=1/2,
              \qquad b=4 .                                        \tag{ND2}
$$
It is positive finite, smooth (the exponential is flat) and analytic on each open side including the poles. The radial order at $v>0$ is strict since only $-v$ changes under reflection. All legality and exterior connectivity conditions hold by radial parametrization, and the two radial graphs meet only on the visible orthogonal seam. The positive polar difference $b(e^2/c-1/(2+c e^{-2}))$ exceeds $\pi$. Neither side has a rotation patch about $x$. In fact rotation about another line on an open patch would also make its affine infinitesimal generator tangent everywhere on that connected analytic side. At the seam this tangency would hold to all orders for the common paraboloid, since the radial comparison $R_0=b/(1-v)$ is exactly (PA1) near the seam. By analyticity it would be tangent to the entire paraboloid. The only such rotational generators turn about $x$: insert a translation plus a skew matrix times position in the derivative of $\rho^2-2bx-b^2$ and substitute $x=(\rho^2-b^2)/(2b)$. The cubics kill rotations mixing $x$ and transverse variables, then the linear and constant terms kill translations. This contradicts the genuine angular variation on either side.

If a match held, §1 of **Closing the parabolic case** would give the half-plane extension on an open arc. At any one of its angles compare the actual graph with $H_{\rm par}$. The implicit conversion from $(v,R)$ to $(u,a)$ has, near $(0,b)$ at fixed angle, $u_v=b/\sqrt2,\ a_v=-b/\sqrt2,\ u_R=a_R=1/\sqrt2$ at the base point. Along $R_0$ the total derivative of $u$ is $\sqrt2 b$. At a common parameter $v>0$ the actual radius differs from $R_0$ by a nonzero factor bounded above and below in modulus times $f(v)$. The same comparison holds for $a-H_{\rm par}(u)$ by the mean value theorem in $R$, since its derivative tends to $1/\sqrt2$. As $v=u/(\sqrt2 b)+O(u^2)$, this yields
$$
  -\log |H(u,\theta)-H_{\rm par}(u)|
   =\frac{\sqrt2 b}{u}
     \left(2+\frac12\sin\log\frac{\sqrt2 b}{u}\right)+O(1).
$$
This contradicts (ND1). Thus (ND2) has unequal reflected far fields. The same proof works for all positive $b,c$, varying the sine amplitude in $(0,2)$, or replacing $1+\xi_z/2$ by any positive smooth mirror-even weight (the rotational and analytic observations are then not asserted). The example has all the formal parabolic jets and need not have any exact parabolic points of coincidence close to the seam on either open side. This is a range comparison with jet, exact rotational patch and rapid flatness tests. It does not claim the chamber spectrum or the other physical diagnostics are passed.

## Range of the two-sided estimate

For one wall at a seam point, take its graph $h$ over its own tangent plane with height into its own fluid. Write (G1) here for the existence of $C,r>0$ such that simultaneously for $m\ge1$ and $|Y|<r$ one has
$$
       |h(Y)-T_{m-1}h(Y)|\le C^{m+1}m!\log^m(e+m)|Y|^m.
$$
This comparison concerns the bound itself and uses no implication from any historical theorem. The reference for the reflected material is the reflected analytic germ.

For (ND2), either wall is the sum-germ paraboloid up to an error $O(e^{-c_0/|v|})$ at every seam point in the radial chart. In the tangent graph centered at such a point $|v|\le C|Y|$ by smooth invertibility of projection, and projecting the two radial parametrizations to the same $Y$ changes the error only by a fixed factor. This follows by applying the Lipschitz inverse of the reference projection to the difference of the two projected points, then using the Lipschitz reference height. The analytic reference has geometric Taylor remainder bounds. For the flat error use
$$
    \sup_{s>0} e^{-c_1/s}s^{-m}=(m/(ec_1))^m\le c_1^{-m}m! .
$$
Thus the full disk estimate (G1) holds and the other graph has convergent formal series.

## Keeping the positive test and relaxing only the hidden side

For a strict comparison use (ND2) with exactly its $b,c$ and weight, but in the denominator replace $f(|v|)$ at negative $v$ by
$$
                         f_-(|v|)=e^{-1/\sqrt{|v|}} .
$$
Keep $f$ for $v>0$. The only change is on the hidden side of this material. All radial proofs still hold. Both pieces are flat, positive on the open sides and analytic there. For $v>0$ one has $f_-(v)\ge f(v)$, since $(2+\frac12\sin\log(1/v))/v\ge3/(2v)\ge1/\sqrt v$. Thus the strict radial order persists, with a polar separation at least as large as before. All connectedness and visibility claims are unchanged, and the no-rotation argument works on each analytic side separately. The common infinite jets are unchanged. The actual **positive** graph used to contradict (ND1) is unchanged. Its logarithm on each meridian still contains the nonconstant periodic term. The proof of the half-plane extension only uses smoothness of the opposite graph and the assumed match. The modified radial material therefore has unequal far fields by the same (ND1) proof.

Now (G1) fails at **every** seam point for **both** materials. Along the buried radial meridian, the projected transverse and tangent-plane distances are comparable to $|v|$. The deviation from the reference analytic graph at a common projected coordinate is bounded below by a positive multiple of $e^{-1/\sqrt{|v|}}$. In the $(u,a)$ chart this follows from the derivative $1/\sqrt2$ of $a-H_{\rm par}(u)$ with respect to the radius at zero. For a fixed meridian through the chosen point the $(u,a)$ direction pair is precisely the tangent transverse and normal pair. The reference sum is analytic, so (G1) would bound that same deviation by $C^{m+1}m!\log^m(e+m)|Y|^m$ for all $m$. Taking $m=\lfloor c_2/(|Y|\log(1/|Y|))\rfloor$ with small $c_2>0$ contradicts the lower bound. Reflection gives the other wall. And on the positive normal meridians the deviation lies between two fixed exponential rates, so the faster-than-every-$e^{-C/u}$ test against that germ does not apply. There is no claim of passing unrelated historical spectral or pressure tests. No inference about an equal-field example is drawn.


Use AGENTS.md to verify the above proof for the statement.