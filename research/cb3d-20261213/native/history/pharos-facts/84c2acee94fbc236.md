---
fact_id: 84c2acee94fbc236
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [f8b1ea68664329c2, edce6d1507222d53, 8648267cb5989c98]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
# Proof of the whole axial connection theorem

The verified predecessors are f8b1ea68664329c2, edce6d1507222d53 and 8648267cb5989c98. We use the first for the physical source/force identities, smooth own fields, equality on E and the precise conditional lower budget. The second is the original source identity and regularity proof behind those uses; the third supplies the full collar geometry and smooth local multiplier. The whole hypotheses of those uses are in the statement. No Stage07 main manuscript or C1 draft is a mathematical premise. The proof below independently reconstructs the cylinder identity and every limit. No external theorem is imported without proof.

1. Complete current and source decay.

For a Helmholtz field u set T(u)=2Re(grad u tensor grad bar u)-(|grad u|^2-k^2|u|^2)Id. Differentiation of the Helmholtz equation gives div T=0. For real X,a differentiation then gives
 div[T(u)X+a Re(bar u grad u)-|u|^2 grad a/2]
 =grad bar u [2sym DX+(a-div X)Id] grad u
                  +[k^2(div X-a)-Delta a/2]|u|^2.
Indeed the two grad a.Re(bar u grad u) terms cancel; differentiating T yields the Helmholtz equation and its conjugate. On a complete zero wall grad U_j=q_j nu_j, so the current's material-normal flux is (X.nu_j)|q_j|^2. These calculations use the full physical gradient.

Since V is independent of t, transverse, and divergence free, div(chi(t/T)V)=0. Differentiating X_T therefore proves exactly M_T,W_C. For large T, chi=1 throughout the supports of C,a and throughout both complete materials and closure(Omega). Hence the multiplier equals V_loc,a_loc there where eta=1, and the wall term printed in N_j(T) is exact. Its perturbation of (d,0) is compact for each T. On { |t|<=T } its coefficients equal M_infty,W_C; outside this core C,a vanish. All their derivatives vanish there too.

The source representation and force identity from f8b1ea68664329c2 give
 s_j=-S_jq_j, integral_Gamma_j(d.nu_j)|q_j|^2=-Fwd.
The densities are smooth on their compact original walls, by the cited facts. On any fixed bounded transverse set and for |t| large, put R_z=|td+y-z| in its kernel. Then R_z is comparable to |t|, partial_t R_z is bounded, and |grad_y R_z|<=C/|t| uniformly in z. Differentiating exp(ikR_z)/R_z proves
 |s_j|+|partial_t s_j|<=C/|t|, |grad_y s_j|<=C/|t|^2.
All constants are for the fixed actual source and transverse support. These estimates prove convergence of every infinite-cylinder transverse energy. Smoothness proves finiteness on compact sets.

2. The full solenoidal cylinder identity, including the original source.

Choose a transverse disk containing supp V and the transverse projections of both closed materials strictly in its interior. Take the own exterior truncated by that disk times [-L,L], with L larger than the absolute t-coordinates of both closed materials. The lateral current T(U_j)V vanishes. Its divergence is 2 S:Re(grad_y s_j tensor grad_y bar s_j), since div V=0 and grad_y p=0. Its axial cap flux is
 2Re[(partial_t U_j) conjugate(V.grad_y U_j)]
with sign +/- on the two caps; V.d=0 removes the scalar tensor term. Its integral is O(L^-2), using the preceding derivative estimates and bounded transverse area. The inner wall normal for fluid is -nu_j. The divergence theorem therefore gives, on letting L tend to infinity,
 2 integral_Gj S:Re(grad_y s_j tensor grad_y bar s_j)
                  =-integral_Gamma_j(V.nu_j)|q_j|^2.   (A)
There are no omitted cap or hidden-fluid terms. The integrable bound |grad_y s_j|^2=O(|t|^-4) justifies the limiting volume integral.

Since S has trace zero on its two-dimensional plane, (2S)_-=r_V Id_perp-S. Thus (A) gives
 integral_Gj grad_y bar s_j (2S)_- grad_y s_j
 =integral_Gj r_V|grad_y s_j|^2
                      +(1/2)integral_Gamma_j(V.nu_j)|q_j|^2.
Add the complete wall cost (-(d+V).nu_j)_+|q_j|^2 and use (-b)_+=(|b|-b)/2. The V wall moment cancels and the remaining signed translation moment is
 -(1/2)integral_Gamma_j(d.nu_j)|q_j|^2=Fwd/2.
Splitting the volume into E and O_j uses the accepted decomposition up to the null original walls; in O_j, grad_y U_j=grad_y s_j. This proves the baseline finite budget Fwd/2+E_V+Y_V,j+A_d+V,j/2.

