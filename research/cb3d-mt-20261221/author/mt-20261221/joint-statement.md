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
