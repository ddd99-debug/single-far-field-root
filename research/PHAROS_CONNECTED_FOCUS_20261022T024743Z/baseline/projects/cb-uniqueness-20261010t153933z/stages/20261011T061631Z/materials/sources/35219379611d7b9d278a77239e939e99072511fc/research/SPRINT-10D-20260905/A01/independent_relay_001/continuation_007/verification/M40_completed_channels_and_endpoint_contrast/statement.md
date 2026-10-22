# Complete-channel reduction and sign-free completion criterion

Use the actual fixed first-order M33 construction at k=1, d=e_z,
with a<b the first two positive j_1 zeros, xi=a/b, beta=b^2/a,
tau_l=h_l(b)/h_l(a), and nonzero real kappa_R=j_1'(R).
For an entire function F define F#(t)=conj(F(conj(t))),
Im_#F=(F-F#)/(2i), Re_#F=(F+F#)/2, and
Ev F=(F(t)+F(-t))/2. In the output basis P_l', let Pi remove
the l=1 constant, let T have real multipliers Re tau_l, and let
V have the fixed real M35 multipliers nu_l.

Let E_s consist of entire functions bounded by
C exp(A(1+|t|)^(1/s)) for some constants. The complete carrying
M33/M35 formulas supply actual K_R,L_R,P_R in E_1 and standing
comparisons K_R^0,L_R^0,P_R^0 in E_1. Their three differences
are E_3, their standing functions satisfy F#(t)=F(-t), and
(T-V)q_a is E_5 for the actual complete load

    q_R=-[K_R P_R+(1-t^2)K_R# L_R
                 -K_R# P_R#-(1-t^2)K_R L_R#]/(2i kappa_R),
    N=Pi(T q_a-q_b).

The following are the new conclusions.

1. Put

       E_R=K_R-K_R^0,
       H_R=P_R-(1-t^2)L_R#,
       H_R^0=P_R^0-(1-t^2)(L_R^0)#,
       h_R=H_R-H_R^0,
       Z_6=V(K_a^0H_a^0+E_aH_a^0+K_a^0h_a)/kappa_a
                      -(K_b^0H_b^0+E_bH_b^0+K_b^0h_b)/kappa_b,
       Z_3=V(E_a h_a)/kappa_a-E_b h_b/kappa_b.

   Then exactly

       N=-Im_# Pi Z_6+R_N,
       R_N=-Im_# Pi Z_3+Pi(T-V)q_a in E_3.

   Hence N is E_2 if and only if Im_# Pi Z_6 is E_2. Every
   V here acts on an already completed product. If

       Z_4=V(E_aH_a^0+K_a^0h_a)/kappa_a
                            -(E_bH_b^0+K_b^0h_b)/kappa_b,

   then exactly Ev N=-Im_# Ev Pi Z_4+Ev R_N. The standing
   contribution is odd and disappears from the even part. Thus
   the actual potentially large channels number six, or four
   mixed products after taking the even part, modulo the stated
   exact small remainder.

2. Suppose an entire Z has the exact paired-endpoint representation

       Z=e^(-ibt)F+e^(ibt)G+Z_0,

   where F,G have growth bounded by exp(C(1+|t|)^sigma) for a
   sigma<1/2 and Z_0 is E_2. For real-entire r in E_2 put
   M=-Im_# Pi Z+r and A=F-G#. Then M is E_2 if and only if
   A is identically zero. If A is nonzero,

       limsup_(T->infinity) T^-1 log|M(iT)|=b.

   This conclusion needs no eventual sign assumption. The
   corresponding even-part contrast is
   A_ev(t)=[A(t)-A#(-t)]/2; Ev M is E_2 if and only if A_ev=0.
   A single certified nonzero Taylor coefficient of the relevant
   contrast suffices under these exact representation hypotheses.
   For the positive-type conclusion alone, Z_0 may instead obey
   |Z_0(iT)|+|Z_0(-iT)|<=C exp((b-delta)T), delta>0; if the
   contrast vanishes in that weaker setting only smaller type,
   not E_2, follows.

3. Let R be the actual M35 radiation remainder, equivalently for
   this construction any function with the explicit coefficients

       R(t)=i gamma sum_(l>=2)(-i)^l b^(3l)(1+epsilon_l)P_l''(t)
                    /[(2l-3)!!(2l-1)!!(2l+1)!!],
       gamma>0, epsilon_l=O(1/l).

   Let F=e^(-i beta t)R and q_*=Re_#F. For any J>=2 and any
   prescribed real A_l,B_l, 1<=l<=J, define

       q_a^*=q_*+sum_(l=1)^J(A_l-q_*,l)P_l',
       P=sum_(l=1)^J[Re(tau_l)A_l-B_l]P_l',
       q_b^*=T q_a^*-P.

   These real-entire loads have the prescribed first J output
   coefficients and polynomial completed defect Pi P. Nevertheless

       log|q_a^*(iT)|=beta T+(3b/4^(1/3))T^(1/3)+o(T^(1/3)),
       log|q_b^*(iT)|=bT+(3b/4^(1/3))xi^(1/3)T^(1/3)+o(T^(1/3)).

   If B_1=tau_1 A_1, a smooth outgoing isolated m=1 second-order
   field realizes their two required imaginary traces: take
   c_l=p_l/Im(tau_l)-i q_(a,l)^* for l>=2, where p_l is the
   coefficient of P, and use the compatible l=1 imaginary part.
   The real part has finite support and the remaining sequence
   decreases factorially. This is an exact load-level countertest,
   not a construction of the physical first-order field or an
   obstacle pair.

Taking J=84 and A_l,B_l to be the exact finite coefficients of the
actual q_a,q_b matches the entire corresponding v3 numerical evidence,
including the m_77/m_79 sign reversal, while retaining a smooth
central-range model beyond those degrees. The deliberately missing
condition is q_R^*=Q(K_R,L_R,P_R) for the fixed physical first-order
fields and their coefficient-one plane residual. No claim is made
that this condition holds for the model.

All three conclusions have full proofs in COMPLETED_CHANNEL_REDUCTION.md,
using the explicitly listed complete mathematical dependencies. The
actual six/four-channel endpoint representation and its nonzero
completed contrast remain unproved. No actual N nonrange theorem,
nonlinear physical continuation, exact distinct obstacle pair, or
unrestricted fixed-plane uniqueness conclusion is claimed.
