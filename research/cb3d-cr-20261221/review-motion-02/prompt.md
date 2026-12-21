Run_id: 20261221T133928Z_bd08a2f619ef. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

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
. Proof:
# theorem thm:physical_motion_bandwidth

## statement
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

## proof
## G1. Setting and results

Work at \(k=1,d=e_z\). Use the exact incident field \(p=e^{iz}\). Let \(A\) be legal, \(B=MA\), where \(M\) changes just the sign of \(x\). Assume the one-room geometry of Section III of the CR prompt. More explicitly, the connected exterior \(G_A\) is partitioned into the connected open room \(Q=B\setminus\overline A\), the connected unbounded exterior \(E\) of the envelope \(O=\operatorname{int}\overline{A\cup B}\), and their open common face \(\Sigma\). The boundary of \(Q\) consists of \(\Sigma\), the buried face \(I\) and their common smooth closed edge \(\Gamma\). The boundary of \(E\) consists of \(\Sigma,M\Sigma,\Gamma\). The entire smooth wall of \(A\) consists of \(I,M\Sigma,\Gamma\). Both dihedra have interior angle \(\pi/2\) along \(\Gamma\). These subdomains are Lipschitz with smooth faces extending smoothly past the edge. In particular \(\overline\Sigma\cap\partial A=\Gamma\). The room is nonempty and lies in \(x<0\). The room volume alone gives \(|A\triangle B|>0\). All hypotheses on connectedness, smooth embedding and the partition are assumptions to check in any proposed construction.

Write \(L=-\Delta-1\), \(n\) for the normal on \(\Sigma\) pointing from \(Q\) to \(E\). Let \(U=U_A\) be the physical Dirichlet total, \(Z\) the outgoing Dirichlet total of \(O\) with the same incident field. Set
\[
 q=\partial_n Z,\qquad g_1=\Re q,\quad g_2=\Im q,\qquad
 f_A=U|_\Sigma,\qquad U_1=\Re U,\quad U_2=\Im U.
\]
The pressure is taken on the \(E\) side. The operator \(C=R+iH\) on \(L^2(\Sigma)\) is bounded, with \(R,H\) complexifications of real symmetric operators and \(H\ge c\,\mathrm{Id}\), \(c>0\).
Denote by \(v_j\) the solution of
\[
 Lv_j=0\ \text{in }Q,\quad v_j=0\ \text{on } I,\quad
 \partial_n v_j+C t_j=g_j,\quad t_j=v_j|_\Sigma.
\]
Let \(V_{ij}=\int_\Sigma g_i t_j\), \(\Phi=-\Im\operatorname{tr}V\),
\(w=v_1+i v_2,\ f=t_1+i t_2\).

For every fixed ball \(B_R\) containing \(\overline O\) in its interior there is a finite \(K\) such that
\[
 K^{-1}\sqrt{\Phi}\le \|f_A\|_{L^2(\Sigma)}
       \le K\|f\|_{L^2(\Sigma)}\le K^2\sqrt{\Phi},                      \tag{G1}
\]
\[
 \begin{split}
 &\|U-Z\|_{L^2(E\cap B_R)}+\|F_A-F_O\|_{L^\infty(S^2)}
       +\|F_A-F_B\|_{L^\infty(S^2)}+\|U-w\|_{L^2(Q)}
 \\
 &\hspace{12mm}+\sum_{j=1}^2\left(
       \|U_j-v_j\|_{L^2(Q)}+\|\Im v_j\|_{H^1(Q)}\right)
       \le K\sqrt\Phi .                                                \tag{G2}
 \end{split}
\]
Here \(R\) in \(B_R\) denotes a radius and \(F\) uses the coefficient of \(e^{ir}/(4\pi r)\). The quantitative control of both phases requires an estimate in addition to the bound for \(w\).

For the entire real Dirichlet spectral projection \(P_\delta\) of \(-\Delta_Q\) onto \([1-\delta,1+\delta]\), \(0<\delta\le1\), put \(e_j=P_\delta\Re v_j\). Then, with constants independent of \(\delta\),
\[
 \begin{split}
 \|L e_j\|_2&\le K\sqrt{\Phi},\\
 \|U_j-e_j\|_{L^2(Q)}+
 \sup_{\Psi\in H^2(Q),\,\Psi|_I=0,\,\|\Psi\|_{H^2}\le1}
 \left|\int_\Sigma (\gamma\Psi)(g_j-\partial_n e_j)\right|
     &\le K\delta^{-1}\sqrt{\Phi}.                                    \tag{G3}
 \end{split}
\]
Here \(\gamma\) means restriction to \(\Sigma\). We give consequences for physical lower bounds in G6 and G7.

## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).

**Robin inverse.** On \(X_Q=\{u\in H^1(Q):u|_I=0\}\) use the sesquilinear form
\[
 a(u,z)=\int_Q(\nabla u\cdot\nabla\bar z-u\bar z)
        +\int_\Sigma (C\gamma u)\overline{\gamma z}.
\]
The trace into \(L^2\) is compact on this bounded Lipschitz domain, so the form operator is an invertible positive shifted bulk operator plus a compact perturbation. In its kernel the imaginary part forces trace zero on \(\Sigma\). The normal derivative vanishes there too, in the weak sense. Extension by zero across an interior piece of \(\Sigma\) solves the homogeneous equation weakly and is zero on an open set. Thus the kernel is zero. This proves the bounded inverse on the full dual, including at any Dirichlet resonance. In particular \(L^2(\Sigma)\) Robin data give an \(H^1(Q)\) estimate.

**A trace estimate and its transpose.** If \(z\) solves the room Robin problem with datum \(h\in L^2(\Sigma)\), its trace on \(\Sigma\), extended by zero on \(M\Sigma\), belongs to \(H^1(\partial E)\) with norm at most \(K\|h\|_2\). The outgoing and incoming exterior Dirichlet to Neumann maps \(T_+,T_-\), using direction \(n\) into the exterior on \(\Sigma\) and the analogous direction on \(M\Sigma\), satisfy
\[
 \|T_\pm u\|_{L^2(\partial E)}\le K\|u\|_{H^1(\partial E)}.               \tag{G4}
\]
Each is symmetric for the bilinear pairing by the second Green identity and the vanishing of the sphere pairing between two outgoing solutions or two incoming solutions. The same estimate holds for the smooth exterior \(G_A\).

Here is a proof of the regularity needed for these statements. On a bounded patch of the room use a real smooth vector field \(X\) chosen globally so that \(X\cdot N\ge c_0>0\) on \(\Sigma\) and \(X\cdot N\le-c_0\) on \(I\), with \(N\) the outward normal of the room. At the edge take the difference of the two extended unit normals and combine the local choices by a partition of unity. Integrate the divergence of
\[
 X|\nabla z|^2-2\Re\big((X\cdot\nabla\bar z)\nabla z\big).
\]
The volume integral is bounded in absolute value by \(K(\|z\|_{H^1}^2+\|\Delta z\|_2^2)\) by cancellation of the mixed second derivatives. On \(I\) the boundary integrand for zero trace is \(-(X\cdot N)|\partial_N z|^2\). On \(\Sigma\) it is
\[
 (X\cdot N)(|\nabla_\tau z|^2-|\partial_N z|^2)
 -2\Re((X_\tau\cdot\nabla_\tau\bar z)\partial_N z).
\]
Absorbing the cross term bounds the tangential gradient on \(\Sigma\) and the normal derivative on \(I\) in \(L^2\) by \(K(\|z\|_{H^1}+\|\Delta z\|_2+\|\partial_N z\|_{L^2(\Sigma)})\).

