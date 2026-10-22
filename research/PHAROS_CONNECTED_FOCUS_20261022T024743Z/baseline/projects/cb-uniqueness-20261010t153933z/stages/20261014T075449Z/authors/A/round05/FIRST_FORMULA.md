# A05 first complete Green formula

Execution backend: PHAROS. AUTHOR_UNVERIFIED. Zero fact_submit authority.
This is an internal step of one whole comparison, not an accepted lemma.

Use the complete original sources of edce6d1507222d53:
L=Delta+k^2, S=Phi_k*, Phi_k=exp(ik|x|)/(4pi|x|),
mu_i=q_i delta_Gamma_i, W_i=p-S mu_i, LW_i=mu_i.
The field W_i is zero in its own material. By 4cd51a75ed22d09d(6),
W_1-W_2 is compact H^1, including the hidden-fluid difference.

Set P_t(x)=t/[pi^2(t^2+|x|^2)^2], A_t=exp(kt)P_t*, and
R=Re(exp(-i phi)(W_1-W_2)), sigma_R=LR. Let
sigma_I=b_1 delta_Gamma_1-lambda b_2 delta_Gamma_2,
b_i=Im(exp(-i phi)q_i), lambda in {1,-1}. For two real compact
smooth weights a,b supported in the original crossing tube, put
g_a=a sigma_I, g_b=b sigma_I, H_a=S_R g_a, H_b=S_R g_b,
S_R=(Re Phi_k)*, and C_h=2 grad h.grad+Delta h.

The incident-preserving identity, with complete convolution tails, is

    A_t W_i=p-S(A_t mu_i),       L(A_t W_i)=A_t mu_i.

For R_t=A_t R and K_t[h]=[A_t,h]sigma_R, apply this identity BEFORE
weighting. Product differentiation gives

    A_t(h sigma_R)=L(h R_t)-C_h R_t+K_t[h].

Since LS_R=-Id, full distributional Green and the skew in a,b give

 B_t^H := <a sigma_R,S_R P_t(b sigma_I)>
                         -<b sigma_R,S_R P_t(a sigma_I)>
 =exp(-kt){ integral R_t(C_a H_b-C_b H_a)
                         +integral(K_t[a]H_b-K_t[b]H_a) }.       (F1)

The induced wall term is

    -integral_(Gamma_1 union Gamma_2) a b R_t d sigma_I
    +integral_(Gamma_1 union Gamma_2) b a R_t d sigma_I=0.        (F2)

This cancellation uses the COMPLETE equal products. R_t is generally
nonzero on either original wall and on E. No smoothed wall trace is
assigned zero.

The full commutator is the concrete volume density

 K_t[h](x)=exp(kt) sum_(i=1,2) (-1)^(i-1)
     integral_Gamma_i P_t(x-y)(h(y)-h(x))a_i(y)dS_y,
 a_i=Re(exp(-i phi)q_i).                                      (F3)

Outside supp(h), this is A_t(h sigma_R), not zero. In particular the
second integral in (F1) is over all R^3, not only the crossing tube.
For the target Newton-smoothed operator N_t=(-Delta)^(-1)P_t,

 B_epsilon^(1/t)=B_t^H+
   <a sigma_R,(N_t-S_R P_t)(b sigma_I)>
    -<b sigma_R,(N_t-S_R P_t)(a sigma_I)>.                      (F4)

The final term is retained and must be estimated. The evolving whole
proof will establish the convolution/radiation statements, evaluate
the SUM of the full volume, trace, and commutator terms in (F1) at
t=epsilon/c_*, and then execute a separate original-phase constraint.
Neither (F1) nor preservation of p by itself is an opposite bound.
