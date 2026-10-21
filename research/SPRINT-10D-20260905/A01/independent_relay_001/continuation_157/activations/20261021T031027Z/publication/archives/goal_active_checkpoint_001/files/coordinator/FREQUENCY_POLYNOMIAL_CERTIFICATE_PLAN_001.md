# Same-route route to the complete parameter box (author research, not a certificate)
The first frozen field remains the point/subbox anchor. Full-box effort can retain the exact same physical K and sources, while making finite coefficients c_s(zeta)=sum_{j=0}^J a_sj zeta^j, with kappa=kappa0+h zeta, kappa0=19737/1600, h=177/1000. This covers all rho*k in the prescribed box. The field p_kappa+sum c_s(zeta)Phi_kappa is still an exact outgoing PDE field at every real zeta; c_s are approximation coefficients, not new physical loadings.
At a boundary point, expand only exp(i h r zeta) through Q for bounding the exact finite field. Define coefficient functions
 H_l(x)=1_{l<=Q} exp(i kappa0 x1)(i h x1)^l/l! + sum_{s,j+q=l} a_sj Phi_kappa0(x-z_s)(i h r_s)^q/q!.
Then the exact full residual differs from sum_l H_l zeta^l by a rigorously explicit tail. With A=sum_{s,j}|a_sj|, source separation D, source distance <=L, |x1|<=R, define E_q(a)=exp(a)a^(q+1)/(q+1)!.
Uniform real-box value tail <= E_Q(hR)+ A/(4pi D) E_Q(hL).
For each chart coordinate u, with |y_u|<=s_max, derivative tail <= s_max*[ kappa0 E_Q(hR)+h E_(Q-1)(hR) + A/(4pi D)*((kappa0+1/D)E_Q(hL)+h E_(Q-1)(hL)) ].
The exact coefficient derivative is
 d_u[Phi_kappa0(i h r)^q/q!] = Phi_kappa0 (d_u r) [i kappa0+(q-1)/r](i h r)^q/q!.
These finite coefficient functions can be evaluated with reused distances/phase and small matrix products, rather than rerunning a whole spatial grid for every kappa sample. Whole-surface interpolation is applied to each H_l, retaining sum of its nodal bounds and analytic remainders. It is essential to preserve cancellations in the coefficient functions; triangle bounds apply only to analytic tails/rounding.
A low-degree J=2 or3 fitted coefficient family is worth a bounded diagnostic after the anchor certificate is secure; if its actual residual is not small, do not presume higher-degree success. Source coordinates remain exact frozen dyadics. Fit coefficients must again be exported exactly. This is a same-method full-box candidate, not accepted physical progress.
