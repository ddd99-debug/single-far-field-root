# Canonical-source spatial adjoints and the complete outgoing phase split

AUTHOR_UNVERIFIED. This is an intermediate author proposition and method
audit, accompanied by the whole DERIVATION.md. No fact_submit is authorized
in this round. It is not the general N, X, CB, or SC uniqueness theorem.

Fix k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d.x).
Let closure(D_-) be compactly contained in D_+, for the original nonempty bounded CB
obstacles: each material is path connected, each complete boundary
Gamma_j is connected, smooth, embedded and one-sided, and each own
exterior G_j=R^3 minus closure(D_j) is connected. Suppose the original
sound-soft total fields for p have equal full complex FF4 far fields
P_far, where s(R omega)=exp(ikR)P_far(omega)/(4pi R)+O(R^-2).

Put Omega=D_+ minus closure(D_-), L=Delta+k^2, U=U_-=p+s_-,
q=partial_nu- U and r=partial_nu+ U, with material-outward normals.
The original field U is zero on both whole walls and equals U_+ on G_+.
Let E={e in H^1_0(Omega;C):Le=0} be the ENTIRE eigenspace and m=dim_C E.
Let rho=|U|, theta=arg U circle valued off its zero set, beta=Im(dU/U),
and a=rho|beta|^2 off that set, zero on it. Integrals without a surface
label are over the full shell with Euclidean volume.

Let T be the closed subspace of L^2(a dx) consisting of functions of
theta, P_T its orthogonal projection, and e_* the minimizer over the
whole E of ||(I-P_T)(p-e)||. Define

    g=p-e_*, phi=P_Tg, psi=g-phi(theta), f=a psi,
    F(z)=integral f conjugate(z), delta^2=integral a|psi|^2.

The proof reconstructs from accepted facts ccec61f8b1a236b2,
a47c11bc04d476f2 and 2abf707933a28273 that e_* is unique, phi is
Lipschitz with BV derivative, F is the literal bounded functional on
H^1(Omega), F(E)=0, theta_*(a psi dx)=0 and F(p)=F(g)=delta^2>0.
All canonical coefficients are the full real-basis Gram solution
printed in DERIVATION (2.7), with no mode set to zero.

For each original obstacle let K_j be its complete outgoing Dirichlet
solution operator and Lambda_j its material-normal Dirichlet-to-Neumann
map at k. Put Phi_k(z)=exp(ik|z|)/(4pi|z|). Let v be the ACTUAL outgoing
solution of Lv=-f in G_-, v=0 on Gamma_-, constructed as
Phi_k*f_tilde-K_-(trace_-(Phi_k*f_tilde)). Write A for its FF4 far field,
t=v|Gamma_+, q_v=partial_nu- v and r_v=partial_nu+ v=Lambda_+t.
Weak conormals are defined using this SAME extension F to all H^1.
Boundary pairings below are bilinear unless a conjugate is printed.

The following assertions comprise one full spatial response calculation.

1. For every eta in S^2, let u_eta and u_eta^+ be the mathematical total
   fields of the inner and outer obstacles for exp(ik eta.x), and let
   r_eta^+=partial_nu+u_eta^+. These are tests, not additional observed
   equal-data columns. The exact all-direction adjoint is

       A(-eta)=integral f u_eta=integral_Gamma+ t r_eta^+.

   For p_omega^-=exp(-ik omega.x), the complete two-wall row is

       integral f p_omega^-=integral_Gamma- q_v p_omega^-
          +integral_Gamma+ p_omega^-[-ik(omega.nu_+)t-r_v].

   One has integral t r_e=0 for every e in E, A(-d)=0, and

       A(d)=i k/(8pi^2) integral_S2 A conjugate(P_far),
       <q_v,p>_-=delta^2-A(d),
       k||A||^2/(16pi^2)=-Im F(v).

   None of these asserts A identically zero or controls a real cross
   correlation by the last nonnegative quantity. The source-side
   representation (4.12)--(4.13) retains the complete BV phase measure,
   both sides of every regular nodal sheet and both original wall terms.

2. For a nonzero b perpendicular to d set K=b d^T-d b^T, X(x)=Kx,
   d_s=exp(sK)d, X_T=X-(X.nu_+)nu_+ and H=div_Gamma+nu_+. Holding f
   fixed, the constructed spatial test and its boundary defect are

       dotu_b=-X.grad U+K_-[(X.nu_-)q],
       dotA_b=(d/ds)A(-d_s)|0
         =integral_Gamma- (X.nu_-)q q_v-integral f X.grad U
         =integral_Gamma+ r[(X.nu_+)r_v+X_T.grad_Gamma t]
         =integral_Gamma+ t D_X r,

       D_X h=Lambda_+[(X.nu_+)h]-div_Gamma(hX_T).

   The second term is -X_T.grad h+H(X.nu_+)h. It is not omitted at
   critical zeros. The original q and r belong to the same U. The outer
   test mismatch is K_-[(X.nu_-)q]|Gamma_+-(X.nu_+)r; it is not assumed
   zero. Equation (5.10) computes dotA directly from the SAME canonical
   source, including its BV, nodal and complete outer-mismatch terms.

