In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Use a smooth closed seam in the one-room geometry of G1, and $\Phi=-\Im\operatorname{tr}V$. Prove the following actual real-rank and finite-restoration assertions U1–U5 and all their inputs in the attached proof. The assertion does not require existence of an exact matching pair or of any positive sequence tending to such a pair.
# Outgoing flux separates both real quadratures of the reentrant coefficient

This author proof for CR VI uses the intersection field \(Y\) and the coefficient \(a_\psi\) of F1–F5. At an exact match, the earlier complex-span argument for finite lists of edge tests can be upgraded to **full real rank** on an arbitrarily small physical annulus. The proof accounts for the two distinct singular powers in the outgoing dual field and a geometric correction between them. It also gives a nonlinear near-zero restoration estimate. A genuine initial exact pair is not obtained.

## U1. Setup and assertions

Use the one-room geometry at unit frequency with incident \(e^{iz}\), \(D=A\cap MA\), \(G_D\) of angle \(\alpha=3\pi/2\), \(\nu=\pi/\alpha=2/3\). Use signed transverse coordinates \((r,\varphi)\) and seam arclength \(\theta\) of F1, with \(\varphi=0\) on \(I\), \(\varphi=\alpha\) on \(MI\), and \(t=-\log r\). Let \(N\) denote the outward material normal of \(D\). The normal speed \(h\) is on \(I\) and has its reflected copy on \(MI\). The physical wall \(A\) changes only on \(I\). All variations below fix a neighborhood of the seam for each step and keep the exposed envelope fixed.

At any hypothetical exact match there exist an open arc \(J\subset\Gamma\), an integer \(n\ge1\) and smooth complex functions \(G,G_1\) there, with \(|G|\) bounded below by a positive constant, such that
\[
             \partial_N Y|_I
                 =r^n\big(G(\theta)+rG_1(\theta)+O(r^2)\big) .         \tag{U1}
\]
For any \(p\ge1\) and any smooth complex-linearly independent \(\psi_j\) supported compactly in \(J\), \(1\le j\le p\), write \(a=(a_{\psi_j}(Y))_j\). For each sufficiently small \(s>0\) the real derivative \(da\) onto \(\mathbb C^p\simeq\mathbb R^{2p}\) has a right inverse using only real speeds of the form
\[
                   h=\sum_{l=1}^{L} b_l\,H_l(t+\log s,\theta),
   \qquad H_l\in C_c^\infty((0,1)\times J;\mathbb R).
\]
The profiles are independent of \(s\). Thus the physical support is in \(s/e<r<s\), and the coefficients can be taken with
\[
               |b|\le K s^{-n-\nu}|da[h]|,\qquad
            \|h\|_{C^m}\le K_m s^{-n-\nu-m}|da[h]|.                   \tag{U2}
\]
In these inequalities \(h\) is the chosen preimage, not an arbitrary velocity.

For a convergent sequence of positive-error physical states in a compact smooth family with \(\tau=\sqrt\Phi\to0\), the limit is an exact match. Use a fixed continuous coercive impedance prescription on that family, fixed when the exposed envelope is fixed. In corresponding charts choose \(J,p,\psi_j,H_l,n\) from the limit as above. There exist choices \(s\to0\), \(s=\tau^{o(1)}\) along the sequence such that the same rank bound holds at the current states up to a fixed constant. One can restore all \(p\) complex \(a_{\psi_j}=0\) by a single genuine small nonlinear move there, with costs at most \(\tau^{1-o(1)}\) in each fixed \(C^m\) norm, retaining a true error norm at most \(\tau^{1-o(1)}\). This last upper bound is not a claim of decrease. The construction uses a fixed finite list and the constants can depend on that list.

