Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Prove HF1–8 for a true fixed-envelope graph neighborhood, including HR and the physical inputs of G2 used, the low-regularity uniform estimates, the bump-array conditioning, step and projection estimates and the conditional limiting result. The first spectral statements in G1 are included as notation and context, not claims to review. The hypotheses for the conditional terminal update are not asserted to be attained. No terminal decision claimed.
# Physical flux, motion and the conditioning of simultaneous buried controls

## HF1. Statements

Use HR1 of [flow-resolution.md](flow-resolution.md). Thus we have one fixed envelope $O$, a fixed reference tube for buried velocities on the smooth complete wall of $A$, the singleton incident $e^{iz}$ and a fixed closed small $C^1$ chart ball with the additional uniform $C^2$ bound (HR.1). All constants below use only this low geometry, fixed surfaces and indicated impedance bounds unless a higher order is specified. The physical total $U_h$ denotes that for the individual graph, always in its actual fluid. We first give a motion test using the normal energy flux of a difference of actual fields, then a derivative estimate for the Robin functional. The shorter transfer to a whole collection of controls near the rim is included in HF6.

For two graphs put $d=\|h_1-h_2\|_\infty$, $e=\sqrt{\Phi(h_1)}+\sqrt{\Phi(h_2)}$. If $d>0$ is small, use the closed smooth surface $S$ of the reference height $h_1+2d$ **on the entire wall**. This auxiliary measuring surface encloses both materials. In its exterior use $W=U_{h_1}-U_{h_2}$ and set
$$
 \mathcal Q_S(W)=C_0-
         \frac{\Re\int_S\overline W\,\partial_\nu W}
              {\int_S |W|^2},                                    \tag{HF.1}
$$
where $\nu$ points into that exterior. For a sufficiently large fixed $C_0$ this is defined and at least one. There exist $L,C,c>0$ with
$$
                       e\ge c\, d^L \exp(-C\mathcal Q_S(W)).       \tag{HF.2}
$$
Thus at geometrically small losses, an increment not exponentially small must carry a corresponding large negative normal energy flux per unit squared trace. The test uses two fields **at the same plane**, and no corner mode calculations. For example if $\Phi(h_j)\le C' e^{-c'j}$ and $\mathcal Q_S(U_{h_{j+1}}-U_{h_j})\le a j$ with sufficiently small $a$ on the nonzero increments, these increments are exponentially small in sup norm. If also $\log(2+\|h_j\|_{C^m})=o(j)$ for every fixed $m$, then all the fixed derivative costs of this sequence are summable, by interpolation. The same holds with $\mathcal Q_S=o(j)$. HR5 gives eventual smallness of $d$. The conclusion about a smooth physical limit is then as in HR7.

For the derivative estimate fix one bounded transpose-symmetric impedance $C=R+iH$, $H\ge c_H\,\mathrm{Id}$ as in (1), on the fixed $\Sigma$. Write
$$
             T(h)=(H^{1/2}\gamma v_1,H^{1/2}\gamma v_2),
             \qquad \tau=\|T(h)\|_2=\sqrt{\Phi(h)}
$$
in the real Hilbert space of the two complex traces, using the real part of the usual inner product. Here $v_i$ are the two actual Robin solutions. In the rest of the file constants denoted $C$ with or without subscripts in inequalities are numerical bounds, distinct from the impedance.

For $\Lambda\ge2$ use any finite collection of real smooth controls on the reference buried face, with disjoint supporting patches compact in that open face. Each control is supported on a coordinate disk of radius $r_i\ge\Lambda^{-1}$, $r_i\le r_*$ for small fixed $r_*$, has magnitude at least $c_b>0$ on a concentric disk of fixed smaller relative radius and has $C^m$ bounds $K_m r_i^{-m}$ for the finite orders used. Use a fixed regular atlas. For example use translates and dilates of one smooth compact bump. Let $\mathcal X$ be their real span. One may use a different collection at each update. Put
$$
   B=\Lambda\quad\text{in general},\qquad
   B=\min\big(\Lambda,\,\log(2+\Lambda)+R\Lambda\log(2+R\Lambda)\big)
              \quad\text{for patches within distance } R
                         \text{ of }\Gamma,                       \tag{HF.3}
$$
where the second case assumes $\Lambda^{-1}\le R\le R_*$ with $R_*$ fixed small. The distance here can be on the reference wall. Then for all $\xi\in\mathcal X$ at once
$$
      \|DT(h)[\xi]\|_2
         \ge \left(c_1 \exp(-C_1 B)-C_2\tau\Lambda^2\right)
                                                \|\xi\|_\infty .   \tag{HF.4}