For the initially weak solution use \((-\Delta+1)z=2z\) with fixed right side and approximate the Neumann data \(h-C\gamma z\) by smooth functions supported inside \(\Sigma\). The shifted mixed problem is coercive, hence these solutions converge in \(H^1\). Each belongs to \(H^2\) by the reflected homogeneous mixed estimate above near the edge and a smooth local Neumann lift away from it. The divergence identity for \(H^2\) functions is valid by the trace theorem and integration by parts. Each approximating trace on \(\Sigma\) vanishes along \(\Gamma\), since \(H^2\) embeds in continuous functions on this three-dimensional Lipschitz room by Sobolev extension. Thus it admits the asserted \(H^1\) zero extension on \(\partial E\) by the surface trace theorem. The uniform bounds and weak compactness give the claim for \(z\).

In the exterior choose a compactly supported \(X\) with positive dot product against both outward domain normals on the two faces. Use their sum near the edge. Apply the same identity with the opposite sign to bound the unknown normal derivative by the tangential gradient and local bulk norms. First take restrictions of smooth ambient functions for boundary data, subtracting their lifts to obtain \(H^2\) by the Dirichlet estimate. Such restrictions are dense in \(H^1\) on the Lipschitz boundary. Indeed one may localize by ambient smooth cutoffs to Lipschitz graph patches, approximate in the graph base by smooth functions, then extend in the vertical direction with a cutoff equal to one on the relevant graph. The exterior \(H^1\) estimate and weak definition of normal derivative pass the bound to the limit. This proves (G4).



### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. Here is the regularity of the actual pressure needed in this argument. Near the seam use the two smooth signed distances and nearest seam arclength, at a right angle. The symmetric positive weak gradient matrix is identity along the seam. Near each coordinate plane $x_i=0$, $i=1,2$, with $j=3-i$, add to the other coordinates $x_k$ the correction
$$
       -x_i\zeta(x_i/x_j)
             A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
where $A$ denotes that matrix, and the smooth cutoff is one about zero, supported in $(-1/3,1/3)$. The quotient is $O(x_j)$ with bounded derivatives. Thus the corrections have disjoint collars and extend by zero at the edge as $C^{1,1}$ with vanishing first derivatives there: differentiating twice on the support only gives bounded terms. They fix the two sides and give a locally invertible near-identity change. On the plane the derivative in the $k$th row for $k\ne i$ is $e_k^t-(A_{ik}/A_{ii})e_i^t$. Conjugation by that derivative and division by the Jacobian eliminate mixed normal entries. Now reflect $Z$ oddly across both planes, the density evenly and the matrix by reflecting its two indices. Mixed entries vanish at their reflection planes, so the result is Lipschitz and elliptic. The weak equation holds throughout by restricting the doubly odd part of each test, a zero-Dirichlet test on the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. In particular the complete face normal derivatives are in $L^2$ and give Green's formula by the divergence theorem in Lipschitz charts for $H^1$ fluxes, with outward derivative of $E$ on $\Sigma$ equal to $-q$. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.



# Resolving a descending sequence of buried walls from the actual Robin losses

## HR1. A sufficient high-frequency budget and its converse obstruction

This result concerns a single fixed envelope $O$ throughout. It uses the real three-dimensional equations and the true Robin losses at the endpoints. No seam equations, spectral restrictions on the room, slope condition or path between endpoints are assumed. The result pays the higher-order costs of a sequence **if** one obtains small physical losses within the indicated frequency budget. It does not produce that sequence.

Use physical units $k=1$, $p=e^{iz}$ and the one-room mirror setting of the question. Fix a legal smooth starting geometry $A_0,MA_0$. Write the full smooth wall $S_0=\partial A_0$ as the buried face $I_0$, exposed face $M\Sigma$ and common seam $\Gamma$. Use scalar graphs
$$
                P\longmapsto P+h(P)n_0(P),\qquad P\in S_0
$$
in a fixed smooth tube, with $n_0$ pointing into the fluid and $h=0$ on $M\Sigma$. Use only smooth real $h$. Take a sufficiently small fixed closed $C^1$ graph ball inside a larger safe tube of legal graphs with the same envelope, and assume
$$
                            \|h\|_{C^2}\le K.                     \tag{HR.1}
$$
The ball can be chosen before the higher norms. Indeed on a collar of the seam the amplitude is at most the $C^1$ size times distance on the wall to the seam. Transversality bounds from below the distances of the original buried points to the test face and to the reflection plane by positive multiples of that distance. Off the collar the corresponding margins are positive by compactness. Small graphs therefore stay buried on the same side and keep the complete wall embedded. The graph motion extends by a cutoff to a diffeomorphism on the original material and its exterior. It can also be extended bi-Lipschitzly in the room, fixing $\Sigma$. In normal coordinates $(P,t)$ near the rim cut the added displacement off at $|t|$ a small multiple of distance from $P$ to the seam on the buried side, leaving it zero on the other side. Its Lipschitz norm is small by the amplitude bound. The construction extends over the rest of the compact face by a fixed cutoff. Thus the partition and connectedness persist, with a common ball of positive volume in the room. The same geometric statements hold in the $C^1$ closure with the corresponding boundary regularity.

Use impedances as in (1) of the question, bounded in operator norm with a common positive lower bound on the dissipative part. They may be the same at every step. Write $\Phi(h)$ for the actual loss, with the full exterior pressure $g$ for $O$ fixed. In this file $\log$ is natural.

**Summable motion from resolution.** Suppose a sequence in this graph ball satisfies (HR.1) and
$$
            \Phi(h_j)\le C e^{-c j},\qquad c>0,                    \tag{HR.2}
$$
including the case of repeated halving. For each integer $l\ge3$ define
$$
             p_l=\limsup_{j\to\infty}
                       \frac{\log(2+\|h_j\|_{C^l})}{\log(2+j)} .
$$
If
$$
                         \liminf_{l\to\infty} p_l/l<1,             \tag{HR.3}
$$
then for all fixed nonnegative integers $r,N$ one has
$$
             \|h_{j+1}-h_j\|_{C^r}\le C_{r,N}(1+j)^{-N}.           \tag{HR.4}
$$
In particular $\sum_j\|h_{j+1}-h_j\|_{C^r}<\infty$ at each fixed $r\ge0$ by taking $N>1$ in (HR.4). The smooth limit gives a genuine physical mirror match with positive symmetric difference. Starting on a sufficiently late tail makes the total payment in each fixed prescribed finite list of norms arbitrarily small. No finite $C^\infty$ radius is being charged simultaneously.

One instance of (HR.3) is a spatial resolution parameter $\Lambda_j\lesssim (1+j)^\kappa$, $\kappa<1$, with bounds $C_l\Lambda_j^{l-1}$ through each fixed derivative order. Frequencies here are described by derivative bounds, without imposing finite Fourier support. Conversely on a graph ball **without** any genuine smooth completion, an actual sequence satisfying (HR.1) and (HR.2) must have
$$
                         \liminf_{l\to\infty}p_l/l\ \ge\ 1 .       \tag{HR.5}
