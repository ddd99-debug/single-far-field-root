Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Use the right-angle one chamber setting with fixed impedance $i\mathrm{Id}$. Prove HW1–5 (phase-level sign in the true interior shape form) and HS1–7 including the limiting arguments on finite-regularity priors, the high-frequency remainder and the step and cost assertions. The chart and physics inputs are included below and must be checked. No HS8 physical application, no realization of indefinite descent and no general uniqueness claim are part of this submission.
# Paid descent from a visible component of the true Robin error

## HS1. Scope and statement

Use the one-room mirror geometry of (R1) with the fixed envelope $O$, incident $e^{iz}$, and two true pressure inputs $g=(g_1,g_2)$. In this proof take the fixed local impedance $C=i\,\mathrm{Id}$ throughout. This is a separate experiment with the same physical zero as the other Robin tests. No decreases of different objectives are added. Write
$$
       v=(v_1,v_2),\quad t=\gamma v,\quad
       \tau^2=\Phi=\|t\|_2^2=-\Im\sum_j\int_\Sigma g_j t_j,
       \qquad b=\partial_\nu v|_I=P+i\tau Q_0                  \tag{HS.1}
$$
at a positive-error state. $\nu$ points out of the room. The pairs $P,Q_0$ are real. All controls will be real smooth graph velocities on a fixed compact **interior** patch of the buried face, at positive distance from $\Sigma$. They need not preserve extra symmetries or a Dirichlet eigenvalue at nonzero losses.

Use the full reference graph chart of HR1 with its safe margins. Impose in addition a fixed sufficiently high finite $C^M$ bound. One can choose $M$ once, independent of the desired smooth motion norm. All arguments below need only finitely many derivatives for the estimated signs, then the chosen velocities are smoothed in the reference chart. In particular the $C^{M-1}$ closure is compact and the real local field estimates hold through the required finite orders there.

Here is the local geometric condition on that chart class. On a buried patch in a slightly larger compact coordinate neighborhood, the real pressure pair $P=p(\cos\theta,\sin\theta)$ has $p>0$ and a regular real phase $\theta$ with a rectangle of level arcs as in HW4 of [flow-phase-wave.md](flow-phase-wave.md). On all arcs of an open interval of the level values require (HW.9). It is sufficient to impose this at each **zero-loss limit** in the closure, allowing the rectangle to depend on the limit, with the patch neighborhood prescribed in advance. Equivalently for the applications below one can arrange a neighborhood on which the test has strict margins. For example it suffices that the relevant arcs have subarcs of length $L>\pi$ on which $|w|^2<1-\pi^2/L^2$ with strict margin, where $w$ is the mixed entry of the second fundamental form between the level tangent and the perpendicular tangent.

Choose any finite list of bounded real linear functionals $\ell_l$ on the pair of complex $L^2(\Sigma)$ spaces, and $\delta>0$. Call a state visible for this list if
$$
                       \max_l|\ell_l(t)|\ge\delta\tau .           \tag{HS.2}
$$
There exist $\tau_*>0$, $c>0$, $A<\infty$ and, for each fixed $r\ge0$, finite $C_r,A_r$ such that at every visible state with $0<\tau\le\tau_*$ and fixed safety margin one can make a smooth reference increment $\xi$, supported in the patch neighborhood, with
$$
 \begin{split}
         \|\xi\|_{C^r}&\le C_r\sqrt\tau\,(1+|\log\tau|)^{A_r},\\
          \Phi_{\rm new}
             &\le\big(1-c(1+|\log\tau|)^{-A}\big)\Phi .            \tag{HS.3}
 \end{split}
$$
This is an actual nonlinear update with the same $O,g,C$. It does not assume a lower bound on any projected shape derivative. Even where all the leading first-order tests and the rank test are nearly degenerate, we use the high-frequency **second** variation and pay for its dissipative term.

In particular from a sufficiently small positive starting state with fixed low-order margin, one can keep paying for the updates until (HS.2) fails or a true zero is reached as a finite state or a smooth limit. In the latter cases the physical conditions give a genuine mirror counterexample. In the former case the cost of reaching a state past this test is itself controlled as in HS7. The result gives no claim that small visible states persist. A trajectory losing visibility at higher and higher frequencies is a remaining case. The geometry test is local on the buried patch and the constants may depend on the full fixed chart and envelope.

