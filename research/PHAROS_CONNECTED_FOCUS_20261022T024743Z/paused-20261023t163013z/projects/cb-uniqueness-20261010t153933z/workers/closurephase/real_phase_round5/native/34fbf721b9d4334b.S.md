# Full leading-source family: a real outer-response price

execution_backend: PHAROS. Whole consumer prepared by stage11r2a, round 32,
from closureprice's complete full-source-price candidate. This statement
and its complete internal proof form one native submission. Verification
status is determined only by its terminal native receipt and fact graph.
The frozen source packet retains its historical AUTHOR_UNVERIFIED status.

## Physical objects and conventions

Fix k>0 and d in S^2 before choosing geometry, an orthonormal Cartesian
frame (e1,e2,e3) with e3=d, and the sole incident field p(x)=exp(ik d.x)
with coefficient one. A legal CB material is a nonempty bounded
path-connected open set with connected compact embedded one-sided smooth
complete boundary and connected own exterior. For such a material E,
U_E=p+s_E is the complete sound-soft total field, (Delta+k^2)U_E=0 on
G_E=R^3\closure(E), U_E=0 on the complete wall, with s_E outgoing.
All material normals point into their own fluid. For an outgoing v,
v(r omega)=exp(ikr)F_v(omega)/(4 pi r)+O(r^-2).
Write v^infinity=F_v/(4 pi) for its ordinary far field. For every integer
j>=0, C^j(Sigma) means the maximum of the supremum tensor norms of
the covariant derivatives of orders zero through j.

Put R0=32/k, a0=8/k and
B={ (sqrt(x1^2+x2^2)-R0)^2+x3^2<a0^2 }, Sigma=boundary B.
Set
Y0(theta,phi)=((R0+a0 cos theta)cos phi,
              (R0+a0 cos theta)sin phi,a0 sin theta),
J0(theta)=a0(R0+a0 cos theta).
Let nu be the material normal, q=partial_nu U_B, and
H=div_Sigma nu. Use the actual analytic inward continuation W of U_B
given by fact_id be009316fe50f7a8, with an available positive collar
width. For positive delta sufficiently smaller than that width, set
b_delta=a0-delta, C_delta the same torus of minor radius b_delta,
Gamma_delta=boundary C_delta,
Y_delta=Y0-delta nu, J_delta(theta)=b_delta(R0+b_delta cos theta),
g_delta=W|Gamma_delta, and q_delta=partial_nu_Cdelta U_Cdelta.
When compared on Sigma, g_delta and q_delta mean their pullbacks by
Y0(theta,phi) -> Y_delta(theta,phi).

Let E_delta be the complete outgoing Dirichlet solver on C_delta,
P_delta,y its Poisson column with respect to PHYSICAL surface area,
and Lambda_delta its scalar material-outward Dirichlet-to-Neumann map.
Delta=0 denotes B. In particular
E_delta u = integral_Gamma_delta P_delta,y u(y) dS_y.
No area Jacobian is included in the definition of a point column.

The fixed observations are
A={50/k<|x|<52/k}, A_plus={46/k<|x|<54/k},
X=H^2(A;C) direct-sum H^2(S^2;C),
Y_plus=H^2(A_plus;C) direct-sum H^2(S^2;C).
Obs v=(v|annulus,F_v); the second component is complete FF4.
For an outgoing field v, writing ||v||_X or ||v||_Y_plus means
the norm of this complete observation in the indicated space.
Every Cartesian multiindex through order two occurs once in the
volume norm. The sphere norm uses the function, covariant gradient
and covariant Hessian, with ordinary area 4 pi. Inner products are
conjugate-linear in the first variable. Real pairings are their real
parts. Restriction Y_plus -> X has norm at most one.
T=diag(-1,-1,1) acts on both observations by pullback.
Write A_B f=Obs E_0(q f), for REAL smooth wall functions f on Sigma.
Thus the original residual U_B-U_D has outer shape derivative -A_B f.
In comparisons with a finite source design, n is an even integer
at least eight, s=2 pi/n is its angular grid scale, and h>0 is its
physical channel parameter from fact_id affc6ad13adab66d. The linear
price below is also stated for arbitrary real s>0, independently
of whether that value is selected as a physical grid scale.

