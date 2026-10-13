# Whole axial connection and complete original-source budget

Fix k>0 and d in R^3 with |d|=1 and p(x)=exp(ik d.x), with coefficient one. For j=1,2 let D_j be a nonempty bounded open set with complete compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j) and connected own exterior G_j=R^3\closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j, vanish on all Gamma_j, and be locally H^1 up to the wall, with outgoing s_j, meaning (partial_R-ik)s_j=o(R^-1) uniformly in omega in S^2={omega in R^3:|omega|=1} as R tends to infinity. Suppose the complete complex FF4 far fields coincide: s_j(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2). Set nu_j to be material-outward, q_j=partial_nu_j U_j, E the unbounded component of G_1 intersect G_2, O_j=G_j\closure(E), u_j=U_j|O_j, and U=p+s=U_1=U_2 on E. Each own field remains in every hidden fluid region. Write t=d.x, y=x-td, partial_t=d.grad, and grad_y=grad-d partial_t. Let gamma=k/(16pi^2), mu=d.omega, Fwd=2gamma k integral_S2(1-mu)|F|^2, E_D=gamma k^2 integral_S2(1-mu)^2|F|^2, and Fgap=Fwd-E_D/k>0. These source quantities and equality on E are supplied by fact f8b1ea68664329c2. Empty O_j contribute zero. For a scalar field w define the real stress tensor
 T(w)=2Re(grad w tensor grad conjugate(w))-(|grad w|^2-k^2|w|^2)Id.
Here Id is the Euclidean identity and sym DB=(DB+(DB)^T)/2 for a real vector field B.

Let Omega be any bounded open subset of E, possibly empty. A real C-infinity vector/scalar pair (V_loc,a_loc) is prescribed on an open neighborhood H of closure(Omega). Choose eta in C_c^infinity(H;R), equal to one near closure(Omega), and extend products with eta by zero. Fix an orientation of d-perp and let J be its positive quarter turn. For psi in C_c^infinity(d-perp;R), put V(y)=J grad_y psi. Let chi in C_c^infinity(R;R) be nonnegative, equal to one on [-1,1], and zero outside [-2,2]. Set
 C(x)=eta(x)(V_loc(x)-d-V(y)), a(x)=eta(x)a_loc(x),
 X_T=d+chi(t/T)V(y)+C(x), alpha_T=a(x).
