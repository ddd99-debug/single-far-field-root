# A horizontal displaced axis on one exposed patch

**Author result.** Consider the original three-dimensional sound-soft CB problem with a single fixed unit plane and its full complex FF4 column. In the half-turn search at $d=e_z$ we ask whether $A\ne RA$ can give $F_A=F_{RA}$. This manuscript extends [the exposed-patch obstruction](one-patch.md) to a remaining family of skew axes under a right-angle hypothesis. It does not decide general half-turn matching.

## 1. The result and the mechanism

Use the one-circle radial template of [the geometric construction](core.md), at any frequency $k>0$. Thus $A$ is a smooth positive radial graph about zero, $R(x,y,z)=(-x,-y,z)$, $B=RA$, and there is one smooth transverse intersection curve $\Gamma$ with the order of the two radial functions reversed across it. Assume the crossing angle is $\pi/2$ everywhere. Let $S_A=\partial A\cap G_B$ and $S_B=\partial B\cap G_A$ be the two connected exposed faces. If the infinitesimal rotation about **any horizontal line** is tangent on a nonempty relatively open patch of $S_A$, the far fields differ.

The case of a horizontal line meeting the incident axis is covered in [the common-axis argument](one-patch.md), §2. After a rotation of the horizontal coordinates the new case is
\[
         l_A=(x,a,b),\qquad l_B=(x,-a,b),\qquad a>0 .
\]
Here $b$ can be arbitrary, and each face need have just a local patch at the outset. In particular $A$ need not be invariant under a reflection or any rotation. We do not require the seam to be round, analytic, or untwisted.

Assume equality for a contradiction. Put $O=A\cup B$ and $E=\mathbb R^3\setminus\bar O$. It is the connected common exterior, and $U=U_A=U_B$ there by Rellich and unique continuation. It is $R$-even by covariance. It is smooth up to the seam from the common side, as follows from either genuine smooth own field. We use the following consequences of [the patch proof](one-patch.md), §§1–2, with exactly their original inputs.

* Both open faces are analytic. Indeed each is a smooth zero graph of a nontrivial analytic Helmholtz solution in the other own fluid. The first harmonic term gives analytic radial roots on an open cone of directions, and exponential bounds on the Taylor sections extend by polynomial interpolation. Factoring the resulting analytic graph out of the solution precludes any smooth flat discrepancy at a singular point. Tangency on a patch therefore propagates on the entire connected face and, by smoothness, its jets persist at the edge from that side.
* Neither face has a spherical patch or a patch of zero Gaussian curvature. In the latter case the same would hold on both faces by analytic continuation and rotation by $R$. At a seam there is no common supporting plane by transversality, so the two Gauss images would have to cover all directions, impossible for two images of measure zero. For a sphere the mate has the rotated center. Coincident centers cannot give a transverse seam. Different centers force the outer envelope to rotate about their joining line, horizontal through the incident axis. The argument in §2 there checks the factorial estimate of R193 on the outgoing field using this **Lipschitz** envelope and applies the sufficient direction to the original **smooth** realizer, excluding the match.

Set $Z=z-b$ and $M(x,y,z)=(x,y,2b-z)$. We will derive the reflection $M$ only on an exterior collar of the seam. The incident plane will guarantee two nontrivial germs on this collar, of opposite $M$ parities. Their required orders at fixed points of $M$ and of $R$ are incompatible. First we give the field argument independently of the geometric derivation of the reflection.

## 2. A parity obstruction at two fixed points of different symmetries

In this section suppose that $M$ preserves the seam and both exposed faces as germs along it. Let $P\in\Gamma$ be fixed by $R$ and $Q\in\Gamma$ by $M$. At $P$ the two outward normals are exchanged by $R$. At $Q$ they are both horizontal, fixed by $M$. Suppose there is an open part of the common fluid near $Q$ which connects in $E\cap ME$ to the end. Orient arclength $s$ with the ordered normal frame
\[
 e_1=N_B,\qquad e_2=N_A,\qquad T=e_1\times e_2,\qquad
 \omega=e_1'\cdot e_2 ,
\]
where the normals are outward. Suppose $\omega$ has only finite-order zeros. Under these conditions a match is impossible.

Indeed the fields
\[
                           U_\pm=U\pm U\circ M                       \tag{SK1}
\]
are defined on a connected common-side collar, using the actual field in both arguments. Each is nontrivial there, by continuation to the end and the leading terms $e^{ikz}\pm e^{ik(2b-z)}$, which are not decaying. This is a test from the *same* incident experiment. No scattering data for a reflected plane are assumed. Both are $R$-even because the maps commute. They have opposite $M$ parities and vanish on the two faces near the seam.