$$
This necessity concerns the same sequence, including all its higher derivatives. The result does not require $C^\infty$ compactness of the sequence as an input.

Even with only (HR.1), any sequence with $\Phi\to0$ converges in $C^1$ to a single $C^{1,1}$ physical completion in the closure. This completion need not a priori be smooth and cannot on that information alone be claimed as an original counterexample. There is at most one such completion in the closure. In particular if every $C^{1,1}$ completion is excluded, all the losses in this ball have a common positive lower bound.

## HR2. Pair estimate

For two graphs in the stated class put
$$
 d=\|h_1-h_2\|_\infty,\qquad
 e=\sqrt{\Phi(h_1)}+\sqrt{\Phi(h_2)},\qquad U_i=U_{A(h_i)} .
$$
All comparisons use the same reference tube. There are finite $L>0$ and positive constants $C,c$ determined by the low-order bounds and the fixed experiment such that for sufficiently small $e>0$ and $0<r<r_*$,
$$
                  d^L\le C\left(r^{1/2}
                             +r^{-2}\exp(-c r|\log e|)\right).    \tag{HR.6}
$$
There is a higher-order version. For any integer $m\ge1$ and $mr<r_*$,
$$
                  d^L\le C_m\left(
                          r^m M_m+r^{-2}\exp(-c r|\log e|)\right),
                  \qquad
 M_m=1+\sum_i\|U_i\|_{C^m(\text{fixed wall collar on its fluid side})}.
                                                                    \tag{HR.7}
$$
The radius $r_*$ and the exponent $L$ need only the low-order assumptions. The essential linear factor $r$ in the exponent of the propagation term comes from **one common interior ball tangent at each observed point**. A propagation chain all the way to scale $r$ without this construction could change the threshold in (HR.3).

For instance (HR.6) implies $d\le C_\eta|\log e|^{-\eta}$ for every fixed $0<\eta<1/(2L)$ by taking $r=|\log e|^{-2L\eta}$. Thus the graph costs of low-order motion are linked to the actual losses and not to a prescribed speed. We prove the estimates in HR3–HR6 and use (HR.7) for (HR.4) in HR7.

## HR3. From both physical losses to the common fluid

Denote by $Z$ the total field of $O$. Fix a ball $B_*$ in the far exterior. The uniform estimates used first are
$$
 \begin{split}
  \|U_i\|_{H^2(G_{A_i}\cap B_R)}&\le C_R,\\
  \|U_i-Z\|_{L^2(B_*)}&\le C\sqrt{\Phi(h_i)} .                    \tag{HR.8}
 \end{split}
$$
Take $R$ large enough for the wall collars and the fixed bounded paths below. Here is a verification of uniformity at the indicated low orders. The graph class is precompact in $C^1$ with $C^{1,1}$ limits in the same safe ball. The ordinary exterior Dirichlet problem, with the exact outgoing sphere operator on a larger sphere, has a bounded $H^1$ inverse. This uses the mass-shift compactness argument and Rellich uniqueness, as in G2 of [flow-glue.md](flow-glue.md). On the fixed truncation the usual graph extensions give $C^1$-convergent identifications, fixed near the outer sphere. The pulled-back variational operators are norm continuous and invertible also at every limit. Thus the inverse bounds are uniform. The same holds for compactly supported $L^2$ forcing and zero boundary data. Local $H^2$ up to the complete wall is uniform by boundary flattening with uniformly Lipschitz first derivatives. In a flat half box take first tangential difference quotients of the weak equation with nested cutoffs. The coefficient differences divided by the shift are bounded, and the forcing is paired against the opposite difference quotient of the test. Ellipticity gives all second derivatives with a tangential index in $L^2$. The equation solves for the remaining second derivative. Interior regularity and a fixed finite cover give the claim. In particular $U_i$ are uniformly bounded and $1/2$-Hölder up to the wall by extension in these charts and the three-dimensional Sobolev estimate.

For the second line the following part of the gluing estimate suffices. Write $w=v_1+i v_2$ for the complex combination of the two Robin solutions on this room and $t=\gamma w$ on $\Sigma$. The positive imaginary part identity gives $\|t\|_2\le C\sqrt\Phi$. Use the field $Z$ on $E$ and $w$ on $Q$ as a piecewise comparison with $U_i$. Test against the outgoing solution of $(-\Delta-1)\varphi=f$ on $G_{A_i}$ with zero Dirichlet data and $f$ supported on $B_*$. Bilinear Green identities have no outer term for the difference since both outgoing fields have the same symmetric sphere operator. The noncanceling interface data of the piecewise field are its jump $t$ and the sum of its two outward derivatives $-Ct$. The remaining complete physical boundary has zero values. Thus the pairing of $U_i-Z$ with $f$ is bounded by
$$
 \big(\|t\|_2+\|Ct\|_2\big)
               \big(\|\varphi\|_{L^2(\Sigma)}
                      +\|\partial_\nu\varphi\|_{L^2(\Sigma)}\big)
                       \le C\sqrt\Phi\,\|f\|_2.
$$
Here use the uniform $H^2$ estimate and traces, also up to the rim by local extension on the complete wall. The Green identity on the room uses the Robin weak equation. On $E$ use the actual Dirichlet pressure on the two faces as in G2. This proves (HR.8) for varying impedances under the stated bounds.

In particular $U_1-U_2$ is small on the fixed exterior ball. Under $C^1$ graph convergence the physical fields pulled back in the truncation converge in $H^1$, by the same inverse argument. Therefore any $C^1$ limit of graphs with losses tending to zero has total equal to $Z$ on $E$ by (HR.8) and interior analyticity. By mirror symmetry of the fixed envelope and incidence its two far fields agree. This conclusion also applies to $C^{1,1}$ limits.

## HR4. A uniform lower bound on the fluid side of the wall

There are $c_0,r_0,L>0$ such that, for every graph in (HR.1) and its $C^1$ limits and every point $P$ on the resulting complete wall,
$$
   \sup_{G_{A(h)}\cap B(P,r)}|\Re U_{A(h)}|\ge c_0 r^L,
                                      \qquad 0<r<r_0.               \tag{HR.9}
$$
We explain the frequency argument since no uniform bound on any higher wall derivative may be used.

Translate and rotate locally to write the wall as $x_3=H(y)$ with $y\in\mathbb R^2$, $H(0)=0$, $\nabla H(0)=0$, fluid above. The $C^{1,1}$ bounds and radii are uniform. In a smaller patch, using a smooth compactly supported unit-integral mollifier at scale $t$, put $P_t=\eta_t*\nabla H$, $P_0=\nabla H$. For $t\ge0$ the map
$$
            (y,t)\mapsto (y-tP_t(y),\,H(y)+t)
$$
is a uniform $C^{1,1}$ chart with normal last vector on the boundary. Indeed derivatives of order $a\ge1$ of $P_t$ in $y,t$ have size at most $C_a t^{1-a}$ by the Lipschitz bound and cancellation of the differentiated kernels. Also $P_t-P_0=O(t)$. These give the asserted Lipschitz bound of the first chart derivatives and invertibility by closeness to identity on a small patch. Include an additional real variable $\tau$ without change.