For each delta put f_delta=(Re g_delta,Im g_delta,cos phi), with
components f_delta,j for j=1,2,3. The j-th column of H_delta^0 is
E_delta(f_delta,j). Put
c0=(1,i,0)^t, F_delta^0=(H_delta^0)^infinity,
G_delta^0=(F_delta^0)^*F_delta^0,
E_delta^0=||(F_delta^0)c0||_L2(S2)^2.
For any three-column map H=(H_1,H_2,H_3) with real boundary source
profiles, Hc denotes its action on c in C^3. Define the load column
b(H)=(4 pi H_j^infinity(-d))_(j=1,2,3),
G(H)=(H^infinity)^*H^infinity, and, when ||H^infinity c0||_L2>0,
rho(H)=-Im(c0^*b(H))/(k||H^infinity c0||_L2^2).
These are the complete three-column load and Gram conventions of
fact_id affc6ad13adab66d; no third equation is removed.

## Full leading-source family theorem

There is a theta_* selected from B and p alone such that
Im(conjugate(q(theta_*))q'(theta_*)) != 0 and
q(theta_*+pi) != 0. Set theta_b=theta_*+pi,
y=Y0(theta_b,pi), y_delta=Y_delta(theta_b,pi), J=J0(theta_b).
For all sufficiently small delta>0, this SAME theta_* satisfies
the two affc conditions for g_delta.

Retain exactly the complete leading source of affc:
D_delta=J_delta(theta_b)P_delta,y_delta f_delta(theta_b,pi)^t,
r_delta={-Im(c0^*b(D_delta))
          -2k Re<(F_delta^0)c0,D_delta^infinity c0>}/(k E_delta^0),
L_delta=D_delta c0+r_delta E_delta g_delta.                (1)
D_delta is a source map, not a material. All far fields in this
quotient are ordinary far fields, not FF4.

Put Q=E_0 q, gamma=||Q^infinity||_L2(S2)^2, and
r_* = J/(k gamma) {
        Im(conjugate(q(y))(Lambda_0 q)(y))
        -2k Re[q(y)<Q^infinity,P_0,y^infinity>] },          (2)
Z=-J q(y)Obs P_0,y-r_* Obs Q,
Z_minus=-J q(y)Obs(P_0,y-P_0,Ty)/2, z=||Z_minus||_X.       (3)
All these are determined by the original actual B and p.
In particular gamma>0, r_* is real, and z>0.

There are finite constants C_r,C_L,C_upper and delta_0>0, depending
only on these fixed physical data and the selected point, such that
for every 0<delta<=delta_0,
|r_delta-r_*|<=C_r delta,
||delta^-1 Obs L_delta-Z||_Y_plus<=C_L delta,
(z/2)delta<=||L_delta||_X<=||L_delta||_Y_plus<=C_upper delta. (4)
Consequently the full source has the uniform relative larger-domain
bound ||L_delta||_Y_plus/||L_delta||_X<=2C_upper/z.

The COMPLETE continuum Gram also has its proper scaling. There are
c_G,C_G>0 such that, for every v=(v1,v2,v3) in C^3 and
0<delta<=delta_0,
c_G[delta^2(|v1|^2+|v2|^2)+|v3|^2]
 <=v^*G_delta^0 v
 <=C_G[delta^2(|v1|^2+|v2|^2)+|v3|^2].                  (5)
Its 13 and 23 entries vanish by the exact rotational symmetry.
In particular E_delta^0=delta^2 gamma+O(delta^3), with the
original-load identity rho(H_delta^0)=1 intact.

For every 0<epsilon<=1/4 one can choose ONE real smooth profile and
then ONE globally real analytic profile f_epsilon on Sigma, both
before delta,n,h are qualified, so that for EVERY
0<delta<=delta_epsilon,
||A_B f_epsilon-delta^-1 Obs L_delta||_Y_plus
 <=epsilon ||L_delta||_X/delta.                          (6)
Here delta_epsilon>0 is specified in P and is at most delta_0.
The single profile does not depend on delta,n,h. It is not identically
zero and has no open zero patch.

Here is the construction and its fixed-order price. Choose once a
nonnegative beta in C_c^infinity(R^2), supported in the unit disk,
with integral beta=1. For 0<sigma<=sigma_0<1 use periodic angular
coordinates centered at (theta_b,pi) and put
N_sigma=integral_R2 beta(u)J0(theta_b+sigma u1)du,
b_sigma(theta,phi)=sigma^-2 beta((theta-theta_b)/sigma,
                              (phi-pi)/sigma)/N_sigma.
It has physical integral one. Let b_sigma,tau be its periodic heat
regularization, with Fourier coefficients
exp(-tau|m|^2) b_sigma_hat(m), m in Z^2, tau>0.
The smooth and analytic profiles are respectively
-J b_sigma-r_* and f_epsilon=-J b_sigma,tau-r_*.
P selects sigma proportional to epsilon up to fixed caps and
sqrt(tau) bounded by a fixed multiple of epsilon sigma^3.
With J_min=min_theta J0(theta)>0, B_j=max_|alpha|<=j
||partial^alpha beta||_infinity, and A_j the finite norm of conversion
from angular derivatives through order j to the stated C^j(Sigma)
norm, the analytic profile satisfies
||f_epsilon||_Cj
 <=F_j(epsilon):=|r_*|+J A_j B_j J_min^-1 sigma^(-j-2)
 <=C_j epsilon^(-j-2), for every fixed integer j>=0.      (7)
All constants in (7) are independent of delta,n,h. Heat smoothing
introduces no additional fixed-order derivative loss. No uniform
analytic-strip norm as epsilon tends to zero is asserted.

Define the real analytic profile approximation price for an observed
target W_t in X by
P_epsilon,j(W_t)=inf{||f||_Cj: f real analytic on Sigma,
                    ||A_B f-W_t||_X<=epsilon||W_t||_X}.
This is a LINEAR shape-profile price; it contains no nonlinear
eligibility claim. For every s>0 and 0<delta<=delta_epsilon,
with e_lead=s^2||L_delta||_X and u=s^2 delta f_epsilon,
P_epsilon,j(s^2 Obs L_delta)
 <=||u||_Cj<= (2F_j(epsilon)/z)e_lead.                    (8)
Thus fixed relative tolerance has a price linear in the leading
residual scale, uniformly over this original small-gap family.
Concentration sigma, gap delta, grid scale s=2 pi/n, and physical
channel scale h are different parameters.

For clarity, these profiles admit ordinary legal outer motions:
extend f_epsilon nu by a fixed normal cutoff on a complete collar
of Sigma inside |x|<44/k, calling the extension V_epsilon.
For |a| small the maps Phi_a=I+a V_epsilon are ambient
diffeomorphisms and realize outer heights a f_epsilon.
P gives, for each fixed j, forward and inverse displacement bounds
C_j |a|sigma^(-j-2), and normal/area C^j changes bounded by
C_j' |a|sigma^(-j-3), on an explicit small-a interval.
For a=s^2 delta, the conditions
s^2 F_0(epsilon)<=1/4 and |a|<=a_geom(epsilon)             (9)
keep every fixed legal D contained in closure(C_delta) unchanged,
retain gap at least 3delta/4, preserve all CB conditions, and keep
the inner reach and channels unchanged. These are geometry bounds;
they do not assert a residual decrease along the nonlinear path.

The result concerns the complete leading source family for the
ORIGINAL fixed B. It proves neither a finite-h residual theorem nor
a new first-reuse theorem. A new moved B, the next complete residual,
its passive/Gram structure and its affordable real approximation
remain separate obligations. No recurrence, exact CB pair, or
completion of the project's long-term Goal is asserted.