We need finite vanishing order also for these combinations on the wedge. Here is a local justification. For any nontrivial real or complex such solution $w$ lift to the harmonic function $e^{kt}w$ in one more coordinate. In a small neighborhood the lifted common side is the intersection of two smooth sides. Choose coordinates centered at the edge point, and a fixed unit inward bisector $e$. On the two faces with outward normal $\nu$ one has $e\cdot\nu\le-c<0$ and $X\cdot\nu=O(|X|^2)$. For $y=Ar^2 e$, $A$ fixed sufficiently large, $(X-y)\cdot\nu\ge0$ on both faces in $|X|\le r$. The shifted-center proof of the order lemma in the appendix of R1989 now applies to this wedge. For clarity, for the lifted $v$ in dimension $n=4$ put
\[
 H_y(u)=\int_{B_u(y)\cap E_{\rm lift}} |v|^2 (u^2-|X-y|^2).
\]
At fixed center, $\log(H_y(u)/u^{n+2})$ is convex in $\log u$ in the signed range. The integration by parts is unchanged for two smooth faces: the weight on the sphere and the trace on the faces vanish where required, and excising a radius-$\epsilon$ tube of the edge gives an error tending to zero by bounded first derivatives. In the notation $Y=X-y$, $w_u=u^2-|Y|^2$, $I=\int |\nabla v|^2 w_u^2$, $J_0=\int|Y\cdot\nabla v|^2w_u$, the derivative identities are
\[
 H_y'=(n+2)H_y/u+I/(2u),\qquad
 \left(\frac{I}{2H_y}\right)'=
 \frac{\int_{\rm faces} (Y\cdot\nu)|\partial_\nu v|^2 w_u^2}{2uH_y}
 +\frac{4J_0}{uH_y}-\frac{I^2}{4uH_y^2}\ge0 .
\]
They follow by the divergence theorem with the multiplier $Y\cdot\nabla\bar v$ and the identity $I=4\Re\int\bar v(Y\cdot\nabla v)w_u$. Apply log convexity at $r/4-Ar^2,r/2+Ar^2,r-Ar^2$ and compare each weight with the origin-centered one by the triangle inequality. The resulting log ratio at $r/2,r/4$ for $H_0$ is bounded by $1+O(r)$ times that at $r,r/2$. Iterating over dyadic radii gives a power lower bound and rules out a flat Taylor series.

### 2.1. The first resonance at an arbitrary finite-order twist zero

In the normal plane use the angular expansions of the two own walls along the tangent rays $e_1,e_2$,
\[
 \theta_j(r)=j\pi/2+b_j r+c_j r^2+O(r^3),\qquad j=0,1,\qquad J=c_0+c_1 .
\]
Here $J$ depends on the wall jets and the frame. The orientation may be chosen locally also with one or both of the two normals negated. Such changes only change the signs consistently in the transport below. The real or complex fields have common smooth jets from the wedge, and their zero on the two exposed half surfaces suffices for the two formal equations.

Recall the actual calculation of R147. For the first nontrivial transverse Taylor section on an arc of a solution, write $r^m A_m(s)\sin(m\theta)$ in the frame above. The degree $m$ is even and at least two. Then
\[
              2\omega A_m'+(\omega'+2(m+1)J)A_m=0 .                 \tag{SK2}
\]
To see why this holds also here, the normal gauge $\sqrt{1-\gamma''(s)\cdot(re_\theta)}$ for the seam $\gamma$ removes the transverse first derivatives. To degree $m$ the remaining longitudinal operator acting on the first term is $(\partial_s-\omega\partial_\theta)^2$ plus a scalar potential. At degree $m+1$ the harmonic angular correction is
$-m A_m(b_0\cos((m+1)\theta)+b_1\sin((m+1)\theta))$. Projecting the degree-$m$ PDE onto $\sin((m+2)\theta)$ over the right angle gives from the two shifted endpoints $-m(m+2)A_mJ$ and from the longitudinal terms $-m(2\omega A_m'+\omega' A_m)(m+2)/(2(m+1))$. This gives (SK2). These are finite Taylor operations even if the rays have been reversed.

At a zero of $\omega$ of order $h\ge1$, take the first transverse section whose coefficient as a germ in $s$ has a nonzero Taylor series at that point. It exists by the order argument, and all earlier sections are flat at that point. The same computation applies modulo flat terms, since it uses only finitely many differentiations and multiplications. For its coefficient of vanishing order $\ell$, (SK2) first implies that $J$ vanishes to order at least $h-1$, and then
\[
       \frac{2\ell+h}{m+1}
              =-2\lim_{s\to s_0}(s-s_0)J(s)/\omega(s).              \tag{SK3}
\]
In particular $J/\omega$ has at most a simple pole with smooth remainder. This conclusion about the geometry holds before following any particular leading section past a zero.