The lift $w=e^\tau\Re U_{A(h)}$ is harmonic in physical four-dimensional coordinates. In this half-space chart its equation is $\operatorname{div}(A\nabla w)=0$ with uniformly Lipschitz symmetric positive $A$, $A(0)=1_{\rm mat}$ and no normal-tangential mixed terms on the flat boundary. Its Dirichlet trace there is zero. With $K$ now the half-space in four dimensions, centered radial variable $r$, sphere normal $\nu$, $\mu=\nu\cdot A\nu$ and $T=Ay'/\mu$ for the full four-vector $y'$, use
$$
 D(r)=\int_{K\cap B_r}\nabla w\cdot A\nabla w,\quad
 H_0(r)=\int_{K\cap\partial B_r}\mu w^2,\quad J=A\nabla w\cdot\nu .
$$
The identities (HC.6) of [flow-hardy.md](flow-hardy.md) apply to this half-space cone. For convenience, $D=\int wJ$ on the hemisphere. Differentiating $H_0$ gives $3H_0/r+2D+O(H_0)$ by integrating the tangential error $A\nu-\mu\nu$ by parts on the hemisphere. It has size $O(r)$ and bounded surface divergence. Integrating the divergence of $(\nabla w\cdot A\nabla w)T-2(T\cdot\nabla w)A\nabla w$ gives
$$
                 D'=2D/r+2\int_{K\cap\partial B_r}J^2/\mu+O(D).
$$
The flat wall term vanishes by tangency and the zero trace. These formulas use $T\cdot\nu=r$ and $DT=1_{\rm mat}+O(r)$. They hold for almost every radius with $H^2$ fields and Lipschitz coefficients by integration by parts, or by approximation in $H^2$ and the trace estimates on the flat face and almost every radial slice. All errors have uniform constants. Nontriviality on every open fluid set follows by interior analyticity, connectedness and the real incident component $\cos z$ at infinity. Thus $H_0,D>0$. By Cauchy–Schwarz the frequency $N=rD/H_0$ has $N'\ge-CN$.

To get a uniform starting bound use a fixed small half annulus in these charts. Its $L^2$ mass for $w$ is bounded below uniformly. Otherwise choose converging graphs, wall points and orthonormal frames by compactness. On a smaller interior ball of the limit annulus the charts converge and the fields converge to the physical limit by HR3, contradicting nontriviality. The chart convergence on such a ball follows directly from the local graph convergence and the mollifier formula. Consequently at some radius in this fixed annulus $H_0$ is bounded below. The energy at that radius is bounded above uniformly by HR3, so $N$ is bounded there and hence at every smaller radius. Integrating the identity for $H_0'$ gives $H_0(r)\ge c r^{C'}$. The uniform chart bounds and bounded $\tau$ give (HR.9) after changing the constants and exponent.

## HR5. Comparison on a thin patch and uniqueness in the closure

Write $(y,t)$ for a smooth local reference tube chart, with $y$ coordinates on $S_0$ and $t$ signed normal displacement. Constants below are uniform on a finite cover. Suppose near some $y_0$ the functions $h_1,h_2$ have
$$
          h_1(y_0)-h_2(y_0)=a>0,\qquad
                     |\nabla(h_1-h_2)(y_0)|\le C_0\sqrt a .        \tag{HR.10}
$$
The order can be reversed if needed. For small $a>0$, throughout the patch $|y-y_0|_\infty\le R=c_1\sqrt a$ one then has
$$
       a/2\le h_1-h_2\le 2a,\qquad |\nabla(h_1-h_2)|\le C_2\sqrt a
$$
by the $C^{1,1}$ bound and small fixed $c_1$. In the thin region $h_2(y)<t<h_1(y)$ over this patch the field $U_2$ has zero trace on the lower wall. Let
$$
             E_*=\sup_{|y-y_0|_\infty\le R}|U_2(y,h_1(y))|.
$$
On the central half patch in this region,
$$
                     |U_2|\le C(E_*+e^{-c_2/\sqrt a}).            \tag{HR.11}
$$
Here is a direct barrier. Put $f=t-h_2(y)$ and $B=\cos(f/(2a))\ge\cos 1$. Each of $B$ and
$$
            B\exp\!\left(\zeta(\pm(y_l-y_{0,l})-R)/a\right),
                       \qquad l=1,2 ,
$$
is a positive supersolution for $\Delta+1$, with value of the operator bounded above by $-c a^{-2}$ times the function, for small fixed $\zeta>0$ and small $a$. Indeed physical $|\nabla f|$ is bounded below by a positive constant, and the second derivatives of $f,y_l$ are bounded. The negative term $-|\nabla f|^2/(4a^2)$ after division dominates the terms of sizes $O((\zeta+\zeta^2)/a^2)$ and $O(1/a+1)$. This holds almost everywhere for the $C^{1,1}$ graphs as well. Use $C E_* B$ and a fixed large multiple of the four side terms to dominate both signs of each real component on the boundary by HR3. Comparison follows by testing the positive part of the difference. The zero-boundary Poincaré inequality in $t$ has constant $O(a)$, so the mass term is absorbed. This gives (HR.11).

The central half patch contains the fluid of $A_2$ in a ball of radius $c_3a$ about the lower point at $y_0$, by the Lipschitz bound and the gap. By (HR.9) it follows that
$$
                c_4 a^L\le E_*+e^{-c_2/\sqrt a}.
$$
For all sufficiently small $a$ this gives $a^L\le C E_*$.

We now prove uniqueness in the closure, including the possible $C^{1,1}$ limits. Suppose two graphs have true fields equal to $Z$ on $E$. Then the fields agree on the whole common outside fluid by analyticity. Indeed the outside of the union is the exterior of the larger graph $\max(h_1,h_2)$ in the reference tube and is connected by the same small Lipschitz displacement construction. On any patch with a gap as above $E_*=0$ by continuity on the outer wall. Consequently (HR.10) cannot occur for arbitrarily small $a>0$ with a fixed constant.

If the graphs differ, their difference vanishes on the nonempty open $M\Sigma$. By connectedness there is a boundary point of the interior of its zero set approached by nonzero values and with zero gradient. Near this point there are nonzero values tending to zero where (HR.10) holds after possible interchange. To see this start at any sequence approaching the point with $D=h_1-h_2\ne0$. Write $s=|\nabla D|$ there. If $s^2\le |D|$ there is nothing to show. Otherwise move a distance $s/(2K_1)$ along the unit gradient of $\operatorname{sgn}(D)D$ with the sign fixed at that starting point, where $K_1\ge1$ bounds the gradient Lipschitz constant. The signed value increases by at least $s^2/(4K_1)$ and the gradient at the new point has length at most $3s/2$. Since $s$ tends to zero, these new points converge to the same contact and give (HR.10) with a fixed constant. This contradicts the small-gap bound. Uniqueness follows.

It now follows from HR3 and $C^1$ compactness that $d\to0$ uniformly as $e\to0$ for pairs of graphs. Otherwise two subsequential limits would be distinct completions in the closure. The same argument gives the $C^1$ convergence and the no-completion lower bound asserted in HR1.

## HR6. Reaching the moving wall with a linear exponent

Take $e$ small, so that $d$ is small by HR5. For $d>0$ interchange labels to take a positive maximum $a=d$ of the difference at $y_0$. Then (HR.10) holds with zero gradient. For every point $P=(y,h_1(y))$ of the resulting outer patch there is a ball of **fixed** radius $D>0$ in the common exterior, tangent at $P$, centered at
$$
                           P+D n_1(P).
