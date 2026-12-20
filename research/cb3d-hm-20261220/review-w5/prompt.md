Run_id: 20261220T192658Z_a5171803668b. Statement: For every preassigned physical $k>0$ and real unit vector $d$ there is a smooth bounded sound-soft material $A\subset\mathbb R^3$ with mirror mate $B=MA=RA$, $M$ the reflection across a plane parallel to $d$ and $R$ a half turn about an axis parallel to $d$, with the following properties.

* Both materials are open, nonempty, path connected, with connected compact embedded one-sided smooth boundaries of sphere topology and connected own exteriors $G_D=\mathbb R^3\setminus\overline D$. Their walls have no open rotational patch. The two materials have positive volume difference in the sense $|A\triangle B|>0$. There are exactly two common fluid components, a bounded one and the unbounded one $E$. The outer crossing of the walls is a circle, at right angles, with all the jets of the corresponding pair of parabolic walls.
* Use the physical total $U=e^{ikd\cdot X}+$ outgoing scattered wave with zero Dirichlet data on the entire physical wall of $A$. Put $q=\partial_\nu U$ for $\nu$ directed from the material into its own fluid. For any real smooth normal speed $h$ on that wall let $V_h$ be the actual outgoing Eulerian shape derivative, with trace $-hq$. Let $x$ be signed distance to the mirror plane. For **any** nonempty relatively open portion $P$ of the mirror plane inside $E$, any constant $|\eta|=1$, and any real $\lambda$,
$$
         \Re\big(\eta\,\partial_x(\lambda U+V_h)\big)=0
             \quad\text{on }P
         \quad\Longrightarrow\quad \lambda=0,\quad h=0 .
$$
In particular the two complete complex far fields for this incident plane differ. No single exact real linearized step on this body can cancel the observation for $\lambda=1$, even allowing an arbitrary smooth velocity through the entire rim.

The result is about a fixed finite physical body and its full shape derivative. It implies no obstruction to an arbitrary large nonlinear change producing a different body with equal far fields.
. Proof:
# theorem thm:unlimited-real-speed

## statement
For every preassigned physical $k>0$ and real unit vector $d$ there is a smooth bounded sound-soft material $A\subset\mathbb R^3$ with mirror mate $B=MA=RA$, $M$ the reflection across a plane parallel to $d$ and $R$ a half turn about an axis parallel to $d$, with the following properties.

* Both materials are open, nonempty, path connected, with connected compact embedded one-sided smooth boundaries of sphere topology and connected own exteriors $G_D=\mathbb R^3\setminus\overline D$. Their walls have no open rotational patch. The two materials have positive volume difference in the sense $|A\triangle B|>0$. There are exactly two common fluid components, a bounded one and the unbounded one $E$. The outer crossing of the walls is a circle, at right angles, with all the jets of the corresponding pair of parabolic walls.
* Use the physical total $U=e^{ikd\cdot X}+$ outgoing scattered wave with zero Dirichlet data on the entire physical wall of $A$. Put $q=\partial_\nu U$ for $\nu$ directed from the material into its own fluid. For any real smooth normal speed $h$ on that wall let $V_h$ be the actual outgoing Eulerian shape derivative, with trace $-hq$. Let $x$ be signed distance to the mirror plane. For **any** nonempty relatively open portion $P$ of the mirror plane inside $E$, any constant $|\eta|=1$, and any real $\lambda$,
$$
         \Re\big(\eta\,\partial_x(\lambda U+V_h)\big)=0
             \quad\text{on }P
         \quad\Longrightarrow\quad \lambda=0,\quad h=0 .
$$
In particular the two complete complex far fields for this incident plane differ. No single exact real linearized step on this body can cancel the observation for $\lambda=1$, even allowing an arbitrary smooth velocity through the entire rim.

The result is about a fixed finite physical body and its full shape derivative. It implies no obstruction to an arbitrary large nonlinear change producing a different body with equal far fields.

## proof

We work in dimensionless coordinates with $K=8$, $p=e^{iKz}$, $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$ and $R=MJ$. The azimuth is $\phi=\arg(z+iy)$. The wall is the unmodified formula (W5) on both sides. Names ending in .md stand for internal subsections of this proof. The transverse coordinates used after the geometry section relabel the signed distance as $y=-x$, the radial offset as $t$, and one complex characteristic as $z$. The physical $z$ along the incident direction is then $(a+t)\cos\phi$.

### wave-body.md

Take length unit $b_{\rm phys}=8$ at physical wave number one, so here $K=8$ and the incident wave is $e^{iKz}$. Write $u=(y,z)$, $r=|u|$, $v=\sqrt{1-r^2}$, $C=2/5$, $a=\sqrt{1-C^2}$. The signed coordinate $t$ on the sphere satisfies $t^2+r^2=1$. Define
$$
 S=t+C,\quad L_e(S)=\exp[-(e/|S|)^{1/3}],\quad
 E(z)=\exp[.074 z/(1+.3z^2)],
$$
$$
 M=(2.32-1.04t)E(z)L_{.001}(S)+
 .2 L_{.0005}(S)\sin((.02/|S|)^{1/3}),\qquad
 X(t,z)=\frac{S(2C-S+S M)}{2a}.                                \tag{W5}
$$
At zero the flat terms are set to zero. The two graphs are $f=X(-v,z)$ and $g=X(v,z)$, with material $f<x<g$ for $r<1$. The symbol $M$ in (W5) denotes a scalar only. The reflection of the question is still $x\mapsto-x$.

## 1. Legal geometry

Here are elementary bounds, with slack. We use $.944<E<1.06$, $|E'|\le .074 E$. The derivative of the oscillating summand $m$ obeys $|S m_S|\le .2(1+40^{1/3})/(3e)<.11$, with $e$ the base of the exponential. At fixed $z$, $X$ is strictly increasing for $0\le S\le .8$. Indeed
$$
 2a X_S\ge .8+2S(M-1)-1.103 S^2-.11 S .
$$
For $0\le S\le .1$ use $M\ge-.2$, for $.1\le S\le .4$ use $M\ge 2.32(.944)(.805)-.2>1$, and for $.4\le S\le .8$ use $M\ge 1.904(.944)(.872)-.2>1.36$. This proves $g>f\ge0$ for $0<v\le C$ with equality $f=0$ only at $v=C$.

For $C<v\le1$, $M$ on the upper sheet exceeds $1.28(.944)(.897)-.2>.88$, so $2ag\ge .8(.8-.12\cdot1.4)>.505$. On the lower sheet put $D=v-C\in(0,.6]$. Then
$$
               2af=D[D(M-1)-.8],\qquad
       M\le 3.36(1.06)(.889)+.2<3.37.
$$
Thus $2af\le .6(.6\cdot 2.37-.8)<.374$ and $2af\ge-.48$ using $M>1$ for $D\ge .1$ and $M\ge-.2$ otherwise. In particular $g>|f|$.

The inner contour is a smooth polar graph. For $D\le .28$, $D(M-1)<.8$. For $.55\le D\le.6$ it exceeds $.55(3.308(.944)(.885)-1.2)>.8$. In between, with $z=\sqrt{1-v^2}\cos\phi$, one has $|dz/dD|\le .95/\sqrt{1-.95^2}<3.05$. The derivative of the nonoscillating part in $D$ is positive because $1.04-3.36(.074)(3.05)>0$. Hence the product $D(M-1)$ is strictly increasing there by the oscillating derivative bound and $M\ge 3(.944)(.858)-.2>2$. The inner radius $r_i(\phi)$ lies strictly between $\sqrt{1-.95^2}$ and $\sqrt{1-.68^2}$. At the outer circle $r=a$, $f_r=1$ and its Taylor series agrees to every order with the paraboloid $(r^2-a^2)/(2a)$.

