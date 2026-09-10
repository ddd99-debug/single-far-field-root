# Frozen complete explicit source used in this packet

This restates the definitions from the byte-bound staged new/PROOF_NEW.md, N5,N9--N11,N15a,N18,N21. Its source hash is in SOURCE_BINDINGS.json. No parameter is optimized, fitted or varied in the theorem.

Let a<b be the first two positive roots of j_1, alpha=a/b, c=alpha^2, beta=b^2/a, gamma_r=b^2/r and A_r=j_1'(r), r=a,b. The entire functions j_l and radial y_l are fixed by
\[
 j_l(r)=r^l\sum_{v\ge0}\frac{(-r^2/2)^v}{v!(2l+2v+1)!!},\quad
 y_0=-\cos r/r,\quad y_1=-\cos r/r^2-\sin r/r,\quad
 y_{l+1}=(2l+1)y_l/r-y_{l-1}.
\]
Put S_l(w)=i^{-l}P_l(iw), P_l(1)=1. The actual radial source operator is
\[
 \mathcal Q S_l'=Q_l S_l'\quad(l\ge1),\qquad Q_l=y_l(b)/y_l(a),
\]
with every low Q_l retained. At degrees needed below define
\[
 R_l(r)=y_l(r)/y_l(a),\quad \eta_l(r)=j_l(r)/y_l(r),\quad
 \theta_l=\eta_l(a)-\eta_l(b),\quad \theta_l(r)=\eta_l(a)-\eta_l(r),
\]
\[
 s_l=Q_{l+2}-Q_l,\quad \kappa_l=l(l-1)/(2(2l+1)),\quad
 \lambda_l^0(r)=y_l'(r)/y_l(r),\quad \sigma_l^0(r)=1/(r^2y_l(r)^2).
\]
For j>=128, retain exactly
\[
 N_j=j_j(b)-Q_jj_j(a)+j_{j+2}(b)-Q_{j+2}j_{j+2}(a),
\]
\[
 e_j=Q_{j+2}\theta_{j+2}-Q_j\theta_j,\qquad
 B_j=Q_j\theta_jj_j(a)+Q_{j+2}\theta_{j+2}j_{j+2}(a),
\]
\[
 \phi_j^0=N_j/(2s_j),\quad
 \phi_j^1=B_j/(2s_j)+N_je_j/(2s_j^2),\quad
 P_j=2\kappa_jQ_j\theta_j/s_j,\quad
 J_j=-2(\kappa_{j+2}+1)Q_{j+2}\theta_{j+2}/s_j.
\]
J_j is the fixed recurrence coefficient here, not a Bessel function. Set
\[
 u_l^0=-\phi_{l-2}^0-\phi_l^0\quad(l\ge130),\qquad u_l^0=0\quad(l<130),
\]
\[
 v_l^1=-\phi_{l-2}^1-\phi_l^1-P_{l-2}u_{l-2}^0
 +(J_{l-2}-P_l)u_l^0+J_lu_{l+2}^0\quad(l\ge132),
\]
and v_l^1=0 below132. Define U_l^0(r)=R_l(r)u_l^0 for l>=130, zero below130, and V_l^[1](r)=R_l(r)(v_l^1+theta_l(r)u_l^0) for l>=132, zero below132.

For n>=130 let
\[
 D_n^0(r)=\frac{2n+1}{r^2y_n(r)}+
 2(2n+1)\sum_{s\ge1}(-1)^s(\lambda_{n+2s}^0(r)-\lambda_n^0(r))U_{n+2s}^0(r),
\]
and set D_n^0=0 below130. For n>=132 let
\[
 T_n^{[1]}(r)=-2n(n-1)\sigma_n^0U_n^0-(2n+1)j_n(r)\sigma_n^0
 +2(2n+1)\sum_{s\ge1}(-1)^s
 \left[(\lambda_{n+2s}^0-\lambda_n^0)V_{n+2s}^{[1]}
             +(\sigma_{n+2s}^0+\sigma_n^0)U_{n+2s}^0\right],
\]
and set T_n^[1]=0 below132. Every factor in the last formula is evaluated at the same r. Define the complete entire sums U_r=sum U_l^0(r)S_l, D_r=sum D_l^0(r)S_l, V_r^1=sum V_l^[1](r)S_l, T_r^1=sum T_l^[1](r)S_l. These series and all required derivatives converge normally, as proved in PROOF_KERNELS.md.

With Ev f(w)=f(w)+f(-w), the target is exactly
\[
 C_r^1=\operatorname{Ev}\big[(V_r^1)''(-w)D_r(w)-U_r''(w)T_r^1(-w)\big]/A_r,
 \qquad \boxed{\Psi_1=C_b^1-\mathcal Q C_a^1.}
\]
Derivatives are taken before evaluation; the second derivative at -w has no extra minus sign.

For the residual bookkeeping define ell_r=a^2/(br^2(1-c)),
\[
 P_r(w)=\ell_r\gamma_r^2w e^{\gamma_rw},\quad
 \widehat D_a=0,\quad\widehat D_b=-2we^{bw},\quad D_\alpha f=\alpha^2 f(\alpha w),
\]
\[
 L_r^1=\operatorname{Ev}[(V_r^1)''(-w)\widehat D_r(w)-P_r(w)T_r^1(-w)]/A_r,
\]
\[
 E_r^1=\operatorname{Ev}[(V_r^1)''(-w)(D_r-\widehat D_r)(w)
                    -(U_r''-P_r)(w)T_r^1(-w)]/A_r,
\]
\[
 W_1(z)=\frac{-2(V_b^1)''(z)-a^2T_b^1(z)/(b(1-c))}{A_b}
             +\frac{aT_a^1(\alpha z)}{(1-c)A_a},
\]
\[
 M_1(w)=w e^{bw}W_1(-w)-w e^{-bw}W_1(w),\qquad
 R_1=E_b^1-\mathcal Q E_a^1-(\mathcal Q-D_\alpha)L_a^1.
\]
Then Psi1=M1+R1 is literal subtraction and the identities ell_b b^2=a^2/(b(1-c)), alpha^3 ell_a beta^2=a/(1-c). No estimate or approximation replaces Q by D_alpha.

The retained whole E7 envelope, when an actual error E is present, is n!|[w^n]E|<=C b^n(n+1)^D exp(K n^(1/7)) at EVERY n, with finite constants. The new theorem is universal for every E obeying this bound. It does not introduce an unknown recurrence into Psi1 or assume a verifier status for a particular actual solution.
