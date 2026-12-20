# A winding test for the entire real derivative

HM author calculation. We keep one physical body throughout both tests. This proof uses a displaced wall tending all the way to an interior line under continuation. Its inverse has many branches. The displacement depending on the logarithm of the line coordinate is essential. Full ODE jets of the physical velocity, even all zero, do not enter the final test.

## 1. The body and theorem

Use wave-body.md, including its dimensionless $K=8$ and actual unit plane. In (W5) only on $S>0$ change the sine to
$$
                    \sin(6(.0005/S)^{1/3}).
                    \tag{W6}
$$
No change at all to the negative room's inner wall, the hidden cap or their common aperture. The exposed pressure must be recalculated for this geometry. The negative-collar proof of rim-wave.md still excludes its actual (5), independently of the rest of the exposed geometry. The proof below takes **no** nonzero lower bound on that failure as input.

The geometry checks of wave-body.md apply. On the positive side use $|Sm_S|\le 1.4/(3e)<.172$ in place of $.11$. For $S\le .1$ use $.8-2.572S-1.103S^2>0$, for $.1\le S\le.4$ use $.8-.172S-1.103S^2>0$, and for $.4\le S\le.8$ the bound $.8+.548S-1.103S^2>0$. All size comparisons and the nonrotation argument there use the same bounds on the values. The body remains $J$ invariant. In particular $r=a$, $x<0$ is an entirely free half-cylinder connected to infinity along each generator. The frequency and directions can be changed back by the real dilation and rotation in ports.md.

Let $U=U_A$, $V$ any true outgoing shape derivative, $W=\lambda U+V$, $\lambda\in\mathbb R$. In fact only the following two conditions besides the equations, smoothness and incidence of $W$ will be used:
$$
 W=W\circ M\ \text{in }E,\qquad
 [W\circ M,q_A]=0\ \text{on the positive exposed collar}.
 \tag{T1}
$$
Here $[h,g]$ is the determinant of the two real components of each complex field, continued bilinearly. The pressure is the **true** one for $U$, and the two fields need no relation away from this collar.

**Theorem.** (T1) forces $W=0$ and $\lambda=0$. Thus for any fixed unit phase, $\lambda\mathcal L+\mathcal L' H=0$ on any visible plane patch forces $\lambda=0,H=0$ for arbitrary real smooth normal velocity on the whole wall. The argument applies to velocities of unlimited bandwidth smooth up to and through the entire rim, with no angular analyticity requirement on $V$. Indeed the projected equality gives evenness by analytic Cauchy uniqueness, the two far-radius sequences for the outgoing difference and Rellich. The derivative trace is $-Hq_A$ by pulling back the Dirichlet problem and differentiating, so its **real** normal multiplier gives (T1), cf. mirror-transfer.md §1. If $V=0$, the pressure is nonzero on a dense set by Cauchy uniqueness, hence $H=0$.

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
for real analytic real $q\not\equiv0$, on real $(y,t)$. In fact the leading part is harmonic in the normal plane by (T2) and zero on $y=-t$. Finiteness follows from finite boundary order on a smooth zero wall as in mirror-full-real.md §6, since no real projection of the true total can vanish identically by the specified plane at infinity. Angular analyticity up to the wall and recovery of the Taylor coefficients in $G$ are justified in the transfer proof. Consequently for the same scalar combination,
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