Now choose the first transverse section nonzero somewhere on the entire connected seam, for each solution separately. Its coefficient solves (SK2) exactly. On a nonzero-twist interval it is either zero or a nonzero constant times
\[
                   |\omega|^{-1/2}
                \exp\!\left(-(m+1)\int^s J/\omega\right).            \tag{SK4}
\]
At each finite-order zero the log derivative has at most a simple pole with smooth remainder, by the preceding paragraph. A nonzero branch smooth at the endpoint thus has an integer vanishing order and a nonzero derivative of that order. It continues as a nonzero branch on the next interval. The zeros are finite by compactness. Hence for each field a single degree $m$ works around the seam and (SK3) holds for its coefficient at each zero. At a regular point the coefficient has order zero.

### 2.2. Comparing the two parities

At $P$, $R$ reverses local arclength and exchanges the two frame vectors. Thus $\omega$ is even across $P$, with zero order $h_P$ even if it vanishes. Include $h_P=0$ at a regular point. By (SK3) the two vanishing orders $\ell_{+,P},\ell_{-,P}$ have the same parity: for even $h_P$ cross-multiply after dividing the numerators by two and use that both $m+1$ are odd. This also holds at a regular point. Under interchange of the normal coordinates the harmonic factor $\Im(\xi+i\eta)^m$ is multiplied by $-(-1)^{m/2}$. Both fields are $R$-even, so
\[
             (-1)^{\ell_{\pm,P}}=-(-1)^{m_\pm/2}.
\]
In particular $m_+\equiv m_-\pmod4$. At $Q$ the reflection reverses arclength and fixes the two frame vectors in the normal plane. Hence $\omega$ is odd there. Equation (SK3) now gives $\ell_{+,Q}\equiv\ell_{-,Q}\pmod2$, by cross-multiplying modulo four using $m_++1\equiv m_-+1\pmod4$. But the parity of $A_m$ there must equal the $M$ parity of the field itself, giving opposite signs. This proves the obstruction.

## 3. Horizontal axes force a reflected collar

We now derive the geometric inputs to §2. The angular vector fields are
\[
             X_A=(0,-Z,y-a),\qquad X_B=(0,-Z,y+a).
\]
They are tangent to their respective exposed faces. Use $r_A^2=(y-a)^2+Z^2$ and $r_B^2=(y+a)^2+Z^2$ for the squared transverse distances.

### 3.1. The fixed planes and access to infinity

A supporting maximum in the $y$ direction is a smooth face point by transversality. The normal there is $e_y$, so tangency forces $Z=0$. There is interior material in this plane near that point. At every point of a face closure on $Z=0$ the corresponding normal is horizontal. Indeed $X$ is then vertical if nonzero. If it is zero, differentiate $X\cdot N=0$ on the exposed face and take limits: $(e_x\times V)\cdot N=0$ for every tangent $V$, so $N$ is parallel to $e_x$.

The outward radial dot product is strictly positive for either original radial graph. At $Z=0$ this means the horizontal radial vector $(x,y,0)$ has strictly positive dot product with every active normal. Thus $(0,0,b)$ is not a boundary point, and every boundary crossing along a horizontal ray from that point goes outward, including a seam crossing where it goes outward for both materials. Since the section has nonempty interior, its center is interior, and every ray leaves once. In particular every point of the plane outside $\bar O$ escapes to infinity along its ray in $E\cap ME$.

The two poles on the incident axis are on $\Gamma$ since $R$ fixes them. They are on opposite sides of $Z=0$ by the section result. Therefore $\Gamma$ meets the plane at some $Q$. Both normals there are horizontal and independent, so the seam crosses it transversely with vertical tangent. Such points are finite by compactness. The escaping ray just beyond $Q$ gives the access condition of §2.

### 3.2. Analyticity away from $Z=0$

At any point of $\Gamma$ with $Z\ne0$, the angular vectors are linearly independent in the $y,z$ plane. Thus at least one is transverse to the seam, and its exposed face has an analytic continuation as a surface up to and through the seam. To see this, flow back by a fixed small angular time from the exposed interior. Rotational tangency inside the face and transversality at the edge sweep an open patch through the point. This continues the analytic exposed sheet, with the original one-sided jets. There is no claim yet about the hidden side of the genuine wall.