A fiber affine map of the unit ball gives the actual material by taking the midpoint and positive half-width divided by $v$. These coefficients extend smoothly across the equator, by analyticity in $t,z$ there, with nonzero slope at the fold as just proved. They extend to a global smooth affine change of the fibers by cutting off the midpoint and the logarithm of the slope outside the disk. Thus all legal smoothness and connectedness requirements hold. The hidden common fluid has $r<r_i(\phi),\, -f<x<f$, and the only visible planar component is $r>a$. All open faces are as there with the new contours. The exterior is connected around the common fold by the fiber inequalities. Both the hidden volume and the material difference are strictly positive.

The surface is $J$-invariant. There is no patch invariant even infinitesimally under a nonzero rigid rotation. The signed components $S<0$, $S>0$ are connected analytic surfaces. A rigid vector field tangent on an open part would be tangent up to the rim on that part's component by analyticity, hence formally tangent to the paraboloid at the rim. The latter identity is analytic and propagates on the paraboloid. For a translation plus a skew matrix field, pairing with $(1,-u/a)$ on $x=(r^2-a^2)/(2a)$ forces first the mixed skew entries by the cubic terms, then all translations by the linear and constant terms. This leaves rotations about the $x$ axis. The strictly increasing factor $E(z)$ forbids them on either component.

To see the common-fluid assertion from the fiber computation, for $r<1$ the common fluid consists of $|x|>g$ and the open intervals $|x|<f$ where $f>0$. Those intervals inside the inner polar curve contain the mirror disk and form a connected chamber separated by the open annular overlap. Outside the outer circle they reach infinity through the visible plane. At $r=1$ the two fold points on each fiber alone are missing. The two exterior ends connect around the body. The planes $x=0$, $r>a$ and the free cylinder $r=a$, $x<0$ are thus in the required respective domains, the latter in $G_A$. Reflection across the mirror and the $J$ symmetry send the incident wave to itself. In particular $B=MA=RA$.

### Actual scattering and the visible test

For clarity, the outgoing solution and shape derivative here can be obtained by truncating on a large sphere of radius $b$ and imposing the exact outgoing Dirichlet-to-Neumann operator $\Lambda$ there on $U-p$. The far-field convention is $e^{iK|X|} F(\widehat X)/(4\pi |X|)+O(|X|^{-2})$.

Use $k=K$ in the following sphere formula. For later use the exact spherical Dirichlet-to-Neumann multipliers at radius $b$ are $k h_l^{(1)\prime}(kb)/h_l^{(1)}(kb)$. The positive imaginary part follows from the Bessel Wronskian. For the large-degree bound one may use
$$
 h_l^{(1)}(z)=c_l z^{-l-1} e^{iz}
 \sum_{j=0}^l\frac{(-2iz)^j}{j!}
                      \prod_{m=0}^{j-1}\frac{l-m}{2l-m}
$$
with a nonzero constant. Substitution in the radial ODE and the outgoing leading term give the formula. The finite polynomial and its derivative converge uniformly on compacts to $e^{-iz}$ and its derivative, by factorial domination. This gives $-(l+1)/b+O(1)$ at fixed positive argument and uniform convergence of the multiplier difference from the static one to zero as $k\downarrow0$ by the same series near zero.

On the truncation use the sesquilinear form with volume integrand $\nabla U\cdot\nabla\bar v-K^2U\bar v$ and sphere term $-\langle\Lambda U,v\rangle$, with zero obstacle trace. Its load is the pairing with $(\partial_r-\Lambda)p$. By the multipliers the form is coercive modulo compact volume and trace terms. The imaginary part, then continuation, gives uniqueness. This gives a bounded inverse by Fredholm. For a smooth ambient deformation equal to the identity near the outer sphere, pull back the form. The coefficient matrix and volume weights are the determinant times the inverse Jacobian times its transpose and the determinant, respectively. Thus small motions analytic in a parameter in $W^{1,\infty}$ yield an analytic family of inverses by a norm series. In particular for an ambient field with normal component $h$, extended by a smooth cutoff in a wall tube, the material derivative has zero trace. Subtracting the transport term yields a field solving the homogeneous Helmholtz equation on the open exterior (differentiate on compact interior sets), outgoing, with trace $-hq$. It is smooth up to the wall by local Dirichlet regularity.

For $W=\lambda U+V_h$ the difference $W-W\circ M$ in $E$ has no incident term. Its value on the visible plane is zero, and its normal derivative there is $2\partial_xW$. Under the hypothesis one real projection therefore vanishes in $E$ by Cauchy uniqueness and real analytic continuation. The resulting constant-phase real outgoing field has zero imaginary flux at infinity. The outgoing asymptotic and Rellich's lemma give $W-W\circ M=0$. For $X$ on the open exposed positive collar of $A$, $MX$ is in $G_A$, so the reflected value equals the trace $-hq$ and its real determinant with $q$ vanishes. This is the only use of reflected values on a wall. Nothing of this kind has been inferred inside the bounded common fluid.

We first show how the two pressure orders (T4) force vanishing. Their derivation from the same wall and the same physical solution, including the full contour argument, follows immediately after that implication. The actual field $U$ is $J$ even by uniqueness. The velocity and the comparison field are not assumed to have that symmetry.

### Finite order at a smooth physical wall

For completeness take a nonzero real quadrature $u$ in the actual fluid. In one extra Euclidean variable $t$ the function $e^{kt}u$ is harmonic and still Dirichlet on the product wall. Flatten by normal coordinates based on smooth wall coordinates orthonormal at the point and retain $t$. The pulled back equation is divergence form with real symmetric coefficient $A=|\det D\Psi|D\Psi^{-1}D\Psi^{-\top}$, equal to the identity at zero and with no normal-tangential terms by the normal parametrization. Extend the function oddly and the coefficient evenly through the flat wall. The extension $v$ solves the equation weakly by reflecting test functions, is piecewise smooth with continuous first derivatives, and $A$ is Lipschitz, uniformly positive definite on a small ball.

Here are the frequency estimates for this setting in dimension $d=4$. Write $r=|X|$, $\nu=X/r$, $\mu=\nu\cdot A\nu=1+O(r)$, $Z=AX/\mu=X+O(r^2)$ with $DZ=I+O(r)$ almost everywhere, and
$$
 H(r)=\int_{\partial B_r}\mu v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v
      =\int_{\partial B_r} v\,b,\qquad b=\nu\cdot A\nabla v .
$$
$H,D>0$ for small radii by the energy identity, oddness and nontriviality on every half-ball. Direct differentiation gives
$$
 H'=\big((d-1)/r+O(1)\big)H+2D .
$$
Indeed $\mu$ has bounded derivatives away from the center and the tangential vector $A\nu-\mu\nu$ has size $O(r)$ and bounded spherical divergence in physical units. Integrate its product with $\nabla(v^2)$ by parts on the sphere. Next apply the divergence theorem to
$$
 Z(\nabla v\cdot A\nabla v)-2(Z\cdot\nabla v)A\nabla v .
$$
The Hessian terms cancel and the divergence is $(d-2)\nabla v\cdot A\nabla v+O(r)|\nabla v|^2$ by the coefficient bounds and the equation. There is no interface measure since the two traces agree. As $Z\cdot\nu=r$ and $Z\cdot\nabla v=rb/\mu$, this gives
$$
 D'=((d-2)/r+O(1))D+2\int_{\partial B_r} b^2/\mu .
$$
Cauchy–Schwarz now gives $(\log(rD/H))'\ge-C$. Thus $rD/H$ has a finite upper bound near zero and the $H'$ equation gives $H(r)\ge c r^C$ there. Vanishing of every original jet would contradict this. This proves the finite-order property without assumptions on curvature sign, analyticity of the wall or spectral simplicity.