Now remove precisely G_j intersect closure(Omega), add Q_C and (W_C)_- on the remaining volume, and change the whole wall from d+V to d+V+C. These are exactly the three terms defining K_j. Q_C and W_C are compactly supported, since M_C and W_C are; all their volume integrals are finite even if the arbitrary boundary of Omega has positive volume. This proves (iii), including its convex combination, with every original density and field retained.

3. Finite-dimensional spectral calculation with the degeneracy set.

Let a_0>0 and consider the real symmetric 3 by 3 matrix
 A_b=[[a_0,0,b_+],[0,-a_0,b_-],[b_+,b_-,0]],
 with longitudinal unit vector e_0=(0,0,1). Since e_0.A_b.e_0=0, spectral diagonalization gives
 e_0.(A_b)_-.e_0=(1/2)e_0.|A_b|.e_0<=|b|/2.    (B)
The inequality follows from scalar Cauchy--Schwarz on the squared projections of e_0 on an orthonormal eigenbasis, since e_0.A_b^2.e_0=|b|^2. A real symmetric matrix has such a basis: maximize its quadratic form on the unit sphere, use the Lagrange equation for an eigenvector, and repeat on its invariant orthogonal complement.

For completeness, ordered eigenvalues shift by at most the norm of the perturbation. To see this, an ordered eigenvalue equals the minimum over subspaces of the appropriate dimension of the maximum Rayleigh quotient; the equality follows by intersection with the span of the upper eigenvectors and by choosing the span of the lower eigenvectors. Adding a matrix of norm h changes every Rayleigh quotient by at most h and proves the claim. The perturbation from diag(a_0,-a_0,0) has norm |b|.

If |b|<a_0/2, the outer eigenvalues have magnitude at least a_0/2 and at most 3a_0/2, whereas the central eigenvalue lambda_0 has magnitude at most |b|. For any normalized outer eigenvector (u,z), lambda z=b.u, hence |z|<=2|b|/a_0. Their combined contribution to e_0.|A_b|.e_0 is at most 12|b|^2/a_0. The central eigenvalue satisfies the exact Schur equation
 lambda_0=-b^T(diag(a_0,-a_0)-lambda_0 Id)^(-1)b,
 so |lambda_0|<=2|b|^2/a_0.
The inverse exists because |lambda_0|<a_0/2. A central eigenvector cannot have z=0, since then its eigenvalue would be +/-a_0. Consequently
 e_0.(A_b)_-.e_0<=7|b|^2/a_0
in this range. When |b|>=a_0/2, (B) is at most |b|^2/a_0. The uniform bound with constant 12 therefore holds for all b.

As b tends to zero along a fixed direction, the negative outer eigenvector has transverse component tending to (0,1) up to sign, and longitudinal component -b_-/a_0+O(|b|^2/a_0^2). More explicitly, choose its sign so that the second transverse coordinate tends to 1. The first equation (a_0-lambda_-)u_+=-b_+z and lambda_-z=b.u, together with |lambda_-+a_0|<=|b| and |z|<=2|b|/a_0, give u_+=O(|b|^2/a_0^2), u_-=1+O(|b|^2/a_0^2), and z=-b_-/a_0+O(|b|^2/a_0^2). Its negative spectral contribution is b_-^2/a_0+o(|b|^2). The central normalized eigenvector has squared longitudinal component 1+O(|b|^2/a_0^2), and its Schur equation yields
 lambda_0=-(b_+^2-b_-^2)/a_0+O(|b|^4/a_0^3).
The positive outer eigenvalue contributes zero to the negative part. Hence
 e_0.(A_b)_-.e_0=max(b_+^2,b_-^2)/a_0+o(|b|^2).  (C)
This includes equal squared components, for which the central contribution is of higher order.

On the axial ends T<|t|<2T put tau=t/T. Here the full matrix is
 A_T=[[2chi(tau)S,chi'(tau)V/T],[chi'(tau)V^T/T,0]],
 and W_C=0. If r_V>0 and chi>0, apply this calculation with a_0=2chi r_V and b=chi' V/T. If chi=0, its derivative is zero because chi is smooth nonnegative. If r_V=0, the transverse block is zero and direct eigenvalues 0,+/-|chi' V|/T give
 d.(A_T)_-.d=|chi' V|/(2T).
At every point, (B) gives T d.(A_T)_-.d<=|chi'||V|/2. For r_V>0 it tends to zero; for r_V=0 it equals that majorant. Integrating with dt=T d tau therefore gives the axial plane fee
 (k^2/2)TV(chi) integral_{r_V=0}|V|.
The majorant is integrable on the fixed compact (tau,y) set.

