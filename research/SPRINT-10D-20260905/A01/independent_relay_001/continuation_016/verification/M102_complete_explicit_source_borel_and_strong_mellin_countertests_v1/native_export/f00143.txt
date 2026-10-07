# Exact two-wall telescopes and the rejected differentiation shortcut

Fresh author derivation. These identities are independent checks on the N9--N18 source signs. They are not a surrogate source and are not needed as an extra hypothesis in the Borel candidate.

Use exactly the supplied phi_n=phi_n^0, u_n=u_n^0 and the real P_n,J_n of N9, and put
\[
 A_n=j_n(b)-Q_nj_n(a),\quad
 \psi_n=\phi_n^1+P_nu_n-J_nu_{n+2}\quad(n\ge130).
\]
Then u_l=-phi_{l-2}-phi_l (l>=130) and v_l^1=-psi_{l-2}-psi_l (l>=132). Let
\[
 H_n z=\sum_{s\ge1}(-1)^s z_{n+2s}.
\]
All tails below converge absolutely with factorial decay, so every summation by parts has a vanishing boundary at infinity. For n>=132:
\[
 H_nU^0(a)=\phi_n,\qquad
 H_nU^0(b)=Q_n\phi_n+A_n/2,                           \tag{T1}
\]
\[
 H_nV^{[1]}(a)=\psi_n,\qquad
 H_nV^{[1]}(b)=Q_n\psi_n+Q_n\theta_n
             \left(j_n(a)/2+2\kappa_nu_n-\phi_n\right).             \tag{T2}
\]

Proof of T1. The inner identity telescopes immediately. The exact summation-by-parts formula is
\[
 H_n\{q_l[-f_{l-2}-f_l]\}
 =q_nf_n+\sum_{t\ge0}(-1)^t(q_{n+2t+2}-q_{n+2t})f_{n+2t}.
\]
For q=Q,f=phi, the sum is one half the alternating sum of N_j=A_j+A_{j+2}, which equals A_n. This retains the prescribed plane-wave contribution.

Proof of T2. At a it is again a telescope. At b the same formula for Qv and Qtheta u gives the boundary Q_n psi_n+Q_n theta_n phi_n and the alternating sum of s_j psi_j+e_j phi_j. N9 gives EXACTLY
\[
 s_j\psi_j+e_j\phi_j
 =B_j/2+2e_j\phi_j+2\kappa_jQ_j\theta_ju_j
                       +2(\kappa_{j+2}+1)Q_{j+2}\theta_{j+2}u_{j+2}.
\]
The plus sign of N_j e_j/(2s_j^2) in phi1 is necessary for the factor TWO on e_j phi_j. Summing the last pair gives 2kappa_n Q_n theta_n u_n-2H_n(Qtheta u). Insert H_n(Qtheta u)=Q_n theta_n phi_n+sum_t(-1)^t e_j phi_j: every infinite e phi sum cancels. Finally B_j is the adjacent sum of Q_j theta_j j_j(a), so its alternating sum is Q_n theta_n j_n(a). The stated T2 follows. No theta, neighbor or recurrence term has been left out.

For an operator check let K=(1+w^2)D_w^2. The rotated Legendre identity gives
\[
 [KZ]_n=n(n-1)Z_n-2(2n+1)H_nZ.                     \tag{T3}
\]
Here brackets denote S_n coefficients. In particular, with F_r=K U_r+e^{rw}, G_r=K V_r^1, the high-degree identities are
\[
 [F_b]_n=Q_n[F_a]_n,\qquad
 [G_b]_n=Q_n[G_a]_n-Q_n\theta_n[F_a]_n\quad(n\ge132).             \tag{T4}
\]
The opposite signs of the phase transport of U,V and of F,G are genuine; replacing either by a common positive phase would be incorrect. The identity e^{rw}=sum_n(2n+1)j_n(r)S_n(w) follows by the Legendre Rodrigues formula and integration by parts, or by comparing its complete j-series with the coefficients of e^{rw}.

These are identities with exact finite defects, not a deletion of heads. For example, define Q_0 diagonally on S_n, n>=0, with its actual Q_n. Then F_b-Q_0F_a is the actual polynomial obtained by taking its S_n coefficients for 0<=n<132. Similarly define the all-degree finite expression qtheta_n=y_n(b)j_n(a)/y_n(a)^2-j_n(b)/y_n(a); it agrees with Q_n theta_n in high degrees and involves no division by y_n(b). The difference G_b-Q_0G_a+(qtheta)_0 F_a is its actual polynomial of degree below132. Every coefficient is fixed by N9--N18 and T3. Neither polynomial is assigned freely or set to zero. This auxiliary Q_0 is distinguished from the source's Q acting on S_l'; the Borel proof uses the latter throughout.

The full commutator can also be retained as an operator expression. Let Lambda and Sigma be diagonal lambda_n^0 and sigma_n^0 on S_n for n>=130, zero on the remaining degrees, and let Pi_m project onto degrees >=m. Then N5 and N15a are exactly
\[
 D_r=\Pi_{130}\left([\Lambda,K]U_r+\sum_{n\ge130}\frac{2n+1}{r^2y_n(r)}S_n\right),
\]
\[
 T_r^1=\Pi_{132}\left([\Lambda,K]V_r^1-\{\Sigma,K\}U_r-\Sigma e^{rw}\right).        \tag{T5}
\]
T3 proves both formulas by direct multiplication; the projections reproduce, rather than change, the stipulated zero spectral heads. Thus the complete commutator is still present. There is no unsolved recurrence hidden in T5.

## Failed route and concrete counterattack

It was tempting to differentiate T1 or T2 with respect to the wall radius to obtain T5 without a commutator. This is invalid: T1--T2 are two endpoint identities for coefficients depending on BOTH fixed radii. They are not radial identities on the intervening interval with the coefficients held fixed. Adding (r-a)(r-b)g(r) to any proposed interpolation preserves both endpoint values but changes the derivatives at a and b whenever g does not vanish there. This is a counterexample to the logical inference, not a new allowed radial source.

At the actual inner radius a, summation by parts instead gives the honest identity
\[
 \sum_{s\ge1}(-1)^s(\lambda_{n+2s}^0-\lambda_n^0)U_{n+2s}^0
 =\sum_{t\ge0}(-1)^t(\lambda_{n+2t+2}^0-\lambda_{n+2t}^0)\phi_{n+2t}.
\]
Its right side is still a full nonconstant-weight tail. The Borel candidate handles it through uniform kernel closure, not a fictitious differentiated endpoint equality.

## Exact tests and limits

owned_checks_v2.py and v3 check T1--T2 by 64 exact Fraction identities on fixed finite synthetic arrays obeying the displayed defining algebra. They also test T2 at the actual Bessel coefficients for n=132,133,160 using 180-digit Decimal arithmetic and a finite tail ending at degree676. Those actual tests are numerical diagnostics, not certificates. All stdout/stderr, the mpmath import failure, source versions and adaptations are retained. The infinite proofs of T1--T5 are the algebra above.