$$
Here $n_1$ points into the fluid of $A_1$. To verify this, use the two defining functions $f_i=t-h_i(y)$ in the smooth tube chart, positive in their fluids. Their physical gradients have uniform lower bounds and are uniformly Lipschitz. At $P$,
$$
 f_1(P)=0,\qquad f_2(P)\ge d/2,\qquad
                  |\nabla f_1(P)-\nabla f_2(P)|\le C\sqrt d .
$$
For a physical displacement $v$ into the ball one has $n_1(P)\cdot v>|v|^2/(2D)$. Taylor's lower estimate gives
$$
 \begin{split}
    f_1(P+v)&\ge (c/D-C)|v|^2,\\
    f_2(P+v)&\ge d/2+(c/D-C)|v|^2-C\sqrt d\,|v|.
 \end{split}
$$
These are positive by taking $D$ small in terms of the fixed bounds. Use a radius small enough to stay in the chart. The proof uses both the gap and the gradient bound on the whole patch, not smoothness of the maximum graph at a crossing.

The function $W=U_1-U_2$ is homogeneous Helmholtz on the common fluid. The harmonic lift $e^\tau W$ is small in $L^2$ on a fixed four-dimensional ball by (HR.8). At each tangent-ball center with extra coordinate zero the lift has $L^2$ norm bounded by $C e^\sigma$ on a ball of radius $D_1\in(0,D/2)$, with uniform $\sigma>0$. In this expression $e$ is the sum of the two errors from HR2. Indeed reach the center by a finite chain of overlapping interior balls starting at $B_*$. These chains can be taken with uniformly positive clearances and uniformly bounded lengths and number of balls. Otherwise select converging graphs and centers. The limiting center is at distance at least $D$ from the complement of the common fluid and the latter fluid is connected by the maximum graph description. A compact path to the limiting center has positive clearance and supplies a chain for the converging pairs as well. One can use the same path at $\tau=0$ in four dimensions. The three-ball inequality along such a chain follows from log convexity in log radius of the harmonic $L^2$ ball norm. The squared norm is a positive sum of powers by spherical harmonic expansion, giving this convexity by Hölder's inequality. Take each step within a fixed factor of the preceding small ball and interpolate to cover the next one using a fixed larger concentric ball inside the common fluid. The uniform larger-ball bound follows from HR3.

Now interpolate directly between radii $D_1$ and $D$ at that center, with intermediate radius $D-r/2$ and $0<r<D/4$. The exponent for the small norm is
$$
                \frac{\log(D/(D-r/2))}{\log(D/D_1)}
                                      \ge c r .
$$
One may take the outer radius by a limit from below. For every $r\le t\le D/2$ the four-dimensional ball of radius $r/2$ centered at $(P+t n_1(P),0)$ lies inside the intermediate ball. The harmonic mean value estimate therefore gives
$$
          |W(P+t n_1(P))|
                     \le C r^{-2}\exp(-c r|\log e|).              \tag{HR.12}
$$
The norm factor is the reciprocal square root of four-dimensional ball volume. All constants are uniform on the outer patch.

At $P$ itself, $|W(P)|=|U_2(P)|$. The $1/2$-Hölder bound of HR3 and the reading at $t=r$ give (HR.6) by the estimate $d^L\le C E_*$ of HR5. For (HR.7) use the readings at $t=r,2r,\ldots,mr$ on the same normal segment, taking $r_*$ small enough for the fixed collars and $mr<r_*$. The $m$th forward difference starting at zero has magnitude at most $r^m M_m$ by its iterated integral formula. The coefficients on the other $m$ readings have total absolute value at most $2^m$. This proves (HR.7). At $e=0$ the fields agree and $d=0$ by HR5.

## HR7. Summing every fixed derivative order

Under (HR.3) choose $\kappa<1$ strictly larger than the indicated liminf and positive. For arbitrarily large $l$,
$$
                      \|h_j\|_{C^l}\le C_l (1+j)^{\kappa l}.
$$
For each fixed $m\ge3$ interpolate this estimate with the fixed $C^2$ bound, taking $l$ sufficiently large relative to $m$. The exponent is at most $\kappa l(m-2)/(l-2)\le\kappa(m-1)$ for that choice. Here and below one can use the elementary integer derivative interpolation estimate on fixed smooth compact charts. In local coordinates a derivative of order $s$ between orders zero and $p$ is bounded by $C(\delta^{-s}\|f\|_\infty+\delta^{p-s}\|f\|_{C^p})$ by polynomial interpolation over a fixed scaled stencil of size $\delta$ and Taylor's formula. Optimize $\delta$ up to the fixed chart radius and apply to second derivatives for the first interpolation. Thus
$$
                  \|h_j\|_{C^m}\le C'_m(1+j)^{\kappa(m-1)}
                              \qquad (m\ge1).                    \tag{HR.13}
$$
On balls of radii comparable to $(1+j)^{-\kappa}$ the walls after rescaling have all fixed derivative orders bounded uniformly, by (HR.13) in the smooth reference charts. One can center these charts on the actual wall and subtract the constant displacement before scaling. The wave number in the new units is bounded, the boundary values are zero, and the field suprema are bounded by HR3. The ordinary smooth boundary estimates for the homogeneous equation in the scaled charts therefore give $C^m$ field bounds independent of $j$ there. They follow also by differentiating tangentially with nested cutoffs in the flattened equation, using the equation for the remaining normal derivatives and then Sobolev embedding. Use interior estimates where there is a full ball. Returning to original coordinates gives
$$
                 M_m\le C_m (1+j)^{\kappa m}
$$
for the pair of consecutive graphs $h_j,h_{j+1}$.