If both vectors are transverse the seam is analytic by intersection. Otherwise suppose $X_A$ tangent to the seam. Then the tangent plane of $B$ contains both vectors, so $N_B=\pm e_x$ and $N_A\cdot e_x=0$ by orthogonality. Write the analytic $B$ patch as
\[
                   x=G(t),\qquad t=r_B^2 .
\]
The parameter $t$ is regular along the seam since its derivative along $X_A$ is $-4a Z$. Write the other full smooth graph locally as $r_A^2=f(x,\varphi)$ with $\varphi$ angle about $l_A$. On $S_A$ and to all orders from it, $f_\varphi=0$. If $F(t)$ denotes the value of $r_A^2$ on the seam, the normals are parallel to $(-f_x,2(y-a),2Z)$ and $(1,-2G'(t)(y+a),-2G'(t)Z)$. Hence
\[
 f_x=-2G'(t)(F+t-4a^2),\qquad F'=-2G'(t)^2(F+t-4a^2).               \tag{SK5}
\]
The analytic linear equation makes $F$ analytic. Thus $y=(t-F)/(4a)$ and the nonzero signed $Z$ are analytic. $G$ cannot be constant, since there would then be a plane patch.

Here are details ensuring analytic extension also of the exposed $A$ sheet in this exceptional chart. Write $x_0=G(t_0)$ and let $j$ be the finite order of $G(t)-x_0$. By an analytic change of $t$ this difference is $\pm u^j$. The angular derivatives of $f$ vanish to all orders at the seam from $S_A$. The formal series of $F$ in $u$ therefore contains only powers of $u^j$. Since it converges, $F$ is an analytic germ of $x$ on the seam. The angle $\varphi$ is a regular coordinate along the seam because $X_A$ is tangent there. In the $(x,\varphi)$ chart every exposed interval at fixed $x$ is constant in $\varphi$. On the sampled side of $x_0$, each such interval adjacent to the seam has the analytic seam value by continuity. If the seam has an extremum and the exposed side also reaches unsampled values of $x$, a fixed nearby $\varphi$ in that side gives an analytic profile across $x_0$ agreeing with the sampled one. More explicitly one may shrink the chart until the seam is monotone in $\varphi$ on each side of its only critical point. Each fixed-$x$ exposed interval component on the sampled range then has a seam endpoint. On the unsampled range a nonempty slice is the full small angle interval. This proves the claimed analytic extension. The case with labels reversed is identical.

