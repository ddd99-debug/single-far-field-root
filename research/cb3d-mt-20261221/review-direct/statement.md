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

**Sharp individual-ray realization at nearly critical wall regularity.** Write
$$
 \psi_m=\arcsin(\cos\lambda_m/\sqrt2),\qquad
 \alpha_m=\pi/(2\psi_m)>2.
$$
For every choice of $\lambda>1$, finite prefix length $N$ and sets $\mathcal J_m$ on the specified respective progressions, the following are equivalent:

1. For every $m$,
$\sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty$.
2. There is a single material in the above converse construction with all its stated properties (including the analytic open exposed side, the real mirror jet, $\mathcal R_\lambda$, the exact doublet and the strict outer arc) for which $\Re\partial_x U(X_j^v)=0$ for **both** $v=0,1$ on all but finitely many $j\in\mathcal J_m$ for each $m$.

The finite omissions are separate for each direction and the starting indices may be arbitrarily large. The reverse implication also holds for just a smooth legal wall with the indicated crossing tangent, visible segments and outer arc readings, allowing endpoint products of the real readings to be merely nonpositive. The construction is by one bounded simultaneous linear return in the auxiliary variables and a nonlinear physical fixed point. There is no general uniform bound on the cost of prescribing arbitrary incompatible endpoint values. No equality of far fields is claimed for the examples.
