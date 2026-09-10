# Second-order multiple-eigenshell probe

Status: **CANDIDATE, awaiting fresh verification**. The exact statements below are conditional necessary conditions. The numerical findings are **DIAGNOSTIC_ONLY**. The original fixed-plane far-field injectivity problem remains **OPEN**.

Let k=1, d=e_z, p=exp(iz), t=cos(theta), s=sqrt(1-t^2), and let alpha<beta be the first two positive zeros of j_1. Set U_0=j_1(r)s exp(i phi) and I_epsilon=(1-epsilon)U_0+epsilon p. Write q_i=j_1'(r_i), where r_i is alpha or beta. This q_i is a real nonzero scalar; the full radial derivative is q_i s exp(i phi).

Assume a twice differentiable family of two nested smooth zero walls and a common total field has expansions

    r_i(epsilon,t,phi)=r_i+epsilon H_i+epsilon^2 K_i+o(epsilon^2),
    U_epsilon=U_0+epsilon W+epsilon^2 V+o(epsilon^2),

with real smooth H_i,K_i and sufficient smooth dependence to take the indicated boundary traces. Assume W=p-U_0+an outgoing field and V is outgoing and smooth up to r=alpha. These are hypotheses for the particular affine-illumination construction, not a reduction of arbitrary original obstacle pairs to this family.

1. Taylor expansion forces

       W_i=-q_i s exp(i phi)H_i,
       V_i+G_i=-q_i s exp(i phi)K_i,
       G_i=H_i W_r,i-(H_i^2/r_i)q_i s exp(i phi).

   If G_{i,1} is the azimuthal coefficient of exp(i phi), and b_{i,l} is the P_l^1(t) coefficient of -Im G_{i,1}, then the central outgoing coefficient V_1=sum_{l>=1}v_l h_l P_l^1 satisfies

       [ y_l(alpha)  j_l(alpha) ] [ Re v_l ] = [ b_alpha,l ],
       [ y_l(beta)   j_l(beta)  ] [ Im v_l ]   [ b_beta,l  ].

   Convention: h_l=j_l+i y_l and P_l^1=-s P_l'. The determinant is nonzero for every l>=2. The l=1 compatibility is

       beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0.

2. This l=1 compatibility follows automatically from the shell current identity for **every actual smooth first-order W satisfying the first Taylor boundary condition with real H**. It is not a new first-order or second-order obstruction.

3. For the selected first-order ansatz

       W_0=exp(irt)+sum c_l h_l P_l,
       W_2=s^2 E_r(t),    E_r(t)=sum_{l>=2} e_l h_l(r)P_l''(t),
       W_1=-j_1(r)s,

   where all other azimuthal modes vanish, put E_{r,rad}=sum e_l h_l'(r)P_l'' and choose H_-=-s conjugate(E_r)/q_r, H=H_- exp(-i phi)+conjugate(H_-) exp(i phi). If the first-order boundary matching is exact, these are the required real smooth heights. The central second-order forcing is

       F_r(t):=-Im G_{r,1}/s
        =q_r^{-1} Im[(1-t^2) conjugate(E_r) E_{r,rad}+E_r W_{r,0}],

       b_{r,l}=-(2l+1)/(2l(l+1)) integral_{-1}^1
                        (1-t^2) F_r(t) P_l'(t) dt.

   For a finite ansatz, H remains smooth, but W_0 may differ from s^2 conjugate(E_r). Writing that defect as delta_r gives the exact defect identity

       beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
       =(3/4) [ beta^2 integral Im(conjugate(delta_beta) W_{r,0}(beta)) dt
                 -alpha^2 integral Im(conjugate(delta_alpha) W_{r,0}(alpha)) dt ].

4. For l>=2 define

       D_l=y_l(alpha)j_l(beta)-y_l(beta)j_l(alpha),
       R_l=Re(h_l(alpha)conjugate(h_l(beta)))/|h_l(alpha)|^2,
       eta_l=b_beta,l-R_l b_alpha,l,
       A_l=|h_l(alpha)|^2/|D_l|.

   Then the exact outgoing solution of this central modal equation obeys

       Re(v_l h_l(alpha))=-|h_l(alpha)|^2 eta_l/D_l.

   Smoothness requires A_l eta_l to decay faster than every inverse power of l. For approximations b_{i,l}^{(N)} with certified errors epsilon_{i,l}, the exact conditional lower bound is

       |Re(v_l h_l(alpha))|
       >= A_l (|eta_l^{(N)}|-epsilon_beta,l-|R_l|epsilon_alpha,l)_+.

   Uniform errors ||F_i-F_i^(N)||_infinity<=e_i give

       epsilon_{i,l} <= sqrt(2(2l+1)/(3l(l+1))) e_i.

   A further explicit bound from errors in E,E_rad,W_r0 is proved in PROOF.md. No such infinite-system errors have been established here. A large finite list of coefficients, even if rigorous, does not contradict smoothness; a nondecaying unbounded sequence would be needed.

The actual finite computations use the original free-tail construction at N=16,24,32,36 and 480 Decimal digits. N=36 was repeated at 640 digits. All 79 degrees l=2..80 agree at the 45-decimal scientific output precision in the eight audited numerical fields. This is a floating-point consistency result, not an interval enclosure or proof of an infinite solution.
