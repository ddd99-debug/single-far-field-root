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