$$
This estimate is for the motion of the **whole** trace pair in the Robin problem in the real graph coordinates. The exponential loss uses the full bandwidth in general, and costs only a fixed power of $\Lambda$ for an array at distance $O(1/\Lambda)$ from the seam. No compactness of higher derivatives of the current graphs is used. The fixed low-order bounds of the bumps suffice in (HF.4).

## HF8. A full nonlinear update and a scalar obstruction left by the projection

Here is a cost implication using a whole finite array at a time. Fix $0\le\beta<1$, $c_*>0$ and choose
$$
                      0<\eta<\min(1/2,1-\beta).
$$
Choose a positive function $\Lambda_{\max}(\tau)\ge2$ with $\log\Lambda_{\max}(\tau)=o(|\log\tau|)$ toward zero. At each positive small state use any array of HF1 with common bump bounds, obeying
$$
        \Lambda\le\Lambda_{\max}(\tau),\qquad
                    C_1 B\le\eta|\log\tau|.                      \tag{HF.18}
$$
Thus away from the seam one can use $\Lambda=\min(\Lambda_{\max}(\tau),a|\log\tau|)$ where $0<a\le\eta/C_1$ for sufficiently small $\tau$. A fixed such multiple of $|\log\tau|$ is permitted if $\Lambda_{\max}$ allows it. In the moving collar $R=O(1/\Lambda)$ one can use every subpower choice up to the selected maximum when $\tau$ is small. By (HF.4) the current map $D=DT(h)|_{\mathcal X}$ is injective with
$$
               \|D\xi\|_2\ge c\,\tau^\eta\|\xi\|_\infty .
$$
Let $P$ be the real orthogonal projection onto its range in the whole real Hilbert space of the two complex traces, and put
$$
             \rho=\frac{\|P T(h)\|_2}{\tau}.
$$
This is a measured alignment using the **actual** solutions and shape derivatives. Choose the unique real $\xi\in\mathcal X$ satisfying
$$
                          D\xi=-P T(h) .
$$
For each fixed $m$,
$$
               \|\xi\|_{C^m}\le C_m\Lambda^m \rho\tau^{1-\eta}.    \tag{HF.19}
$$
With uniform room to keep the chart, use the entire increment. By (HF.17) its recomputed trace differs from $T(h)-P T(h)$ by at most
$$
            C\Lambda^2\rho^2\tau^{2-2\eta}=o(1)\rho^2\tau
$$
uniformly in the choice of array and in $\rho$. Since the projected residual has norm $\tau\sqrt{1-\rho^2}$, the exact nonlinear loss satisfies
$$
                 \Phi(h+\xi)\le (1-\rho^2/2)\Phi(h).              \tag{HF.20}
$$
These statements include arbitrarily small positive $\rho$. The zero projection gives no update.

Suppose the starting state has a fixed positive low-order margin inside the bounds of HR1, and at each positive iterate some admissible array gives
$$
                              \rho\ge c_*\tau^\beta .              \tag{HF.21}
$$
Then for all sufficiently small starting $\tau_0$ depending only on the fixed bounds, margin, parameters and maximum function, the iteration yields a smooth physical match. Here are the details of the bootstrap. Use slightly larger low-order bounds for the estimates, still inside the safe geometry regime. For consecutive steps whose **starting** errors lie in $a/2<\tau\le a$, (HF.20) gives $\sum\rho^2\le8$ by telescoping even when the final step leaves that range. By (HF.21) there can be only finitely many such steps and $\sum\rho\le C a^{-\beta}$. The sum of the $C^m$ costs in that range is therefore at most
$$
            C_m\,a^{1-\eta-\beta}
                   \sup_{a/2<t\le a}\Lambda_{\max}(t)^m.           \tag{HF.22}
$$
These are summable over $a=2^{-j}\tau_0$ for every fixed $m$. For $m\le2$ the bound tends to zero with $\tau_0$. Take the starting threshold so that their total is less than half the low-order margin and the single-step bound (HF.19) fits the remaining half. Inductively the next motion then stays within the larger chart and all estimates apply. This uses no high-order bounds on the current graphs. The limit is smooth in all reference norms. The actual fields and geometry at the limit meet the physical conclusion of HR7. A finite exact zero already gives the same conclusion.

Thus on a ball known to have no smooth completion, a sufficiently small starting state with the indicated low-order margin cannot sustain (HF.21) along this iteration. Even if arrays are chosen adaptively, either its verified projection inequality fails, or one of the stipulated starting hypotheses was absent. The proof gives a uniform nonlinear gain once the projection is large enough. In particular it removes the need to estimate a further singular value of the array or higher norms of future walls by assumption. It does **not** show that (HF.21) is true for the actual residuals on a successful trajectory. Injection and a lower bound on the response of every input do not exclude a residual orthogonal to the entire range. The estimates give no authority to replace (HF.21) by rank or by a finite number of favorable experimental readings.