### turn.md

## 1. The physical implication

Let $U=U_A$, $V$ any true outgoing shape derivative, $W=\lambda U+V$, $\lambda\in\mathbb R$. In fact only the following two conditions besides the equations, smoothness and incidence of $W$ will be used:
$$
 W=W\circ M\ \text{in }E,\qquad
 [W\circ M,q_A]=0\ \text{on the positive exposed collar}.
 \tag{T1}
$$
Here $[h,g]$ is the determinant of the two real components of each complex field, continued bilinearly. The pressure is the **true** one for $U$, and the two fields need no relation away from this collar.

**Theorem.** (T1) forces $W=0$ and $\lambda=0$. Thus for any fixed unit phase, $\lambda\mathcal L+\mathcal L' H=0$ on any visible plane patch forces $\lambda=0,H=0$ for arbitrary real smooth normal velocity on the whole wall. The argument applies to velocities of unlimited bandwidth smooth up to and through the entire rim, with no angular analyticity requirement on $V$. Indeed the projected equality gives evenness by analytic Cauchy uniqueness, the two far-radius sequences for the outgoing difference and Rellich. The derivative trace is $-Hq_A$ by pulling back the Dirichlet problem and differentiating, so its **real** normal multiplier gives (T1). If $V=0$, the pressure is nonzero on a dense set by Cauchy uniqueness, hence $H=0$.

## 2. Why a limiting line works

Use $y=-x$ locally, $t=r-a$, $\phi$ the $J$ angle of the body file. Physical complex fields are always treated as real pairs. Multiply $U$ and $W$ by $\sqrt{a+t}$ and denote the two results by $w$ and $Y$. With $z=y-it,\ b=y+it$,
$$
 4w_{zb}=-P((b-z)/(2i))w,\qquad
 P(t)=K^2+(a+t)^{-2}(\partial_\phi^2+1/4).
 \tag{T2}
$$

Continue the one characteristic derivative $G(z)=w_z(z,0)$ as specified in turn-transfer.md. In this formula $(z,0)$ are independent characteristic variables. Its leading terms come from the true field on the real own-fluid side. On $0\le b,z\le l$ with $l>0$ small, form
$$
 \begin{split}
 (K_0 H)(z,b)&=-\tfrac14\int_0^b P((v-z)/(2i))
                              \int_v^z H(s,v)\,ds\,dv,\\
 H_0 &=G+K_0 H_0,\qquad A(y)=H_0(y,y),\\
 H_L(z,b)&=-\tfrac i2\int_0^b P((v-z)/(2i)) L(v) A(v)\,dv+K_0 H_L(z,b).
 \end{split}                                                     \tag{T3}
$$
Here $L$ will equal $1$ or $\log v$ or linear combinations. The pointwise real angular functions of the real pair have been continued, so that the two components of $A$ are generally complex. These formulas are consequences of continuing **actual** pressure, proved in the companion turn-transfer.md. They involve all angular orders. In particular $A$ is smooth at zero, $\partial_b H_0(y,y)=0$ and $\partial_z H_0(y,y)=A'(y)$.

