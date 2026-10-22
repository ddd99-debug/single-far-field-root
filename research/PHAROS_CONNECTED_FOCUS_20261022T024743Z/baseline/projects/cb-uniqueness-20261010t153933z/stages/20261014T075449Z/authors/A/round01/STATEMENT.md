# Actual two-wall logarithmic source pairing

Stage11r2 A01. Classification: NEW_IDENTITY / COMPUTED_OBSTRUCTION.
AUTHOR_UNVERIFIED. No native verification was requested or authorized.
The complete proof and source audit are WHOLE_NEARFIELD_PAIRING.md.
This is not a pair-exclusion theorem.

Fix k>0, d in S^2 and p=exp(ik d.x), with coefficient one.
Let D_1,D_2 be the original nonempty bounded smooth one-sided embedded
obstacles, each with path-connected material, connected complete
boundary Gamma_i, and connected own exterior G_i. Let U_i=p+s_i be
their actual sound-soft outgoing fields, with equal complete complex
FF4 far fields F and with equality of fields used only on the
unbounded common exterior E.

Assume the exact exposed smooth closed orthogonal intersection curve
of ca96da6a801f83a9, with arclength s modulo L, T=nu_1 cross nu_2,
e_1=nu_2,e_2=nu_1, and
T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.
Assume tau nowhere zero. The original
walls are (X,Y)=(t,f_1(s,t)),(-f_2(s,t),t) in
gamma(s)+X e_1(s)+Y e_2(s), with all smooth original coefficients
retained. Put delta=[t^3]f_1+[t^3]f_2,
psi(s)=int_0^s delta/tau, w=exp(2psi), and
h_j=sqrt(|tau(0)|/|tau(s)|)exp(-(j+1)psi).
Assume psi(L)=0. The following are the precise actual-phase inputs
used from the accepted D0 layer; the source representation itself
does not use the unaccepted third-period collapse.

After one constant unit complex rotation exp(-i phi), assume in
each original own-fluid sector along the curve

    Re(exp(-i phi)U_i)=alpha h_n Im(X+iY)^n+O(r^(n+1)),
    Im(exp(-i phi)U_i)=beta h_m Im(X+iY)^m+O(r^(m+1)),

where r=sqrt(X^2+Y^2), n<m are positive even, alpha>0,beta!=0 real.
Remainders are the smooth actual finite jets, also after the finite
derivatives used in the proof. Set a=[t^2]f_1,e=[t^2]f_2. For either
real phase with degree j and amplitude H h_j, its complete signed
own-normal expansions are

    q_1[j]=H j h_j t^(j-1){1+[x/2-(j+1)e]t}+O(t^(j+1)),
    q_2[j]=-H j(-1)^(j/2)h_j t^(j-1)
                         {1+[y/2+(j+1)a]t}+O(t^(j+1)),

with (j,H)=(n,alpha) or (m,beta). These are exactly the accepted
source expansions of ca96, now stated as explicit inputs.
Set q_i=partial_nu_i U_i,
a_i=Re(exp(-i phi)q_i),b_i=Im(exp(-i phi)q_i),
N=n+m,sigma_j=(-1)^(j/2),lambda=-sigma_n sigma_m.

Let chi be even, nonnegative, smooth, supported in (-1,1), and equal
to one near zero. Put M_j=int chi(t)t^j dt and
chi_epsilon=chi(sqrt(X^2+Y^2)/epsilon), extended by zero outside
a sufficiently small tube of the complete curve. Let epsilon_0 be
a fixed admissible tube radius. For real smooth periodic A,B set

    B_epsilon(A,B)
      =sum_(i,l=1)^2 eps_i eta_l
        int_Gamma_i int_Gamma_l chi_epsilon(x)chi_epsilon(y)
          [A(s_x)B(s_y)-B(s_x)A(s_y)]
          cos(k|x-y|)/(4pi|x-y|) a_i(x)b_l(y)dS_y dS_x,

