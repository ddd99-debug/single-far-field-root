# Incident-preserving smoothing and the complete radial Green consumer

Stage 20261014T075449Z, author A, controlled round05.
Execution backend: PHAROS. AUTHOR_UNVERIFIED throughout this manuscript.
ZERO fact_submit; no independent review or acceptance is asserted.

Fix k>0 and d in S^2 before two original CB obstacles D_i. Each material
is nonempty, bounded and path connected; each entire boundary Gamma_i
is connected, compact, one-sided, embedded and C-infinity; each own
exterior G_i=R^3 minus closure(D_i) is connected. The original fields
U_i=p+s_i, p(x)=exp(ik d.x) with coefficient one, solve
(Delta+k^2)U_i=0 in G_i, vanish on all Gamma_i, and s_i are outgoing.
Assume their complete complex FF4 far fields are equal. Equality of
fields is used only in the unbounded common component E. Write
L=Delta+k^2, q_i=partial_nu_i U_i with the material-outward normal,
mu_i=q_i delta_Gamma_i, and W_i for the zero extension through D_i.
The accepted complete source convention is edce6d1507222d53(1):

    W_i=p-S mu_i, LW_i=mu_i, S=Phi_k*, Phi_k=e^(ik|x|)/(4pi|x|).

The compact relative-field statement, including every hidden fluid,
is 4cd51a75ed22d09d(6).

For the local comparison retain the EXACT exposed orthogonal loop,
frame, original wall graphs, nowhere-zero twist, full D0 and P=0
hypotheses of ca96da6a801f83a9 and aa913544e84338bb. Explicitly,
s is arclength modulo L_c, T=gamma'=nu_1 cross nu_2, e_1=nu_2,
e_2=nu_1, and

 T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1,
 Gamma_1:(X,Y)=(t,f_1(s,t)), Gamma_2:(X,Y)=(-f_2(s,t),t).

Every actual coefficient f_(i,r)=[t^r]f_i is retained. Set
a_g=f_(1,2), e_g=f_(2,2), u=(f_(1,3)+f_(2,3))/tau,
psi(s)=integral_0^s u, w=exp(2psi), rho_j=w^j/tau and
h_j=sqrt(|tau(0)|/|tau(s)|)exp(-(j+1)psi). In particular psi(L_c)=0.
The two actual phases have distinct positive even orders n<m and,
after one fixed unit rotation exp(-i phi), leading amplitudes
alpha h_n, beta h_m, alpha>0 and beta real nonzero. This is the
accepted actual-field entrance, not an assumption on arbitrary jets.

On both COMPLETE walls put a_i=Re(exp(-i phi)q_i),
b_i=Im(exp(-i phi)q_i), sigma_j=(-1)^(j/2), lambda=-sigma_n sigma_m,
N=n+m, sigma_R=a_1 delta_Gamma1-a_2 delta_Gamma2 and
sigma_I=b_1 delta_Gamma1-lambda b_2 delta_Gamma2. Write
R=Re(exp(-i phi)(W_1-W_2)) and
Z=Im(exp(-i phi)W_1)-lambda Im(exp(-i phi)W_2), so LR=sigma_R,
LZ=sigma_I. Z is not assigned compact support when lambda=-1.

Let chi be a fixed even nonnegative compact smooth function, equal
to one near zero, and A,B real smooth periodic functions. In a small
original tube let r=sqrt(X^2+Y^2), a=chi(r/epsilon)A(s),
b=chi(r/epsilon)B(s); extend these smoothly by zero. Define
f_h=h sigma_R, g_h=h sigma_I for h=a,b and

 B_epsilon=<f_a,S_R g_b>-<f_b,S_R g_a>, S_R=(Re Phi_k)*,
 P_t(x)=t/[pi^2(t^2+|x|^2)^2], A_t=exp(kt)P_t*,
 N_t=(-Delta)^(-1)P_t*,
 B_epsilon^(1/t)=<f_a,N_t g_b>-<f_b,N_t g_a>.

All source pairings are real bilinear distributional dualities.
Put M_j=integral_R chi(v)v^j dv, c_n=alpha n M_n h_n,
c_m=beta m M_m h_m, Omega=A B'-B A', and

    ell_AB=(sigma_n/pi) integral_0^L_c c_n c_m tau Omega ds.

The following is the outcome derived in the proof, at author status.

