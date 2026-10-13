# D1 continuation02 — complete fixed-source spectral derivative test

AUTHOR / UNVERIFIED; same Stage08, no submission or descendants. Original
fixed-frequency forcing f_j=1_Oj U_j is never varied with the parameter.

Let a=k^2, A_j be the full own-exterior Dirichlet Laplacian,
Z_j(z)=(A_j-z)^(-1)f_j and Sigma_j(z)=(f_j,Z_j(z)). The filled
eigencondition gives spectral mass M_j and first moment a M_j. The
complete test-frequency radiation density is

    dmu_j(t)=sqrt(t)/(16pi^3)||B_fj(sqrt(t))||^2 dt,
    Sigma_j(-s)-M_j/(a+s)
       =1/(a+s)^2 integral (t-a)^2/(t+s) dmu_j(t)>0.

The gap is completely monotone. But as z=a+i epsilon,

    epsilon||Z_j(z)||^2 -> gamma||B_j||^2>0,
    Sigma'_j(a+i0)=F.p. integral dmu_j(t)/(t-a)^2+i pi rho'_j(a).

The finite part contains the explicit negative subtraction
-2rho_j(a)/h and the signed local curvature integral in PROOF (5.4).
It is not a positive norm. The wave-parameter derivative itself has a
nondecaying i exp(ikR)B_j/(4pi) leading term, so the old compact-source
FF4 positive-work identity cannot be applied to it.

The original plane was retained throughout:

    integral_Gj conjugate(U_j)Z_j(z)=M_j/(a-z),
    M_j=B_j(d)-2i gamma integral B_j conjugate(F_j).

The two terms on the right are separately the Abel residues of the
original plane and the original scattered field. No new incident
frequency data and no equality of the B_j are assumed.

For N set r=partial_nu+ U_- and w=r delta_Gamma+=(A_--a)f.
The whole-inner-exterior response T(z)=R_-(z)w satisfies

    T(z)=f+(z-a)Z(z),
    Q(z):=(r,T(z)|Gamma+)=(z-a)M+(z-a)^2 Sigma(z),
    Q_+(a)=0, Q'_+(a)=M, Q''_+(a)=2Sigma_+(a),
    B_T(ell)=(ell^2-a)B_f(ell).

Thus the original nonradiating sheet has a nonzero derivative test;
its precise second-order spectral residue is the new positive work.

All shell resonances are retained. With ALL eigenfunctions psi_n at a,
t_n=partial_nu+ psi_n, T_b c=sum c_n t_n=r, and g(z)=Z(z)|Gamma+,

    N_Omega(z)=T_b T_b^*/(z-a)+N_reg(z),
    C(z)=N_reg(z)-Lambda_+(z),
    [T_b T_b^*+(z-a)C(z)]g(z)=r,
    T_b^*g_0=c,  T_b T_b^*g_1+C(a)g_0=0,
    Sigma_+(a)=-(g_0,C(a)g_0),
    Sigma'_+(a)=-(g_0,C(a)g_1+C'(a)g_0).

The regular shell part includes the whole inner wall and every
complementary eigenmode; the outgoing DtN includes the whole exterior.
Its imaginary part recovers radiation positivity, while its real and
mixed derivative parts have no sign established here.

FIRST UNPAID IMPLICATION: obtain from the actual original physical
source and full gluing rows a comparison constraining B_j(d) beyond
the existing optical relation. The imaginary-axis sign does not pay it.

CONCRETE UNUSED NEXT INPUT: estimate C(a) and its derivative on the
actual affine trace T_b^*g_0=c, including Q_b C(a)g_0=0, rather than
discarding the complementary row or inner-wall response. No such bound
has been proved. N/X/CB/SC remain OPEN; this is a natural proof boundary,
not exhaustion of the project or a no-go theorem for all sign methods.
