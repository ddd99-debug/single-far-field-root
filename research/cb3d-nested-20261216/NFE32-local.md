# NFE32-05. Every open piece of a hypothetical physical shell has irreducible positive loss

Use NFE32-03 and 04 with the true $U_A$ and any nonempty open subset $O$ of its positive-radius fluid meridian. The following infimum is strictly positive:
\[
  \inf_{(\Phi,\psi)}
  \int_O \big[(1-\psi/\rho)E-N\cdot\mathcal R+2k\psi S\big]\,d\rho dz>0 .   \tag{1}
\]
Here even just local Lipschitz fields on $O$ satisfying NFE32-03 (1) are allowed. In particular there are no prescribed end, period, or wall restrictions on these tests. There is no lower bound required on $2k\rho$.

First, $E$, $S$ and $\mathcal R$ are real analytic on the connected positive-radius fluid meridian. Connectedness follows by avoiding the axis along paths in the connected open three-dimensional fluid, then projecting the paths, using axial invariance. The factor $D=E-\delta S$ is not identically zero by the remote expansion. The numerator of
\[
 \mathscr C=\operatorname{curl}(\mathcal R/D)
                     -\Delta(S/D)/(2k)
\]
after multiplication by $D^3$ extends real analytically everywhere on this meridian. By NFE32-04 it is not identically zero either. Choose a relatively compact chart in $O$ with $E>0$, $D$ separated from zero, and $\mathscr C\ne0$ throughout. On this chart let $b=(n,\sigma)=(\mathcal R,S)/E$, $t=(N,-2k\psi)$, $m=1+\delta t_3$. The defect divided by $E$ is $\ell=m-b\cdot t\ge0$.

If $D<0$, then $\sigma>1/\delta$ and the normalized ball vector $t/m$ has third component at most $1/\delta$. The inequality $m\ge1/(1+\delta)$ and uniform separation on the compact chart give a fixed positive pointwise bound, since $\ell\ge m|t/m-b|^2/2$.

If $D>0$, write $\gamma=\inf(1-\delta\sigma)>0$ on the chart. Although $m$ need not be bounded above where $\delta\ge1$, the estimates
\[
 |t-mb|^2\le 2m\ell,\qquad
 \gamma m\le 1+\delta\sqrt{2m\ell}
       \le1+\tfrac12\gamma m+\delta^2\ell/\gamma
\]
give uniform local $L^1$ bounds on $m$ along any hypothetical vanishing-loss sequence. Therefore $t-mb\to0$ locally in $L^1$ by Cauchy–Schwarz. As $m(1-\delta\sigma)=1+\delta(t_3-m\sigma)$, the limiting values of $N$ and $-2k\psi$ are $\mathcal R/D$ and $S/D$. Taking the curl of the gradient $\nabla\Phi=N+J_0\nabla\psi$ gives $\mathscr C=0$ in distributions there, a contradiction. This proves (1).

At a genuine match put $\mathcal Q_A,\mathcal Q_B$ as in NFE32-03. Using the restriction of near-optimal tests on $G_A$ to $G_B$ and to the true open shell, one obtains the strict nested ordering
\[
                     \mathcal Q_A<\mathcal Q_B<C(a).
\]
The positive separation in the first inequality can be taken from any fixed nonempty open $O$ in the shell. The second separation can be taken from any nonempty open $O$ in the common fluid. Both retain the physical differential equation through the continued numerator in (1). Even the strict ordering does not force a comparison of incompatible signs. In particular it does not imply that the upper cost of the smaller body equals the pure endpoint.