where eps=(1,-1),eta=(1,-lambda), and s_x,s_y are tube coordinates
on the support. These are locally integrable ordinary integrals.

The proposed author conclusion is

    B_epsilon(A,B)
      =alpha beta n m M_n M_m epsilon^(N+2)log(epsilon_0/epsilon)
          *sigma_n/pi int_0^L h_n h_m tau(A B'-B A')
        +O(epsilon^(N+2)).                                  (S1)

The remainder depends on the fixed original fields and geometry and
on the mathematical tests. No analytic wall or formal convergence
assumption is made. Both old physical constants and all higher
original source coefficients remain in the controlled remainder.

For ANY real smooth periodic functions I,J, put
c=(h_nh_m|tau|)^(-1/2). Then (S1) gives

    lim B_epsilon(cI,cJ)/
                 [epsilon^(N+2)log(epsilon_0/epsilon)]
      =-2alpha beta n m M_n M_m sigma_n sign(tau)/pi
                                                *int I'J.   (S2)

There is no division by a physical density or by Vstar.

The full source matching has an explicit retained cost. Let
W=exp(-i phi)(U_1^0-U_2^0), with each U_i^0 zero in its own
material, and put w_R=Re W,w_I=Im W. These compact H^1 fields satisfy

    L0 w_R=a_1 delta_Gamma1-a_2 delta_Gamma2,
    L0 w_I=b_1 delta_Gamma1-b_2 delta_Gamma2, L0=Delta+k^2.

Write S_R f=[cos(k|x|)/(4pi|x|)]*f, and
C_h z=2grad h.grad z+(Delta h)z. For
a=chi_epsilon A(s),b=chi_epsilon B(s), define

    M_epsilon=<C_a w_R,S_R C_b w_I>
                         -<C_b w_R,S_R C_a w_I>,
    E_epsilon=<a sigma_R,S_R(b b_2 delta_Gamma2)>
                         -<b sigma_R,S_R(a b_2 delta_Gamma2)>,

where sigma_R=L0 w_R and brackets are real integration or its weak
duality. Then exactly

    B_epsilon(A,B)
      =int(a grad b-b grad a).(w_R grad w_I-w_I grad w_R)
                 +M_epsilon+(1-lambda)E_epsilon.             (S3)

The local integral in (S3) is O(epsilon^(N+2)); the logarithmic
coefficient is carried by the full nonlocal commutators and the
extra sum source when lambda=-1. All cutoff and longitudinal
derivatives of C_h are printed in the full proof.

For the actual geometric I=I_R and
J=J_nm=(D9/2)J5+12D1 T7 of MAIN26, (S2) gives an actual-source
representation of precisely p_nm=int rho_1 R J_nm. The whole proof
independently audits MAIN26(26.8) as R_nm+p_nm=D9 C1+D1 C9 and
retains D9 C0-8C9 and every eighth/ninth source term.

The full A07 third-period reduction remains unaccepted, so its two
root constraints are only conditionally used. Equations (S1)--(S3)
themselves depend on accepted source/phase inputs and the new
displayed derivation, not that rational collapse.

The form B_epsilon is skew in A,B and has both signs on mathematical
test pairs. Its sign for the specific actual primitives is unproved.
The accepted complete current -k^2 Fgap remains on each whole own
wall, including its entire complementary wall. The radiation kernel
sin(k|x-y|)/(4pi|x-y|) is smooth and has zero limit at the normalization
in (S2). No P-zero, N, X, CB or SC exclusion follows.

The next independent calculation is specified in full in Section 10
of the proof and NEXT_ADJOINT_TEST.md: an antisymmetric conormal
response to the actual trace (d.nu_i)q_i, with the two fixed primitive
weights and wall signs (1,lambda). Its explicit forced volume term
equals a pairing through the Hermitian part of each complete exterior
Dirichlet-to-Neumann map. Its radiation part cancels. No asymptotic,
sign, or comparison of that different operator with R_nm is asserted.