Choose $\kappa<\beta<1$ and use $r=(1+j)^{-\beta}$ in (HR.7). For each fixed $m$ this is permitted for all sufficiently large $j$. By (HR.2) the right side is at most
$$
           C_m\left((1+j)^{-m(\beta-\kappa)}
               +(1+j)^{2\beta}\exp(-c'(1+j)^{1-\beta})\right).
$$
Since $L$ is fixed and $m$ is arbitrary, the sup-norm increments decay faster than every fixed inverse power of $1+j$. Interpolate with (HR.13) at any higher fixed order to get (HR.4).

The summed increments converge in every $C^r$ on the same full reference wall. The limit is smooth and retains the identically fixed exposed arm and the smooth join. The closed low-order graph ball lies inside the legal regime, so the embedded connected boundaries, material connectivity, connected exteriors, single chamber partition and positive asymmetric volume survive. By HR3 the actual fields of the limit and $O$ agree on $E$. The reflected field is the actual total for the mirror because the same incident plane is invariant under the mirror, and $Z$ is mirror even by uniqueness. Hence the two complete complex far fields agree. This is a conditional consequence of (HR.1)–(HR.3), not an existence result. Without (HR.3) a paid sequence of low-order movements can still lose smoothness. In particular the high-frequency cost of a procedure that obtains the small actual losses cannot be dropped from the verification.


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

## HF2. Transfer of outgoing information using the normal energy

Let $S$ be any one of the complete walls or the enclosing surfaces in HF1. For small fixed $t\ge0$ let $S_t$ be its outward distance surface, and let $D_t$ be the exterior of $S_t$ truncated at a common large sphere. These charts have uniform collars and $C^{1,1}$ bounds. To see this, the walls are precompact $C^1$ graphs with uniformly Lipschitz gradients in a fixed embedded tube. A sufficiently small fixed displacement along the unit normals is injective by the local quadratic tangent-plane deviation bound with uniform constants, and separation outside the local charts. In a local graph the horizontal projection of a small offset has inverse Lipschitz constant bounded by the gradient Lipschitz bound and small offset. The unit normal of the offset at the shifted point is the original one. Thus the new gradients have uniform Lipschitz bounds as well. The surfaces considered here can be taken smooth, even when no higher derivative bound is available.

For a nonzero homogeneous outgoing solution $W$ exterior to $S$, smooth up to it, put
$$
 H_0(t)=\int_{S_t}|W|^2,\qquad
 D(t)=\Re\int_{S_t}\overline W\,\partial_\nu W,\qquad
 N(t)=C_0-D(t)/H_0(t).
$$
All $H_0(t)>0$ by exterior Dirichlet uniqueness. Uniformly on this interval,
$$
    \|W\|_{L^2(D_t)}^2\le C H_0(t),\qquad
    \|\nabla W\|_{L^2(D_t)}^2\le C H_0(t)-D(t).                    \tag{HF.5}
$$
Indeed solve the zero-Dirichlet outgoing problem with arbitrary volume forcing and use the bilinear Green identity as in HR3. The uniform $H^2$ bound on the dual solution near $S_t$ controls its normal derivative in $L^2$. This gives the first estimate. Apply the energy identity and the nonpositive real part of the outer sphere outgoing operator for the second, using G2 of [flow-glue.md](flow-glue.md). Consequently $N\ge1$ for fixed large $C_0$.

With $A=\int_{S_t}|\partial_\nu W|^2$ and $B_1=\int_{S_t}|\nabla_{\rm tan}W|^2$ we have
$$
       H_0'=2D+O(H_0),\qquad D'=A+B_1-H_0,\qquad
                    |A-B_1|\le C N H_0 .                         \tag{HF.6}
$$
The first identity uses bounded mean curvature and the second follows by differentiating the Green energy on the shrinking exterior, including its fixed outer boundary term. For the inequality extend the unit normal as a vector $X$ with bounded first derivatives in the collar and cut it off before the outer sphere. Take the divergence of
$$
      (|\nabla W|^2-|W|^2)X
             -2\Re\big((X\cdot\nabla\overline W)\nabla W\big).
$$
The equation cancels the Hessian and zeroth-order cross terms. The volume bound is $C\|W\|_{H^1(D_t)}^2$, and on the inner boundary the outward normal of $D_t$ is $-\nu$, so the boundary integral is $A-B_1+H_0$. Use (HF.5). All constants are uniform.

By Cauchy–Schwarz $A\ge D^2/H_0$. Therefore $D'\ge 2D^2/H_0-C N H_0$ and differentiating gives $N'\le C N$. Integration yields for a fixed small $t_0>0$
$$
                        H_0(t_0)\ge H_0(0)e^{-C N(0)}.             \tag{HF.7}
$$
For an upper bound on this same surface, use finite chains of harmonic three-ball estimates as in HR6 between a fixed far ball $B_*$ and points at distance $t_0$ from the wall. Uniform clearance follows by compactness and connectedness, as in that proof. Use (HF.5) on a large enough truncation for the whole chain. The lift $e^s W$ in the fourth coordinate $s$ is harmonic. The mean value estimate at the end gives
$$
      H_0(t_0)^{1/2}
           \le C\|W\|_{L^2(B_*)}^{\sigma} H_0(0)^{(1-\sigma)/2}
$$
for a fixed $\sigma>0$. Combining with (HF.7) gives the transfer inequality
$$
          \|W\|_{L^2(B_*)}\ge c e^{-C\mathcal Q_S(W)}
                                              \|W\|_{L^2(S)}.      \tag{HF.8}
$$
For later use, the uniform exterior Dirichlet solution estimate in $H^1$ from $H^{1/2}(S)$ and Green's identity give
$$
        \mathcal Q_S(W)\le C
           \frac{\|W|_S\|_{H^{1/2}(S)}^2}{\|W|_S\|_{L^2(S)}^2}.   \tag{HF.9}
$$
Indeed the normal trace is bounded in $H^{-1/2}$ by the local energy using trace lifts.

## HF3. Boundary scaling and nonvanishing of the physical pressure

At a point $P$ of any original graph wall write
$$
          M(P,r)=\left(r^{-3}
            \int_{G_A\cap B(P,r)}|U_A|^2\right)^{1/2}.
$$
Uniformly for $0<r\le r_*$ one has
$$
       M(P,r)\ge c r^{L_0},\qquad
       M(P,Rr)\le C R^{L_0}M(P,r)
                      \quad (R\ge1,\ Rr\le r_*).                  \tag{HF.10}
$$
This follows from the bounded four-dimensional frequency in HR4, applied also to the imaginary component, nontrivial by the prescribed sine at infinity. More explicitly on each flattened hemisphere $H_0'(r)/H_0(r)$ is at most $C/r$, with a uniform positive lower bound for $H_0$ at a fixed scale in the sense of HR4. Integrating gives a lower power bound and a doubling bound on the surface integrals, hence on the half-ball integrals by radial integration. The charts are uniformly bi-Lipschitz and the extra coordinate has lift $e^\tau$. The integral on a half ball of radius $s$ is therefore at most $Cs$ times the physical integral on $B(P,Cs)$ and at least $cs$ times the one on $B(P,cs)$. Comparing fixed radius factors proves (HF.10) after changing constants.

Consequently along any sequence $r\to0$, the fields
$$
               U_A(P+rX)/M(P,r)
$$
have subsequences converging on bounded patches of the limiting fluid half-space to nonzero harmonic functions vanishing on its plane wall. Use rotations converging along the subsequence if needed. In the scaled coordinates the graph gradients approach those of a plane and their Lipschitz constants tend to zero. Local $H^2$ bounds on the scaled fields follow from (HF.10) by Caccioppoli and the estimates in HR3 up to the zero wall. Flattening locally, compactness gives strong $H^1$ and uniform convergence on smaller closed patches, with normal derivatives converging in $L^2$ on the plane charts by the trace bound on gradients and compactness. Nontriviality follows from the unit $L^2$ normalization over the scaled unit ball. A diagonal limit on the entire half-space has polynomial growth in ball $L^2$ by (HF.10). Its odd reflection is harmonic by the zero trace and reflection in a plane. The resulting entire harmonic function is a polynomial by interior derivative estimates on arbitrarily large balls.

Write $q_A=\partial_\nu U_A$ on its complete wall. On physical wall disks of radius comparable to $r$ about $P$, the scaled pressure $r q_A/M(P,r)$ has uniformly bounded $H^{1/2}$ norm in unit-scale charts, and its $L^2$ norm is bounded below on each fixed smaller concentric disk. The upper estimate is the preceding local $H^2$ bound. Failure of the lower estimate at scales tending to zero would give a nonzero limit with zero Cauchy data on a plane patch, which is impossible. This proves the estimates for all sufficiently small fixed $r_*$ with constants depending on the chosen smaller fraction. The disks may also be images of fixed reference disks since the charts and their inverses have uniform bounds. This controls the pressure even at individual pressure zeros and at the seam.

## HF4. The height difference cannot be hidden immediately outside the walls

We prove
$$
                  \|U_{h_1}-U_{h_2}\|_{L^2(S)}\ge c\,d^L          \tag{HF.11}
$$
for small $d>0$. Choose a point $P_0$ of maximum absolute reference gap. Let $P_i=P_0+h_i(P_0)n_0(P_0)$, $M_*=\max_i M_i(P_i,d)$. It suffices by (HF.10) to show the lower bound $c d^{3/2} M_*$. Otherwise take a sequence $d\to0$ with the trace divided by this quantity tending to zero.

Center at $P_2$ and scale by $d$ dividing both fields by $M_*$. After subselection the two scaled walls are parallel planes in the limit. In fact $\nabla(h_1-h_2)=0$ at $P_0$ and the limiting normals coincide by the uniform chart bounds. The displacement of the centers in scaled units is $\pm n_0(P_0)$, whose projection onto the limiting fluid normal is bounded away from zero. The measuring surface also tends to a parallel plane, strictly farther into the common fluid because its height is $h_1+2d$ with $h_1-h_2=\pm d$ at that point. These assertions use the signed maximum only at the chosen center. The measuring surface is the one in HF1 for either sign.

By HF3 the limiting fields on the half-spaces are harmonic polynomials with zero traces on the respective planes, and at least one is nonzero by normalization. Their difference tends to zero in $L^2$ on any compact ball strictly outside the limiting measuring plane. Indeed (HF.5) for the unscaled difference on the exterior of $S$ bounds the scaled norm by the assumed trace divided by $d^{3/2}M_*$. Thus the polynomials agree identically. A harmonic polynomial vanishing on a plane is odd across it, by uniqueness of the two Cauchy data for reflection. Oddness across two distinct parallel planes implies periodicity under their doubled separation. A polynomial with that period is independent of the normal variable and hence zero by the trace. This contradiction proves (HF.11).

Apply (HF.8) to this same difference and use HR3 on $B_*$. This proves (HF.2). If the flux budget of HF1 holds, then $d^L\le C\exp((-c'/2+Ca)j)$ for all sufficiently late nonzero increments, giving the claimed conclusion. In this argument the auxiliary surface is used only to observe the difference. No change of either scattering problem is made.

## HF5. A true outgoing derivative and a bound on its flux quotient

Let $\xi\in\mathcal X$ be a real graph variation, $q_A$ as above and $n_A$ the fluid normal of the current graph. The Eulerian derivative $W_\xi$ of the individual total is the homogeneous outgoing solution with Dirichlet data
$$
       f_\xi=-(n_A\cdot n_0)\xi q_A \quad\text{on the moving part},
       \qquad f_\xi=0\quad\text{on the rest}.                     \tag{HF.12}
$$
The factors from the reference graph are evaluated at the reference footpoint. This follows by pulling the exterior equation back by the graph variation, differentiating the invertible truncated form and subtracting the material transport. On compact fluid subsets the equation has fixed coefficients. On the zero wall only the normal derivative contributes. The outer sphere is fixed and the incident wave unchanged.

For a bump with amplitude $a_i$ in $\xi$ and center $P_i$ on the actual wall, put $M_i=M(P_i,r_i)$. The estimates in HF3 give
$$
 \|f_\xi\|_{2}^2\ge c\sum_i |a_i|^2 M_i^2,\qquad
 \|f_\xi\|_{H^{1/2}}^2\le C\sum_i r_i^{-1}|a_i|^2 M_i^2 .         \tag{HF.13}
$$
For the first inequality use the lower pressure estimate and the fixed lower bound on the cosine of the normal angle. For the second, on a larger coordinate patch at unit scale multiply the scaled pressure by the scaled bump and the normal cosine. This costs a uniform factor in $H^{1/2}$ by the Lipschitz multiplier estimate. Extend by zero from the enlarged patch, using the fixed separation between the bump support and the patch boundary in scaled coordinates. Scaling back in surface dimension two gives the displayed $r_i^{-1}$ in the squared norm, since the physical pressure scale is $M_i/r_i$. Finally sum using disjoint supports. In the double integral for the fractional seminorm the squared difference at two points is bounded by twice the sum for the individual bumps, as at most two indices are involved. Thus no multiplicative factor counting the number of controls occurs.

Equations (HF.9), (HF.10) and (HF.13) yield for $\xi\ne0$
$$
 \mathcal Q_{\partial A}(W_\xi)\le C\Lambda,\qquad
           \|f_\xi\|_2\ge c\Lambda^{-L_0}\|\xi\|_\infty .
$$
By (HF.8), for a fixed large ball $B_D$ containing $B_*$, the relevant collar neighborhoods and $O$,
$$
       \|W_\xi\|_{L^2(E\cap B_D)}
             \ge c \exp(-C\Lambda)\|\xi\|_\infty .                \tag{HF.14}
$$
Here the polynomial lower factor was absorbed into the exponential. The signed pressure multiplier on the actual wall is essential. In particular a pointwise lower bound on $|q_A|$ has not been assumed.

## HF6. A closer observation for controls near the rim

Suppose all supporting disks are in the indicated $R$ collar. We prove
$$
   D_E:=\|W_\xi\|_{L^2(E\cap B_D)}
       \ge c\sqrt R\,\exp\big(-C R\Lambda\log(2+R\Lambda)\big)
                                                   \|f_\xi\|_2 . \tag{HF.15}
$$
This permits large $\Lambda$ for controls approaching the seam. Write $W=W_\xi$, $f=f_\xi\ne0$ and use exterior normal coordinates $P+s n(P)$ on the current complete wall. By (HF.5) and the quotient bound in HF5,
$$
                  \|\nabla W\|_{L^2(D_0)}\le C\sqrt\Lambda\|f\|_2 .
$$
Thus for $t=c_3/\Lambda$, $t\le s\le2t$, the difference of the trace at distance $s$ and $f$ in the base $L^2$ norm is at most $C\sqrt{s\Lambda}\|f\|_2$ by normal integration and the Jacobian bound. Choose $c_3>0$ sufficiently small. At least a fixed fraction of the squared trace norm remains over the support of $f$ at each such distance. Also $H_0'(s)\le C H_0(s)$ from (HF.5)–(HF.6), so the entire squared trace on any parallel surface within distance $C_4 R$ is at most $C\|f\|_2^2$. Here $C_4$ is any required fixed constant, decreasing $R_*$ as needed.

For detail on the summation over tangent balls take a maximal separated net $P_i$ in the support of $f$ at spacing $\eta\sqrt{Rt}$, with small fixed $\eta$. Let $C_i=P_i+R n(P_i)$, viewed also at extra coordinate zero in four dimensions. The balls $B(C_i,R)$ are in the lifted fluid by uniform wall curvature and reach. For a footpoint $P$ nearest $P_i$, $t\le s\le2t$ and $|\sigma|\le t/4$ one has
$$
             (P+s n(P),\sigma)\in B(C_i,R-c_4 t)
$$
for fixed $c_4>0$. Indeed the squared distance is at most $(R-s)^2+C|P-P_i|^2+\sigma^2$ by the quadratic tangent-plane deviation and Lipschitz normals. Use $t/R\le c_3$ and the net spacing.

For each $i$ there is a ball of radius $c_5 R$ in the lifted $E$ within $C_5 R$ of $C_i$, and a chain with uniformly bounded number of balls and radii comparable to $R$ joining it to $C_i$ inside the lifted fluid. Here one can use coordinates at a nearest rim point with the two orthogonal normals as axes into the exterior quadrant. The base wall is the first coordinate zero to first order and $E$ lies on the positive sides of both faces. The original complete wall of the moving graph has the very same first-order plane at the rim with uniform quadratic remainder. $P_i$ lies within $C R$ of that point, so $C_i$ has first coordinate $R+O(R^2)$. A point at coordinates $(2R,2R)$ along those axes, with other coordinates zero relative to the rim point, has a ball of radius $c_5 R$ in $E$. The straight segment to it from $C_i$ stays a distance at least $c R$ inside the individual fluid by the same quadratic estimates. This proves the asserted chain with uniform constants.

Put $V=e^\sigma W$ for the harmonic lift. Let $E_i$ be its squared $L^2$ norm on the small ball just given in the lifted $E$, and $A_i$ its squared norm in the lifted individual fluid inside $B(C_i,C_6 R)$, with $C_6$ fixed large enough for all the preceding balls. Three-ball interpolation along the chain with the bound $A_i$ reaches a concentric inner ball at $C_i$ of radius $c_6 R$ with a fixed positive exponent on $E_i$. Interpolate from that radius to $R$ at $C_i$, as in HR6. The exponent at $R-c_4 t$ is at least $c_7 t/R$. Since $E_i\le A_i$, the same smaller exponent $\theta=c_7 t/R$ works for every index. Thus
$$
        \int_{B(C_i,R-c_4 t)} |V|^2
                                 \le C E_i^\theta A_i^{1-\theta}.
$$
The enlarged balls have overlap at most $C R/t$ by the separation of the footpoints on a uniformly regular two-dimensional wall. Indeed for each contributing center its footpoint lies within $C R$ of the observation point, and packing at the above spacing gives that count. Integrating first in the extra coordinate of length $O(R)$ and using the parallel-surface bounds on a collar of depth $O(R)$ gives
$$
            \sum A_i\le C R^3\|f\|_2^2/t,\qquad
            \sum E_i\le C R^2 D_E^2/t.
$$
The intermediate balls cover the lifted trace layer described above, whose squared norm is at least $c t^2\|f\|_2^2$. Summing by Hölder's inequality therefore gives
$$
             c(t/R)^3\le
                     \left(\frac{D_E^2}{R\|f\|_2^2}\right)^\theta .
$$
This proves (HF.15). It is important here that the observed $E$ is the actual common exterior and that the trace at depth $s$ is controlled on the supporting patch itself. Combining the estimate with (HF.13) and $R\ge\Lambda^{-1}$ proves (HF.14) with $\Lambda$ in its exponent replaced by the smaller quantity in (HF.3).

## HF7. Passage to the true Robin derivative

Let $p$ now denote an arbitrary $L^2$ volume test supported in $E\cap B_D$, and $\varphi_h$ the zero-boundary outgoing solution on $G_A$ of $(-\Delta-1)\varphi_h=p$. For $t=\gamma v_1+i\gamma v_2$ the bilinear identity used in HR3 expresses
$$
                   \int_E (U_h-Z)p
$$
as a sum of the two interface pairings of $t,Ct$ with $\partial_\nu\varphi_h,\varphi_h$, with signs fixed by the Green identity. In particular the signs have no effect on estimating the derivative. We need the uniform derivative bound
$$
 \|\dot\varphi_h\|_{L^2(\Sigma)}
      +\|\partial_\nu\dot\varphi_h\|_{L^2(\Sigma)}
                   \le C\|\xi\|_{C^2}\|p\|_2.                    \tag{HF.16}
$$

For this bound use a material motion supported away from $E$ and the test surface. A velocity $\xi$ compactly supported on the buried arm admits such an extension $X$ with
$$
               \|X\|_{C^j}\le C\|\xi\|_{C^j},\qquad j=1,2 .
$$
In the reference normal tube of HR1 take $\xi(P)n_0(P)$ multiplied by a smooth cutoff of $(t-h(P))/d_\Gamma(P)$ equal to one at zero with small fixed width. Use smooth inward face distance $d_\Gamma$ near the seam, continued as a small positive bounded scale elsewhere. Differentiate the cutoff explicitly. On its support each derivative costs at most one inverse power of $d_\Gamma$ with the fixed $C^2$ geometry bounds. These powers are absorbed by vanishing at the seam, using $|\nabla^a \xi|\le C\|\xi\|_{C^j}d_\Gamma^{j-a}$ for $a\le j$. The supported displacement stays away from $E$ by the safe chart margins. Extend by zero elsewhere. The map $\mathrm{Id}+\varepsilon X$ gives exactly the reference change $h+\varepsilon\xi$ on the wall. It is the identity near $\Sigma$ for each fixed such $\xi$.

Pull back the dual problem by this motion. Its source is unchanged, including for volume data arbitrarily near $\Sigma$ inside $E$. The material derivative has zero Dirichlet data and the same homogeneous outer condition. Its forcing consists of the divergence of first derivatives of $X$ times the first derivatives of $\varphi_h$ and the differentiated mass term. In $L^2$ this is bounded by $C\|\xi\|_{C^2}\|p\|_2$ using HR3 and the stated extension. Uniform $H^2$ estimates now give (HF.16), since the derivative on $\Sigma$ is the material one. This avoids assuming a uniform extra derivative of the wall to differentiate the physical normal data directly.

The Robin map itself has uniform first and second variation estimates in $C^1$ graph directions in this neighborhood. Indeed the pullback fixes $\Sigma$ and the load, and differentiating the transformed form uses only first spatial derivatives of the motion. The state inverses are uniformly bounded by the $C^1$ compactness of the closures, continuity of the pulled-back forms and uniqueness at every Lipschitz limit. Uniqueness follows from the imaginary-part identity, the open-face zero Cauchy data and connectedness as in (R1). The fixed $C$ is used throughout. The room charts can be chosen with Lipschitz extensions as in HR1, uniformly continuous in $C^1$ height into the Lipschitz norm. For example in the supported extension formula above replace the numerator of the cutoff argument by the reference signed distance $t$ and use $h$ itself for the displacement from zero. On the small $C^1$ ball this is a bi-Lipschitz identification fixing $\Sigma$. Differentiating the inverse by the form identity yields, for small supported $\xi$ with uniform chart margins,
$$
     \|T(h+\xi)-T(h)-DT(h)[\xi]\|_2
                                  \le C\|\xi\|_{C^1}^2 .         \tag{HF.17}
$$
This same estimate holds on a slightly larger closed safe ball with fixed larger low-order bounds.

Differentiating the dual identity and using (HF.16) gives
$$
      \|W_\xi\|_{L^2(E\cap B_D)}\le
             C\left(\|DT(h)[\xi]\|_2+\tau\|\xi\|_{C^2}\right).
$$
Here both $\|t\|_2\le C\tau$ and $\|\dot t\|_2\le C\|DT(h)[\xi]\|_2$ follow from the fixed dissipative bound. The two real input solutions were retained separately on the right. The left side is the physical derivative because all tests are in the fixed exterior. Using HF5–HF6 and $\|\xi\|_{C^2}\le C\Lambda^2\|\xi\|_\infty$ gives (HF.4).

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


Use AGENTS.md to verify the above proof for the statement.