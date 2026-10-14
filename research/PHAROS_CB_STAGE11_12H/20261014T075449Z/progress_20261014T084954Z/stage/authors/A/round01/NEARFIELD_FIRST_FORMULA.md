# Actual near-field candidate: twist recovers the primitive pairing

Author calculation, 2026-10-14. NOT ACCEPTED; asymptotic remainder audit in progress.
No native call is authorized. This is not the old A06 formal-column Green row.

Use the actual rotated conormals a_i=Re(e^{-i phi}q_i),
b_i=Im(e^{-i phi}q_i), with leading orders n<m, amplitudes alpha>0,
beta!=0, and sigma_j=(-1)^(j/2). Put lambda=-sigma_n sigma_m.
Let chi be a fixed nonnegative even smooth cutoff supported in (-1,1),
equal to one near zero; M_j=int chi(t)t^j dt>0. Cut off in the actual
normal tube by chi_epsilon=chi(sqrt(X^2+Y^2)/epsilon).

For real periodic A,B, define the actual original-source pairing

 B_epsilon(A,B)=sum_{i,l=1}^2 epsilon_i eta_l
   int_Gamma_i int_Gamma_l chi_epsilon(x)chi_epsilon(y)
   [A(s_x)B(s_y)-B(s_x)A(s_y)]
   cos(k|x-y|)/(4pi|x-y|) a_i(x)b_l(y) dS_y dS_x,

where (epsilon_1,epsilon_2)=(1,-1), (eta_1,eta_2)=(1,-lambda).
Both original complete densities occur. The weights vanish on the
complement; no source or wall is varied. For lambda=-1 the imaginary
source is a SUM, and its extra second-wall source must remain.

The leading line dipoles of the two measures are respectively
 e1+sigma_n e2 and e1-sigma_n e2. They are orthogonal. Their s-derivative
pairing is 2 sigma_n tau. The proposed full logarithmic coefficient is

 B_epsilon(A,B)/(epsilon^(n+m+2) log(epsilon_0/epsilon))
   -> alpha beta n m M_n M_m sigma_n/pi
         int_0^L h_n h_m tau (A B'-B A').

Set c=(h_n h_m |tau|)^(-1/2), A=c I_R, B=c J_nm. Then

 limit = -2 alpha beta n m M_n M_m sigma_n sign(tau)/pi
                           * int rho1 R J_nm.

This uses no division by Vstar or a physical source. The remaining work
is to prove the near-diagonal remainder estimate uniformly and to print
the exact compact-source commutator identity. The form is skew in A,B;
its sign is not supplied by radiation positivity or -k^2 Fgap.
