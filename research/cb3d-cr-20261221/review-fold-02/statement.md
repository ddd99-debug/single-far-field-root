In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
In ancillary estimates throughout G2 take the auxiliary operator $C=i\,\mathrm{Id}$ on $L^2(\Sigma)$. Prove FT for the actual circular mirror problem. Check the complete inputs needed, including RF and L1, the geodesic bound AG2 and finite-order Taylor comparison used in FT from AG, and the DP3 finite order argument applied to an individual smooth physical wall. In particular check all continuation across meridian folds, finite or infinite angular rank deductions and use of the axis. The confocal or rotational hypotheses used for separate applications of AG are not inputs for FT. No claim of general uniqueness is asserted.
# Every divergent family of tilted sections must have infinite angular rank

## FT1. Statement

Use the physical one-room circular mirror geometry of CP1 with the specified incident wave and no hidden common fluid. Work on the positive exposed face of $A$ with axis $x$ and $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. In this chapter $\lambda>0$ is **any fixed number**. Set
$$
            v=x+\lambda(\rho-b).
$$
Near the seam the positive face has a smooth chart
$$
            \rho=R(v,\theta),\qquad R(0,\theta)=b,\quad v>0 .     \tag{FT1}
$$
Indeed $\rho=b+x+O(x^2)$ uniformly in angle. For $\lambda=1$ this is the graph of the question with $v=\sqrt2\,u$ and $R=b+u/\sqrt2+H_A(u,\theta)/\sqrt2$.

**Theorem FT.** Suppose there is a physical mirror match. Choose any closed angular interval $J$ with nonempty interior, and any finite-dimensional space $V$ of continuous angular functions on $J$, real or complex. Then for the actual sections
$$
                 \Delta(v)=\operatorname{dist}_{C(J)}
                                     (R(v,\cdot)|_J,V)
$$
there exist $v_0,C>0$ such that the following hold.

1. For distinct $v_i\in(0,v_0)$ and positive integers $m_i$ with
$$
                  \partial_v^j R(v_i,\cdot)|_J\in V
                           \quad (0\le j<m_i)
$$
one has $\sum_i m_i v_i\le C$.
2. For $0<r<v_0/2$,
$$
               \int_r^{2r}\log^+\!\frac1{\Delta(v)}\,dv\le C ,
         \qquad
                 \sup_{r\le v\le2r}\Delta(v)\ge e^{-C/r}.        \tag{FT2}
$$
Here $\log^+$ is the positive part of the logarithm and the log integrand is $+\infty$ at zero distance.

In particular, if $v_i\downarrow0$ and $\sum_i v_i=\infty$, the actual angular functions of those sections span an infinite-dimensional space even when restricted to an arbitrary fixed open arc. The conclusion applies directly to $H_A$ at $\lambda=1$, by adding the constants to $V$. It excludes a representation by **any finite collection of angular shapes**, even one required only on that sequence and that arc. The shapes need not be trigonometric polynomials or analytic. The corresponding exclusion for an open two-variable patch follows below without any radial density assumption.

The proof combines a real geodesic estimate on the actual field with a global use of boundedness at the axis. In particular we do not assume that the coordinates $(v,\theta)$ remain regular on the whole face or that the surface is star-shaped or convex. The strict positivity of $\lambda$ is used. The case $\lambda=0$ is not claimed.