Here and in the next limit one can justify integration directly by exhaustion. On sets where r_V and chi are bounded below, the displayed expansions are uniform because all remaining coefficients are bounded. Restrict first to such sets; then the integral converges uniformly there. On their complements, bound by the printed integrable majorant. Those majorant integrals tend to zero after excluding the exactly computed zero sets, by countable additivity of the finite measure whose density is that majorant. This proves each limit without a uniform transverse spectral gap. For the quantitative limit a majorant is a fixed numerical multiple of chi'^2|V|^2/(chi r_V), which is integrable under exactly (iv). This exhaustion argument also covers points where chi'=0.

4. Actual fields, complete limit and quantitative coefficient.

On the ends write grad U_j=ikdp+e_j. The source estimates give |e_j|<=C/T there; ||(A_T)_-|| is bounded and the end volume is O(T). The integrated negative quadratic in e_j is consequently O(T^-1). The plane energy is uniformly bounded by (B). The absolute integrated mixed term is at most twice the square root of the product of those two nonnegative energies: diagonalize the positive matrix pointwise to apply vector Cauchy--Schwarz and then apply integral Cauchy--Schwarz. Thus the mixed term tends to zero. This proves the axial fee for the actual field.

The omitted infinite-cylinder tail has energy O(T^-3), because its matrix is (2S)_-, which is transverse, and grad_y s_j=O(|t|^-2). For large T the core and both full walls are unchanged, and outside |t|<2T the legal coefficients vanish. Adding the exact core and wall terms proves (ii). Since TV(chi)>=2 and k>0, its fee vanishes exactly under the stated almost-everywhere condition.

Under (iv), (C) gives pointwise
 T^2 d.(A_T)_-.d -> chi'^2 max(|V_+|^2,|V_-|^2)/(2chi r_V)
on r_V>0,chi>0. The uniform quadratic bound from section 3 supplies the integrable majorant. The exhaustion argument there proves that the integrated plane energy is K_end/T+o(T^-1).

For the sharper actual error, split e_j=e_{j,t}d+e_{j,y}, with |e_{j,t}|<=C/T and |e_{j,y}|<=C/T^2. For a positive matrix B,
 e_j^*B e_j<=2|e_{j,t}|^2 d.B.d+2 e_{j,y}^*B e_{j,y}.
The integrated first term is O(T^-3) by the plane bound O(T^-1), and the second is O(T^-3) by bounded norm and volume O(T). The mixed term with the incident gradient is then O(T^-2). The removed tail is O(T^-3) as before. Thus the full budget, not only its plane part, has the expansion in (iv).

For the explicit swirl, f is a smooth function of rho^2 up to the origin and is flat at R. Its stream function has derivative rho f(rho) and is itself a smooth function of rho^2 at zero, flat at R, so it belongs to C_c^infinity. Direct differentiation gives strain zero diagonal and off-diagonal rho f'/2 in the polar orthonormal basis. In 0<rho<R, f'=-2rho f/[R^2(1-rho^2/R^2)^2], giving the printed r_V and |V|^2/r_V. That quotient is bounded on the disk and zero off it in the integral convention; hence it is integrable. V=0 off the disk and at its center, so the degeneracy fee is zero. Its eigenline projections have equal squared length |V|^2/2, proving the explicit K_end formula.

5. Conditional consumer and exact scope.

For the last clause only, use the entire entrance in the statement. Facts 8648267cb5989c98 and f8b1ea68664329c2 supply the lower budget under precisely these hypotheses. The local vector is smooth at the central circle: with z_c=X_c+iY_c its meridian components, encoded as V_X+iV_Y, equal -sigma_side mathfrak F'(mathfrak F^(-1)(z_c)) mathfrak F^(-1)(z_c). This is a smooth function of the physical meridian coordinates near zero; the circle chart is smooth and nonsingular there. The local scalar is constant. Thus this pair is prescribed on a full neighborhood of the closed collar, including the central circle. Our explicitly constructed extension is such an extension for all large T. Therefore N_j(T)>=E_s/2+Fwd. Passing to the already proved zero-fee limit gives N_infty,j>=E_s/2+Fwd for each j. Every convex combination obeys the same lower bound. An independent bound of that combination by E_s/2+E_D/k is incompatible with Fgap>0. Alternatively one index would satisfy that upper bound, and for all sufficiently large T its legal cost would be strictly below E_s/2+Fwd by (ii), which is enough for the contradiction. A non-strict E_D/k bound at finite T is not inferred.

No new source bound has been supplied by finiteness, by the end fee tending to zero, or by changing eta. In particular the entire K_j and both complete wall sources remain in (iii). This finishes the full local method theorem, without an original-pair exclusion.

## intuition
A transverse divergence-free field can be truncated only along the incident axis and joined to the prescribed local multiplier by a full compact correction. The full mixed strain computes an exact degeneracy fee, and an integrable spectral expansion gives the sharper 1/T cost. The complete limiting source budget retains the translation force, transverse energy, both whole walls, hidden fluid, and the signed compact correction; no source upper bound follows.
