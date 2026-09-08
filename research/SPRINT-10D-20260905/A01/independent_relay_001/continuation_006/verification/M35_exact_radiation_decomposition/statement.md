# Exact factorial decomposition of the actual first-order direction

This is an auxiliary theorem at the complex dipole base. It does not
resolve the original fixed-plane inverse-obstacle conjecture.

Set k=1,d=e_z and let a,b be the first two positive roots of j1, in
(4.493,4.494) and (7.725,7.726). Put xi=a/b, beta=b*b/a,
h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), kappa_R=j1'(R).
Take the actual infinite first-order solution X,Y,S of the COMPLETE
accompanying first-order boundary system, including its exact finite
certificate and analytic infinite inverse proof; no previous verdict
is a premise. In particular S is bounded, HS=q with the tridiagonal
rows displayed in the new proof, Y_l=S_l-S_(l+2), and

    Y_l=C*(-i)^l*beta^l/(2*l-3)!!*(1+O(1/l)),
    C=xi/[2*b*b*(1-xi*xi)].

For every sufficiently large integer L the following definitions are
valid. For l>=L-2 put nu_l=y_l(b)/y_l(a), and for lower l put
nu_l=Re tau_l. The denominators y_l(a),y_l(b) do not vanish there,
and nu_j-nu_(j-2), e_j=tau_j-conj(tau_(j-2)) have absolute values
bounded below by c*xi^(j-1) for j>=L. Put

    r_j^0=(-i)^j*[j_j(b)-nu_j*j_j(a)]/2,
    S_j^0=(r_(j-2)^0-r_j^0)/(nu_j-nu_(j-2))  for j>=L,
    S_j^0=0 for 2<=j<L,
    Y_j^0=S_j^0-S_(j+2)^0 for j>=2, Y_0^0=Y_1^0=0.

Set alpha_a,l=Y_l, alpha_b,l=tau_l*Y_l, alpha_a,l^0=Y_l^0,
alpha_b,l^0=nu_l*Y_l^0 and K_R=sum_(l>=2)alpha_R,l P_l''.
Define K_R^0 with alpha^0. Let A_s be the sequences satisfying
|u_l|<=C*A^l/(l!)^s for finite positive C,A, for all indices.
The constants and L may depend on a,b; no numerical threshold is asserted.

1. S,Y,Y^0 are in A_1, while S-S^0,Y-Y^0 and alpha_R-alpha_R^0
   are in A_3. Thus E_R=K_R-K_R^0 is entire with
   |E_R(t)|<=C0 exp(C1*(1+|t|)^(1/3)). For F#(t)=conj(F(conj(t))),
   (K_R^0)#(t)=K_R^0(-t), and K_R#(t)-K_R(-t) has that same bound.
   This does not bound K_R(-iT) by itself.

2. Set lambda_R,l=h_l'(R)/h_l(R), mu_R,l=y_l'(R)/y_l(R) at the
   large indices and mu_R,l=Re lambda_R,l at lower indices. Define
   B by (Bu)_j=-j(j-1)u_j+2(2j+1)sum_(l>j,l=j mod2)u_l.
   Put L_R=sum lambda_R,l alpha_R,l P_l'',
   g_R,l=-i(2l+1)i^l/[R^2 h_l(R)], G_R=sum g_R,l P_l and
   P_R=sum lambda_R,l(B conj(alpha_R))_l P_l+G_R.
   Define the comparison L_R^0,P_R^0 by mu,alpha^0, and
   g_R,l^0=-(2l+1)i^l/[R^2 y_l(R)] at large indices, zero below.
   Every linear difference L_R-L_R^0,P_R-P_R^0,G_R-G_R^0 has
   A_3 coefficients in its displayed basis. The individual factors
   J_R^(2)K_R and J_R^(0)((1-t^2)K_R#), where
   J_R,l=Im lambda_R,l=1/[R^2|h_l(R)|^2], also have A_3 coefficients.

3. With V_2 acting diagonally by nu_l in the P_l'' basis, the exact
   pair radiation remainder R_rad=K_b-V_2K_a=E_b-V_2E_a has A_3
   coefficients and is nonpolynomial. More precisely,

       lim_(T->+infinity) T^(-1/3) log|R_rad(iT)|=3*b/4^(1/3)>0.

   This is a lower-growth result for R_rad only, not for the actual
   second-order defect N.

4. The actual central second-order load is the entire function

       q_R=Q_R(K_R,L_R,P_R),
       Q_R(K,L,P)=-[KP+(1-t^2)K#L-K#P#-(1-t^2)KL#]/(2i*kappa_R).

   Its comparison q_R^0=Q_R(K_R^0,L_R^0,P_R^0) is odd in t.
   The exact twelve-term expansion of q_R-q_R^0 in equation (24)
   of the complete proof holds. No A_3 growth bound is asserted for
   this quadratic difference: every product cross term is retained.

5. Write q_R=sum_(l>=1)q_R,l P_l', and define

       N=sum_(l>=2)[Re tau_l*q_a,l-q_b,l]P_l',
       N_nu=sum_(l>=2)[nu_l*q_a,l-q_b,l]P_l'.

   The coefficients q_R,l belong to A_1, and
   (Re tau_l-nu_l)q_a,l belong to A_5. Consequently
   |N-N_nu|<=C0 exp(C1*(1+|t|)^(1/5)). N has a global bound
   C exp(C' sqrt(1+|t|)) if and only if N_nu does, with possibly
   different constants. The nu transfer acts on the product's
   OUTPUT coefficients. Its decomposition in equation (27) keeps
   all quadratic cross terms; it is not a transfer of each input.

6. For any E=sum u_l P_l'' with u in A_3, its Taylor coefficients
   e_n are also in A_3. The ordinary Borel transform

       B_E(zeta)=sum_(n>=0)n!*e_n*zeta^(-n-1)

   is holomorphic for zeta!=0, has near-zero bound
   C/|zeta|*exp(C'/sqrt(|zeta|)), and for every r>0 satisfies
   E(t)=(1/(2*pi*i))*integral_(|zeta|=r) exp(zeta*t)B_E(zeta)dzeta
   with positive contour orientation. For E=R_rad, zero is an
   essential Borel singularity. No standing-term endpoint germ or
   actual N noncancellation follows from this representation alone.

All assertions concern the exact infinite first-order construction.
No finite coefficient probe, numerical reflected-ray approximation,
unproved slow reflected factor or previous PASS is a premise. In
particular, no actual second-order nonrange theorem, nonlinear family,
plane endpoint, unrestricted uniqueness, or original same-data pair
is asserted.