3. Let R_E={r_e:e in E}, and Pi_R its full L^2 orthogonal projection.
   The condition D_Xr in R_E is equivalent to matching also for the
   mathematical incident derivative ik(b.x)p; it is an additional
   assertion, not supplied by the original measured column.
   The actual conormal orbit D_X^n r is linearly independent at every
   finite cutoff. Hence some 1<=n<=m has (I-Pi_R)D_X^n r!=0.

   More precisely choose orthonormal b_1,b_2 spanning d^perp, define
   K_i=b_i d^T-d b_i^T, X_i=K_i x and D_i=D_(X_i). The family
   {D_1^a D_2^b r:a,b>=0,a+b<=N} is linearly independent and has
   (N+1)(N+2)/2 elements. If N_m is the least N with this number greater
   than m, some derivative of order 1 through N_m is outside R_E.
   For this particular response v, however, nonradiation is equivalent
   to ALL the pairings integral t D_1^aD_2^b r vanishing. The finite
   bound is not a bound on A's vanishing order and does not force any
   of its derivatives to be nonzero.

4. Constant translations are exactly dependent:

       Lambda_+[(b.nu_+)r]-div_Gamma(r b_T)=-ik(d.b)r.

   For an arbitrary real smooth vector Y near the closed shell and
   H_0=U or conjugate(U), put
   S(v,H_0)=grad v tensor grad H_0+grad H_0 tensor grad v
                  -(grad v.grad H_0-k^2vH_0)I.
   If s=q or conjugate(q) and R=r or conjugate(r), respectively, then

       integral f Y.grad H_0=integral S(v,H_0):DY
          +integral_Gamma- (Y.nu_-)s q_v
          -integral_Gamma+ R[(Y.nu_+)r_v+Y_T.grad_Gamma t].

   All terms are well-defined by the complete weak Green pairing.
   In particular, for a unit b perpendicular d and Y=(b.x)b,

       F((b.x)partial_b U)=2 integral partial_b v partial_b conjugate(U)
          +integral_Gamma- (b.x)(b.nu_-)q_v conjugate(q)
          -integral_Gamma+ (b.x)conjugate(r)
                      [(b.nu_+)Lambda_+t+b_T.grad_Gamma t].

   The mixed volume term has no proved sign. A test with g=p-e_* keeps
   the full canonical conormal and plane terms in (8.6)--(8.9). For
   constant Y its apparent delta^2 contribution cancels exactly with
   the already known plane row and F(partial_Y e_*).

5. ONLY in the branch A=0, the actual w=v|Omega is zero on both walls
   with outer conormal zero and <q_v,p>=delta^2. Put
   kappa=(2pi)^(-1)integral rho a, let
   c(t)=integral_(theta=t) rho psi rho|beta|dH^2, and let c_H be its
   half-turn-antisymmetric part. Its modes +1,-1 are zero. Define

       eta(t)=sum_(n odd, |n|>=3)c_hat_n exp(i n t)/[kappa(n^2-1)],
       w_H=rho eta(theta), w_T=w-w_H, f_H=a c_H(theta)/kappa.

   The complete conormals are q_H=|q|eta(arg q),
   r_H=-|r|eta(arg(-r)), and r_T=-r_H. The two shell pieces are
   orthogonal for Q(v,z)=integral(grad v.grad conjugate z-k^2v conjugate z).
   Let G_- be the outgoing inner Dirichlet Green function and set
   Z(x)=integral_Gamma+ G_-(x,y)r_H(y)dS_y, with far field B and outer
   trace z. The ACTUAL outgoing responses to the derived sources f_H
   and f-f_H are

       v_H=(w_H)_ext-Z, v_T=(w_T)_ext+Z,
       A_H=-B, A_T=B.

   Their radiation Gram matrix equals
   E_Z[[1,-1],[-1,1]], E_Z=k||B||^2/(16pi^2)>=0, and

       F_H(v_T)=F_T(v_H)=F_H(Z)=-integral_Gamma+ r_H conjugate(z),
       Im F_H(v_T)=E_Z.

   B=0 is equivalent to r_H belonging to the ENTIRE R_E; this is not
   asserted automatically. Thus shell form orthogonality has an exact
   outgoing correction, which can vanish only with that additional
   condition. Let R_H^- and R_H^+ be the integrals of
   |q|eta(arg q)conjugate p and |r|eta(arg(-r))conjugate p on their
   respective complete walls, and C_H=F_H(p)=R_H^-+R_H^+.
   The inner plane works are C_H+B(d) and delta^2-C_H-B(d).
   Their sum is delta^2; no opposite return bound follows.

   More completely, set C=Q(w_H,w_H), D=Q(w_T,w_T), and
   J_H=F_H(Z). With rows and columns ordered H,T, the response matrix is
   [[C-J_H,J_H],[J_H,D-J_H]]. Here
   C=kappa integral_S1(|eta'|^2-|eta|^2)>=8kappa integral_S1|eta|^2,
   D is real, and Im J_H=E_Z. One has J_H=0 iff B=0 iff r_H in R_E.
   Its total sum C+D is real; these identities assert no sign for D
   or for Re J_H when B is nonzero.

The full complementary shell solution and its resonant component are
retained in DERIVATION (3.5)--(3.6). All identities use actual own fluids.
There is no physical counterpair or source prescription. These computations
locate the complementary conormal/source correlations and show exact
dependences and outgoing corrections. They do not establish canonical
nonradiation, a reverse real-work estimate, or exclusion of an original pair.
