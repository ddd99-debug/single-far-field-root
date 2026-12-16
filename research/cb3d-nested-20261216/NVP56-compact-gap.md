# NVP56-4. The compact gap is also strict at large parameter, but no finite pointwise sign transfer can force it to vanish

Let $\mathscr D_\Delta=\mathscr D_A-\mathscr D_B$ for a genuine strict match, and $\mathscr L=\mathscr D_\Delta'(0+)$. With $Z=\{U=0\}$ in the open shell set
\[
 (a,b,c)=\Im((v,Tv,T^2v)/U)\qquad\text{on }\Omega\setminus Z .
\]
The imaginary part is taken componentwise. From (1) of NVP56-1 and the six tests,
\[
 \mathscr D_\Delta(t)=t\left[\mathscr L+
            2\int_{\Omega\setminus Z} E(U)K(a,b,c)\,dX\right]+\mathcal R(t),
 \qquad |\mathcal R(t)|\le16\int_\Omega E(U)\,dX .
\]
Here $K$ is the nonpositive homogeneous function of NVP56-3. Each integral of $E(U)$ times an absolute ratio is finite by the compact slope bound in NVP56-1, dividing by $t$ and using monotone convergence as $t\to\infty$. For the remainder, $|(t|x|-1)_+-t|x||\le1$ and the sum of the absolute coefficients is 8. In particular
\[
       \lim_{t\to\infty}\mathscr D_\Delta(t)/t
             \ \le\ \mathscr L\ \le\ -W_A-W_B<0 .
\]
The pure experiment cancels the cubic coefficient, leaving genuine room for this negative linear difference.

There is a general obstruction to finding an improved fixed finite polynomial combination by a pointwise sign transfer. Take such a combination $\sum_j c_j M_{P_j}$ with real $c_j$, allowing complex polynomials. Assume its cubic coefficient is zero on the actual nontrivial pure field, and its pointwise positive-part integrand has a fixed sign for every $t>0$ sufficiently far out. The latter means the sign is required for all $t$ at all sufficiently distant points, not merely for bounded $t$. Then the combination is identically zero as a functional, including its wall term.

Indeed at almost every fixed $\mu$ one has $A(\mu)\ne0$ and $1-\mu>0$. Along sequences $R\to\infty$ the phase of $A(\mu)e^{ikR(1-\mu)}$ can be selected arbitrarily. Set $t=\lambda R/|A(\mu)|$ and use the exact leading expansions of NVP56-1. Thus
\[
 H(\mu,\theta,\lambda)=
   \sum_j c_j\left(\lambda|\Im(e^{i\theta}P_j(\mu))|-1\right)_+
\]
has the given sign for all $\lambda>0$ and $\theta$. By (2) of NVP56-1 the cubic coefficient is a fixed positive multiple of
\[
   \int_{\mathbb S^2}|A(\mu)|^3
      \left\langle\int_0^\infty H(\mu,\theta,\lambda)
                               \lambda^{-4}d\lambda\right\rangle_\theta d\omega .
\]
Its vanishing and continuity give $H\equiv0$. Discard zero polynomials and group the rest modulo overall sign. There is a pair $(\mu,\theta)$ for which all the absolute projections are nonzero and distinct between the groups, since each forbidden equality is contained in the vanishing set of a nonzero real analytic projection of $P_i$ or $P_i\pm P_j$. The slope jumps in $\lambda$ now force the summed coefficient of each sign group to vanish. This annihilates the entire original functional.

For the actual six-test detector the sign failure occurs at the actual pure end. In this last formula at $\mu=1/2$, $\theta=\pi/2$, the values for $\lambda=1$ and $3$ are respectively $-1/4$ and $3/2$. If the chosen amplitude vanishes exactly at that angle, use a nearby nonzero angle by continuity. Both signs therefore occur on the genuine field at arbitrarily large radii. This obstruction uses the full single outgoing branch, not a free choice of unphysical interior jets. It does not exclude a nonlocal comparison involving the Helmholtz equation or an infinite family of tests.