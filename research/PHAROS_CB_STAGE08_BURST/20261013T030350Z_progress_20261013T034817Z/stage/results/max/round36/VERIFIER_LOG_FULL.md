started_at_utc: 2026-10-13T03:40:13.844208+00:00
command: /home/ddd/.local/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.155.0
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a13358-be0b-76d1-8915-373c4c7686cc
--------
user
Run_id: 20261013T034013Z_52d6adda64e2. Statement: # Whole axial connection and complete original-source budget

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T034013Z_52d6adda64e2/verification.json.
codex
I’ll use the sequential verification, reference checking, and report synthesis skills to check the proof in order, read the cited facts, and write the verdict to the requested JSON file.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g 'f8b1ea68664329c2.md' -g 'edce6d1507222d53.md' -g '8648267cb5989c98.md' -g glossary.json .agents .. /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../materials/pharos_reference/AGENTS.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../materials/research_archive/AGENTS.md
../expert_guidance/GUIDANCE.md
../fact_graph/facts/edce6d1507222d53.md
../fact_graph/facts/f8b1ea68664329c2.md
../fact_graph/facts/8648267cb5989c98.md
../stages/20261013T030350Z/results/max/round35/dependency_graph/edce6d1507222d53.md
../stages/20261013T030350Z/results/max/round35/dependency_graph/f8b1ea68664329c2.md
../stages/20261013T030350Z/results/max/round35/dependency_graph/8648267cb5989c98.md
../stages/20261013T030350Z/results/max/round36/dependency_graph/edce6d1507222d53.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../stages/20261013T030350Z/results/max/round36/dependency_graph/f8b1ea68664329c2.md
../stages/20261013T030350Z/results/max/round36/dependency_graph/8648267cb5989c98.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../delivery/inputs/materials/research_archive/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/f8b1ea68664329c2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

 succeeded in 0ms:
---
fact_id: f8b1ea68664329c2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [edce6d1507222d53, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "SKS2014", "authors": ["E. A. Spence", "I. V. Kamotski", "V. P. Smyshlyaev"], "title": "Coercivity of Combined Boundary Integral Equations in High-Frequency Scattering", "arxiv": null, "year": 2014, "cited_for": "Author PDF dated 5 February 2014: Lemmas 2.1–2.2 and complete proofs, printed pp.14–15; Lemmas 2.5–2.6 and integrated proof, printed p.17. beta=0 and alpha_paper=alpha/2. Directly rederived identity and provenance; no convexity or high-frequency coercivity theorem used.", "grounding": "Targeted search_arxiv_theorems returned unrelated results; exact primary author PDF was opened, downloaded and read instead. No arXiv identifier is invented.", "pdf_sha256": "3494d4a10eb5ae8f6cd97a8ded5585f4fdea3d475466b20c1930597f45216e35", "url": "https://people.bath.ac.uk/eas25/SpKaSm13.pdf"}]
---

## statement
# Complete geometric-current and original-source negative-budget comparison

Fix k>0 and a unit vector d in R^3 before choosing the obstacles, and set
p(x)=exp(ik d.x), with coefficient exactly one. For j=1,2 let D_j be a
nonempty bounded open subset of R^3 with complete compact embedded
one-sided C-infinity boundary Gamma_j and connected own exterior
G_j=R^3\closure(D_j). Let U_j=p+s_j be locally H^1 up to its own wall,
solve (Delta+k^2)U_j=0 on G_j, and vanish on ALL Gamma_j. The scattered
fields are outgoing, meaning (partial_r-ik)s_j=o(r^-1) uniformly, and
have the same complete complex FF4 far field F:
s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).
Material and boundary connectedness are retained in the CB application;
the global formulas below do not need those additional assumptions.

Write nu_j for the material-outward normal, q_j=partial_nu_j U_j,
delta_j=d.nu_j, E for the unbounded component of G_1 intersect G_2,
O_j=G_j\closure(E), and u_j=U_j|O_j. The common field on E is U=p+s.
An empty O_j contributes zero in every integral. Set
t=d.x, y=x-td, partial_t=d.grad, grad_perp=grad-d partial_t,
mu=d.omega, w=1-mu, A=F/(4pi), D_S=(d-mu omega).grad_S2,
gamma=k/(16pi^2),
Fwd=2gamma k integral_S2 w|F|^2,
E_D=gamma k^2 integral_S2 w^2|F|^2,
Fgap=Fwd-E_D/k=gamma k integral_S2(1-mu^2)|F|^2.
All sphere integrals use ordinary area and all volume integrals use
Euclidean measure. Let B_R={|x|<R}, S_R=boundary B_R, with this same
origin throughout. Put z_j=p^-1 U_j=a_j+ib_j with real a_j,b_j,
v_j=(partial_t-ik)U_j=p partial_t z_j, and omit j on E.

For any Helmholtz field v define
T(v)=2Re(grad v tensor grad conjugate(v))
                  -( |grad v|^2-k^2|v|^2 )Id,
j_v=Im(conjugate(v)grad v),
P(v)=T(v)d-2k j_v,
Q_perp(v)=T(v)y+2Re(conjugate(v)grad v).
H_0^1(O) means the H^1 closure of smooth compactly supported functions
on O, without any boundary-regularity convention.

The following conclusions form one comparison theorem.

1. Complete filled current and weighted longitudinal stress.
Equality U_1=U_2 is used on E only. Each O_j is bounded and
u_j belongs to H_0^1(O_j), satisfying the weak Dirichlet Helmholtz
equation. Its zero extension has a compactly supported L^1 current
j_uj which is distributionally divergence free on R^3. For almost every
t its COMPLETE plane flux is zero:
integral_(d-perp) j_uj(td+y).d dy=0.
No equality between U_1 and U_2 in hidden common fluid is asserted.

For every real smooth h on a neighborhood of the bounded t-range of O_j,
integral_Oj h(t)(|v_j|^2-|grad_perp u_j|^2)
 =2 integral_Oj h(t)|partial_t u_j|^2
                      -(1/2)integral_Oj h''(t)|u_j|^2.
For each real C^3 function f on R define
A_j[f]=integral_Oj f'(t)(|v_j|^2-|grad_perp u_j|^2),
W_j[f]=integral_Gamma_j f(t)delta_j|q_j|^2.
For every enclosing R,
integral_(E intersect B_R) f'(t)(|v|^2-|grad_perp U|^2)
       +A_j[f]+W_j[f]=integral_SR f(t)P(U).omega.