A legal multiplier here means a real C-infinity vector/scalar pair on R^3 equal to (d,0) outside some ball. All assertions below are for every sufficiently large positive T, with all other objects fixed. Let S=sym D_yV, extended by zero on d, and r_V=sqrt(S_11^2+S_12^2) in an oriented transverse orthonormal basis; div_y V=0, so S has eigenvalues +r_V,-r_V,0. For a real symmetric matrix B, B_- has the same orthonormal eigenvectors as B and eigenvalues max(-lambda,0) for eigenvalues lambda of B; for a real c, c_-=max(-c,0), c_+=max(c,0). Set
 M_C=2sym DC+(a-div C)Id, W_C=k^2(div C-a)-(Delta a)/2,
 M_T=2chi(t/T)S+(chi'(t/T)/T)(d tensor V+V tensor d)+M_C,
 M_infty=2S+M_C.
Define the complete budgets
 N_j(T)=integral_(G_j\closure(Omega))[grad bar U_j (M_T)_- grad U_j+(W_C)_-|U_j|^2]
       +integral_Gamma_j (-(d+V+C).nu_j)_+|q_j|^2,
 N_infty,j=integral_(G_j\closure(Omega))[grad bar U_j (M_infty)_- grad U_j+(W_C)_-|U_j|^2]
       +integral_Gamma_j (-(d+V+C).nu_j)_+|q_j|^2.
All volume and surface measures are Euclidean. The matrices act sesquilinearly on complex gradients.

Define the following finite source integrals:
 E_V=integral_E r_V|grad_y s|^2, Y_V,j=integral_Oj r_V|grad_y u_j|^2,
 A_d+V,j=integral_Gamma_j |(d+V).nu_j||q_j|^2,
 Q_C=(2S+M_C)_--(2S)_-,
 K_j=integral_(G_j\closure(Omega))[grad bar U_j Q_C grad U_j+(W_C)_-|U_j|^2]
      -integral_(G_j intersect closure(Omega)) grad_y bar s_j (2S)_- grad_y s_j
      +integral_Gamma_j [(-(d+V+C).nu_j)_+-(-(d+V).nu_j)_+]|q_j|^2.
The closure in this definition is intentional, so no regularity of the arbitrary boundary of Omega is assumed. In the collar below it can be replaced by Omega, since that boundary has zero volume.

The following constitutes one complete axial-connection theorem.
(i) (X_T,a) is a real smooth legal multiplier, equals the prescribed pair near closure(Omega), and equals (d,0) outside a ball. Its full strain and scalar potential are M_T,W_C above. Both original walls are retained.
(ii) The entire negative budget has the limit
 N_j(T)=N_infty,j+(k^2/2)TV(chi) integral_{r_V=0}|V(y)|dy+o(1),
 where TV(chi)=integral_R|chi'|. The axial fee is zero if and only if V=0 almost everywhere on {r_V=0}.
(iii) The complete finite budget is exactly
 N_infty,j=Fwd/2+E_V+Y_V,j+A_d+V,j/2+K_j.
In particular for every real 0<=lambda<=1,
 lambda N_infty,1+(1-lambda)N_infty,2
 = Fwd/2+E_V+lambda(Y_V,1+A_d+V,1/2+K_1)
                  +(1-lambda)(Y_V,2+A_d+V,2/2+K_2).
All sources here are the original q_j: s_j=-S_j q_j,
 S_j q_j(x)=integral_Gamma_j exp(ik|x-z|)q_j(z)/(4pi|x-z|)dS_z,
 U_j=p-S_jq_j. No free density replaces them; K_j is signed.
(iv) Suppose chi=rho_cut^2, where rho_cut is nonnegative smooth, equals one on [-1,1], is positive on (-2,2), and is zero outside [-2,2]. Suppose V=0 almost everywhere on {r_V=0} and integral_{r_V>0}|V|^2/r_V<infinity. Put I_chi=integral_{chi>0}chi'^2/chi=4 integral rho_cut'^2 and let V_+,V_- be the orthogonal projections of V on the +/-r_V transverse eigenlines wherever r_V>0. Then
 K_end=(k^2/2)I_chi integral_{r_V>0}max(|V_+|^2,|V_-|^2)/r_V,
 N_j(T)=N_infty,j+K_end/T+o(T^-1).
These hypotheses have explicit nonzero examples. For any R>0 put
 f(rho)=exp(-1/(1-rho^2/R^2)) for 0<=rho<R and f=0 for rho>=R,
 V(y)=f(|y|)Jy, psi(rho)=-integral_rho^R sigma f(sigma)d sigma inside the disk and zero outside.
This psi is smooth and compactly supported, r_V=rho|f'|/2>0 for 0<rho<R,
 |V|^2/r_V=R^2 f(rho)(1-rho^2/R^2)^2 on 0<rho<R,
 K_end=(k^2/4)I_chi integral_{r_V>0}|V|^2/r_V<infinity.
(v) Under exactly the conditional collar entrance printed next, set Omega=Omega_s and use its prescribed pair. Then N_j(T)>=E_s/2+Fwd, hence for the zero-fee class N_infty,j>=E_s/2+Fwd. An independently proved upper bound on the convex combination in (iii) by E_s/2+E_D/k would contradict Fgap>0. No such upper estimate or any general N/X/CB/SC uniqueness is claimed.

Complete conditional collar entrance for (v).
For this part only impose every hypothesis of part 5 of fact
edce6d1507222d53, using its definitions of the exact cosine sheets,
strict slope, actual lower jet, full-circle common fluid sector, and
absence of any other wall in the collar, together with its material
path connectedness and connected complete boundaries. For clarity the
entire entrance is specified here with renamed local parameters.

Choose a center o, oriented orthonormal frame (e_x,e_y,a_axis), R_c>0,
kappa_c=1/R_c, theta in R/(2pi Z), e_r(theta)=cos(theta)e_x+sin(theta)e_y,
and Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a_axis.
The circle X_c=Y_c=0 lies in Gamma_1 intersect Gamma_2 intersect boundary E.
Let alpha_geo be pi/3 or 2pi/3, eta_geo=cos(3alpha_geo),
v_1^wall=(1,0), v_2^wall=(cos alpha_geo,sin alpha_geo),
and w_i^wall the positive pi/2 rotations of v_i^wall.
For real c_1,c_2 and nonzero real epsilon_geo and positive integer r_geo
the actual original sheets are EXACTLY
(X_c,Y_c)=tau_wall v_1^wall+c_1 tau_wall^4 w_1^wall,
(X_c,Y_c)=tau_wall v_2^wall+
     [c_2 tau_wall^4+epsilon_geo cos(r_geo theta)tau_wall^5]w_2^wall,
with their actual material sides. Set
D_geo=c_2-eta_geo c_1<0,
b_geo=-8D_geo/(kappa_c^3 sin(alpha_geo))>0,
m_geo(x)=sqrt(1/4+b_geo(x+1)(x+2)) for real x>=0.
There is an n in {3,6,9,...} with m_geo(n) a positive integer, and
m_geo'(x)>=r_geo/3+delta_slope for every x>=n, for a fixed delta_slope>0.
The actual one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U vanishes below degree n.

Put mathfrak F(xi)=xi+i c_1 xi^4,
xi=mathfrak F^(-1)(X_c+iY_c)=rho exp(i phi),
lambda_c=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The Euclidean metric is
lambda_c^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
Select either second-wall parameter sign tau_side in {+1,-1}; its
continuous unwrapped angle is beta_wall(theta,rho), with limit
alpha_geo+(1-tau_side)pi/2 at rho=0.
Define
varphi_2=w_2^wall.(X_c,Y_c)-c_2(v_2^wall.(X_c,Y_c))^4
 -epsilon_geo cos(r_geo theta)(v_2^wall.(X_c,Y_c))^5.
Let sigma_side=+1 when own fluid 2 is varphi_2<0, and -1 otherwise.
The actual sides of BOTH walls select an adjacent interval in phi
between a first-wall ray and beta_wall. For every sufficiently small
rho>0 its full-circle sector lies in E and meets no other original wall.

In this clause the positive scalar s denotes the collar radius, distinct from the scattered field s(x). Let Omega_s be this sector with 0<rho<s and all theta, Sigma_s its cap rho=s, and
Gamma_i^s its wall portions. Let n_i=-nu_i on its side walls and n_cap
be the unit outward cap normal. Set
V_loc=-sigma_side rho partial_rho,
a_loc=alpha_loc=1 if sigma_side=+1 and 4 if sigma_side=-1,
E_s=integral_Omega_s |grad U|^2,
P_s=integral_Gamma2^s(-V_loc.n_2)|partial_n2 U|^2,
C(s)=integral_Sigma_s
             [T(U)V_loc+alpha_loc Re(conjugate(U)grad U)].n_cap.

In this clause also retain material path connectedness and connected complete boundaries. The collar is taken sufficiently small for the estimates of facts 8648267cb5989c98 and f8b1ea68664329c2. The latter yields C(s)>=P_s+E_s/2>0 and C(s)+L_j=-Fwd with L_j=integral_(G_j\closure(Omega_s)) B_(X_T,a)(U_j)+integral_Gamma_j(X_T.nu_j)|q_j|^2-P_s, where B_(X_T,a)(U_j)=grad bar U_j M_T grad U_j+W_C|U_j|^2. This entrance is not inferred for general smooth crossing walls.