In particular $\omega$ is analytic on each open seam interval off the plane. It cannot vanish identically on any open interval there. First, if $x$ were constant on a subarc then one of the transverse angular vectors and the seam tangent would span a whole tangent plane $x={\rm const}$ there. The angular sweep of that subarc produces an open plane patch, excluded in §1. Thus restrict to $x'\ne0$. There the exposed profiles are both of the form
\[
                    r_A^2=f(x),\qquad r_B^2=g(x),\qquad
             f'g'+2(f+g-4a^2)=0,                                  \tag{SK6}
\]
where the last condition is orthogonality and here the primes are $x$ derivatives. The rotational tangents have no $x$ component, so both generating meridians can indeed be graphed in $x$. Choose a subinterval where neither $f'$ nor $g'$ vanishes, since otherwise analyticity gives a cylindrical patch. The directional second form of $A$, with its defining-function normal, is
\[
 {\rm II}_A(V,W)=\frac{2V\cdot W-(f''+2)V_x W_x}{\sqrt{(f')^2+4f}}
 \quad (V,W\text{ tangent}).
\]
Since $T_x\ne0$ and $(N_B)_x\ne0$, zero twist would give $f''+2=0$, a sphere patch. Thus every zero of twist off $Z=0$ has finite order.

### 3.3. Points of the seam on the plane, away from the two axes

Write the seam near such a point as $x=\gamma(Z),\,y=\eta(Z)$ with $\gamma'(0)=\eta'(0)=0$. First suppose neither normal is parallel to $e_x$. Then each face can be expressed in coordinates $(x,Z)$ using the profile $r_A^2=f(x,Z)$ or $r_B^2=g(x,Z)$. Indeed $y\ne\pm a$ at the point and each normal has nonzero $y$ component. Tangency gives $f_Z=g_Z=0$ on their respective exposed sides and to all orders at the seam. Differentiating the seam equations twice shows that
\[
       2(y-a)\eta''(0)+2=f_x\gamma''(0),\qquad
       2(y+a)\eta''(0)+2=g_x\gamma''(0).
\]
If $\gamma''(0)=0$ these are inconsistent since $a>0$. Thus the seam has a strict quadratic extremum in $x$.

We give the one-sided profile detail that will also be used at higher-order extrema. In the chart $(x,Z)$ the exposed face lies on one side of $x=\gamma(Z)$ and has zero $Z$ derivative at fixed $x$ for the profile. When $\gamma$ has a strict extremum with two strictly monotone branches, the slices near it are either intervals or a pair of intervals. In the interval case the profile is a single function of $x$, smooth up to the endpoint by restriction to $Z=0$ on the exposed side. In the split case take two fixed small $Z$ values, one on each branch side. Each gives an analytic profile for $x$ in a neighborhood of the extremal value. They agree on the unsplit range, hence agree across the extremal value. Shrinking the chart gives a single profile in this case too. All maps here are for the exposed sides only. Thus one can use $f(x),g(x)$ smooth at least one-sided, and extend smoothly in $x$ at the endpoint for the implicit function argument. Both seam equations now involve $Z^2$ only. The determinant in $x,y$ is nonzero by the horizontal independent normals. The unique seam graph is even in $Z$. The exposed sides, their profiles and the local common exterior are therefore invariant under $M$ as germs.

If one normal, say $N_B$, is parallel to $e_x$, write the $B$ profile as $x=G(t,\varphi_B)$ with $t=r_B^2>0$ and angle about $l_B$. Write $r_A^2=f(x,Z)$, possible since $N_A=\pm e_y$. Along the seam the angular derivatives of $G$ and the $Z$ derivatives of $f$ at fixed $x$ vanish with their jets. Let $W=f_x$ there. The same dot product as in (SK5) gives
\[
      W=-2G_t(F+t-4a^2),\qquad
      \frac{dW}{dZ}=f_{xx}\frac{d\gamma}{dZ},\qquad
      \frac{d\gamma}{dZ}=G_t\frac{dt}{dZ}.
\]
The parenthesis is $2(y^2-a^2)$ at the base point, nonzero by the case assumption. Thus $|dW/dZ|\le C|W|$. Since $W(0)=0$, this gives $W=0$ and constant $x$ on a seam arc, excluded in §3.2.

### 3.4. A point on an axis

Consider $Q$ on $l_B$, so $y=-a$, $Z=0$, $N_B=\pm e_x$, $N_A=\pm e_y$. The case on $l_A$ follows by exchange. Write the $B$ graph as $x=G(t)$ on its exposed part with $t=(y+a)^2+Z^2$. To justify that notation use the full smooth graph in $(y+a,Z)$. The seam projected there is $y+a=O(Z^2)$ with a smooth right-hand side. Each small centered circle cuts it twice, and its exposed part is one arc. The graph is constant on that arc by tangency, and can be evaluated at the fixed exposed direction on $Z=0$. Its Taylor series in the two variables at the origin is rotationally invariant since the infinitesimal rotation kills it on the exposed side to every order. Therefore the fixed ray restriction is smooth in $t$ up to $0$ from the right. For example expand to arbitrary even order on the ray and differentiate the remainder with $\partial_t=(2\sqrt t)^{-1}\partial_{\sqrt t}$ as many times as needed. This gives the required one-sided smooth profile.

As before let $r_A^2=f(x,Z)$ and use its $Z$ independence from the exposed side to all orders. Along either half of the seam $t$ is a parameter for $t>0$ since $t=Z^2+O(Z^4)$ with differentiated expansions. Write $F=r_A^2$ and $W=f_x$ there. Then
\[
       F'=W G',\qquad W'=f_{xx} G',\qquad
       W=-2G'(F+t-4a^2),\qquad F(0)=4a^2,\quad W(0)=0              \tag{SK7}
\]
with derivatives in $t$. In particular $W=O(t)$ and $F=4a^2+O(t^2)$. Hence $|W'|\le C|W|/t$. If it is identically zero, then $G$ is constant on a positive interval, giving a plane patch. Otherwise it has no zero for positive small $t$ and $|W(t)|\ge c t^C$ by integration. Equation (SK7) rules out a flat $G'$.

Let $r\ge1$ be the finite order of $G(t)-G(0)$. Then $\gamma(Z)=G(t(Z))$ has a strict extremum of order $2r$ and the two monotone branches required by §3.3. The profile argument there gives a single $f(x)$ on the exposed portion, smooth at least one-sided. The two equations $r_A^2=f(x)$ and $x=G(r_B^2)$ are even in $Z$ and have independent horizontal normals, giving the same local reflection conclusion. In addition (SK7) gives
\[
                            f''(x_0)=-2r,\qquad x_0=G(0).
\]
Indeed $W/(G-G(0))\to-2r$ by the last equation, and the ratio tends to $f_{xx}(Q)$ by the second equation and monotonicity of $G$. If $r>1$, the second-form formula in §3.2 gives a nonzero smooth factor times $d\gamma/ds$ for the twist at this point. In fact $f''+2\ne0$ and $(N_B)_x=\pm1$. The zero of twist therefore has finite order $2r-1$. If $r=1$ invert $G$ to write $r_B^2=g(x)$, smooth on the sampled side with $g'(x_0)\ne0$. We treat its twist in §4.

### 3.5. Propagation of the reflection

The local reflection near each point on $Z=0$ continues around $\Gamma$. To be explicit, the set of seam points where $M$ takes the seam and the labeled exposed germs to themselves at the image point is relatively open. At a limit point off $Z=0$ the reflected point is on the seam by closedness. The analytic germ extensions of §3.2 on the two sides of the reflection agree there by identity on the approaching open patches, in common local graph charts. The same exposed sides are selected by continuity of the oriented normals and transversality. At a limit point on the plane the assertion was proved directly in §§3.3–3.4. Thus the set is closed, and connectedness of the seam proves the assertion. A common-side collar follows locally from the two labeled oriented graphs and then around the compact circle, taking the component next to the seam and shrinking it if necessary. We may intersect the collar with its $R$ and $M$ images, keeping the adjacent connected collar, since the maps commute and preserve the two-sided local geometry with $R$ interchanging labels. No global reflection of the hidden pieces was used.

## 4. Excluding flat twist at the remaining plane contacts

We give the geometric calculation including the sign that controls the pressure transport. The remaining cases are a quadratic $x$ extremum on $Z=0$ with both profiles as in (SK6), either away from the axes or at an axis as in §3.4 with $r=1$. Write $x_0$ for the extremal value. On either adjacent open arc use the variable $x$. The profiles are analytic there and smooth up to $x_0$. Use primes on profile functions for $d/dx$, and $\dot x=dx/ds$ for the unit-speed derivative. We have $\dot x^2=C_0|x-x_0|(1+O(|x-x_0|))$ for some $C_0>0$, with a smooth quotient. Indeed $\gamma,\eta$ are smooth and even by the local reflection and $\gamma''(0)\ne0$, so they are smooth in $Z^2$ up to zero and $Z^2$ is smooth in $x$ on the sampled side.

In this computation choose the normals of the two defining functions $r_A^2-f(x),r_B^2-g(x)$, with the corresponding frame. Put
\[
\begin{gathered}
 u=f',\quad v=g',\quad L_A=\sqrt{u^2+4f},\quad L_B=\sqrt{v^2+4g},\\
 P=-u/L_A,\qquad Q_1=-v/L_B,\qquad
 k_A=2/L_A,\quad d_A=(f''+2)/L_A,\qquad
 k_B=2/L_B,\quad d_B=(g''+2)/L_B .
\end{gathered}
\]
Thus $P,Q_1$ are the $x$ components of the two chosen normals and $P^2+Q_1^2=1-\dot x^2$. In the ordinary case both are nonzero at $x_0$: otherwise a normal would be parallel to $e_x$ or orthogonal to it, forcing the other normal into the previously excluded case. At the $B$-axis case $P=k_A(x_0)(x-x_0)+O((x-x_0)^2)$ since $f''(x_0)=-2$, and $Q_1(x_0)^2=1$. In both cases shrink the arc so $P Q_1\ne0$ on it and $Q_1(x_0)\ne0$.

Differentiating (SK6) gives $v(f''+2)+u(g''+2)=0$. Therefore
\[
 H=(f''+2)/u=-(g''+2)/v,\qquad
              d_A=-P H,\quad d_B=Q_1 H,\quad
              \omega=-P Q_1\dot x H .                              \tag{SK8}
\]
The second expression for $H$ extends smoothly to $x_0$. The twist formula follows from $\omega={\rm II}_B(T,N_A)$. It suffices to preclude a flat $H$ there.

At a nonzero-twist point the exact expression for the geometric coefficient of (SK2) is
\[
 \frac{J}{\omega}=
 \frac1{6\dot x}\left[
    (P^2+Q_1^2)\frac{H'}H-(P^2-Q_1^2)H
    -k_A\frac{3P^2-Q_1^2}{P}
    -k_B\frac{3Q_1^2-P^2}{Q_1}\right].                              \tag{SK9}
\]
Here is a derivation. With the conventions of §2, $6c_0$ is minus the directional derivative of the second form of $A$ in the transverse direction $N_B$, and $6c_1$ is the corresponding positive derivative on $B$ in direction $N_A$. Indeed each normal-plane slice is geodesic to second order at contact, its signed curvature being the negative second form for the normal $N_A$ on the first ray and the positive second form for $-N_B$ as angular direction on the second. The derivative of the normal component of the planar normal has no first-order factor there. Equivalently differentiate the normal curvature along the geodesic with that initial tangent. For $A$ this derivative is
\[
       3 k_A P d_A Q_1-Q_1^3(f'''/L_A+3P d_A^2).
\]
This follows using $k_A'=k_A P d_A$, $d_A'=f'''/L_A+P d_A^2$ and the geodesic acceleration $-{\rm II}_A(N_B,N_B)N_A$. Interchange labels for $B$. In the difference the quadratic terms in $d_A,d_B$ cancel since $Q_1^2d_A^2=P^2d_B^2$. Finally
\[
 f'''/L_A=-k_A H-PH^2-PH',\qquad
 g'''/L_B= k_B H-Q_1 H^2+Q_1 H'.
\]
Substitution and division by $6\omega$ give (SK9).

### 4.1. The singular transport has the wrong sign for a flat zero

First, $H$ cannot have a zero on this small open arc. Such a zero is of finite order by §3.2 and (SK8). At a zero of order $j>0$ the residue of $J/\omega$ in arclength, computed by (SK9), would be
\[
                       \frac{j(P^2+Q_1^2)}{6\dot x^2}>0 .
\]
This is impossible by (SK3), which is local and uses only existence of a nontrivial solution of finite order there. For this step one can use $U$ itself, or either field in (SK1) since the reflected collar and access have already been proved. A zero on an open interval was excluded in §3.2.

Suppose $H$ is flat at $x_0$. Set $t=|x-x_0|$, $\mathcal L(t)=\log|H(x)|$ and take $0<t\le t_1$ small on the given side. By (SK9)
\[
 \frac{J}{\omega}\,ds
   = w(t)\mathcal L'(t)\,dt+
         \left(\frac{\chi}{6C_0t^2}+O(t^{-1})\right)dt,\qquad
 w(t)=\frac{1-\dot x^2}{6\dot x^2}.
                                                                    \tag{SK10}
\]
The number $\chi$ is zero off the axes and one in the $B$-axis case. In the latter case the $P$ denominator contributes $1/(x-x_0)+O(1)$ inside the bracket of (SK9). Conversion from $dx$ to $dt$ removes the side sign. The weight $w$ is positive and strictly decreasing on a sufficiently small interval, by the smooth positive quotient for $\dot x^2/t$.

There are $t_j\downarrow0$ with $\mathcal L(t_j)$ minimal on $[t_j,t_1]$, since $\mathcal L\to-\infty$. Integration by parts gives
\[
 \int_{t_1}^{t_j} w\mathcal L'\,dt
 \le w(t_1)(\mathcal L(t_j)-\mathcal L(t_1)).
\]
In fact the remaining term is $\int_{t_j}^{t_1} w'(\mathcal L-\mathcal L(t_j))\,dt\le0$. Flatness implies $\mathcal L(t_j)/|\log t_j|\to-\infty$. The $\chi$ term in (SK10) is nonpositive when integrated towards zero, and the other error is at most logarithmic. Hence the integral of $J/\omega$ tends to $-\infty$ along this sequence. On this nonzero-twist interval the leading transverse coefficient of any nontrivial phase is given by (SK4). It would be unbounded on approach to the smooth seam point, a contradiction.

This excludes the last possible infinite-order zeros. The twist has only finite-order zeros everywhere on $\Gamma$. The hypotheses of §2 have now all been verified, proving the horizontal-axis theorem.

## 5. A separate extension to the toroidal template, at every transverse angle

For the two connected exposed faces of [the toroidal template](core.md), a match is impossible if one exposed patch has local rotational symmetry about **any horizontal line**. No assumption of a right angle, round seam, analytic wall or dimension of a chamber eigenspace is needed in this assertion. The proof uses the positive seam in $y=0,x>0$ and the geometric and analytic consequences of §1, together with the constant-angle consequence of R27, §5, as derived in [the exposed-patch proof](one-patch.md), §1.

Use $e=(c,s,0)$ for the line direction with $c^2+s^2=1$ and use $(-s,c,0)$ for the horizontal perpendicular. The two axes have transverse offsets $a,-a$ and common height $b$. If $a=0$ they agree as lines and the common-axis argument already gives the contradiction. Assume $a\ne0$. On the planar seam write $Z=z-b$, parameterize by arclength, put a dot for its derivative and write
\[
 H=(\dot Z,0,-\dot x),\qquad Y=(0,1,0).
\]
The angular vectors for the two lines, with the same direction $e$, are
\[
         (sZ,-cZ,-s x-a),\qquad(sZ,-cZ,-s x+a).
\]
If $c=0$, both vectors are in the seam plane. At a point with $Z\ne0$ they are independent, so one is transverse to the seam. The sweep along that angular vector of a seam arc stays in the plane and covers an open exposed patch, impossible by §1.

Suppose $c\ne0$. Take a point of maximum or minimum $Z$ with $Z\ne0$. On a small open arc there $x$ is a parameter since $\dot x=\pm1$ at the chosen point. Write $W(x)=Z^2$ and
\[
                     D=W+(W'/2)^2,\qquad V=x+W'/2
\]
with primes denoting $x$ derivatives. The angular vectors have nonzero $y$ components, so both are transverse to the seam. In the normal frame $(H,Y)$ the two normals are proportional to
\[
                 (cZ,\ s\dot x\,V+a\dot x),\qquad
                 (cZ,\ s\dot x\,V-a\dot x).
\]
These expressions follow by taking the dot product with the displayed angular vectors. Their dot product divided by their signed determinant is constant by the constant-angle result. Divide both products by $\dot x^2$ and use $Z^2/\dot x^2=D$, with $Z/\dot x$ of fixed sign. This gives
\[
                        c^2D+s^2V^2-a^2=C\sqrt D                  \tag{SK11}
\]
for a real constant $C$. The profiles are smooth and $D>0$. Since $D'=W'V'$,
\[
                V'\left[\left(c^2-\frac C{2\sqrt D}\right)W'
                                             +2s^2 V\right]=0 .
\]
If $V'=0$ on any open interval then $W=-x^2+\alpha x+\beta$. The meridian squared distance to $l_A$ there is $(s x+a)^2+W=-c^2 x^2+(\alpha+2as)x+\beta+a^2$ and the axial coordinate is $c x$. The angular sweep therefore produces an open sphere patch on $S_A$, already excluded. The second factor must consequently vanish everywhere by continuity. At the chosen extremum $W'=0$ and $V=x>0$, impossible if $s\ne0$.

For $s=0$, (SK11) gives a fixed positive value of $D$ by continuity and the nonconstant quadratic equation in $\sqrt D$. Thus $W' V'=0$ throughout the arc. The same sphere exclusion forces $W'=0$ identically, producing a cylindrical patch. This is again impossible. This separate argument does not use the parity obstruction or any torsion assumption.

## 6. Countertests and scope

The horizontal axis in the radial assertion can indeed occur with strict star shape and exactly orthogonal, noncircular closed crossings. Pure geometry and constancy of the angle do not exclude it. For example take $a=1,b=0$ and on a fixed interval $[-4,4]$ set
\[
 E(x)=2+\tfrac14+\mu x^2,\qquad
 D(x)=\int_0^x\sqrt{1+4\mu(\mu+1)t^2}\,dt,\qquad f=E+D
\]
with $\mu>-1$ sufficiently near $-1$. The initial material has $(y-1)^2+z^2<f(x)$ between the two zeros of $f$. At $\mu=-1$ it is the sphere of center $(1/2,1,0)$ and squared radius $5/2$, containing zero strictly. Smooth perturbation keeps the two simple roots, positive profile between them, a complete smooth strictly convex boundary and positive radial dot product. This also follows from $f''<0$ on the interval. Thus the material, wall and own exterior are connected. The mate uses center offset $-1$ and profile $E-D$. The common curve is
\[
        y=-D(x)/2,\qquad z^2=E(x)-1-D(x)^2/4 .
\]
The right-hand side is even, positive at zero, strictly decreasing for $x>0$ and negative by $x=4$, with a simple first zero. The graph closes in one smooth curve. Its angle is orthogonal by
$E'^2-D'^2+4E-8=0$. The curve is nonplanar when $\mu>-1$, since $D$ is nonlinear and both signs of $z$ occur. Both exposed sheets rotate about their respective horizontal displaced lines. One may change the initial radial graph by any sufficiently small smooth bump in a compact strictly hidden patch away from the seam, taking the rotated change on its mate. The strict ordering there remains, and the exposed faces, equality of the angle and legal radial conditions persist. Thus the original walls need not have the exposed symmetry globally. The argument above excludes a physical match, not the existence of the geometry.

For §2 the use of the full incident field at the end is essential to ensure both parities in (SK1). A mixed wave which is even about $z=b$ would not give that conclusion. Local formal solutions of either parity separately do not establish simultaneous compatibility. The radial proof leaves other crossing angles and tilted skew axes open. The toroidal proof uses the special location of the seam and does not transfer that location to a radial pair.