Moreover
A_j[f]=2 integral_Oj f'|partial_t u_j|^2
                           -(1/2)integral_Oj f'''|u_j|^2.
Thus A_j[t]=2||partial_t u_j||_L2(Oj)^2, and for every fixed lambda>0,
f_lambda(t)=exp(lambda t)/lambda satisfies
A_j[f_lambda]=2 integral_Oj
           |partial_t(exp(lambda t/2)u_j)|^2>=0.
The exact gauge cancellation is
P(U_j)=2Re(grad z_j conjugate(partial_t z_j))-|grad z_j|^2 d,
so this stress has neither an incident self term nor an
incident-scattered cross term.

2. Actual-source compensation at infinity.
The complete own-wall source and strict identities are
U_j=p-S_jq_j,
S_jq_j(x)=integral_Gamma_j exp(ik|x-z|)q_j(z)/(4pi|x-z|)dS_z,
integral_Gamma_j delta_j|q_j|^2=-Fwd,
Im F(d)=gamma||F||_L2(S2)^2>0, and Fgap>0.
These are the actual source identities of fact edce6d1507222d53,
not restrictions imposed on a freely chosen outgoing field.

For R tending to infinity,
integral_SR t P(U).omega=(2E_D/k-Fwd)R+O(1),
lim_R R^-1 integral_(E intersect B_R)(|v|^2-|grad_perp U|^2)
                                                    =2E_D/k-Fwd.
For every fixed lambda>0 the entire exponential outer flux is
B_lambda(R):=integral_SR [exp(lambda t)/lambda]P(U).omega
 =-k^2|F(d)|^2 exp(lambda R)/(4pi lambda^3 R^2)
                                                    [1+O(R^-1)].
In particular
integral_(E intersect B_R) exp(lambda t)(|v|^2-|grad_perp U|^2)
       =B_lambda(R)-A_j[f_lambda]-W_j[f_lambda].
The positive filled square has fixed finite size, while this exact
outer compensation is negative and exponentially large.

3. Full transverse comparison, forward cross term and finite part.
Define
Y_j=integral_Oj |grad_perp u_j|^2,
Y_E(R)=integral_(E intersect B_R)|grad_perp U|^2,
W_perp,j=integral_Gamma_j(y.nu_j)|q_j|^2,
B_perp^s(R)=integral_SR Q_perp(s).omega,
C_F=2k integral_S2 mu Im(conjugate(A)D_S A)
   =k/(8pi^2) integral_S2 mu Im(conjugate(F)D_S F),
H_R=Re integral_SR conjugate(p)^2 s partial_r s,
S_E(R)=integral_(E intersect B_R)[2|grad b|^2-|v|^2].
For every enclosing R,
2Y_E(R)+2Y_j+W_perp,j=B_perp^s(R)-2Re F(d).
The forward cross contribution is exactly -2Re F(d), before taking a
limit. The complete asymptotics, including the angular finite part, are
B_perp^s(R)=2Fgap R+C_F+O(R^-1),  H_R=O(R^-1),
Y_E(R)=Fgap R+(C_F-2Re F(d)-W_perp,j-2Y_j)/2+O(R^-1),
2S_E(R)=B_perp^s(R)-2H_R-W_perp,j-2Y_j,
S_E(R)=Fgap R+(C_F-W_perp,j-2Y_j)/2+O(R^-1).
In particular W_perp,1+2Y_1=W_perp,2+2Y_2.
There is no omitted logarithmic term in these formulas.

All filled terms contain their own hidden-fluid fields. More precisely,
let H=(G_1 intersect G_2)\closure(E),
M_1^fluid=D_2 intersect G_1, M_2^fluid=D_1 intersect G_2.
Up to a null set O_j=M_j^fluid disjoint union H, so, for example,
Y_j=integral_Mj^fluid |grad_perp U_j|^2
                              +integral_H |grad_perp U_j|^2.
The same decomposition with the corresponding integrand applies to
A_j[f]. No term on H is identified across j or removed.

4. Full negative budget and signed remote compensation.
Fix a bounded open set Omega with closure in B_R0 for some R0>0, with
Omega subset E; Omega may be empty. Let (V_0,alpha_0) be a fixed real
smooth vector/scalar pair equal to (d,0) outside B_R0. Require B_R0 to
contain both closed materials. Let zeta be a fixed real smooth radial
cutoff, zero on B_R0 and one outside B_(2R0). For any real smooth pair
(V,alpha) equal to (d,0) outside a ball put
M=2sym(DV)+(alpha-div V)Id,
W=k^2(div V-alpha)-(1/2)Delta alpha,
B_(V,alpha)(U_j)=grad(conjugate(U_j)).M grad U_j+W|U_j|^2,
N_j[V,alpha]=integral_(Gj\closure(Omega))
  [grad(conjugate(U_j)).M_- grad U_j+W_-|U_j|^2]
                  +integral_Gamma_j(-V.nu_j)_+|q_j|^2.
For a real number c, c_+=max(c,0), c_-=max(-c,0).
For a real symmetric matrix M, M_- is its spectral negative part.
Thus N_j is the sum of the separate negative parts, not the negative
part of the signed sum.

Let chi be a fixed real smooth nonincreasing function on [0,infinity),
equal to one on [0,1] and zero on [2,infinity). Fix epsilon!=0, real.
For R>2R0 use
V_R=V_0+(epsilon/R)zeta(r)chi(r/R)y,
alpha_R=alpha_0+(2epsilon/R)zeta(r)chi(r/R).
On the complete shell A_R={R<|x|<2R},
integral_AR B_(VR,alphaR)(U)
 =-(epsilon/R)integral_SR Q_perp(U).omega
 =-2epsilon Fgap+O(R^-1).
On 2R0<r<R the added signed bulk is
(2epsilon/R)|grad_perp U|^2 and its integral is
2epsilon Fgap+O(R^-1). The fixed inner transition contributes O(R^-1).
The complete walls do not change, and the signed changes cancel.

Nevertheless the full budget N_j^(R):=N_j[V_R,alpha_R] obeys
N_j^(R)>=(8pi/3)k^2|epsilon|R^2
                       integral_1^2[-chi'(tau)]tau^3 d tau-O(R).

Even if alpha_R is replaced by
alpha_0+(epsilon/R)zeta(r)h(r/R,omega),
where h is any fixed real smooth bounded-derivative profile equal to
two near tau<=1 and zero near tau>=2, the signed shell formula persists,
and
liminf_R N_j^(R)/R^2>=k^2|epsilon|I_chi>0,
where
I_chi=integral_1^2 tau^2 d tau integral_S2
  tau^2 chi'(tau)^2 mu^2(1-mu^2) /
  [2 sqrt((chi(tau)+tau chi'(tau)(1-mu^2))^2
                   +tau^2 chi'(tau)^2 mu^2(1-mu^2))] d omega.
A zero numerator and denominator is assigned its continuous value zero.
The leading constant is independent of h; remainder constants can
depend on h. This includes alpha_R=div V_R on the remote shell.
With the same fixed radial profiles but a varying real amplitude
epsilon(R), the annular lower bound has error O(|epsilon(R)|R).
Consequently bounded full budget requires epsilon(R)=O(R^-2), and
the signed transverse effect 2epsilon(R)Fgap tends to zero.

5. Every nontrivial fixed compact scaled vector/scalar profile.
Keep the preceding base, Omega and zeta. Let
Z in C_c^infinity(R^3;R^3) and beta in C_c^infinity(R^3;R)
be fixed, not both zero; beta is not the imaginary gauge component.
For fixed real epsilon!=0 set
V_R=V_0+epsilon zeta(r)Z(x/R),
alpha_R=alpha_0+(epsilon/R)zeta(r)beta(x/R).
In profile coordinates xi define
c=beta-div_xi Z, M_prof=2sym(D_xi Z)+c Id,
sigma=sign(epsilon),
I_sigma[Z,beta]=integral_R3
       [d.(sigma M_prof)_-d+(sigma c)_+]d xi.
Then the full ACTUAL-field budget satisfies
N_j[V_R,alpha_R]=k^2|epsilon|I_sigma[Z,beta]R^2+O(R),
and I_sigma[Z,beta]>0.
This includes all fixed longitudinal components and all fixed scalar
adjustments. Constants are for the fixed geometry, source, amplitude
and profiles. No uniform assertion for changing scaled profiles or
noncompact cylindrical profiles is included.

6. Precise conditional collar consumer.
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
m_geo(x)=sqrt(1/4+b_geo(x+1)(x+2)).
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

Let Omega_s be this sector with 0<rho<s, Sigma_s its cap rho=s, and
Gamma_i^s its wall portions. Let n_i=-nu_i on its side walls and n_cap
be the unit outward cap normal. Set
V_loc=-sigma_side rho partial_rho,
alpha_loc=1 if sigma_side=+1 and 4 if sigma_side=-1,
E_s=integral_Omega_s |grad U|^2,
P_s=integral_Gamma2^s(-V_loc.n_2)|partial_n2 U|^2,
C(s)=integral_Sigma_s
             [T(U)V_loc+alpha_loc Re(conjugate(U)grad U)].n_cap.
Choose a fixed legal smooth extension (V_0,alpha_0) agreeing with this
pair near the closed collar and with (d,0) outside a ball, and take
Omega=Omega_s in the budget. Define the COMPLETE load for any such
extension by
L_j=integral_(Gj\closure(Omega_s)) B_(V,alpha)(U_j)
                            +integral_Gamma_j(V.nu_j)|q_j|^2-P_s.
For sufficiently small fixed s>0 the accepted identities are
C(s)>=P_s+E_s/2>0 and C(s)+L_j=-Fwd.
They imply, by the definition of the negative budget,
L_j>=-N_j-P_s,  C(s)+L_j>=E_s/2-N_j,
and consequently N_j>=E_s/2+Fwd.
An INDEPENDENT upper bound N_j<=E_s/2+E_D/k for one such j,s and
extension would therefore contradict Fgap>0. No such upper bound is
asserted. Equivalently the independent lower target
L_j>=-C(s)-E_D/k is still missing, and its exact same-state rate target
is lim_R S_E(R)/R<=0, whereas part 3 gives Fgap>0.
Every original-wall phase current is retained:
integral_Gamma_j delta_j
 Im(conjugate(q_j)(d-delta_j nu_j).grad_Gamma_j q_j)=-k Fgap.

This result evaluates this whole weighted/remote geometric
implementation. It neither proves A1/A2 or matching-pair exclusion nor
proves any general impossibility or general N/X/CB/SC uniqueness.
The compact-profile conclusion excludes neither noncompact cylindrical
tests nor profiles changing with R. No new incident field, hidden-fluid
identification, nonresonance, convexity, high-frequency condition or
general smooth-to-cosine reduction is imposed.

## proof
# Proof: complete geometric-current and source-budget comparison

The fact-graph predecessors are edce6d1507222d53 and
4cd51a75ed22d09d. The first supplies the actual compact-wall source
formula, smooth own-wall regularity, optical/force/strict-forward
identities, and its precisely conditional collar consumer. The second
supplies equality on E and the general filled H_0^1 entrance, at the
scope of arbitrary smooth original pairs with connected own exteriors.
No collar hypothesis is used to justify that general entrance.
No unpublished manuscript, MAIN17 or MAIN18 is used as a premise.

The signs in every own-exterior divergence theorem below are -nu_j on
the complete inner wall and +omega on S_R. All limits use the same
original-origin spheres and the original coefficient-one p.

## 1. Weak filled interface and current

For clarity, the mechanism of the accepted filled entrance in
4cd51a75ed22d09d is as follows. Away from the two original walls,
membership in a material or a component of common fluid is locally
constant. Thus boundary(O_j) is contained in Gamma_1 union Gamma_2.
The field vanishes on its own wall. A boundary point of O_j inside G_j
is on boundary(E) and the other original wall, so equality on E and
continuity up to that other wall force U_j=0 there. The zero extension
of U_j through its smooth own wall is Lipschitz on any fixed enclosing
ball, by the bounded smooth one-sided derivatives and zero trace.
Hence |u_j(x)|<=C dist(x,boundary O_j). If a distance cutoff removes
the strip of width epsilon, its derivative times u_j is bounded
uniformly and supported on a strip whose volume tends to zero.
The remaining cutoff errors in H^1 also tend to zero. Interior
mollification gives H_0^1(O_j), with its variational equation
integral_Oj grad u_j.grad conjugate(phi)
                 =k^2 integral_Oj u_j conjugate(phi).
This is the accepted construction, not an application of smooth
boundary regularity to O_j. All its components and all its eigenmodes
remain. Equality of the fields was only on E.

Fix any such O,u. Multiplication by a smooth function on its compact
closure preserves H_0^1, by the defining approximation. Test its weak
equation with chi u for a real compactly supported smooth chi. The
imaginary part is integral_O Im(conjugate u grad u).grad chi=0.
The zero-extended current is in L^1 by Cauchy--Schwarz and has bounded
support. This proves its distributional conservation on all R^3,
including the full interface.

Fubini gives an L^1, compactly supported function
J(t)=integral_(d-perp) j_u(td+y).d dy. Choose a transverse cutoff
identically one on the support of the current and test conservation
against that cutoff times an arbitrary compact smooth function of t.
Then integral J(t)chi'(t)dt=0. A one-dimensional distribution with
zero derivative is constant; an L^1 compactly supported constant is
zero. One can see the first assertion without regularity by convolving
J with an approximate identity: every resulting smooth function has
zero derivative, and passage to L^1 gives the assertion.

Thus integral_O h(t)j_u.d=0 for every smooth h on its t-range.
The algebraic identity
|(partial_t-ik)u|^2=|u_t|^2+k^2|u|^2-2k j_u.d
and the real part of the weak test h u give
integral h(|grad u|^2-k^2|u|^2)=(1/2)integral h''|u|^2.
Here integral h' Re(u_t conjugate u)=-(1/2)integral h''|u|^2
uses the H_0^1 zero extension; no filled boundary integral is introduced.
Subtract the transverse gradient energy to obtain part 1's weighted
identity. Approximation proves it also for the C^2 weights f' used
there.

The gauge equation is
Delta z+2ik partial_t z=0, so
Delta a=2k b_t, Delta b=-2k a_t.
Direct differentiation gives div T(U)=0 and div j_U=0 in own fluid.
Expanding grad U=p(grad z+ikdz) gives
j_U=Im(conjugate z grad z)+k|z|^2d
and, with exact cancellation of these current terms,
P(U)=2Re(grad z conjugate z_t)-|grad z|^2d.
Its d-component is |z_t|^2-|grad_perp z|^2, equal to
|v|^2-|grad_perp U|^2. At the whole own wall z=0 and
grad U=q_j nu_j, so P(U_j).nu_j=delta_j|q_j|^2.
Integrating div(fP)=f'P.d on the smooth own truncation gives the
displayed f identity. Splitting its volume into E and O_j is valid by
4cd51a75ed22d09d, without identifying any hidden-fluid values.
Apply the weak weighted identity with h=f' to evaluate A_j[f].

For f_lambda'=exp(lambda t), expand the square:
integral |partial_t(exp(lambda t/2)u)|^2
 =integral exp(lambda t)|u_t|^2
  +lambda integral exp(lambda t)Re(u_t conjugate u)
  +(lambda^2/4)integral exp(lambda t)|u|^2
 =integral exp(lambda t)|u_t|^2
                   -(lambda^2/4)integral exp(lambda t)|u|^2.
The weak zero-extension integration just proved justifies the second
equality even on the rough O. Twice this quantity is A_j[f_lambda].

## 2. Smooth actual far expansion and the forward exponential endpoint

Use the accepted source equation U_j=p-S_jq_j from edce6d1507222d53.
On a large sphere the source variable ranges over a fixed compact
smooth surface. Taylor expansion of
|r omega-z|=r sqrt(1-2omega.z/r+|z|^2/r^2)
and of its exponential and reciprocal is uniform, with any fixed
number of angular derivatives. Radial derivatives of the remainders
follow from the same expansion. It gives
s(r omega)=exp(ikr)[A(omega)/r+B(omega)/r^2+O(r^-3)].
Substitution in the Helmholtz equation shows
Delta_S2 A-2ik B=0, hence B=Delta_S2 A/(2ik).
This is not a hypothesis on an arbitrary uniform far remainder.

Write A_r=A+B/r+O(r^-2), so that
h=p^-1 s=exp(ik(r-t))A_r/r,
partial_r A_r=O(r^-2) with smooth uniform angular derivatives.
Put C_r=partial_r A_r-A_r/r. Computing the gradient and its d- and
radial components gives
grad h=exp(ik(r-t))/r
       [ik(omega-d)A_r+C_r omega+r^-1 grad_S2 A_r],
partial_t h=exp(ik(r-t))/r
       [-ik(1-mu)A_r+mu C_r+r^-1 D_S A_r],
partial_r h=exp(ik(r-t))/r[ik(1-mu)A_r+C_r].
Insert them in P. The resulting exact expression is
r^2 P.omega=
 -2k^2(1-mu)|A_r|^2+(2k/r)Im(conjugate(A_r)D_S A_r)
 -2k(1-mu)Im(conjugate(A_r)partial_r A_r)
 +mu|C_r|^2+(2/r)Re(C_r conjugate(D_S A_r))
                         -(mu/r^2)|grad_S2 A_r|^2.
In particular
r^2 P.omega=-2k^2(1-mu)|A_r|^2
 +(2k/r)Im(conjugate(A_r)D_S A_r)+O(r^-2)+O((1-mu)r^-2).
This explicit remainder is why the forward weighted limit is justified.

For the affine weight its leading term yields
integral_SR tP.omega=-2k^2 R integral_S2 mu(1-mu)|A|^2+O(1).
The definitions give
2E_D/k-Fwd=-2k^2 integral_S2 mu(1-mu)|A|^2.
The filled and wall terms for f=t are fixed finite constants, proving
the affine rate.

For the exponential limit, average over rotations about d. In polar
angle theta, D_S=-sin(theta)partial_theta. The averaged scalar
Im(conjugate(A_r)D_S A_r) is O(1-mu) near mu=1, uniformly in r:
the vector field D_S vanishes at the pole, and its first order tangent
Taylor terms have zero rotational average; every remaining term is
O(theta^2). The average of |A_r|^2 is
|A(d)|^2+O(1-mu)+O(r^-1). Away from a fixed cap the exponential is
smaller by exp(-c lambda R), which absorbs all fixed powers of R.

With eta=lambda R and v=1-mu, integration of
v exp(-eta v) on [0,2] gives
integral_S2 exp(eta mu)(1-mu)|A_r|^2
 =2pi exp(eta)|A(d)|^2/eta^2+O(exp(eta)/R^3).
The second term in the exact stress contributes
O(exp(eta)/(r eta^2))=O(exp(eta)/R^3).
The uniform O(r^-2) terms contribute O(exp(eta)/(r^2 eta)),
also O(exp(eta)/R^3); the w-weighted error is smaller.
Multiply by 1/lambda and the leading -2k^2, with r=R and
A(d)=F(d)/(4pi), to obtain
B_lambda(R)=-k^2|F(d)|^2 exp(lambda R)/(4pi lambda^3 R^2)
                                                    [1+O(R^-1)].
The accepted actual optical identity gives Im F(d)>0, so division by
this nonzero leading coefficient in the relative error is legitimate.
All constants here are for fixed lambda,k and actual source. The exact
weighted volume identity now gives the stated negative compensation.

## 3. Transverse stress with its actual cross term

Since Dy=Id-d tensor d and div y=2, contraction with the divergence-free
tensor T and differentiation of the scalar term give
div Q_perp(v)=2|grad_perp v|^2.
This computation holds for a Helmholtz solution v. As grad_perp p=0,
the divergence for U_j is 2|grad_perp s_j|^2.
The wall flux of Q_perp(U_j) is (y.nu_j)|q_j|^2. Therefore
2Y_E+2Y_j+W_perp,j=integral_SR Q_perp(U).omega.

The incident field satisfies Q_perp(p)=0 pointwise. The cross current
Q_cross=Q_perp(p+s)-Q_perp(s) has zero divergence. On the own wall,
s=-p and grad s=q_j nu_j-ikdp. Because d.y=0, expansion gives
(T(s)y).nu_j=(y.nu_j)|q_j|^2.
The scalar wall term is
2Re(conjugate(s)partial_nu_j s)=-2Re(conjugate(p)q_j).
Consequently Q_cross.nu_j=2Re(conjugate(p)q_j).
Integration on the own truncation gives exactly
integral_SR Q_cross.omega
 =2Re integral_Gamma_j conjugate(p)q_j=-2Re F(d).
The last equality is the complete accepted source representation at
the original origin. It holds at every enclosing R and is not replaced
by an outgoing norm.

Here is the full finite part of the remaining scattered stress.
For a sphere of radius R, set g=1-mu^2. The identities
y.grad s=Rg s_r-mu D_S s,
|grad s|^2=|s_r|^2+R^-2|grad_S2 s|^2
give exactly
Q_perp(s).omega
 =Rg(|s_r|^2+k^2|s|^2)-2mu Re(D_S s conjugate(s_r))
             -(g/R)|grad_S2 s|^2+2Re(conjugate(s)s_r).
Insert s=exp(ikR)(A/R+B/R^2+O(R^-3)) and its differentiated expansion,
then multiply by the sphere area R^2. The order R term is
2k^2 Rg|A|^2. The entire constant term is
4k^2 g Re(conjugate(A)B)-2k mu Im(conjugate(A)D_S A).
All remaining terms are O(R^-1), uniformly before angular integration:
the leading real part of ik|A|^2 is zero in the last scalar term.
Since B=Delta_S2 A/(2ik),
integral g Im(conjugate(A)Delta_S2 A)
 =-integral grad_S2 g.Im(conjugate(A)grad_S2 A)
 =2 integral mu Im(conjugate(A)D_S A).
There is no boundary on S^2 and grad_S2 g=-2mu(d-mu omega).
Thus the first constant integral is 4k integral mu Im(conjugate(A)D_S A),
leaving precisely C_F after the second one is subtracted.
Also k^2 integral g|A|^2=Fgap. This proves
B_perp^s(R)=2Fgap R+C_F+O(R^-1).
An exact volume-flux identity has furnished this expansion; no radial
integration of an uncontrolled r^-1 error is used. It therefore proves,
rather than assumes, the absence of a logarithmic term in Y_E.
Subtracting the two exact own-domain identities gives
W_perp,1+2Y_1=W_perp,2+2Y_2 with all filled terms present.

## 4. Gauge comparison and cancellation of the real forward term

On an own exterior write z=a+ib and define
K=b grad b-a grad a+2kab d.
The gauge equation gives
div K=|grad b|^2-|grad a|^2,
2|grad b|^2-|v|^2=|grad_perp U|^2+div K.
On the full own wall a=b=0, so K has zero trace. If h=p^-1s,
expanding a=1+Re h and b=Im h on a sphere gives the exact radial flux
K.omega=-Re[conjugate(p)(s_r+ikmu s)]
                         -Re[conjugate(p)^2 s s_r].
The first bracket is the radial Green current
conjugate(p)s_r-s partial_r conjugate(p), whose divergence is zero.
Its inner-wall integral is
integral_Gamma_j[conjugate(p)q_j-2ik delta_j]=-F(d),
because integral_Gamma_j nu_j=0 by the divergence theorem on the
bounded material. The outer K flux is consequently Re F(d)-H_R.

To bound H_R use the same smooth outgoing expansion:
R^2 conjugate(p)^2 s s_r
 =exp(2ikR(1-mu))[ik A^2+O(R^-1)]
with a uniformly smooth angular remainder and its first derivatives.
After rotational averaging its angular integral is an integral over
-1<=mu<=1 of a smooth coefficient with uniformly bounded derivative.
Integration by parts once in mu gives O(R^-1), retaining both endpoint
terms. The remainder contributes O(R^-1) even without cancellation.
Thus H_R=O(R^-1).

There is also an exact weak filled identity. The equation for
z=p^-1u on O and its zero trace allow the bilinear test z:
integral_O grad z.grad z=2ik integral_O z partial_t z=0.
Both equalities follow by H_0^1 approximation; the second is the
integral of partial_t(z^2)/2 for a compact zero extension.
The real part gives integral|grad a|^2=integral|grad b|^2.
Hence the filled integral of div K is zero and its full contribution
to integral[2|grad b|^2-|v|^2] is Y_j.

First integrate the K identity on the smooth own truncation, then
subtract this weak filled identity. It gives
S_E(R)=Y_E(R)+Re F(d)-H_R.
Combining it with the already evaluated transverse identity yields
2S_E=B_perp^s-2H_R-W_perp,j-2Y_j and its claimed finite part.
Thus the real forward term cancels only after its two exact
occurrences have both been computed. The decomposition of O_j into
M_j^fluid and H follows from the original material/fluid partition
apart from the two null walls; the field on H remains U_j separately.

## 5. Full variable-scalar stress and the meaning of the budget

For a real smooth vector V and scalar alpha, define
J_(V,alpha)(u)=T(u)V+alpha Re(conjugate(u)grad u)
                               -(1/2)|u|^2 grad alpha.
Expanding its divergence using Delta u=-k^2u gives exactly
div J=grad(conjugate u).[2sym(DV)+(alpha-div V)Id]grad u
                   +[k^2(div V-alpha)-(1/2)Delta alpha]|u|^2.
The two terms containing grad alpha.Re(conjugate u grad u) cancel.
At the entire zero Dirichlet wall only the tensor contribution remains,
and J.nu_j=(V.nu_j)|q_j|^2.

For method provenance this is the beta=0, alpha_paper=alpha/2
specialization of Lemmas 2.1--2.2 in E. A. Spence, I. V. Kamotski and
V. P. Smyshlyaev, Coercivity of Combined Boundary Integral Equations in
High-Frequency Scattering, author manuscript dated 5 February 2014,
printed pp.14--15, URL https://people.bath.ac.uk/eas25/SpKaSm13.pdf
(source key SKS2014; no identified arXiv id). The precise specialized
result used for comparison is: for a C^2 complex Helmholtz solution,
a real C^1 vector field and a real C^2 scalar, the displayed current
has the displayed divergence; on a bounded Lipschitz domain the
integrated equality holds when the field is C^1 up to the boundary,
the vector is continuous up to it with integrable derivatives and
the scalar is C^1 up to it with integrable Laplacian.
Their Lemmas 2.5--2.6, printed p.17, justify that integration.
The identity has been proved directly here. Our own smooth
truncations and smooth fields satisfy these hypotheses. The rough
filled sets were handled only by the preceding H_0^1 arguments.
No convexity or high-frequency coercivity result from this paper is
applied. Matlas did not return a matching theorem; the exact primary
author PDF and proofs were read instead.

The pointwise real symmetric inequality M>=-M_- and W>=-W_- explains
the definition of N. It includes separately every negative gradient
direction, negative potential, and negative complete-wall term.
Its quadratic forms are real on a complex gradient because M is real
symmetric. It is not permissible to cancel a negative matrix
contribution against a positive potential when bounding N.

## 6. Compact transverse dilation: the exact signed shell and natural cost

On A_R the base is (d,0), zeta=1. The difference current on S_R is
(epsilon/R)Q_perp(U), since chi=1 there and all its positive
derivatives vanish. It is zero on S_(2R), including the scalar-gradient
term, since chi and all its derivatives vanish there. Divergence on
A_R gives
integral_AR B_(VR,alphaR)(U)
                     =-(epsilon/R)integral_SR Q_perp(U).omega.
Parts 3--4 give its limiting value -2epsilon Fgap with O(R^-1) error.
On 2R0<r<R the perturbation is (epsilon/R)(y,2), whose divergence
density is exactly (2epsilon/R)|grad_perp U|^2. Its integral is
2epsilon Fgap+O(R^-1). The fixed inner transition has bounded
derivatives times epsilon/R, so it contributes O(R^-1).
It touches no original wall. Integration of the complete compact
difference current is zero, which also establishes exact signed
cancellation and extension invariance in this family.

For the natural scalar put tau=r/R, g=1-mu^2. Differentiation gives
d.M_R d=-(epsilon/R)tau chi' g,
W_R=(epsilon k^2/R)tau chi'g
                 -(epsilon/R^3)(chi''+2chi'/tau).
On the full shell the actual field and gradient are
U=p+O(R^-1), grad U=ikdp+O(R^-1).
For epsilon>0 keep the potential negative part, using (W_R)_- >=-W_R.
For epsilon<0 keep the matrix negative part, using (M_R)_- >=-M_R.
In the latter case the leading quadratic form is
-k^2 d.M_Rd; all mixed and scattered errors are O(R^-2) in density.
In both cases its integral is bounded below by
k^2|epsilon|R^2 integral_1^2(-chi')tau^3 d tau integral_S2 g-O(R).
The angular integral is 8pi/3. The scalar Laplacian costs only O(1).
This proves the stated natural-scalar lower bound on the full budget.
It does not contradict the finite signed shell limit, since the
opposite leading matrix/potential plane contributions cancel only
in the signed sum.

## 7. Scalar minimization and all mixed strain

For any real symmetric A, unit d and real c, diagonalize A. If its
eigenvalues are lambda_l and the squared d-projections are w_l,
then w_l>=0 and sum w_l=1. For c<=0,
max(-lambda_l-c,0)>=max(-lambda_l,0).
For c>=0,
max(-lambda_l-c,0)+c>=max(-lambda_l,0).
After multiplication by w_l and summation,
d.(A+c Id)_-d+c_+>=d.A_-d.
At c=0 there is equality, so zero is a pointwise minimizer of this
sum for fixed A. This uses every spectral component.

On the remote shell for the general scalar profile put
A_R^mat=2sym(DV_R), c_R=alpha_R-div V_R.
Then M_R=A_R^mat+c_R Id and W_R=-k^2c_R+O(R^-3).
The actual-field estimates above and M_R,c_R=O(R^-1) give
grad conjugate(U).(M_R)_-grad U+(W_R)_-|U|^2
                         >=k^2 d.(A_R^mat)_-d-O(R^-2).
Scalar negative part is a 1-Lipschitz function, which controls the
O(R^-3) potential error. No estimate of an outgoing-only field replaces
the incident plane in this inequality.

Away from y=0 use the orthonormal basis (d,e_rho,e_phi),
where e_rho=y/|y|. Define
A0=chi+tau chi'(1-mu^2),
C0=tau chi' mu sqrt(1-mu^2).
The d,e_rho block of A_R^mat is
(epsilon/R)[[0,C0],[C0,2A0]];
the remaining eigenvalue is 2epsilon chi/R and its eigenvector has
zero d-projection. The block eigenvalues before scaling are
A0 plus or minus sqrt(A0^2+C0^2).
Its absolute value has d,d entry C0^2/sqrt(A0^2+C0^2).
Since the d,d entry of the block itself is zero, its positive and
negative spectral expectations are equal. Thus for either sign of
epsilon
d.(A_R^mat)_-d
 =(|epsilon|/R)C0^2/[2sqrt(A0^2+C0^2)].
The value at A0=C0=0 extends continuously by zero.
No mixed strain entry is omitted.

Integrating gives the lower bound with I_chi. This integral is finite
because its integrand is continuous and bounded on a compact set.
It is strictly positive: chi' is negative on some open interval, and
mu can be restricted to (1/4,1/2), where C0 is nonzero on that interval.
The argument has constants depending on the fixed h but has a leading
coefficient independent of h. At the two endpoint spheres h=2 and 0
respectively with all derivatives constant, so the exact signed shell
identity is also unchanged. For a varying epsilon(R) the same shell
calculation has error at most C|epsilon(R)|R plus an O(|epsilon(R)|)
potential error. For large R the positive R^2 coefficient dominates.
Since all other contributions to N are nonnegative, bounded N implies
|epsilon(R)|<=C'/R^2. Its signed transverse effect therefore vanishes.

## 8. All nonzero fixed compact profiles and strict positivity

For the general Z,beta profiles, outside the fixed transition r<=2R0,
M_R=(epsilon/R)M_prof(x/R),
W_R=-(epsilon k^2/R)c(x/R)
                  -(epsilon/(2R^3))Delta_xi beta(x/R).
All profile derivatives and support radii are fixed. Write sigma for
sign(epsilon). Spectral homogeneity gives exactly
(M_R)_-=(|epsilon|/R)(sigma M_prof(x/R))_-.
Since U=p+O(r^-1) and grad U=ikdp+O(r^-1) there, the gradient density
differs from its plane value by at most
C R^-1(r^-1+r^-2). The potential has the same field error, and
replacing its negative part by (|epsilon|k^2/R)(sigma c)_+
adds at most C R^-3. Integration from 2R0 to C_0 R gives O(R)
for the field error and O(1) for the scalar Laplacian error.
The profiles vanish beyond that radius; the base coefficients already
vanish outside a fixed ball.

Inside the fixed transition all coefficient derivatives are uniformly
bounded as R grows, even if Z(0) is nonzero, so the actual-field budget
there is O(1). The fixed omitted Omega and every unchanged wall also
contribute O(1). This does not discard them: it bounds their complete
contribution at the order claimed. Changing variables x=R xi in the
plane term gives k^2|epsilon|R^2 I_sigma. The omitted fixed ball has
profile volume O(R^-3), affecting this leading expression by O(R^-1).
Together these estimates prove the full asymptotic with O(R) error.

It remains to prove strict positivity for every nontrivial profile,
not just a transverse subclass. Negating both profiles handles
sigma=-1, so suppose I_+=0. Its integrand is continuous and
nonnegative. Therefore everywhere c<=0 and d.(M_prof)_-d=0.
In particular d.M_prof d>=0. The identity
d.M_prof d-c=2partial_d(Z.d)
has a nonnegative left side. Its integral is zero by compact support
of Z. A continuous nonnegative function with integral zero vanishes,
so c=0, d.M_prof d=0 and partial_d(Z.d)=0 pointwise.
The positive and negative spectral expectations on d both vanish;
each spectral part is positive semidefinite, hence annihilates d.
Thus M_prof d=0. Compact support along each d-line and
partial_d(Z.d)=0 give Z.d=0. Now
M_prof d=partial_d Z+grad(Z.d)=partial_d Z=0,
so compact support along each d-line gives Z=0. Finally
c=beta-div Z=0 gives beta=0, contrary to the hypothesis.
This proves I_sigma>0 without an assumption about the direction of Z,
its divergence, or scalar adjustment.

## 9. Conditional consumer, original walls and exact limitations

Only now invoke the exact collar part of edce6d1507222d53. The local
parameters in this statement simply rename its parameters: c_i are
its a_i, epsilon_geo its epsilon, r_geo its r, and a_axis its rotation
axis. Every angle, side, lower actual jet, strict slope, no-extra-wall
and common-fluid hypothesis has been retained. Its accepted statements
give precisely C(s)>=P_s+E_s/2>0 and C(s)+L_j=-Fwd for the full
extension and complete own wall. They do not apply to an arbitrary
smooth crossing without this entrance.

Pointwise M>=-M_- and W>=-W_- yield the volume lower bound, and
V.nu_j>=-(-V.nu_j)_+ yields the complete-wall lower bound. Therefore
L_j>=-N_j-P_s and C+L_j>=E_s/2-N_j.
Inserting the accepted -Fwd equality gives
N_j>=E_s/2+Fwd. An independently obtained upper bound by E_s/2+E_D/k
would contradict the strictly positive Fgap. Neither the weighted
filled identities nor the remote profile test has proved such an
upper bound. The proposed complete L lower bound is equivalent,
using the same equality, to Fwd<=E_D/k, and part 3 identifies its
same-state rate as lim S_E/R<=0. These are conditional contrary
targets, not derived conclusions.

The complete wall phase-current equality is part 3 of
edce6d1507222d53 with its material-outward normals:
integral delta_j Im(conjugate(q_j)d_T,j.grad_Gamma_j q_j)=-kFgap.
The zero-filled plane current is instead the current of u_j itself;
its weak zero trace does not turn the phase of its normal derivative
into a nonnegative wall quantity. None of those derivatives or any
hidden-fluid component was deleted.

Parts 1--4 evaluate the exact compensation of the weighted comparisons;
parts 5--8 show why every fixed compact rescaled implementation pays
a positive quadratic negative-part budget on the unchanged incident
source. These conclusions concern the specified family and budget.
They give no sign for a different comparison in the fixed interaction
region, no assertion for changing profiles or noncompact cylindrical
ones, and no consequence of CB connectedness that would complete A2
or the original uniqueness theorem. This completes the integrated
comparison at its stated scope.

## intuition
The exact weighted currents preserve every original source and filled-fluid term. Their outer compensation is computable. Compacting these stresses leaves signed cancellation but every fixed nonzero compact profile pays a strictly positive R² cost in the full separate-negative-part budget on the coefficient-one incident plane.

exec
/bin/bash -lc 'cat ../fact_graph/facts/edce6d1507222d53.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof
# Proof

The only fact-graph predecessor is **8648267cb5989c98**, used solely with
all its original two-wall collar hypotheses. The one-obstacle calculations
are proved below. The nested statement of ccec61f8b1a236b2 is not enlarged
or used as a general-exterior premise.

## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as
integrals of kernels analytic in x and separated from their singularities.
The square-root and exponential power series of those kernels converge
uniformly on a sufficiently small complex neighborhood of each interior
point, uniformly in the boundary integration variable. Integration
preserves their convergent series. The solution is therefore real analytic.
This also supplies every interior derivative used in the bootstrap.
For an analytic solution in a connected open set, the set on which its
full Taylor jet vanishes is relatively closed by continuity and relatively
open by convergence of the Taylor series. If the solution vanishes on
one nonempty open subset, that set of jets is the whole connected set.

For precision, zero-far-field uniqueness used below has a short direct
argument from the same representation. Fix an enclosing sphere S_0.
An outgoing solution outside it equals its double-minus-single layer on
S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
in S^2 and y in S_0. Indeed
|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
and a convergent power series at t=0. Normal y derivatives have this
property as well. Thus there is a genuinely convergent expansion
v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
Substitution into the polar Helmholtz equation gives, for n>=0,
2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
If F_v=0, induction sets every a_n to zero. Convergence proves v=0
outside a sphere, and the interior analyticity argument proves v=0
throughout its connected domain of definition. This reasoning also
works on the unbounded common component E: only a full outer sphere
and then interior continuation in E are used, not regularity of boundary E.
For zero Dirichlet trace in a complete own exterior, the imaginary part
of Green's identity gives
k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
so the same argument gives outgoing Dirichlet uniqueness.

The existence of Lambda_G on smooth data follows from CWGLS2012
Theorem 2.10 and the regularity just checked; its normal is exactly nu.
No layer trace at a real interior eigenfrequency is inverted in this
proof. The representation formulas in the next section can equally be
obtained by Green on a large truncation with a small ball around x
removed. The small ball supplies the delta singularity, and the large
outgoing-outgoing flux tends to zero by the Sommerfeld condition.
All later far-field differentiations are of fixed compact-surface
integrals, not an assumed derivative of a merely pointwise asymptotic.

## 1. Complete objects and scope

Fix $k>0$, $d\in S^2$, and the coefficient-one incident field

\[
p(x)=e^{ikd\cdot x}.
\]

Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
smooth embedded one-sided boundary $\Gamma$ and connected own exterior

\[
G=\mathbb R^3\setminus\overline D.
\]

Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,

\[
(\Delta+k^2)U=0\quad\hbox{in }G,
\]

and $s$ outgoing. The material-outward unit normal is $\nu$, and

\[
q=\partial_\nu U.
\]

The complete boundary is always used. In a two-obstacle application every
formula in Sections 2–7 is applied separately in each original own exterior

\[
(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
\]

Equal far fields identify the fields only in the unbounded common component

\[
E\subset G_1\cap G_2.
\]

No equality on any hidden bounded common-fluid component is used. The CB
material and boundary connectedness assumptions are retained when this is
applied to the original project, but the one-exterior calculations require
only the hypotheses explicitly stated above. No real-frequency kernel is
removed and no interior layer operator is inverted.

Choose a unit rotation axis $a\in S^2$ and a center $o\in\mathbb R^3$.
Define

\[
X(x)=a\times(x-o),\qquad K=X\cdot\nabla,
\qquad \mathcal D=ik-d\cdot\nabla,
\]

and use the centered FF4 convention

\[
s(o+R\omega)=\frac{e^{ikR}}{4\pi R}F_o(\omega)+O(R^{-2}),
\qquad F_o(\omega)=e^{ik\omega\cdot o}F(\omega).
\]

Put

\[
c=e^{ikd\cdot o},\quad w(\omega)=1-d\cdot\omega,
\quad K_S=(a\times\omega)\cdot\nabla_{S^2},
\quad \gamma=\frac{k}{16\pi^2},\quad \beta=2\gamma.
\]

The two outgoing derivatives of the SAME scattered field are

\[
v_D=\mathcal D U=\mathcal D s,
\qquad v_K=KU-Kp=Ks.
\tag{1.1}
\]

Their complete original wall values and centered far fields are

\[
f_D=-\delta q,\quad A=ik wF_o,
\qquad f_K=\kappa q-P,\quad H=K_SF_o,
\tag{1.2}
\]

where

\[
\delta=d\cdot\nu,\quad \kappa=X\cdot\nu,\quad P=Kp.
\]

The letter $H$ here is a far field, not the metric coefficient in accepted
fact 8648267cb5989c98. The surface mean-curvature trace below is denoted

\[
h_\Gamma=\operatorname{div}_\Gamma\nu.
\]

The radiation object is the complete physical radiation matrix

\[
\mathsf R=
\begin{pmatrix}
 E_D&Z\\ \overline Z&E_K
\end{pmatrix},\qquad
E_D=\gamma\|A\|_2^2,\quad E_K=\gamma\|H\|_2^2,
\quad Z=\gamma\int_{S^2}H\overline A.
\tag{1.3}
\]

The placement of the off-diagonal entry is a convention; its determinant
and the quadratic minimum used below are unaffected. All sphere norms and
integrals use ordinary area. We derive its original-wall expression,
including the $K^2p$ source term, its strict comparison with the forward
loss, and the precise physical equality case. The latter is stronger than
an arbitrary-data Cauchy–Schwarz estimate: except for axial incidence on an
obstacle invariant under this exact rotation, the matrix is positive
definite. At the exact cosine collar of fact 8648267cb5989c98 we also obtain
a quantified local ORIGINAL WALL source mismatch for these two derivatives.

These controls do not by themselves give the signed lower estimate for

\[
L_j(s)\quad\hbox{or}\quad R_K(s)=-I_K-W_{K,\mathrm{rest}}.
\]

Section 9 records the exact conditional consumer and its retained joint kernel.

## 2. Complete own-exterior Green pairing and original source representation

Let $v$ be any smooth outgoing Helmholtz solution in this one original
exterior, with complete wall data $f=v|_\Gamma$, $g=\partial_\nu v$, and
centered far field $F_{v,o}$. Direct Green identities give

\[
\int_\Gamma f\overline q
=\overline c\,F_{v,o}(d)
-i\beta\int_{S^2}F_{v,o}\overline {F_o}.
\tag{2.1}
\]

Here is the single-exterior reconstruction rather than an enlargement of
the nested statement of fact ccec61f8b1a236b2. On the region between the
complete wall and a large sphere, integrate

\[
\overline U(\Delta+k^2)v-v(\Delta+k^2)\overline U=0.
\]

The fluid inner normal is $-\nu$, so its wall contribution is

\[
\int_\Gamma f\overline q.
\]

The part of the outer Green flux containing $\overline p$ equals

\[
-\overline c\,F_{v,o}(d).
\]

To verify the sign, the outgoing exterior representation is

\[
v(x)=\int_\Gamma
\{f(y)\partial_{\nu_y}\Phi_k(x-y)-\Phi_k(x-y)g(y)\}\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|}.
\tag{2.2}
\]

Its original-origin far field is

\[
F_v(\omega)=\int_\Gamma
[-ik(\omega\cdot\nu)f-g]e^{-ik\omega\cdot y}\,dS_y.
\]

Applying Green with the entire plane produces precisely the negative of
this expression in the outer flux. The outgoing/incoming part involving

\[
\overline s\,\partial_Rv-v\partial_R\overline s
\]

has limit

\[
\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
=i\beta\int F_{v,o}\overline {F_o}.
\]

This proves (2.1), with no shell, crossing continuation, or hidden-fluid
identification. Fixed-order differentiated far-field expansions follow
by differentiating (2.2) on a fixed enclosing surface; all its densities
are smooth and fixed.

The actual density $q$, not a free layer density, obeys

\[
s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
\qquad
F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
\tag{2.3}
\]

For example, insert $s|_\Gamma=-p$ and

\[
\partial_\nu s=q-\partial_\nu p
\]

in (2.2). The remaining plane representation is zero for $x\in G$,
giving (2.3). For x in the material, the exterior Green representation of s is zero.
Its densities are f=-p and g=q-partial_nu p. Hence
0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
The interior representation of the entire plane is
p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
\[
\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
\tag{2.4}
\]
Both formulas hold on every material component. This proves the interior
source identity without an assertion of analyticity through the wall.
If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
makes the extension locally H^1. For a compactly supported smooth test
function \(\psi\), integration by parts twice on G with inner normal
\(-\nu\) gives
\[
\langle(\Delta+k^2)\widetilde U,\psi\rangle
=\int_G U(\Delta+k^2)\psi
=\int_\Gamma q\psi.
\]
The term involving U times a normal derivative vanishes on the wall.
This is exactly the stated distributional equation.

No invertibility of the real-frequency single-layer trace has been used.
Any resonant nullspace of that trace remains; the physical $q$ is fixed
by the original solution and its normal derivative.

For the two original obstacles, (2.3)–(2.4) are two separate equations with
their own $q_j$. Equality of $F$ identifies their outgoing layer fields
in $E$; differentiation there is legitimate. A compact relative field

\[
\widetilde U_1-\widetilde U_2
\]

retains the difference on bounded common-fluid components and the actual
single field on each symmetric-difference component. Applying $K$ or

\[
\mathcal D
\]

to that distribution differentiates its two original surface sources; it
does not erase either source or any internal fluid component.

## 3. Nonaxial torque, its forward term, and center correction

Define the complete torque and the original wall source pairing

\[
W_K=\int_\Gamma\kappa|q|^2,
\qquad B_K=\int_\Gamma(Kp)\overline q,
\qquad z_K=\overline c\,(K_SF_o)(d).
\]

Equation (2.1) applied to $v_K$ gives

\[
W_K-B_K=z_K-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.
\tag{3.1}
\]

The complete nonaxial source can be evaluated from (2.3). Put

\[
b=a\times d,\qquad z=y-o.
\]

Then

\[
Kp(y)=-ik(b\cdot z)c e^{ikd\cdot z},
\]

whereas

\[
(K_SF_o)(d)=ik\int_\Gamma (b\cdot z)e^{-ikd\cdot z}q(y)dS_y.
\]

Consequently

\[
B_K=c\,\overline{(K_SF_o)(d)}=\overline {z_K}.
\tag{3.2}
\]

Combining (3.1) and (3.2), rather than deleting $Kp$, gives

\[
\boxed{
W_K=2\operatorname{Re}z_K
-i\beta\int_{S^2}(K_SF_o)\overline {F_o}.}
\tag{3.3}
\]

The integral is purely imaginary by integration by parts on the complete
sphere. This formula retains both signs of the angular spectrum and its
zero channel. With $K_SF_{o,m}=imF_{o,m}$, it reads

\[
W_K=2\operatorname{Re}z_K+\beta\sum_{m\in\mathbb Z}m\|F_{o,m}\|_2^2.
\tag{3.4}
\]

Smoothness of the actual far field justifies the weighted sum; no angular
mode is projected away. If $d\parallel a$, $Kp=0$, and $K_S$ has zero
tangent vector at $d$; hence $z_K=0$, while the scattered signed sum
in (3.4) remains.

The center correction in original-origin variables is

\[
e^{-ik\omega\cdot o}K_SF_o
=K_SF-ik(a\times o)\cdot\omega\,F.
\tag{3.5}
\]

In particular, the forward term is

\[
z_K=(K_SF)(d)-ik(a\times o)\cdot d\,F(d).
\tag{3.6}
\]

As a calibration, the complete force vector is

\[
\mathbf Q=\int_\Gamma\nu|q|^2
=-\beta k\int_{S^2}(d-\omega)|F(\omega)|^2d\omega.
\tag{3.7}
\]

It follows from (2.1) applied to

\[
ik(d\cdot e)U-e\cdot\nabla U
\]

for every real constant vector $e$. Formula (2.1) with $v=s$ and (2.3)
also gives the optical identity

\[
\operatorname{Im}F(d)=\gamma\|F\|_2^2.
\tag{3.8}
\]

Using (3.8) in (3.3)–(3.6) verifies

\[
W_{K,o}-W_{K,0}=-(a\times o)\cdot\mathbf Q,
\tag{3.9}
\]

as required directly by $a\times(x-o)=a\times x-a\times o$.
This sign check uses the full incident-response term, not only radiation.

For equal data, (3.2) makes the source pairings on the two walls the SAME
number, and (3.3) makes their complete torques the SAME number. Thus this
scalar source elimination reconstructs the accepted common torque balance;
it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.

## 4. The complete mixed boundary form, including its source terms

Write the tangential parts as

\[
d_T=d-\delta\nu,\qquad X_T=X-\kappa\nu.
\]

There is no division by $q$. Define the two real phase-current densities

\[
j_d=\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q),
\qquad j_K=\operatorname{Im}(\overline q\,X_T\cdot\nabla_\Gamma q).
\tag{4.1}
\]

They are smooth across every critical zero of $q$.

For a real Killing field $Y$, differentiating the Dirichlet condition
and the Helmholtz equation at the original wall gives

\[
\partial_\nu(Y\cdot\nabla U)
=Y_T\cdot\nabla_\Gamma q-h_\Gamma(Y\cdot\nu)q.
\tag{4.2}
\]

Indeed the tangential Hessian trace is $h_\Gamma q$, the normal second
derivative is $-h_\Gamma q$, the mixed Hessian with a tangent vector $T$
is $Tq$, and $(\partial_\nu Y)\cdot\nu=0$ for a Killing field. These
identities follow by twice differentiating $U|_\Gamma=0$, with the
second fundamental form convention

\[
\mathrm{II}(T_1,T_2)=(\partial_{T_1}\nu)\cdot T_2.
\]

Thus the actual derivative Cauchy data are

\[
\begin{aligned}
g_D:=\partial_\nu v_D
 &=ikq-d_Tq+h_\Gamma\delta q,\\
g_K:=\partial_\nu v_K
 &=X_Tq-h_\Gamma\kappa q-\partial_\nu P.
\end{aligned}
\tag{4.3}
\]

Here $d_Tq$ and $X_Tq$ abbreviate the respective tangential derivatives.

For two outgoing solutions $v_\ell,v_m$, complete exterior Green gives

\[
\int_\Gamma(\overline f_\ell g_m-f_m\overline g_\ell)
=i\beta\int_{S^2}F_m\overline {F_\ell}.
\tag{4.4}
\]

Its diagonal is

\[
\operatorname{Im}\int_\Gamma\overline f_\ell g_\ell
=\gamma\|F_\ell\|_2^2.
\tag{4.5}
\]

Inserting the FULL $f_K=\kappa q-P$ and (4.3), the mixed left side is

\[
\begin{split}
\int_\Gamma(\overline f_D g_K-f_K\overline g_D)
={}&\int_\Gamma[-\delta\overline q X_Tq
                  +\kappa q\,d_T\overline q+ik\kappa|q|^2]\\
&+\int_\Gamma\overline q\,[(d\cdot\nabla-ik)P].
\end{split}
\tag{4.6}
\]

To check the second line, before integration by parts it is

\[
\int_\Gamma[\delta\overline q\,\partial_\nu P
-ikP\overline q-Pd_T\overline q+h_\Gamma\delta P\overline q].
\]

Using

\[
\operatorname{div}_\Gamma d_T=-h_\Gamma\delta
\]

on the COMPLETE closed wall gives exactly the second line in (4.6).
For the actual coefficient-one plane,

\[
(d\cdot\nabla-ik)Kp=0,
\tag{4.7}
\]

because $Kp=-ik[b\cdot(x-o)]p$ and $b\cdot d=0$. The source therefore
cancels in this particular mixed form for a derived reason. It has not been
set to zero before the own-exterior calculation. In particular (4.7) does
not assert $Kp=0$.

Let

\[
Q_b=\int_\Gamma(b\cdot\nu)|q|^2,
\quad J=\int_\Gamma(\delta j_K+\kappa j_d),
\quad M_{DK}=kW_K-J.
\tag{4.8}
\]

The real part of (4.6) is

\[
\frac12\int_\Gamma(X_T\delta-d_T\kappa)|q|^2
=-\frac12Q_b.
\]

Here the symmetric second fundamental form cancels and

\[
X_T\delta-d_T\kappa=-(a\times d)\cdot\nu.
\tag{4.9}
\]

The imaginary part of (4.6) is $M_{DK}$. Consequently

\[
\boxed{Z=\frac{M_{DK}}2+\frac{iQ_b}{4}.}
\tag{4.10}
\]

On the sphere, this is also checked directly from

\[
K_Sw=b\cdot\omega,
\quad \operatorname{Re}\int w(K_SF_o)\overline {F_o}
=-\frac12\int(b\cdot\omega)|F_o|^2,
\]

and

\[
\int H\overline A=-ik\int w(K_SF_o)\overline {F_o}.
\]

In particular

\[
M_{DK}=\beta k\operatorname{Im}\int w(K_SF_o)\overline {F_o},
\quad Q_b=\beta k\int(b\cdot\omega)|F_o|^2.
\tag{4.11}
\]

There is a second direct source check of the entire complex mixed identity.
The field \(v_{DK}=\mathcal D KU\) is outgoing because
\(\mathcal D Kp=0\). Its far field is \(ik wH\), whose forward value is zero.
The actual complete wall trace is

\[
f_{DK}=ik\kappa q-\delta X_Tq-\kappa d_Tq
 +[h_\Gamma\delta\kappa-b\cdot\nu-\mathrm{II}(d_T,X_T)]q.
\tag{4.11a}
\]

Indeed \(d\cdot\nabla(KU)=(a\times d)\cdot\nabla U+
\nabla^2U(d,X)\), and the full normal/tangential Hessian decomposition
gives (4.11a). Since
\(d_T\kappa=b\cdot\nu+\mathrm{II}(d_T,X_T)\), integrating
\(\int f_{DK}\bar q\) once on the COMPLETE wall gives exactly the right
side of (4.6). Equation (2.1) for \(v_{DK}\) gives
\(\beta k\int wH\overline{F_o}\), the same complex right side as (4.4).
Thus both the transverse-force real part and the phase-current imaginary
part have been checked by a source-matched second-order derivative of the
same original field.

For the diagonal translation entry, (4.3)–(4.5) give

\[
\boxed{E_D=\int_\Gamma\delta(j_d-k|q|^2).}
\tag{4.12}
\]

For the diagonal rotation entry, expanding (4.5), using

\[
\operatorname{div}_\Gamma X_T=-h_\Gamma\kappa,
\]

and integrating once gives

\[
\boxed{E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}\int_\Gamma(K^2p)\overline q.}
\tag{4.13}
\]

The other source term is

\[
\operatorname{Im}\int_\Gamma\overline P\,\partial_\nu P=0,
\]

by Green inside the original material, since the entire field $P=Kp$
satisfies Helmholtz. Every component of the material is included. Explicitly,
with $z=x-o$,

\[
K^2p=[ik\{a(a\cdot d)-d\}\cdot z-k^2(b\cdot z)^2]p.
\tag{4.14}
\]

This source must also be kept under further differentiation: although
\(\mathcal D Kp=0\), the exact next commutator is
\[
\mathcal D K^2p=ik|a\times d|^2p.
\tag{4.14a}
\]
It follows by differentiating the polynomial in (4.14) along \(d\).
In particular the nonaxial calculation does not license a closure claim
that every iterated rotational derivative is annihilated by \(\mathcal D\).

Thus (4.13) uses only the original plane, its spatial derivatives, and the
actual original $q$. It requires no second incident direction. From (2.3),

\[
\int_\Gamma(K^2p)\overline q
=-c\,\overline{(K_S^2F_o)(d)},
\]

so the equivalent forward-source expression is

\[
E_K=\int_\Gamma\kappa j_K
-\operatorname{Im}[\overline c(K_S^2F_o)(d)].
\tag{4.15}
\]

Both (4.13) and (4.15) retain the complete source contribution.

## 5. A strict comparison with the original forward loss

The full forward loss is

\[
\mathrm{Fwd}=\beta k\int_{S^2}w|F_o|^2
=\frac{k^2}{8\pi^2}\int(1-d\cdot\omega)|F|^2>0.
\tag{5.1}
\]

The strict inequality holds for every nonempty original obstacle. If $F=0$,
outgoing uniqueness gives $s=0$, contradicting the nonvanishing plane on
the wall. A nonzero continuous far field cannot be supported at one point.

The original $d$-force is

\[
Q_d:=\int_\Gamma\delta|q|^2=-\mathrm{Fwd}.
\tag{5.2}
\]

Moreover,

\[
E_D=\gamma k^2\int w^2|F_o|^2
=k\vartheta_D\mathrm{Fwd},
\qquad
\vartheta_D=\frac{\int w^2|F_o|^2}{2\int w|F_o|^2}.
\tag{5.3}
\]

Since $0\le w\le2$ and $w(2-w)>0$ away from $\{d,-d\}$,

\[
0<\vartheta_D<1.
\tag{5.4}
\]

This factor is proved for the unchanged full source and all its angular
channels; it is not a parameter containing an unbounded error. The exact
strict gap is

\[
\boxed{
\mathrm{Fwd}-\frac{E_D}{k}
=\gamma k\int[1-(d\cdot\omega)^2]|F_o|^2
=-\frac1k\int_\Gamma\delta j_d>0.}
\tag{5.5}
\]

Thus the complete wall transport moment satisfies

\[
\int_\Gamma(d\cdot\nu)
\operatorname{Im}(\overline q\,d_T\cdot\nabla_\Gamma q)<0.
\tag{5.6}
\]

It is a phase-sensitive source constraint, separate from the pressure
moment (5.2). No sign for its contribution on a small wall portion follows.

The full Gram bound, now with its precise physical wall terms, is

\[
\boxed{M_{DK}^2+\frac{Q_b^2}{4}\le4E_DE_K
=4\vartheta_D k\mathrm{Fwd}\,E_K.}
\tag{5.7}
\]

Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
phase currents of the actual density. They are nevertheless consequences
of the original full source equations, not additional measured information.
Whether two-wall geometry forces an incompatible sign remains a separate
question.

## 6. The physical equality case: no nonaxial scattered rotation character

The following proof gives a source restriction beyond merely writing a
nonnegative abstract Gram form.

**Physical equality claim.** For any one obstacle satisfying Section 1, equality in
(5.7) occurs if and only if \(d\parallel a\) and the obstacle is invariant
under all rotations about the line \(o+\mathbb R a\). In that case \(H=0\),

\[
E_K=Z=0,\qquad E_D>0.
\]

In every other case the matrix (1.3) is positive definite. This is the equality assertion in part 3 of the statement.

Since \(A\ne0\), equality in its Cauchy–Schwarz determinant means

\[
K_SF_o=\zeta\,ik(1-d\cdot\omega)F_o
\tag{6.1}
\]

for some constant \(\zeta\in\mathbb C\). No angular spectral support has
been assumed. Integrating against \(\overline{F_o}\) on the COMPLETE
sphere, the left side is purely imaginary because \(K_S^*=-K_S\).
The right side has real part

\[
-k\,\operatorname{Im}\zeta\int w|F_o|^2.
\]

The integral is strictly positive by (5.1). Therefore

\[
\zeta\in\mathbb R.
\tag{6.2}
\]

Outgoing uniqueness on the original connected \(G\) now gives
\(Ks=\zeta\mathcal Ds\), or

\[
Ys=ik\zeta s,\qquad
Y_{\rm vec}=a\times(x-o)+\zeta d,\quad Y=Y_{\rm vec}\cdot\nabla.
\tag{6.3}
\]

The vector field underlying \(Y\) is a REAL affine Killing field. It has
a complete smooth flow on physical space.

Here is the crucial physical wall argument. If \(Y_{\rm vec}\cdot\nu\ne0\) at an
original boundary point, its flow from a sufficiently small wall patch,
for one sign of small time, maps diffeomorphically into an open part of
the OWN exterior. Along each such flow line, (6.3) and the smooth wall
trace \(s=-p\) give

\[
|s|=|p|=1.
\]

The phase rate \(k\zeta\) is real by (6.2), so the modulus is preserved.
Thus \(s\) has nonzero constant modulus on an open fluid set.

An outgoing Helmholtz field cannot have that property. On a small ball
inside the open set write \(s=e^{i\phi}\) with real smooth phase. Helmholtz
gives

\[
\Delta\phi=0,\qquad |\nabla\phi|^2=k^2,
\]

and hence

\[
0=\Delta|\nabla\phi|^2=2|\nabla^2\phi|^2.
\]

Thus \(s=e^{i(\xi\cdot x+c_0)}\) on that ball, with \(|\xi|=k\).
Interior real analyticity and connectedness extend this equality to all
of \(G\), contradicting outgoing decay. For completeness, interior
analyticity follows directly from Green representation on a small ball:
the kernels integrated on its boundary sphere are real analytic with
uniformly convergent local series at points strictly inside the sphere.
No boundary analyticity or physical continuation through material is used.

We conclude

\[
\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
\tag{6.4}
\]

Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
traces (1.2), gives

\[
(\kappa+\zeta\delta)q=Kp.
\tag{6.5}
\]

Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula

\[
Kp=-ik[(a\times d)\cdot(x-o)]p
\]

puts the entire original boundary in the affine plane
\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
material: the maximum and minimum of this nonconstant linear coordinate
on its compact closure occur on the boundary, so a constant boundary
coordinate would force the open material into that plane. Thus

\[
d\parallel a.
\tag{6.6}
\]

In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
and translates with constant axial velocity \(\zeta d\). Condition (6.4)
makes it tangent to the complete compact wall. Its flow therefore stays
on that wall for all real times: the intrinsic flow on a compact smooth
manifold is complete and agrees with the ambient affine flow. But the
axial coordinate of any orbit changes linearly at rate
\(\zeta(a\cdot d)\). Boundedness of the wall forces \(\zeta=0\).
Consequently \(Ks=0\) and \(X\) is tangent to the wall. The full rotation
flow preserves the wall and its material side, so \(D\) is invariant under
this exact rotation.

Conversely, if \(D\) is rotation invariant and \(d\parallel a\), the plane
is invariant under those rotations. Rotating the original solution and
using outgoing uniqueness gives \(Ks=0\). This yields \(H=0\) and the
claimed exceptional rank-one matrix. This proves the complete equality classification.

The same wall argument also proves a useful formulation of the source
rigidity. If for a real center \(o'\) and real number \(m\) the ACTUAL
scattered field satisfies

\[
[a\times(x-o')]\cdot\nabla s=im s,
\tag{6.7}
\]

then this real rotation is tangent to the entire wall. Tangentially
differentiating \(p+s=0\) gives
\(k\,d\cdot[a\times(x-o')]=m\) on the complete wall. Bounded nonempty
material again forces \(a\times d=0\), after which \(m=0\).
Tangency gives invariance of the complete wall under this rotation.
A continuous interior orbit cannot cross that invariant wall, and the
inverse flow gives equality of the rotated and original material.
Thus D is invariant about \(o'+\mathbb R a\). Thus the
nonaxial unit plane permits no scattered field with a single real
rotation character. Positive and negative \(m\), and the zero character,
are all included. The proof of the matrix claim above did not need to
project to any such channel.

In the exact cosine collar of accepted fact 8648267cb5989c98, the actual
second wall has

\[
\kappa_2=\sigma\tau\,\beta_\theta/N_\tau,\qquad
\beta_\theta=g'(\theta)\rho^4+O(\rho^6),\qquad
g(\theta)=\epsilon\cos(r\theta).
\]

Thus it is not invariant under this rotation, since \(g'\not\equiv0\).
The common radiation matrix for a hypothetical original pair in those
FULL accepted hypotheses is consequently positive definite even for
axial incidence. In particular

\[
M_{DK}^2+Q_b^2/4<4E_DE_K.
\tag{6.8}
\]

This is strictness for these two physical derived fields. It is not a sign for the torque or for the remaining wall.

## 7. A quantified original-wall mismatch in the exact accepted collar

This section uses fact 8648267cb5989c98 at its complete printed scope:
exact cosine walls, both possible angles and actual sides, full metric,
actual lower jet, strict slope, full-circle common-fluid sector, and no
other wall in the collar. It does not assert that general smooth X has
such a collar. Its established leading jet and normal formulas are used
as verified premises; no formal seed is substituted for the physical field.

Write $n_*\in\{3,6,\ldots\}$ for the actual least transverse order called

\[
q\quad\hbox{in part 4 of that accepted statement}.
\]

Keep its $\rho$, $\theta$, $R_c$, $\alpha$, $\sigma$, $\tau$,
and $\Gamma_2^s$. The actual normal derivative has

\[
q_2(\theta,\rho)=\rho^{n_*-1}Q(\theta)+O(\rho^{n_*}),
\qquad Q\not\equiv0,
\tag{7.1}
\]

uniformly with the derivatives used here. The leading $Q$ is a fixed
nonzero constant multiple of the accepted leading $A(\theta)$, because

\[
\partial_{\nu_2}U=-\sigma\tau n_*\cos(n_*\beta_0)
\rho^{n_*-1}A(\theta)+O(\rho^{n_*}),
\]

where $\beta_0=\alpha+(1-\tau)\pi/2$ and the cosine equals $+1$ or

\[
-1.
\]

The original surface area is

\[
dS_2=R_c(1+O(\rho))\,d\rho\,d\theta.
\]

Also

\[
\delta_0(\theta):=\delta_2(\theta,0)
=-\sigma[\sin\alpha\,d\cdot e_r(\theta)
                  +\cos\alpha\,a\cdot d].
\tag{7.2}
\]

The product $\delta_0Q$ is not identically zero. For nonaxial $d$, the
first factor is a nontrivial trigonometric polynomial with isolated zeros;
for axial $d$, it is the nonzero constant

\[
-\sigma\cos\alpha\,(a\cdot d).
\]

No quotient by this product is taken.

Define the exact local source mismatch of the two ACTUAL outgoing fields

\[
\mathcal B_s=\inf_{\zeta\in\mathbb C}
\int_{\Gamma_2^s}|f_K-\zeta f_D|^2dS.
\tag{7.3}
\]

It uses the wall values in (1.2), including $-Kp$, on the original wall.

There is a related source-domain obstruction that is important when using
this field in a boundary-control system. On the intersection circle
\(q_2=0\), while \(f_K=-Kp\) is nonzero at some circle points for nonaxial
\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
times \(q_2\), even allowing a complex scalar function. It is the legitimate
outgoing derivative \(Ks_2\) with its inhomogeneous original-plane trace;
it is not a rotation shape control with the original plane term deleted.
The axial case has \(Kp=0\) and is treated separately below.

For nonaxial $d$,

\[
f_K=B_0(\theta)+O(\rho),\qquad
B_0=-Kp|_{\rho=0},
\]

while

\[
f_D=-\rho^{n_*-1}\delta_0Q+O(\rho^{n_*}).
\]

On the circle

\[
\|B_0\|_{L^2(d\theta)}^2
=\pi k^2R_c^2|a\times d|^2.
\tag{7.4}
\]

Let $m=n_*-1\ge2$. The exact minimization formula

\[
\mathcal B_s=
\|f_K\|_{L^2(\Gamma_2^s)}^2
-\frac{|\langle f_K,f_D\rangle_{L^2(\Gamma_2^s)}|^2}
       {\|f_D\|_{L^2(\Gamma_2^s)}^2}
\tag{7.5}
\]

and the three leading radial integrals give

\[
\mathcal B_s\ge
R_c s\|B_0\|_2^2\frac{m^2}{(m+1)^2}+O(s^2).
\tag{7.6}
\]

More precisely the leading subtraction contains

\[
\frac{2m+1}{(m+1)^2}
\frac{|\langle B_0,-\delta_0Q\rangle|^2}{\|\delta_0Q\|_2^2},
\]

which is at most that coefficient times $\|B_0\|_2^2$. Thus for every
sufficiently small $s>0$, depending on this actual fixed field,

\[
\boxed{
\mathcal B_s\ge
\frac{\pi k^2R_c^3}{2}
\frac{(n_*-1)^2}{n_*^2}|a\times d|^2s>0.}
\tag{7.7}
\]

The use of the exact minimization formula controls all $\zeta$, including
minimizers growing like $s^{-m}$; no remainder uniformity in an unbounded

\[
\zeta
\]

has been assumed.

For axial $d$, $P=Kp=0$, but the nonrotating second wall still gives

\[
\begin{aligned}
f_D&=\rho^{n_*-1}C_D(\theta)+O(\rho^{n_*}),
&C_D&=-\delta_0Q,\\
f_K&=\rho^{n_*+4}C_K(\theta)+O(\rho^{n_*+5}),
&C_K&=\sigma\tau g'(\theta)Q(\theta).
\end{aligned}
\tag{7.8}
\]

Both $C_D$ and $C_K$ are nonzero functions. For $m=n_*-1$ and

\[
\ell=n_*+4,
\]

the same minimization gives the lower leading coefficient

\[
R_c\|C_K\|_2^2
\left[\frac1{2\ell+1}
-\frac{2m+1}{(m+\ell+1)^2}\right]
=\frac{25R_c\|C_K\|_2^2}
       {(2n_*+9)(2n_*+4)^2}.
\]

Therefore for all sufficiently small $s>0$,

\[
\boxed{
\mathcal B_s\ge
\frac{25R_c\|C_K\|_2^2}
 {2(2n_*+9)(2n_*+4)^2}s^{2n_*+9}>0.}
\tag{7.9}
\]

This supplies a local physical reason for the strict matrix in the axial
case too, with all radiation modes retained. These are estimates on the
complete small wall portion of the SAME field. They are not a short-arc
observability assertion or an arbitrary-data continuation bound.

They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
boundary source mismatch, not by itself a numerical lower bound on

\[
E_K-|Z|^2/E_D
=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
\tag{7.10}
\]

For this fixed two-dimensional outgoing span a finite boundary-to-far
comparison constant exists, by injectivity and finite dimensionality.
Defining that constant from the inverse radiation matrix would be
circular as a new quantitative estimate. No uniform or unproved bound on
it is inserted here. In particular (7.7)–(7.9) do not turn the collar
pressure into a global torque lower bound by shrinking $s$.

## 8. A genuine physical-source bound for the rotational norm

The norm introduced by (5.7) has an exact domain and source:

\[
E_K=\gamma\|F_{v_K,o}\|_2^2,
\qquad
v_K=Ks\text{ in the original }G,
\quad v_K|_\Gamma=\kappa q-Kp.
\]

It is not the norm of arbitrary cap data. Differentiating the actual
source representation (2.3) yields

\[
H(\omega)=ik\int_\Gamma
[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
\]

Cauchy–Schwarz on the complete original wall, followed by the exact sphere
integral of a squared linear coordinate, gives

\[
\boxed{
E_K\le\frac{k^3}{12\pi}
\left(\int_\Gamma|a\times(y-o)|^2dS_y\right)
\|q\|_{L^2(\Gamma)}^2.}
\tag{8.1}
\]

Indeed

\[
\int_{S^2}|(a\times\omega)\cdot z|^2d\omega
=\frac{4\pi}{3}|a\times z|^2.
\]

The remaining density is the physical original response, explicitly

\[
q=\partial_\nu p-\Lambda_G(p|_\Gamma),
\tag{8.2}
\]

where $\Lambda_G$ is the complete outgoing own-exterior Dirichlet-to-Neumann
map with normal $\nu$. This map is well defined at the fixed real $k$
by exterior uniqueness; (8.2) is just the actual scattered boundary datum

\[
s|_\Gamma=-p.
\]

Thus (8.1) is an actual-source norm bound; it does not invert a resonant
interior single-layer operator or assume that arbitrary far fields control
arbitrary boundary densities. It has no generally small coefficient relative
to $\mathrm{Fwd}$. Replacing its right side by a collar quantity or by

\[
o(\mathrm{Fwd})
\]

would require a further original-pair estimate, absent here.

## 9. Use with the complete remainder and the exact first unpaid inequality

Now retain ALL hypotheses and notation of fact 8648267cb5989c98 for the
original equal-data pair. Its verified relation is

\[
W_K=T_K(s)+W_{K,\mathrm{rest}},\qquad
|T_K(s)|\le MsP_s,
\tag{9.1}
\]

Here the accepted (K4) identity is
\[
I_K=\int_{S_R}\overline u(\Lambda_{\rm out}-\Lambda_{\rm out}^*)Ku
 -2\operatorname{Re}\int_{S_R}(Ku)\overline{b_p}=-W_K,
\quad b_p=(\partial_R-\Lambda_{\rm out})p.
\]
This is the source pairing defined in part 6 of the statement and
retains the plane and radiation contributions. The $M$ on the right
of (9.1) is the accepted geometric constant. The mixed
wall functional from (4.8) is the distinct quantity

\[
M_{DK}:=kW_K-J.
\]

Combining (9.1) with the COMPLETE joint bound gives

\[
\boxed{
|kW_{K,\mathrm{rest}}-J|
\le kMsP_s+
\sqrt{4\vartheta_D k\mathrm{Fwd}\,E_K-Q_b^2/4}.}
\tag{9.2}
\]

Under the exact collar, the square-root term is strictly larger than

\[
|M_{DK}|,
\]

by Section 6. The expression under the root is nonnegative by (5.7).
Equations (4.13), (4.15), and (8.1) specify and bound its complete physical
rotational norm, with all $p$, $q_j$, whole-wall, and geometric factors
retained. Formula (9.2) is an explicit joint phase-current/source constraint
on the remaining wall, rather than a sourceless angular identity.

It has NOT established either

\[
W_{K,\mathrm{rest}}=O(sP_s),\qquad
W_{K,\mathrm{rest}}\ge0,
\]

or a conflicting lower bound for $|-I_K-W_{K,\mathrm{rest}}|$. The exact
uncontrolled companion is

\[
J=\int_{\Gamma_2}[\delta_2j_{K,2}+\kappa_2j_{d,2}],
\tag{9.3}
\]

together with the explicitly sourced $E_K$. The accepted collar controls
weighted $|q_2|^2$, not this whole-wall tangential current.

For the stated conditional forward consumer, reconstruct the complete stress current in the
one exterior using the extension $(\widetilde V,\widetilde a)$ equal to the
accepted local fields near the collar and to $(d,0)$ near infinity. Its
divergence is

\[
\begin{split}
B={}&[2\operatorname{sym}D\widetilde V
-(\operatorname{div}\widetilde V)I+\widetilde a I]
:\operatorname{Re}(\nabla U\otimes\nabla\overline U)\\
&+[k^2(\operatorname{div}\widetilde V-\widetilde a)
-\tfrac12\Delta\widetilde a]|U|^2.
\end{split}
\]

Integration on the complete own exterior, subtracting the accepted collar
identity, yields

\[
C(s)+L_j(s)=Q_d=-\mathrm{Fwd}.
\tag{9.4}
\]

Here $L_j$ includes the full finite deformation region and the COMPLETE
original wall with its own field. If only the extension changes, its
current difference vanishes near the collar and infinity; the divergence
theorem gives zero change in the combined volume and wall terms. Thus

\[
\Delta L_j=0,\qquad L_1=L_2.
\]

Neither invariance is a new separating estimate.

The strictly smaller, fully sourced loss in (5.3) suggests the concrete
new target

\[
\boxed{L_j(s)\ge-C(s)-E_D/k.}
\tag{9.5}
\]

If the complete two-wall geometry and source equations independently imply (9.5),
then (5.4) and (9.4) contradict each other. This is a conditional source-absorption target
with the proved factor $\vartheta_D<1$.
However (9.5) is NOT proved by the matrix positivity. Using (4.12), (5.2),
and (9.4) shows its exact equivalent wall target:

\[
L_j+C+E_D/k
=\frac1k\int_{\Gamma_j}\delta_j j_{d,j}\ge0.
\tag{9.6}
\]

The original-source calculation (5.5) makes this same quantity strictly
negative. Thus (9.6) names the required NEW two-wall sign, not a consequence
of the source equation. No assumed positivity of it is hidden in the
derivation. The displayed identities give the stated conditional criterion and mixed constraint (9.2); the opposite lower estimate is not asserted.

There is also an exact limitation of the strict individual matrix in the
JOINT two-wall comparison. With \(Z\) as in (1.3), the matrix

\[
\mathsf R=
\begin{pmatrix}
E_D&Z\\ \overline Z&E_K
\end{pmatrix}
\]

represents
\(\gamma\|c_D A+c_KH\|_2^2=c^*\mathsf R c\)
for coefficient columns \(c=(c_D,c_K)^T\).
The radiation norm of the difference of derivative combinations on the
two original exteriors is exactly

\[
\gamma\|(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H\|_2^2
=
\begin{pmatrix}c_1\\c_2\end{pmatrix}^{*}
\begin{pmatrix}\mathsf R&-\mathsf R\\-\mathsf R&\mathsf R\end{pmatrix}
\begin{pmatrix}c_1\\c_2\end{pmatrix}.
\tag{9.7}
\]

Under the exact cosine hypotheses the individual matrix is positive
definite, but (9.7) still has the full two-dimensional diagonal kernel
\(c_1=c_2\). The matching spatial derivatives of the SAME original field
occupy precisely that kernel. Thus positive definiteness of the individual
matrix cannot be used to assert injectivity of the whole joint wall system.
The original wall conditions (1.2), not just radiation positivity, must
enter any new contrary estimate.


## 10. Exact details for the local expansion and complete finite load

This section supplies details at the two places where the preceding
proof uses the accepted collar or a compact deformation.

The collar application is only part 5 of the statement, with every
hypothesis displayed there. Fact 8648267cb5989c98 supplies the actual
analytic germ, its least order n_*, its leading meridian harmonic and
the complete metric/normal/pressure identities. In its statement
"q" denotes this least order; it is n_* here and never the wall density.
Its coefficient A is A_0 here. The H of the metric is H_c and the H of
the radiation matrix is K_SF_o. These different objects are not identified.

To derive the angular expansion directly, divide xi_2 by
e^{i alpha}t and use the Taylor inverse of xi+i a_1 xi^4. Since
exp(3i alpha)=eta is real, this gives
xi_2=e^{i alpha}t[1+iD_geo t^3+ig(theta)t^4+O(t^6)].
The remainder is analytic in t and theta on a full-circle tube,
uniformly with the theta derivatives used here. Hence
rho=|t|(1+O(t^6)), t=tau rho+O(rho^7), and
beta_tau=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6).
Consequently beta_theta=g'(theta)rho^4+O(rho^6),
1/N_tau=rho(1+O(rho^3)), and
kappa_2=sigma tau g'(theta)rho^5+O(rho^7).
The exact physical normal at rho=0 is
nu_2=-sigma(sin(alpha)e_r+cos(alpha)a).
These formulas prove (7.1), (7.2) and (7.8), with the accepted actual
jet and full metric, for both tau and both sigma. The angular function
Q is nonzero because cos(n_*beta_0)=+1 or -1 and A_0 is nonzero.
The zeros of g' are isolated; any continuous Q that is nonzero somewhere
is nonzero on an interval. Therefore ||g'Q||_2>0. The same reasoning
proves ||delta_{00}Q||_2>0, since delta_{00} is either a nonzero
constant or a nonzero trigonometric polynomial with isolated zeros.
In particular neither positive leading coefficient uses division at
a critical point.

For additional precision in (7.5), use the inner product
<f,g>=int f conjugate(g), linear in its first slot. If
f_D=rho^m C_D+O(rho^{m+1}) and
f_K=rho^ell C_K+O(rho^{ell+1}), in the actual measure
R_c(1+O(rho))d rho d theta, then
||f_D||^2=R_c||C_D||^2 s^{2m+1}/(2m+1)+O(s^{2m+2}),
||f_K||^2=R_c||C_K||^2 s^{2ell+1}/(2ell+1)+O(s^{2ell+2}),
<f_K,f_D>=R_c<C_K,C_D>s^{m+ell+1}/(m+ell+1)
                                              +O(s^{m+ell+2}).
The denominator has a strictly positive leading coefficient. Taking
the quotient in (7.5), and then applying
|<C_K,C_D>|^2<=||C_K||^2||C_D||^2, gives the leading positive difference
R_c||C_K||^2[(2ell+1)^-1-(2m+1)/(m+ell+1)^2].
In the nonaxial case ell=0, C_K=B_0 and m=n_*-1, so this difference is
R_c||B_0||^2 m^2/(m+1)^2. In the axial case ell=m+5 it is
25R_c||C_K||^2/[(2n_*+9)(2n_*+4)^2].
Half of each positive leading coefficient is a lower bound for all
s below a fixed positive threshold. This proves the stated constants,
including infima with unbounded minimizing zeta. The circle value
B_0=-ik R_c(d·e_theta)p gives
||B_0||^2=pi k^2R_c^2|a cross d|^2.

For the finite load, the precise variable-scalar current is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde, as in the statement. Differentiation using
Delta U_j=-k^2U_j gives exactly the displayed B(U_j); the two
grad a_tilde·grad|U_j|^2 contributions cancel. On every complete
original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
Outside the deformation region V_tilde=d and a_tilde=0, so B(U_j)=0.
The divergence theorem on the full own exterior truncated by S_R gives
int_{S_R}(T(U_j)d)·omega
 =int_{G_j intersect B_R}B(U_j)+int_Gamma_j(V_tilde·nu_j)|q_j|^2.
The constant-translation stress is divergence-free on the same own
exterior and has wall value (d·nu_j)|q_j|^2, so the left side equals
Q_d. Subtract the accepted identity
C(s)=P_s+int_Omega_s B(U) to obtain C(s)+L_j(s)=Q_d=-Fwd.
Only U_j on its own exterior is used, and Omega_s lies in E.

Such a multiplier extension exists: the physical vector associated to
rho partial_rho is the meridian vector whose complex coordinate is
mathfrak F'(xi)xi with xi=mathfrak F^{-1}(X_c+iY_c). It is smooth
through rho=0 and periodic in theta. Extend it inside a slightly larger
tube and multiply by a real smooth cutoff equal to one near the closed
collar, then interpolate with d; extend a_sigma with the same cutoff.
This alters no field or wall. For two choices the difference current
vanishes near the collar and near infinity. Its integrated divergence
therefore equals minus the complete difference wall term; subtracting
the zero collar integral proves delta L_j=0. Independence of R follows
from B=0 outside the deformation region. Equality of the common F and
common collar gives L_1=L_2. No inference about fields in hidden fluid
appears. Substitution of E_D=int delta j_d-kQ_d gives (9.6).

The joint block identity is simply the squared norm of the difference
of the two physical far-field combinations, with Rmat's stated
off-diagonal convention. A positive definite Rmat annihilates that
difference exactly when c_1-c_2=0. Thus the diagonal complex
two-dimensional kernel remains. This finishes all assertions, including
the explicit scope and conditional nature of the remaining consumer.

## intuition
The complete coefficient-one plane source makes equality of the translation and rotation radiation fields rigid: a real Killing flow crossing a physical wall would force the scattered wave to have constant modulus on an open fluid set. Full wall tangency then forces axial incidence and rotation invariance. The same original derivative traces have a quantitative mismatch on the exact accepted cosine collar; their full current matrix retains the source load and diagonal joint matching kernel.

exec
/bin/bash -lc 'cat ../fact_graph/facts/8648267cb5989c98.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 8648267cb5989c98
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [24e75b775030b033]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual-sector cap-to-wall stress and correlated rotational restriction

Fix k>0 and an arbitrary unit vector d in S^2 before choosing obstacles,
and let p(x)=exp(ik d.x), with coefficient one. For j=1,2 let D_j be a
nonempty bounded open subset of R^3, with complete embedded one-sided
C-infinity boundary Gamma_j=boundary(D_j). Assume each material is path
connected, each complete boundary is connected, and each own exterior
G_j=R^3\closure(D_j) is connected. Let U_j=p+s_j be its actual sound-soft
total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is
outgoing. Suppose their complete complex far fields agree in the
normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4pi r)+O(r^-2), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2, and let
U=U_1=U_2 on E. Equality here is the actual equality supplied by the
physical entrance in fact 24e75b775030b033; no equality on a bounded
common-fluid component is assumed. Write nu_j for the material-outward
unit normal and q_j=partial_nu_j U_j on the complete Gamma_j.

Here are the full local hypotheses at which that fact is used. Fix
R_c>0, kappa=1/R_c, o in R^3, and a positively oriented orthonormal frame
(e_x,e_y,a_axis), so e_x cross e_y=a_axis. Set Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y, and use the chart
    x=Phi(theta,X,Y)=o+(R_c-X)e_r(theta)+Y a_axis, R_c-X>0.
Assume the circle Phi(Theta,0,0) lies in Gamma_1 intersect Gamma_2
intersect boundary(E). Let alpha in {pi/3,2pi/3},
eta=cos(3alpha), zeta=sin(alpha), v_1=(1,0),
v_2=(cos(alpha),sin(alpha)), and let w_i be the positive pi/2 rotation
of v_i. For real a_1,a_2, nonzero real epsilon, and positive integer r,
the exact ORIGINAL sheet equations in a tube of the entire circle,
with their actual material/fluid sides, are
    Gamma_1: (X,Y)=t v_1+a_1 t^4 w_1,
    Gamma_2: (X,Y)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
    g(theta)=epsilon cos(r theta).
There are no further unspecified wall terms. Put
    D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0.
Assume an existing n in {3,6,9,...} satisfies mu(n) in {1,2,...},
and there is delta_0>0 with mu'(x)>=r/3+delta_0 for every x>=n.
The actual common one-sided transverse Taylor jet along the circle of
(1-kappa X)^(1/2)U has zero coefficients in all degrees below n.
This is a condition on the unchanged actual field.

Define z=X+iY, F(xi)=xi+i a_1 xi^4, and use its local inverse to write
xi=rho exp(i phi). Put
    lambda=|F'(xi)|, H=R_c-Re F(xi).
On a sufficiently small tube these are positive, independent of theta,
and the exact Euclidean metric and volume are
    lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.
The first original wall is the real xi axis. For tau in {+1,-1}, the
branch t of sign tau of the second wall is the exact polar graph
phi=beta_tau(theta,rho) of
    xi_2(theta,t)=F^(-1)(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Use a continuous unwrapped angle for each selected branch.

Set f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X,Y)=w_i.(X,Y)-f_i(theta,v_i.(X,Y)).
Let sigma=+1 if the actual own-fluid side of Gamma_2 is varphi_2<0,
and sigma=-1 if it is varphi_2>0. The actual own-fluid sides of BOTH
original walls determine an adjacent interval I(theta,rho) between a
constant first-wall ray and one second-wall branch beta_tau. Require
the resulting full-circle sector, for all sufficiently small rho>0,
to lie in E, and require that no other original wall enters that
collar. The statement applies to every one of the four adjacent
sectors when it is the sector selected by those actual sides and
satisfies this condition. The signs sigma,tau are fixed by this
choice; they are not modifications of the physical fields.

Define
    Omega_s={Phi(theta,Re F(rho exp(i phi)),Im F(rho exp(i phi))):
                   0<rho<s, phi in I(theta,rho), theta in Theta},
    Sigma_s=boundary(Omega_s) intersect {rho=s},
    Gamma_i^s=the original wall-i portion bounding Omega_s.
Let n_i be the outward normal of this sector on Gamma_i^s;
thus n_i=-nu_i there. Let (e_rho,e_phi,e_theta) denote the orthonormal
coordinate frame, and let n=e_rho on Sigma_s. Define
    V=-sigma rho partial_rho, a_sigma=1 if sigma=+1 and 4 if sigma=-1,
    K_vec=a_axis cross (x-o)=H e_theta, K=K_vec.grad=partial_theta,
    T(U)=2 Re(grad U tensor grad conjugate(U))
                          -( |grad U|^2-k^2|U|^2 )Id,
    J=T(U)V+a_sigma Re(conjugate(U)grad U).
All dot products, gradients, divergences, and surface measures are
Euclidean. The tensor contraction A:B is sum_(i,j) A_ij B_ij.
Write E_s=integral_Omega_s |grad U|^2 dx,
q_s=partial_n U on Sigma_s, and grad_C U for the full tangential
gradient of the cap, including both phi and theta derivatives.

There exists s_*>0, depending on this fixed geometry and the positive
actual analytic domain furnished by fact 24e75b775030b033, for which
all the following assertions hold for every 0<s<=s_*.

1. Exact wall weights, full strain, and cap coercivity.

Write beta=beta_tau and set
    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                        +(beta_theta/H)^2]^(1/2),
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
On the second wall,
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                         +(1/(lambda rho))e_phi
                         -(beta_theta/H)e_theta],
    V.n_1=0, V.n_2=tau rho beta_rho/N_tau<0,
    dS_2=lambda H S_tau d rho d theta,
    |partial_n2 U|^2=N_tau^2|U_phi|^2.
One may choose s_* so that -V.n_2>=(3|D|/8)rho^4. Define the exact
nonnegative pressure
    P_s=integral_Gamma2^s (-V.n_2)|partial_n2 U|^2 dS
       =integral_Theta integral_0^s
          [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2 d rho d theta.
In particular, no angular part of the physical normal derivative is
deleted.

For G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), and B_0=Re G(xi)/H,
the strain eigenvalues of V are -sigma c,-sigma c,sigma B_0. The exact
bulk B=div J equals
    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
       +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
       +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.                 (1)
Here U_X,U_Y are derivatives in the original circle chart. With
geometric extrema over the chosen closed collar, choose L so that
length I(theta,rho)<=L<pi and put
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2,
    C_cap=(H_max/H_min)(L/pi)^2.
The collar can be chosen to satisfy
    3/4<=c<=5/4, |B_0|<=1/4, k^2 C_P s_*^2<=1/15,
    H in [R_c/2,3R_c/2], lambda in [1/2,2], S_tau<=2,
    L<=5pi/6.
Then integral_Omega_s B >= E_s/2. These are bounds in the full
three-dimensional metric.

The complete outward cap current is
    C(s)=integral_Sigma_s [
           -sigma lambda s (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                         +a_sigma Re(conjugate(U)q_s)]dS.     (3)
It satisfies the exact identity and positive estimate
    C(s)=P_s+integral_Omega_s B >= P_s+E_s/2>0.                (5)
The cap and both side walls are the complete limiting boundary; no
angular caps are omitted. More precisely, for sigma=+1,
    P_s+E_s/2+(1/2)integral_Sigma_s lambda s |q_s|^2
       <=(1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,    (6)
and, for sigma=-1,
    P_s+E_s/2+integral_Sigma_s lambda s |grad_C U|^2
       <=integral_Sigma_s [
             2 lambda s |q_s|^2
                  +(k^2 lambda s+4/(lambda s))|U|^2].        (7)

2. Correlated genuine rotational flux.

The finite geometric constant
    M=sup_(theta,0<rho<=s_*) |beta_theta|/(rho^2|beta_rho|)
has the continuous limiting ratio |g'(theta)|/(3|D|) at rho=0.
The exact second-wall weight obeys
    K_vec.n_1=0,
    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|<=M rho (-V.n_2).                              (K1)
For the SAME actual field define
    T_K(s)=integral_Sigma_s (T(U)K_vec).n dS
          =2 Re integral_Sigma_s q_s conjugate(KU)dS.
Then
    T_K(s)=-integral_Gamma2^s (K_vec.n_2)|partial_n2 U|^2 dS,
    |T_K(s)|<=M s P_s.                                     (K2)
For every real eta_0 satisfying |eta_0|M s<=1/2, replacing V by
V+eta_0 K_vec and keeping the same a_sigma leaves the bulk (1)
unchanged and gives
    C(s)+eta_0 T_K(s)>=P_s/2+E_s/2.                         (K3)
This is a relation among correlated traces of one field.

3. Complete original-source and original-wall identities.

Fix any smooth real extension V_ext of the local V to physical space
which agrees with -(x-o) outside a ball containing both obstacles;
keep a=a_sigma constant. Such extensions exist. For any large
R_ext with that agreement near S_R={x:|x-o|=R_ext}, write
u=U|S_R, t=partial_R U|S_R. Let Lambda_out be the outgoing exterior
Helmholtz Dirichlet-to-Neumann map on this sphere and let
b_p=(partial_R-Lambda_out)p|S_R. Then
    t=Lambda_out u+b_p.
Define B_j=div[T(U_j)V_ext+a Re(conjugate(U_j)grad U_j)] on G_j,
W_j=integral_Gamma_j(V_ext.nu_j)|q_j|^2 dS, and
    Q_R=integral_S_R [
       R_ext(|grad_S u|^2-|t|^2-k^2|u|^2)+a Re(conjugate(u)t)]dS.
All original walls and their own fields satisfy
    Q_R-W_j=integral_(G_j intersect B_Rext(o)) B_j dx.
With Lambda=Lambda_out, the entire source functional is
    Q_R=R_ext integral_S_R(|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
         +a Re integral_S_R conjugate(u)Lambda u
         -2R_ext Re integral_S_R (Lambda u)conjugate(b_p)
         -R_ext integral_S_R |b_p|^2
         +a Re integral_S_R conjugate(u)b_p.                 (8)
For each j separately define the complete remainder
    D_j(R_ext,s)=integral_[(G_j intersect B_Rext(o))\closure(Omega_s)]
                         B_j dx+W_j-P_s.
Then the exact decomposition is
    Q_R=C(s)+D_j(R_ext,s), j=1,2.                            (9)
Outside E each integral uses only its own U_j. For j=2 the local
portion of W_2 is P_s; for j=1 the local first-wall portion is zero
and the term -P_s remains explicitly.

For this same actual source and every fixed such extension,
    Q_R=-(8pi/3)k^2 R_ext^3+O(R_ext^2),
    D_j(R_ext,s)=-(8pi/3)k^2 R_ext^3+O(R_ext^2)
as R_ext tends to infinity with s fixed. In the far region,
    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
        =-2k^2+O(1/|x-o|).
Thus the particular inward-dilation extension has a negative far bulk
and eventually negative complete remainder; the local coercivity does
not supply a nonnegative transfer for that extension.

For the same enclosing sphere define
    I_K=integral_S_R [conjugate(u)partial_R(KU)
                                        -(Ku)conjugate(t)]dS.
The map Lambda_out^* below is the adjoint with respect to sphere
surface area. The complete rotational source pairing is
    I_K=integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                        -2 Re integral_S_R (Ku)conjugate(b_p)dS
       =-T_K(R_ext),                                       (K4)
where T_K(R_ext)=2 Re integral_S_R t conjugate(Ku)dS is the
outer-sphere stress flux, distinguished from the small collar cap.
With
    W_K,rest=integral_(Gamma_2\Gamma_2^s)
                                  (K_vec.nu_2)|q_2|^2 dS,
one has
    T_K(R_ext)=T_K(s)+W_K,rest
             =integral_Gamma_1(K_vec.nu_1)|q_1|^2 dS,
    |-I_K-W_K,rest|<=M s P_s.                               (K5)
All terms refer to the complete original fields and walls. In
particular the outgoing radiation quadratic in (K4) is retained for
axial as well as nonaxial d.

4. Leading scale of the same actual field.

Let q be the least transverse order with a coefficient not identically
zero along the circle. Then q>=n, q in {3,6,9,...}, and for a nonzero
smooth periodic complex function A,
    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)).
Let ell_0 in {alpha,pi-alpha} be the limiting opening of the selected
sector and ||A||^2=integral_Theta |A(theta)|^2 dtheta. Uniform expansion
of this one actual germ gives
    E_s=R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2 s^(2q+3)
                                               +O(s^(2q+4)), (10)
and consequently
    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0, T_K(s)=O(s^(2q+4)).               (11)

This is one local intermediate restriction at the printed actual
entrance. It asserts no reduction of general smooth crossing walls
to this geometry, no equality in hidden fluid, no independently
realizable seed or arbitrary-data propagator, and no new incidence.
It gives no sign or bound for the complete remaining-wall torque in
(K5) and no source contradiction beyond the explicit limitation of
the specified inward-dilation transfer. It makes no existence or
triviality assertion about the analytic kernel of fact
24e75b775030b033, and proves no general uniqueness theorem.

The sole carrying predecessor is fact 24e75b775030b033. Its actual
analytic entrance and complete sphere source identity are used;
its finite-sum short-arc obstruction is not repeated here.

## proof
# Proof of the actual-sector cap-to-wall and correlated rotational restriction

The sole established predecessor used below is fact 24e75b775030b033, at its printed actual physical entrance and complete source interface. All new calculations belong to this one proof. The statement supplies the full hypotheses and definitions. R in the source formulas denotes the enclosing-sphere radius R_ext, distinct from the fixed circle radius R_c. The vector V in each complete-exterior calculation denotes its chosen extension V_ext. The slope parameter called delta in the inherited entrance paragraph is delta_0 in the statement; a later positive inner-cap cutoff delta is a separate integration parameter.

## 1. Fixed physical and geometric entrance

Use accepted fact 24e75b775030b033 only at its printed actual entrance:
fixed k>0 and d, p=exp(ik d.x), two original complete sound-soft obstacles,
equal complete far fields, equality on the unbounded common exterior E,
the exact analytic circle profiles with their actual material/fluid sides,
no other wall in the collar, and the actual lower-transverse-jet hypothesis.
The common field has a nonzero analytic germ and vanishes at least to the
printed n>=3 along the intersection circle. No common radius for other
fields is claimed. The short-arc obstruction itself is not used to prove
this estimate and is not being repeated.

In particular d is a unit vector, Gamma_j=boundary(D_j),
G_j=R^3 setminus closure(D_j), U_j=p+s_j is the actual total field in G_j,
U_j=0 on its COMPLETE Gamma_j, and s_j is outgoing. The original smooth
one-sided CB assumptions, including connected material, complete boundary
and own exterior, are retained. E is the unbounded component of G_1
intersect G_2 and U denotes U_1=U_2 there. The proof uses each U_j outside
E only in its own domain.

Write R_c for the circle radius, kappa=1/R_c, z=X+iY,
F(xi)=xi+i a_1 xi^4, z=F(xi), xi=rho exp(i phi). Here xi is complex,
whereas the later truncation parameter s is positive real. Take an
positively oriented orthonormal frame (e_x,e_y,a_axis),
with e_x cross e_y=a_axis, a point o, and
Theta is the angle circle R/(2pi Z). Set e_r(theta)=cos(theta)e_x+sin(theta)e_y and
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y. The original physical chart is

    x=o+(R_c-X)e_r(theta)+Y a_axis.

Let lambda=|F'(xi)|>0 and H=R_c-Re F(xi)>0. The EXACT Euclidean metric is

    lambda^2 d rho^2+lambda^2 rho^2 d phi^2+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.

Both coefficients are independent of theta. The first wall is the real
xi axis. With v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and w_i the positive
pi/2 rotation of v_i, put f_1=a_1 t^4 and f_2=a_2 t^4+g(theta)t^5;
the original walls are t v_i+f_i(theta,t)w_i. The
second wall in the xi coordinate is exactly

    xi_2(theta,t)=F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]),
    g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
    eta=cos(3alpha), alpha in {pi/3,2pi/3}.

Here a_1,a_2 are real, epsilon is real and nonzero, and r is a positive
integer. For the cited physical entrance, retain its existing integer
n in {3,6,...}, b=-8D/(kappa^3 sin(alpha)),
mu(x)=sqrt(1/4+b(x+1)(x+2)), mu(n) a positive integer, and
mu'(x)>=r/3+delta for x>=n with delta>0. The actual transverse jet of
(1-kappa X)^(1/2)U vanishes below n. None of these entrance hypotheses is
inferred from an arbitrary smooth CB pair.

To check the only asymptotic geometry used in the sign argument, inversion
of F gives F^{-1}(z)=z-i a_1 z^4+O(z^7). Substitution into the EXACT second
wall gives

    xi_2(theta,t)=exp(i alpha)[t+i D t^4+i g(theta)t^5+O(t^7)].

Here exp(3i alpha)=eta is real; this is precisely where D, rather than
a_2-a_1 for both angles, appears. For t=tau u, u>0, factoring tau gives
tau exp(i alpha)[u+i tau D u^4+i g(theta)u^5+O(u^7)]. Its modulus is
rho=u+O(u^7), with a strictly positive derivative for small u. Therefore
one can solve uniquely for u(theta,rho). All remainders and their needed
derivatives are uniform around the compact theta circle.

For t of sign tau in {+1,-1}, write its polar graph as
phi=beta_tau(theta,rho), using a continuous unwrapped angle. Local
inversion gives, with smooth uniform remainders,

    beta_tau=alpha+(1-tau)pi/2+tau D rho^3+g(theta)rho^4+O(rho^6),
    partial_rho beta_tau=3 tau D rho^2+4g(theta)rho^3+O(rho^5).

Hence tau partial_rho beta_tau <= (3D/2)rho^2 for a sufficiently small
positive collar. The full beta_tau, not this expansion, is used below.

The actual two own-fluid sides select one adjacent angular interval
I(theta,rho) between a ray of the first wall and one branch of the second.
It has length at most L<pi after shrinking. Require the full theta-circle
sector to lie in E. Put Omega_s={0<rho<s, phi in I(theta,rho), theta in Theta},
and first integrate over Omega_(delta,s) with delta>0. The first and
second original wall pieces, and BOTH caps rho=delta,s, form its complete
boundary. No other original wall occurs there.

This choice covers all four possible adjacent sectors. The branch sign
tau and the actual side sign sigma are not freely reassigned physical
data: the given original fluid sides determine them. Each first-wall ray
is constant (0, pi or 2pi in an unwrapped angle), while beta_tau is the
adjacent second-wall endpoint. Its outward angular sign is sigma tau.
The local estimates below actually require only this geometry, the
Helmholtz equation, both zero wall traces, and a vanishing inner-cap limit.
The accepted actual entrance supplies these for the one physical field
under its full printed assumptions. No assertion that every smooth X
pair has this chart is made.

## 2. Actual normals and the selected multiplier

In the original orthonormal frame E_X=-e_r, E_Y=a_axis, E_theta=e_theta,
set f_i(theta,t)=a_i t^4+1_(i=2)g(theta)t^5 and
varphi_i=w_i.(X,Y)-f_i(theta,v_i.(X,Y)). On wall i,

    grad varphi_i=w_i-(partial_t f_i)v_i
                     -(partial_theta f_i/H)E_theta.

The outward integration normal is the appropriate actual sign of this
vector divided by its full length. This includes the angular tilt of
wall 2. Set sigma=+1 when its fluid side is varphi_2<0 and sigma=-1 when
the side is varphi_2>0. In the conformal polar orthonormal frame,

    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                      +(beta_theta/H)^2]^(1/2),
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                          +(1/(lambda rho))e_phi
                          -(beta_theta/H)e_theta].

Choose V=-sigma rho partial_rho and constant a_sigma=1 if sigma=+1,
a_sigma=4 if sigma=-1. The first-wall weight is EXACTLY V.n_1=0.
The second-wall weight is

    V.n_2=tau rho beta_rho/N_tau
          =tau lambda rho^2 beta_rho/S_tau<0,
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).

Thus -V.n_2 >= [3|D|lambda_min/(2 S_max)]rho^4. With
dS_2=lambda H S_tau d rho d theta, the exact pressure is

    P_s=integral_wall2 (-V.n_2)|partial_n2 U|^2 dS_2
       =integral [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2
                                                        d rho d theta.

No component of the normal derivative is deleted.
In particular, differentiating the actual zero trace on wall 2 gives
U_rho=-beta_rho U_phi and U_theta=-beta_theta U_phi there, whence

    |partial_n2 U|^2=N_tau^2 |U_phi|^2.

The beta_theta contribution in this expression is retained. Replacing it
by a meridian normal derivative would change the pressure in the estimate.

## 3. Exact bulk and its coercivity

For the real stress tensor T=2 Re(grad U tensor grad conjugate(U))
-(|grad U|^2-k^2|U|^2)I and current

    J=T V+a_sigma Re(conjugate(U)grad U),

differentiate using (Delta+k^2)U=0. The divergence is

    B=[2 sym(DV)-(div V)I+a_sigma I]:Re(grad U tensor grad conjugate(U))
      +k^2(div V-a_sigma)|U|^2.

Set G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), B_0=Re G(xi)/H. The full Euclidean
strain of V has meridian eigenvalues -sigma c and angular eigenvalue
sigma B_0; it has no symmetric mixed entries. Consequently

    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
      +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
      +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.             (1)

This is exact in the physical circular metric. Choose the collar so that
3/4<=c<=5/4 and |B_0|<=1/4. For BOTH actual side choices,

    B >= (3/4)|grad U|^2-(15/4)k^2|U|^2.

Here is a direct strain check. In the physical complex meridian z, the
vector V has complex component -sigma G(F^{-1}(z)). Its complex derivative
is -sigma(1+xi F''/F'), whose real symmetric differential is -sigma c I_2.
In the angular direction, E_theta(V)=-(V_X/H)E_theta because
E_theta(E_X)=-E_theta/H. Since V_X=-sigma Re G, its angular strain is
sigma B_0. There are no symmetric meridian/angular cross entries. This
computes the full three-dimensional strain; it is not a two-dimensional
PDE approximation. The exact Laplacian in these coordinates is

    Delta U=(lambda^2 H rho)^(-1)
       [partial_rho(H rho U_rho)+partial_phi((H/rho)U_phi)]
           +H^(-2)U_theta_theta.

The coordinate change is theta-independent. All theta dependence of the
second wall remains in its exact boundary graph and full normal; no
theta-dependent flattening with unpaid mixed terms is performed.

At fixed (theta,rho), the function U vanishes at both endpoints of I.
The one-dimensional Dirichlet Poincare inequality, followed by comparison
of the actual metric weights, yields

    integral_Omega_s |U|^2 <= C_P s^2 integral_Omega_s |grad U|^2,
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2.

For completeness, translate an interval of length ell to (0,ell), put
omega=pi/ell and f(v)=sin(omega v)h(v). For a smooth complex f vanishing
at the two endpoints, h extends smoothly to the endpoints. Expanding
|f'|^2-omega^2|f|^2, and integrating the mixed term as the derivative of
omega sin(omega v)cos(omega v)|h|^2, gives exactly

    integral_0^ell (|f'|^2-omega^2|f|^2)
                   =integral_0^ell sin^2(omega v)|h'|^2 >=0.

The boundary term vanishes because sin(omega v)=0 there. Thus integral
|f|^2<=(ell/pi)^2 integral |f'|^2 for the actual smooth zero-endpoint
functions, with no external spectral estimate invoked. At fixed
(theta,rho), compare the largest weight H lambda^2 rho on the left with
the smallest weight H/rho multiplying |U_phi|^2 in the gradient energy.
The ratio is at most (H_max/H_min)lambda_max^2 rho^2. Integrating gives
the displayed C_P bound. The moving endpoints need no differentiation for
this estimate, so beta_theta has not been suppressed.

Shrinking once more so k^2 C_P s^2<=1/15 gives

    integral_Omega_s B >= (1/2)integral_Omega_s |grad U|^2.       (2)

All conditions can be imposed uniformly for 0<s<=s_* after fixing one
small s_*. For an explicit sufficient geometric package, also impose
H in [R_c/2,3R_c/2], lambda in [1/2,2], L<=5pi/6, S_tau<=2, and
k s_*<=1/(5 sqrt(5)), in addition to the c, B_0 and beta_rho conditions.
These are possible because their limits at rho=0 are regular and the
limiting opening is at most 2pi/3. Then C_P<=25/3, the mass-absorption
condition holds, and -V.n_2>=(3|D|/8)rho^4. The exact coefficient versions
are retained in (5)-(7).

All constants are geometric constants of this one fixed small domain;
there is no claim about arbitrary formal seeds or an inverse continuation.

## 4. Complete cap and the actual-field estimate

On Sigma_s={rho=s}, let n=e_rho, q_s=partial_n U and grad_C U be the full
two-dimensional cap gradient, with both phi and theta components. Since
V=-sigma lambda s n, its COMPLETE outward cap flux is

    C(s)=integral_Sigma_s [-sigma lambda s
                     (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                       +a_sigma Re(conjugate(U)q_s)]dS.       (3)

The inner cap contributes -C(delta). The first wall contributes zero,
and the second contributes -P_(delta,s). Thus

    C(s)-C(delta)-P_(delta,s)=integral_Omega_(delta,s) B.        (4)

The accepted actual analytic entrance gives U=O(rho^n), grad U=O(rho^(n-1))
uniformly around the circle. Therefore C(delta)=O(delta^(2n))->0; this is
an actual-field limit, not arbitrary Cauchy propagation. Equations (2)-(4)
give the first desired restriction

    C(s) >= P_s+(1/2)integral_Omega_s |grad U|^2.              (5)

In particular C(s)>0 for the nonzero actual germ, since its gradient
energy is positive. The second-wall pressure has
the explicit positive rho^4 weight above. Every original wall and cap
term is accounted for.

For sigma=+1, Young's inequality in (3), then the cap Dirichlet Poincare
inequality, improve (5) to

    P_s+(1/2)integral_Omega_s |grad U|^2
       +(1/2)integral_Sigma_s lambda s |q_s|^2
    <= (1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,       (6)
    C_cap=(H_max/H_min)(L/pi)^2.

For sigma=-1, the corresponding full-cap inequality is

    P_s+(1/2)integral_Omega_s |grad U|^2
       +integral_Sigma_s lambda s |grad_C U|^2
    <= integral_Sigma_s [2 lambda s |q_s|^2
                +(k^2 lambda s+4/(lambda s))|U|^2].          (7)

These are estimates of the SAME actual compatible field. They make no
linearity, closure or bounded-propagator assertion for an actual-data set.

To check the cap constants, use dS=lambda H s dphi dtheta. For sigma=+1,
Re(conjugate(U)q_s) <= (lambda s/2)|q_s|^2+|U|^2/(2lambda s).
The remaining mass term in (3) has favorable sign. Moreover,

    integral_Sigma_s |U|^2/(lambda s)=integral H|U|^2
       <= C_cap integral H|U_phi|^2
       <= C_cap integral_Sigma_s lambda s |grad_C U|^2.

For sigma=-1, the precise Young bound is
4 Re(conjugate(U)q_s) <= lambda s |q_s|^2+4|U|^2/(lambda s).
Substitution gives (7), including its retained value trace. At fixed
delta>0 the domain is piecewise smooth with transverse boundary edges,
so the divergence theorem has exactly the displayed face fluxes. The
only collapsed boundary is the inner cap already estimated explicitly.

## 5. Controlled rotation addition: a correlated torque-pressure bound

Let K=(a_axis cross (x-o)).grad=partial_theta be the genuine Euclidean
rotation, and write its vector as K_vec=H E_theta. The first original
wall has K_vec.n_1=0. On the second ORIGINAL wall, the full normal above
gives EXACTLY

    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|/(-V.n_2)=|beta_theta|/(rho |beta_rho|).

All theta dependence of beta comes from the exact g(theta), so its
expansion gives beta_theta=g'(theta)rho^4+O(rho^6), with a uniform
derivative remainder. Define the finite, purely geometric constant

    M=sup_{theta,0<rho<=s_*}
                      |beta_theta|/(rho^2 |beta_rho|).

The ratio extends continuously to rho=0 with limiting value
|g'(theta)|/(3|D|). Thus

    |K_vec.n_2| <= M rho (-V.n_2).                            (K1)

The actual cap rotational stress flux is

    T_K(s)=integral_Sigma_s (T K_vec).n
          =2 Re integral_Sigma_s q_s conjugate(KU).

Since K is Killing, div(T K_vec)=0. Its inner-cap flux is O(delta^(2n))
by the SAME actual entrance. Its first-wall flux vanishes and its entire
second-wall flux is (K_vec.n_2)|partial_n2 U|^2. Integration therefore gives

    T_K(s)=-integral_wall2 (K_vec.n_2)|partial_n2 U|^2,
    |T_K(s)|<=M s P_s.                                     (K2)

This is not a separate freely realizable angular trace. It is a signed
mixed cap pairing of the same U controlled by its own second-wall
pressure. In particular (10) below implies T_K(s)=O(s^(2q+4)), improving
the direct entrance bound O(s^(2q)). The constant here can depend on
the fixed actual field, as in (10).

Write E_s=integral_Omega_s |grad U|^2. Equivalently, for any real eta_0
with |eta_0|M s<=1/2, the real multiplier
V+eta_0 K_vec and the SAME constant a_sigma have exactly the same bulk B,
zero first-wall weight, and second-wall weight at most (V.n_2)/2<0.
They give the controlled family

    C(s)+eta_0 T_K(s) >= (1/2)P_s+(1/2)E_s.                 (K3)

No arbitrary field sums or angular-hull lower bound enter this argument.
This family is an internal consequence of the one exact
geometry/pressure estimate.

## 6. Source consumers and their first missing steps

Extend V smoothly in physical space from this local tube to -(x-o)
outside a ball containing the obstacles, and keep a=a_sigma constant.
Apply the stress identity separately to each ACTUAL own exterior G_j,
cut off by an enclosing sphere. All complete original wall terms remain:

    Q_R-integral_Gamma_j (V.nu_j)|q_j|^2=integral_G_j^R B_j,
    Q_R=integral_S_R [R(|grad_S u|^2-|t|^2-k^2|u|^2)
                                         +a Re(conjugate(u)t)],
    t=Lambda_out u+b_p.

Here nu_j is material-outward and U_j is used throughout its own fluid;
only the sphere data and the local E sector are common. In particular,
this formula never equates hidden-fluid restrictions of U_1 and U_2.
All sphere traces are smooth; no multiplication of rough abstract traces
is needed. With Lambda=Lambda_out, the functional is explicitly

    Q_R=R integral (|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
          +a Re integral conjugate(u)Lambda u
          -2R Re integral (Lambda u)conjugate(b_p)
          -R integral |b_p|^2+a Re integral conjugate(u)b_p.    (8)

Every integral in (8) is on S_R. In particular its source cross term is
not inferred to vanish for an axial incident wave. This candidate uses
a virial current rather than a rotation; its non-Killing defect is the
full volume density B already displayed, including the cutoff region.

There is a smooth extension of V: its physical meridian expression
-sigma F'(F^{-1}(z))F^{-1}(z) is regular at rho=0, and a smooth cutoff
inside a slightly larger tube joins it to -(x-o). This changes neither
field nor wall. Write

    W_j=integral_Gamma_j (V.nu_j)|q_j|^2,
    D_j(R,s)=integral_{(G_j intersect B_R(o)) setminus closure(Omega_s)}
                                                       B_j dx+W_j-P_s.

The first integral in D_j is over the set difference, not a difference
of fields. Subtraction of the local identity (4), after delta->0, from
the complete own-exterior identity gives EXACTLY

    Q_R=C(s)+D_j(R,s).                                      (9)

For j=2, W_2 contains the local wall pressure P_s and the remaining
complete original wall. For j=1, its local first-wall part is zero and
the retained -P_s comes from the second original wall as an interior
interface of G_1. U_1 is valid on both sides of that interface inside
its own fluid; U_2 is never substituted in hidden regions. A source
contradiction would need D_j(R,s)>=0 or another quantitative lower bound
strong enough to force Q_R>=0. The local estimate proves neither.

That sign is not available. Directly on the original p+s,

    Q_R=-(8 pi/3)k^2 R^3+O(R^2)<0,

where the O(R^2) includes the complete incident-response and outgoing
terms. Moreover, in the region where V=-(x-o),

    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
       =-2k^2+O(1/|x-o|).

Thus the direct nonnegative-bulk transfer candidate fails on the SAME
actual source, independently of the local wall estimate. A renormalized
or differently signed exterior consumer would require another proved
restriction; none is asserted here. This is a precise remaining defect,
not a physical counterexample or a no-go theorem for all multipliers.

Here is the complete large-sphere calculation used in this test. The
plane has partial_R p=ik(d.omega)p and
|grad_S p|^2=k^2[1-(d.omega)^2], so its exact contribution is
-2k^2 R^3 integral_S2 (d.omega)^2=-(8pi/3)k^2 R^3; its a term has zero
real part. The actual outgoing response and its gradient are O(1/R)
uniformly. These bounds can be obtained directly by representing s_j
outside one fixed enclosing sphere S_0 as

    s_j(x)=integral_S_0 [s_j(y)partial_ny Phi_k(x-y)
                              -Phi_k(x-y)partial_ny s_j(y)]dS_y,
    Phi_k(z)=exp(ik|z|)/(4pi|z|),

Here n_y is the normal pointing out of the fixed ball. To derive this
representation, apply Green's second identity for s_j(y) and
Phi_k(x-y), with (Delta_y+k^2)Phi_k(x-y)=-delta_x, on the annulus
between S_0 and a sphere of radius L, with a small ball around x
removed, and then let the small-ball radius tend to zero. The
small-ball flux gives s_j(x). On the outer sphere the expression
s_j partial_L Phi_k-Phi_k partial_L s_j tends to zero after integration:
write it as s_j(partial_L Phi_k-ik Phi_k)
-Phi_k(partial_L s_j-ik s_j). For x fixed, Phi_k=O(L^-1),
partial_L Phi_k-ik Phi_k=O(L^-2), the stated far field gives
s_j=O(L^-1), and the Sommerfeld condition gives
partial_L s_j-ik s_j=o(L^-1) uniformly. The two surface integrals
are O(L^-1) and o(1). The inner-annulus normal is -n_y, giving the
printed signs. One may now differentiate the finite S_0 integral in x;
for x far from S_0 its kernel and first x derivatives are uniformly
O(1/|x-o|). The fixed smooth densities therefore give
s_j=O(1/|x-o|) and grad s_j=O(1/|x-o|), which are the only outgoing
bounds used here. Thus the virial quadratic of the outgoing response is O(R),
the entire cross term is O(R^2), and the scalar a term is at most O(R).
The original p+s, not p alone, is used in the conclusion. The same bounds
give the pointwise exterior bulk -2k^2+O(1/R). In particular no choice of
constant a repairs this leading sign: the a-dependent terms cancel on
the original unit plane. Since W_j and P_s are fixed compact integrals,
D_j(R,s)=-(8pi/3)k^2R^3+O(R^2). This is the explicit unabsorbed quantity.

There is also a precise full-source consumer for the rotational part
(K2). Denote the exterior rotational flux by T_K(R), where now R is the
enclosing-sphere radius. On the sphere K commutes with partial_R and the
outgoing spherical map Lambda, and its surface adjoint is -K. Hence the
complete Green flux is

    I_K=int_S_R [conjugate(u)partial_R(KU)-(Ku)conjugate(t)]
       =int_S_R conjugate(u)(Lambda-Lambda^*)Ku
                              -2 Re int_S_R (Ku)conjugate(b_p)
       =-T_K(R).                                          (K4)

To justify the stated commutations, rotations about a_axis preserve the
sphere, the constant-coefficient Helmholtz equation, and the outgoing
condition. The outgoing solution used to define Lambda therefore
intertwines the rotation action on its smooth boundary traces;
differentiating the rotation action gives K Lambda=Lambda K. The radial
normal derivative is invariant under the same action. The rotation
flow preserves sphere area, so differentiation of the integral of a
product gives the surface identity int f K h=-int (K f)h. These
identities apply to the smooth traces u,t,b_p used here.

For the source terms, integrate K in int conjugate(u)K b_p on the CLOSED
sphere; it becomes minus the conjugate of int (Ku)conjugate(b_p).
For the radiation term, move Lambda from the conjugated slot using its
adjoint. The last equality follows by integrating K in the full t term.
This reconstructs all signs without assuming that a wall-adapted flow is
a symmetry. The radiation quadratic remains even for axial incidence;
neither its sign nor its vanishing is supplied by the local estimate (K2).

Let Gamma_2^s be the second original wall piece bounding Omega_s. The
complete own-exterior Killing balance and the local identity in (K2) give

    T_K(R)=T_K(s)+W_K,rest,
    W_K,rest=int_(Gamma_2 setminus Gamma_2^s)
                                 (K_vec.nu_2)|q_2|^2,
    |-I_K-W_K,rest| <= M s P_s.                            (K5)

The complete first-wall balance is simultaneously
T_K(R)=int_Gamma_1(K_vec.nu_1)|q_1|^2; its local first-wall portion is zero.
Both ORIGINAL walls and the full original source are thus explicit.
Equation (K5) is the exact interface left by the local correlated
restriction. No estimate or sign for W_K,rest, or incompatibility of the
complete expression (K4) with that interval, is proved. Dropping W_K,rest
would be an unjustified global-wall replacement. This second consumer
avoids the growing virial background but has a different unpaid complete
wall/source term. It is not declared impossible, and no axial cancellation
of the radiation quadratic is assumed.

## 7. Actual leading-jet test: shrinking the collar does not close the gap

This check uses the leading jet of the SAME actual analytic germ; it
neither selects a new seed nor assumes that a formal seed is realizable.
Let q be its least nonzero transverse order. Multiplication by the
accepted conjugating factor and the map F, tangent to the identity,
preserve that order. The lowest-order PDE makes this homogeneous term
meridian harmonic. Its zero trace on the straightened first ray removes
the cosine harmonic, and the second tangent ray requires sin(q alpha)=0.
Consequently q is a positive multiple of 3 and

    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)),

where A is a smooth nonzero periodic coefficient of this actual field.
The signs of the ray and an overall scalar are included in A. Let ell_0
be the limiting opening, alpha or pi-alpha, and let
||A||^2=integral_Theta |A(theta)|^2 dtheta. Direct integration of this fixed
jet gives

    E_s:=integral_Omega_s |grad U|^2
      =R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2
                                  s^(2q+3)+O(s^(2q+4)).      (10)

Indeed the leading meridian gradient has squared norm
q^2 rho^(2q-2)|A|^2; the leading cap radial/tangential stress difference
integrates cos(2q phi) to zero between adjacent nodal rays. The remaining
a_sigma term integrates sin^2(q phi) to ell_0/2. On wall 2 the leading
normal derivative has magnitude q rho^(q-1)|A|, while
-V.n_2=3|D|rho^4+O(rho^5) and dS_2=R_c(1+O(rho))d rho dtheta.
These observations give every coefficient in (10).

In particular,

    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0.                                 (11)

The coercive estimate has a strictly positive leading cap-energy term,
while its wall-pressure information first enters three radial orders
later. Thus neither sending s to zero nor merely tightening the inner-cap
limit turns (5) into field vanishing. The strict angular slope is retained
in the entrance but supplies no additional inequality in this proof.
Using it to remove the leading energy or control the complete defect in
(9) is an unpaid further step, not an inferred consequence of (10).

All estimates use the same actual field. In particular E_s>0: if its
nonnegative integrand were identically zero, U would be constant on
the connected open sector, its two zero wall values would make that
constant zero, and the nonzero analytic germ supplied by fact
24e75b775030b033 would vanish on an open subset, a contradiction.
The real-analytic identity assertion follows directly by overlapping
convergent Taylor neighborhoods. No equality of physical restrictions
outside E is used in this argument. The source and remaining-wall
terms in (8), (9), (K4), and (K5) are retained exactly. The computed
negative far bulk concerns the stated inward-dilation extension only;
it is not a universal obstruction to different source consumers.

## intuition
The exact first-wall conformal radial multiplier has positive full-gradient bulk after angular Dirichlet absorption and a negative second-wall flux of order rho^4. The same pressure bounds the genuine rotational cap flux. Full original-source and remaining-wall terms delimit the actual local scope.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md .agents /home/ddd/src/Pharos/agents/contracts' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc "rg -n 'N/X/CB/SC|CB|SC|\"N\"|\"X\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "rg -n '"'^## |''^# |''^5'"\\.|"'^6'"\\.|Do not cite|[Ww]ithdraw' ../fact_graph/facts/edce6d1507222d53.md ../fact_graph/facts/8648267cb5989c98.md ../fact_graph/facts/f8b1ea68664329c2.md ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md:1:# CURRENT Stage08 direct human quota continuation
../expert_guidance/GUIDANCE.md:3:# HUMAN OVERRIDE: original30minute deadline CANCELLED
../expert_guidance/GUIDANCE.md:15:# Stage07 19:08 method adjustment
../expert_guidance/GUIDANCE.md:23:# CURRENT STAGE07 — explicit hard-task authorization
../expert_guidance/GUIDANCE.md:32:## Historical guidance preserved below
../expert_guidance/GUIDANCE.md:34:# Current explicitly authorized STAGE06 — 20261012T143736Z
../expert_guidance/GUIDANCE.md:48:# Current explicitly authorized STAGE05 — 20261012T061036Z
../expert_guidance/GUIDANCE.md:52:## Stage05 initial actual control06:45UTC
../expert_guidance/GUIDANCE.md:55:## Stage05 content decision, actual07:42UTC
../expert_guidance/GUIDANCE.md:58:## Current final mathematical decision — 08:04UTC
../expert_guidance/GUIDANCE.md:74:# Current human-authorized STAGE04 — 20261011T164627Z
../expert_guidance/GUIDANCE.md:76:## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
../expert_guidance/GUIDANCE.md:130:## Current19:18UTC control update (supersedes earlier live statuses above)
../expert_guidance/GUIDANCE.md:138:# Historical stage03 guidance (preserved verbatim below)
../expert_guidance/GUIDANCE.md:140:# Current authorized foundations continuation — 20261011T061631Z
../expert_guidance/GUIDANCE.md:146:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
../expert_guidance/GUIDANCE.md:160:## Actual interruption state
../expert_guidance/GUIDANCE.md:163:## Account choice resolved — same-stage recovery
../expert_guidance/GUIDANCE.md:166:## Source correction received in resumed main, 2026-10-11
../expert_guidance/GUIDANCE.md:169:## Response-commutator caution, 2026-10-11T06:53Z
../expert_guidance/GUIDANCE.md:172:## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
../expert_guidance/GUIDANCE.md:176:## Operator status steering07:32UTC
../expert_guidance/GUIDANCE.md:179:## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
../expert_guidance/GUIDANCE.md:184:## Stage04 live19:43 allocation
../fact_graph/facts/f8b1ea68664329c2.md:10:## statement
../fact_graph/facts/f8b1ea68664329c2.md:11:# Complete geometric-current and original-source negative-budget comparison
../fact_graph/facts/f8b1ea68664329c2.md:190:5. Every nontrivial fixed compact scaled vector/scalar profile.
../fact_graph/facts/f8b1ea68664329c2.md:210:6. Precise conditional collar consumer.
../fact_graph/facts/f8b1ea68664329c2.md:292:## proof
../fact_graph/facts/f8b1ea68664329c2.md:293:# Proof: complete geometric-current and source-budget comparison
../fact_graph/facts/f8b1ea68664329c2.md:308:## 1. Weak filled interface and current
../fact_graph/facts/f8b1ea68664329c2.md:385:## 2. Smooth actual far expansion and the forward exponential endpoint
../fact_graph/facts/f8b1ea68664329c2.md:453:## 3. Transverse stress with its actual cross term
../fact_graph/facts/f8b1ea68664329c2.md:506:## 4. Gauge comparison and cancellation of the real forward term
../fact_graph/facts/f8b1ea68664329c2.md:553:## 5. Full variable-scalar stress and the meaning of the budget
../fact_graph/facts/f8b1ea68664329c2.md:592:## 6. Compact transverse dilation: the exact signed shell and natural cost
../fact_graph/facts/f8b1ea68664329c2.md:628:## 7. Scalar minimization and all mixed strain
../fact_graph/facts/f8b1ea68664329c2.md:682:## 8. All nonzero fixed compact profiles and strict positivity
../fact_graph/facts/f8b1ea68664329c2.md:728:## 9. Conditional consumer, original walls and exact limitations
../fact_graph/facts/f8b1ea68664329c2.md:769:## intuition
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
../fact_graph/facts/edce6d1507222d53.md:138:5. Precise two-wall application and quantitative original-wall mismatch.
../fact_graph/facts/edce6d1507222d53.md:236:6. Complete-wall consumer and the remaining conditional estimate.
../fact_graph/facts/edce6d1507222d53.md:292:## proof
../fact_graph/facts/edce6d1507222d53.md:293:# Proof
../fact_graph/facts/edce6d1507222d53.md:300:## 0. Analytic inputs and exact applicability
../fact_graph/facts/edce6d1507222d53.md:402:## 1. Complete objects and scope
../fact_graph/facts/edce6d1507222d53.md:530:## 2. Complete own-exterior Green pairing and original source representation
../fact_graph/facts/edce6d1507222d53.md:659:## 3. Nonaxial torque, its forward term, and center correction
../fact_graph/facts/edce6d1507222d53.md:776:## 4. The complete mixed boundary form, including its source terms
../fact_graph/facts/edce6d1507222d53.md:1019:## 5. A strict comparison with the original forward loss
../fact_graph/facts/edce6d1507222d53.md:1094:## 6. The physical equality case: no nonaxial scattered rotation character
../fact_graph/facts/edce6d1507222d53.md:1271:## 7. A quantified original-wall mismatch in the exact accepted collar
../fact_graph/facts/edce6d1507222d53.md:1478:## 8. A genuine physical-source bound for the rotational norm
../fact_graph/facts/edce6d1507222d53.md:1541:## 9. Use with the complete remainder and the exact first unpaid inequality
../fact_graph/facts/edce6d1507222d53.md:1700:## 10. Exact details for the local expansion and complete finite load
../fact_graph/facts/edce6d1507222d53.md:1795:## intuition
../fact_graph/facts/8648267cb5989c98.md:10:## statement
../fact_graph/facts/8648267cb5989c98.md:11:# Actual-sector cap-to-wall stress and correlated rotational restriction
../fact_graph/facts/8648267cb5989c98.md:272:## proof
../fact_graph/facts/8648267cb5989c98.md:273:# Proof of the actual-sector cap-to-wall and correlated rotational restriction
../fact_graph/facts/8648267cb5989c98.md:277:## 1. Fixed physical and geometric entrance
../fact_graph/facts/8648267cb5989c98.md:372:## 2. Actual normals and the selected multiplier
../fact_graph/facts/8648267cb5989c98.md:416:## 3. Exact bulk and its coercivity
../fact_graph/facts/8648267cb5989c98.md:499:## 4. Complete cap and the actual-field estimate
../fact_graph/facts/8648267cb5989c98.md:559:## 5. Controlled rotation addition: a correlated torque-pressure bound
../fact_graph/facts/8648267cb5989c98.md:611:## 6. Source consumers and their first missing steps
../fact_graph/facts/8648267cb5989c98.md:763:## 7. Actual leading-jet test: shrinking the collar does not close the gap
../fact_graph/facts/8648267cb5989c98.md:821:## intuition

codex
The multiplier calculation and cylinder identity check out so far, including the wall signs and hidden-fluid terms. I’m checking the cited collar hypotheses and the spectral limits where the transverse strain vanishes; those are the main points that could affect the budget formulas.

exec
/bin/bash -lc "sed -n '1,291p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.


exec
/bin/bash -lc "sed -n '1,271p' ../fact_graph/facts/8648267cb5989c98.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 8648267cb5989c98
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [24e75b775030b033]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual-sector cap-to-wall stress and correlated rotational restriction

Fix k>0 and an arbitrary unit vector d in S^2 before choosing obstacles,
and let p(x)=exp(ik d.x), with coefficient one. For j=1,2 let D_j be a
nonempty bounded open subset of R^3, with complete embedded one-sided
C-infinity boundary Gamma_j=boundary(D_j). Assume each material is path
connected, each complete boundary is connected, and each own exterior
G_j=R^3\closure(D_j) is connected. Let U_j=p+s_j be its actual sound-soft
total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is
outgoing. Suppose their complete complex far fields agree in the
normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4pi r)+O(r^-2), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2, and let
U=U_1=U_2 on E. Equality here is the actual equality supplied by the
physical entrance in fact 24e75b775030b033; no equality on a bounded
common-fluid component is assumed. Write nu_j for the material-outward
unit normal and q_j=partial_nu_j U_j on the complete Gamma_j.

Here are the full local hypotheses at which that fact is used. Fix
R_c>0, kappa=1/R_c, o in R^3, and a positively oriented orthonormal frame
(e_x,e_y,a_axis), so e_x cross e_y=a_axis. Set Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y, and use the chart
    x=Phi(theta,X,Y)=o+(R_c-X)e_r(theta)+Y a_axis, R_c-X>0.
Assume the circle Phi(Theta,0,0) lies in Gamma_1 intersect Gamma_2
intersect boundary(E). Let alpha in {pi/3,2pi/3},
eta=cos(3alpha), zeta=sin(alpha), v_1=(1,0),
v_2=(cos(alpha),sin(alpha)), and let w_i be the positive pi/2 rotation
of v_i. For real a_1,a_2, nonzero real epsilon, and positive integer r,
the exact ORIGINAL sheet equations in a tube of the entire circle,
with their actual material/fluid sides, are
    Gamma_1: (X,Y)=t v_1+a_1 t^4 w_1,
    Gamma_2: (X,Y)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
    g(theta)=epsilon cos(r theta).
There are no further unspecified wall terms. Put
    D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0.
Assume an existing n in {3,6,9,...} satisfies mu(n) in {1,2,...},
and there is delta_0>0 with mu'(x)>=r/3+delta_0 for every x>=n.
The actual common one-sided transverse Taylor jet along the circle of
(1-kappa X)^(1/2)U has zero coefficients in all degrees below n.
This is a condition on the unchanged actual field.

Define z=X+iY, F(xi)=xi+i a_1 xi^4, and use its local inverse to write
xi=rho exp(i phi). Put
    lambda=|F'(xi)|, H=R_c-Re F(xi).
On a sufficiently small tube these are positive, independent of theta,
and the exact Euclidean metric and volume are
    lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.
The first original wall is the real xi axis. For tau in {+1,-1}, the
branch t of sign tau of the second wall is the exact polar graph
phi=beta_tau(theta,rho) of
    xi_2(theta,t)=F^(-1)(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Use a continuous unwrapped angle for each selected branch.

Set f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X,Y)=w_i.(X,Y)-f_i(theta,v_i.(X,Y)).
Let sigma=+1 if the actual own-fluid side of Gamma_2 is varphi_2<0,
and sigma=-1 if it is varphi_2>0. The actual own-fluid sides of BOTH
original walls determine an adjacent interval I(theta,rho) between a
constant first-wall ray and one second-wall branch beta_tau. Require
the resulting full-circle sector, for all sufficiently small rho>0,
to lie in E, and require that no other original wall enters that
collar. The statement applies to every one of the four adjacent
sectors when it is the sector selected by those actual sides and
satisfies this condition. The signs sigma,tau are fixed by this
choice; they are not modifications of the physical fields.

Define
    Omega_s={Phi(theta,Re F(rho exp(i phi)),Im F(rho exp(i phi))):
                   0<rho<s, phi in I(theta,rho), theta in Theta},
    Sigma_s=boundary(Omega_s) intersect {rho=s},
    Gamma_i^s=the original wall-i portion bounding Omega_s.
Let n_i be the outward normal of this sector on Gamma_i^s;
thus n_i=-nu_i there. Let (e_rho,e_phi,e_theta) denote the orthonormal
coordinate frame, and let n=e_rho on Sigma_s. Define
    V=-sigma rho partial_rho, a_sigma=1 if sigma=+1 and 4 if sigma=-1,
    K_vec=a_axis cross (x-o)=H e_theta, K=K_vec.grad=partial_theta,
    T(U)=2 Re(grad U tensor grad conjugate(U))
                          -( |grad U|^2-k^2|U|^2 )Id,
    J=T(U)V+a_sigma Re(conjugate(U)grad U).
All dot products, gradients, divergences, and surface measures are
Euclidean. The tensor contraction A:B is sum_(i,j) A_ij B_ij.
Write E_s=integral_Omega_s |grad U|^2 dx,
q_s=partial_n U on Sigma_s, and grad_C U for the full tangential
gradient of the cap, including both phi and theta derivatives.

There exists s_*>0, depending on this fixed geometry and the positive
actual analytic domain furnished by fact 24e75b775030b033, for which
all the following assertions hold for every 0<s<=s_*.

1. Exact wall weights, full strain, and cap coercivity.

Write beta=beta_tau and set
    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                        +(beta_theta/H)^2]^(1/2),
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
On the second wall,
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                         +(1/(lambda rho))e_phi
                         -(beta_theta/H)e_theta],
    V.n_1=0, V.n_2=tau rho beta_rho/N_tau<0,
    dS_2=lambda H S_tau d rho d theta,
    |partial_n2 U|^2=N_tau^2|U_phi|^2.
One may choose s_* so that -V.n_2>=(3|D|/8)rho^4. Define the exact
nonnegative pressure
    P_s=integral_Gamma2^s (-V.n_2)|partial_n2 U|^2 dS
       =integral_Theta integral_0^s
          [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2 d rho d theta.
In particular, no angular part of the physical normal derivative is
deleted.

For G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), and B_0=Re G(xi)/H,
the strain eigenvalues of V are -sigma c,-sigma c,sigma B_0. The exact
bulk B=div J equals
    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
       +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
       +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.                 (1)
Here U_X,U_Y are derivatives in the original circle chart. With
geometric extrema over the chosen closed collar, choose L so that
length I(theta,rho)<=L<pi and put
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2,
    C_cap=(H_max/H_min)(L/pi)^2.
The collar can be chosen to satisfy
    3/4<=c<=5/4, |B_0|<=1/4, k^2 C_P s_*^2<=1/15,
    H in [R_c/2,3R_c/2], lambda in [1/2,2], S_tau<=2,
    L<=5pi/6.
Then integral_Omega_s B >= E_s/2. These are bounds in the full
three-dimensional metric.

The complete outward cap current is
    C(s)=integral_Sigma_s [
           -sigma lambda s (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                         +a_sigma Re(conjugate(U)q_s)]dS.     (3)
It satisfies the exact identity and positive estimate
    C(s)=P_s+integral_Omega_s B >= P_s+E_s/2>0.                (5)
The cap and both side walls are the complete limiting boundary; no
angular caps are omitted. More precisely, for sigma=+1,
    P_s+E_s/2+(1/2)integral_Sigma_s lambda s |q_s|^2
       <=(1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,    (6)
and, for sigma=-1,
    P_s+E_s/2+integral_Sigma_s lambda s |grad_C U|^2
       <=integral_Sigma_s [
             2 lambda s |q_s|^2
                  +(k^2 lambda s+4/(lambda s))|U|^2].        (7)

2. Correlated genuine rotational flux.

The finite geometric constant
    M=sup_(theta,0<rho<=s_*) |beta_theta|/(rho^2|beta_rho|)
has the continuous limiting ratio |g'(theta)|/(3|D|) at rho=0.
The exact second-wall weight obeys
    K_vec.n_1=0,
    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|<=M rho (-V.n_2).                              (K1)
For the SAME actual field define
    T_K(s)=integral_Sigma_s (T(U)K_vec).n dS
          =2 Re integral_Sigma_s q_s conjugate(KU)dS.
Then
    T_K(s)=-integral_Gamma2^s (K_vec.n_2)|partial_n2 U|^2 dS,
    |T_K(s)|<=M s P_s.                                     (K2)
For every real eta_0 satisfying |eta_0|M s<=1/2, replacing V by
V+eta_0 K_vec and keeping the same a_sigma leaves the bulk (1)
unchanged and gives
    C(s)+eta_0 T_K(s)>=P_s/2+E_s/2.                         (K3)
This is a relation among correlated traces of one field.

3. Complete original-source and original-wall identities.

Fix any smooth real extension V_ext of the local V to physical space
which agrees with -(x-o) outside a ball containing both obstacles;
keep a=a_sigma constant. Such extensions exist. For any large
R_ext with that agreement near S_R={x:|x-o|=R_ext}, write
u=U|S_R, t=partial_R U|S_R. Let Lambda_out be the outgoing exterior
Helmholtz Dirichlet-to-Neumann map on this sphere and let
b_p=(partial_R-Lambda_out)p|S_R. Then
    t=Lambda_out u+b_p.
Define B_j=div[T(U_j)V_ext+a Re(conjugate(U_j)grad U_j)] on G_j,
W_j=integral_Gamma_j(V_ext.nu_j)|q_j|^2 dS, and
    Q_R=integral_S_R [
       R_ext(|grad_S u|^2-|t|^2-k^2|u|^2)+a Re(conjugate(u)t)]dS.
All original walls and their own fields satisfy
    Q_R-W_j=integral_(G_j intersect B_Rext(o)) B_j dx.
With Lambda=Lambda_out, the entire source functional is
    Q_R=R_ext integral_S_R(|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
         +a Re integral_S_R conjugate(u)Lambda u
         -2R_ext Re integral_S_R (Lambda u)conjugate(b_p)
         -R_ext integral_S_R |b_p|^2
         +a Re integral_S_R conjugate(u)b_p.                 (8)
For each j separately define the complete remainder
    D_j(R_ext,s)=integral_[(G_j intersect B_Rext(o))\closure(Omega_s)]
                         B_j dx+W_j-P_s.
Then the exact decomposition is
    Q_R=C(s)+D_j(R_ext,s), j=1,2.                            (9)
Outside E each integral uses only its own U_j. For j=2 the local
portion of W_2 is P_s; for j=1 the local first-wall portion is zero
and the term -P_s remains explicitly.

For this same actual source and every fixed such extension,
    Q_R=-(8pi/3)k^2 R_ext^3+O(R_ext^2),
    D_j(R_ext,s)=-(8pi/3)k^2 R_ext^3+O(R_ext^2)
as R_ext tends to infinity with s fixed. In the far region,
    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
        =-2k^2+O(1/|x-o|).
Thus the particular inward-dilation extension has a negative far bulk
and eventually negative complete remainder; the local coercivity does
not supply a nonnegative transfer for that extension.

For the same enclosing sphere define
    I_K=integral_S_R [conjugate(u)partial_R(KU)
                                        -(Ku)conjugate(t)]dS.
The map Lambda_out^* below is the adjoint with respect to sphere
surface area. The complete rotational source pairing is
    I_K=integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                        -2 Re integral_S_R (Ku)conjugate(b_p)dS
       =-T_K(R_ext),                                       (K4)
where T_K(R_ext)=2 Re integral_S_R t conjugate(Ku)dS is the
outer-sphere stress flux, distinguished from the small collar cap.
With
    W_K,rest=integral_(Gamma_2\Gamma_2^s)
                                  (K_vec.nu_2)|q_2|^2 dS,
one has
    T_K(R_ext)=T_K(s)+W_K,rest
             =integral_Gamma_1(K_vec.nu_1)|q_1|^2 dS,
    |-I_K-W_K,rest|<=M s P_s.                               (K5)
All terms refer to the complete original fields and walls. In
particular the outgoing radiation quadratic in (K4) is retained for
axial as well as nonaxial d.

4. Leading scale of the same actual field.

Let q be the least transverse order with a coefficient not identically
zero along the circle. Then q>=n, q in {3,6,9,...}, and for a nonzero
smooth periodic complex function A,
    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)).
Let ell_0 in {alpha,pi-alpha} be the limiting opening of the selected
sector and ||A||^2=integral_Theta |A(theta)|^2 dtheta. Uniform expansion
of this one actual germ gives
    E_s=R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2 s^(2q+3)
                                               +O(s^(2q+4)), (10)
and consequently
    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0, T_K(s)=O(s^(2q+4)).               (11)

This is one local intermediate restriction at the printed actual
entrance. It asserts no reduction of general smooth crossing walls
to this geometry, no equality in hidden fluid, no independently
realizable seed or arbitrary-data propagator, and no new incidence.
It gives no sign or bound for the complete remaining-wall torque in
(K5) and no source contradiction beyond the explicit limitation of
the specified inward-dilation transfer. It makes no existence or
triviality assertion about the analytic kernel of fact
24e75b775030b033, and proves no general uniqueness theorem.

The sole carrying predecessor is fact 24e75b775030b033. Its actual
analytic entrance and complete sphere source identity are used;
its finite-sum short-arc obstruction is not repeated here.


exec
/bin/bash -lc "sed -n '1,76p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses

exec
/bin/bash -lc "sed -n '55,135p' ../fact_graph/facts/8648267cb5989c98.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
xi=rho exp(i phi). Put
    lambda=|F'(xi)|, H=R_c-Re F(xi).
On a sufficiently small tube these are positive, independent of theta,
and the exact Euclidean metric and volume are
    lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.
The first original wall is the real xi axis. For tau in {+1,-1}, the
branch t of sign tau of the second wall is the exact polar graph
phi=beta_tau(theta,rho) of
    xi_2(theta,t)=F^(-1)(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Use a continuous unwrapped angle for each selected branch.

Set f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X,Y)=w_i.(X,Y)-f_i(theta,v_i.(X,Y)).
Let sigma=+1 if the actual own-fluid side of Gamma_2 is varphi_2<0,
and sigma=-1 if it is varphi_2>0. The actual own-fluid sides of BOTH
original walls determine an adjacent interval I(theta,rho) between a
constant first-wall ray and one second-wall branch beta_tau. Require
the resulting full-circle sector, for all sufficiently small rho>0,
to lie in E, and require that no other original wall enters that
collar. The statement applies to every one of the four adjacent
sectors when it is the sector selected by those actual sides and
satisfies this condition. The signs sigma,tau are fixed by this
choice; they are not modifications of the physical fields.

Define
    Omega_s={Phi(theta,Re F(rho exp(i phi)),Im F(rho exp(i phi))):
                   0<rho<s, phi in I(theta,rho), theta in Theta},
    Sigma_s=boundary(Omega_s) intersect {rho=s},
    Gamma_i^s=the original wall-i portion bounding Omega_s.
Let n_i be the outward normal of this sector on Gamma_i^s;
thus n_i=-nu_i there. Let (e_rho,e_phi,e_theta) denote the orthonormal
coordinate frame, and let n=e_rho on Sigma_s. Define
    V=-sigma rho partial_rho, a_sigma=1 if sigma=+1 and 4 if sigma=-1,
    K_vec=a_axis cross (x-o)=H e_theta, K=K_vec.grad=partial_theta,
    T(U)=2 Re(grad U tensor grad conjugate(U))
                          -( |grad U|^2-k^2|U|^2 )Id,
    J=T(U)V+a_sigma Re(conjugate(U)grad U).
All dot products, gradients, divergences, and surface measures are
Euclidean. The tensor contraction A:B is sum_(i,j) A_ij B_ij.
Write E_s=integral_Omega_s |grad U|^2 dx,
q_s=partial_n U on Sigma_s, and grad_C U for the full tangential
gradient of the cap, including both phi and theta derivatives.

There exists s_*>0, depending on this fixed geometry and the positive
actual analytic domain furnished by fact 24e75b775030b033, for which
all the following assertions hold for every 0<s<=s_*.

1. Exact wall weights, full strain, and cap coercivity.

Write beta=beta_tau and set
    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                        +(beta_theta/H)^2]^(1/2),
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
On the second wall,
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                         +(1/(lambda rho))e_phi
                         -(beta_theta/H)e_theta],
    V.n_1=0, V.n_2=tau rho beta_rho/N_tau<0,
    dS_2=lambda H S_tau d rho d theta,
    |partial_n2 U|^2=N_tau^2|U_phi|^2.
One may choose s_* so that -V.n_2>=(3|D|/8)rho^4. Define the exact
nonnegative pressure
    P_s=integral_Gamma2^s (-V.n_2)|partial_n2 U|^2 dS
       =integral_Theta integral_0^s
          [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2 d rho d theta.
In particular, no angular part of the physical normal derivative is
deleted.

For G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), and B_0=Re G(xi)/H,
the strain eigenvalues of V are -sigma c,-sigma c,sigma B_0. The exact
bulk B=div J equals
    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
       +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
       +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.                 (1)
Here U_X,U_Y are derivatives in the original circle chart. With
geometric extrema over the chosen closed collar, choose L so that
length I(theta,rho)<=L<pi and put
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2,
    C_cap=(H_max/H_min)(L/pi)^2.
The collar can be chosen to satisfy

exec
/bin/bash -lc "sed -n '210,291p' ../fact_graph/facts/f8b1ea68664329c2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
6. Precise conditional collar consumer.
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
m_geo(x)=sqrt(1/4+b_geo(x+1)(x+2)).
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

Let Omega_s be this sector with 0<rho<s, Sigma_s its cap rho=s, and
Gamma_i^s its wall portions. Let n_i=-nu_i on its side walls and n_cap
be the unit outward cap normal. Set
V_loc=-sigma_side rho partial_rho,
alpha_loc=1 if sigma_side=+1 and 4 if sigma_side=-1,
E_s=integral_Omega_s |grad U|^2,
P_s=integral_Gamma2^s(-V_loc.n_2)|partial_n2 U|^2,
C(s)=integral_Sigma_s
             [T(U)V_loc+alpha_loc Re(conjugate(U)grad U)].n_cap.
Choose a fixed legal smooth extension (V_0,alpha_0) agreeing with this
pair near the closed collar and with (d,0) outside a ball, and take
Omega=Omega_s in the budget. Define the COMPLETE load for any such
extension by
L_j=integral_(Gj\closure(Omega_s)) B_(V,alpha)(U_j)
                            +integral_Gamma_j(V.nu_j)|q_j|^2-P_s.
For sufficiently small fixed s>0 the accepted identities are
C(s)>=P_s+E_s/2>0 and C(s)+L_j=-Fwd.
They imply, by the definition of the negative budget,
L_j>=-N_j-P_s,  C(s)+L_j>=E_s/2-N_j,
and consequently N_j>=E_s/2+Fwd.
An INDEPENDENT upper bound N_j<=E_s/2+E_D/k for one such j,s and
extension would therefore contradict Fgap>0. No such upper bound is
asserted. Equivalently the independent lower target
L_j>=-C(s)-E_D/k is still missing, and its exact same-state rate target
is lim_R S_E(R)/R<=0, whereas part 3 gives Fgap>0.
Every original-wall phase current is retained:
integral_Gamma_j delta_j
 Im(conjugate(q_j)(d-delta_j nu_j).grad_Gamma_j q_j)=-k Fgap.

This result evaluates this whole weighted/remote geometric
implementation. It neither proves A1/A2 or matching-pair exclusion nor
proves any general impossibility or general N/X/CB/SC uniqueness.
The compact-profile conclusion excludes neither noncompact cylindrical
tests nor profiles changing with R. No new incident field, hidden-fluid
identification, nonresonance, convexity, high-frequency condition or
general smooth-to-cosine reduction is imposed.


exec
/bin/bash -lc "sed -n '300,356p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 0. Analytic inputs and exact applicability

Two external sources are used, with their actual locations and statements
specified here. Neither is a real-frequency interior inverse.

**CWGLS2012:** S. N. Chandler-Wilde, I. G. Graham, S. Langdon and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037; original repository PDF
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf.
In (2.9), pp.104–105, outgoing means
partial_r v-ikv=o(r^{-(N-1)/2}) uniformly, in dimension N.
For a bounded Lipschitz open material with connected Lipschitz exterior,
Theorem 2.10, p.106, gives, for every k>0 and f in H^{1/2} of its complete
boundary, a unique exterior solution in C^2 and locally H^1 up to that
boundary, with trace f and this radiation condition. Its existence proof
is Theorem 2.27 and Corollary 2.28(i), pp.126–127. Lemmas 2.5–2.6,
p.105, give a smooth far field and limiting flux; in dimension three the
paper's far field is F/(4pi) in our convention. Theorems 2.20–2.21,
pp.116–117, give the interior/exterior Green representations, with
normal pointing from material to fluid. They state respectively
S(partial_n u)-D(u)=u in the material and zero in its exterior,
and D(f)-S(g)=v in the exterior and zero in the material.
Here S and D use exp(ik|x-y|)/(4pi|x-y|) and its material-normal
y derivative. These definitions and the full normal orientation agree
with the present statement. The paper's "open set" need not be connected;
its "domain" is connected. Our complete smooth compact walls and
connected G satisfy these assumptions, including for disconnected D.

**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
revision 18 June 2014, original author PDF
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
if O is bounded with C^{j+2} boundary, the real symmetric leading
matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
The flattening and tangential-difference-quotient proof, pp.114–116,
recovers the final normal derivative from positivity of a_nn.

Here is the application, so no regularity at a wall is silently assumed.
Take a smooth cutoff equal to one near every original wall and zero near
an enclosing sphere. Its product with U has zero Dirichlet trace on the
complete bounded truncation. Its negative Laplacian is k^2 times that
product plus cutoff commutators supported strictly inside fluid, where
interior smoothness holds. Hunter's estimates with a=Id bootstrap this
function through every Sobolev order. Smooth outgoing data for a general
v are handled by subtracting their smooth normal collar extension before
the same cutoff. The Fourier Cauchy–Schwarz inequality
int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
the needed local C^l embeddings; boundary charts give the same conclusion
up to the wall. Thus all complete traces and tangential derivatives below
are smooth. Resonance is irrelevant to these regularity estimates.

Interior analyticity and continuation can also be supplied directly.
For a C^2 Helmholtz solution on a ball, Green representation against
Phi_k on that ball expresses its values on a smaller concentric ball as

codex
The spectral calculation supports both the degeneracy fee and the sharper \(1/T\) coefficient. The collar entrance also matches the cited facts: it supplies the stated lower bound, while the upper estimate needed for a contradiction remains explicitly conditional. I’ve found no errors or gaps so far.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T034013Z_52d6adda64e2' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc "cat > /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T034013Z_52d6adda64e2/verification.json <<'JSON'
{
  \"verification_report\": {
    \"summary\": \"Verified the proof sequentially using text-only reasoning and checked the statements of all three cited facts against their applications. The stress-current identity, smooth legal extension, original-wall signs, and source-based axial decay estimates are correct. The complete cylinder identity yields the stated finite-budget decomposition, including hidden-fluid contributions and the signed correction K_j; removing closure(Omega) handles arbitrary boundary measure correctly. The spectral estimates cover both positive transverse strain and its degeneracy set, giving the asserted axial fee. Under the additional integrability assumptions, the quadratic spectral expansion and actual-field error bounds establish the stated K_end/T term. The explicit swirl satisfies the smoothness, degeneracy, integrability, and eigenprojection requirements. The collar hypotheses match the cited conditional results, the local multiplier extends smoothly across the central circle, and the resulting lower bound and conditional contradiction follow. No general collar reduction or independent upper estimate is assumed. The statement is self-contained, no hard-prohibition violations were found, and no external-paper citation requires separate checking in this proof. All five conclusions are justified without errors or gaps.\",
    \"critical_errors\": [],
    \"gaps\": []
  },
  \"verdict\": \"correct\",
  \"repair_hints\": \"\"
}
JSON" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261013T034013Z_52d6adda64e2/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the proof sequentially using text-only reasoning and checked the statements of all three cited facts against their applications. The stress-current identity, smooth legal extension, original-wall signs, and source-based axial decay estimates are correct. The complete cylinder identity yields the stated finite-budget decomposition, including hidden-fluid contributions and the signed correction K_j; removing closure(Omega) handles arbitrary boundary measure correctly. The spectral estimates cover both positive transverse strain and its degeneracy set, giving the asserted axial fee. Under the additional integrability assumptions, the quadratic spectral expansion and actual-field error bounds establish the stated K_end/T term. The explicit swirl satisfies the smoothness, degeneracy, integrability, and eigenprojection requirements. The collar hypotheses match the cited conditional results, the local multiplier extends smoothly across the central circle, and the resulting lower bound and conditional contradiction follow. No general collar reduction or independent upper estimate is assumed. The statement is self-contained, no hard-prohibition violations were found, and no external-paper citation requires separate checking in this proof. All five conclusions are justified without errors or gaps.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

codex
{
  "verification_report": {
    "summary": "Verified the proof sequentially using text-only reasoning and checked the statements of all three cited facts against their applications. The stress-current identity, smooth legal extension, original-wall signs, and source-based axial decay estimates are correct. The complete cylinder identity yields the stated finite-budget decomposition, including hidden-fluid contributions and the signed correction K_j; removing closure(Omega) handles arbitrary boundary measure correctly. The spectral estimates cover both positive transverse strain and its degeneracy set, giving the asserted axial fee. Under the additional integrability assumptions, the quadratic spectral expansion and actual-field error bounds establish the stated K_end/T term. The explicit swirl satisfies the smoothness, degeneracy, integrability, and eigenprojection requirements. The collar hypotheses match the cited conditional results, the local multiplier extends smoothly across the central circle, and the resulting lower bound and conditional contradiction follow. No general collar reduction or independent upper estimate is assumed. The statement is self-contained, no hard-prohibition violations were found, and no external-paper citation requires separate checking in this proof. All five conclusions are justified without errors or gaps.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
tokens used
62,281
{
  "verification_report": {
    "summary": "Verified the proof sequentially using text-only reasoning and checked the statements of all three cited facts against their applications. The stress-current identity, smooth legal extension, original-wall signs, and source-based axial decay estimates are correct. The complete cylinder identity yields the stated finite-budget decomposition, including hidden-fluid contributions and the signed correction K_j; removing closure(Omega) handles arbitrary boundary measure correctly. The spectral estimates cover both positive transverse strain and its degeneracy set, giving the asserted axial fee. Under the additional integrability assumptions, the quadratic spectral expansion and actual-field error bounds establish the stated K_end/T term. The explicit swirl satisfies the smoothness, degeneracy, integrability, and eigenprojection requirements. The collar hypotheses match the cited conditional results, the local multiplier extends smoothly across the central circle, and the resulting lower bound and conditional contradiction follow. No general collar reduction or independent upper estimate is assumed. The statement is self-contained, no hard-prohibition violations were found, and no external-paper citation requires separate checking in this proof. All five conclusions are justified without errors or gaps.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