1. The convolutions are defined absolutely where used and
   A_t p=p, A_t W_i=p-S(A_t mu_i), L(A_t W_i)=A_t mu_i.
   The source A_t mu_i is smooth with a full O(t|x|^-4) tail.
   The smoothed scattered field has the SAME FF4 far field and is
   outgoing, by the explicit radial correction in Proof Section 2.
   It is inhomogeneous in material and fluid and has nonzero original
   wall traces in general. All original fluid pieces are specified.

2. Set R_t=A_t R, C_h=2 grad h.grad+Delta h,
   H_h=S_R g_h and K_t[h]=[A_t,h]sigma_R. The full Green comparison is

 B_epsilon^(1/t)=exp(-kt)(V_t+C_t)+D_t^skew,
 V_t=integral R_t(C_a H_b-C_b H_a),
 C_t=integral(K_t[a]H_b-K_t[b]H_a),
 D_t^skew=<f_a,(N_t-S_R P_t)g_b>-<f_b,(N_t-S_R P_t)g_a>.

   C_t includes the entire outside-tube tail. The induced original
   wall terms cancel as the two equal products ab R_t sigma_I;
   neither trace is set to zero. The alternative imaginary-source
   expansion keeps both [P_t,h] commutators, the original plane,
   its full S_I correction, and the lambda=-1 SUM column.

3. For a fixed sufficiently small c_*>0 and t=epsilon/c_*,

 D_t^skew=O(epsilon^(N+2)),
 exp(-kt)(V_t+C_t)=epsilon^(N+2)ell_AB log(1/epsilon)
                                      +O(epsilon^(N+2)),
 B_epsilon-B_epsilon^(1/t)=O(epsilon^(N+2)).

   The proof identifies the exact cancellation C_t=C_t^loc-V_t.
   Its fully specified C_t^loc is the localized original-source
   double integral (5.2), not an unspecified response. Its two
   cross-wall blocks carry the log coefficient, one half each.
   The same-wall logarithms cancel. Thus this complete smoothing
   implementation supplies no additional bound eliminating ell_AB.
   This is not a refutation of a possible independent physical bound.

4. A distinct original-field test uses each of the two real phases
   P^[j]=(1-xX-yY)^(1/2)Re/Im(exp(-i phi)U)/amplitude,
   j=n,m, and its radial Euler derivative E_r P^[j]=r partial_r P^[j].
   These are mathematical tests on the original exposed common fluid.
   With eta_j=rho_3/(j^2 h_j^2), its complete moving-wall Green
   coefficient at degree 2j+8 is the finite expression Xi_j in
   (9.5). Cap, both wall fluxes, the entire inhomogeneous Euler
   source, and eta_j' are included. All its lower quantities are
   defined by the full finite recursion in Section 8.
   For periodic provisional lower states with actual constants,

              Xi_j=-8 G(j),
              G(j)=integral rho_3 E_j^(3)/j.

   For the actual fields Xi_n=Xi_m=G(n)=G(m)=0. The explicit
   eighth/ninth part of Xi_j is exactly

     -8 integral rho_3[6(e_g f_(1,8)+a_g f_(2,8))
                                      +f_(1,9)-f_(2,9)].

   In particular this source has not disappeared: the wall and cap
   contributions to it are separately evaluated in Section 10.
   The remaining finite coefficients are all specified, and the
   identity is exactly the complete existing transport period.
   It adds no independent original-field row for these tests.

5. The selected A=c I_R,B=c J_nm, c=(h_n h_m|tau|)^(-1/2), has

 ell_AB=-(2alpha beta nm M_n M_m sigma_n sign(tau)/pi) p_nm.

   Appendix A defines every primitive and lower source. Its small
   residue algebra is reconstructed internally in Section 11.
   Write z_j=(j+4)^2, D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1).
   No complete two-pole collapse is assumed: retain the EXACT
   finite-prescription remainder

 Delta_j=G(j)-C0-C9/(z_j-9)-C1/(z_j-1).

   The actual simultaneous rows are therefore

 R_nm+p_nm=-D9 D1(Delta_n-Delta_m)/(z_m-z_n),
 D9 C0-8C9=D9[(z_n-1)Delta_n-(z_m-1)Delta_m]/(z_m-z_n).

   The Euler tests reproduce these rows, including the remainder;
   setting Delta_j=0 would require the unaccepted full collapse.
   No primitive, homogeneous constant or zero source is divided out.

No P-zero pair, all-zero higher-period case, general X, N, CB or SC
is excluded. All new calculations form one unverified proof attempt;
accepted facts alone supply its inputs. The comparison identifies two
fully evaluated dependent implementations, not a universal impossibility.