For fixed $0<y<l$ there are nonzero complex numbers $c_N,d_N$ tending to zero with $|c_N|\asymp N^{-3}$, $|d_N|\asymp N^{-4}$. The companion proof gives from (T1), for the **same** pair $Y$ and real angle,
$$
 0=[Y(y,t_N),\ A(y)-i t_N A'(y)+H_{c_N+d_N\log v}(y,y)+o(N^{-4})],
 \quad t_N=c_N+d_N\log y+o(N^{-4}).
 \tag{T4}
$$
The first argument $Y(y,t_N)$ uses $(y,t)$, in the own fluid with **negative** physical $x$, no reflected comparison field beyond its justified overlap. Neither $G$ nor $A$ is computed using unknown shape controls.

Suppose $Y(y,0,\phi)$ vanishes identically for $0<y<l$. This gives zero along every free generator out to infinity, hence $\lambda=0$ by decay of the outgoing part. To see that the entire outgoing $W$ vanishes too, take angular coefficients on each disk $0\le r\le a$ for all large $y$. Its boundary value at $r=a$ vanishes. On the fixed disk $W=e^{iKy}y^{-1}\sum_{n\ge0}w_n(u)y^{-n}$ in transverse Cartesian coordinates $u$, normally convergent with derivatives for large $y$. This follows from the outgoing layer formula on a large sphere by expanding the analytic square root after factoring the leading exponential. If $w_n$ is the first nonzero coefficient, the equation gives $\Delta_u w_n=0$ and $w_n=0$ on the circle, impossible. Thus $W=0$ throughout by continuation. We may assume instead that $Y(y,0,\phi)$ is nonzero on a dense open set, by interior analyticity.

With $Y_0=Y(y,0)$ take successive coefficients in (T4), subtracting $\log y$ times the constant-displacement row from the last one:
$$
 \begin{split}
  [Y_0,A]&=0,\\
  [Y_t,A]+[Y_0,-iA'+H_1(y,y)]&=0,\\
  [Y_0,H_{\log(v/y)}(y,y)]&=0 .
 \end{split}                                                     \tag{T5}
$$
Indeed $|c_N|^2=o(|d_N|)$ and the second row vanishes exactly before taking the last limit. $Y_0$ and $Y_t$ are real pairs. In particular
$$
 [A,\bar A]=0,\qquad [A,H_{\log(v/y)}(y,y)]=0                       \tag{T6}
$$
by continuity.

## 3. The angular term and the two pressure orders

For each nonzero real linear combination the first nonzero transverse homogeneous part of $w$ at the whole circle is
$$
   \Im\big((e^{3\pi i/4} z)^{j+1}\big)q(\phi),\qquad j\ge0
$$
for real analytic real $q\not\equiv0$, on real $(y,t)$. In fact the leading part is harmonic in the normal plane by (T2) and zero on $y=-t$. Finiteness follows from finite boundary order on a smooth zero wall as proved above, since no real projection of the true total can vanish identically by the specified plane at infinity. Angular analyticity up to the wall and recovery of the Taylor coefficients in $G$ are justified in the transfer proof. Consequently for the same scalar combination,
$$
        G(z)=\gamma_j z^j q+O(z^{j+1}),\qquad
        A(y)=\gamma_j y^j q+O(y^{j+1}),\qquad
        \gamma_j=(j+1)e^{3(j+1)\pi i/4}/(2i).
$$
Indeed the angular integral correction in $H_0$ raises the order by at least two. For the vector take $j$ the minimum of the two orders, using a zero leading coefficient in a higher component. Then
$$
 H_{\log(v/y)}(y,y)=
      \frac{i\gamma_j}{2(j+1)^2}y^{j+1}P(0)q+O(y^{j+2}).
$$
Use $\int_0^1 s^j\log s\,ds=-1/(j+1)^2$ in (T3) on the square of size $y$. The remaining iterations gain two powers by the same ordered-integral bounds, and replacing $P$ by $P(0)$ costs one power. Thus (T6) implies $[q,\partial_\phi^2 q]=0$. The constant $[q,\partial_\phi q]$ vanishes by $J$ evenness of the actual field. Real analyticity makes the vector $q$ parallel to one fixed real direction everywhere.

Rotate the pair by a real rotation. Its two scalar orders now satisfy $n>j$, both finite, with respective nonzero real analytic coefficients $q_1,q_2$. Work on an interval with both nonzero. There $r=A_2/A_1$ is real by (T6) and $Y_{02}=rY_{01}$. Divide the middle row of (T5) by $A_1$ and take the imaginary part. On a dense set $Y_{01}\ne0$, hence everywhere on a smaller such interval and for small positive $y$,
$$
           r'=\Im\{(H_{1,2}(y,y)-r H_{1,1}(y,y))/A_1\}.
$$
Here $H_{1,m}$ denotes component $m$ for $L=1$. By (T3) its order is at least one higher than that component's order. Thus $r'=O(y^{n-j+1})$. But $r(0)=0$ and $r/y^{n-j}$ has nonzero limit. This contradiction proves the theorem.

The projection was imposed in the visible common fluid. The half-cylinder used for the limiting argument lies in the own exterior. In the proof its measured field $W$ had to agree with a reflection through an intermediate overlap. No physical evenness on a hidden disk was used. The last contradiction uses the nonvanishing of every real projection of a unit plane total. A standing real field with a reverse atom would fail this test's hypotheses.

### turn-transfer.md

Use the notation of turn.md. In this proof $i$ denotes the analytic continuation unit, including when the two entries of a real pair are continued separately. No step assumes that a field on one side of a complexified wall is the physical field at a real point reached on another sheet.

## 1. Two characteristic data of the actual solution

There are $\delta,l>0$ such that, for
$$
 D=\{0<|z|<l,\ -3\pi/4-\delta<\arg z<\delta\},
$$
the physical $w(z,\bar z)$ admits an extension as a solution on this real transverse sector through the thin positive wall, smooth up to the tip. It is holomorphic in $\phi$ on a common strip, with all fixed derivatives bounded on a smaller strip. Here and below $\delta$ can be very small. We take the sector convex.

Here is a justification of these uniform assertions. Real analytic dependence under angular translation near the entire circle follows by pulling back the true Dirichlet problem by a small shift of $\phi$ cut off outside a wall chart, shifting $y$ by the corresponding change of the actual graph in a neighborhood of that graph. The two signs of $t$ are used with their actual formulas, with joint flat analytic-in-angle remainders. The resulting ambient map is an analytic function of the shift in $W^{m,\infty}$ for each fixed $m$, using a common strip before taking derivatives. It preserves the domain for real shifts. In a truncating sphere with the exact outgoing condition, the Dirichlet inverse is bounded by uniqueness and Fredholm (use the full sphere calculation above). Pullback gives an invertible form on a disk of small complex shifts by the norm series. Thus the solution in wall coordinates has exponential angular coefficients in local $H^1$. Interpolation with physical smoothness gives every fixed derivative bounded on a common smaller strip. The same argument works on full closed subrectangles of fluid in these coordinates.

One needs genuine continuation on the side where $z$ is close in direction to $-1-i$. In a tube $t>0$ of comparable distance to this ray the graph $y=f_*(t,\phi)$ is analytic for $|\Delta t|<c t$, $|\Im\phi|<c$, with flat terms smaller than any power uniformly there. In flattened variables $(t,n=y-f_*,\phi)$ take a real shift of $t,n$ by $t_0$ times small parameters on such a box of scale $t_0$ in the following way. At the wall use only the tangential $t$ shift, cut off in the box with derivatives of size $C/t_0$. The induced ambient map preserves the domain, is analytic in the shift on a common disk in $W^{1,\infty}$ and tends to the identity uniformly there with the parameter. Combining with the angular shift gives a common analytic radius by the same inverse. Specifically the continued wall conormal in these variables is analytic in the two tangential parameters in $H^{-1/2}$ by the weak flux formula, with at most polynomial loss in $1/t_0$ on restriction and rescaling. This also follows by testing the weak equation against an extension supported in the box with cutoff, whose scaled derivatives cost powers of $1/t_0$. Cauchy estimates on parameters give bounds for a fixed number of translated tangential derivatives in that norm, hence by Sobolev embedding pointwise, and give pointwise complex continuation on a smaller box.

Ordinary analytic Cauchy evolution gives a common transverse radius in the scaled coordinates. To detail the uniformity, divide the equation by the nonzero normal leading coefficient. Use first-order unknowns consisting of the solution and its three scaled partials (angular variable can be unscaled). The system is first order in $n/t_0$ with tangential derivatives up to order one and bounded analytic coefficients on fixed complex polydisks. The integral iteration for $N$ steps on a fixed tangential shrink costs $(C N)^N |n/t_0|^N/N!$, by equal disk losses and time ordering. The initial data are zero value and normal derivative recovered from the conormal and the nonzero analytic area factor. This proves the continuation with at worst polynomial bounds.
The solution agrees inside by analytic Cauchy uniqueness or weak zero extension of the difference. To obtain Taylor estimates at the tip to any fixed order, subtract a sufficiently long Taylor polynomial of the physical field. On the positive real subbox the remainder is $O(t_0^M)$ with arbitrary $M$ for sufficiently high subtraction, while the holomorphic bound is polynomial with fixed loss exponent. On a smaller fixed complex box this propagates with an exponent $c_0 M-C$ independent of scale by the two constants inequality in one variable successively (use a real segment in the positive subbox as an interior slit in each disk). Cauchy estimates recover any fixed derivatives. This proves smoothness with the same jets throughout a small extension sector. Outside the tube, in the indicated sector with clearance comparable to radius, interior balls give the complex boxes of proportional transverse radius. Angular analyticity at **fixed** physical coordinates there follows either from the analytic angular pullback keeping $y$ fixed away from the wall by interpolating the small flat shift with a cutoff in normal distance divided by radius, or by interior shifts of the transverse variables on the scale of the same boxes. For the cutoff version take one fixed angular diffeomorphism with shift in $y$ multiplied by a smooth function equal to one at the wall and zero past half that clearance. Its dyadic losses in derivatives are absorbed by the flat factor. This also proves the common angle bounds on the other rays. All these arguments concern only $w$, not any derivative control field.

For clarity we derive its characteristic decomposition without presupposing analytic data at zero. For angular order $m$ use the scalar coefficient $P_m$ in (T2). The Riemann function $\Psi(s,v;z)$ solves (T2) in $s,v$, equal to one on $s=z$ and $v=0$. Iterating its double integral from these two lines on disks of radius $O(l)$ gives a bound $C e^{Cl(1+|m|)}$ by the two ordered factorials. Each fixed derivative obeys such a bound times a polynomial in $1+|m|$ (or use slightly larger disks). Integrate
$$
        \Psi\,w_{m,s}\,ds+w_m\Psi_v\,dv
$$
from the tip to $(z,\bar z)$ on the real slice $v=\bar s$, with solution subscripts now denoting complex partials in the independent coordinates. This form is closed there for each fixed $z$ by (T2). The integral defines a holomorphic function $D_m(z)$ since $\Psi_v$ is zero on $s=z$. The conjugate construction gives $E_m(b)$ in $\bar D$. Both vanish at zero as does $w$. The bounds on $\Psi$ are absorbed in a smaller angular strip for small $l$.

Solve the Goursat double integral from $D_m(z)+E_m(b)$ on $D\times\bar D$ with the same two ordered factorials. The resulting solution gives those same two integrals on the real slice, by moving the path to the coordinate axes and using the boundary values of $\Psi$. To justify the deformation cut off at a small radius and use bounded first derivatives. For fixed $m$ the difference from the original solution thus has both integrals zero. Differentiate in the holomorphic endpoint and in its conjugate for the two respective integrals. The main terms are the two derivatives of the difference at the endpoint. The remaining terms are bounded by $C_m r$ times the sup of its value and first derivatives on the sector truncated at $r$. Since the value vanishes at the tip this proves equality for small $r$, and then on the sector by interior uniqueness. The solutions sum in a fixed angular strip. Thus $G=D'$ is holomorphic in $D$, with Taylor expansions to every fixed order on the closed smaller sectors by the same integral formula. For instance one can Taylor expand the integrand on the radial path to any order, with the exponential angular bound on each fixed derivative. Its Taylor coefficients are exactly those from restricting the formal transverse series to $b=0$ and differentiating in $z$, as the closed-form identity holds also order by order. This proves the assertions on $G$ used in turn.md.

## 2. The true wall law on a contour

Write the positive wall as $y=f_*(t,\phi)$. On it set $b=f_*+it,\ z=f_*-it$. Locally at small real $t>0$ invert the first relation as a holomorphic curve, and put $z=m(b,\phi)=b-2it(b,\phi)$.
At these real points $w_z$ is proportional to the pressure by a common nonzero complex scalar, since $w=0$ on the whole wall, and the real normal has a nonzero $y$ component. As an identity on this initial curve (including the angular variable extended on a smaller strip), its value is $H(m(b),b)$ where
$$
 H(z,b)=G(z)-\tfrac14\int_0^b P((v-z)/(2i))
                    \left(\int_{m(v,\phi)}^z H(s,v)\,ds\right)dv .
 \tag{T7}
$$
All angular derivatives in (T7) are at fixed free variables and act on the **whole** expression inside parentheses. This is just the equation for $w_z$ and the integral of $w_z$ from the zero boundary. The actual wall and the analytic extension in the initial sector agree on the curve, hence also on its small complex continuation. No assertion is made that $w$ remains the physical local value on another sheet of that complex continuation.

We use (T7) on a path from zero of length $\le C l'$ with $m$ continued along it, angular-holomorphic in a fixed strip, of size and total variation $\le C l'$ there and values in $D$, where $l'$ is small compared with the radius of $D$. At the free $z$ take the portion of $D$ of comparable radius. Such bounds suffice, including for self-crossing paths with $m$ followed on its sheet. Indeed use $N$ equal angular strip losses across a term with $N$ operators. Opening each Cauchy derivative first costs at most $(CN^2)^N$. At fixed increments the successive angle arguments $\phi_j$ have total variation bounded, the $v_j$ are path ordered, giving volume $(Cl')^N/N!$. The endpoints $m(v_j,\phi_j)$ have total variation $O(l')$ by the stated bounds (uniform variation here means length measured with the sup over the strip). Integrate each inner variable along a straight segment in $D$ from the preceding one toward the new endpoint. The sum of distances traveled is bounded by the original distance plus the endpoint variation by telescoping the distance that remains at each step.
Thus the inner length coordinates have volume at most $(Cl')^N/N!$ as well. The resulting geometric series converges for small $l'$, also on short terminal extensions of the paths. This proves analytic continuation by termwise integration, uniqueness by applying the iterated operator to the difference, and a uniform bound for the inverse on bounded sources with a fixed strip shrink. Changes of $m$ of size $\eta$ in the sup strip change the solution by $O(\eta)$ on common paths of the indicated type, by taking one endpoint difference in (T7), shrinking once for $P$ and then inverting. We use extensions of the same conclusions to endpoint deformations by integrating along short added segments.

### Further details on the two characteristic functionals

The density conjugation in the real transverse coordinates $y=-x$, $t=r-a$ gives $\partial_y^2+\partial_t^2+(a+t)^{-2}(\partial_\phi^2+1/4)+K^2$. With $z=y-it,\ b=y+it$, the inverse is $y=(z+b)/2$, $t=(b-z)/(2i)$ and $\partial_z=(\partial_y+i\partial_t)/2$. Along $y=f_*$ the incoming derivative is $(1-i(f_*)_t)w_y/2$ by the Dirichlet identity. Both real quadratures get the same scalar. Angular motion of the graph changes the common transverse pressure factor, not this determinant condition.

For the angular translation estimates near the tip, one can first use a shift in the entire flattened angular coordinate on a fixed patch, supported with a fixed cutoff, and superimpose the scaled tangential $t$ translation only in the $t_0$ box of the positive side. Its derivative costs $1/t_0$ on the cutoff but its amplitude is $O(t_0)$ times the parameter. The angular translation need not have a cutoff varying on the $t_0$ scale. The nonlinear dependence on translated $f_*$ in the box is uniformly analytic because for $t$ within $c t_0$ of positive $t_0$ the three exponentials have strictly negative real exponent of order $t_0^{-1/3}$ for the stated sine frequency. Outside that box the angular dependence is analytic through the flat join. This gives uniform smallness of the perturbed form in operator norm on a common parameter disk. In particular the first-order Cauchy argument in §1 of turn-transfer.md can use separate angular and scaled tangential widths independent of $t_0$.

For the two characteristic decompositions, set $c=P_m/4$ before angular summation. On the real slice $v=\bar s$ one has
$$
              \partial_v(\Psi w_s)=\Psi_v w_s-c\Psi w
                                    =\partial_s(w\Psi_v) .
$$
Thus the form used there is closed, and differentiation in $\bar z$ of its endpoint integral gives zero since $\Psi_v(z,\bar z;z)=0$. The conjugate construction can equivalently be made by exchanging the two variables and using the boundary data on $v=b$ and $s=0$. This avoids a convention issue for complex Fourier coefficients. In (W5) the true solution components are real and $J$ even, so real cosine coefficients also work. The integral along the axes for the constructed Goursat solution gives precisely the incoming data, since $\Psi=1$ on $v=0$ and $\Psi_v=0$ on $s=z$. Truncating near the vertex and passing to the limit is valid by bounded first derivatives. For a fixed mode, differentiating the two zero functionals of the difference with respect to their own endpoints gives $w_z$ and $w_b$ plus integrals of the differentiated kernels against $w$ and first derivatives. These last terms have sup norm at most $C_m r$ times the sum of those norms. The value at the vertex is zero. This proves agreement for small $r$ at each mode, without interchanging a mode-dependent smallness threshold and summation. Interior uniqueness first propagates agreement at each mode throughout the sector. The two factorials in the kernel construction give $O(e^{C l(1+|m|)})$ growth, absorbed by taking $l$ small relative to the angular strip. This confirms the holomorphic sector and formal incoming jets required for $G$.

### mirror-turn-union.md

## 1. Statement and local fluid

For the unmodified (W5) let $U=U_A$ be the true total and $W=\lambda U+V$ with $\lambda$ real and $V$ outgoing, smooth up to the wall, Helmholtz in the whole own fluid. Suppose
$$
            W=W\circ M\quad\text{in }E,\qquad
            [W\circ M,q_A]=0\quad\text{on the positive exposed collar}.    \tag{J1}
$$
Then $W=0$ and $\lambda=0$. Thus the real projection $\lambda\mathcal L+\mathcal L'H$ on any visible open plane patch cannot vanish identically for any nontrivial pair of real $\lambda$ and smooth real normal velocity $H$ on the whole wall. This covers unlimited bandwidth and velocities flat at the rim. It includes $\lambda=1,H=0$ but makes no assertion that a one-step correction obstruction alone would imply general nonlinear uniqueness. We use neither a pressure lower bound from (5) nor any angular analyticity of the control field.

Use the coordinates of turn.md. The variable $y=-x$ in this argument is the signed mirror coordinate, $t=r-a$ the real radial offset from the outer rim, and $\phi$ the real polar angle in the mirror plane. The transverse complex characteristics are $z=y-it,\ b=y+it$ and the density factors on both fields are $\sqrt{a+t}$. In a sufficiently small tube about the whole rim write $y=f_*(t,\phi)$ for the lower sheet of $A$, so $f_*=-t+O(t^2)$ uniformly. The upper sheets stay away. In this tube the own fluid of $A$ is $y>f_*$, and the own fluid of $MA$ is $-y>f_*$. They overlap only where $t>0$, in the interval $f_*<y<-f_*$. This is the **unbounded** common component by the fiber geometry in wave-body.md, since the gap connects to infinity along the plane outside the outer rim.

Consequently (J1) defines a single physical solution $W^\cup$ on the open local union
$$
        \mathcal U=\{y>f_*(t,\phi)\}\ \cup\ \{-y>f_*(t,\phi)\},
        \qquad W^\cup=
        \begin{cases}
                   W(y,t,\phi),& y>f_*,\\
                   W(-y,t,\phi),&-y>f_* .
        \end{cases}                                                   \tag{J2}
$$
The right sides use $W$ in the signed coordinates just specified. They agree on their open overlap. The solution is smooth in this union and has bounded derivatives of every fixed order up to both sides of its local boundary from within the union. Near the edge these bounds follow from the two smooth own solutions on their respective sides, not from regularity imposed on a general nonconvex wedge. The union did not fill the common material sector. It uses no identification of fields on any part of the hidden common fluid.

## 2. The actual Green domain for this one solution

Fix a real angle. For complex $y,t$ the Cartesian complex evaluation point is
$$
                 X=y e_y+(a+t)e_r(\phi),
$$
where $e_y$ denotes the direction of the signed coordinate $y=-x$ and $e_r$ the real radial unit vector of the transverse plane. Write $X_R,X_I$ for its real and imaginary parts and $u=|y|+|t|$. A sufficient open condition for the continued $W^\cup$ by Green representation near this point, for any fixed $\delta_0>0$ and $u$ sufficiently small, is
$$
 \min_{-1\le s\le1}
      \max\left\{
       \Re(t+y)+(\Im t-\Im y)s,\
       \Re(t-y)-(\Im t+\Im y)s
             \right\}>\delta_0 u .                                  \tag{J3}
$$
This is a minimum of the maximum. It does not require one fixed half-plane condition to hold for all $s$.

Here is the proof. Use a fixed small real truncation of (J2) near the chosen angle, with the artificial boundaries a positive distance from the evaluation neighborhood, and the real Green formula for $W^\cup$ there. The true boundary is piecewise smooth with a transverse edge. The formula follows also by cutting out a tube of radius $\delta$ about the edge before applying Green's identity at a fixed interior real point. The new area is $O(\delta)$ and the field and its first derivatives are bounded. No edge term remains.

For $X_R+i\lambda X_I$, $0\le\lambda\le1$, a singular real point of the complex kernel must be $X_R+v$ with $v\perp X_I$ and $|v|=\lambda|X_I|$ (at $\lambda=0$ use $v=0$). The two projected coordinates of $v$ along $e_y,e_r$ have the form
$$
                     (v_y,v_r)=(\Im t,-\Im y)s,\qquad |s|\le1 .
$$
This follows by orthogonality and the bound on length, also allowing the third angular component. The actual radial coordinate at $X_R+v$ differs from $a+\Re t+v_r$ by $O(u^2)$ since $a>0$. The actual angular change is $O(u)$, and $f_*=-t+O(t^2)$ uniformly. Thus (J3) puts **every** such point inside the real union (J2), including $X_R$ itself, for sufficiently small $u$. The artificial boundary remains away.

For every point $P_b$ on the integration boundary the complex squared distance $(X-P_b)\cdot(X-P_b)$ therefore avoids the whole nonpositive real axis. Indeed a nonpositive real value would require $X_R-P_b$ orthogonal to $X_I$ with length at most $|X_I|$, which was just excluded at some $\lambda$. Hence the principal square root in the three-dimensional Green kernel and its derivatives is holomorphic in a neighborhood of the evaluation point and throughout the admissible path, agreeing with the positive real branch. Shrinking imaginary parts to zero also preserves the condition. This supplies a single analytic continuation with **no branch choice left at any crossing of the two former half-plane tests**. Multiply by the common holomorphic factor $\sqrt{a+t}$ afterwards. The representation is needed only at fixed real angles, whereas the actual pressure continuation below uses its own angular strip.


## 3. Characteristic data and the actual sine

Retain (T2), (T3), (T7) and §§1–2 of turn-transfer.md for the true own field $U$ of (W5). Define
$$
 \beta=40^{1/3},\qquad \mu=-1+i\beta,\qquad
 \theta=3\arctan(1/\beta),\qquad R=\cos\theta,\quad I=\sin\theta .
$$
Here $R,I$ are scalar constants, unrelated to the rotation and the aperture of the problem. We have $\pi/4<\theta<\pi/2$, in particular $R,I>0$. In the positive collar
$$
 S=C-\sqrt{1-(a+t)^2},\quad v=(.0005/S)^{1/3},\quad
 \alpha=.0005 C/a,\qquad t=\alpha v^{-3}(1+O(v^{-3})).
$$
We use $v$ here for the large root variable. The sine in (W5) is exactly $\sin(\beta v)$. The exact lower graph in the signed coordinates is
$$
 \begin{split}
 f_*(t,\phi)&=-t-t^2/(2a)+L(t)+L_-(t)+L_e(t,\phi),\\
 L(t)&=\ell_0 v^{-6}e^{\mu v},\qquad
              \ell_0=-.2(.0005)^2/(4ia),\qquad
 L_-(t)=\overline{\ell_0}v^{-6}e^{\bar\mu v}.
 \end{split}                                                       \tag{J4}
$$
The last term $L_e$ has the analytic angular coefficient of size $O(v^{-6})$ times $e^{-2^{1/3}v}$. This follows by $S(2C-S)=2at+t^2$ and the two exponential terms of the original sine. The positive real root is used initially. All flat terms have the same analytic strip and smoothness properties required in §1 of turn-transfer.md. On disks $|\Delta t|<c t$ about small positive real $t$ the arguments of $v$ are sufficiently small that the real parts of $\mu v,\bar\mu v,-2^{1/3}v$ are all at most $-c'|v|$ for fixed $c,c'>0$ chosen small. The negative side is unchanged. In particular the proof of holomorphy and smooth tip estimates for the actual $G(z)$ applies with some fixed sector
$$
              D=\{0<|z|<l,\quad -3\pi/4-\delta<\arg z<\delta\},
                    \qquad 0<\delta<\pi/8.
$$
The sector is convex. The characteristic derivative of the actual density-weighted field at the wall is obtained from (T7), with all angular derivatives acting before endpoint substitution. The only contour requirements needed in that equation are checked next.

For a large positive integer $N$ put
$$
 v_*=\frac{2\pi i N}{\mu},\qquad
 \epsilon=|\alpha v_*^{-3}|,\quad
 d_N=-3\alpha v_*^{-4}/\mu,\qquad
 c_N=\alpha v_*^{-3}+d_N(6\log v_*-\log\ell_0).
$$
Choose a fixed logarithm of $\ell_0$ and the branch near $v_*$ with $\arg v_*=-\arctan(1/\beta)$. Solve $L(t)=h$ by
$$
                    v=v_*+\mu^{-1}(\log h-\log\ell_0+6\log v)
$$
for $h$ in the right half-plane along the paths below, with $\epsilon^4\le |h|\le l'$ for small fixed $l'$ and with small relative neighborhoods of those paths. Use the logarithm real on the positive axis. The map is a contraction on $|v-v_*|\le C\log N$ for fixed large $C$ since $|\log h|\le C'\log N$ and $|6/(\mu v)|=O(N^{-1})$. Expansion of $t$ through the first displacement and differentiation give
$$
 \begin{split}
 t(h)&=c_N+d_N\log h+O(N^{-5}\log^2 N),\\
 h\,t'(h)&=d_N(1+O(N^{-1}\log N)),\\
 \alpha v_*^{-3}&=\epsilon(R+i I),\qquad \arg d_N=\theta+\pi/2 .
 \end{split}                                                       \tag{J5}
$$
In particular $\epsilon\asymp N^{-3}$ and $|d_N|\asymp N^{-4}$.

## 4. The short detour and both inverse maps

Use the angle-independent reference graph $f_0=f_*-L_e$ and the path in $b=f_0(t)+it$ as follows. First follow the positive real $t$ ray up to the modulus of $t(\epsilon^4)$, then the circular arc to $t(\epsilon^4)$. Next use (J5) from $h=\epsilon^4$ towards the fixed $l'$. In the formerly problematic interval replace the real segment by the three sides
$$
   H_0\epsilon
       \longrightarrow (H_0+i I)\epsilon
       \longrightarrow (H_1+i I)\epsilon
       \longrightarrow H_1\epsilon,
        \qquad H_0=R/2,\qquad H_1=2I+1 .                             \tag{J6}
$$
The remainder uses positive real $h$. Take $N$ large enough that (J6) lies strictly between the endpoints. This detour remains in the right half-plane, with $|h|$ comparable to $\epsilon$ on it. It does not wind about zero, so (J5) uses the same logarithm upon returning to the real segment.


Here are the estimates of both derivatives and the free characteristic domain.

* On the circular arc $|L|\le C\epsilon^4$. Indeed $v=(\alpha/t)^{1/3}(1+O(t))$ there, so replacing it in the exponent by its leading expression costs $O(\epsilon^{2/3})$. The real part of the leading $\mu v$ increases up to the terminal argument since the argument of $\mu v$ approaches $\pi/2$ from near $\pi/2+\arctan(1/\beta)$. More precisely its sine stays positive and bounded away from zero along this short angular interval, so the cosine increases as $\arg t$ increases. The size at the terminal point is given by $L=\epsilon^4$. The other oscillatory exponential and $L_e$ there have bounds $C e^{-c N}$, as on (J5) since $v=v_*+O(\log N)$ and $\Re(\bar\mu v_*),\Re(-2^{1/3}v_*)<-c N$. These exponential estimates allow any fixed polynomial loss by shrinking $c$. On the starting real ray the smallness is exponential in $t^{-1/3}$. The first $t$ derivative of $L$ on the arc is $O(\epsilon^4 N/\epsilon)=o(1)$. Thus both $b=f_0+it$ and $z=f_0-it$ have derivatives $-1\pm i+o(1)$ with respect to $t$ on the ray and arc. The leading $z=(-1-i)t+o(|t|)$ stays inside $D$.
* For real $h$ on (J5) the two derivatives with respect to $h$ are
$$
                   1+(-1\pm i+o(1))d_N/h .
$$
The limiting directions $(-1\pm i)e^{i(\theta+\pi/2)}$ are not negative real, so the moduli are comparable to $1+|d_N|/h$. On (J6) these derivatives are both $1+O(N^{-1})$ since $|h|\asymp\epsilon$. This proves no stationary point on any piece, including in the change from $b$ to $z$ or conversely. Also $db/dt$ is bounded away from zero, by division by $t'(h)$ in (J5).
* On the real $h$ portions,
$$
         z=h+(-1-i)\epsilon e^{i\theta}+o(\epsilon)
$$
uniformly, with size comparable to $h+\epsilon$ and argument within a small error of the interval $[-3\pi/4+\theta,0]$. On (J6), writing $h=\epsilon(H+i J_0)$, the complex characteristic instead has
$$
   z=\epsilon\{H-R+I+i(J_0-R-I)\}+o(\epsilon),\qquad
                    H_0\le H\le H_1,\quad 0\le J_0\le I .            \tag{J7}
$$
The imaginary part is at most $-R\epsilon+o(\epsilon)$ and $\Re z-\Im z\ge (H_0+I)\epsilon+o(\epsilon)$. Thus it lies strictly in $D$, with a fixed angular margin and size comparable to $\epsilon$. The same is true on the short joining segments used below near $b=\eta$ and near the final fixed positive $y$, then with arguments close to zero. Choose the positive $l'$ sufficiently small relative to $l$.
* Total lengths in $b,z$ are $O(l')$. On the real $h$ pieces integrate the bound $C(1+|d_N|/h)$, on (J6) the lengths are $O(\epsilon)$, and the starting real and circular pieces cost $O(\epsilon)$. On (J6) the total variation of $t$ itself is $O(|d_N|)$.

The actual inverse $\widehat t(b,\phi)$ solves $b=f_*(\widehat t,\phi)+i\widehat t$, and $m(b,\phi)=b-2i\widehat t$. The estimates persist for these actual inverses on a fixed angular strip. For clarity, on the arc and (J5)–(J6) use complex $t$ disks of radius $N^{-C}$ for a sufficiently large fixed $C$. The explicit powers and exponentials in (J4) give polynomial bounds on the first two derivatives of the reference expression there, independent of the chosen large exponent $C$, since changing the exponent by $O(N^4 N^{-C})$ is harmless. The $L_e$ term and its first two derivatives are $O(e^{-c N})$. The lower bound on $|db/dt|$ and linear dominance on these disks give inverse germs on disks of inverse polynomial radius in $b$ by the analytic inverse theorem or Rouché's theorem. On a smaller disk their perturbations and the first derivatives of those perturbations are $O(e^{-c' N})$ uniformly on the angular strip. Follow the inverses along the given parameter path even at any self-intersection of its image. On the initial real ray use relative disks of radius $c t$ and the uniform flat bounds there. These also justify starting the actual wall identity on the reference ray by a small deformation within the initial sector.

In particular the angularly moving $m$ stays in $D$ and has size and total variation $O(l')$ with the supremum over the angular strip taken inside the length estimate. The angular derivative on a smaller strip has size $O(l')$ by Cauchy estimates. Both factorial bounds of §2 of turn-transfer.md apply. Indeed in an $n$-fold integral, angular contours of radius a fixed strip loss divided by $n$ give total variation of angles bounded independently of $n$. Together with the parameter length bounds this makes the endpoint variation $O(l')$, including during (J6). Straight segments joining successive values stay in the convex $D$. The two ordered length volumes are each at most $(C l')^n/n!$ and absorb the angular cost $(C n^2)^n$ for small $l'$. This is the continuation used for the true $w_z$. The pressure was not evaluated via (J2).


## 5. Continuation of the comparison on the entire detour

At a fixed real angle the actual points on the inverse wall path have $y=b-i\widehat t$, $t=\widehat t$. On the first real ray and the arc one has $y=-t+o(|t|)$ and $\Re t\ge c |t|$. In (J3) the second entry alone then suffices. On (J5)–(J6),
$$
             t=\epsilon(R+iI)+o(\epsilon),\qquad
                                  y=h-t+O(\epsilon^2),
$$
with uniform errors by (J4)–(J5) and the inverse perturbation estimate. For $h=\epsilon(H+i J_0)$ the two entries in (J3), divided by $\epsilon$, are therefore
$$
             H+(2I-J_0)s+o(1),\qquad 2R-H-J_0s+o(1).              \tag{J8}
$$
For each $s\in[-1,1]$ at least one is positive with a uniform margin as follows.

1. On the real $h$ part before (J6), the second is at least $2R-H_0+o(1)$.
2. On the vertical ascent $H=H_0$, if $s\ge0$ the first is at least $H_0+o(1)$, while if $s\le0$ the second is at least $2R-H_0+o(1)$.
3. On the horizontal crossing $J_0=I$, the sum is $2R+o(1)$ independently of $s$. Equivalently, to leading order the imaginary part of $y$ is zero and the entire singular circle has the same strictly positive radial offset.
4. On the descent $H=H_1$, the first is at least $H_1-2I+o(1)=1+o(1)$. On the positive real $h$ part thereafter it is at least $H-2I+o(1)$, comparable to $1+H$ for $H\ge H_1$.

All bounds give (J3) with a fixed $\delta_0>0$ since $|t|+|y|\le C\epsilon(1+H)$ on these pieces. In particular every genuine **complex** point of the detour has a common Green determination. The bound persists on open neighborhoods of the contour points. There is no need to choose between two incompatible values at a switch.

The initial comparison in (J1) is $W(-y,t)$ at the actual positive exposed wall $y=f_*(t,\phi)<0$. Here $(y,t)$ belongs to the reflected side of (J2) and is away from the wall of that representation for $t>0$. Hence the continued density-weighted comparison starts as the reflected field. After the crossing, in particular on the final part near fixed real $y>0$ and small $t$, it is the analytic germ of the direct field $W(y,t)$ because that real side belongs to the direct part of (J2). This last identification follows either by the same Green formula near that real point or by shrinking imaginary parts to zero where the first entry in (J3) alone suffices. Thus (J1) continues as a bilinear determinant with the actual pressure derivative from (T7) and precisely the comparison $Y$ required in (T4). The pressure's nonzero scalar multiplier is needed on the initial real wall only.

## 6. Two orders and conclusion

For clarity the short detour does not add a term to the logarithmic variation. Put $\eta_*=\epsilon^{4/5}$ and stop (J5) at $h=\eta_*$ after (J6). Join to $b=\eta_*$ by the short $O(\epsilon)$ segment and use the real $b$ interval up to a fixed small $y>0$, followed by the final continuation to the point $b_N=y+i t_N$ of the actual inverse wall with real coordinate $y$. On these added segments $db/dh=1+o(1)$ and $df_*/dh=1+o(1)$ in the implicit parametrization, by (J5) for $h$ in relative disks about the real interval above $\eta_*$. In particular the endpoints are defined by analytic inverses, and the direct part of (J3) holds with uniform margin. One obtains
$$
 \begin{split}
         t_N&=c_N+d_N\log y+o(N^{-4}),\\
         m(v,\phi)&=v-2i(c_N+d_N\log v)+o(N^{-4})
                                  \qquad(\eta_*\le v\le y)
 \end{split}                                                       \tag{J9}
$$
with $v$ now the variable of integration in $b$. In fact $h=v+O(\epsilon)$ on the interval and $|d_N|\epsilon/\eta_*=o(N^{-4})$. There is no change of logarithm across (J6).

The initial contour up to $b=\eta_*$ has length and endpoint variation $O(\eta_*)$, and $|m|\le C\eta_*$ there. At fixed free $z$ in the small sector the actual continued characteristic derivative differs from $G$ by $O(\eta_*)$ along this contour, with a fixed strip shrink in (T7). Hence its value at the end is
$$
           G(z)-\tfrac14\int_0^{\eta_*}P((v-z)/(2i))
                               \int_0^z G(s)\,ds\,dv+O(\eta_*^2).
$$
Here replacing $m$ by zero and the integrand by $G$ costs $O(\eta_*^2)$ after integration, and the main term is independent of the contour by holomorphy in $v$ through zero. This equals $H_0(z,\eta_*)+O(\eta_*^2)$ with (T3). Since $\eta_*^2=o(N^{-4})$, neither the detour nor the earlier arc supplies a retained term.

On the remaining real interval use (J9). In detail, the endpoint change is $O(\epsilon)$ uniformly, so the difference of solutions is $O(\epsilon)$ after a strip shrink. On the short endpoint integral from $v$ to $m(v)$ replace its integrand by $A(v)=H_0(v,v)$ at a cost $O(\epsilon^2)$ by the bounded $z$ derivative of $H_0$. The term has sign $+1/4$ after subtraction in (T7), hence gives precisely the forcing $-i P((v-z)/(2i))(c_N+d_N\log v)A(v)/2$ in (T3). Extension of that forcing down to zero costs $O(\epsilon\eta_*)$ by integration of the logarithm. The two-factorial estimate of §4 above inverts the remaining common equation with the errors $o(N^{-4})$. Finally at $z=y-i t_N$ the change from $b=y$ to $b_N$ costs $O(\epsilon^2)$ since the outer and inner segments are both that short. Taylor expansion in $z$ uses $\partial_z H_0(y,y)=A'(y)$. We have proved (T4) for the original (W5), with (J5) and (J9).


For completeness the last contradiction of turn.md uses only (T2)–(T4) and the actual body. If $Y(y,0,\phi)$ vanishes identically on the generator cylinder for a short interval of $y>0$, analyticity along that entire free half-cylinder and the specified plane at infinity force $\lambda=0$. The outgoing expansion at large positive $y$ with transverse Cartesian variables in the disk $r\le a$ is $e^{iKy}y^{-1}$ times a convergent series in $y^{-1}$ there, by the Green formula on a large sphere. The first nonzero coefficient would be harmonic on the transverse disk by the equation and zero on its boundary, impossible. Thus $W=0$. Otherwise $Y_0=Y(y,0,\phi)$ is a nonzero real pair on a dense open set. Using $|c_N|^2=o(|d_N|)$ and extracting the successive constant, $c_N$ and $d_N$ terms of (T4) gives exactly (T5). In the last row subtract $\log y$ times the preceding constant-displacement row. This yields
$$
       [A,\bar A]=0,\qquad [A,H_{\log(v/y)}(y,y)]=0 ,
$$
using realness of $Y_0$ and continuity.

Each real nonzero projection of the true $U$ has finite first transverse order around the rim by the finite boundary order argument used in turn.md, since its incident sinusoid cannot decay at infinity. Its leading harmonic polynomial in the real transverse plane vanishes on $y=-t$. Thus the actual $G$ and $A$ have the scalar leading terms $\gamma_j y^j q(\phi)$ specified in §3 of turn.md, with the coefficient $q$ real analytic and real. For the two-component least order, the last determinant above and $\int_0^1 s^j\log s\,ds=-(j+1)^{-2}$ give $[q,\partial_\phi^2 q]=0$. The constant $[q,\partial_\phi q]$ is zero by $J$ symmetry of $U$. Hence $q$ lies on a fixed real line. A real basis rotation gives component orders $j<n$, both finite. On an interval with both leading coefficients nonzero, $r_*=A_2/A_1$ is real. The imaginary part of the middle equation (T5) divided by $A_1$, using $Y_{02}=r_*Y_{01}$ and the real $Y_t$, gives
$$
         r_*'=\Im\big((H_{1,2}-r_* H_{1,1})/A_1\big)
                                     =O(y^{n-j+1}).
$$
The identity holds first where $Y_{01}\ne0$ and then by continuity. It contradicts $r_*(0)=0$ and the nonzero limit of $r_*/y^{n-j}$. This proves (J1) forces the stated vanishing. For a real shape velocity use the trace $V=-Hq_A$ and the outgoing recovery of (J1) in §1 of turn.md. All components in the proof arise from the actual one prescribed plane, with $K=8$ in these units. No equality in a hidden component was used.

Finally if the two far fields agreed, covariance and Rellich would give $U=U\circ M$ on $E$. Taking $\lambda=1,h=0$ contradicts the assertion just proved. For arbitrary prescribed $k,d$ choose an orthogonal $P$ with $Pe_z=d$, dilate by $s=8/k$ and use $sPA,sPB$. Compose fields with $P^\top X/s$. The incident coefficient is unchanged, the FF4 amplitudes become $sF(P^\top\omega)$, and each physical speed pulls back to the model speed $h_{\rm phys}(sP\,\cdot)/s$ by the shape trace law. The projected normal observation is multiplied by $1/s$, which preserves its zero set. All legal, topological and crossing conditions persist.


Use AGENTS.md to verify the above proof for the statement.