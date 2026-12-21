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

**The sharp physical threshold.** At an exposed right-angle mirror crossing with the given tangent, if $\lambda\le1$ and $\mathcal R_\lambda$ holds, then the vanishing of every real fluid-side mirror row
$$
           \partial_t^i\partial_s^j\partial_x\Re U(P)=0\quad(i,j\ge0)
$$
is equivalent to equality of the complete complex far fields of $A,MA$. The forward implication holds for any one fixed real phase.

Conversely there are fixed $b,D>0$ such that, for every $\lambda>1$ and every finite $N$, a **single legal material** exists with all the following properties:
* Its wall and the reflected wall intersect transversely along one smooth seam through $P$, with the specified tangent and right angle at $P$. Their symmetric difference has positive volume, the common exterior is connected, and the connected room $MA\setminus\overline A$ has a Dirichlet eigenvalue at one with multiplicity exactly two in the full real space.
* At $P$ the wall satisfies $\mathcal R_\lambda$, with quadratic Taylor term $c_2 u^2$, $c_2>0$. All the real mirror rows vanish. The actual complex pressure into the fluid is zero at $P$. Its linear term in the wall coordinates is $(c_1+i)u$ with $c_1>1/2$.
* The scheduled directions have a common visible cone up to the outer arc of radius $(D+1)^{-1}$. Both endpoints of every pair $1\le j\le N$ have $\partial_x U(X_j^v)=0$ as **complex** numbers. On the entire outer arc $P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y)$, $0\le\theta\le\pi/12$, the real mirror reading exceeds $1/2$. At an exposed reflected-wall point in $G_A$, $|U|>1/2$. Thus the complete complex far fields differ.

In particular the power of the logarithm under the square root cannot be increased in this one-point implication, even for the true coefficient-one plane wave and the exact chamber doublet. There is no assertion of a uniform construction as $\lambda\downarrow1$ or $N\to\infty$. No general uniqueness result or equal-field counterexample is claimed.

In the above converse construction require in addition that the entire connected open exposed side of the actual wall with $x>0$ be real analytic and contain no planar open patch. Preserve all the stated conclusions including the complex finite prefix and the strict outer arc. Analyticity at the seam is not required. The statement is about the family specified in the three cost9 chapters.

Additionally one can impose the following joint list, on the **same** physical body with the properties just stated. In this extra conclusion the material is obtained by replacing only the high-order return of the exposed-side construction, and the small scales $\delta,r$ are those selected in that construction. Here $\kappa=\delta r>0$, in physical model coordinates $k=1$ throughout. The indices are selected without any further omissions.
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

For some sufficiently large fixed $M_0$ and the fixed small $\kappa$, the selected indices are past the given finite prefix and every one has $\Re\partial_x U(X_{j_i}^v)=0$ for both $v=0,1$. Thus the squared physical distances have divergent sum on every direction, while the separate critical sums have the positive finite limit in (Z2). Unlike the complex conditions on the finite prefix, these simultaneous infinite endpoint conditions concern a fixed real component. The independent nonzero readings still hold. There is no general uniqueness or equal-field claim.
