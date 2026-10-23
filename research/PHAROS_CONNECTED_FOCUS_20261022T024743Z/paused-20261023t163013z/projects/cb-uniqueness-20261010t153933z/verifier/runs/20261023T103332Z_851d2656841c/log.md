started_at_utc: 2026-10-23T10:33:32.943279+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a16852-b86e-79d0-a9de-fe604f65ef8d
--------
user
Run_id: 20261023T103332Z_851d2656841c. Statement: # Full leading-source family: a real outer-response price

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
. Proof:
# Complete internal proof of the full-source family theorem

This proof belongs to S.md as one whole native-review object. Its status
is determined only by the terminal native receipt and fact graph.
Its native predecessors are be009316fe50f7a8, affc6ad13adab66d,
9c6765dbbdd8695f, and edce6d1507222d53 at the exact scopes specified
below. R27 and R29 supplied leads and notation only. Their needed
small-gap arguments are derived here; no author packet is a premise.
In this proof the abbreviations be009, affc, 9c, and edce refer only
to the four exact accepted fact identifiers in the preceding paragraph.

## 1. The original conormal and the exact moving scalar trace

Native be009 supplies the actual single-valued analytic continuation W
across the complete original Sigma, with the same unit plane at
infinity. Native edce part 1 supplies complete exterior uniqueness,
smooth wall regularity and the stated Green/FF4 conventions. Rotating
about d preserves B and p. Uniqueness of the actual exterior field
and then of its analytic continuation makes W and q independent of phi.

The function q cannot have a constant complex phase. Otherwise some
v=Im(exp(-i chi)U_B) would have both zero value and zero material
normal derivative on Sigma. Extend v by zero through one wall patch.
Integration by parts against a compact test shows that the extension
solves (Delta+k^2)v=0 distributionally: the value and conormal kill
both boundary terms. The interior elliptic regularity/analyticity and
unique continuation used in native edce then give v=0 on connected G_B.
Along x=td at large positive t, however,
v(td)=sin(kt-chi)+O(t^-1), which is not identically zero.
This also excludes q identically zero.

On a nonzero interval, Im(conjugate(q)q')=0 would mean constant
argument of q. If this expression vanished on the whole circle, one
such interval would give a phase chi for which the real analytic
function Im(exp(-i chi)q) vanishes identically, contradicting the
preceding paragraph. Thus its nonzero set is nonempty and open.
The zeros of the nonzero analytic complex function q on the circle
are finite: at each nonidentically-zero germ a first nonzero Taylor
coefficient isolates the zero, and compactness precludes infinitely
many isolated zeros without accumulation. Choose theta_* in that
open set avoiding the finitely many shifts of zeros at theta_*+pi.
This choice is fixed before delta,n,h.

Set H=div_Sigma nu, a real smooth function. The Fermi-coordinate
boundary equation gives W_nunu=-Hq, because W and its tangential
derivatives vanish on Sigma. Taylor expansion along the FIXED normal
line, including all tangential derivatives needed below, gives
g_delta=-delta q-(delta^2/2)Hq+O_C1(delta^3).             (P1)
The remainder follows from the third normal derivative of the fixed
analytic W and its first tangential derivatives on a compact collar.
Consequently the affc phase conditions hold at this theta_* for all
small positive delta, not only along a subsequence.

The scalar material shape derivative from the ACCEPTED proof of
9c6765dbbdd8695f, Part I Section 1, is
d/dt [q_{B_t}(Phi_t y)]|0
 =-Lambda_0(hq)-Hhq
for normal height th. Its Part II, (R18)--(R27), proves a quadratic
remainder in H4 followed by the physical normal trace into C1, on
a fixed C6 displacement neighborhood. Apply it to h=-1, using the
normal-cutoff realization
Psi_delta(y+r nu(y))=y+r nu(y)-delta chi(r)nu(y),           (P2)
where chi=1 near r=0, with fixed compact collar support inside 41/k.
For small delta this maps B onto C_delta and is the identity near
the sphere of radius 45/k. At the wall, DPsi_delta sends the normal
to itself and preserves the tangent plane, so
DPsi_delta^(-T)nu=nu exactly. There is no normal-factor derivative.
The accepted quadratic scalar remainder therefore gives
q_delta=q+delta(Lambda_0 q+Hq)+O_C1(delta^2).              (P3)
This is the actual scalar conormal, not a surface density. Pulling
back q_delta dS instead would add a different area derivative and
would not give (P3).
More explicitly, the accepted H4 field remainder is traced through
H^(5/2)(Sigma) into C1(Sigma); multiplication by the exact physical
normal factor in (P2), here equal to one, gives the stated quadratic
scalar remainder. A merely C1 dependence assertion without this
quadratic remainder would not suffice for the cancellation below.

## 2. Complete moving Poisson columns in the stated strong observation

We prove the uniform moving-kernel estimate needed in the full
Cartesian/FF4 norms. Choose the cutoff and collar in (P2) once.
On Omega={|x|<45/k}\closure B put
V={u in H1(Omega;C): u|Sigma=0}.
Write F_delta=DPsi_delta, j_delta=det F_delta and
M_delta=j_delta F_delta^-1 F_delta^-T. The full pulled weak operator is
a_delta(u,v)=integral_Omega
 (M_delta grad u.grad conjugate(v)-k^2 j_delta u conjugate(v))
 -<Lambda_45 Tr u,Tr v>.                                (P4)
Lambda_45 is the COMPLETE outgoing sphere DtN, including every
spherical harmonic. Native 9c Part I Section 0 and Part II give its
reference inverse; let K0=||a_0^-1||. Finite matrix differentiation
gives ||a_delta-a_0||_(V->V*)<=C delta and coefficient differences
through W3,infinity bounded by C delta. A Neumann series, after
K0 C delta<=1/2, yields
||a_delta^-1||<=2K0,
||a_delta^-1-a_0^-1||_(V*->H1)<=2K0^2 C delta.            (P5)
There is no small-gap fluid resolvent here: the fixed domain is the
complete exterior of B, transported to the complete exterior of C_delta.

On fixed nested complete fluid-side wall collars, use the accepted
9c Part II local estimate
||u||_H4(K_i)<=C(||L_delta u||_H2(K_{i+1})
                         +||u||_H1(Omega)),
L_delta=div(M_delta grad)+k^2 j_delta, u|Sigma=0.          (P6)
Its constants are uniform under the stated W3,infinity coefficient
bounds and positive ellipticity. For a load ell supported through
the outer boundary, u_delta=a_delta^-1 ell is homogeneous in those
collars. Equations (P5),(P6) first give a uniform H4 bound for u_0
and u_delta on a larger collar. The difference has source
L_delta(u_delta-u_0)=-(L_delta-L_0)u_0 and zero wall trace.
Leibniz gives its H2 source bound C delta||u_0||H4.
Applying (P6) on a smaller collar proves
||u_delta-u_0||H4<=C delta||ell||V*.                      (P7)
This argument applies to any bounded smooth indexed family of loads
and its stated index derivatives; the inverse does not depend on
that index.

For x in closure(A_plus), v_x(z)=Phi_k(x-z) is smooth on closure(Omega),
where Phi_k(z)=exp(ik|z|)/(4 pi |z|).
The observer lies outside radius 45/k with separation at least 1/k.
Take the fixed outer load
ell_x(v)=<partial_r v_x-Lambda_45(v_x|S45),Tr v>.
In physical coordinates a_delta^-1 ell_x is the pullback of the
complete Dirichlet Green function
G_delta(x,z)=Phi_k(x-z)-E_delta[Phi_k(x-.)|Gamma_delta](z).
It has zero inner trace and differs from v_x by an outgoing field.
This identifies it by complete uniqueness, not by a local model.
All x derivatives through order two give uniformly bounded loads.
The transpose Green reciprocity and physical Poisson formula in
native 9c Part I Section 2 imply
P_delta,Psi_delta(y)(x)
 =|DPsi_delta(y)^(-T)nu(y)|
   partial_nu[G_delta(x,Psi_delta(.))](y).                (P8)
The factor in (P8) is exactly one for (P2).
The physical area separately transforms by
dS_Gamma_delta(Psi_delta y)
 =j_delta|DPsi_delta^-T nu|dS_Sigma
 =(J_delta/J0)dS_Sigma.                                  (P9)
In particular the area factor must not be counted again in (P8).

The normal trace H4 -> H^(5/2)(Sigma) -> C1(Sigma) and (P7)
give an O(delta) bound for the pulled point columns and their first
source derivative, uniformly for each x derivative through order
two on A_plus. Integrating those finitely many derivatives over
the fixed compact annulus gives the required volume H2 bounds.

For the FULL far field, native 9c gives the exact FF4 column
F_{P_delta,y}(omega)
 =partial_nu_Cdelta [p_omega-E_delta(p_omega|Gamma_delta)](y),
p_omega(z)=exp(-ik omega.z).                             (P10)
Here p_omega is only an indexed mathematical test for the kernel;
the physical incident field is still the single original p.
Its fixed outer load and angular derivatives through order two
are uniformly bounded. Apply (P7),(P8) to those loads. A finite
sphere atlas, with the fixed metric conversions, gives O(delta)
in the complete covariant H2(S2) norm. There is no angular truncation.
Together these estimates prove, with kappa_delta(y)=Obs P_delta,Psi_delta y,
||kappa_delta-kappa_0||_C1(Sigma;Y_plus)<=C_P delta.       (P11)
All constants precede n,h. The same bound implies uniform boundedness
of the point columns. Formula (P10) also verifies their ordinary
far fields are exactly their FF4 components divided by 4 pi.

Combining (P1),(P9),(P11) in the physical integral gives
Obs(E_delta g_delta)/delta=-Obs Q+O_Y_plus(delta).         (P12)
Indeed the pulled integrand is
kappa_delta(y)(g_delta(y)/delta)(J_delta/J0)(y),
and each of its three factors differs from its limit by O(delta).
The compact area of Sigma turns their uniform bounds into (P12).
At the moving selected point, (P1),(P11) and J_delta=J+O(delta) give
Obs(D_delta c0)/delta=-J q(y)Obs P_0,y+O_Y_plus(delta).    (P13)

## 3. The full original load, denominator and passive limit

The native be009 proof, equation (2.2), is the bilinear original-load
reciprocity
4 pi(E_delta u)^infinity(-d)
 =integral_Gamma_delta u q_delta dS.                     (P14)
It applies to complex u by linearity. Equivalently (P10) at omega=-d
gives 4 pi P_delta,y^infinity(-d)=q_delta(y).
Since the row f_delta is real and c0^* f_delta=conjugate(g_delta),
the exact numerator load is
c0^* b(D_delta)=J_delta(theta_b)
                    conjugate(g_delta(y_delta))q_delta(y_delta). (P15)
The sign and conjugation in this equality have not been inferred from
an energy inequality. They follow from the original plane in (P14).

Multiplying (P1) and (P3) at the selected point gives
conjugate(g_delta)q_delta
 =-delta|q|^2
  -delta^2{conjugate(q)Lambda_0 q+(3/2)H|q|^2}
  +O(delta^3).                                         (P16)
The curvature term in braces is real. Hence
Im(conjugate(g_delta)q_delta)
 =-delta^2 Im(conjugate(q)Lambda_0 q)+O(delta^3).          (P17)
This is the proposed cancellation at exact actual-PDE scope,
with a proved rate. Mere convergence of g_delta/delta and q_delta
would not suffice for (P17).

Let Q=E_0q. If Q^infinity=0, exterior Rellich uniqueness forces Q=0
on G_B, hence its trace q=0, contradicting Section 1.
Thus gamma=||Q^infinity||_2^2>0. Equation (P12), including its
ordinary far field, gives
E_delta^0=delta^2 gamma+O(delta^3).                       (P18)
Choose the gap threshold so E_delta^0>=gamma delta^2/2.
The comparison is to a FIXED positive gamma depending on the actual
B,p; no uniform positivity over unrelated targets is claimed.

The cross term has its complete expansion, by (P12),(P13),
2k Re<(F_delta^0)c0,D_delta^infinity c0>
 =2k delta^2 J Re[q(y)<Q^infinity,P_0,y^infinity>]
  +O(delta^3).                                         (P19)
Both minus signs from g_delta cancel in this product. All radiation
directions are integrated. No FF4 factor has been inserted into
this ordinary-far-field identity. Equations (P15),(P17)--(P19)
give the numerator delta^2 k gamma r_*+O(delta^3), with exactly
(2) in S. Dividing by (P18) proves
r_delta=r_*+O(delta).                                   (P20)
The quotient remainder is bounded because its denominator divided
by delta^2 is at least gamma/2. In particular r_delta is uniformly
bounded; it is not asserted to vanish.

To check the complete three-column denominator, put
S_delta=diag(delta,delta,1). By the integral proof of (P12),
H_delta^0 S_delta^-1 converges in Y_plus column norm to
H_* =(-E_0 Re q,-E_0 Im q,E_0 cos phi), at rate O(delta).
Re q and Im q are real-linearly independent by Section 1.
They have azimuthal mode zero; cos phi has modes plus/minus one.
These three real trace functions are therefore also complex-linearly
independent. If a linear combination of their outgoing far fields
vanishes, Rellich and the trace give a zero combination of the
functions themselves. Their complete far-field Gram G_* is positive
definite. Its entries are real by the full reciprocity/flux proof
of native be009 Section 2, which applies to real profiles.
The cross entries with the third column vanish exactly by integration
over the azimuthal rotation. The same symmetry holds at every delta.
Consequently
S_delta^-1 G_delta^0 S_delta^-1=G_*+O(delta)
in finite matrix norm. Choosing the error at most
lambda_min(G_*)/2 gives (5) in S, for example c_G=lambda_min(G_*)/2
and C_G=||G_*||+lambda_min(G_*)/2 after enlarging if needed.

The original imaginary layer identity is also retained. W=0 on
Sigma and W=U_Cdelta+E_delta g_delta on the complete G_Cdelta.
Green's identity in the bounded layer gives
Im integral_Gamma_delta conjugate(g_delta)partial_nu W=0.
The outgoing flux and (P14) then give
-Im(c0^*b(H_delta^0))=k E_delta^0,
so rho(H_delta^0)=1 exactly. This uses every component of the actual
field. The third coordinate disappears from c0 contractions because
c0_3=0, not because its equation, column, or finite-h coefficient was
discarded.

The associated full passive matrix equations can be displayed without
omitting a row. For a real-profile column map H let G=G(H) be its real
symmetric Gram, b=b(H) its load column, and rho=rho(H) be nonzero.
Set, for j=1,2,3,
A_(j1)=Re(b_j)/rho-k G_(j2),
A_(j2)=Im(b_j)/rho+k G_(j1),
set A_(13)=A_(31), A_(23)=A_(32), and A_(33)=0.
The two assignments for A_(12)=A_(21) agree because
Re(b_2)-Im(b_1)=k rho(G_(11)+G_(22)), which is exactly the
definition of rho. The resulting real symmetric matrix satisfies
(A-ikG)rho c0=b in ALL THREE rows by direct substitution.
For the continuum H_delta^0 the just-proved identity gives rho=1.
For the actual finite source H_n in Section 7, affc supplies positive
rho_n and the corresponding same real matrix A_n. This display
neither prescribes a physical load nor removes the third equation.

An integrated sign check is informative. Define the point-row map
D_delta(t)=J_delta(t1)P_delta,Y_delta(t) f_delta(t)^t for all angular
t=(t1,t2), and let r_delta(t) be the SAME passive derivative formula.
Its integral over the angular torus is the derivative in direction
H_delta^0. Linearity of that derivative and the preceding load
identity give
integral_T2 r_delta(t)dt
 =[k E_delta^0-2k E_delta^0]/(k E_delta^0)=-1.            (P21)
Thus the passive contribution has a genuine order-one mean; the
quadratic cancellation does not justify deleting it. This check is
internal to the full-source formula and introduces no extra hypothesis.

Finally (P12),(P13),(P20), with bounded r_delta, prove
||delta^-1 Obs L_delta-Z||_Y_plus<=C_L delta.             (P22)
This includes the even passive part as well as the localized source.

## 4. A nonzero lower signal in the exact fixed norm

For every Cartesian multiindex alpha,
D^alpha(u composed T)=(-1)^(alpha1+alpha2)
                         (D^alpha u) composed T.
Both annuli and their volume are invariant. Thus every term of the
SPECIFIED Cartesian H2 norm is individually invariant under T.
On the sphere, T is a metric isometry and preserves the covariant
tensor contractions and area. Hence T is a unitary involution on X
and on Y_plus. No claim of invariance under arbitrary rotations of
the Cartesian norm is needed.

The actual B,p, q, Q and the parallel housings are T-invariant,
and Poisson uniqueness gives T P_0,y=P_0,Ty.
The projection (I-T)/2 therefore sends Z exactly to Z_minus in S.
The points y and Ty are distinct: their cylindrical radii are at
least 24/k. The field P_0,y-P_0,Ty cannot vanish in X.
If it did, it would vanish on the open annulus A and then on connected
G_B by unique continuation. At wall points x near y, x != y, its
normal derivative would be K_B(x,y)-K_B(x,Ty)=0.
The second term is smooth near y. The physical-area kernel estimate
proved in native 9c Part I Section 4 is
Re K_B(x,y)=(2 pi)^-1 dist_local(x,y)^-3
                          +O(dist_local(x,y)^-2).
Transpose symmetry permits either argument to be the fixed target.
This cannot cancel the smooth second term. Since J>0 and q(y)!=0,
z=||Z_minus||_X is positive. In particular ||Z||_X>=z.

Reduce delta_0 so C_L delta_0<=z/2 and so all thresholds of Sections
1--3 hold. Then (P22) gives
||L_delta||_X/delta>=||Z||_X-C_L delta>=z/2.
Take C_upper=||Z||_Y_plus+C_L delta_0. This proves all bounds (4).
The lower signal comes from an actual nonzero physical Poisson
difference, while the upper bound uses the full passive limit.
Parity alone would not bound a passive component allowed to diverge.

## 5. One real smooth and then analytic profile for the whole gap family

Let t_b=(theta_b,pi). Fix sigma_0<1 small enough that its angular
disk does not overlap itself on T^2. With beta and N_sigma as in S,
J_min<=N_sigma<=J_max, and b_sigma is real, nonnegative, smooth,
supported in that disk, and has physical area integral one.
For any fixed j, its angular derivatives obey
max_|alpha|<=j ||partial^alpha b_sigma||infinity
 <=B_j J_min^-1 sigma^(-j-2), since sigma<=1.             (P23)

The Banach-valued function M(t)=q(Y0(t))Obs P_0,Y0(t)
is C1 into Y_plus by Section 2 and smoothness of q.
Let K_M bound its angular Lipschitz constant on the disk.
Physical averaging against b_sigma therefore yields
||integral_Sigma M(t)b_sigma(t)dS-M(t_b)||Y_plus
 <=K_M sigma.
Define C_loc=J K_M. The smooth profile f_sigma=-J b_sigma-r_*
satisfies
||A_B f_sigma-Z||Y_plus<=C_loc sigma.                    (P24)
The constant profile -r_* produces EXACTLY the even term -r_*Q.
No phase division, complex velocity or prescribed incident field
has entered this construction.

For tau>0 let H_tau be convolution on T^2 with the periodization
of the positive Gaussian (4 pi tau)^-1 exp(-|x|^2/(4 tau)).
It is a probability convolution. Its Fourier multiplier is
exp(-tau|m|^2), so H_tau b_sigma is precisely b_sigma,tau in S.
It preserves realness. Differentiation commutes with convolution
and the probability bound gives
||partial^alpha b_sigma,tau||infinity
 <=||partial^alpha b_sigma||infinity.                    (P25)
The periodic distance of a Gaussian-distributed increment is at
most its Euclidean length. Its mean length is C_H sqrt(tau), where
C_H=integral_R2 |u|(4 pi)^-1 exp(-|u|^2/4)du is finite.
The first-derivative mean-value bound gives
||b_sigma,tau-b_sigma||infinity
 <=C_H sqrt(tau) max|grad_angle b_sigma|
 <=C_b sqrt(tau) sigma^-3,                              (P26)
where C_b may be chosen as sqrt(2)C_H B_1/J_min.

Its Fourier coefficients have Gaussian decay. For any finite
complex angular imaginary parts, the series and each of its
derivatives converge absolutely because
-tau|m|^2+|m| |Im t| is bounded above by a negative quadratic
outside a finite set. Thus b_sigma,tau is globally real analytic
on the real angular torus, and on Sigma through the analytic
torus parameterization. This argument requires no analytic boundary
norm for beta and no external approximation theorem.

Let K_A=integral_Sigma ||q(y)Obs P_0,y||Y_plus dS_y.
It is finite by Section 2. Equations (P24),(P26) give, for the
analytic f=-J b_sigma,tau-r_*,
||A_B f-Z||Y_plus
 <=C_loc sigma+C_an sqrt(tau)sigma^-3,
C_an=J K_A C_b.                                         (P27)
This estimate pays the change of physical mean caused by the
ANGULAR heat convolution; physical mass preservation is not assumed.

Here are simultaneous explicit choices for 0<epsilon<=1/4:
sigma=min{sigma_0, epsilon z/[12(1+C_loc)]},
delta_epsilon=min{delta_0, epsilon z/[12(1+C_L)]},
sqrt(tau)=min{1,epsilon z sigma^3/[12(1+C_an)]}.           (P28)
Use f_epsilon=-J b_sigma,tau-r_*.
For EVERY 0<delta<=delta_epsilon, (P22),(P27),(P28) give
||A_B f_epsilon-Obs L_delta/delta||Y_plus
 <=epsilon z/4 <=epsilon ||L_delta||_X/(2delta).          (P29)
This even leaves a factor-two reserve in the stated (6).
In particular A_B f_epsilon is nonzero, by the X lower bound and
epsilon<=1/4. Hence f_epsilon is not identically zero.
A nonzero real analytic function on the connected Sigma has no
open zero patch: vanishing on a nonempty open patch propagates
its zero Taylor germ through overlapping analytic charts.

Define the Cj(Sigma) norm as max over 0<=m<=j of the supremum
tensor norm of its m-th covariant derivative. Let A_j be the norm
of its comparison to max_|alpha|<=j||partial^alpha(f composed Y0)||infinity.
This constant is finite: the torus metric is
a0^2 dtheta^2+(R0+a0 cos theta)^2 dphi^2, with both coefficients
bounded below positively, and its inverse/Christoffel derivatives
of each fixed order are bounded. It can be computed from these
printed coefficients. The constant function has Cj norm |r_*|.
Equations (P23),(P25) then give exactly (7) in S.
Moreover
sigma>=epsilon min{4sigma_0,z/[12(1+C_loc)]}.
This proves its stated polynomial epsilon price.

For each fixed j the SAME profile works; j does not trigger a new
profile choice. All concentrations, smoothing and gap thresholds
are fixed before selecting an affc grid or physical channel scale.
There is no assertion of arbitrarily accurate approximation at a
fixed positive delta: the proved error contains C_L delta.
The assertion is uniform on the explicit initial family
0<delta<=delta_epsilon.

Linearity of A_B and (P29) give
||A_B(s^2 delta f_epsilon)-s^2 Obs L_delta||X
 <=epsilon s^2||L_delta||X.
Since s^2 delta<=2e_lead/z, (8) follows. As a further internal check,
(6) gives an angle at least (1-epsilon)/(1+epsilon) between
A_B f_epsilon and Obs L_delta in the real X pairing. This bound
uses the full target and is uniform in the stated delta interval.

## 6. Real shape interpretation and all fixed-order geometry costs

Choose once a two-sided compact normal collar of Sigma with width
rho0>0, inside |x|<41/k, and a smooth cutoff chi0(r) equal to one
near zero and vanishing before its edges. Define
V_epsilon(y+r nu(y))=chi0(r)f_epsilon(y)nu(y),
zero elsewhere. It is real. Composition in this fixed collar and
(7) give constants V_j independent of delta,n,h,epsilon such that
||V_epsilon||Cj(R3)<=V_j sigma^(-j-2).                   (P30)
The constants include r_*, beta, the fixed geometry and cutoff.
They do not depend on the heat time, by (P25).
Let c1=min{1,(2V_1)^-1}. If |a|sigma^-3<=c1,
||a DV_epsilon||<=1/2. The equation x=x'-aV_epsilon(x)
is a global contraction for each x', proving that
Phi_a=I+aV_epsilon is a global smooth diffeomorphism.
Its material image and own exterior are the complete images under
that map, so all legal CB topological conditions are preserved.

Forward displacement bounds are immediate from (P30).
For the inverse g=Phi_a^-1, its zero-order difference is at most
|a|||V_epsilon||infinity and ||Dg||<=2.
Differentiate g+a V_epsilon(g)=Id repeatedly.
At derivative order j>=2 the leading matrix I+a DV_epsilon(g)
is inverted with norm at most two. Each remaining term contains
a D^l V_epsilon(g) times products of derivatives D^beta g whose
orders sum to j. Suppose r of these factors have order >=2.
Using induction, their total contribution is bounded by a fixed
order-dependent constant times
|a|sigma^(-j-2)(|a|sigma^-3)^r.
There are finitely many partitions at each fixed j, and
|a|sigma^-3<=c1<=1. The j=1 difference follows directly from
Dg-I=-a DV_epsilon(g)Dg. This proves
||Phi_a^-1-I||Cj<=K_j |a|sigma^(-j-2)                    (P31)
for recursively finite K_j, with no j-dependent shrink of a.

The exact normal and area formulas on Sigma are
nu_a(Phi_a y)=D Phi_a(y)^-T nu/|D Phi_a(y)^-T nu|,
dS_a=det(D Phi_a)|D Phi_a^-T nu|dS.                     (P32)
Differentiate these formulas j times on the fixed Sigma. Their
denominators are bounded away from zero. The same product counting,
now with derivatives of D Phi_a, yields differences from the
original normal and area density bounded in Cj by
K_j' |a|sigma^(-j-3).                                  (P33)
This counts the extra derivative genuinely needed for these quantities.
It does not identify their price with the displacement Cj price.

For an explicit uniform reach reserve choose eta_B>0 so that
||Phi_a-I||C2<=eta_B implies a positive lower reach for the image
of the fixed compact Sigma. One direct quantitative choice is obtained
as follows. If the original reach is r_B, the lower and upper
distance factors of Phi_a are m>=1/2, M<=3/2 and its second
derivative norm is K<=eta_B. The normal-chord inequality and
Taylor's formula yield
reach(Phi_a Sigma)>=m^2 r_B/(M+K r_B)>0.
It follows by applying
|nu_x.(y-x)|<=|y-x|^2/(2r_B)
and normal transport in (P32) to two wall points; the quadratic
Taylor remainder adds K|y-x|^2/2. This is a bound for the COMPLETE
embedded wall, not just its curvature at one point.
Choose, for example,
a_geom(epsilon)=min{c1 sigma^3,
                   eta_B sigma^4/(1+V_2),
                   rho0 sigma^2/[4(1+V_0)]}.           (P34)
This ensures the stated reach and collar reserves.

For a=s^2 delta the additional inequality s^2 F_0<=1/4 gives
||a f_epsilon||infinity<=delta/4.
Every point of closure(C_delta) has distance at least delta from
the original Sigma, and every new wall point differs by at most
delta/4 from its old point. Thus its distance from the new wall is
at least 3delta/4. Along the isotopy it cannot leave the material
without meeting that wall. Hence closure(C_delta) stays inside
Phi_a(B) with the displayed gap. Any fixed D contained in
closure(C_delta) is kept as the SAME material, not acted on by Phi_a.
Its complete geometry, channels, reach, tuning and inverse are
unchanged. Only the outer map is executed. Its support may overlap
the position of D as an ambient vector field; the two bodies have
independent maps, so that overlap does not move D.

Combining (P30)--(P34) with |a|<=2e_lead/z gives the explicit
fixed-order leading-residual costs stated in S. Since sigma is
fixed before n,h, (9),(P34) are finite initial upper bounds on s^2.
They can be included in the initial grid choice at each chosen delta.
The actual shape derivative from native 9c gives
d/da Obs U_{Phi_a(B)}|0=-A_B f_epsilon.
This interpretation uses the original q_B, never the conormal of
the inner material at the outer wall. No nonlinear decrease or
first-reuse estimate is derived in this section.

## 7. Exact finite-design and next-target obligations

This proof's constants are uniform in delta only on the explicitly
specified initial family sharing the same original B,p,W.
One may restrict the available be009 continuation width to
epsilon_B=4delta and take delta<=1/(2k); this realizes each small
delta as an admissible INITIAL affc housing choice. No already
qualified body's gap, grid or channels are subsequently reselected.

For a fixed chosen delta, take the full initial source design of
fact_id affc6ad13adab66d: an even integer n>=8, s=2 pi/n, all its
real rows, its one fixed feedback row, and its finite positive routes.
Let H_n be its three complete source columns at source-path parameter
zero, G_n=G(H_n), b_n=b(H_n), rho_n=rho(H_n), and A_n the full real
symmetric interpolation matrix just displayed. The accepted initial
qualification gives G_n>0 and rho_n>0. Its source expansion is
R_src,n=E_delta g_delta-rho_n H_n c0
       =s^2 L_delta+R_quad,n,delta,
||R_quad,n,delta||Y_plus<=C_src(delta)s^3.                (P35)
This includes the full periodic quadrature, real-row perturbation,
removed row, fixed feedback and passive rescaling.
Its fixed-delta proof does NOT give a delta-uniform C_src.
The shrinking two-dimensional Gram block in (5) makes dropping
that dependence particularly unjustified. A sufficient relative
restriction for an error fraction eta is
C_src(delta)s <=eta (z/2)delta.                         (P36)
This must be imposed together with affc phase/chart, feedback,
positive-strength, routing and six-root constraints at the SAME n.

For clarity the finite-h physical error has the exact decomposition
at the same real six-root solution. Let mu>0 be the square root of
the lowest Dirichlet eigenvalue of the unit disk and let
t_h=h^3 exp(-mu/h) be the accepted aperture scale. Let w_h be the
three complete PHYSICAL moment-normalized lift columns, v_h the
complete complementary original-plane field, Z_h the complete Schur
matrix, and alpha_h the actual physical moment coefficients. Put
Hhat_h=w_h/t_h, Fhat_h=Hhat_h^infinity,
Ghat_h=Fhat_h^*Fhat_h, bhat_h=4pi Fhat_h(-d).
Here the j-th component of bhat_h is 4pi Fhat_h,j(-d). At the SAME
six-control root, the accepted complete identities give
Re Z_h=t_h^2 A_n, Z_h=t_h^2(A_n-ik Ghat_h),
b_h=t_h bhat_h, and Z_h alpha_h=b_h.
With that SAME real Schur target A_n put
Mhat_h=A_n-ik Ghat_h,
c_h=t_h alpha_h=Mhat_h^-1 bhat_h,
c_n=(A_n-ikG_n)^-1b_n=rho_n c0.
For fixed delta,n the accepted convergence Ghat_h -> G_n>0 makes
Ghat_h>=lambda_min(G_n)I/2 for all sufficiently small h. Taking the
imaginary part of the Hermitian pairing with Mhat_h gives
||Mhat_h^-1||<=2/[k lambda_min(G_n)]. This derives the inverse used
here; it supplies no bound uniform in delta,n.
The actual total field is U_Dh=v_h+Hhat_h c_h, and hence
U_Dh-[U_Cdelta+H_n c_n]
 =(v_h-U_Cdelta)+(Hhat_h-H_n)c_h+H_n(c_h-c_n),            (P37)
c_h-c_n=Mhat_h^-1[(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].        (P38)
All three coefficients and Gram cross terms remain; in particular
the finite-h third coefficient is not assumed zero.
The actual root, entire complement, physical mouths and rounding
belong to these same objects. To transfer (6) to the actual source
one needs (P37) bounded by eta s^2(z/2)delta, jointly with (P36),
at one strictly positive initially chosen h. Native fixed-design
convergence supplies qualitative small-h selection for each fixed
design; this proof does not establish a delta-uniform modulus.

Finally an actual finite outer step needs its complete nonlinear
remainder compared to e_actual=||Obs(U_B-U_Dh)||X.
If a paid initial error bound
||Obs(U_B-U_Dh)-s^2 Obs L_delta||X<=eta e_lead,
0<eta<1, is available, then
(1-eta)e_lead<=e_actual<=(1+eta)e_lead.
That elementary comparison is the precise condition under which
(8) becomes a price linear in the ACTUAL pre-update residual.
It is not an assumption silently supplied by a small absolute error.
This packet does not re-prove R29's nonlinear M/L or first-reuse module.

After moving B, the new outer conormal, exterior operator, target
residual, original-load identities and any needed inward continuation
are those of the NEW physical body. Its wall is generally no longer
half-turn invariant, and the old W does not automatically continue
its field. The family in (4)--(6) is a family of initial housings of
one original B, not a family invariant under the executed controller.
This is the first unproved arrow for any recurrence based on the
present source mechanism. The full-source family price improves the
initial target information but proves no new H, repeated net decrease,
summable geometry, macroscopic migration, exact matching pair, or
completion of the long-term Goal.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json.
codex
I’ll use the sequential-verification, reference-checking, and report-synthesis skills to check the proof and its cited facts, then write the verdict to the specified JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g glossary.json -g 'be009316fe50f7a8.md' -g 'affc6ad13adab66d.md' -g '9c6765dbbdd8695f.md' -g 'edce6d1507222d53.md' .." in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/edce6d1507222d53.md
../fact_graph/facts/affc6ad13adab66d.md
../fact_graph/facts/9c6765dbbdd8695f.md
../fact_graph/facts/be009316fe50f7a8.md
../materials/pharos_reference/AGENTS.md
../workers/stage11n/results/real_residual_closure_20261022/sources/be009316fe50f7a8.md
../materials/history-preservation-20261021/archive/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../delivery/inputs/materials/research_archive/AGENTS.md
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../expert_guidance/GUIDANCE.md
../stages/20261013T030350Z/results/max/round35/dependency_graph/edce6d1507222d53.md
../stages/20261013T030350Z/results/max/round36/dependency_graph/edce6d1507222d53.md
../workers/closuredeep/round4/inputs/9c6765dbbdd8695f.md
../subagents/sub61/review_binding/n47_r18_actual_profile_interface_20261022/GUIDANCE.md
../subagents/sub61/review_binding/r2a17_whole_order_loss_20261022/context/GUIDANCE.md
../subagents/sub61/review_binding/n47_whole_working_domain_20261022/context/GUIDANCE.md
../stages/20261013T170103Z/authors/A/round05/sources/edce6d1507222d53.md
../subagents/sub61/review_binding/r2a16_revised_whole_20261022/context/GUIDANCE.md
../subagents/sub70/audit_20261023_1009/sources/GUIDANCE.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
../workers/stage11r2a/results/real_residual_closure_20261022/FINITE_CHANNEL_H/sources/be009316fe50f7a8.md
../workers/stage11r2a/results/real_residual_closure_20261022/sources/9c6765dbbdd8695f.md
../stages/20261013T170103Z/independent/A04/checker/sources/predecessors/edce6d1507222d53.md
../workers/stage11r2a/round23_r22_whole_gate/sources/be009316fe50f7a8.md
../subagents/sub66/reading_sources/r45_whole_20261023/edce6d1507222d53.md
../subagents/sub65/snapshots/N49_20261022T1906Z/author/sources/be009316fe50f7a8.md
../subagents/sub66/reading_sources/r45_whole_20261023/9c6765dbbdd8695f.md
../subagents/sub66/reading_sources/r45_whole_20261023/be009316fe50f7a8.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/affc6ad13adab66d.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 当前资源命令 — DOUBLE_RESEARCH_CAPACITY_20261023T084318Z

用户原话：我希望加大投入。比如双倍的助手和工人。

立即在同一当前三维 Goal 01a164e4-53c6-7d53-bb49-b5b5923e9447 内，将旧约3工人+3助手提高到约6工人+6原生 pharos sub 助手，约12名实际研究角色，动态补位。main自主分配不同有效问题、保留健康在途工作，完成返回先接收再复用home；不重复启动。该条取代本任务下方所有约六研究角色的旧建议。唯一verifier、原模型账户、二维暂停、旧Goal及冻结工作保护均保持，无新deadline/tokenbudget，无对外发布。材料parallel12-20261023T084318Z的HANDOFF/USER_REQUEST/POLICY已完整读，实际名单与启动/待启动证据写该目录MAIN_ACK.json。数学任务和正确性门槛未改。

# 2026-10-23 同一任务恢复与进展问答

最新逐字指令已追加INSTRUCTIONS。按指定HANDOFF接收完整返回、写本任务PROGRESS_20261023.md并继续同一长期Goal；不是新目标、会话、模型或预算。旧Goal及二维保持原状。容量停滞不当数学否定。下方2026-10-22任务继续控制研究。

2026-10-23 04:42UTC 状态更新（数学记录，不是新增人类命令）：R22的完整R23消费者已获原生接受affc6ad13adab66d，correct/0critical/0gaps；同一正h两次原始完整残差固定比例净改善9/31、3/7以及完整有限路径费用和真实q图已核验。外壁在该路径固定，不能扩成任意双壁统一预算。H独立完整输入资格及首次真实再入、精确端点仍未完成。N50/R39/R21保持AUTHOR；N51完整返回也为AUTHOR：实际目标的局部h一致价格/相对范数有新候选，两种明确上证书仍不可付，不是最优价格下界。现N52攻实际孔口/背景参数导数，R24攻有限控制器首次资格，R40攻实际全壁族与同阶几何；不强迫未用相位价格，也不把第一次H偷换为永久不变迭代。

05:08UTC 数学范围校正（非新命令）：R24新局部完整输入/首次模块再入候选已全读并获whole独立无实质gap意见，仍AUTHOR5290a127cb976f86；不是完整H。任务3.2/4.1有限几何逃逸要求一直有效，先前line104-only清单不完整，现明确纠正。独立scope意见GM7c658be79465b3e5与whole意见GMd2509cd536ae2a63均保此边界。R25已接实际outer普通目标耦合首probe，N52/R40继续；新事件checkpoint0505，控制05:34:10、宏审06:34:10锚不变。

# 当前最高指令：PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022（2026-10-22T18:33:48Z）

本次人类明确启动仅属本任务的全新三维 Goal，接续当前项目历史；旧 Goals、二维与其他任务保持暂停。完整命令已逐字追加 INSTRUCTIONS.md。固定任务在 materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md，SHA-256 d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5。

第一承重 H 必须在同一有限设计、正尺度、原平面波实际 pair 和同一参数表上，完成未经增误差预处理的完整残差固定比例净改善、完整实际双壁几何/物理响应费用与第一次真实再入。优先先筛几何可达性，再攻 actual-target price；普通控制允许必须活动的完整内外壁。N48 任意微小下降、弱稠密、R18 增阶输出都不等于 H。最终仅原题精确合法不同 CB 反例与完整独立接受依赖可完成本 Goal；中间均 CHECKPOINT。当前任务无固定研究截止或新 token budget，动态约六研究角色、一个原生 gate；主线程自主分配，不全表重启，不碰受保护 control/main/R008/PR91/冻结件。

Papers the expert named (new): Rüland–Salo, Quantitative Runge Approximation and Inverse Problems, Theorems 2–3, https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf ; 检验较大已付域上的真实目标相对控制能否改善真实 outgoing/restricted-real-control 价格。已由 sub66 获取到 literature/papers/Classical_Runge_L12.pdf/.txt，读 pp1–8 与证明；main 读完整适用报告及原文定理2–3/核心证明片段。准确范围见本任务 RUNGE_PRICE_ADVICE.md，不直接移植原 bounded nonresonant 定理。

Do not cite / superseded (new): 本任务 diagnostics、A42、N48、R36/R37 均保持 AUTHOR_RESEARCH，未 native 接受不可当事实；旧暂停命令只对本新激活三维任务被替代，其余保护保持。

本任务主观察定义已在 activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md 第2条冻结（18:56UTC，尚未资格化任何H实例）：50/k到52/k完整外环带的H²加全FF4的H²(S²)，大域46/k到54/k，初始probe路径支持在44/k内。数学费用/再入必须回到同一定义，不把不同草稿范数直接粘接。此为已派同一任务的接口明确，不是新route或数学接受；若几何类不适合，须先报告精确缺口再共同修改。

以下为历史方向记录；与本段冲突的暂停/配额/阶段截止不控制本激活。

# 历史最高指令：归档后暂停；现处于 DRAIN

用户原话：“目前所有结果在仓库里更新，并告诉我位置。”“完成后暂停所有任务。”完整转达追加INSTRUCTIONS，材料materials/archive-pause-20261022t105343z/POLICY.json已全文读。

从现在起不补派、不新gate、不自动续轮、不为收尾修复。此条覆盖下面所有动态约六/持续补接/高强度指令。ops负责上传验证；main只保存当前数学与可恢复检查点，核对公开状态。收到ops“上传已验证完成”后，原生Goal必须PAUSED而非complete/blocked，写PAUSE_READY，由ops停确认归属的角色/服务。未收到前Goal保持active但只做收尾，不研究扩张。二维停止，原题未解，模型账号/事实图不改。恢复须人类明确授权。

A49整包N47预检在此指令前刚开始，未提交nativegate；为落实禁新gate已经原生force停止并保留全部公共稿。N48与R2A20请求本轮结束后自然停止；三个在途helper按各自原任务一次返回，不续派。所有中断/未验准确保留。


# DRAIN自然返回：N48完整作者稿

main完整读worker_report/stage11n/20261022T105705Z.md、actual_step_n48/S.md及RESULT.md。新完整AUTHOR aa3fb4b0dd8e6d90声称一次真实双体强残差下降；||R_new-(1-theta)R||out<=theta||R||out/2，沿N37实际theta_N=m_N>0序列。原unitp/全CB/完整FF4保留，实际outer q_o-Q误差先由O(t²)对R>=c_Lt支付，移动外壁Eulerian延拓与新正工作域内部另证，fixedpositiveh实际受限adjoint选择和全mixedTaylor不借N47极限结果。零limit也由独立R下界处理。

这不是native接受，尚无整包独立意见，main不冒称读过整P。无successive再入域/新target费用/不滞留/可求和/宽度/精确pair结论。按人类暂停指令不安排整读、gate、修复或后继。N48已自然停止，源及完整稿全部保留；未验不能当已确立，也不能因暂停说数学不成立。

恢复后只有人类授权才能审查这个WHOLE对象；重点为实际移动outerdomain与强残差组装，不只挑某个误差引理审。原题依旧开放。

---

# 18:38状态询问：不改变当前研究指令

人类逐字“看看最新进展，我们在正轨上吗？”已追加INSTRUCTIONS。按17:31基线报告R35/R18新接受及实际失败；0344不重复计功。N47/R36/R19整包独立无所见实质缺口意见于当前自然边界全部main读，仍是AUTHOR，不是fact。本问答不另派证明/审核/上传；既有动态约六自主补接、单gate、原模型账号、二维停止和复盘锚不变。报告human_report/ON_TRACK_PROGRESS_20261022_1838.md。

---

# 新接受R18：独立移动输入球的完整物理单步

R18 entireaa9b6ba2ea9d515f，actualrun20261022T101630Z_b318ea0a53a6 correct0critical0gaps；main whole nativeS/terminal/独立意见读，完整freshS/P与原作者仅末LF差异绑定，GM6c7f50be7575887c。ONE固定positiveh实际体/完整inverse，独立Gevrey-s base和profile球、实际面积mean0、全小指定epsilon/双符号/wholecomplexcollar+complexFF4，固定positive s_plus输出宽、实际regraph/topology/qzero均已验。finiteR40Lambda/fullmixed和旧norm错误在新完整证明内部支付；旧R16wrong/R17gap不被改写。

正则性物理单步子路线substantial progress；常数依赖fixedbody/h/design，s_plus>s非同阶selfmap。没有actualtargetprice、跨design可行预算、下一真实残差律或收敛。N48仍保护其fixedh N37在途proof，不为新fact打断；后续使用须精确输入ball/realarea/支持与观察域核对。A48正自然绑定报告，gate已终止，无第二gate授权。其他N47/R36/R19候选仍author/whole读，R37新fixedknobs消费者未完成。整体方向有据但原题strictpair开放。
下一10:45:31control/14:15:31macro不重置；完整报告和承重变化在事件snapshot纳入，旧checkpoint不改。

---

# R19自然返回：实际源余量有完整定量作者候选，物理共同预算仍未付

main完整读102524自然报告，GM08bb220a40296c9c。AUTHOR11ee2863e7b94db7声称在原positive n×n三profile族、s=2π/n，frozengrid观察导数下beta~s^-1、phasegradient固定正极限，完整curvedkernel/realrow扰动均计价。最终Q_new<=CYs²（删除一farrow后不保指数精度），反馈e=s³/k，lambda~s²、r~s³、annulus~s5，physicalchart尺寸O(s6/k)含cs9/k盘。所有只是作者级；sub62 whole独立读，不gate。

真正未付为物理e_nu,n(h)<=c s17、d_ap,n(h)M_nu,n(h)<=c s20等共同h(n)模量及routing/6geometriccontrol/receiver/actualtarget/Gevrey费用。固定n最终可取h不等jointprice。此源子路线有潜在modest/substantial作者进展，但尚无接受成本/终点。当前R19自然收束由whole读承接，其他A48/N48/R37/sub61/sub63保留，准确六份看STATE。main另存39397726ed3be6ea“高频正权重再分配是否降低farrow删除偏差”的未派发假设；没有启动新任务，也不把它或现有proof当结论。旧jointdesign止损不重置。

---

# 宏审自然返回后：N48实际强残差步与R37固定原参数预算

main完整读N47自然101459报告和全S、R36自然101720报告、sub63整个架构意见及sub62整个固定旋钮适用卡。N47作者91e5已付声称的实际正工作域，sub61 whole；R36作者aaf41已算额外-VL^-1H(K)/4与共同drift，sub63 whole，H(K)=0实际positive tensor可行性未知。直接把N37贴retunedbudget的拼接停止，不宣布moment无解。N48新实际UNRETUNED固定positiveh双体强残差步，保真实outer q_B/Q_h差和下一域；区别已接受710 L2K下降，不重复旧例子、不需免费跨m预算，亦不推迭代。

sub62精确wholeacceptedR35P适用卡支持新的fixedknobs问题：prebranch(f,s)product实际receiver/load/Gram/Schur导数和positiveGram已付，s=0可作为新物理family候选。R2B37完整TASK在R36自然报告读后nativeassign/cmp/start；证明全fixedu map/C3/全Taylor及varyingrealM，不能只把旧S5改名。当前untested，不替R36或N47做正确性结论。R19继续source，A48solewholeR18 actualrun101630在途未accepted。

宏审1022已发布不改；本次自然交接记录当前方向，下一10:45:31control/14:15:31macro不重置。准确当前六份以STATE现查为准，旧childPID筛选不能代表新round/helper。

---

# 10:15既定宏审：继续有界同设计连接，整壁收敛尚无证书

本次是原四小时锚点宏审，不由人类状态问答另设。主方向仍人类授权的严格原题CB反例；原模型账号、动态约六、单gate、二维停止不变。所有36关键条目/历史正面范围继承，原PROBLEM未改。

**整体C路线评为modest but real progress；精确整壁消费者仍lack of progress。** 这两个判断不矛盾。近两小时0344付同一合法有限体上的强seed与EXPOSED相位入口，edd0edcc980e8fcc付一固定设计局部完整同步调谐C3预算，分别在源入口和forward子路线构成substantial progress。它们都解决真实非平凡接口，不是条件重述；但尚无actualfulltarget可支付修正或残差下降律，不能按模块数提高原题成功预期。

**与上个宏审比较。** 06:15时N37固定body/profile机制、初始同体seed正面正在落实，费用受埋藏cap与通用全逆束缚。现N37/be009/0344/R35均保完整原源/核/同根范围，R35从两个局部传输因子取得新前向预算；N41旧成本稿被原生拒绝，修订仍作者，不能用作不可能性。旧cap-only/弱传播/高CS直接selfmap/fixedouter bounded支持逆止损已执行。变化是找到可用暴露输入及实际局部预算，尚没有终点闭合。

**实际控制与范围。** N46完整endpointadjoint和实际scalarcorrectedtarget TRACE兼容/固定m h-independent profile选择为作者modest but real；原Y升级因真实continuation域不够而bounded failure。全对象无gap意见只是advice。N47完整101459报告和S已main全读：作者91e5f30f1a55af92内部支付实际target延拓、内观察面伴随与全annulus守恒pairing、positivecomplexwork及fullFF4选择；非零target用同profiles/价格只一致h，零分支absoluteo1。原Y失败不改；现sub61 whole读，尚非fact。N48新有界实际双体强残差阻尼步，保实际outer q_B与Q_h差、所有物理mixed项/真实下一域，不借retuned预算，未试成。R36完整101720自然报告main全读：AUTHOR aaf41e13aec2cb9c已算真实retuned算子为原imaginary项减V L^-1 H(K)/4；选λK0±Lr带共同drift。其完整uniformkernel/物理sequence/成本与Vinjectivity待whole读，不是fact。puresigned方向还须实际positive tensor同时满足div(KJ)=±r和H(K)=0；未声称H非零或不可行。直接贴N37到R35的旧拼接停止，剩余是明确新moment接口。main新fixedknobs筛查cd6429c012193d40检验R35 prebranch product估计能否支持原u_h不变的forwardmap；当前untested，不能免费把它当推论。两条用于比较真实映射选择，不重复派证。

**正则性与费用。** R18 movingbase/profile完整指定epsilon响应、R16整范数修订均获whole no-gap ADVICE，仍未accepted；A48只负责完整R18首次gate预检。R18输出s_plus>s，fullinverse/design/h依赖在；即使接受也不付inputreset/actualprice。跨设计源卡证明了“尚无证书”的精确位置，R19只测实际原子法导/相位/chart量化，不推全联合成本。seedforall epsilon先选design，不能换成某个design自己的residual小于r_m/C_m；这个存在性仍是独立全局缺口。

**历史与全局替代。** C049/C050原实际共振、全部三模与六实调谐经准确前件使用；C127完整固定body响应保持原审信用；C093–095一般局部解析双壁逆、同plane远照射和jointdegree/二次残差律是正面基线，当前CB消费者尚不能使用其完整几何出口。一般N/X、C043/C137源预算、knownside/强解析等保持停放记录与原量词；没有新独立原源限制，不因当前C活动量抹掉也不擅自改回U。不存在已证全局不可能性。

**分配和止损决定。** N47自然完整返回后单assign/cmp/start N48实际双体强残差步；R36自然返回后由sub63整个新算子独立读承接，旧工人不恢复旧数学；R19有价值在途保留；A48一次完整R18门禁；sub62只核固定旋钮新适用性；sub63整个宏审意见main已读，现新整读R36；sub61新整读N47。意见明确缺跨m统一率不单独否定fixedh小阻尼一步；实际完整map/domain和目标费用仍须先付。全部角色问题不同，途中完整返回即吸收。若目标域/响应map/cost只被换成新假设，就结束对应具体组合，不无限补条件模块；不再自动第三次缩norm、加腔口模态或重复gate。两种物理map消费者都失败后，须先综合共因再给新路线。R35/0344接受不重置旧止损。

下一control10:45:31UTC；下一macro14:15:31UTC，均继承原锚。自然关键返回提前判断，未返回不强制终止，宏审不是给每项任务新的四小时预算。当前最小终点仍需同一actualfulltarget/实际realcontrols/真实费用/强域更新与可求和C∞几何，或者独立全局存在机制；两者都未有。准确liveness单gatephase见STATE。

---

# 新有界适用性筛查：固定原六旋钮能否直接使用已验前向输入

mainGMcd6429c012193d40。R35已验S7在选retunedbranch之前给独立(f,s)product估计；提出新HYPOTHESIS：在s=0固定原u_h，允许归一实Schur随f变化，完整Gram耗散能否仍给同Y C3，从而与N37/N46的UNRETUNEDmap对齐？目前非推论、非新fact。sub62只读新接受证明的完整承重部分，找精确可迁移接口或首未付估计，不构造证明、不代R36的carrier/common-drift计算。R36有价值在途保护，N47目标域及R19源余量不重复。此依据新已验product输入的独立screen使实际六份恢复；不是为问答/凑数重复任务。当前进展等级untested；若无真实新接口即结束。原10:15:31macro/control与止损保持。

---

# 当前：R35完整同步调谐预算已接受；实际目标的域／映射接口仍未闭合

09:45原控制在自然工具边界收束。人类原题反例、高强度动态约六、单gate、原模型账号、二维停止均不变；状态问答不改变策略。新完整事实edd0edcc980e8fcc（R35，run094059，correct0critical0gaps）与0344暴露seed均保留准确范围。main完整自然095309报告、native S、terminal及whole意见已读，fresh整个S/P只单末LF差异绑定；不继承作者/助手全部P阅读。

**前向预算子路线：substantial progress。** R35在一冻结be009设计、远离全部嘴/管/腔/调谐支撑的暴露片上，给h-independent C2形变球，真实六调谐增量和前三导数O(t_h²)，完整原O_eta/FF4的C3和cubic余项，gapδ/2。精确两侧Schur配对两个局部O(t_h)因子，完整complement/原p/Gram/receiver都保留。它真正去掉该局部通道的通用指数前向损失；不付targetinverse、retuned signedphase、跨design费用、zero persistence或第二整壁。

**实际目标子路线：modest but real作者认识，原fullY任务bounded failure。** N46完整093304报告main全读。294985fb2b6600fd以完整三列与原load建立UNRETUNED singularlimit的endpointadjoint、H1/2迹annihilator，并内部证明实际canonical scalarcorrectedtarget满足该迹相容；非零极限目标有fixeddesign/h-independent平滑控制选择。零目标分支只有absolute o(1)。但R2B33真实延拓只到小collar，原seedY向内δ/4，不能免费升级；auxiliary pointsource只否定genericupgrade，非实际pair。旧fullY消费者在这个接口停止，未宣布actualcontinuationfalse。

明确选择N47的辅助范数：在ACTUALtarget有延拓的区域内先固定一个正complex工作collar和更内观察面，保完整FF4，要求内部支付目标延拓/相容/控制/强域传递。这是新有界consumer，不是N46原Y成功或改变PROBLEM；若仍只条件性延拓便结束，不自动第三次缩norm。retuned与unretunedmap尚不能混用，R36独立承担完整actualretuned phase响应。跨设计的实际atomic source/phase/chart余量由R19承担，不能用正Gram或连续q_W替代。

R18整篇独立意见main全读：完整movingbase/profile球上全小指定epsilon物理响应，内部finitecalculus/R40Lambda及norm修正未见实质gap，仍AUTHOR1d0f5a6336c952f0。R16整修0bb5939a0c9f7a2b也获whole无gap ADVICE，main全卡读；旧R16wrong与R17gap不变。A48承担完整R18首次门禁，区别R16孤立修补、无重复gate；不另审R16以堆模块。Gevrey子路线目前modest but real作者推进，outputorder/width/reset价格和actualnexttarget没有闭合。

当前分配：N47实际目标workingcollar；R36同步调谐signedphase；R19atomic source跨设计余量；A48整个movingGevrey首次门禁；sub62整个N46正面及failure独立读；sub63为原18:15宏审独立比较四个映射的同设计相容和具体止损（非新证明）。sub61完整R16阅读已结束。任务先完整报告/卡读后单独native启动，不恢复旧数学，不把dispatch计进展。

原题终点仍lack of progress：尚无同一actualfulltarget的可支付实内外修正或精确收敛pair；新前向预算值得使用但不使缺口成为例行估计。原N/X与known-side、C043/C137及全部Rethlas信用保持，人类focus停放而非数学死亡。C093–095的真实双壁逆、原plane有限远照射和jointdegree/实际二次残差律为正面基线；当前尚未付CB里的对应闭合。

旧球目标、弱插值/三球费用拼接、高阶直接selfmap、fixedouter bounded-supportinverse及N46旧Y升级均保留明确止损。下一原control及macro同为10:15:31UTC（香港18:15:31），不重置。决定证据是同一实际映射与target/domain/cost相接，或证明当前具体组合失败；候选/新派工/待门禁都不是收敛证书。准确活进程仅见STATE。

10:05自然返回补充：sub62整个N46阅读main全文吸收，whole无实质gap仅ADVICE；TRACE正面与原Y失败均保留，未新gate。当前实际五份，sub62不计live。约六为动态建议；在N47/R36完整交付前不派重复证明或第二份同对象阅读来补整数。sub63独立宏审意见与四个workers继续。

---

# 09:28人类状态与路线评估：不改策略

用户逐字：“看看最新进展，我们在正轨上吗？”已append-only登记INSTRUCTIONS。按实际接受、作者候选、拒绝和完整返回回答human_report/ON_TRACK_PROGRESS_20261022_1728.md；方向合理与已有收敛证书严格分开。本次不是新战略／预算／截止／proof派工／上传或重复审核授权。既有自主高强度三维反例、动态约六、单gate、模型账号／原题、二维停止以及09:45:31control/10:15:31macro原锚保持。原C093–095信用和具体失败止损继续。

---

# 当前：暴露同体种子已接受，真实目标与同步调谐消费者接续

09:15控制／事件综合。人类原题反例、高强度动态约六、单gate、原模型账号及二维停止均不变；本次状态问答不新增方向。完整暴露seed0344a2af43a272ae已原生correct0critical0gaps，实际run084200，main完整S/terminal/N45自然085411报告读，完整S/P与提交仅单末LF差异绑定。原34关键条目全部继承，新第35项；A36closure、N37fixedbody/profile、be009buriedseed及全部Rethlas正面信用保持。不存在第二整壁或原题pair。

新事实解决的是同一实际合法有限体上强小残差与EXPOSED横截qzero/相位annulus同时存在；先选有限设计再取同一小positiveh，λ/r/路线常数依赖design。源beta条件与曲壁全核、真实同根trace传递已付，不是选自由入射；没有jointdesign残差/成本率。fixeddesign源输入为substantial progress，原题终点仍lack of progress，不能按新增节点判断近乎完成。

R35完整AUTHOR3b40def940d3f9b1及085715自然报告已main全读：一冻结设计/分离普通暴露支撑的h-independent C2球，真实六调谐差和3导数O(t_h²)、完整sameY C3及cubic余项，gapδ/2；全Schur/完整complement/源/receiver自洽保留。其作者级新机制是两次传输相抵消完整resonant放大，modest but real候选推进，不是targetinverse。sub61整篇独立读，未gate。
R18完整AUTHOR1d0f5a6336c952f0及085843自然报告已main全读：独立movingGevrey-s base/profile球上所有小指定epsilon的完整双向响应、common s_plus正宽与geometry；实际有限参数calculus/R40Lambda及全部范数修正内部支付的声称。modest but real作者候选，sub62 whole读；无accepteduniform、更无output回原inputorder。R16实际wrong1critical/0gaps和R17wholegap保持，不能摘未批评部分为真。

sub63强target卡全文吸收：整个内域对接和M<=CB e在AUTHOR范围有用，不再借旧弱迹插值否定；incoming/Gevrey价格支路依赖已拒绝R16，GM99b80d0cead15814明确纠正，B_G<=C_(m,h,kappa)e仍是条件证书。sub61升阶卡全文吸收：同域范数reset有真实factorial-sup价格，须分付physicalordergap与resetgap；实际epsilon=theta*B、完整混合/新目标/正域/累计几何未付，不是Newton或globalimpossibility。

实际新分工的数学理由：N46在新accepted exposed输入上核fixeddesign h-limit ACTUAL scalarcorrectedtarget的全反馈相容和uniformselectionprice，不再普通dense；R2B36直接核ACTUAL retuned map的完整signedphase/finitecolumns，不能把R35便宜budget装在N37unretuned方向上。sub61读R35全包、sub62读R18全包；sub63新筛查跨精度design的beta/phasegradient/chartreserve，区别N46 fixedm。A44修复任务的round45遇真实modelcapacity中断、无新自然报告；原生SAME TASK继续round46，非新派工/报告门禁绕过，不更换modelaccount。r2a18自然完成后由whole阅读承接，不重跑旧数学。新派工untested，不计进展；无新gate。

首独立缺口仍为同一actualtarget的有费用真实inner+outer控制，含相位/零点可除性/源反馈。其后是同design残差与controlwidth/geometry/fullTaylor共同可行，再是下一ACTUAL强目标和收敛全壁。旧球目标、弱插值传播拼接、高CS selfmap、fixedouter bounded supportinverse具体止损保持；一般N/X独立源限制按人类focus停放而非数学死亡，返回需新独立source，不重演旧模块。

下一原control09:45:31UTC，macro10:15:31UTC；完整返回/承重失败提前比较。原12:00和14:15止损已执行，不因作者候选重置。准确liveness见STATE，不以路线分工代活进程。以下旧pending/分工均历史，被本节覆盖。

---

# 08:45控制完成

全路线及实际六研究复核完成，任务保留且明确边界；唯一wholeexposedseed run084200在途，未接受。R16wrong/R17wholegap保持。下一原control09:15:31UTC、macro10:15:31UTC；关键完整返回提前处理。控制记录control/launch-20261021/CONTROL_BEAT_0845.md。

---

# 08:43完整阅读返回：R17的定量证书仍有具体缺口

sub61整个R17意见main全文读：WHOLE_OBJECT_SUBSTANTIVE_GAP_ADVICE_ONLY，原P1.4同样漏输出分量因子；扩大常数一句没有明示修好所印pair规则。没有native R17 verdict，也不反驳定性存在，不能把其余片段当通过。旧07019/意见冻结；不另派重复fixedbody修补，A45完整R16修复与R2A18自身完整movingbase证明各须付真实范数。GMd7ff4e0892cdab39记录准确结论。

sub61自然释放后新有界架构任务只核Gevrey增阶能否支付固定正宽重置及其真实代价，区别旧乘性宽度塌缩；不得免费令epsilon小于实际目标/控制成本，不证明抽象迭代。r2a18物理PDE、r2b35特定retunedforward、sub63实际target供应不重复。n45唯一wholeexposedseed gate保护，模型账号/二维停止/原08:45控制和10:15宏审不变。这个新计划未测试，不能算数学进展。

---

# 08:34自然交接：两个完整正面候选与定量修复

N44完整082446自然报告已main全文读，R16 wrong/1critical/0gaps终态全部绑定；无接受片段。R2B34完整S及sub62整个独立意见已main读，无实质缺口仅advice。唯一下一gate由n45承担整个原4dff1543e6c01f2d exposedseed，不重复be009，不缩小结论。a44任务完整修复R16范数和全部运输预算；其首执行round44因模型capacity在数学工作前退出，原生同模型自动恢复为实际round45，TASK未改，无旧数学重演或私有修改。只在新round确认后请求自然报告边界停止。原N41修订f8f418c363835203暂存待后续完整判断，不挤占当前正面物理输入的唯一gate。

当前有用六份为stage11a round45(R16整稿修复)、stage11n round45(整个exposedseed唯一gate)、r2a18(movingbase全响应)、r2b35(局部同步调谐全非线性预算)、sub61(整个R17独立读)、sub63(实际强target供应接口)。sub62已完成不计live。全部报告先读、新TASK单assign/cmp/start；没有为状态问答额外gate，门禁依据是完整新承重候选及全独立阅读。

R17固定base全小epsilon是作者级modest but real单步进展，未native；R16的critical转换错误在后继内证中须单独排查。A42整篇无gap意见仍非fact，其普通暴露q只有统一上界/有限极限，不是处处非零。R2B34同体exposedzero虽有全阅读支持仍非fact，没有廉价控制或第二整壁。首独立缺口仍是同一actualtarget的有费用实内外控制，再是共同误差/几何/余项预算和收敛终点。原题lack of progress不因模块/角色数量改变，原历史信用不减。

08:15控制已完成，下一08:45:31UTC、macro10:15:31UTC及所有原止损保持；2D停止。精确进程和gate阶段只看STATE。

---

# 当前08:15控制与R16实际拒绝（08:24更新）

R16 whole run20261022T080054Z_4f01f5c85aea已WRONG/1critical/0gaps，main完整terminal已读，N44正在自然绑定/报告。P(14)从induced ell1 tensor pair到分量范数求和漏输出维数，反例v=((1+x)/2,(1-x)/2)有pair(1,1)而norm2+r；后续C_Z/transport预算未获支持。原no-gap意见不能覆盖原生拒绝，不否定定性Gevrey，不影响A36/N37/be009。准确公开note R2A16_ACTUAL_NATIVE_REJECTION_0821.md和GMd2220f57a869c98a；所有后继仍须在自身完整证明中支付实际范数，修复建议非接受。旧packet/意见不改写，无重复gate。

R17完整作者07019ccdd80a48a8及081122报告main全读：固定实际body/解析保护片、独立Gevrey-s profile球、s<s_plus，对EVERY sufficientlysmall epsilon以N约log(1/epsilon)^s、t=sqrt(epsilon N)实现全X指定双向响应，完整形变Gevrey-s_plus正宽范数<=C lambda epsilon^alpha(alpha<1/2)。新完整补偿及ordergap预算为AUTHOR modest but real单步推进，未native；不是movingbase/可迭代/费用已付。sub61 whole独立读，须核上述范数转换是否在其独立内证中出现，不能预判全稿错或对。新r2a18独立movingGevrey输入球的统一指定幅度完整物理步骤，必须付全radiative/calculus remainder，不把固定N37或R16候选直接当uniform。

A42 whole独立意见main全文已读，无实质gap仅advice。order-one q是有限极限/上界，不是逐点非零下界；所有原fixedsupport/fixedouter/paidretuning限定保留。R2B34暴露seed完整候选仍sub62 whole读；r2b35全局部同步调谐非线性budget新probe继续，sub63 actualstrongtarget供应接口继续。原N/X/强解析/原源预算及R019双壁inverse/同plane照射/jointdegree信用保留，人类反例focus不变。

全局：原题整壁仍lack of progress；R17单步与R2B34源输入最多作者modest but real，不能用更多模块替代actualtarget可达/成本和收敛。旧失败组合及固定外目标支撑方案止损保持，R16定量错误须完整修补而非假装局部regularity已accepted。当前n44/r2a18/r2b35/sub61/sub62/sub63；实际父模型进程见STATE。下一原control08:45:31UTC，macro10:15:31UTC，关键返回提前消费；模型账号/Goal/2D停止不变。

---

# 08:13自然返回状态覆盖

方向不变。A43完整N41依赖修补和R2B34同体暴露零点seed均AUTHOR自然完成；旧N41wrong保持，未新gate。当前n44唯一whole R16 gate、r2a17两阶物理步骤、r2b35新局部同步调谐非线性费用、sub61 wholeA42、sub62 wholeR2B34、sub63强target/Gevrey供应接口。torus延拓来源没有实际不可去性证书，已结束而非证明成功。原题/模型账号/单gate/二维停止保持。下一08:15:31控制、macro10:15:31；准确范围ROUTES顶，运行只看STATE。

---

# 当前状态问答与07:45控制（方向不变）

用户逐字：“看看最新进展，暴露材料壁的真实响应和误差与控制成本的比较有没有突破？整张零边界的精确闭合现在主要卡在哪里？”已追加INSTRUCTIONS，是状态问答，不改配置或数学目标。回答在human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md。原高强度、严格三维原题反例、动态约六、模型账号/单gate/止损继续；二维停止。

当前覆盖旧pending：N41完整gate已wrong/0critical/3gaps，无成本fact，seed be009保持；A42全作者返回只排固定外目标的局部有界支撑消费者，realouter+inner联合条件未解。R2A16全作者/whole独立无gap已完成但未native，n44整个必要gate与r2a17新物理步骤分开；a43完整N41依赖修补无gate，r2b34同体exposedzero、sub61整读A42、sub63实际torus延拓源核查。逐壁卡消除多余共同h²限制但不消除真实逆费用；jointdesign源筛查无可用共同率已结束。以上全是既有自主研究的自然接续，不因状态报告添证明/审核。

原12:00、14:15及后续具体组合止损已执行。下一原control08:15:31UTC、macro10:15:31UTC，关键返回先判。旧分工和pending文字仅历史；当前准确ROUTES顶与STATE。

---

# 当前状态与07:08人类问答（不改方向）

用户逐字：“看看高强度攻坚后的最新进展，同体环面种子的审核结果出来了吗？整张零边界闭合有没有实质突破？”已append-only登记，是状态问答；不为问答另开proof/gate/upload。当前已授权高强度原题反例、动态约六、原模型账号/单gate/2D停止继续。

07:15控制以新seed accepted be009316fe50f7a8为准，旧AUTHOR状态只作冻结历史。N41完整独立读后n43唯一gate，N42实际phase未判已结束；r2b33相对scalar作者whole no-gap不当接受/收缩。a42普通暴露壁响应、r2b34一已有行同体暴露zero、r2a16 movingGevrey与sub62逐壁安全预算/sub63联合design源筛查实际接续，完整任务边界见ROUTES顶及STATE。已有6角色中的自然返回及时替换，不凑同义任务。

原组合止损已触发并执行，不等于放弃原题：小残差+方向响应+closure不能自动得到exactpair。下一原control07:45:31UTC、macro10:15:31UTC；有实质返回提前比较。状态报告human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md。
---

# 最新明确执行：高强度终点攻坚，保留六个实际在途份额

2026-10-22 06:36UTC记录，用户逐字：“我建议现在进入高强度攻坚。”完整materials/high-intensity-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已读，原话和执行转达append-only登记INSTRUCTIONS。立即在已授权三维原题反例campaign中执行；动态约六actual workers/helpers、main自主机制/派工、及时消费返回并补有用不同后继。不是改原题、增角色预算或放宽终点，不新增模型账号/费用预算，不恢复二维。

当下已运行a41全samebodyseed必要gate前置、n42同设计加入完整实外壁后实际相位余项（n41已自然交完整成本障碍并停止受限消费者）、r2b33近零scalar费用、sub61 L2adjointselection、sub62局部Gevrey PDE支持、sub63孔口cell量化来源。保留全部有价值在途与唯一冻结gate，不为此回执另开角色/审核/上传。现有tasks含精确来源、已付部分、真正缺口、兄弟边界及失败停止条件。main综合优先级为同一设计seed→实际response→同尺度费用→完整实零壁，不能靠更多条件模块宣称前进。

A36accepted3079与N37修订accepted91c17995419db195已main原生确认；后者仅固定body/profile的完整双向物理归一响应，原拒绝和成本发散保留，不自动给endpoint。samebodyseed仍AUTHOR、独立整读无gap并非接受。Rethlas原审正面/失败/实际阅读范围准确继承，禁止重复研究或整库重证。

下一既有控制06:45:31UTC（香港14:45:31），下一宏审10:15:31UTC（18:15:31）；完整返回/关键失败先到先判。高强度不顺延失败设计：若实际残差/safe尺度、全余项或独立PDE/选择输入仍无新证，停该具体拼接，不堆腔/口/模态或换名延长。原Goalactive，二维停止。实际回执human_report/HIGH_INTENSITY_ACK_20261022.md，旧并发/方向被后续命令覆盖的历史仅沿革。

06:50实际后继覆盖：n41自然交actualtail指数必要费用候选，n42已新TASK生效。三个helper自然返回全main读后，使用新Murthyprimary启r2a16完整movinglocalGevreyinput；sub61实际exposedphase入口迁移、sub63 N41wholecost独立读，sub62结束不重启。a41/r2b33在途保护，四工人＋两helper。下一control07:15:31、macro10:15:31UTC，均原锚。

---

# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

06:15:31UTC宏审当前决定：A36已验；N37原gate wrong/P5，完整同S修订cb022965b16d67ac经whole独立读后由a40作唯一在途gate，未当接受。r2b32同体torus小残差＋actual q零点作者候选a57548fcb044f7fd在sub63 whole读；n41直接核同体环带共振响应与真实残差。N40 adaptive/retained three-ball product费用仍不够，旧弱误差插值＋传播组合停放；R2A14直接高CS selfmap停放。R2A15已自然返回，fixed球片正面保留但moving-base Gevrey M1缺。后继r2b33只探actual nearseed相对scalar价格；sub61核L2 adjoint-range选择，sub62定向primary Gevrey boundary输入。未试成不能计进展，具体native启动以STATE为准。原题pair未得。下一control06:45:31UTC、macro10:15:31UTC，原12:00与06:15止损已执行，不重置；自然返回先判。用户13:29仅状态询问，报告更新不另增gate/上传。

06:32终态覆盖：N37修订已整包接受91c17995419db195，a40自然完成；固定body/profile/序列范围及实际归一几何cost发散保留，不当uniform。a41同体seed整包必要gate准备，sub63完成seedwhole no-gap advice后转精确cell误差率来源；sixactual任务见STATE。旧N37拒绝不改写，C127历史信用不减。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

 succeeded in 0ms:
---
fact_id: affc6ad13adab66d
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2a
predecessors: [be009316fe50f7a8, 0344a2af43a272ae, 9c6765dbbdd8695f]
glossary_introduces: {}
external_refs: []
---

## statement
# Existing-channel finite net descent with compensated exposed charts

execution_backend: PHAROS. Worker stage11r2a, continuation R23.
This is one complete scoped proposition submitted for native verification.
Its scope is two finite physical decreases with their complete costs and
the stated restricted-continuation floor. It is not the full H theorem
or the original exact equal-far-field theorem. The frozen R22 source
is preserved separately; its author status is not a premise.

The only mathematical predecessors used are accepted facts
be009316fe50f7a8 and 0344a2af43a272ae. The finite-family continuity
statement of accepted 9c6765dbbdd8695f is used only at its stated C1
scope. All new arguments, including the R19-type lattice calculation,
are internal to this manuscript. R19, R20, R21 and the advice cards are
not predecessors. Historical AUTHOR headings in native copies do not
change the native status of those three accepted facts.

## Fixed physical data and observation

Fix k>0 and d in S² first, and retain only p(x)=exp(ik d.x), with
coefficient one. A legal material is nonempty, bounded and path
connected, has complete connected compact embedded one-sided C∞
boundary, and has connected own exterior. For such a material E,
U_E is its actual complete sound-soft total field for this p.
Thus G_E=R³\closure(E), U_E=p+s_E solves (Δ+k²)U_E=0 on G_E,
U_E|∂E=0, and s_E is outgoing, meaning
(∂r-ik)s_E=o(r^-1) uniformly in direction as r→∞.
For outgoing v, its FF4 coefficient F_v is defined by
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2).

Choose the be009 orthonormal coordinates with e3=d. Put R0=32/k,
a=8/k and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
Choose the accepted complete inward continuation width ε_B and set
δ=min(ε_B/4,1/(2k)), b=a-δ,
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, Γ=∂C.
Write W for the actual continuation of U_B to all G_C, V=U_C,
g=W|Γ, q_C=∂ν_C V, and P for the full exterior Poisson operator
on C, with physical-area kernel P_y. Thus W=V+Pg.
The material normal points into the fluid. Put
K_y(x)=∂ν_C,x P_y(x) for x≠y on Γ.

Use exactly the master real Hilbert observation space

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 ||v||_X²=||v||_H²({50/k<|x|<52/k})²+||F_v||_H²(S²)².

The analogous Y_plus uses 46/k<|x|<54/k and the identical full FF4
term. We identify an outgoing field with this pair when writing a
norm or inner product. All physical paths below are supported inside
|x|<44/k. No deep or complex continuation is required by these norms.

Parameterize Γ by
Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J(θ)=b(R0+b cosθ). The actual analytic g depends only on θ.
Set f=(Re g,Im g,cosφ), H0=(Pf1,Pf2,Pf3), c0=(1,i,0)^T,
F0=H0^∞, G0=F0*F0 and E0=||F0 c0||_L²(S²)².
Superscript ∞ denotes ordinary far field, so FF4 is 4π times it.

For any real three-column source map H, write
F=H^∞, G=F*F, b_load=4πF(-d), and
ρ(H)=-Im(c0* b_load)/(k||F c0||²).
The full G, its cross terms and all three equations are retained.

The H² norm on a real open subset of R³ is the square root of the
sum of the L² norms squared of all weak partial derivatives through
order two. On S² use the sum of the L² norms squared of the function
and its covariant derivatives of orders one and two. All surface
integrals use physical area, and S² has ordinary area 4π. The complex
inner product of X is conjugate-linear in its first entry; its real
part defines the real Hilbert structure. Column norms are induced
operator norms from Euclidean C³. Finite-dimensional matrix norms
are induced Euclidean norms. C^j uses covariant derivatives on a
fixed surface or ordinary derivatives in the specified finite charts.
For compactly supported ambient maps, all C^j map bounds are on the
fixed ball |x|≤44/k, and their displacement is zero outside that ball.
O(s^a) means a bound C s^a for all sufficiently large even n, with
C independent of n and of τ in the stated compact interval. The
fixed k,d,housing and initial θ_* may enter C. After n and its finite
routes have been fixed, constants may additionally depend on that
design. No uniformity across these designs is asserted.

Here are the physical objects used in the proposition. Put x0=R0e1,
R=z1/k and K0={x:|x-x0|<R}, where z1 is the first positive zero of
j1(z)=(sin z-z cos z)/z². Choose N>0 so that the three real functions
φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j are L²(K0)-orthonormal, and
extend them by zero outside K0. Put q0=Nk j1'(z1)<0.
Let μ² be the lowest Dirichlet eigenvalue of the unit disk, and let
ψ1 be its positive L²-normalized eigenfunction. On the disk trace
energy space, D0 is the full square-root Dirichlet Laplacian and
Λ_half is the positive DtN of the zero-extended trace in a half-space.
Explicitly that space is the completion of smooth compactly supported
disk traces in the norm squared
Σ_j sqrt(λ_j)|〈f,ψ_j〉|²+∫R²|ξ||Fourier(E_zero f)(ξ)|²dξ,
where (λ_j,ψ_j) are all real orthonormal Dirichlet eigenpairs and E_zero f
denotes zero extension. The Fourier transform has unitary factor
(2π)^-1 in two dimensions.
Define A_in=〈(D0+Λ_half)^-1 1,ψ1〉 and
γ=-2μA_in²q0/k³>0, with real bilinear energy duality in this formula.

For each final nonzero row r_p, put ξ_p=r_p/|r_p| and choose disjoint
smooth dimensionless routes γ_p from kx0+z1ξ_p to ky_p, of length
ℓ_p>0, straight and normal at both walls. The proposition proves
that they can be chosen with positive mutual and unintended-wall
clearances. To remove ambiguity, γ is the positive cell constant;
γ_p is the indexed route. The rounded domain is the positive set
of m_(h²/100)(G_in,G_C,G_1,...,G_m), where
G_in=(|z-kx0|²-z1²)/(2z1), G_C is the material-positive torus defining
function, G_p=(dist(z,γ_p)²-r_p(h,τ)²)/(2r_p(h,τ)) in its fixed
tube neighborhood, and the smooth fixed extensions are those of
fact_id be009316fe50f7a8. Here the unindexed r_p is a row vector;
r_p(h,τ) is a scalar radius. The function m_ε is min convolved with
a fixed even nonnegative product probability density supported in
(-ε,ε) in each coordinate. The rounded material in physical
coordinates is subsequently mapped by T_u, the same six-control
ambient map as in that fact. More explicitly, with
Y_cav(ω)=sqrt(3/(4π))ω, a Frobenius-orthonormal basis (T_a) of
real symmetric 3-by-3 matrices, a nonnegative cutoff χ on an open
cavity patch missing all mouths, and a fixed radial cutoff χ_rad,
put f_u(ω)=χ(ω)Σ_(a=1)^6u_aY_cav(ω)^TT_aY_cav(ω) and
T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω. Extend by the identity outside
the patch collar. Thus u is a real six-component vector.

For the full outgoing weak problem truncate at |x|=45/k. On the
zero-material H¹ space V_(h,β) of the untuned rounded domain use
the moments ℓ_j(v)=∫K0 φ_jv and their common nullspace W_(h,β).
Pull back by T_u and use the bilinear form
B_u(v,w)=∫(A_u∇v·∇w-k²J_uv w)-〈Λ_(45/k)Tr v,Tr w〉,
where J_u=det DT_u and A_u=J_uDT_u^-1DT_u^-T; Λ_(45/k) is the full
outgoing DtN on that sphere. Let w_j∈φ_j+W_(h,β) solve
B_u(w_j,t)=0 for all t∈W_(h,β), and set Z_ij=B_u(w_i,w_j).
These definitions retain the full infinite complement. The real
six-root equation in the conclusion means equality of all six
independent entries of this symmetric Z's real part. The physical
lifts are w_j∘T_u^-1. Their far-field columns are F_h, their full
Gram is G_h=F_h*F_h, and their original-plane load is
b_h=4πF_h(-d). The complementary field v_h is the solution on
W_(h,β) driven by 〈∂rp-Λ_(45/k)p,Tr t〉. The total physical field
is w^phys α_h+v_h^phys with Zα_h=b_h; it is not a field obtained by
discarding the complementary source. All these objects are at the
same (h,β,u) when used together.

## Proposition: the complete finite construction

Choose, before the grid and geometry are frozen, a point θ_* such that

 Im(conjugate(g(θ_*))g'(θ_*))≠0,
 g(θ_*+π)≠0.                                             (S1)

The proof establishes that such a point exists; the second condition
is not inferred from the first. Put y_*=Y(θ_*,0).
For a sufficiently large even integer n≥8, let s=2π/n and use the
unchanged positive product periodic rule with nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1, and raw rows v_ij=s²J(θ_i)f(θ_i,φ_j).
Make a real perturbation of total size at most s^8, writing r_ij
for the perturbed rows, so all directions are distinct and all
first and third coordinates are nonzero.
Let p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1),
p+=(0,0) and p-=(-1,0).

Replace the one existing p0 row, as in 0344, by its nonzero horizontal
feedback row (Re ζ,Im ζ,0) at y_*. Set e_src=s³/k.
The initial ζ solves the complete passive feedback equation.
It is chosen only once. There are exactly m=n² physical channels;
the original far p0 endpoint has no channel thereafter.

There is a smooth real path, defined on a neighborhood of [0,1],
which changes only three existing whole-row strengths:

 σ_w(τ)=1+τ,
 σ_+(τ)=1+x_+(τ),  σ_-(τ)=1+x_-(τ),
 |x_+(τ)|+|x_-(τ)|≤C s²,  x_+(0)=x_-(0)=0.              (S2)

All other strengths, including that of ζ, equal one. Every multiplier
is positive. Endpoints and all row directions stay fixed.
For these full columns H_τ let ρ_τ=ρ(H_τ). The two balancing variables
solve the exact two-real equation

 q_C(y_*)/ρ_τ+
 Σ_(p≠feedback) σ_p(τ)(r_p1+i r_p2)K_y_p(y_*)
             =-ζ/(2π e_src³).                           (S3)

No complex row is reselected and no free feedback equation is invoked
after the initial design. The scalar multipliers in (S2) are the
actual extra source controls used to maintain (S3).

Let c_τ=ρ_τ c0. The full real symmetric interpolation matrix A_τ
specified in P satisfies

 (A_τ-ikG_τ)c_τ=b_load,τ,
 G_τ≥λ_min(G0)I/2, 3/4<ρ_τ<5/4.                         (S4)

All six entries of A_τ are implemented by the same six cavity controls.
They are not unused controls after another retuning.

Define y_bar=Y(θ_*+π,π), f_bar=f(θ_*+π,π),
D=J(θ_*+π)P_y_bar f_bar^T, and

 r_D=[-Im(c0* b_D)-2k Re〈F0c0,F_Dc0〉]/(kE0),
 L=Dc0+r_D Pg, b_D=4πD^∞(-d), F_D=D^∞.                  (S5)

Here r_D is real. The candidate proves L≠0 in X and, uniformly in
τ∈[0,1],

 R_src(τ):=Pg-ρ_τ H_τc0=(1-τ)s²L+O_Y_plus(s³).          (S6)

This is the COMPLETE original finite-source residual, including raw
quadrature, real-row perturbation, removed row, fixed feedback row,
passive rescaling and the third column. The raw periodic quadrature
error is O(s^4), proved for the actual source kernel without an
assumed analytic strip.

The complete source conormal
q_src,τ=q_C+ρ_τΣ_p σ_p(r_p1+i r_p2)K_y_p
has exposed transverse zeros of opposite index throughout the path.
On its positive-index moving chart Ψ_τ, constants independent of n
give, after reducing a fixed κ>0,

 r_s=κs³,   c s²≤λ_τ≤C s²,
 ||D(q_src,τ∘Ψ_τ)-λ_τI||≤λ_τ/32 on |z|≤2r_s.           (S7)

These charts stay in a preassigned source-free pair of surface
neighborhoods of size O(e_src), with room for the whole center path.
They are not claimed to remain in the initial tiny chart.

There is one finite set of actual routes, with all its original
rounding included, and one strictly positive h_* such that the
literal radius family

 r_p(h_*,τ)=ℓ_p h_*[1+h_*β_p(τ)],
β_p(τ)=β_p(0)+μ^-1 log σ_p(τ),
β_p(0)=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]),             (S8)

together with the SAME six real roots
Re Z(h_*,β(τ),u_h(τ))=t_*² A_τ,
t_*=h_*³exp(-μ/h_*),
gives a smooth path D_τ of actual legal materials. In (S8) radii are
dimensionless; physical radii are divided by k.
The rounding is the full be009 smoothed-min construction at width
h_*²/100. Mouth rims move; the proof accounts for this motion.
No fixed-mouth C1 transmission theorem is imported.

At this SAME h_*, the actual residual R_τ=U_B-U_Dτ satisfies

 sup_(0≤τ≤1)||R_τ-(1-τ)s²L||_X≤s²||L||_X/32,             (S9)
 ||R_(3/4)||_X≤(9/31)||R_0||_X<||R_0||_X/2,
 ||R_(15/16)||_X≤(3/7)||R_(3/4)||_X<||R_(3/4)||_X/2.    (S10)

Both comparisons are against the actual residual before that update,
with no preprocessing that increases it. Along the entire path the
norm is at most (33/31)||R_0||_X. The original physical initial body
is D_0. The design, channel count and h_* do not change.

The complete physical fields, including the complementary field,
original load and actual third coefficient, converge uniformly to
the above source path before h_* is selected. The actual exposed
charts, their inverses, positive annuli and winding margins are paid
uniformly. Channel radii are ≥c_m h_*/k, complete reach is
≥c_m h_*²/k, and the outer gap is ≥δ. For every fixed integer j,
P gives finite bounds for the complete ambient maps and inverses,
their cumulative C^j costs, finite regraphs, full weak inverse,
source maps, and exposed-chart inverse derivatives. These bounds
can be large; no sum over infinitely many updates is asserted.

## Exact obstruction and uncompleted part of H

Let S_n be the real span in X of all
P_y_p and iP_y_p, using EVERY endpoint of the final existing list.
It contains the output of any three-mode solve with those endpoints,
irrespective of the chosen positive strengths and six real A entries.
The candidate constructs the norm-one real functional

 ℓ_n(v)=Re〈r_perp,v〉_X/d_n,
 r_perp=Pg-Π_Sn Pg,  d_n=||r_perp||_X>0.                 (S11)

An explicit finite Gram formula for d_n is given in P.
The independent compact box is as follows. Let σ_w range over
[1/2,5/2], σ_± over [1/2,3/2], and every other final existing
strength, including the feedback strength for this box only, over
[1-ε_b,1+ε_b]. Choose 0<ε_b<1/2 sufficiently small that the complete
Gram stays ≥g_K I for some g_K>0 throughout the box. The three
exceptional rows have size O(s²), so the proof establishes this
choice. Let K_β be its logarithmic image under (S8), and let
K_A={A=A^T real: ||A||≤A_max}, where A_max exceeds the maximum
of ||A_τ|| by one. These boxes are fixed before h is selected.
For each (β,A) in this box, use the same-root domain
D_(h,β,A) and the complete limiting coefficient
c(β,A)=(A-ikG(β))^-1b_load(β). The full physical model error
ε_phys(h)=sup_(K_β×K_A)||U_D(h,β,A)-[V+H(β)c(β,A)]||_X
tends uniformly to zero. We may additionally choose the initial h_* so that
ε_phys(h_*)≤d_n/4. Every state in that entire box then obeys

 ℓ_n(U_B-U_D)≥3d_n/4.                                   (S12)

Consequently a half-step within that box is impossible from a state
with residual norm <3d_n/2. This is a quantitative threshold for that
restricted finite-endpoint family, not a claim that the initial or
first updated residual lies below it. Equations (S9)–(S10) prove the
opposite of an asserted first-step obstruction.

Two finite successful updates do not provide a noncircular full H
input class closed under the required later ordinary inner/outer
motions, with every new target eligible for a further affordable
update. The class cannot be defined as the path's successful
outputs, and the finite-endpoint floor cannot be hidden by such a
definition. The still missing arrow is an actual next-target/control
criterion on an independently specified class allowing the needed
whole-wall motion, proved at this new state with its full costs.

The conclusion is the two finite physical decreases, their complete
path costs and actual chart control, and the restricted-continuation
floor. It makes no assertion that full H reentry is achieved or
impossible. A reusable full-wall target/price class, summable infinite
updates and a distinct legal exact equal-FF4 pair remain outside its
scope.

## proof
# Complete proof of the scoped two-decrease physical proposition

All new arguments in this file form one self-contained proof. Its
only accepted inputs are fact_id be009316fe50f7a8 and fact_id
0344a2af43a272ae, and, for the final C¹-neighborhood observation only,
fact_id 9c6765dbbdd8695f. No unverified author result or advice is a
predecessor. No external theorem is imported independently of those
accepted proofs. This is not a proof of the original exact-pair target.

## 1. Fixed kernel bounds and a justified initial choice

The complete native be009 proof §§1–2 gives the actual W,V,g,P of S,
analyticity and axisymmetry of g, independence of Re g and Im g,
real positive G0, and

 Im(c0* b0)+k E0=0.                                      (1.1)

It also gives the full fixed-domain exterior inverse for C.
The native 0344 proof §5 gives, in physical surface distance r,

 Re K_y(x)=1/(2πr³)+O(r^-2),
 |D_x^a D_y^b K_y(x)|≤C_ab r^(-3-a-b),                   (1.2)

off the diagonal for every fixed needed order, and the smooth joint
imaginary kernel

 Im K_y(x)=k∫_S² conjugate(P_x^∞)P_y^∞.                  (1.3)

The real order-zero symbol remainder is included in (1.2).
In local source coordinates its differentiated remainders have their
corresponding orders. These are the complete torus kernels, not a
flat or real-only replacement.

Here is the extension of the fixed source estimates to the master
observer. For real x in the closure of A_plus and y in Γ,
|x-y|≥6/k+δ. The exact formula in be009 §1 is

 P_y(x)=∂ν_y Φ_k(x-y)-Λ_C[Φ_k(x-·)|Γ](y),
 Φ_k(z)=exp(ik|z|)/(4π|z|).                              (1.4)

For every fixed number of x and y derivatives, the first kernel and
the boundary function on the right have bounded corresponding
derivatives on this separated compact product. The fixed complete
DtN maps H^(r+1)(Γ) to H^r(Γ); its bounds at every fixed r follow
from the complete local boundary parametrix corrected by the fixed
outgoing inverse, as used in the accepted proofs. Take r above the
number of required y derivatives plus two. Sobolev embedding on the
two-dimensional Γ bounds those derivatives uniformly in x. The same
reasoning applied after up to two x derivatives gives the H²(A_plus)
bound. Taking one more derivative proves continuity in that norm.
For the full far field, taking the ordinary far field in (1.4) gives

 4πP_y^∞(ω)=∂ν_y exp(-ikω.y)
             -Λ_C[exp(-ikω.(·))|Γ](y).                   (1.5)

All angular derivatives through order two and all fixed source
derivatives of this expression are bounded. Thus, for every fixed j,

 K_j^+=sup_y ||D_y^j(P_y,4πP_y^∞)||_Y_plus<∞.             (1.6)

No observer norm is identified with the old collar norm. Equations
(1.4)–(1.6) establish the required new bounds directly. The old
collar norm may also be included in a product norm when invoking the
accepted source construction; the argument and all finite constants
remain valid on that product.

If Im(conjugate(g)g') were identically zero, on a nonzero interval
g would have constant phase. One fixed real analytic function
Im(exp(-iχ)g) would vanish on that interval and hence on the circle,
contradicting the accepted real independence. Therefore the open
set O={θ:Im(conjugate(g)g')≠0} is nonempty. The analytic function g
is not identically zero, so its zero set has no accumulation on the
circle: a nonzero analytic Taylor series at an accumulation point
would have an isolated first nonzero order, a contradiction.
In particular {θ:g(θ+π)=0} has empty interior. Choose θ_* in its
complement inside O. This proves both conditions (S1) before n is
selected. Set g_*=g(θ_*), ω_*=Im(g'(θ_*)/g_*)≠0.

This is an admissible new initial design selection. It neither claims
that the old R19 maximizing point satisfied the antipodal condition
nor replaces a previously H-qualified design.

## 2. Complete periodic quadrature and the fixed initial feedback

For each column use the Y_plus-valued periodic function
T_j(θ,φ)=J(θ)f_j(θ,φ)(P_Y(θ,φ),4πP_Y(θ,φ)^∞).
Equation (1.6), with four and then five source derivatives, makes
T_j a C4 periodic Banach-valued function with bounded derivatives.
For its Fourier coefficients, integrate twice by parts using
(1-∂θ²-∂φ²)²:

 ||hat T_j(l)||≤M4(1+|l|²)^-2,   l∈Z².                  (2.1)

The sequence on the right is summable in two dimensions. Hence the
Fourier series converges absolutely in the observation Banach space.
Its sum equals T_j: convolution with the product Fejér kernels
converges uniformly to a continuous periodic Banach-valued function
by uniform continuity, and both functions have the same coefficients.
The finite periodic rule therefore may be applied term by term.
Every nonconstant frequency surviving the rule has l=nq, q≠0.
Arbitrary grid shifts contribute only factors of modulus one, so

 ||H_raw-H0||_(C³→Y_plus)
 ≤C M4 Σ_(q≠0)(1+n²|q|²)^-2 ≤C_Q s^4.                  (2.2)

This is cancellation in the actual periodic rule, not a sum of
absolute local second remainders and not a new set of weights.
The positive weights satisfy Σw_p=4π²bR0, and max|v_p|≤Cs².

For completeness an explicit admissible perturbation is available.
Enumerate all m=n² rows. Let a=s^8/(sqrt(3)m),
N=3m+10, t_l=l/(N+1), 1≤l≤N, and try
v_p+a(t_l,t_l²,t_l³). The first and third coordinates exclude at
most four choices. Nonparallelism to each previously chosen nonzero
row excludes at most three, because at least one cross-product
component is a nonzero polynomial of degree at most three.
It cannot vanish identically since its three vector coefficients
would make e1,e2,e3 all parallel to that row. Fewer than N choices
are excluded. Select the first allowed one. Then

 Σ_p |r_p-v_p|≤s^8.                                     (2.3)

Every direction is distinct, all first and third coordinates are
nonzero, and no direction is a cavity pole. The full observation
cost is ≤K_0^+s^8.

Delete p0 as reference coefficient data only. Its limiting endpoint
is y_bar, a fixed distance from y_*. This costs O(s²) in the full
three-column norm and in every fixed conormal derivative near y_*.
Write H^- for the remaining columns and
S^-(x)=Σ_(p≠p0)(r_p1+i r_p2)K_y_p(x).
The positivity/optical computation in accepted 0344 §2, using
(1.1), supplies a fixed neighborhood of H0 on which

 G≥λ0 I/2, E≥E0/2, 3/4<ρ<5/4,
 |ρ-1|≤C||H-H0||, ||D^jρ||≤C_j                         (2.4)

for each fixed j, where λ0=λ_min G0. The norm can be the product
observer just described. The load uses point evaluation of the
smooth full far field at -d, controlled by (1.5); no estimate of
arbitrary L² point values is used.

We reconstruct the source background estimates needed for feedback.
Use local coordinates u=(θ-θ_*,φ), and put
A_*=R0+b cosθ_*, R(u)=(b²u1²+A_*²u2²)^(1/2).
At observer y_* the complete kernel has expansions

 Re K_Y(u)(y_*)=(2π)^-1 R(u)^-3+O(|u|^-2),
 ∂θ Re K_Y(u)(y_*)=3b²u1/(2πR(u)^5)+O(|u|^-3),
 ∂φ Re K_Y(u)(y_*)=3A_*²u2/(2πR(u)^5)+O(|u|^-3).         (2.5)

These follow by differentiating
dist_Γ(y_*,Y(u))²=R(u)²+O(|u|³), with observer derivatives
∂θ r²=-2b²u1+O(|u|²), ∂φ r²=-2A_*²u2+O(|u|²), and
using (1.2). All observer derivatives hold every source point fixed.

Let Λ=(Z+1/2)² and use an even smooth cutoff supported in a fixed
small coordinate square. In each shell r≤|u|<2r, r≥cs, the number
of grid points is at most C(r/s)². Consequently

 s²Σ |u|^-p ≤ C, C log(2/s), C s^(2-p)
 according as p<2, p=2, p>2.                             (2.6)

The positive convergent lattice constants are

 a_lat=J_*/(2π) Σ_(l∈Λ)R(l)^-3,
 b_lat=3J_*b²/(2π) Σ_(l∈Λ)l1²R(l)^-5,
 χ_lat=b_lat/a_lat∈(0,3).                               (2.7)

Write the unperturbed sum as g_*A_s+E_s, with A_s real:
A_s=Σ_(p≠p0)w_p Re K_y_p and
E_s=Σw_p(g_p-g_*)Re K_y_p+iΣw_p g_p Im K_y_p.
Oddness of the leading terms in u1 or u2, with the even cutoff,
and (2.5)–(2.6) give at y_*

 A_s=a_lat/s+O(log(2/s)),   dA_s=O(s^-1),
 E_s=O(1),
 ∂θ E_s=(b_lat/s)g'(θ_*)+O(log(2/s)),
 ∂φ E_s=O(log(2/s)).                                    (2.8)

In detail, for the value of E_s the linear g' u1 leading kernel
sum cancels; the remaining summands are bounded by Cs²|u|^-1.
For its θ derivative the uncancelled term is
3s²J_*b²g' u1²/(2πR(u)^5); its infinite sum gives b_lat g'/s.
Every error is bounded by Cs²|u|^-2. The φ derivative leading
term has u1u2 and cancels. For dA_s the constant-J degree-minus-four
term is odd; all errors sum to O(s^-1). The tails outside the
cutoff are bounded, and (1.3) pays all imaginary-kernel sums.
Perturbation (2.3) costs O(s^(5-j)) in derivative order j≤3
on a small cell disk; its distance to every original node is ≥cs/k.
Thus it does not change any displayed leading term.

For β^-=q_C+ρ(H^-)S^- these estimates imply

 |β^-(y_*)|~s^-1, |dβ^-(y_*)|≤C/s,
 Im(dβ^-/β^-)(y_*)=χ_lat ω_* dθ+O(s log(2/s)).            (2.9)

For the ratio, write β^-=ρ g_*A_s+Q with Q=O(1).
Then dβ^-/β^-=[dA_s/A_s+dQ/(ρg_*A_s)]/
[1+Q/(ρg_*A_s)]. The first numerator term is real and bounded;
its imaginary contribution after division is O(s). Equation (2.8)
gives the second term and (2.9). There is no differentiation of
a moving-grid asymptotic.

On the whole small cell disk (2.6) also gives
||β^-||_Cj+||S^-||_Cj≤C_j s^(-1-j), j≤3.                 (2.10)

Now set e=e_src=s³/k and H(ζ)=H^-+P_y_*(Re ζ,Im ζ,0).
Use the exact accepted feedback map, here restated:

 ζ=-2πe³[q_C(y_*)/ρ(H(ζ))+S^-(y_*)].                    (2.11)

Its value at zero has magnitude comparable to e³/s. Its Lipschitz
constant is at most C e³, by (2.4). On a disk of radius C'e³/s,
choose C' large enough for the center value and then s small enough
that the Lipschitz constant is ≤1/4. The map sends that disk strictly
into itself. Its unique fixed point satisfies |ζ|~e³/s~s^8:
the upper bound is the disk radius, and the lower bound follows
by subtracting the at-zero value and using the 1/4 contraction.
The difference of ρ from ρ(H^-) is O(s^8).

The final feedback row is horizontal and nonzero; every other row
has nonzero third component. Directions remain distinct and avoid
the poles. All endpoints are distinct. The scalar source constant

 C_s=-ζ/(2πe³)=q_C(y_*)/ρ(H(ζ))+S^-(y_*)                 (2.12)

has magnitude comparable to s^-1. This completes the initial finite
source selection. It is not yet a physical body.

## 3. Two genuine positive-strength balancing controls

Hold ζ and all directions and endpoints fixed. For the two near
nodes p± define α_±=r_p±,1+i r_p±,2 and
B_±=α_± K_y_p±(y_*). For the surviving far neighbor w define
α_w similarly. The real linear map

 B_s:R²→C,  B_s(x)=x_+B_++x_-B_-                       (3.1)

is invertible with ||B_s^-1||≤C, uniformly for small s.
Here is the determinant, including the singular curvature error.
Let R_half=(b²/4+A_*²/4)^(1/2) and
c_half=J_*/(2πR_half³)>0. The two real kernels are
(2πR_half³)^-1s^-3(1+O(s)); their imaginary parts are O(1).
Dividing their columns by the fixed g_* gives

 Re(B_±/g_*)=c_half/s+O(1),
 Im(B_±/g_*)=±c_half ω_*/2+O(s).                        (3.2)

To check the second estimate, the O(s^-2) kernel remainder is real:
its product with the leading g_* contributes only to the real
row after division. Its product with ±(s/2)g' contributes O(s).
The smooth imaginary kernel contributes O(s²); (2.3) contributes
O(s^5). The real Jacobian determinant is therefore

 det[Re(B_+/g_*),Re(B_-/g_*);
     Im(B_+/g_*),Im(B_-/g_*)]
       =-c_half² ω_*/s+O(1).                            (3.3)

It has absolute value ≥c/s, while the matrix norm is ≤C/s.
The explicit inverse of a 2-by-2 matrix proves (3.1).

For parameters τ,x define H(τ,x) by adding τ times the whole row
w and x_± times the whole rows p± to the complete initial H(ζ).
All three entries of every changed row are multiplied together.
The observation norm of each added row is O(s²), so on |τ|≤2,
|x|≤1 the columns stay O(s²) from H0 and (2.4) holds.
Equation (S3) is equivalent to

 x=-B_s^-1{τ α_wK_y_w(y_*)+
          q_C(y_*)[ρ(H(τ,x))^-1-ρ(H(0,0))^-1]}.          (3.4)

The far endpoint is uniformly separated, so the first term is O(s²).
The second is O(s²)(|τ|+|x|). Differentiating it with respect to x
costs at most Cs², since each changed full column has norm O(s²).
Thus (3.4) maps a ball |x|≤C_x s² into itself and has Lipschitz
constant ≤1/4 after one fixed increase of C_x and a reduction of s.
This works uniformly for τ in, for example, [-1/16,17/16].
It proves a unique x(τ), with x(0)=0 and |x(τ)|≤C_xs².
The finite-dimensional derivative in x is identity plus an operator
of norm ≤1/4. Differentiating (3.4) repeatedly proves smoothness
and finite bounds for every fixed τ derivative; in particular
|x'(τ)|≤Cs². Positivity 1+x_±≥1/2 follows for small s.

This is an actual real control calculation. It does not grant a
new complex feedback coefficient, move an endpoint or retune the
feedback direction. Equation (S3) holds identically, with all
load and radiation changes inside ρ.

For c=ρc0=x_c+iy_c, b=u_b+iv_b, set
X_c=[x_c,y_c], Y_c=[u_b-kGy_c,v_b+kGx_c],
Q_c=X_c(X_c^TX_c)^(-1/2), R_c=Y_c(X_c^TX_c)^(-1/2), and

 A=R_cQ_c^T+Q_cR_c^T-Q_c(Q_c^TR_c)Q_c^T.                (3.5)

The exact definition of ρ gives Im(c*b)+kc*Gc=0, so
X_c^TY_c is symmetric. Direct multiplication gives AX_c=Y_c
and hence (A-ikG)c=b. This is the accepted real symmetric
interpolation formula, now applied to the newly constructed path.
It retains the third equation and all cross terms even though c3=0.
Also ||A||≤3||Y_c||/ρ is uniformly finite. Smoothness and all fixed
derivative bounds follow from ρ≥3/4 and the polynomial formula.

## 4. The complete leading residual and its nonvanishing

Let D_s=s^-2 P_y_p0 r_p0^T. Smoothness of f,J,P away from the observer
and (2.3) imply D_s=D+O(s) in the full column Y_plus norm, where D
is defined in S. The far neighbor is only distance O(s/k) from p0
in source coordinates. Thus

 P_y_w r_w^T=P_y_p0 r_p0^T+O_Y_plus(s³).                 (4.1)

The near balances add O(s²) times rows of norm O(s²), hence O(s^4).
The fixed feedback contributes O(s^8). Using (2.2) and (2.3),

 H_τ=H0-(1-τ)s²D+O_Y_plus(s³),                          (4.2)

uniformly on [0,1]. The same estimate holds in the product with
the old collar norm and in the smooth full far-field norms used
for b and G. No estimate singles out only the first two columns.

Write N(H)=-Im(c0*b(H)), E(H)=||F(H)c0||².
At H0, N=kE0 and ρ=1. Differentiation gives precisely r_D in (S5).
Since E is bounded away from zero, the quotient has bounded second
derivative on the fixed column neighborhood. Taylor's formula in
(4.2) therefore gives

 ρ_τ=1-(1-τ)s²r_D+O(s³),
 Pg-ρ_τH_τc0=(1-τ)s²(Dc0+r_DPg)+O_Y_plus(s³).            (4.3)

The leading field cannot vanish. Indeed Dc0 is
J(θ_*+π)g(θ_*+π)P_y_bar with a nonzero coefficient.
Suppose L=0 in X. It vanishes on the open exterior annulus,
and analyticity of homogeneous Helmholtz solutions propagates
that equality throughout the connected G_C. On every open
source-free part of Γ, P_y_bar has zero trace whereas Pg has
trace g. Hence r_D g=0 on Γ\{y_bar}. If r_D≠0 this contradicts
nonzero analytic g. If r_D=0 it would give P_y_bar=0 in G_C,
which is impossible: its conormal on nearby source-free wall
points is K_y_bar, with the nonzero r^-3 leading term (1.2).
This proof uses neither a cancellation-blind lower bound nor
continuity of singular fields through the source point.
Put L_X=||L||_X>0.

Let C_R be a fixed bound for the remainder in (4.3). Choose the
initial n sufficiently large that C_R s≤L_X/64, as well as all
earlier source conditions. Then, before any physical transfer,

 sup_τ ||R_src(τ)-(1-τ)s²L||_X≤s²L_X/64.                (4.4)

The value of L_X depends only on the fixed initial housing, target,
and selected θ_*. It does not depend on n or h.

## 5. Uniform source zeros without a free feedback update

Write S_τ(x) for the sum excluding the unchanged feedback row and
β_τ=q_C+ρ_τS_τ. Equation (S3) states exactly

 B_τ:=β_τ(y_*)=ρ_τ C_s=-ρ_τζ/(2πe³).                    (5.1)

Therefore |B_τ|~s^-1 and the normalized singular coefficient
ρ_τζ/B_τ=-2πe³ is real and independent of τ.
The far-row change in dS at y_* is O(s²).
The near changes in dS are O(s²)s^-2=O(1).
The change in ρ is O(s²). Equations (2.8)–(2.10) now give

 Im(dβ_τ/B_τ)(y_*)=χ_latω_*dθ+O(s log(2/s)),
 ||β_τ||_Cj≤C_j s^(-1-j), 0≤j≤3.                        (5.2)

For example, the O(1) near change in dS divided by |B_τ|~s^-1
is O(s); the bounded real scalar change of ρ cannot introduce
an uncontrolled phase. The value at the center is already fixed
by (5.1), so there is no unbalanced imaginary constant divided by e.

Let a_τ=|Im(dβ_τ/B_τ)(y_*)| in the physical surface metric.
It lies between fixed positive constants. Choose an oriented
orthonormal frame at y_* whose first vector is the direction of
this covector, and let X_e,τ(z) be its surface exponential chart
at scale e. This frame is smooth in τ. On fixed disks about
z_±=(0,±1), use

 F_τ(z)=(Re(q_src,τ/B_τ), e^-1Im(q_src,τ/B_τ))∘X_e,τ.

Taylor's formula for β_τ, (5.1), and the COMPLETE kernel (1.2)–(1.3)
give

 ||F_τ-(1-|z|^-3,a_τz1)||_C1≤C s.                       (5.3)

For clarity the potentially largest imaginary Taylor error is
e||β_τ||_C2/|B_τ|≤Ce s^-2=O(s); the real curvature error is O(e).
It is not divided by e because its coefficient is real by (5.1).
The smooth imaginary radiation term contributes O(e²).
These estimates include all angular and source derivatives needed
for C1 on these fixed z disks.

The model Jacobians at z_± have rows 3z_±^T and (a_τ,0).
Their smallest singular values are uniformly bounded below.
Choose fixed small doubled disks on which the variation of these
model Jacobians, after multiplication by their inverses, is <1/16.
Choose s so the C1 error in (5.3) has inverse-weighted norm below
min(1/16,r0/16). On each disk the Newton map with the center model
Jacobian is a strict contraction and maps the disk into itself.
There is one zero z_τ,± in each, smooth in τ, with the model's
opposite Jacobian signs. This is the parameter-uniform version
of the explicit contraction used in accepted 0344 §5.

At the positive-index zero let
L_τ=D_z(q_src,τ∘X_e,τ)(z_τ,-), λ_τ=σ_min(L_τ).
Undoing the output scalings in (5.3) shows
λ_τ~|B_τ|e~s² and ||L_τ||~|B_τ|~s^-1.
For sufficiently small fixed s these two singular values are distinct,
so λ_τ is smooth: it is the positive square root of the smaller
simple eigenvalue of the smooth positive two-by-two matrix L_τ^TL_τ.
Second z derivatives of q_src,τ are bounded by C/s on the
fixed zero disks: the feedback term contributes C|B_τ|;
the background contributes C e²s^-3, which is smaller.
Set Ψ_τ(t)=X_e,τ(z_τ,-+λ_τL_τ^-1t).
The matrix λ_τL_τ^-1 has norm one, so its composed derivative
varies by at most (C/s)|t|. Taking r_s=κs³ with κ small gives
(S7) uniformly.

This calculation also gives physical chart singular values between
cs^6/k and Cs³/k. The image of its radius-r_s disk has diameter
≤Cs^6/k and contains a geodesic disk of radius cs^9/k.
The chart centers can move over the larger fixed e-sized zero
disks; these entire disks have distance ≥c e from y_* and ≥cs/k
from all other endpoints. They are declared before h.

Integration of (S7) gives
|q_src,τ(Ψ_τ(t))-λ_τ(t1+it2)|≤λ_τ|t|/32.
On r_s/2≤|t|≤r_s this yields a positive lower bound and positive
angular phase derivative. The quantitative physical transfer and
the complete actual-chart version are in §7.

## 6. One physical radius corridor and uniform same-root transfer

All rows and endpoints have now been chosen once. Fix the finite
disjoint routes of accepted be009 §3/0344 §6, straight and normal
near both ends, with inner directions ξ_p=r_p/|r_p| and route lengths
ℓ_p in dimensionless coordinates. All positive strength changes
leave ξ_p and the outer endpoints unchanged, so these SAME routes
serve the whole path. Fix the protected six-control patch once.
Let γ>0 be the complete entrance/exit cell constant from the accepted
proof and set β_p(0)=μ^-1 log(|r_p|/
[γ sqrt(3/(4π))ℓ_p³]).
Then (S8) has limiting row σ_p r_p. Its positivity follows from
h max|β_p|≤1/2. At the feedback row σ=1 and its original β is fixed.

It is useful to work on an independent box somewhat larger than the
path. Allow σ_w in [1/2,5/2], σ_± in [1/2,3/2], and the other
existing strengths in [1-ε_b,1+ε_b], with 0<ε_b<1/2 chosen so that
their total additional column norm is below one eighth of the
fixed neighborhood in (2.4). The three exceptional rows have total
column norm O(s²), so for the already small s the whole box retains
G≥g_K I for some g_K>0. Shrink ε_b if necessary. The feedback can
also be included in this latter interval for the box, although its
strength along our path is exactly one. All directions stay fixed.
Let K_β be the compact logarithmic image of these intervals.
Let K_A={A real symmetric:||A||≤A_max}, where A_max exceeds by one
the explicit uniform bound from (3.5). These boxes are chosen before
h. They are not defined by successful residual reduction.

The actual rounded domain is precisely the be009 formula

 Dhat_(h,β)={F_(h,β)>0},
 F_(h,β)=m_(h²/100)(G_in,G_C,G_1(β),...,G_m(β)),          (6.1)

in dimensionless coordinates, with
G_p=(dist(z,γ_p)²-r_p(h,β)²)/(2r_p(h,β))
in the fixed tube neighborhood, and the accepted fixed extensions.
Here m_ε is the specified smooth convolution of min. The actual
material is T_u(k^-1 Dhat_(h,β)), with the original six-control
ambient map T_u. Formula (6.1) includes the changing mouths and
all rounded junctions. There is no use of an interior-core or a
fixed-lip transmission formula.

We give the uniformity argument instead of differentiating a C0
limit. In the accepted complementary-inverse proof, all geometric
limits are the same cavity K0 plus exterior G_C as h tends to zero.
For any sequence h_l→0, β_l∈K_β, take a convergent subsequence of β_l.
All radii divided by h_l lie in fixed positive bounded intervals,
all limiting arcs and control supports are fixed, and the relative
rounding width tends to zero. The weak-limit and compact-energy
contradiction in be009 §4 therefore applies to this sequence.
It gives one uniform complementary inverse bound M_W and one
complex u ball for all β∈K_β. In particular,

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|), ||Z(h,β,0)||≤Ch³,
 D_u Re Z(h,β,0)→L                                    (6.2)

uniformly in β, where L is the SAME invertible six-quadratic
Gram from be009 (4.4). Second u derivatives are uniformly bounded.
For a bounded A∈K_A the root contraction thus has the same ball
|u|≤C_Ah³ and contraction constant ≤1/2, uniformly in (β,A).
It gives the unique root in that ball

 Re Z(h,β,u_h(β,A))=t_h² A,  t_h=h³exp(-μ/h).             (6.3)

At a fixed positive h the boundary (6.1) is a smooth finite
parameter family. Local ambient pullbacks put its complete weak
problems on fixed spaces. The nonzero wall gradient and implicit
function theorem give these pullbacks directly; §8 supplies their
costs and a choice preserving K0 as a set. Differentiating the
bounded-inverse weak equations gives smooth dependence on parameters.
Their scalar moment constraints are pulled back as well. On the
fixed set K0 their transformed densities are smooth functions of
parameters with all finite spatial derivatives; zero extension
outside the same K0 introduces no moving characteristic function.
The physical moments have the fixed right inverse given by the
three φ_j. Their pulled-back finite Gram is invertible locally,
so no moment derivative is discarded.
The unique root (6.3) therefore is smooth at fixed h.
This statement uses ordinary fixed-h smoothness, not normalized
C1 convergence in β. Local roots agree on overlaps by their
uniqueness in the same ball, so the path never switches roots.

The accepted receiver and transmission proof §§6–7 is uniform on
compact β boxes. More explicitly, its positive deficit in the
weight μ/h-C_* can be chosen using max_Kβ |β|, its fixed route
curvatures and the same straight end lengths. The shared receiver
coercivity contradiction has the same limiting complete exterior
problem. Both cell blowups have bounded positive radius ratios,
and the uniqueness argument identifies every subsequential limit
even for varying β. This is the explicit compact-β C0 assertion
in be009 §7. The holomorphic u estimate is uniform on |u|≤ch²;
its use at (6.3) still costs only C h t_h in trace L1.
Thus at the SAME roots, uniformly on K_β×K_A,

 μ_h,j=t_h^-1 Tr_Γ(w_h,j^phys)dS,
 max_j||μ_h,j||_TV≤M_TV,
 e_mass(h):=sup_(β,A)max_jΣ_p
   |μ_h,j(aperture p)-σ_p r_pj|→0,
 d_ap(h)≤C_m h/k.                                       (6.4)

The full complementary trace has norm ≤C_bg h³.
All constants here are for the now frozen finite design and box.
No rate uniform in n is asserted.

The linked actual identities are exactly

 Z=Re Z-ikG_h, G_h=F_h*F_h,
 b_h=4πF_h(-d), Zα_h=b_h,
 U_D=w_h^phys α_h+v_h^phys.                              (6.5)

The full lift volume forcings cancel the complementary forcing,
as in accepted be009 §5. Let H(β) denote the limiting source
columns, G(β)=H(β)^∞*H(β)^∞ and b(β)=4πH(β)^∞(-d).
The limiting coefficient on the box is
c(β,A)=(A-ikG(β))^-1 b(β); it need not have third coordinate zero.
On the constructed path it equals ρ_τc0 by (3.5).
Put C_c=sup_K |c|<∞, H_K=sup_K||H|| and

 e_H^+(h)=sqrt(3)[K_0^+e_mass(h)+K_1^+d_ap(h)M_TV],
 Δ_b(h)=sup_K||t_h^-1b_h-b||,
 Δ_G(h)=sup_K||t_h^-2G_h-G||,
 e_c(h)=2(Δ_b+kΔ_G C_c)/(kg_K).                          (6.6)

The first estimate controls the full normalized lift columns by
the exact exterior Poisson formula and (1.6). The full far-field
convergence, including its C0 norm, controls Δ_b and Δ_G, with
Δ_G≤(2sup||F||+δ_F)δ_F. Hence all three moduli tend to zero.
For Δ_G≤g_K/2, taking imaginary energy in the exact normalized
matrix equation gives ||t_hα_h-c||≤e_c(h).
In particular the actual third coefficient is retained.

Define the COMPLETE model-error bound

 E_plus(h)=C_bg K_0^+h³+e_H^+(h)C_c+
                         (H_K+e_H^+(h))e_c(h)→0.        (6.7)

It follows on the whole box that
||U_D-[V+H(β)c(β,A)]||_Y_plus≤E_plus(h).
This is a uniform C0 finite-path transfer. For anchored increments
its bound is 2E_plus(h). It is never differentiated.

## 7. The one positive scale, net decreases and actual chart costs

On the union T of slightly enlarged source zero disks from §5,
choose fixed source caps T_src containing all mouths for small h
and disjoint from T. Their separation is positive after n and e
are fixed. On this product define

 K_T,j,0=sup_(y∈T_src)||K_y||_Cj(T),
 K_T,j,1=sup_(y∈T_src)||D_yK_y||_Cj(T).                  (7.1)

They are finite for every fixed j by the complete off-diagonal
kernel; their e dependence is retained. On the path, put γ_h=t_hα_h
and ν_h=Σ_(j=1)^3γ_h,j μ_h,j+ν_bg,h. Let

 M_ν=sqrt(3)sup|γ_h|M_TV+C_bg h³,
 e_ν=sqrt(3)sup|γ_h|e_mass+
                         e_c sup_τΣ_p|σ_p r_p|+C_bg h³.

All suprema are on the actual root path. They include background
and the actual third coefficient. The exact representation on G_C
and its exposed wall is

 U_D=V+Pν_h,
 ||q_h,τ-q_src,τ||_Cj(T)
       ≤K_T,j,0 e_ν+K_T,j,1 d_ap M_ν=:E_q,j(h)→0.        (7.2)

This is concentration with bounded total variation, not
total-variation convergence to a Dirac measure.
In particular, crude bounds K_T,1,0≤Ce^-4 and
K_T,1,1≤Ce^-5 recover the conservative R19 demands, but here
all finite source constants have already been fixed.

Let λ_min=min_τ λ_τ≥c s² and let C_Ψ be the largest C1
composition bound of the source charts on the fixed compact path.
The explicit final h conditions are

 h<h_geo,  h max_Kβ|β|≤1/2,  Δ_G(h)≤g_K/2,
 E_plus(h)≤s²L_X/64,
 C_Ψ E_q,1(h)≤λ_min r_s/64,
 E_q,2(h)≤1,                                            (7.3)

plus the scaled-zero condition
C_X E_q,1(h)/[min_τ|B_τ| min(1,e)]
<min(j_*r0/32,j_*/32), where j_*>0 is the uniform model
Jacobian margin in §5. Require all mouths and their rounding
to stay in T_src, including the feedback mouth of diameter <e/8.
These are finitely many eventual inequalities: each error tends
to zero uniformly, the source margins are fixed positive numbers,
and the geometric inequalities hold for all sufficiently small h.
Their intersection contains (0,h_0) for some h_0>0. Keep this
interval for the single initial selection of h_* together with
the independently positive floor reserve in §9. No physical
update or scale selection is made between these two calculations.

Combining (4.4) and (6.7) proves (S9). In particular, with
M=s²L_X,

 e_0≥31M/32, e_(3/4)≤9M/32,
 e_(3/4)≥7M/32, e_(15/16)≤3M/32.                         (7.4)

The two claimed ratios follow. The maximum along [0,1] is
≤33M/32≤(33/31)e_0. There is no source padding or reset.
The same full physical U_D,τ and U_B occur on both sides.

On source charts restricted to |t|≤r_s, (7.2)–(7.3) and (S7) give

 q_h,τ∘Ψ_τ=λ_τ(t1+it2)+E_h,τ,
 ||E_h,τ||_C0≤λ_τ r_s/16,
 ||D E_h,τ||_C0≤λ_τ/16.                                 (7.5)

Indeed the source value error is at most λ_τr_s/32 on this disk
and the physical value error at most λ_min r_s/64. Their sum is
at most 3λ_τr_s/64. The derivative errors are at most λ_τ/32
and λ_min r_s/64, respectively; r_s<1 gives the displayed bound.
The larger disk of radius 2r_s is retained for interior differentiation.

The map t↦-E_h,τ(t)/λ_τ is a strict contraction on |t|≤r_s/4.
The full map is injective on |t|≤r_s by integration of its
derivative along line segments, and its derivative has smallest
singular value ≥15λ_τ/16. Thus it has exactly one actual zero
there, of positive index. On every circle r_s/2≤|t|≤r_s,

 |q_h,τ|≥λ_τ r_s/4,  ∂angle arg q_h,τ≥1/2.               (7.6)

For the phase inequality, |E|≤λr'/8 and
|∂angle E|≤λr'/16; the numerator
Im(conjugate(q)∂angle q) is at least
(1-1/8-1/16-1/128)λ²r'² and the denominator at most
(1+1/8)²λ²r'². The ratio exceeds 1/2. The radial homotopy
to λ(t1+it2) has no zero on the circle, so winding is +1.
The opposite disk is treated with its opposite orientation.

If actual q-centered coordinates are required, center at the
actual zero, normalize its actual derivative and reduce the
parameter radius by a common factor. The C2 bound in (7.3)
and the source C2 bound give one common derivative-variation
radius. The inverse function estimates use
||(Dq_h,τ)^-1||≤C/λ_min in these coordinates, and repeated
differentiation of q∘q^-1=identity gives every finite inverse
derivative bound. These use the NEW actual q, not q_src or q_C.

All chart centers stay inside the preassigned e-sized protected
neighborhoods T. A moving chart is paid, rather than assumed to
fit the initial tiny annulus. Its physical parameterization,
area density and inverse have positive uniform bounds on this
compact path. If a later real profile is transported between two
such charts, writing their area densities as J_0 and J_τ,
the formula r_τ(Ψ_τ(t))=r_0(Ψ_0(t))J_0(t)/J_τ(t)
preserves its physical-area integral exactly. Derivatives of this
formula are bounded by the same chart and reciprocal-area
constants. This supplies transport and mean bookkeeping only;
it does not supply a new residual target price.

## 8. Finite complete geometry, inverse and regraph ledger

The following bounds are for the one frozen n,h_* and compact
parameter corridor. They do not assert cheapness as n increases,
summability over infinitely many steps, or a uniformly small
global C^j graph.

First, the geometric proof in accepted be009 §9 is uniform on K_β.
In a normal wall/tube corner only two defining functions in (6.1)
are active; their gradients have an angle bounded away from
opposition. The derivatives of the smoothed min are nonnegative
and sum to one, so its zero-level gradient is bounded below by a
fixed c_∇>0. On single pieces the same bound follows directly.
For small h, all radii are between ℓ_min h/2 and 3ℓ_max h/2;
all unused route clearances have a fixed positive lower bound.
At a corner rescale by h². The smoothed graph has uniformly
bounded second derivatives and nonzero gradient. Nonlocal
pieces have distance ≥c_m h; the only closer encounters are
these specified corner charts. Their local normal injectivity
and that nonlocal separation give reach ≥c_m h²/k.
The six-control map has C2 displacement O(h³) on its fixed
protected support, so it preserves this estimate after reducing
c_m. The complete topology is the same torus/cavity-sphere
wall with m joining annuli; all mouth radii stay positive.
Its wall, material and own fluid remain connected. The material
remains in C, hence its gap to ∂B is at least δ.

Here are explicit ways to bound the actual ambient maps without
assuming that their C1 difference is small at every rounded lip.
Along the radius path in dimensionless variables let F=F_(h,β(τ)).
In a fixed thin band about its zero level take a smooth cutoff
which is one on a smaller band, and set

 V_rad,τ=-cutoff ·(∂τF)∇F/|∇F|².                        (8.1)

Extend it by zero with cutoffs in the fixed finite corner/tube
neighborhoods. The denominator is bounded below there.
Near an inner mouth we choose an equivalent velocity preserving
K0 as a set, which is useful for the fixed moment constraints.
In that corner (G_in,G_p) are independent coordinates. Choose
the smooth dual vector X with dG_in(X)=0, dG_p(X)=1 and set
V=-∂τG_p X. Only these two defining functions are active there,
so V(F)=-∂τF. The field is tangent to G_in=0 and extends into
K0 tangentially near its boundary, with a radial cutoff further
inside. Where the mouth functions are inactive the field can
be zero. Patch this velocity with (8.1) on overlaps where both
satisfy the wall equation, using a partition of unity; keep the
tangent choice on G_in=0. The resulting flow preserves K0 as
a set. The independence bounds for the two gradients pay the
dual-vector derivatives, with the same estimates below.
The flow preserves the equation F=0, because
∂τF+∇F.V_rad=0 on the wall. Its compact support is inside
|x|<44/k, and it is the identity near B.
For fixed j≥0 direct differentiation gives bounds

 v_j(h):=sup_τ||V_rad,τ||_Cj
       ≤C_j h^(2-2j) sup_τ|β'(τ)|                       (8.2)

in dimensionless variables, with fixed k conversion factors in
physical coordinates. Indeed ∂τr_p=ℓ_p h²β'_p;
near an active tube wall ∂rG_p=-(1+dist²/r_p²)/2 is bounded.
Each additional derivative of the rounding or a cutoff on its
h² band costs at most a fixed h^-2. Derivatives of the tube
functions cost at most h^-1 per order and are absorbed by this
larger bound. Differentiating 1/|∇F|² is paid by c_∇ and the same
finite product rule. No normalized transmission derivative is
being estimated in (8.2).

For the ambient flow Φ_rad,τ, let B_j bound its jth derivative
on the fixed support ball |x|≤44/k, uniformly in τ; outside that
ball its displacement is zero and its derivative is the identity.
B_0 is bounded by the total integral of v_0 plus the fixed support
diameter. One may take
B_1=exp(∫v_1). For j≥2 the differentiated flow equation gives

 B_j≤exp(∫v_1)∫ Σ_(π partition of {1,...,j}, |π|≥2)
        v_|π| Π_(Q∈π) B_|Q|.                           (8.3)

The B_l on the right have l<j, so this is a finite recursive
bound. For the inverse flow reverse time and apply the identical
recursion. The cumulative C^j displacement/velocity cost is
bounded by the same composition polynomials times ∫v_l.
There is no assertion that (8.2) is small for large j.

Compose this flow with T_u_h(τ) and T_u_h(0)^-1. These are the
actual complete ambient maps from D_0 to D_τ. Spatial derivatives
of T_u through order j are bounded by a fixed polynomial in
1+|u| and the fixed cutoff/profile C^(j+1) norms; their inverse
derivatives are obtained by differentiating T_u^-1∘T_u=identity,
with ||DT_u^-1||≤2. The small |u|≤C_Ah³ was already established.
To include path length, not just endpoint cost, the derivatives
u_h^(r)(τ) have the following noncircular finite recipe.
Pull back the actual weak operator and its three moments by the
already constructed radius charts. Their coefficient derivatives
and moment derivatives are explicit finite products of (8.1)–(8.3),
the fixed moment functions and Jacobians. Let E_r(h) bound their
parameter derivatives through order r on the compact box.
These E_r are finite bounds on known coefficient functions, not
unknown inverse estimates.

The uniform complementary inverse M_W implies the differentiated
inverse formula

 ||(B_W^-1)^(r)||≤M_W
       Σ_(a=1)^r binom(r,a) E_a(h)
                         ||(B_W^-1)^(r-a)||,            (8.4)

with initial value M_W. If moment coordinates vary, use their
finite moment Gram inverse first, whose derivatives satisfy this
same identity. It supplies the corresponding bounds on lifts and
on all partial derivatives F_ab(h) of
F_root(τ,u)=Re Z(h,β(τ),u)-t_h²A_τ. The inverse of its u derivative
is at most J_L=2||L^-1|| after decreasing h.
Implicit differentiation then bounds U_r=sup|u_h^(r)| by

 U_r≤J_L Σ r! F_(a,|b|)(h)/
                    [a! Π_j b_j!(j!)^b_j] Π_j U_j^b_j,  (8.5)

where a+Σ_(j=1)^(r-1)j b_j=r and the sum omits the single
highest derivative term already moved to the left. For r=1
the sum is simply F_10. Thus (8.5), starting at U_0=C_Ah³,
is a finite recursion; all mixed derivatives are retained.
In particular ∫|u_h'| is paid. Together (8.2)–(8.5) and the
ordinary composition rule bound all fixed C^j costs for the
complete ambient maps, their inverses and the whole path.

The exact full weak inverse is also paid, rather than replaced
by its three-dimensional Gram. Decompose a complete pulled-back
zero-wall space into the three lifts and W. The W block has
inverse norm M_W, all lift and moment maps have bounded H1 norms
at this fixed design, and
||Z^-1||≤2/(kg_K t_h²) by (6.5)–(6.6).
Solving these two blocks gives

 ||B_full^-1||_(H1-dual→H1)
             ≤C_m(1+2/(kg_K t_h²))=:M_full(h)<∞.         (8.6)

This estimates the full complement, receiver and retained
resonances. It is not a favorable h-uniform forward estimate.
At each higher fixed wall order, flatten the complete finite
atlas obtained above, apply the localized H2 estimate with
cutoffs, differentiate tangentially and solve the equation
for the highest normal derivative. If E_wall,r(h) denotes
the explicit coefficient/chart bound from (6.1),(8.2)–(8.3),
this gives recursively

 K_(r+1)(h)≤C_r(E_wall,r+2(h))
             [K_r(h)+M_full(h)],                        (8.7)

after increasing a finite polynomial C_r for the cutoff/product
terms. Start at the weak H1 bound (8.6).
These finite-order estimates cover the actual whole field,
normal trace and their parameter derivatives; they do not
claim a global Gevrey bound for the rounded C∞ wall.
On the exposed patch the sharper source bounds (7.1)–(7.2)
give directly
||q_h||_Cj(T)≤||q_C||_Cj(T)+K_T,j,0 M_ν.

For regraphing, set r_re=c_m h²/(8k), below the complete reach.
The actual velocity has finite C1 norm by (8.2)–(8.5).
Partition [0,1] into finitely many subintervals so that the
integrated C1 displacement on each is less than a fixed small
constant and its C0 displacement is <r_re/4. The nearest-normal
projection to the starting complete wall on each subinterval
has nonsingular derivative. Its inverse derivatives satisfy the
same inverse/composition recursion used above. This supplies
finite graph heights, graph derivatives and coordinate changes
at every fixed order, without forcing the entire corridor into
one tiny initial graph ball.

Actual q chart inverse derivatives and area reciprocals are
paid similarly. The identity Dq^-1=(Dq)^-1 starts with the
positive bound in (7.5); higher derivatives are finite sums
of lower inverse derivatives and D^jq, solved by that same
inverse matrix. The area density is positive and its reciprocal
derivatives follow by differentiating J·J^-1=1. The exposed
support remains in the declared T, and B is unchanged on this
path, so its actual field, conormal and inverse bounds are its
fixed complete ones. These are all finite, explicitly defined
recursive constants for this same physical instance.

## 9. Full-X separating functional and the exact limited obstruction

This section concerns the complete independent parameter box of §6,
not only the original three-column image and not only the three
strengths varied in our path. Let e_p be the observation in X of
the point Poisson field P_y_p, for every endpoint in the final list.
These m complex vectors are independent. If Σa_pP_y_p vanished
in X, it would vanish in connected G_C by its annulus equality.
Its conormal near y_p, away from the other endpoints, would be
a_p K_y_p plus a smooth function. The singular term in (1.2)
forces a_p=0, one p at a time.

Also Pg does not belong to their complex span. Otherwise equality
on the observer, and then throughout G_C, would give g=0 on
every wall patch avoiding the endpoints, since the point columns
have zero trace there. This contradicts nonzero analytic g.

With inner product conjugate-linear in the first entry, form the
positive definite matrix K_pq=〈e_p,e_q〉_X and vector
b_p=〈e_p,Pg〉_X. All integrals include the full H² annulus and
the full complex FF4 H² sphere term. Put

 a=K^-1b, r_perp=Pg-Σ_p a_p e_p,
 d_n²=||Pg||_X²-b*K^-1b>0.                              (9.1)

The complex span is the same real space as the span of e_p and
ie_p. Its orthogonal projection is the sum in (9.1).
The real functional ℓ_n(v)=Re〈r_perp,v〉_X/d_n has norm one,
annihilates EVERY point column in both phases, and gives
ℓ_n(Pg)=d_n. Thus for every complete limiting response on the box,
irrespective of A, c, positive strengths or their coupling,

 ℓ_n(Pg-Hc)=d_n.                                        (9.2)

Use the uniform physical bound E_plus(h) from (6.7). Add the one
eventual initial requirement E_plus(h)≤d_n/4 to (7.3).
Since n is already fixed and d_n>0 this is compatible with all
earlier inequalities. Now select the first dyadic h_*=2^-N,
N a positive integer, satisfying all those inequalities and
the complete native finite-design small-h thresholds.
Such an N exists since all inequalities hold eventually.
This is the only physical scale selection, before the first
update. Freeze h_*, all routes and the channel count for the
entire path. Then for EVERY actual state on the box,

 ℓ_n(U_B-U_D)≥d_n-E_plus(h_*)≥3d_n/4.                    (9.3)

All physical errors, including background and the third mode,
are charged in this inequality. If a current state has e<3d_n/2,
no target state in this box can have norm ≤e/2.
This proves the threshold asserted in S.

It does NOT show d_n-E_plus>e_0/2 or >e_(3/4)/2.
Indeed (7.4) explicitly constructs decreases from both those
states. A nonzero finite-dimensional floor is not promoted to
an obstruction of the first H instance. Nothing in this argument
applies after moving the source endpoints, changing the housing
or permitting a new ordinary full-wall response outside this
box with an unboundedly different model error.

## 10. Reentry audit and the first remaining arrow

There are now three distinct statements.

1. The source and physical path in §§1–8 is explicit and pays its
own actual first decrease, positive geometry, original plane,
full inverse, all fixed C^j path costs, new actual q charts,
phase and physical-area transport. In addition, a second
actual decrease is paid at the first endpoint on the same
finite design and h. This is stronger than a single isolated
deleted-row calculation or arbitrary infinitesimal descent.

2. One can predeclare geometric/operator bounds using the larger
box in §6 and the recursions of §8. The constructed endpoints
satisfy those bounds with positive slack, including their new
actual fields and conormals. A small full-wall C6 neighborhood
at each of finitely many compact path pieces has the same
finite inverse and C1 chart properties: use the fixed-domain
Neumann identity for the weak operator and the C1 actual
conormal continuity of accepted 9c6765dbbdd8695f. This permits
ordinary inner AND outer motions locally. The allowed smooth
walls need not be globally Gevrey. This is a geometry/operator
neighborhood, not an H target-price theorem on that neighborhood.

3. The proof does not give an independently defined full H class
whose NEXT target/control hypotheses, including a further
same-class update, are verified at the first new state.
Defining a class as this path's selected successful points
would fail the task's noncircular requirement. Defining it
as the fixed-endpoint box and asserting permanent reuse
would conflict with (9.3) once residuals approached its
positive floor. Merely adding ordinary whole-wall motions
to its definition supplies no target-specific estimate for
those newly allowed states.

The direct attempt to infer the missing third statement from
the first two was tested in two ways. First, continue the same
τ schedule: the estimate (4.3) has a fixed O(s³) remainder,
so its relative certificate deteriorates as 1-τ shrinks.
The second step above is valid by the chosen constants, but
this argument gives no uniform unlimited recursion at this n.
Second, allow every A and every endpoint column in the finite
span: the explicitly physical-error-paid functional (9.3)
still gives a floor. This second test rules out a proposed
unlimited selfmap of this restricted corridor with uniform
half-descent; it does not rule out a first genuine reentry
or a continuation using full-wall geometry.

The first unpaid arrow is therefore not finite-source
feasibility or an automatically impossible first decrease.
It is a noncircular actual next-target condition, with its
affordable full-wall control and new-state budgets, which
is both satisfied at this specific endpoint and appropriate
for a reusable H input class. This manuscript leaves that
interface open and does not attach it as a new hypothesis
to a theorem called H.

No equality of complete far fields, second exact zero wall,
summable infinite deformation, uniform endless iteration,
or distinct exact limiting CB pair follows. The complete scoped
proposition is the single object submitted for native verification;
its truth status is determined only by that native terminal verdict.

## intuition
A surviving far row fills the deleted-row defect while two near positive whole-row controls preserve the exposed zero feedback. The full passive correction contributes to the leading residual. Compact finite-family transfer pays two actual complete-residual contractions at one positive scale, with finite full physical costs; the all-endpoint floor limits this corridor and no reusable H class is asserted.

exec
/bin/bash -lc 'cat ../fact_graph/facts/be009316fe50f7a8.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: be009316fe50f7a8
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [edce6d1507222d53, c9b870abbc056ca4, 536348d713ad1b11, c20a00c4648e849b]
glossary_introduces: {}
external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
---

## statement
# Same-body toroidal physical approximation and actual conormal zeros

Worker stage11r2b, continuation round32, 2026-10-22.
execution_backend: PHAROS. **AUTHOR_UNVERIFIED.** This is one complete
author proposition. No fact_submit, gate, independent acceptance, or
original equal-far-field pair is claimed.

## Objects fixed before the accuracy is chosen

Fix k>0 and d in S², and retain the sole incident field
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3), e3=d. A legal CB material is a nonempty bounded open set
with path-connected material, connected compact embedded one-sided C∞
complete boundary, and connected own exterior. Write U_D=p+s_D for its
actual sound-soft total field. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

In these coordinates put ρ(x)=sqrt(x1²+x2²), R0=32/k, a=8/k, and

    B={(ρ-R0)²+x3²<a²},        x0=R0 e1.

The actual field U_B has a positive complete inward analytic collar;
fix one width ε_B>0, reduced below the tubular radius of ∂B. Fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and

    C={(ρ-R0)²+x3²<b²},        Ω=B\closure(C).

The complete continuation W of U_B is defined on all of
G_C=R³\closure(C). It is not assumed to extend through the deep
material of C. Set Γ_C=∂C, V=U_C, and g=W|Γ_C. Let P_C be the full
outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
P_y(x), so W=V+P_Cg. For outgoing v, v^∞ denotes its ordinary far field,
namely its FF4 coefficient divided by 4π.

Fix the complete real collar

    K={x:dist(x,∂B)≤δ/4}.

Before choosing any quadrature, choose η>0 so that the full Poisson
kernel and V extend boundedly and single-valuedly to the complex
2η-neighborhood of K, including one source tangential derivative.
The proof constructs such an η from the fixed separation from Γ_C.
Put O_η={z in C³:dist(z,K)<η} and X=H∞(O_η), with sup norm.
For an outgoing v put

    ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)).

Differences of total fields are outgoing and are measured in Y.
For a complex function of two real chart variables, the C¹ norm below
is the maximum of its sup norm and the sup of the Euclidean operator
norm of its real derivative.
All of B,C,δ,K,η,X and the original k,d,p are fixed as the requested
accuracy changes. In particular this norm contains a fixed positive
complex neighborhood of the entire real observation collar.

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). This closed reference cavity fits inside C
with more than 2/k clearance. Its complete k² Dirichlet kernel is
three dimensional, with real L²(K0)-orthonormal basis

    φ_j(x0+rω)=N j1(kr)Y_j(ω),
    Y_j(ω)=sqrt(3/(4π)) ω_j,  j=1,2,3,
    q0=N k j1'(z1)<0.

Here q0 is a cavity normalization constant, not the actual material
conormal. Each φ_j is extended by zero outside K0.

## Candidate proposition

For every ε>0 there is a finite physical channel design and h_ε>0 such
that, for every 0<h<h_ε, one and the same actual legal CB material D_h
has all the following properties.

1. **Physical complete approximation.** closure(D_h) is contained in B,
   dist(closure(D_h),∂B)≥δ, and B\closure(D_h) is connected. The
   complete original-plane field satisfies

       ||U_Dh-W||_Y<ε.                                      (S1)

   Thus the entire wall residual is small, as is the full complex
   FF4 difference F_Dh-F_B. This is not a free-density or finite-mode
   approximation. B is a fixed genus-one observer, outside the known
   spherical/ellipsoidal graph classes used by c9/536/c20.

2. **Only one degree-one cavity and its required finite routes.**
   Choose finite distinct inner directions ξ_p and physical outer
   points y_p in Γ_C. In z=kx coordinates join kx0+z1ξ_p to ky_p
   by disjoint smooth embedded curves of lengths ℓ_p, straight and
   normal near both ends, with interiors in k(C\closure(K0)). Drill radii

       r_p(h)=ℓ_p h(1+β_p h)

   in dimensionless coordinates, round the corners at dimensionless
   width h²/100, and use only six protected real cavity-wall controls
   u in R⁶. Their actual root u_h is O(h³). The complete boundary has
   genus m when there are m routes. Every channel is present with
   positive radius and the full complement is retained.

3. **Actual rank-two zeros on this D_h.** Put

       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),

   where ν_Dh points from material into its own fluid and μ² is the
   first Dirichlet eigenvalue of the unit disk. The design protects
   two spherical patches about x0±R e3 from every mouth and tuning
   support. There are r_m in (0,1/4) and ρ_m in (1/2,3/2), independent
   of h at this finite design, such that in the charts

       Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤2r_m,
       a_m=-q0 ρ_m sqrt(3/(4π))>0,

   one has

       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)

   For h small enough that the error in (S2) is ≤a_m r_m/16,
   each chart contains exactly one zero in |s|≤r_m, located in
   |s|<r_m/4. Its real derivative has smallest singular value
   at least a_m/(2t_h) in s coordinates. On the annulus
   r_m/2≤|s|≤r_m,

       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
       ∂_θ arg q_h(Ψ_±(r cosθ,r sinθ))≥1/2.                (S3)

   The second formula means the derivative of a local argument;
   its integral around a circle is 2π. No global single-valued angle
   on an annulus is asserted. These are actual U_Dh zeros and phase
   margins, not zeros transferred from the different π/k body of 710.

4. **The quantitative information actually supplied.** For the fixed
   finite design there are positive constants c_m,C_m,h_geo,m and a
   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
   aperture traces. There are nonnegative error functions E_m(h)→0
   and e_c,m(h)→0, and a nonnegative quadrature bias Q_m that can
   first be made arbitrarily small, such that

       ||U_Dh-W||_Y≤Q_m+E_m(h),
       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)

   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
   at least c_m h/k, the rounding scale is h²/(100k), and a complete
   normal tubular radius of ∂D_h is at least c_m h²/k. The outer
   gap is at least δ, and the protected chart radius is Rr_m.
   To obtain (S1)–(S3), first choose Q_m<ε/2, then choose the same
   positive h to satisfy E_m(h)<ε/2, the right side of (S4) less
   than a_m r_m/16, and h<h_geo,m. These finitely many eventual
   conditions have a common positive interval.

No rate for e_mass,m relative to h² is claimed. The finite design,
its route clearances, β bounds, six-control inverse, r_m and constants
may depend on ε. There is no uniform residual/reach, residual/safe-step,
M/real-wall-residual, or changing-body physical-response budget. In
particular this proposition does not authorize a zero-wall iteration,
assert a second exact zero wall, or establish a distinct original CB pair.

## Proof status and provenance

P.md is the complete proof attempt. All new claims are internal to that
one object and are not promoted to verified predecessors. The fixed
outgoing source conventions cite native edce6d1507222d53, part 1.
The n35 target-adapted construction and n36 collar analysis are credited
as author methods and reconstructed, including the receiver conjugation
correction. The actual one-port zeros of native 710f3a7e2925744b are
not an input to (S2). The accepted uniqueness classes are used only to
state their topological nonapplicability, never to infer existence of a
counterpair. External boundary analyticity and its precise reading scope
are recorded in SOURCE_READINGS.md.

## proof
# Complete author proof attempt

execution_backend: PHAROS. stage11r2b, round32.
**AUTHOR_UNVERIFIED.** Definitions and quantifiers are in S.md. All
arguments below belong to this one candidate, not to separately
accepted lemmas. No gate is authorized in this task.

## 1. The actual target domain and its fixed observation norm

The meridional section of B is a disk of radius a=8/k centered at
(R0,0), R0=32/k, separated from the rotation axis. This gives a bounded
connected solid torus with analytic embedded boundary. Its complement
is connected: the complement of that disk in the meridional half-plane
is connected to infinity, and rotation joins its meridional copies.
The same statements hold for C with radius b=a-δ.

The only external analytic-boundary input is the following scalar
specialization of Morrey's boundary regularity theorem: a C∞ solution
of a second-order uniformly elliptic linear equation with real analytic
coefficients and real analytic Dirichlet data on an analytic boundary
piece is real analytic through that piece. The result is grounded by
Ma, Qian, Wu, Zhang, *Symmetry of hypersurfaces with symmetric boundary*,
arXiv:2211.06836v2, Theorem 4.6 and its Definitions 4.4–4.5; its primary
linear proof is Morrey, *Multiple Integrals in the Calculus of
Variations*, §6.6, particularly (6.6.24)–(6.6.40).

Here one applies it separately to Re U_B and Im U_B. Smooth up-to-wall
regularity is the complete exterior Dirichlet regularity in native
edce6d1507222d53, part 1. The operator -Δ-k² has positive principal
symbol |ξ|², unchanged in definiteness by analytic flattening. The
boundary value is the analytic function zero. The scalar Dirichlet
complementing condition follows directly: the decaying principal
half-space mode c exp(-|ξ|t) with zero boundary trace has c=0. In
Morrey's proof the localized tangential estimates (6.6.28)–(6.6.32)
give factorial derivative bounds; solving the elliptic equation for
the highest normal derivative and the induction (6.6.36)–(6.6.40)
give the same bounds for all normal derivatives. The convergent Taylor
series is the extension, and the equation continues by analyticity.
This invocation is qualitative; it supplies no numerical collar width.

Compactness of ∂B gives a finite covering and a common ε_B>0. Shrink
the boundary neighborhoods to tubular charts. Intersections can be
taken to meet the exterior side; there both local extensions equal
U_B. Analytic uniqueness glues the extensions in their overlaps. Thus
there is one single-valued W on G_B together with the full inward
collar of width ε_B. The chosen δ is less than ε_B/2. The part of
G_C not already in G_B is exactly that thin toroidal layer. Therefore
W is defined on **all** G_C. No continuation into K0 or the other
deep material of C is used anywhere in this proof.

The coordinates on Ω are

 X(θ,φ,t)=((R0+(a-t)cosθ)cosφ,
          (R0+(a-t)cosθ)sinφ,(a-t)sinθ),  0<t<δ.

They are orthogonal, |X_t|=1, and their volume factor is
J_t=(a-t)(R0+(a-t)cosθ). Since δ<1/k,

 J_min/J_max ≥ ((a-δ)(R0-a))/(a(R0+a)) ≥21/40.

Applying the one-dimensional Dirichlet inequality to t-slices of
smooth compactly supported u, then using H¹_0 density, gives

 ∫_Ω|∇u|² ≥ (21/40)π²δ^-2 ∫_Ω|u|² > k²∫_Ω|u|².          (1.1)

Tangential energy has only been dropped as a nonnegative term; no
angular mode is omitted. This proves nonresonance of the full layer.

Let P=P_C and V=U_C. Exterior uniqueness implies W=V+Pg, g=W|Γ_C,
because W-V is outgoing and has trace g. The actual source/radiation
normalizations are those of native edce6d1507222d53, part 1. Here is
a construction of the required fixed analytic kernel bounds that
does not use a spherical expansion of this housing. Let
Φ_k(z)=exp(ik sqrt(z·z))/(4π sqrt(z·z)), with the positive real square
root on positive real arguments. For real x off C, the Dirichlet
Green function, as a function of y, is

 G_C(x,y)=Φ_k(x-y)-E_C[Φ_k(x-·)|Γ_C](y),
 P_y(x)=∂_{ν_C,y}G_C(x,y).                                 (1.2)

The full fixed exterior solver E_C is bounded in the usual Sobolev
Dirichlet spaces, by the fixed outgoing inverse and boundary elliptic
estimates; an elementary construction of that inverse is also given
in §4 below. The sign in (1.2) follows from (Δ+k²)Φ_k=-δ and the
normal pointing from material into exterior. Green's formula then
gives Pf=∫_ΓC P_y f(y)dS_y.

The real K is at distance at least 3δ/4 from Γ_C. For z within a
sufficiently small fixed complex neighborhood of K, and y in Γ_C,
Re((z-y)·(z-y))>0 uniformly. The above square-root branch, Φ_k(z-y),
and all required y derivatives are holomorphic in z and bounded.
Apply the fixed linear solver and its DtN to this boundary function:

 P_y(z)=∂_{ν_y}Φ_k(z-y)-Λ_C[Φ_k(z-·)|Γ_C](y).               (1.3)

For a fixed sufficiently high Sobolev index, its trace estimates and
Sobolev embedding bound the right side and one tangential y derivative
uniformly. A bounded complex-linear map preserves Banach-valued
holomorphy, so this constructs the single-valued holomorphic extension,
not merely a real-analytic germ. Choose η with the same bounds on
O_{2η}. Define finite constants

 K_X,0=sup_y ||P_y||_X,
 K_X,1=sup_y ||∇_ΓC,y P_y||_X.                             (1.4)

The same fixed exterior solution followed by its complete far-field
map gives y→P_y^∞ in C¹(Γ_C;C⁰(S²)). One direct way to see the
uniform angular bound is to use Green's formula on one fixed outer
sphere, where the far-field kernel is an exponential exp(-ikθ·x)
and its normal derivative. The traces there are smooth in y, and
the sphere is compact. No angular truncation occurs. Put

 K_Y,j=max(K_X,j,4π K_∞,j),  j=0,1,

where K_∞,j are these complete far-field bounds. Thus P maps finite
trace measures into Y, and its kernel is Lipschitz in the source point
for that norm. As V=p-P(p|Γ_C), it has the same fixed holomorphic
extension. So does W=V+Pg. This proves the observation-domain and
bounded-norm assertions before any m or h is selected.

On a smaller fixed complex tube, Cauchy's formula additionally
controls every fixed real derivative on the entire real collar and
on ∂B by its X norm. The width and constants are fixed housing data.
They are not radii of analytic continuation through the drilled wall.

## 2. Actual three-profile data, real Gram and passive compatibility

Both W and V are invariant under rotations about the d-axis: rotating
their complete problems leaves B or C and p unchanged, and uniqueness
identifies the rotated fields. In particular g is axisymmetric.

Suppose Re g and Im g were linearly dependent over R. There would be
a phase χ for which Im(e^-iχ g)=0. That imaginary part of W has zero
trace on both walls of Ω. Equation (1.1) makes it zero in Ω, and
unique continuation on the connected G_C makes it zero in G_B. But
along x=td its imaginary part is sin(kt-χ)+O(t^-1). Taking a sequence
on which the sine equals one is a contradiction. This includes the
possibility g=0. Thus f1=Re g and f2=Im g are independent.

Choose the third real profile

 f3(y)=y1/sqrt(y1²+y2²) on Γ_C.

It is smooth, analytic, nonzero and has azimuthal modes ±1, whereas
f1,f2 have azimuthal mode zero. They are real-linearly independent.
Set H_j^0=Pf_j, F_j^0=(Pf_j)^∞, G^0=(F^0)*F^0, and
b_j^0=4πF_j^0(-d). Complex field spaces use the Hermitian L² far-field
inner product; all finite matrix norms below are operator norms.

The Gram is real symmetric on **any** fixed real housing for real
profiles. To prove this here, exterior reciprocity gives
∫f_i Λ_C f_j=∫f_j Λ_C f_i, with bilinear duality. The complete
conjugated Green identity gives

 ∫_ΓC(f_i Λ_C f_j-f_j conjugate(Λ_C f_i))
                    =2ik∫_S² conjugate(F_i^0)F_j^0.

Its left side is twice i times the real number
Im∫f_iΛ_Cf_j. Thus every entry of G^0 is real. Far-field vanishing
for P(∑z_j f_j) forces that entire outgoing field to vanish by Rellich
and its trace to vanish. Real independence implies complex independence
by taking real and imaginary parts, so G^0 is positive definite.
Rotational covariance moreover makes G^0_13=G^0_23=0. Define

 g_*=min(det(G^0_[1,2])/tr(G^0_[1,2]),G^0_33)>0,
 c0=(1,i,0)^T,     E0=c0*G^0c0=G^0_11+G^0_22>0.           (2.1)

These are actual fixed positive numbers, independent of quadrature;
no favorable lower bound over targets or frequencies is asserted.

The linked original-plane load is

 4π(Pf)^∞(-d)=∫_ΓC f ∂_{ν_C}V dS                         (2.2)

for real or complex f. For example, subtract the bilinear exterior
Green identities for Pf and p-P(p|Γ_C); the pure outgoing-outgoing
Wronskian at infinity vanishes and the plane/outgoing Wronskian is
4π(Pf)^∞(-d) with the ordinary far-field convention. Equivalently
evaluate that Wronskian on the outer sphere using the complete plane
and outgoing spherical expansions. This is the same fixed original
p, not a separately chosen port illumination.

The imaginary energy of W in Ω vanishes; W=0 on ∂B and its trace on
Γ_C is g. With the material-to-exterior normal this says
Im∫_ΓC conjugate(g)∂_{ν_C}W=0. Since W=V+Pg and the full outgoing
flux is Im∫conjugate(g)Λ_Cg=k||(Pg)^∞||², (2.2) gives

 Im(c0*b^0)+k c0*G^0c0=0.                                (2.3)

All terms use the same g, actual V and exterior P. The thin-layer
nonresonance proved the independent phases; the optical identity
itself follows from the actual layer field, including every mode.

## 3. Finite target-adapted geometry with protected zero patches

Write f=(f1,f2,f3), and consider the kernel (P_y,4πP_y^∞) into Y.
Partition the compact smooth Γ_C into finitely many positive-area
measurable cells of geodesic diameter at most τ, with boundaries of
area zero and distinct sample points y_p. A finite coordinate atlas
and subdivision of coordinate rectangles provide such a partition.
Set v_p=∫_(cell p) f dS. The induced operator norm from C³ to Y
obeys

 ||∑_p P_(y_p)v_p^T-H^0|| ≤K_Y,1 τ∫_ΓC|f|_2dS.           (3.1)

Here and below the far-field component is included in the notation.
Perturb each v_p to a real r_p with arbitrarily small total
∑|r_p-v_p|, so that it is nonzero, all directions ξ_p=r_p/|r_p|
are distinct, and no ξ_p equals ±e3. At each successive choice only
finitely many rays and two fixed lines are forbidden, so their
complement meets every open ball. The additional error is at most
K_Y,0∑|r_p-v_p|. Therefore

 H_j^m=∑_p r_(p,j) P_(y_p) → H_j^0                        (3.2)

in the full field/far-field operator norm to any requested accuracy.

For this finite list choose two caps about ±e3 whose closed doubled
charts miss every ξ_p; choose r_m in (0,1/4) still smaller. Choose a
third nonempty open cavity patch whose closure misses those caps and
all the inner endpoints. This will support the six retuning controls.
No fixed lower bound on these patch sizes as m changes is asserted.

The reference ball K0 fits in C. The formula
j1(z)=(sin z-z cos z)/z² puts z1 between π and 3π/2<5. A ball
centered on the core circle with radius z1/k lies in the distance-b
tube about that circle, with at least b-R>2/k margin.
C\closure(K0) is connected. For example, a path in the torus that
meets K0 can be moved onto a small surrounding spherical collar
contained in C; that collar is connected. Its open interior paths
can then be perturbed as needed.

Use dimensionless coordinates z=kx. At each specified endpoint take
a short fixed straight segment normal to its wall, directed through
the material. They can be chosen in disjoint neighborhoods, missing
the protected cavity patches. Connect the remaining segment ends by
polygonal arcs in k(C\closure(K0)). Perturb finitely many vertices in
small open boxes. Intersection of two nonadjacent one-dimensional
segments in three dimensions imposes a proper lower-dimensional
condition. There are finitely many such conditions, and their union
does not fill the vertex box. This selects disjoint embedded arcs,
also avoiding the protected neighborhoods. Smooth their corners at
a sufficiently small fixed scale, preserving the straight ends,
and reparameterize by arclength. Compactness gives positive mutual
clearances, positive distances from unintended walls, and positive
tubular radii. Denote these curves by γ_p and their lengths by ℓ_p.

Let μ² be the disk ground eigenvalue and ψ1 its positive normalized
eigenfunction. On the disk energy trace space E, the sum of the
complete tube and half-space energies is the positive form D0+Λ_H,
where D0=sqrt(-Δ_disk) and Λ_H is the DtN of the zero-extended trace
in a half-space. Define

 f_in=(D0+Λ_H)^-1 1,  A_in=<f_in,ψ1>,
 f_out=(D0+Λ_H)^-1(2μψ1),
 η_cell=A_in∫ f_out=2μ A_in²,  γ=-q0 η_cell/k³.             (3.3)

Section 7 proves A_in>0 and the cell law; hence γ>0. After the
actual finite route lengths are fixed choose

 β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]).                 (3.4)

Every β_p is finite. Fix a compact box about these values. Drill
dimensionless radii ℓ_p h(1+β_p h), positive for all sufficiently
small h uniformly on the box. These are the only channels used.

Here is a full smooth construction. Take material-positive defining
functions G_in=(|z-kx0|²-z1²)/(2z1) and a smooth G_C for the solid
toroidal housing, agreeing near its wall with
[(kb)²-(sqrt((z·e1)²+(z·e2)²)-kR0)²-(z·e3)²]/(2kb).
It is smooth near C, which is
separated from the rotation axis, and can be extended to a smooth
strictly negative function outside a larger toroidal neighborhood.
It has no additional zero. Around each extended γ_p take
G_p=(dist(z,γ_p)²-r_p(h)²)/(2r_p(h)), extending it to a large
strictly positive value outside its fixed tubular neighborhood with
cutoffs in squared distance. The extensions through both walls
prevent an artificial tube cap. Define

 Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0},              (3.5)

where m_s is min convolved with a fixed even nonnegative smooth
product probability density supported in (-s,s) in each coordinate.
Concavity and zero mean give m_s≤min, |m_s-min|≤s. Its partial
derivatives are nonnegative and sum to one; it agrees with the
unique active affine coordinate when the gaps exceed 2s.
Only a wall function and its one tube function can be active at a
corner. The wall gradient has a nonzero axial component in the
straight normal end collar, whereas the tube gradient is transverse.
Their positive convex combination cannot vanish. At a single active
constraint its gradient is nonzero. This proves a smooth embedded
one-sided full wall, with Dhat_h in k(C\closure(K0)).

The unrounded wall is a torus with m disks removed and a sphere with
m disks removed, joined by m annuli. It is connected, with Euler
characteristic (0-m)+(2-m)=2-2m, so genus m. In a corner the two
active defining functions are independent coordinates. Translation
in their (1,1) direction increases min and its mollification at unit
speed; their zero graphs differ by at most h²/100. A cutoff
translation identifies the rounded and cornered surfaces locally,
so this topology is preserved. Every nonempty bounded material
component has boundary, and its adjacent component is locally
constant along a connected one-sided wall. Hence there is exactly
one material component. It is path connected because it is open.
The cavity, all channels, and the connected exterior of C are joined
through positive openings, proving connected own fluid. Inside B
the complete layer Ω is connected and joins those same channels,
so B\closure(D_h) is connected as well.

Choose χ≥0, smooth and positive on a smaller part of the protected
third cavity patch. For a Frobenius-orthonormal basis T_α of Sym_3,
use f_u(ω)=χ(ω)∑_(α=1)^6 u_α Y(ω)^T T_αY(ω). A radial cutoff
near the cavity defines the ambient map

 T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω,

equal to the identity outside that patch collar. Its derivative is
within 1/2 of the identity for small |u|, and the contraction
x=y-(T_u(x)-x) proves global invertibility. It is identity near all
tubes, junctions, Γ_C and both polar charts. The actual body is
D_(h,u)=T_u(k^-1 Dhat_h). These changes preserve every connectedness
condition and closure(D_(h,u))⊂closure(C)⊂B. In particular the outer
gap is at least δ, independently of m and h.

## 4. Complete complementary inverse and real outgoing Schur root

Fix an outer truncation sphere S_T containing the whole torus and
all constructions. All following spaces are subspaces of the one
ambient H¹(B_T), with its usual norm. Put

 V_h={v in H¹(B_T):v=0 a.e. on D_(h,0)},
 ℓ_j(v)=∫_K0 φ_j v,       W_h=∩_(j=1)^3 ker ℓ_j in V_h.

The bilinear pullback form, with **no conjugation**, is

 B_u(v,w)=∫_(B_T)(A_u∇v·∇w-k²J_u v w)
                    -<Λ_T Tr v,Tr w>,
 J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.              (4.1)

Boundary duality in (4.1) is bilinear. Energy tests below explicitly
insert conjugation. Λ_T is the complete outgoing DtN, with every
spherical multiplier k(h_l^(1))'(kT)/h_l^(1)(kT).

We first justify the entire closed-cavity complement. The radial
transform v(r)=r u_l(r) gives -v''+l(l+1)r^-2v=λv on (0,R), with
the regular zero condition at zero and v(R)=0. At l=0 the eigenvalues
are (nπ/R)². The first l=1 zero z1 lies in (π,3π/2); there are no
earlier zeros because sin z-z cos z stays positive up to π and its
first subsequent zero is the first root of tan z=z. It is simple by
the ODE, and its eigenfunction is positive before that zero. The
l≥2 radial form is strictly larger than the l=1 form, due to the
strictly positive potential increment [l(l+1)-2]/r². Higher l=1
radial eigenvalues are strictly larger by the one-dimensional
Dirichlet Sturm problem. The l=0 first eigenvalue is smaller and its
second larger since π<z1<2π. Thus the complete k² kernel is exactly
span{φ1,φ2,φ3}. Compact Dirichlet resolvent gives a bounded inverse
on its full orthogonal complement. No other cavity mode is removed.

For clarity the full exterior inverse requires no interior spectral
assumption on C. The spherical j_l,y_l Wronskian gives nonzero real
Hankel denominators and

 Im[k(h_l^(1))'(kT)/h_l^(1)(kT)]
                         =1/(kT²|h_l^(1)(kT)|²)>0.

The finite Hankel formula

 h_l^(1)(z)=(-i)^(l+1)e^(iz)z^-1
             ∑_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j

gives the multiplier -(l+1)/T+O((l+1)^-1), including fixed z
derivatives. One explicit check factors out the highest inverse
power. The remaining coefficients are (-iz)^a/a! times
∏_(b=0)^(a-1)2(l-b)/(2l-b); their difference from the exponential
series is O(1/l) on fixed compact disks, using the bound Ca²/l for
a≤l/2 and the factorial tail for the other indices. Cauchy's formula
then gives the derivative estimate. Thus Λ_T-Λ_Lap is compact
H^(1/2)→H^(-1/2), where Λ_Lap has multipliers -(l+1)/T.

The real quadratic energy

 Q(v)=∫|∇v|²-<Λ_Lap Tr v,conjugate(Tr v)>

controls ||v||_H1². Otherwise normalized v have vanishing gradient
and outer trace; compact L² convergence gives a constant with zero
trace, hence zero, contradicting normalization. The mass and
outgoing-minus-Laplace terms are compact perturbations. Restrictions
to closed zero-material spaces are therefore Fredholm of index zero.
A homogeneous outgoing zero-wall solution has zero far field by
imaginary energy, vanishes outside S_T by its complete spherical
expansion, and vanishes in its connected own fluid by unique
continuation. This supplies the fixed full exterior inverse for C
and each D_(h,u), consistently with native edce part 1.

At h=0 the zero-material space is the direct sum of H¹_0(K0) and
the exterior-of-C space with zero Γ_C trace up to S_T. Call it V_0;
it is contained in every V_h because smoothing only enlarges fluid.
Any H¹-bounded sequence in V_h has weak limit zero in C\closure(K0):
away from the finite limiting arcs it is eventually zero, and those
arcs have measure zero. Ambient H¹ membership supplies the limiting
zero traces on Γ_C and ∂K0. Moments pass to the weak limit. Hence
weak limits of W_h lie in W_0. The restriction B_0|W_0 is invertible
by the full cavity complement and the complete exterior inverse.

If the W_h inverse norms were unbounded, choose unit approximate
null vectors w_h. Test their equations against every fixed member
of W_0, which belongs to W_h. The weak limit is a null vector in
W_0, and hence zero. Test next against conjugate(w_h), also in W_h.
The compact mass and boundary corrections tend to zero, while Q
controls its unit H¹ norm. This contradiction proves a uniform
W_h'→W_h inverse at this fixed finite design. A form-norm Neumann
series extends it to a fixed small complex u ball. These complex
parameters describe coefficients on a fixed function space, not
physical complex bodies.

Let w_j∈φ_j+W_h be B_u-orthogonal to W_h and put
Z_ij=B_u(w_i,w_j). At u=0 integration by parts in K0 gives
B_0(φ_j,t)=∫_(∂K0) q0 Y_j t. The supported aperture caps have total
area O(h²). The fixed-sphere H¹→H^(1/2)→L⁴ trace bound yields a
dual norm O(h^(3/2)). Thus the full inverse gives

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|),
 ||Z(h,0)||≤Ch³.                                         (4.2)

The second inequality follows by orthogonality and a second cap
trace bound on w_j-φ_j. In particular (4.2) is O(h^(3/2)) on the
complex ball |u|≤c h².

Derivatives of the lifts have zero moments, so differentiating
their equations gives exactly

 D_u Z_ij[v]=(D_u B_u[v])(w_i,w_j).                        (4.3)

Second derivatives on a fixed small ball are uniformly bounded.
For two cavity eigenfunctions, the variation integrand is the
divergence of
V(∇φ_i·∇φ_j-k²φ_iφ_j)-(V·∇φ_i)∇φ_j-(V·∇φ_j)∇φ_i.
Its boundary flux is -(V·n_K0)∂_nφ_i∂_nφ_j. Replacing the lifts
by φ_i,φ_j in (4.3) costs O(h^(3/2)). Hence the six-coordinate
real derivative at zero tends to

 u↦-R³q0²∫_S² f_u Y Y^T.                                 (4.4)

This is invertible onto Sym_3: its matrix in the basis T_α is the
negative constant -R³q0² times the Gram of the six functions
Y^TT_αY in L²(χdω). A quadratic form zero on an open spherical
patch is zero on the whole sphere by analyticity, and its values
on the coordinate axes and their pairwise sums determine all its
coefficients. That Gram is positive definite.

For every bounded real symmetric target A the contraction

 u↦L_h^-1(t_h²A-Re Z(h,0)-R_h(u)),
 L_h=D_u Re Z(h,0),  ||R_h(u)||≤C|u|²,

maps a ball |u|≤C_Ah³ into itself and contracts there for all small
h. The inverse of L_h is uniformly bounded at the fixed design,
and t_h²=o(h³). Therefore there is the same actual real root

 Re Z(h,u_h(A))=t_h²A,       |u_h(A)|≤C_Ah³.               (4.5)

This tunes the opened outgoing problem, not a second closed-cavity
eigenvalue equation. Its ball is contained in |u|≤c h² for small h.

## 5. Exact source, original load, full radiation and background

The three moments give the direct decomposition
v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,

 B_u(w_j,v)=∑_i Z_ij ℓ_i(v).

For real u write w_j^phys=w_j∘T_u^-1 and
σ_j=(φ_j/J_u)∘T_u^-1. The exact volume-forcing equation is

 -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)

This is not discarded when a lift is used outside the cavity. Let
v_h∈W_h solve B_u(v_h,t)=L_p(t), t∈W_h, where

 L_p(t)=<∂_r p-Λ_Tp,Tr t>.

The actual full total field and its coefficient vector satisfy

 U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
 (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)

where F_h has the ordinary far-field columns of the lifts. The last
equality is the complete plane/outgoing Wronskian on S_T. It is
evaluated outside the entire source and material. The complementary
field retains the opposite forcing
-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
exactly in U_D. This explains both physical homogeneity and the
linked original load without prescribing any individual port load.

The bilinear form is symmetric, hence Z^T=Z. For z∈C³, the field
∑z_jw_j has moment vector z. Insert its complex conjugate in its
form equation and take imaginary energy at S_T. The radiation
term is k||F_hz||², with every angular component present. It follows
that

 (Z-Z*)/(2i)=-kF_h*F_h.

Because Z^T=Z, its Hermitian imaginary part is its entrywise imaginary
part, a real symmetric matrix. Consequently

 G_h=F_h*F_h is real symmetric,
 Z=Re Z-ikG_h.                                           (5.3)

All cross terms are retained. A real symmetric A and positive G give
||(A-ikG)^-1||≤1/(kλ_minG), by taking the imaginary part of the
Hermitian pairing. This is an operator-norm statement.

Extend V=U_C by zero into C. It belongs to W_0⊂W_h and T_u is
identity on its nonzero support. Its complementary residual is
the complete outer-aperture trace functional ∫_ΓC(∂_νV)t. The fixed
smooth torus H¹→L⁴ trace estimate and cap area O(h²) give dual
norm O(h^(3/2)). The full complementary inverse thus implies

 ||v_h^phys-V||_H1≤Ch^(3/2),
 ||Tr_ΓC v_h^phys||_L1≤Ch³.                               (5.4)

The second bound uses Hölder on the full aperture trace and the
same ambient H¹ estimate; V has zero Γ_C trace. Outside C the
difference is exactly P applied to that trace. Equations (1.4)
therefore give ||v_h^phys-V||_Y≤C K_Y,0 h³. In particular the full
background, not just three coefficients, is controlled.

## 6. Complete receiver energy and curved relative transmission

Work in dimensionless coordinates, where the tube equation is
(Δ_z+1)w=0. Constants may depend on k and the fixed finite routing.
For this section r_p=ℓ_ph(1+β_ph). Fix M>4 and cut tube p at
s=M r_p and s=ℓ_p-M r_p in its fixed straight end collars. One
receiver consists of **all** outer stubs, all rounded outer mouths,
and the entire exterior of C up to S_T. It is not a collection of
independent terminal impedances.

The receiver energy is explicitly **sesquilinear**, linear in its
first argument:

 a_rec^E(v,w)=∫_rec(∇v·∇conjugate(w)-v conjugate(w))
          -<Λ_dim Tr v,conjugate(Tr w)>.                  (6.1)

Λ_dim is the dimensionless complete outgoing DtN on the truncation
sphere. This is B_rec(v,conjugate(w)), not B_rec(v,w). The bilinear
Schur convention in (4.1) is not used for a quadratic energy.
There is no artificial cut boundary term in (6.1).

For every homogeneous outgoing receiver solution, with arbitrary
admissible complex traces on its artificial cuts and zero material
trace, one has for all sufficiently small h

 Re a_rec^E(w,w)≥c||w||_H1(rec)².                         (6.2)

Here is the full compactness proof in the toroidal receiver. Reflect
across each straight cut into a further strip of length r_p and
cut off in a second strip. Transverse Poincare bounds the cutoff
cost r_p^-2||w||² by its transverse energy, giving a uniform ambient
H¹ extension, zero beyond those strips inside C. If (6.2) failed,
normalize receiver solutions to H¹ norm one and pass to a weak
ambient limit. It has zero trace on Γ_C away from the finitely
many mouth points, and is zero in the interior of C. It solves the
homogeneous outgoing exterior problem away from those points.
For a point, a cutoff in a ball of radius s has gradient-square
integral O(s); use such cutoffs on smooth tests and then H¹ density
to remove every point from the weak equation. Thus the limit is
a zero-wall outgoing solution on all G_C, and is zero by §4.
Compact mass and outgoing-minus-Laplace boundary terms then tend
to zero. The positive gradient plus Laplace outer energy controls
the receiver H¹ norm: it controls the ambient extension by §4,
and the extension gradient costs at most a fixed multiple of the
receiver gradient by the strip estimate. This contradicts the
normalized unit norm and proves (6.2).

This explicit conjugation is the repair required by the complete
n35 reader. Without it, replacing w by iw reverses a bilinear
quadratic form and makes a positive inequality impossible. Nothing
in the argument restricts physical cut data to real values.

For the three lifts, |u|≤ch², the inlet flux magnitudes are O(h³).
Indeed φ_j=0 outside the cavity and (4.2) bounds the field there
by Ch^(3/2) in H¹. Rescale a straight inlet strip by r_p and values
by r_p. Transverse Poincare bounds the full scaled H¹ norm. Local
homogeneous elliptic estimates up to the smooth zero side wall
bound the value/conormal pairing on a smaller strip, which scales
back as r_p³. This uses all transverse modes. The physical
coefficients are Euclidean on these strips even for complex u,
because the controls are supported away from every channel.

Put

 B_h=μ/h-C_*,  b_(p,h)=B_h/(ℓ_p-2Mr_p),
 wgt_p(s)=exp(b_(p,h)(s-Mr_p)).

All weights equal one at the inlet cuts and equal exp(B_h) at
the receiver. Choose the fixed C_* sufficiently large, depending
on the finite curves, M and the compact β box, that

 b_(p,h)=μ/r_p-O(1),       μ/r_p-b_(p,h)≥c_*>0.            (6.3)

The positive deficit c_* can dominate the fixed curvature bounds.
Use a relatively parallel normal frame E_i along each γ_p, defined
by E_i'=-(γ_p''·E_i)γ_p'. Differentiation verifies its orthonormality.
The disk section is rotation invariant, and the exact tube metric is
diag(g_p²,r_p²,r_p²), g_p=1-r_p c_p(s)·t, |t|<1. No torsion
coefficient has been dropped.

Test the homogeneous equation with wgt² times the conjugated field
in the tubes and with exp(2B_h) times its conjugate in the receiver.
The conormals cancel at the common interfaces. With W=wgt w the
axial energy is g_p^-1|∂_sW|²-b_(p,h)²g_p^-1|W|²; the other
terms are g_p r_p^-2|∇_tW|²-g_p|W|², with the measure factor r_p².
Transverse Poincare, g_p=1+O(r_p), and (6.3) leave a positive axial
term, the nonnegative transverse excess, and c h^-1|W|². The
O(r_p) threshold perturbation is O(1/h) and is paid by c_*; it
does not impose exp(ε/h) loss. Apply (6.2) to the entire receiver.
The inlet flux bound O(h³) gives

 ∑||wgt_p w_j||_L2(tube p)²≤Ch⁴,
 ||w_j||_H1(rec)≤Ch^(3/2)e^-μ/h,
 ||Tr_ΓC w_j||_L1≤Ch³e^-μ/h.                              (6.4)

The final bound uses the uniform receiver extension, the fixed Γ_C
L⁴ trace bound and total aperture area O(h²). The full exterior
interaction of all mouths occurs in (6.2)–(6.4). These estimates
hold on the complex |u|≤ch² control ball: only the inlet data
change with u, and their uniform bound was already proved.

For relative curved propagation fix one route and write r,ℓ,c,g
for its radius, length, curvature vector and metric factor. Put
U=g^(1/2)w. Differentiating the exact Laplacian gives

 H_r=-∂_s g^-2∂_s-r^-2Δ_t+V_r,
 V_r=-|c|²/(4g²)-r(c''·t)/(2g³)-5r²(c'·t)²/(4g⁴).         (6.5)

This is the actual Euclidean Laplacian in tube coordinates; V_r
and the needed fixed derivatives are bounded, and zero on straight
end collars. Let L_⊥=-Δ_disk-μ² on ψ1^⊥. Its full inverse has
norm at most (λ2-μ²)^-1. The positive simple disk ground state is
radial, because rotations preserve its normalized positive ground
state. Thus <ψ1,(c·t)ψ1>=0. Define

 χ(s,t)=2μ² L_⊥^-1[(c(s)·t)ψ1(t)],
 κ_r=sqrt(μ²/r²-1),
 V_+(s,t)=exp(κ_r s)[ψ1(t)+rχ(s,t)].                       (6.6)

The inverse includes every transverse eigenfunction in ψ1^⊥.
Dirichlet regularity bounds χ in H² and its fixed s derivatives;
χ vanishes on the disk wall and on straight end collars. On
substitution in (H_r-1)V_+, the order r^-1 terms are exactly

 exp(κ_rs)r^-1[L_⊥χ-2μ²(c·t)ψ1]=0.

All remaining terms are bounded after removal of exp(κ_rs): use
g^-2=1+2r c·t+O(r²), ∂_sg^-2=O(r), rκ_r=O(1), and (6.5).
Therefore the residual R_r=(H_r-1)V_+ obeys

 ||exp(-κ_rs)R_r||_L2((0,ℓ)×disk)≤C,                     (6.7)

supported away from the straight ends. Since physical tube measure
is comparable to r²dsdt, (6.4), together with bounded comparison
of exp(κ_rs) and wgt, gives ||exp(κ_rs)U||_L2(dsdt)≤Ch.
The bilinear Green identity for U and V_+ therefore has residual
pairing O(h³) after the factor r² is restored.

At straight cuts expand the actual field in the complete disk basis.
The Wronskian with exp(κ_rs)ψ1 extracts exactly the first decaying
coefficient and annihilates its reflected coefficient and all
other transverse modes. If A_inlet is that coefficient referenced
to s=0 and A_out the incoming-to-exit coefficient referenced to
s=ℓ, the two endpoint Wronskians differ by

 -2κ_r r²[A_out exp(κ_rℓ)-A_inlet].

As κ_r r² is comparable to h, this proves

 A_out exp(κ_rℓ)=A_inlet+O(h²).                            (6.8)

The whole field was used in the residual pairing. This estimate
does not assume a first-mode approximation of the actual tube
solution, and it remains absolute when the leading coefficient
vanishes.

For completeness retain the entire incoming high tail at the exit.
Choose a fixed positive straight end length s0. The full two-end
trace/conormal block in disk mode j has matrix

 κ_j [[coth(κ_js0),-csch(κ_js0)],
      [-csch(κ_js0),coth(κ_js0)]],
 κ_j=sqrt(λ_j/r²-1).

The weighted estimate and scaled elliptic trace bounds control both
endpoint sequences in the natural H^(1/2),H^(-1/2) sequence norms
by the first-mode exponential times a fixed power of h^-1. Solving
the two exponential coefficients gives incoming contributions
exp(-κ_js0) from the upstream trace and exp(-2κ_js0) from the
downstream trace. After division by the first-mode exponential,
the whole j≥2 incoming sequence on a fixed scaled exit slice is
bounded by

 C h^-N exp[-(sqrt(λ2)-μ)s0/(2r)]→0.                       (6.9)

Indeed csch x≤C exp(-x) for x≥1, and any remaining polynomial
weight in κ_j is absorbed by half the exponential; the supremum
over all j is then controlled by the displayed spectral gap.
The exit-reflected coefficients are retained; they belong to the
full exit cell below. Finally the actual radii give

 κ_(p,h)ℓ_p=μ/h-μβ_p+O(h).                                (6.10)

Equations (6.8)–(6.10) supply the relative propagation and its
prefactor, not an absolute resolvent error divided by exp(-μ/h).

## 7. Entire aperture cells, physical row weights and same-root transfer

We specify the disk energy space used in (3.3). For a disk trace f,
with ψ_j the complete orthonormal Dirichlet basis and E_0f its zero
extension to R², set

 ||f||_E²=∑_j sqrt(λ_j)|<f,ψ_j>|²
           +∫_R² |ζ||Fourier(E_0f)(ζ)|²dζ.

The terms are the exact energies of the decaying semi-infinite tube
extension and half-space extension. They control L² of the disk,
so 1 and ψ1 are bounded functionals. Their sum D0+Λ_H is coercive
E→E' and has a unique inverse.

Attach the lower half-space to the positive tube, with background
-t3 in the lower half-space. Continuity of normal flux gives
-1+Λ_H f_in=-D0 f_in. Its harmonic solution is nonnegative: test
with the negative part after cutoffs. The background is nonnegative
in the lower half-space; the correction lies in homogeneous H¹
and L⁶, which pays the cutoff errors. The negative-part energy is
zero. The nonzero background and the strong maximum principle give
a positive interior trace. Hence A_in=<f_in,ψ1> is positive.

For the exit attach the negative tube to the upper half-space and
prescribe the incoming growing component exp(-μt3)ψ1 in the
negative tube. Its complete trace equation is
D0 f_out-2μψ1=-Λ_H f_out. Symmetry of the energy inverse gives

 ∫ f_out=2μ<ψ1,(D0+Λ_H)^-1 1>=2μA_in.                    (7.1)

Every transverse mode remains in this equation. Two cell solutions
with the same prescribed linear or growing part differ by a
zero-wall finite-energy solution. Cutoff energy testing makes
that difference zero. This proves cell uniqueness, (3.3), and γ>0.

At u=0 extend w_j-φ_j through the material by zero and beyond the
outer sphere with a bounded cutoff extension. Its gradient squared
norm is O(h³) by (4.2). Blow up an inner mouth by its dimensionless
radius r_p and divide the field value by r_p. This is bounded in
the homogeneous H¹ class and L⁶ on the rescaled ambient space. The
cavity sphere tends to its tangent plane; the relative rounding
width h²/r_p tends to zero. With the local tube pointing toward
positive t3, the background is

 φ_j/r_p → (q0/k)Y_j(ξ_p) min(t3,0).

The Helmholtz mass term is multiplied by r_p² and vanishes. The
full lift forcing in (5.1), O(h³) at u=0, also vanishes after
this rescaling. Every other mouth escapes to infinite scaled
distance. Compact tests identify any weak limit as the complete
entrance cell with the displayed background. Zero extension
preserves the zero-wall condition. Tests away from the corner,
followed by energy-space density on the limiting Lipschitz cell,
justify the identification without a uniform smooth-corner bound.
The just-proved uniqueness identifies every subsequential limit.
Compact traces and local elliptic regularity on a fixed positive
scaled straight slice give

 A_inlet/r_p → -(q0/k)Y_j(ξ_p) A_in.                       (7.2)

The coefficient is obtained by the value and derivative projections,
which cancel the reflected component exactly. One does not identify
an inlet trace alone with a one-way amplitude. This argument applies
to each of the three moments, including a zero Y_j(ξ_p).

Combine (7.2), (6.8) and (6.10). Near outer mouth p divide the
receiver field by r_p exp(-κ_(p,h)ℓ_p) and blow up by r_p. Its
uniform extension from (6.4) gives bounded local energy and L⁶.
The target wall Γ_C tends to its tangent plane; the fact that it
is toroidal only contributes a curvature error tending to zero.
The incoming negative-tube component is exactly
-(q0/k)Y_j(ξ_p)A_in exp(-μt3)ψ1. By (6.9) every other incoming
mode tends to zero. Subtract this growing component. The remaining
trace is in E, its reflected modal extension decays toward negative
infinity, and its half-space part has finite energy. Other mouths
again escape to infinity. The full receiver energy and L⁶ bounds
exclude an extra constant or other non-energy field. Exit uniqueness
therefore identifies the entire limiting cell.

Compact L² trace convergence applies on each fixed rescaled disk.
The actual Γ_C is a C¹-small graph in this scaling. The rounded
fringe has vanishing rescaled area and bounded L⁴ trace, so its
L¹ mass tends to zero. Restoring physical area r_p²/k² and using
(7.1) yields

 ∫_(aperture p)Tr_ΓC w_j^phys dS
   =[-q0η_cell/k³]r_p³ exp(-κ_(p,h)ℓ_p)Y_j(ξ_p)
                         +o(h³ exp(-μ/h)).                (7.3)

The statement is per entry, with an absolute normalized error when
Y_j(ξ_p)=0. Since the design is finite, all three-column limits hold
in operator norm. Compactness in a fixed β box gives the same
conclusion uniformly there, by the preceding subsequence argument.
Its full exterior interactions were already retained in (6.4).

At u≠0 the traces are Banach-valued holomorphic functions of the
six complex controls, on |u|≤ch², with L¹ norm at most C t_h by
(6.4). The Cauchy estimate on a half-sized ball gives

 ||D_u Tr_ΓC w_j||_(C6→L1)≤Ct_h/h².

For the actual root |u_h(A)|≤C_Ah³ this implies

 ||Tr w_j(u_h(A))-Tr w_j(0)||_L1≤C_A h t_h.                (7.4)

Thus (7.3) and its total-variation bound transfer to the **same**
real outgoing root. This is a relative estimate. Replacing it by an
absolute polynomial error would not suffice.

In particular, at that root put the complete aperture measure
μ_(h,j)=t_h^-1 Tr_ΓC w_j^phys dS. Then

 sup_h max_j||μ_(h,j)||_TV=M_TV,m<∞,
 μ_(h,j)(aperture p)→γℓ_p³ exp(μβ_p)Y_j(ξ_p).             (7.5)

The formula (3.4), including the actual route length cubed, makes
the right side exactly r_(p,j). It does not fit a weight to an
unknown transmission constant. No extra mode or chamber is used.
The entire outgoing exterior column limit is therefore H^m.

## 8. Linked finite passive correction and full approximation errors

Let F^m=(H^m)^∞, G^m=(F^m)*F^m and b_j^m=4πF_j^m(-d).
For real coefficients r_p, the reciprocity argument of §2 applies
also to point-trace measures by approximation in the separated
field/far-field norm (or directly to the smooth far-field kernel).
Thus G^m is real symmetric. The convergence (3.2) gives G^m→G^0
in operator norm and b^m→b^0 in Euclidean norm. Explicitly, with
δ_F the ordinary far-field operator error,

 ||b^m-b^0||≤4π δ_F,C0,
 ||G^m-G^0||≤(2||F^0||_L2+δ_F,L2)δ_F,L2,
 δ_F,L2≤sqrt(4π)δ_F,C0.                                  (8.1)

There are no dropped radiation cross terms. Put
δ_b=||b^m-b^0||, δ_G=||G^m-G^0|| and E_m=c0*G^m c0.
Choose quadrature so fine that

 δ_G<min(g_*/2,E0/4),
 sqrt(2)δ_b+2kδ_G<kE0/4.

Then G^m≥g_*I/2, E_m≥E0/2. Define the actual finite rescaling

 ρ_m=-Im(c0*b^m)/(k E_m),    c^m=ρ_m c0.                  (8.2)

The optical identity (2.3) gives

 |ρ_m-1|≤2[sqrt(2)δ_b+2kδ_G]/(kE0)<1/2.

The same b^m,G^m now satisfy
Im((c^m)*b^m)+k(c^m)*G^m c^m=0 exactly. The smallest singular
value of [Re c^m,Im c^m] is ρ_m≥1/2. The derivative of
ρ↦ρ Im(c0*b^m)+kρ²E_m at ρ_m is kρ_mE_m≥kE0/4.
These are independent phase and passive margins; neither an
arbitrary load nor an independently specified Gram is introduced.

Here is the complete real symmetric interpolation. For c=x+iy,
b=u+iv and real symmetric G, the equation (A-ikG)c=b is
A X=Y, where X=[x,y], Y=[u-kGy,v+kGx]. If X has rank two, a
symmetric A exists exactly when X^TY is symmetric. Its one
off-diagonal condition is Im(c*b)+kc*Gc=0. For sufficiency set

 Q=X(X^TX)^-1/2,  R_*=Y(X^TX)^-1/2,
 A=R_*Q^T+Q R_*^T-Q(Q^TR_*)Q^T.                          (8.3)

Then Q^TQ=I, Q^TR_* is symmetric, and A Q=R_*, hence AX=Y.
Moreover ||A||≤3||Y||/σ_min(X). Apply this to c^m,b^m,G^m;
it gives a finite real A_m, bounded as the quadrature improves.
The complete third coordinate is retained even though c3^m=0.

Define the quadrature/passive bias

 Q_m=||H^m c^m-Pg||_Y
       ≤ρ_m sqrt(2)||H^m-H^0||_(C3→Y)
                    +|ρ_m-1| ||Pg||_Y →0.                (8.4)

This changes the three-dimensional column image with the target
approximation. It is not density of one frozen three-column image.

Now freeze the finite design, A_m and β. At the root u_h(A_m) let
d_h be the maximum geodesic distance on the physical Γ_C from an
aperture point to its specified center;
d_h≤C_mh. Let

 e_mass,m(h)=max_j ∑_p |μ_(h,j)(aperture p)-r_(p,j)|→0,
 e_H(h)=sqrt(3)[K_Y,0 e_mass,m(h)+K_Y,1 d_h M_TV,m].        (8.5)

The exact Poisson representation of each complete exterior lift,
together with (7.5), proves

 ||t_h^-1 w^phys-H^m||_(C3→Y)≤e_H(h).                     (8.6)

This is weak concentration with bounded total variation, not
total-variation convergence of a smooth aperture density to atoms.
It controls every point of the fixed complex collar and every
real far-field direction simultaneously.

Write g_m=λ_minG^m>0 and

 Δ_G(h)=||t_h^-2G_h-G^m||,
 Δ_b(h)=||t_h^-1b_h-b^m||.

Both tend to zero by (8.6) and the full far-field identities. The
Gram error is bounded by (2||F^m||+δ_h)δ_h, with δ_h the L² norm
of t_h^-1F_h-F^m, and the load error by 4π times its C⁰ norm.
Using (4.5), (5.2), (5.3) at the same root gives

 [A_m-ik t_h^-2G_h](t_hα_h)=t_h^-1b_h.

For Δ_G≤g_m/2, the full inverse bound yields

 ||t_hα_h-c^m||≤(2/(k g_m))
                   [Δ_b+kΔ_G||c^m||]=:e_c,m(h)→0.         (8.7)

No small imaginary entry or cross term has been omitted. From
(5.4), (8.6) and (8.7), the full actual field error is at most

 E_m(h)=C_m K_Y,0 h³+e_H(h)||c^m||
                 +(||H^m||+e_H(h))e_c,m(h)→0.             (8.8)

Together with (8.4) this gives exactly

 ||U_Dh-W||_Y≤Q_m+E_m(h).                                (8.9)

The incident planes cancel in this difference, so its far-field
component is precisely F_Dh-F_B in FF4. The target W vanishes on
the entire ∂B, not throughout its collar. Thus (8.9) supplies the
complete-wall residual bound and its genuine homogeneous outgoing
difference extension. No zero extension through material and no
single layer with an unremoved jump at ∂B is substituted for W.

## 9. Same-body actual conormal charts and finite geometry ledger

This step uses the same D_h and same α_h as (8.9). It does not
use the source body or zeros of native 710. At this fixed finite
design take slightly larger protected polar patches than the
closed charts |s|≤r_m. Every aperture, rounding region and control
support misses these patches and a fixed collar inside the cavity.
The wall there is exactly the reference sphere, with material
normal ν_Dh=-ω.

In the reference variables, (4.2), (5.4) and (8.7) give

 ||t_h U_Dh∘T_(u_h)-∑_j c_j^m φ_j||_H1(B_T)
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (9.1)

Indeed t_hα_h stays bounded, w_j-φ_j=O(h^(3/2)), the coefficient
difference is e_c,m, and v_h has uniformly bounded H¹ norm. The
maps T_(u_h) are identity on the protected collar. There the
difference in (9.1) solves the homogeneous Helmholtz equation and
has zero trace on the same fixed smooth spherical wall: U_Dh is
the actual homogeneous total field, and each φ_j solves that
equation on the cavity side. Local Dirichlet regularity on nested
fixed patches upgrades (9.1) to an H^s bound for each fixed s.
For example flatten the fixed wall, apply the H² estimate with a
cutoff on the larger patch, then differentiate tangentially and
use the equation for the normal derivatives; iteration gives
the stated finite-s bounds. Sobolev embedding at s large enough
controls the normal trace and one tangential derivative. This is
a local boundary estimate with constants depending on the fixed
protected patch, not an inference of normal convergence from H¹
without a PDE.

Since ∂_{ν_Dh}φ_j=-q0Y_j on these patches and c^m=ρ_m(1,i,0),
we obtain

 ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)
       ≤C_m(h^(3/2)+e_c,m(h)+t_h)=:e_q,m(h)→0,             (9.2)

with a_m=-q0ρ_m sqrt(3/(4π))>0. This proves (S2) for the actual
material conormal with its correct inward-to-cavity sign.

Choose h small enough that e_q,m(h)≤a_m r_m/16, and identify C
with R². Write t_h q_h∘Ψ_±=a_m s+E_h(s). The map
s↦-E_h(s)/a_m takes the closed radius-r_m/4 disk into the
radius-r_m/16 disk and has derivative norm at most r_m/16<1/16.
The contraction theorem gives a zero there. On the full radius-r_m
disk, a_m I+D E_h has smallest singular value at least a_m/2.
For s,t in that disk, integration along the straight segment gives
|a_m(s-t)+E_h(s)-E_h(t)|≥(a_m-||D E_h||)|s-t|; hence the zero
is unique in the chart. Its actual q_h derivative has smallest
singular value at least a_m/(2t_h). Since Ψ_± is a smooth chart
immersion, this is rank two on the actual wall.

On r_m/2≤|s|≤r_m,
|t_h q_h|≥a_m r_m/2-a_m r_m/16≥a_m r_m/4.
For s=r(cosθ,sinθ), the error value is at most a_m r/8 and its
θ derivative at most a_m r/16. Therefore

 Im(conjugate(t_hq_h)∂_θ(t_hq_h))
       ≥(1-1/8-1/16-1/128)a_m²r²,
 |t_hq_h|²≤(1+1/8)²a_m²r².

Their quotient is greater than 1/2. This proves the local argument
derivative in (S3). Homotopy through a_m s+τ E_h(s), 0≤τ≤1,
never crosses zero on a circle in this annulus, so its winding is
one. The two chart orientations on the sphere are opposite; no
contradictory nonzero total index on the closed wall is asserted.
The nonzero annulus, its positive physical radii, and the derivative
margin are all on the very same D_h as the residual (8.9).

We record geometric scales rather than silently treating h→0 as
a legal compact limit. For this frozen finite routing choose a
positive clearance less than all curve tubular radii, mutual curve
distances, distances from protected pieces, and straight end lengths.
For h sufficiently small, all radii r_p(h) lie between
ℓ_p h/2 and 3ℓ_p h/2, are below a fixed fraction of that clearance,
and the rounding width h²/100 is a small fraction of every radius.
The complete wall gradients in (3.5) are bounded below at zero:
on single active pieces this is a fixed wall or tube bound, and
at the normal junctions the two gradients have an angle bounded
away from opposition. The fixed mollifier has first derivatives
bounded and second derivatives O(h^-2); the original tube Hessian
is O(h^-1). Thus all principal curvatures of the smoothed wall
are bounded by C_m k h^-2 in physical units.

For completeness this local curvature bound is combined with
separation, rather than used alone to assert reach. Away from a
single prescribed corner or one smooth surface piece, distinct
parts of the finite construction have separation at least c_m h:
distinct routes and distant wall pieces have a fixed separation;
opposite sides of one tube have separation comparable to its
radius; the only shrinking wall/tube encounters are its specified
normal corner charts. In each such corner chart rescaling by h²
gives a graph with uniformly bounded second derivative and a
gradient lower bound; the two active coordinates remain uniformly
independent. A smaller fixed graph disk in these scaled charts
has injective normal coordinates for distances c_m h². The same
holds on the fixed sphere, torus and tubular pieces. If two normal
segments from nonlocal pieces intersected at smaller distance,
their basepoints would be within 2c_m h², contradicting the
separation just described. Within a local graph the mean-value
estimate for its Lipschitz normal, after reducing c_m, precludes
such an intersection. This gives a complete normal tubular radius
at least c_m h²/k. The retuning is identity at all junctions and
tubes and is O(h³) in C² on a fixed protected patch, so the same
conclusion holds, with a reduced c_m, at u_h(A_m).

The constants c_m may be made smaller to cover all finite local
charts. They are positive at this design, not asserted uniform
over m. The following is the actual simultaneous ledger:

| Quantity | Bound at the same finite design and positive h |
|---|---|
| Complete residual and FF4 difference | Q_m+E_m(h), (8.4)–(8.9) |
| Outer gap to ∂B | at least δ, independent of m,h |
| Observation real collar and complex width | K,η fixed before m,h |
| Smallest physical channel radius | at least c_m h/k |
| Physical rounding scale | h²/(100k) |
| Complete wall normal tubular radius | at least c_m h²/k |
| Polar chart physical radius | Rr_m, independent of h |
| Normalized actual conormal error | e_q,m(h), (9.2) |
| Actual annular conormal lower bound | a_m r_m/(4t_h) |
| Angular phase derivative on annulus | at least 1/2 |

Given ε, first arrange Q_m<ε/2 and the Gram/passive margins. This
fixes the finite rows, paths, β values, patch sizes and constants.
Then take h below the geometric, complementary, Schur and transfer
thresholds, with E_m(h)<ε/2 and e_q,m(h)<a_m r_m/16. Each is an
eventual inequality for all sufficiently small positive h, so their
finite intersection contains a positive interval. Every h in that
interval proves (S1)–(S4), with one actual body for each h.

The final limit is exact. We have not proved an explicit rate of
the cell modulus e_mass,m(h) relative to h². Shrinking h at fixed
m does not remove its fixed quadrature bias Q_m. Neither (8.9)
nor the reach lower bound proves any comparison of the actual
residual with the safe shape radius. Across improving quadratures,
the route distances, patch sizes, β values, six-control inverse and
thresholds can change. The very small full Schur scale t_h² also
does not give a uniform complete scattering or shape-response
inverse. The target extension domain here ends at Γ_C; no extension
through the deep drilled cavity has been added for a downstream
propagation consumer. All such extra estimates are independent.

This is therefore a fixed-positive-design existence result for
arbitrarily accurate seeds with actual same-body conormal zeros.
It is not a uniform seed/geometry ratio, a zero-wall iteration, or
an original equal-FF4 pair. As h tends to zero the cavity closes
off and the limiting material has two boundary components, so
there is no legal-limit or exact-root inference. The entire
proposition remains author work pending any separately authorized
whole-object correctness examination.

## intuition
One fixed inward toroidal housing supports a complete target-adapted three-moment physical source. The unchanged proof couples the full original-plane approximation to actual protected degree-one conormal zero charts on the same finite positive-h body, and explicitly excludes a residual/reach or nonlinear correction budget and an exact CB pair.

exec
/bin/bash -lc "rg -n '"'^#|R18|R27|H.4|C.1|Poisson|scalar|quadratic|author|status|proof|Statement'"' ../fact_graph/facts/9c6765dbbdd8695f.md ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/edce6d1507222d53.md:4:author: max
../fact_graph/facts/edce6d1507222d53.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
../fact_graph/facts/edce6d1507222d53.md:21:proof supplies smoothness there. Write q=partial_nu U. No connectedness
../fact_graph/facts/edce6d1507222d53.md:228:smooth scalar function times q_2 on a neighborhood of the full circle:
../fact_graph/facts/edce6d1507222d53.md:292:## proof
../fact_graph/facts/edce6d1507222d53.md:293:# Proof
../fact_graph/facts/edce6d1507222d53.md:300:## 0. Analytic inputs and exact applicability
../fact_graph/facts/edce6d1507222d53.md:315:boundary, with trace f and this radiation condition. Its existence proof
../fact_graph/facts/edce6d1507222d53.md:330:revision 18 June 2014, original author PDF
../fact_graph/facts/edce6d1507222d53.md:337:The flattening and tangential-difference-quotient proof, pp.114–116,
../fact_graph/facts/edce6d1507222d53.md:395:proof. The representation formulas in the next section can equally be
../fact_graph/facts/edce6d1507222d53.md:402:## 1. Complete objects and scope
../fact_graph/facts/edce6d1507222d53.md:513:and the quadratic minimum used below are unaffected. All sphere norms and
../fact_graph/facts/edce6d1507222d53.md:530:## 2. Complete own-exterior Green pairing and original source representation
../fact_graph/facts/edce6d1507222d53.md:659:## 3. Nonaxial torque, its forward term, and center correction
../fact_graph/facts/edce6d1507222d53.md:773:scalar source elimination reconstructs the accepted common torque balance;
../fact_graph/facts/edce6d1507222d53.md:774:it supplies no second, independent scalar inequality against $W_{K,\rm rest}$.
../fact_graph/facts/edce6d1507222d53.md:776:## 4. The complete mixed boundary form, including its source terms
../fact_graph/facts/edce6d1507222d53.md:1019:## 5. A strict comparison with the original forward loss
../fact_graph/facts/edce6d1507222d53.md:1088:Unlike the scalar torque equality, (4.12), (4.13), and (5.7) retain tangential
../fact_graph/facts/edce6d1507222d53.md:1094:## 6. The physical equality case: no nonaxial scattered rotation character
../fact_graph/facts/edce6d1507222d53.md:1096:The following proof gives a source restriction beyond merely writing a
../fact_graph/facts/edce6d1507222d53.md:1247:are all included. The proof of the matrix claim above did not need to
../fact_graph/facts/edce6d1507222d53.md:1271:## 7. A quantified original-wall mismatch in the exact accepted collar
../fact_graph/facts/edce6d1507222d53.md:1347:\(d\). Thus \(f_K\) cannot be written as a smooth scalar normal velocity
../fact_graph/facts/edce6d1507222d53.md:1348:times \(q_2\), even allowing a complex scalar function. It is the legitimate
../fact_graph/facts/edce6d1507222d53.md:1478:## 8. A genuine physical-source bound for the rotational norm
../fact_graph/facts/edce6d1507222d53.md:1541:## 9. Use with the complete remainder and the exact first unpaid inequality
../fact_graph/facts/edce6d1507222d53.md:1700:## 10. Exact details for the local expansion and complete finite load
../fact_graph/facts/edce6d1507222d53.md:1703:proof uses the accepted collar or a compact deformation.
../fact_graph/facts/edce6d1507222d53.md:1758:For the finite load, the precise variable-scalar current is
../fact_graph/facts/edce6d1507222d53.md:1763:original wall the scalar terms vanish and T(U_j)nu_j=|q_j|^2nu_j.
../fact_graph/facts/edce6d1507222d53.md:1795:## intuition
../fact_graph/facts/9c6765dbbdd8695f.md:4:author: stage11b
../fact_graph/facts/9c6765dbbdd8695f.md:7:external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
../fact_graph/facts/9c6765dbbdd8695f.md:10:## statement
../fact_graph/facts/9c6765dbbdd8695f.md:11:# Generic original-wall conormal transversality excludes every exposed X competitor
../fact_graph/facts/9c6765dbbdd8695f.md:15:the entire original-wall rank proof included internally in P.md. No
../fact_graph/facts/9c6765dbbdd8695f.md:16:fact_submit is authorized or made in this round.
../fact_graph/facts/9c6765dbbdd8695f.md:18:## Physical objects and shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:71:## Theorem
../fact_graph/facts/9c6765dbbdd8695f.md:102:scalar pullback
../fact_graph/facts/9c6765dbbdd8695f.md:106:depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
../fact_graph/facts/9c6765dbbdd8695f.md:109:For every finite smooth ambient family this gives joint \(C^1\)
../fact_graph/facts/9c6765dbbdd8695f.md:110:regularity in parameters and wall position. The proof first establishes
../fact_graph/facts/9c6765dbbdd8695f.md:111:this extension in a fixed complete wall collar in \(H^4\), and then
../fact_graph/facts/9c6765dbbdd8695f.md:115:## Scope and attribution
../fact_graph/facts/9c6765dbbdd8695f.md:127:packet, GM 592ef5583cc08207, is incorporated with its entire proof,
../fact_graph/facts/9c6765dbbdd8695f.md:129:C054's point-Poisson and complete inverse mechanisms, and the standard
../fact_graph/facts/9c6765dbbdd8695f.md:133:## proof
../fact_graph/facts/9c6765dbbdd8695f.md:134:# Complete proof candidate: generic original-wall X exclusion
../fact_graph/facts/9c6765dbbdd8695f.md:137:AUTHOR_UNVERIFIED. No native verification is authorized in this round.
../fact_graph/facts/9c6765dbbdd8695f.md:139:single proof; no unverified auxiliary result is used as a predecessor.
../fact_graph/facts/9c6765dbbdd8695f.md:157:   conormal zero sets. The final part of this proof checks the full
../fact_graph/facts/9c6765dbbdd8695f.md:160:## I. Entire original-wall rank argument, internally incorporated
../fact_graph/facts/9c6765dbbdd8695f.md:162:The next statement and proof are the complete stage11n round22 source,
../fact_graph/facts/9c6765dbbdd8695f.md:163:copied byte for byte. They are mathematically internal to this proof;
../fact_graph/facts/9c6765dbbdd8695f.md:165:The source's own candidate-status and limited-scope paragraphs are
../fact_graph/facts/9c6765dbbdd8695f.md:172:The source proof SHA256 is
../fact_graph/facts/9c6765dbbdd8695f.md:181:# Original-wall conormal shape evaluation has real rank two
../fact_graph/facts/9c6765dbbdd8695f.md:184:Status: AUTHOR_UNVERIFIED; no fact_submit is authorized in this round.
../fact_graph/facts/9c6765dbbdd8695f.md:206:outgoing Dirichlet solution on \(G\), and define the scalar operator
../fact_graph/facts/9c6765dbbdd8695f.md:216:scalar material-point pullback
../fact_graph/facts/9c6765dbbdd8695f.md:251:The proof establishes the following carrying kernel statements internally.
../fact_graph/facts/9c6765dbbdd8695f.md:280:FF4 skew Green pairing). The original C054 Poisson nonvanishing argument
../fact_graph/facts/9c6765dbbdd8695f.md:282:The local layer-parametrix argument is expanded in the proof, with the
../fact_graph/facts/9c6765dbbdd8695f.md:296:# Complete author proof: original-wall conormal evaluation
../fact_graph/facts/9c6765dbbdd8695f.md:302:## 0. Fixed outgoing inverse, regularity, and the exact inputs
../fact_graph/facts/9c6765dbbdd8695f.md:389:scope needed here. Its original proof and review identities are in
../fact_graph/facts/9c6765dbbdd8695f.md:391:of this round. The full proposition here remains author-only.
../fact_graph/facts/9c6765dbbdd8695f.md:393:## 1. Actual shape derivative and the scalar material pullback
../fact_graph/facts/9c6765dbbdd8695f.md:467:The scalar identities agree with the smooth normal-velocity case of
../fact_graph/facts/9c6765dbbdd8695f.md:472:## 2. Full Green kernel, transpose reciprocity, and the far-field kernel
../fact_graph/facts/9c6765dbbdd8695f.md:548:## 3. Smooth imaginary kernel and strict positivity at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:614:\(C^1\) there. Its separated-source representation is
../fact_graph/facts/9c6765dbbdd8695f.md:630:This proof permits \(q(y)=0\) for the original illumination and uses
../fact_graph/facts/9c6765dbbdd8695f.md:633:## 4. The actual off-diagonal singularity, with its error estimate
../fact_graph/facts/9c6765dbbdd8695f.md:638:Variants*, §2.2, equations (2.2.1)–(2.2.9), in the current author PDF
../fact_graph/facts/9c6765dbbdd8695f.md:664:Here \(\Psi^j\) means that in each scalar-function chart, after
../fact_graph/facts/9c6765dbbdd8695f.md:790:Poisson kernel
../fact_graph/facts/9c6765dbbdd8695f.md:837:## 5. Real annihilators and the punctured support space
../fact_graph/facts/9c6765dbbdd8695f.md:880:## 6. Finite Taylor order and the antipodal contradiction
../fact_graph/facts/9c6765dbbdd8695f.md:953:## 7. Two genuine supported directions and the exact conclusion
../fact_graph/facts/9c6765dbbdd8695f.md:991:Author status: all four proposed interfaces have been supplied in
../fact_graph/facts/9c6765dbbdd8695f.md:992:this proof. Correctness still awaits the project's independent
../fact_graph/facts/9c6765dbbdd8695f.md:993:reading and an authorized whole-result native gate.
../fact_graph/facts/9c6765dbbdd8695f.md:997:## II. Uniform finite-norm material regularity and the physical conormal
../fact_graph/facts/9c6765dbbdd8695f.md:1005:### II.1. One fixed ambient neighborhood and the unchanged physical load
../fact_graph/facts/9c6765dbbdd8695f.md:1021:the same scalar wall pullback, and its \(C^6\) norm is bounded by
../fact_graph/facts/9c6765dbbdd8695f.md:1108:                 \le C\|b-c\|_{C^1}.
../fact_graph/facts/9c6765dbbdd8695f.md:1134:resolvent identity twice and using the quadratic coefficient remainder.
../fact_graph/facts/9c6765dbbdd8695f.md:1139:### II.2. Uniform collar estimate with the coefficient norms specified
../fact_graph/facts/9c6765dbbdd8695f.md:1159: \|w\|_{H^4(W_i)}
../fact_graph/facts/9c6765dbbdd8695f.md:1238:             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
../fact_graph/facts/9c6765dbbdd8695f.md:1255:depends continuously Fréchet differentiably into local \(H^4\);
../fact_graph/facts/9c6765dbbdd8695f.md:1269:### II.3. H4 differences, Fréchet remainder, and derivative continuity
../fact_graph/facts/9c6765dbbdd8695f.md:1274: \sup_{b\in\mathcal B}\|u_b\|_{H^4(W_2)}<\infty .
../fact_graph/facts/9c6765dbbdd8695f.md:1285: \|u_b-u_c\|_{H^4(W_1)}\le C\|b-c\|_{C^6}.
../fact_graph/facts/9c6765dbbdd8695f.md:1286: \tag{R18}
../fact_graph/facts/9c6765dbbdd8695f.md:1300: \|z_b[\eta]\|_{H^4(W_1)}\le C\|\eta\|_{C^6}.
../fact_graph/facts/9c6765dbbdd8695f.md:1317:by (R5), (R15), and (R18). The second has this same bound by
../fact_graph/facts/9c6765dbbdd8695f.md:1319:quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
../fact_graph/facts/9c6765dbbdd8695f.md:1321: \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^4(W_0)}
../fact_graph/facts/9c6765dbbdd8695f.md:1339:following (R7) for the second, and (R18) for the third. Each is
../fact_graph/facts/9c6765dbbdd8695f.md:1344: \|z_b[\eta]-z_c[\eta]\|_{H^4(W_0)}
../fact_graph/facts/9c6765dbbdd8695f.md:1348:Equations (R18), (R20), (R22), and (R24) prove that
../fact_graph/facts/9c6765dbbdd8695f.md:1350: \mathcal B\longrightarrow H^4(W_0),\qquad b\longmapsto u_b,
../fact_graph/facts/9c6765dbbdd8695f.md:1354:The \(H^4\) assertion here is not obtained by differentiating a
../fact_graph/facts/9c6765dbbdd8695f.md:1369:### II.4. Correct physical normal factor and joint parameter regularity
../fact_graph/facts/9c6765dbbdd8695f.md:1387: \tag{R27}
../fact_graph/facts/9c6765dbbdd8695f.md:1389:This is a scalar material pullback. There is no surface-area
../fact_graph/facts/9c6765dbbdd8695f.md:1395: H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
../fact_graph/facts/9c6765dbbdd8695f.md:1421: \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
../fact_graph/facts/9c6765dbbdd8695f.md:1424: \quad\text{is }C^1 .
../fact_graph/facts/9c6765dbbdd8695f.md:1440:is jointly \(C^1\) in \(t,y\). In local wall coordinates its
../fact_graph/facts/9c6765dbbdd8695f.md:1441:parameter derivatives are evaluation of the \(C^1\)-valued
../fact_graph/facts/9c6765dbbdd8695f.md:1444:Their joint continuity follows from the \(C^1\) norm, on the
../fact_graph/facts/9c6765dbbdd8695f.md:1448:### II.5. The usual smooth shape charts are covered
../fact_graph/facts/9c6765dbbdd8695f.md:1474:the differential of a scalar map by composition with an
../fact_graph/facts/9c6765dbbdd8695f.md:1479:## III. A finite original-wall family and transversality on the whole wall
../fact_graph/facts/9c6765dbbdd8695f.md:1481:### III.1. Compactness selects a single finite family
../fact_graph/facts/9c6765dbbdd8695f.md:1493:wall, whose actual scalar derivatives at \(y\) are independent.
../fact_graph/facts/9c6765dbbdd8695f.md:1523:The family is jointly \(C^1\) by (R30).
../fact_graph/facts/9c6765dbbdd8695f.md:1565:### III.2. Equal-dimensional projection and the exact Sard step
../fact_graph/facts/9c6765dbbdd8695f.md:1567:The map \(Q:P\times\Gamma\to\mathbb R^2\) is \(C^1\) and
../fact_graph/facts/9c6765dbbdd8695f.md:1573:is a \(C^1\) submanifold without boundary, by the local
../fact_graph/facts/9c6765dbbdd8695f.md:1601:§1 Theorem 1.3, p.69, and the projection proof of §2
../fact_graph/facts/9c6765dbbdd8695f.md:1609:For clarity the needed equal-dimensional \(C^1\) case can
../fact_graph/facts/9c6765dbbdd8695f.md:1610:also be verified directly. Let \(f\) be \(C^1\) on an open
../fact_graph/facts/9c6765dbbdd8695f.md:1641:open set. This proof also works for \(N=1\).
../fact_graph/facts/9c6765dbbdd8695f.md:1645:countably many \(C^1\) charts and apply the preceding
../fact_graph/facts/9c6765dbbdd8695f.md:1660:equal-dimensional proof (T8)–(T9) are the argument used.
../fact_graph/facts/9c6765dbbdd8695f.md:1666:Use a fixed wall chart around \(y\). Joint \(C^1\)
../fact_graph/facts/9c6765dbbdd8695f.md:1673:### III.3. Density in every actual smooth shape neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:1709:### III.4. Openness in the full shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:1726:\(C^1(\Gamma;\mathbb R^2)\) perturbation preserves the
../fact_graph/facts/9c6765dbbdd8695f.md:1731:Part II gives precisely this \(C^1\) smallness for every
../fact_graph/facts/9c6765dbbdd8695f.md:1743:## IV. Full original-pair consumer and the exact remaining alternatives
../fact_graph/facts/9c6765dbbdd8695f.md:1790:proof. Finiteness of the known wall's conormal zero
../fact_graph/facts/9c6765dbbdd8695f.md:1804:whole outer DtN remains in the regularity proof.
../fact_graph/facts/9c6765dbbdd8695f.md:1811:This ends one integrated author proof. Correctness
../fact_graph/facts/9c6765dbbdd8695f.md:1813:fact graph; that requires a separately authorized
../fact_graph/facts/9c6765dbbdd8695f.md:1817:# Gate source-access appendix — original mathematical object unchanged
../fact_graph/facts/9c6765dbbdd8695f.md:1821:byte for byte, including the full internal n22 statement/proof and every
../fact_graph/facts/9c6765dbbdd8695f.md:1822:historical author-status heading. Those status headings describe the frozen
../fact_graph/facts/9c6765dbbdd8695f.md:1823:author round; current TASK and the main-owned release authorize this one gate.
../fact_graph/facts/9c6765dbbdd8695f.md:1832:## Complete source access
../fact_graph/facts/9c6765dbbdd8695f.md:1835:All PDF/text copies were checked against the author manifest. Full historical
../fact_graph/facts/9c6765dbbdd8695f.md:1836:C054 proof and real original review are also reproduced verbatim below.
../fact_graph/facts/9c6765dbbdd8695f.md:1849:| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_P_fixed.md` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` |
../fact_graph/facts/9c6765dbbdd8695f.md:1850:| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/C054_review_fixed.md` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` |
../fact_graph/facts/9c6765dbbdd8695f.md:1851:| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_STATEMENT.md` | `e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1` |
../fact_graph/facts/9c6765dbbdd8695f.md:1852:| `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/author/SOURCES/N22_PROOF.md` | `7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e` |
../fact_graph/facts/9c6765dbbdd8695f.md:1855:reading and operating-status descriptions. It is retained for precise source
../fact_graph/facts/9c6765dbbdd8695f.md:1858:The gate author's current personal reading record is in SELF_AUDIT.md.
../fact_graph/facts/9c6765dbbdd8695f.md:1859:Fresh access: Taylor author PDF succeeded; the E–J canonical landing page
../fact_graph/facts/9c6765dbbdd8695f.md:1864:in author/RETRIEVAL_LOG.json; unrelated hits were not adopted.
../fact_graph/facts/9c6765dbbdd8695f.md:1869:# Exact source scope and access
../fact_graph/facts/9c6765dbbdd8695f.md:1875:## Steering, retrieval, and the three native predecessors
../fact_graph/facts/9c6765dbbdd8695f.md:1879:The assignment is explicitly author-only, includes the full n22 rank
../fact_graph/facts/9c6765dbbdd8695f.md:1887:the new proof; the returned old control and strong-analytic facts do
../fact_graph/facts/9c6765dbbdd8695f.md:1890:592ef5583cc08207, with status unverified and fact_id null. Its source
../fact_graph/facts/9c6765dbbdd8695f.md:1898:| edce6d1507222d53 | Complete statement retrieved and preserved. Physical hypotheses and entire part 1 read; its original proof file L300–400 read for outgoing solvability, boundary regularity, source/Green normalization and Rellich. The skew pairing becomes \(k/(16\pi^2)\) after division by \(2i\). |
../fact_graph/facts/9c6765dbbdd8695f.md:1906:## Full rank module and advice status
../fact_graph/facts/9c6765dbbdd8695f.md:1910:its complete proof has SHA256
../fact_graph/facts/9c6765dbbdd8695f.md:1916:Their old status paragraphs remain source history; they do not
../fact_graph/facts/9c6765dbbdd8695f.md:1921:complete proof authored by n22. The later sub57 review is advice
../fact_graph/facts/9c6765dbbdd8695f.md:1922:only and discloses prior mechanism authorship. It supplies no
../fact_graph/facts/9c6765dbbdd8695f.md:1929:Part I contains the rank proof itself. The new theorem has no
../fact_graph/facts/9c6765dbbdd8695f.md:1932:## C054 primary historical proof and real review
../fact_graph/facts/9c6765dbbdd8695f.md:1950:verdict. Its point-Poisson nonvanishing argument and complete
../fact_graph/facts/9c6765dbbdd8695f.md:1965:## Taylor: exact local smooth-layer input
../fact_graph/facts/9c6765dbbdd8695f.md:1968:the current 112-page [author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf).
../fact_graph/facts/9c6765dbbdd8695f.md:1997:## EIJH: exact nonlimiting material-field scope
../fact_graph/facts/9c6765dbbdd8695f.md:2019:  proof, Corollary 18 and its proof.
../fact_graph/facts/9c6765dbbdd8695f.md:2028:\(H^{\dot s+1}\), together with (ii)'s \(C^1\) dependence
../fact_graph/facts/9c6765dbbdd8695f.md:2032:is \(W^{4,\infty}\to H^4\).
../fact_graph/facts/9c6765dbbdd8695f.md:2045:the physical normal factor (R27).
../fact_graph/facts/9c6765dbbdd8695f.md:2055:## Hirsch: projection, dimensions, and the printed formula
../fact_graph/facts/9c6765dbbdd8695f.md:2066:  parameter setup, Theorem 2.7 and its complete proof
../fact_graph/facts/9c6765dbbdd8695f.md:2080:The proof's own dimension calculation instead gives
../fact_graph/facts/9c6765dbbdd8695f.md:2088:proof of the equal-dimensional \(C^1\) Sard case.
../fact_graph/facts/9c6765dbbdd8695f.md:2093:## Preservation, publication, and operational identity
../fact_graph/facts/9c6765dbbdd8695f.md:2104:proof_attempt with full S/P and all four explanatory
../fact_graph/facts/9c6765dbbdd8695f.md:2120:downloads, and local-memory files, the authorized
../fact_graph/facts/9c6765dbbdd8695f.md:2132:# Complete proof
../fact_graph/facts/9c6765dbbdd8695f.md:2134:## 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2136:The complete fixed-domain outgoing proof F is appended. We use its invertible truncated variational form, all-harmonic exterior radiation operator, smooth boundary estimates, Rellich implication and interior analyticity. These statements apply at each fixed smooth domain, not uniformly over arbitrary moving geometries. A boundary lift gives the outgoing solution for any smooth Dirichlet trace: flatten a collar, extend a smooth trace, and subtract that extension in the invertible form. At Sobolev order H^(1/2), the local Fourier extension exp(-t sqrt(1+|xi|^2)) supplies the bounded H1 lift. Likewise a compactly supported source f in L2 gives an H1 solution with norm bounded by its L2 norm. For sources bounded in H^s and fixed support, the iterated flattened-chart difference quotient estimates in F give an H^(s+2) bound on a fixed smaller region up to the inner wall. These statements also hold for differences of sources. Their constants refer to one fixed domain.
../fact_graph/facts/9c6765dbbdd8695f.md:2150:## 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2152:For every y in partial D, P_y(z)=partial_(nu_x)G_D(y,z) is not identically zero on G_D. We give a source proof to include possible critical zeros of the original plane's normal derivative.
../fact_graph/facts/9c6765dbbdd8695f.md:2160:## 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2168:The positive number k(1+d dot omega) allows sequences of real R tending infinity with any two chosen limiting phases, for example ones making c A exp(ikR(1+d dot omega)) purely real nonzero and purely imaginary nonzero. Multiplying Im(cK)=0 by R on the latter sequence contradicts(2). Thus the span is two-dimensional. Dividing K_x by any positive fixed smooth defining function at x does not change the assertion. The proof uses continuation of a kernel identity in its SOURCE variable, not extra data for the original inverse problem. The actual centers remain in V; they are not sent to infinity physically.
../fact_graph/facts/9c6765dbbdd8695f.md:2170:## 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2193:## 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2204:where g is a homogeneous Helmholtz solution, g(0)=0 and |g(x)|<=C|x| with a uniform C^2 bound. The actual sphere response separates linearly into these two incident fields, because the free small-sphere Dirichlet layer is invertible by the same L2->H1 proof. For the radial part its exact total solution is
../fact_graph/facts/9c6765dbbdd8695f.md:2215:with values0 and1 at the inner and outer boundaries and positive values between. The Dirichlet maximum principle for Delta+k^2 holds on this annulus since k^2<lambda_1(B_(delta_j))=pi^2/delta_j^2<=lambda_1(annulus). One elementary proof of the ball inequality is to set w=r f(r,omega), use integral_0^delta |partial_r f|^2 r^2 dr=integral_0^delta |partial_r(rf)|^2 dr for functions with zero outer trace (the endpoint terms vanish), apply the interval Dirichlet Poincare inequality, and retain the nonnegative angular energy. A negative-part test then proves comparison for the Helmholtz operator. Apply it to C delta_j b plus or minus Re e and Im e. It gives |e|<=sqrt(2) C delta_j b. Since sine(s)/s is positive and uniformly bounded above and below on[0,pi/4], and a<delta_j/2,
../fact_graph/facts/9c6765dbbdd8695f.md:2222:## 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2232:For completeness the C-infinity Sard statement needed here has the following elementary proof. For f:R^n->R^m work locally on compact cubes and induct on n. If n<m the image has m-measure zero by a Lipschitz cube cover, with O(delta^-n) images of diameter O(delta). At a critical point where some first derivative is nonzero, change coordinates to make the first component a coordinate; slice at that coordinate. The remaining map has dimensions n-1,m-1 and is critical on the relevant slice. Induction and Fubini, using compact subpieces for measurability, give a null critical-value set there (this case is empty for m=1). It remains to treat C_1={Df=0}. Let C_j consist of points where all derivatives of orders1 through j vanish. On C_j minus C_(j+1), some derivative of order j has nonzero gradient, so its zero set is a smooth hypersurface containing C_j locally. The restriction of f to it is critical because Df=0; induction on n handles its values. These pieces are covered by countably many charts. On C_q, Taylor's theorem at a point in each cube that meets C_q bounds the image of C_q in that cube by a ball of diameter O(delta^(q+1)). Its total m-measure is bounded by O(delta^(m(q+1)-n)), tending to0 for q sufficiently large. This proves Sard, with the dimension-zero case immediate. Coordinate changes are locally Lipschitz on compact subcharts and preserve null sets. Only C-infinity maps are used, never a C1 unequal-dimension Sard assertion.
../fact_graph/facts/9c6765dbbdd8695f.md:2236:## 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2248:## 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2252:Use normal graphs of sufficiently C1-small smooth scalar functions over the compact surface, a Frechet open set. Such graphs are embedded and realized by ambient diffeomorphisms supported in disjoint tubular collars, via a cutoff in normal distance. A finite collection of fixed Euclidean graph projections covers all sufficiently small graphs; take countably many closed rational disks with nonempty interior compactly inside their graph domains. An analytic surface patch has, in one such Euclidean chart and on one smaller disk, graph derivatives bounded by M L^|alpha| |alpha|! for some positive integers M,L and every multiindex alpha. This follows from its convergent local real power series on a slightly larger disk, or its local complex power series and Cauchy estimates.
../fact_graph/facts/9c6765dbbdd8695f.md:2256:The Frechet space of smooth normal displacements on a compact surface is complete in the metric sum_(j>=0) 2^-j min(1,||f-g||_(C^j)), and every open subset is a Baire space. The standard nested-closed-ball proof gives Baire here: recursively choose a closed metric ball of radius<2^-j inside the preceding open ball avoiding the jth closed nowhere-dense set; completeness supplies a point in their intersection. Consequently the complement of the countable union of the preceding closed sets is dense. Every surface there has no analytic open patch, since any such patch would meet one of the disks and satisfy one of the factorial bounds. Apply this to all finitely many whole boundary components at once. The chosen perturbation lies in the physical stability neighborhood of Section7. Thus it preserves regular complex exterior zeros while making every boundary patch nowhere analytic. No analytic continuation through the old solid, nor a topology change during this final deformation, is used.
../fact_graph/facts/9c6765dbbdd8695f.md:2258:## 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2266:## 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2274:## 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2278:Contextual primary reference only: N. Honda, G. Nakamura, M. Sini, *Analytic extention and reconstruction of obstacles from few measurements for elliptic second order operators*, RICAM report2008-05, February18,2008, https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf, Sections2.1-2.2, Theorem2.2 and Corollaries2.3-2.4. The report's nonanalytic-boundary local nonextension mechanism is an antecedent. Its proof was read. Its analytic critical-set stratification and reconstruction theorem are NOT invoked: for the smooth patch in Section9 the zero-Cauchy-data extension and implicit function theorem suffice. The later paper is Math. Ann.355(2013),401-427, DOI10.1007/s00208-012-0786-0; no claim of byte identity of versions is made. There is no worldwide priority assertion.
../fact_graph/facts/9c6765dbbdd8695f.md:2280:The phase043 full-background small-ball mechanism is also an antecedent; Sections1,3-6 supply every part actually used here, including the new simultaneous controls and complete new-ball collars. F is copied byte-exact from its previously read complete text. The deterministic build materializes statement, complete proof and request. No certificate needs numerical replay because this is an analytic existence proof. Acceptance requires a fresh independent check of this entire submitted scope; no old verdict is a proof premise.
../fact_graph/facts/9c6765dbbdd8695f.md:2283:# Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2285:## 2. Actual analytic dependence for a fixed smooth obstacle
../fact_graph/facts/9c6765dbbdd8695f.md:2330:# Independent verification result
../fact_graph/facts/9c6765dbbdd8695f.md:2335:History visibility: submitted statement and complete proof, supplied agent contract, and the required verification skills. No earlier author verdict is a premise.
../fact_graph/facts/9c6765dbbdd8695f.md:2338:## Theorem and hypotheses
../fact_graph/facts/9c6765dbbdd8695f.md:2349:## Verdict and evidence
../fact_graph/facts/9c6765dbbdd8695f.md:2351:The complete submitted proof passes this mathematical audit. There are zero critical errors and zero gaps. The record contains 13 sequential records, including the hypothesis extraction, with 76 explicitly recorded local deductions, plus the external reference check.
../fact_graph/facts/9c6765dbbdd8695f.md:2352:The evidence is the analytic proof and the reconstructed implications below. No numerical residual, model consensus, hidden formal axiom, or old verifier verdict is used to establish the mathematical claims.
../fact_graph/facts/9c6765dbbdd8695f.md:2355:## Sequential audit
../fact_graph/facts/9c6765dbbdd8695f.md:2357:### 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2365:### 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2369:- The fixed-domain source estimate implies convergence in H^(q+2), hence C^1, and contradicts identically zero Poisson kernel through the exact source representation.
../fact_graph/facts/9c6765dbbdd8695f.md:2370:- Rellich and connectedness give nonzero far-field coefficients for the Poisson kernel. For an interior Green pole, removing one point leaves the three-dimensional exterior connected, so identically zero far field contradicts the pole.
../fact_graph/facts/9c6765dbbdd8695f.md:2373:### 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2381:### 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2391:### 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2401:### 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2407:- The supplied smooth Sard proof covers n<m, nonzero first derivative via slicing, derivative-vanishing strata via hypersurfaces, and the final flat stratum by Taylor cube covers.
../fact_graph/facts/9c6765dbbdd8695f.md:2411:### 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2420:### 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2429:### 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2431:- Rellich gives equality only on the unbounded component of the common exterior; the proof retains this precise restriction.
../fact_graph/facts/9c6765dbbdd8695f.md:2439:### 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2448:### 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2450:- The proof relies on the supplied Sections 1–10 and the actual appended fixed-domain proof; no prior verdict is used as a mathematical premise.
../fact_graph/facts/9c6765dbbdd8695f.md:2453:- No numerical computation or unreported certificate supports a theorem step; this is an analytic existence proof.
../fact_graph/facts/9c6765dbbdd8695f.md:2455:### Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2469:## External reference check
../fact_graph/facts/9c6765dbbdd8695f.md:2475:## Scope limitations
../fact_graph/facts/9c6765dbbdd8695f.md:2479:Historical provenance assertions about phase043 and prior byte identity were not used as proof premises. Only the actual appended text was checked.
../fact_graph/facts/9c6765dbbdd8695f.md:2480:No canonical control file, branch, other workspace, device-B state, or goal status was changed.
../fact_graph/facts/9c6765dbbdd8695f.md:2482:## Reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2484:Use the statement and full proof in the runtime-provided `prompt.md` for this Run_id, keeping its written order (Sections 1–11 followed by Appendix F). Read AUDIT_RECORDS.json or the run's memory channels for the checked deductions. Reconstruct Appendix F's Hankel/DtN calculations, Sections 4–5's exact layer and collar formulas, Section 6's Sard argument, and Section 9's two exposed-patch contradictions.
../fact_graph/facts/9c6765dbbdd8695f.md:2490:## intuition

exec
/bin/bash -lc "rg -n -i -A 5 -B 2 'do not cite|不得引用|禁止引用' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
21-Papers the expert named (new): Rüland–Salo, Quantitative Runge Approximation and Inverse Problems, Theorems 2–3, https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf ; 检验较大已付域上的真实目标相对控制能否改善真实 outgoing/restricted-real-control 价格。已由 sub66 获取到 literature/papers/Classical_Runge_L12.pdf/.txt，读 pp1–8 与证明；main 读完整适用报告及原文定理2–3/核心证明片段。准确范围见本任务 RUNGE_PRICE_ADVICE.md，不直接移植原 bounded nonresonant 定理。
22-
23:Do not cite / superseded (new): 本任务 diagnostics、A42、N48、R36/R37 均保持 AUTHOR_RESEARCH，未 native 接受不可当事实；旧暂停命令只对本新激活三维任务被替代，其余保护保持。
24-
25-本任务主观察定义已在 activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md 第2条冻结（18:56UTC，尚未资格化任何H实例）：50/k到52/k完整外环带的H²加全FF4的H²(S²)，大域46/k到54/k，初始probe路径支持在44/k内。数学费用/再入必须回到同一定义，不把不同草稿范数直接粘接。此为已派同一任务的接口明确，不是新route或数学接受；若几何类不适合，须先报告精确缺口再共同修改。
26-
27-以下为历史方向记录；与本段冲突的暂停/配额/阶段截止不控制本激活。
28-
--
374-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
375-
376:## Do not cite / superseded
377-
378-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
379-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
380-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
381-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

exec
/bin/bash -lc "rg -n '"'^#{1,3} '"' ../fact_graph/facts/affc6ad13adab66d.md ../fact_graph/facts/9c6765dbbdd8695f.md ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/edce6d1507222d53.md:10:## statement
../fact_graph/facts/edce6d1507222d53.md:11:# Physical source rigidity of the complete translation–rotation radiation matrix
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
../fact_graph/facts/9c6765dbbdd8695f.md:10:## statement
../fact_graph/facts/9c6765dbbdd8695f.md:11:# Generic original-wall conormal transversality excludes every exposed X competitor
../fact_graph/facts/9c6765dbbdd8695f.md:18:## Physical objects and shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:71:## Theorem
../fact_graph/facts/9c6765dbbdd8695f.md:115:## Scope and attribution
../fact_graph/facts/9c6765dbbdd8695f.md:133:## proof
../fact_graph/facts/9c6765dbbdd8695f.md:134:# Complete proof candidate: generic original-wall X exclusion
../fact_graph/facts/9c6765dbbdd8695f.md:160:## I. Entire original-wall rank argument, internally incorporated
../fact_graph/facts/9c6765dbbdd8695f.md:181:# Original-wall conormal shape evaluation has real rank two
../fact_graph/facts/9c6765dbbdd8695f.md:296:# Complete author proof: original-wall conormal evaluation
../fact_graph/facts/9c6765dbbdd8695f.md:302:## 0. Fixed outgoing inverse, regularity, and the exact inputs
../fact_graph/facts/9c6765dbbdd8695f.md:393:## 1. Actual shape derivative and the scalar material pullback
../fact_graph/facts/9c6765dbbdd8695f.md:472:## 2. Full Green kernel, transpose reciprocity, and the far-field kernel
../fact_graph/facts/9c6765dbbdd8695f.md:548:## 3. Smooth imaginary kernel and strict positivity at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:633:## 4. The actual off-diagonal singularity, with its error estimate
../fact_graph/facts/9c6765dbbdd8695f.md:837:## 5. Real annihilators and the punctured support space
../fact_graph/facts/9c6765dbbdd8695f.md:880:## 6. Finite Taylor order and the antipodal contradiction
../fact_graph/facts/9c6765dbbdd8695f.md:953:## 7. Two genuine supported directions and the exact conclusion
../fact_graph/facts/9c6765dbbdd8695f.md:997:## II. Uniform finite-norm material regularity and the physical conormal
../fact_graph/facts/9c6765dbbdd8695f.md:1005:### II.1. One fixed ambient neighborhood and the unchanged physical load
../fact_graph/facts/9c6765dbbdd8695f.md:1139:### II.2. Uniform collar estimate with the coefficient norms specified
../fact_graph/facts/9c6765dbbdd8695f.md:1269:### II.3. H4 differences, Fréchet remainder, and derivative continuity
../fact_graph/facts/9c6765dbbdd8695f.md:1369:### II.4. Correct physical normal factor and joint parameter regularity
../fact_graph/facts/9c6765dbbdd8695f.md:1448:### II.5. The usual smooth shape charts are covered
../fact_graph/facts/9c6765dbbdd8695f.md:1479:## III. A finite original-wall family and transversality on the whole wall
../fact_graph/facts/9c6765dbbdd8695f.md:1481:### III.1. Compactness selects a single finite family
../fact_graph/facts/9c6765dbbdd8695f.md:1565:### III.2. Equal-dimensional projection and the exact Sard step
../fact_graph/facts/9c6765dbbdd8695f.md:1673:### III.3. Density in every actual smooth shape neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:1709:### III.4. Openness in the full shape topology
../fact_graph/facts/9c6765dbbdd8695f.md:1743:## IV. Full original-pair consumer and the exact remaining alternatives
../fact_graph/facts/9c6765dbbdd8695f.md:1817:# Gate source-access appendix — original mathematical object unchanged
../fact_graph/facts/9c6765dbbdd8695f.md:1832:## Complete source access
../fact_graph/facts/9c6765dbbdd8695f.md:1869:# Exact source scope and access
../fact_graph/facts/9c6765dbbdd8695f.md:1875:## Steering, retrieval, and the three native predecessors
../fact_graph/facts/9c6765dbbdd8695f.md:1906:## Full rank module and advice status
../fact_graph/facts/9c6765dbbdd8695f.md:1932:## C054 primary historical proof and real review
../fact_graph/facts/9c6765dbbdd8695f.md:1965:## Taylor: exact local smooth-layer input
../fact_graph/facts/9c6765dbbdd8695f.md:1997:## EIJH: exact nonlimiting material-field scope
../fact_graph/facts/9c6765dbbdd8695f.md:2055:## Hirsch: projection, dimensions, and the printed formula
../fact_graph/facts/9c6765dbbdd8695f.md:2093:## Preservation, publication, and operational identity
../fact_graph/facts/9c6765dbbdd8695f.md:2132:# Complete proof
../fact_graph/facts/9c6765dbbdd8695f.md:2134:## 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2150:## 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2160:## 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2170:## 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2193:## 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2222:## 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2236:## 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2248:## 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2258:## 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2266:## 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2274:## 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2283:# Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2285:## 2. Actual analytic dependence for a fixed smooth obstacle
../fact_graph/facts/9c6765dbbdd8695f.md:2330:# Independent verification result
../fact_graph/facts/9c6765dbbdd8695f.md:2338:## Theorem and hypotheses
../fact_graph/facts/9c6765dbbdd8695f.md:2349:## Verdict and evidence
../fact_graph/facts/9c6765dbbdd8695f.md:2355:## Sequential audit
../fact_graph/facts/9c6765dbbdd8695f.md:2357:### 1. Fixed-domain foundation, Green kernel and source maps
../fact_graph/facts/9c6765dbbdd8695f.md:2365:### 2. Nonzero Poisson kernel at every wall point
../fact_graph/facts/9c6765dbbdd8695f.md:2373:### 3. Actual real rank-two control from centers in any exterior open set
../fact_graph/facts/9c6765dbbdd8695f.md:2381:### 4. Exact many-ball family and its full derivative
../fact_graph/facts/9c6765dbbdd8695f.md:2391:### 5. No new complex zeros in the complete collars of the added balls
../fact_graph/facts/9c6765dbbdd8695f.md:2401:### 6. Finite-dimensional transversality, including the old boundary
../fact_graph/facts/9c6765dbbdd8695f.md:2411:### 7. Stability under actual smooth ambient changes
../fact_graph/facts/9c6765dbbdd8695f.md:2420:### 8. Dense nowhere-analytic boundaries inside that physical neighborhood
../fact_graph/facts/9c6765dbbdd8695f.md:2429:### 9. Actual two-obstacle uniqueness criterion
../fact_graph/facts/9c6765dbbdd8695f.md:2439:### 10. Approximation near an arbitrary original obstacle and exact scope
../fact_graph/facts/9c6765dbbdd8695f.md:2448:### 11. Dependencies, antecedents and reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2455:### Appendix F: complete fixed-domain carrying proof
../fact_graph/facts/9c6765dbbdd8695f.md:2469:## External reference check
../fact_graph/facts/9c6765dbbdd8695f.md:2475:## Scope limitations
../fact_graph/facts/9c6765dbbdd8695f.md:2482:## Reproduction
../fact_graph/facts/9c6765dbbdd8695f.md:2490:## intuition
../fact_graph/facts/affc6ad13adab66d.md:10:## statement
../fact_graph/facts/affc6ad13adab66d.md:11:# Existing-channel finite net descent with compensated exposed charts
../fact_graph/facts/affc6ad13adab66d.md:28:## Fixed physical data and observation
../fact_graph/facts/affc6ad13adab66d.md:153:## Proposition: the complete finite construction
../fact_graph/facts/affc6ad13adab66d.md:276:## Exact obstruction and uncompleted part of H
../fact_graph/facts/affc6ad13adab66d.md:328:## proof
../fact_graph/facts/affc6ad13adab66d.md:329:# Complete proof of the scoped two-decrease physical proposition
../fact_graph/facts/affc6ad13adab66d.md:338:## 1. Fixed kernel bounds and a justified initial choice
../fact_graph/facts/affc6ad13adab66d.md:411:## 2. Complete periodic quadrature and the fixed initial feedback
../fact_graph/facts/affc6ad13adab66d.md:559:## 3. Two genuine positive-strength balancing controls
../fact_graph/facts/affc6ad13adab66d.md:632:## 4. The complete leading residual and its nonvanishing
../fact_graph/facts/affc6ad13adab66d.md:682:## 5. Uniform source zeros without a free feedback update
../fact_graph/facts/affc6ad13adab66d.md:763:## 6. One physical radius corridor and uniform same-root transfer
../fact_graph/facts/affc6ad13adab66d.md:904:## 7. The one positive scale, net decreases and actual chart costs
../fact_graph/facts/affc6ad13adab66d.md:1017:## 8. Finite complete geometry, inverse and regraph ledger
../fact_graph/facts/affc6ad13adab66d.md:1198:## 9. Full-X separating functional and the exact limited obstruction
../fact_graph/facts/affc6ad13adab66d.md:1258:## 10. Reentry audit and the first remaining arrow
../fact_graph/facts/affc6ad13adab66d.md:1321:## intuition

exec
/bin/bash -lc "sed -n '1,200p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: be009316fe50f7a8
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [edce6d1507222d53, c9b870abbc056ca4, 536348d713ad1b11, c20a00c4648e849b]
glossary_introduces: {}
external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
---

## statement
# Same-body toroidal physical approximation and actual conormal zeros

Worker stage11r2b, continuation round32, 2026-10-22.
execution_backend: PHAROS. **AUTHOR_UNVERIFIED.** This is one complete
author proposition. No fact_submit, gate, independent acceptance, or
original equal-far-field pair is claimed.

## Objects fixed before the accuracy is chosen

Fix k>0 and d in S², and retain the sole incident field
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3), e3=d. A legal CB material is a nonempty bounded open set
with path-connected material, connected compact embedded one-sided C∞
complete boundary, and connected own exterior. Write U_D=p+s_D for its
actual sound-soft total field. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

In these coordinates put ρ(x)=sqrt(x1²+x2²), R0=32/k, a=8/k, and

    B={(ρ-R0)²+x3²<a²},        x0=R0 e1.

The actual field U_B has a positive complete inward analytic collar;
fix one width ε_B>0, reduced below the tubular radius of ∂B. Fix
δ=min(ε_B/4,1/(2k)), b=a-δ, and

    C={(ρ-R0)²+x3²<b²},        Ω=B\closure(C).

The complete continuation W of U_B is defined on all of
G_C=R³\closure(C). It is not assumed to extend through the deep
material of C. Set Γ_C=∂C, V=U_C, and g=W|Γ_C. Let P_C be the full
outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
P_y(x), so W=V+P_Cg. For outgoing v, v^∞ denotes its ordinary far field,
namely its FF4 coefficient divided by 4π.

Fix the complete real collar

    K={x:dist(x,∂B)≤δ/4}.

Before choosing any quadrature, choose η>0 so that the full Poisson
kernel and V extend boundedly and single-valuedly to the complex
2η-neighborhood of K, including one source tangential derivative.
The proof constructs such an η from the fixed separation from Γ_C.
Put O_η={z in C³:dist(z,K)<η} and X=H∞(O_η), with sup norm.
For an outgoing v put

    ||v||_Y=max(||v||_X,4π||v^∞||_C0(S²)).

Differences of total fields are outgoing and are measured in Y.
For a complex function of two real chart variables, the C¹ norm below
is the maximum of its sup norm and the sup of the Euclidean operator
norm of its real derivative.
All of B,C,δ,K,η,X and the original k,d,p are fixed as the requested
accuracy changes. In particular this norm contains a fixed positive
complex neighborhood of the entire real observation collar.

Let z1 be the first positive zero of the spherical Bessel function j1,
R=z1/k, and K0=B_R(x0). This closed reference cavity fits inside C
with more than 2/k clearance. Its complete k² Dirichlet kernel is
three dimensional, with real L²(K0)-orthonormal basis

    φ_j(x0+rω)=N j1(kr)Y_j(ω),
    Y_j(ω)=sqrt(3/(4π)) ω_j,  j=1,2,3,
    q0=N k j1'(z1)<0.

Here q0 is a cavity normalization constant, not the actual material
conormal. Each φ_j is extended by zero outside K0.

## Candidate proposition

For every ε>0 there is a finite physical channel design and h_ε>0 such
that, for every 0<h<h_ε, one and the same actual legal CB material D_h
has all the following properties.

1. **Physical complete approximation.** closure(D_h) is contained in B,
   dist(closure(D_h),∂B)≥δ, and B\closure(D_h) is connected. The
   complete original-plane field satisfies

       ||U_Dh-W||_Y<ε.                                      (S1)

   Thus the entire wall residual is small, as is the full complex
   FF4 difference F_Dh-F_B. This is not a free-density or finite-mode
   approximation. B is a fixed genus-one observer, outside the known
   spherical/ellipsoidal graph classes used by c9/536/c20.

2. **Only one degree-one cavity and its required finite routes.**
   Choose finite distinct inner directions ξ_p and physical outer
   points y_p in Γ_C. In z=kx coordinates join kx0+z1ξ_p to ky_p
   by disjoint smooth embedded curves of lengths ℓ_p, straight and
   normal near both ends, with interiors in k(C\closure(K0)). Drill radii

       r_p(h)=ℓ_p h(1+β_p h)

   in dimensionless coordinates, round the corners at dimensionless
   width h²/100, and use only six protected real cavity-wall controls
   u in R⁶. Their actual root u_h is O(h³). The complete boundary has
   genus m when there are m routes. Every channel is present with
   positive radius and the full complement is retained.

3. **Actual rank-two zeros on this D_h.** Put

       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),

   where ν_Dh points from material into its own fluid and μ² is the
   first Dirichlet eigenvalue of the unit disk. The design protects
   two spherical patches about x0±R e3 from every mouth and tuning
   support. There are r_m in (0,1/4) and ρ_m in (1/2,3/2), independent
   of h at this finite design, such that in the charts

       Ψ_±(s)=x0+R(s1,s2,±sqrt(1-|s|²)),  |s|≤2r_m,
       a_m=-q0 ρ_m sqrt(3/(4π))>0,

   one has

       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)

   For h small enough that the error in (S2) is ≤a_m r_m/16,
   each chart contains exactly one zero in |s|≤r_m, located in
   |s|<r_m/4. Its real derivative has smallest singular value
   at least a_m/(2t_h) in s coordinates. On the annulus
   r_m/2≤|s|≤r_m,

       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
       ∂_θ arg q_h(Ψ_±(r cosθ,r sinθ))≥1/2.                (S3)

   The second formula means the derivative of a local argument;
   its integral around a circle is 2π. No global single-valued angle
   on an annulus is asserted. These are actual U_Dh zeros and phase
   margins, not zeros transferred from the different π/k body of 710.

4. **The quantitative information actually supplied.** For the fixed
   finite design there are positive constants c_m,C_m,h_geo,m and a
   nonnegative modulus e_mass,m(h)→0, defined from its actual complete
   aperture traces. There are nonnegative error functions E_m(h)→0
   and e_c,m(h)→0, and a nonnegative quadrature bias Q_m that can
   first be made arbitrarily small, such that

       ||U_Dh-W||_Y≤Q_m+E_m(h),
       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)

   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
   at least c_m h/k, the rounding scale is h²/(100k), and a complete
   normal tubular radius of ∂D_h is at least c_m h²/k. The outer
   gap is at least δ, and the protected chart radius is Rr_m.
   To obtain (S1)–(S3), first choose Q_m<ε/2, then choose the same
   positive h to satisfy E_m(h)<ε/2, the right side of (S4) less
   than a_m r_m/16, and h<h_geo,m. These finitely many eventual
   conditions have a common positive interval.

No rate for e_mass,m relative to h² is claimed. The finite design,
its route clearances, β bounds, six-control inverse, r_m and constants
may depend on ε. There is no uniform residual/reach, residual/safe-step,
M/real-wall-residual, or changing-body physical-response budget. In
particular this proposition does not authorize a zero-wall iteration,
assert a second exact zero wall, or establish a distinct original CB pair.

## Proof status and provenance

P.md is the complete proof attempt. All new claims are internal to that
one object and are not promoted to verified predecessors. The fixed
outgoing source conventions cite native edce6d1507222d53, part 1.
The n35 target-adapted construction and n36 collar analysis are credited
as author methods and reconstructed, including the receiver conjugation
correction. The actual one-port zeros of native 710f3a7e2925744b are
not an input to (S2). The accepted uniqueness classes are used only to
state their topological nonapplicability, never to infer existence of a
counterpair. External boundary analyticity and its precise reading scope
are recorded in SOURCE_READINGS.md.

## proof
# Complete author proof attempt

execution_backend: PHAROS. stage11r2b, round32.
**AUTHOR_UNVERIFIED.** Definitions and quantifiers are in S.md. All
arguments below belong to this one candidate, not to separately
accepted lemmas. No gate is authorized in this task.

## 1. The actual target domain and its fixed observation norm

The meridional section of B is a disk of radius a=8/k centered at
(R0,0), R0=32/k, separated from the rotation axis. This gives a bounded
connected solid torus with analytic embedded boundary. Its complement
is connected: the complement of that disk in the meridional half-plane
is connected to infinity, and rotation joins its meridional copies.
The same statements hold for C with radius b=a-δ.

The only external analytic-boundary input is the following scalar
specialization of Morrey's boundary regularity theorem: a C∞ solution
of a second-order uniformly elliptic linear equation with real analytic
coefficients and real analytic Dirichlet data on an analytic boundary

codex
I’m checking the four cited facts against the steps that use them, particularly the conormal remainder and the Poisson-column estimates. Those estimates determine whether the passive term has the claimed finite limit.
exec
/bin/bash -lc "sed -n '1,152p' ../fact_graph/facts/affc6ad13adab66d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: affc6ad13adab66d
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2a
predecessors: [be009316fe50f7a8, 0344a2af43a272ae, 9c6765dbbdd8695f]
glossary_introduces: {}
external_refs: []
---

## statement
# Existing-channel finite net descent with compensated exposed charts

execution_backend: PHAROS. Worker stage11r2a, continuation R23.
This is one complete scoped proposition submitted for native verification.
Its scope is two finite physical decreases with their complete costs and
the stated restricted-continuation floor. It is not the full H theorem
or the original exact equal-far-field theorem. The frozen R22 source
is preserved separately; its author status is not a premise.

The only mathematical predecessors used are accepted facts
be009316fe50f7a8 and 0344a2af43a272ae. The finite-family continuity
statement of accepted 9c6765dbbdd8695f is used only at its stated C1
scope. All new arguments, including the R19-type lattice calculation,
are internal to this manuscript. R19, R20, R21 and the advice cards are
not predecessors. Historical AUTHOR headings in native copies do not
change the native status of those three accepted facts.

## Fixed physical data and observation

Fix k>0 and d in S² first, and retain only p(x)=exp(ik d.x), with
coefficient one. A legal material is nonempty, bounded and path
connected, has complete connected compact embedded one-sided C∞
boundary, and has connected own exterior. For such a material E,
U_E is its actual complete sound-soft total field for this p.
Thus G_E=R³\closure(E), U_E=p+s_E solves (Δ+k²)U_E=0 on G_E,
U_E|∂E=0, and s_E is outgoing, meaning
(∂r-ik)s_E=o(r^-1) uniformly in direction as r→∞.
For outgoing v, its FF4 coefficient F_v is defined by
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2).

Choose the be009 orthonormal coordinates with e3=d. Put R0=32/k,
a=8/k and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
Choose the accepted complete inward continuation width ε_B and set
δ=min(ε_B/4,1/(2k)), b=a-δ,
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, Γ=∂C.
Write W for the actual continuation of U_B to all G_C, V=U_C,
g=W|Γ, q_C=∂ν_C V, and P for the full exterior Poisson operator
on C, with physical-area kernel P_y. Thus W=V+Pg.
The material normal points into the fluid. Put
K_y(x)=∂ν_C,x P_y(x) for x≠y on Γ.

Use exactly the master real Hilbert observation space

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 ||v||_X²=||v||_H²({50/k<|x|<52/k})²+||F_v||_H²(S²)².

The analogous Y_plus uses 46/k<|x|<54/k and the identical full FF4
term. We identify an outgoing field with this pair when writing a
norm or inner product. All physical paths below are supported inside
|x|<44/k. No deep or complex continuation is required by these norms.

Parameterize Γ by
Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J(θ)=b(R0+b cosθ). The actual analytic g depends only on θ.
Set f=(Re g,Im g,cosφ), H0=(Pf1,Pf2,Pf3), c0=(1,i,0)^T,
F0=H0^∞, G0=F0*F0 and E0=||F0 c0||_L²(S²)².
Superscript ∞ denotes ordinary far field, so FF4 is 4π times it.

For any real three-column source map H, write
F=H^∞, G=F*F, b_load=4πF(-d), and
ρ(H)=-Im(c0* b_load)/(k||F c0||²).
The full G, its cross terms and all three equations are retained.

The H² norm on a real open subset of R³ is the square root of the
sum of the L² norms squared of all weak partial derivatives through
order two. On S² use the sum of the L² norms squared of the function
and its covariant derivatives of orders one and two. All surface
integrals use physical area, and S² has ordinary area 4π. The complex
inner product of X is conjugate-linear in its first entry; its real
part defines the real Hilbert structure. Column norms are induced
operator norms from Euclidean C³. Finite-dimensional matrix norms
are induced Euclidean norms. C^j uses covariant derivatives on a
fixed surface or ordinary derivatives in the specified finite charts.
For compactly supported ambient maps, all C^j map bounds are on the
fixed ball |x|≤44/k, and their displacement is zero outside that ball.
O(s^a) means a bound C s^a for all sufficiently large even n, with
C independent of n and of τ in the stated compact interval. The
fixed k,d,housing and initial θ_* may enter C. After n and its finite
routes have been fixed, constants may additionally depend on that
design. No uniformity across these designs is asserted.

Here are the physical objects used in the proposition. Put x0=R0e1,
R=z1/k and K0={x:|x-x0|<R}, where z1 is the first positive zero of
j1(z)=(sin z-z cos z)/z². Choose N>0 so that the three real functions
φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j are L²(K0)-orthonormal, and
extend them by zero outside K0. Put q0=Nk j1'(z1)<0.
Let μ² be the lowest Dirichlet eigenvalue of the unit disk, and let
ψ1 be its positive L²-normalized eigenfunction. On the disk trace
energy space, D0 is the full square-root Dirichlet Laplacian and
Λ_half is the positive DtN of the zero-extended trace in a half-space.
Explicitly that space is the completion of smooth compactly supported
disk traces in the norm squared
Σ_j sqrt(λ_j)|〈f,ψ_j〉|²+∫R²|ξ||Fourier(E_zero f)(ξ)|²dξ,
where (λ_j,ψ_j) are all real orthonormal Dirichlet eigenpairs and E_zero f
denotes zero extension. The Fourier transform has unitary factor
(2π)^-1 in two dimensions.
Define A_in=〈(D0+Λ_half)^-1 1,ψ1〉 and
γ=-2μA_in²q0/k³>0, with real bilinear energy duality in this formula.

For each final nonzero row r_p, put ξ_p=r_p/|r_p| and choose disjoint
smooth dimensionless routes γ_p from kx0+z1ξ_p to ky_p, of length
ℓ_p>0, straight and normal at both walls. The proposition proves
that they can be chosen with positive mutual and unintended-wall
clearances. To remove ambiguity, γ is the positive cell constant;
γ_p is the indexed route. The rounded domain is the positive set
of m_(h²/100)(G_in,G_C,G_1,...,G_m), where
G_in=(|z-kx0|²-z1²)/(2z1), G_C is the material-positive torus defining
function, G_p=(dist(z,γ_p)²-r_p(h,τ)²)/(2r_p(h,τ)) in its fixed
tube neighborhood, and the smooth fixed extensions are those of
fact_id be009316fe50f7a8. Here the unindexed r_p is a row vector;
r_p(h,τ) is a scalar radius. The function m_ε is min convolved with
a fixed even nonnegative product probability density supported in
(-ε,ε) in each coordinate. The rounded material in physical
coordinates is subsequently mapped by T_u, the same six-control
ambient map as in that fact. More explicitly, with
Y_cav(ω)=sqrt(3/(4π))ω, a Frobenius-orthonormal basis (T_a) of
real symmetric 3-by-3 matrices, a nonnegative cutoff χ on an open
cavity patch missing all mouths, and a fixed radial cutoff χ_rad,
put f_u(ω)=χ(ω)Σ_(a=1)^6u_aY_cav(ω)^TT_aY_cav(ω) and
T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω. Extend by the identity outside
the patch collar. Thus u is a real six-component vector.

For the full outgoing weak problem truncate at |x|=45/k. On the
zero-material H¹ space V_(h,β) of the untuned rounded domain use
the moments ℓ_j(v)=∫K0 φ_jv and their common nullspace W_(h,β).
Pull back by T_u and use the bilinear form
B_u(v,w)=∫(A_u∇v·∇w-k²J_uv w)-〈Λ_(45/k)Tr v,Tr w〉,
where J_u=det DT_u and A_u=J_uDT_u^-1DT_u^-T; Λ_(45/k) is the full
outgoing DtN on that sphere. Let w_j∈φ_j+W_(h,β) solve
B_u(w_j,t)=0 for all t∈W_(h,β), and set Z_ij=B_u(w_i,w_j).
These definitions retain the full infinite complement. The real
six-root equation in the conclusion means equality of all six
independent entries of this symmetric Z's real part. The physical
lifts are w_j∘T_u^-1. Their far-field columns are F_h, their full
Gram is G_h=F_h*F_h, and their original-plane load is
b_h=4πF_h(-d). The complementary field v_h is the solution on
W_(h,β) driven by 〈∂rp-Λ_(45/k)p,Tr t〉. The total physical field
is w^phys α_h+v_h^phys with Zα_h=b_h; it is not a field obtained by
discarding the complementary source. All these objects are at the
same (h,β,u) when used together.


exec
/bin/bash -lc "sed -n '1,132p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 9c6765dbbdd8695f
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [2c98210dc59fde04, edce6d1507222d53, e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "TaylorDtNCurrent", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "cited_for": "Chapter 2, section 2.2, equations (2.2.1)-(2.2.9): smooth local layer orders and parametrix method. Exterior Helmholtz signs, resonance retention, and pointwise remainder are derived internally.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Taylor_DtN_current.txt", "pdf_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf"}, {"key": "EIJH2020", "authors": ["Paul Escapil-Inchauspé", "Carlos Jerez-Hanckes"], "title": "Shape differentiability of Helmholtz scattering problems via explicit shape calculus", "arxiv": "2011.10344v1", "year": 2020, "cited_for": "Theorem 3 first material-solution row, beta=0 and r=q=k_source=3; section 5.1 and section 6.1. Theorem 13 (20),(26) corroborates scalar normal transport. The needed C6-to-H4 regularity and actual normal factor are proved internally; Cauchy-data row and limiting indices are not used.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/2011.10344v1.txt", "pdf_sha256": "963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "theorem_search": "Specific native query returned unrelated neighboring results; direct exact-primary fallback read; no returned unrelated result adopted.", "url": "https://arxiv.org/abs/2011.10344v1"}, {"key": "Hirsch1976", "authors": ["Morris W. Hirsch"], "title": "Differential Topology", "year": 1976, "cited_for": "Chapter 3 Theorem 1.3 p69 and Theorem 2.7 proof pp79-80; equal-dimensional projection. The needed C1 Sard case is also proved internally, and the p79 printed general-dimension ambiguity is recorded.", "full_local_pdf": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.pdf", "full_local_text": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCES/primary/Hirsch_Differential_Topology_1976_stanford.txt", "pdf_sha256": "3d4722b4ec81eafcd8298b1bc36544e5737206695b681227e2ca784d3a82bd4e", "source_access_appendix": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11b/results/launch-20261021/X_GENERIC_ORIGINAL_WALL_GATE/SOURCE_ACCESS_APPENDIX.md", "url": "https://math.stanford.edu/~ralph/math215b/Hirsch.pdf"}]
---

## statement
# Generic original-wall conormal transversality excludes every exposed X competitor

execution_backend: PHAROS. Author: stage11b, continuation round14.
Status: AUTHOR_UNVERIFIED. This is one complete theorem candidate, with
the entire original-wall rank proof included internally in P.md. No
fact_submit is authorized or made in this round.

## Physical objects and shape topology

Fix any real wavenumber \(k>0\) and direction \(d\in\mathbb S^2\), before
choosing obstacles. The sole physical incident field is
\[
 p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. A legal CB obstacle is a nonempty bounded
open set \(D\subset\mathbb R^3\) whose material is path connected,
whose complete boundary \(\Gamma_D=\partial D\) is connected, compact,
smoothly embedded, one-sided, and \(C^\infty\), and whose complete own
exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected.
One-sided means that locally the material and exterior occupy the two
sides of one embedded graph. No restriction on handles, convexity,
analyticity, or real-frequency interior eigenvalues is imposed.

Let \(U_D=p+s_D\) be the actual sound-soft total field on all of \(G_D\):
\[
 (\Delta+k^2)U_D=0,\qquad U_D|_{\Gamma_D}=0,
 \qquad s_D\text{ is outgoing}.
\]
The outgoing condition is
\(\partial_r s_D-ik s_D=o(r^{-1})\), uniformly in direction.
Use the complete complex FF4 normalization
\[
 s_D(r\omega)=\frac{e^{ikr}}{4\pi r}F_D(\omega;d,k)+O(r^{-2}),
 \qquad\omega\in\mathbb S^2.
\]
Let \(\nu_D\) point from material into exterior, and define the actual
fluid-side conormal
\[
 q_D=\partial_{\nu_D}U_D:\Gamma_D\longrightarrow\mathbb C
          \simeq\mathbb R^2.
\]
Smoothness here is up to the complete wall.

Fix any ambient-isotopy class \(\mathscr C\) of legal smooth CB
obstacles. Equip it with the actual \(C^\infty\) shape topology:
the topology of smooth embeddings of the compact complete wall, modulo
smooth reparameterization and with the material side retained. A local
chart at \(D\) consists of real smooth normal graphs
\(y\mapsto y+f(y)\nu_D(y)\), realized by compactly supported ambient
diffeomorphisms. Its topology is generated by all finite \(C^j\)
seminorms of \(f\). The relative \(C^m\) shape topology below uses the
same charts and the \(C^m\) norm, but still only smooth obstacles.

Transversality \(q_D\pitchfork0\) means that, at every point
\(y\in\Gamma_D\) with \(q_D(y)=0\), the real linear map
\[
 D_{\Gamma_D}q_D(y):T_y\Gamma_D\longrightarrow\mathbb R^2
\]
is onto. A function without zeros is transverse by this definition.

## Theorem

The set
\[
 \mathscr T=\{D\in\mathscr C:q_D\pitchfork0\}
\]
is open and dense in the \(C^\infty\) shape topology. In fact, it is
open and dense in the relative \(C^m\) shape topology on smooth
obstacles for every integer \(m\ge6\).

Every \(D\in\mathscr T\) has a finite, possibly empty, conormal zero
set \(q_D^{-1}(0)\). For any legal CB obstacle \(B\), with no
restriction on its ambient-isotopy class, size, response, or distance
from a reference, the equality
\[
 F_B(\omega;d,k)=F_D(\omega;d,k)
       \quad\text{for every }\omega\in\mathbb S^2
\]
implies that one of the following holds:
\[
 B=D,\qquad \overline B\Subset D,\qquad
                 \overline D\Subset B.
\]
Here \(\Subset\) means compact containment in the indicated open
set. In particular every different equal-data competitor in the exposed
X branch of native fact e069ec44db95bf21 is excluded.

The whole original-wall rank input and the requisite shape regularity
are proved internally. More specifically, for a fixed \(D\), a fixed
compact ambient support inside a sufficiently large outer sphere, and
smooth real maps \(\Phi=I+V\) sufficiently small in \(C^6\), the
scalar pullback
\[
 \mathcal Q_D(V)(y)=q_{\Phi(D)}(\Phi(y))
\]
depends continuously on \(V\) in \(C^1(\Gamma_D)\). On the corresponding
open \(C^6\) displacement ball it has a continuously Fréchet
differentiable extension obtained from the fixed-domain weak problem.
For every finite smooth ambient family this gives joint \(C^1\)
regularity in parameters and wall position. The proof first establishes
this extension in a fixed complete wall collar in \(H^4\), and then
takes the correct physical normal trace. It does not infer strong wall
continuity from physical zero-extension \(H^1\) convergence.

## Scope and attribution

This theorem does not exclude either strict nesting orientation. It
asserts neither generic full uniqueness nor universal X exclusion, and
constructs no deformation that preserves a measured far field. The
physical incident plane remains fixed along the approximating shapes;
their far fields are allowed to change.

The only direct native predecessors are 2c98210dc59fde04 part 1 (actual
finite wall jet), edce6d1507222d53 part 1 (complete outgoing Green/FF4
pairing), and e069ec44db95bf21 (the exhaustive original-pair entrance
and its actual zero circles). The unverified stage11n round22 rank
packet, GM 592ef5583cc08207, is incorporated with its entire proof,
not cited as an accepted predecessor. Its strategy credit to sub57,
C054's point-Poisson and complete inverse mechanisms, and the standard
finite-dimensional transversality method are retained. No worldwide
novelty claim is made. General N, X, CB, and SC uniqueness remain open.


exec
/bin/bash -lc "sed -n '1,125p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc "sed -n '193,340p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
is connected: the complement of that disk in the meridional half-plane
is connected to infinity, and rotation joins its meridional copies.
The same statements hold for C with radius b=a-δ.

The only external analytic-boundary input is the following scalar
specialization of Morrey's boundary regularity theorem: a C∞ solution
of a second-order uniformly elliptic linear equation with real analytic
coefficients and real analytic Dirichlet data on an analytic boundary
piece is real analytic through that piece. The result is grounded by
Ma, Qian, Wu, Zhang, *Symmetry of hypersurfaces with symmetric boundary*,
arXiv:2211.06836v2, Theorem 4.6 and its Definitions 4.4–4.5; its primary
linear proof is Morrey, *Multiple Integrals in the Calculus of
Variations*, §6.6, particularly (6.6.24)–(6.6.40).

Here one applies it separately to Re U_B and Im U_B. Smooth up-to-wall
regularity is the complete exterior Dirichlet regularity in native
edce6d1507222d53, part 1. The operator -Δ-k² has positive principal
symbol |ξ|², unchanged in definiteness by analytic flattening. The
boundary value is the analytic function zero. The scalar Dirichlet
complementing condition follows directly: the decaying principal
half-space mode c exp(-|ξ|t) with zero boundary trace has c=0. In
Morrey's proof the localized tangential estimates (6.6.28)–(6.6.32)
give factorial derivative bounds; solving the elliptic equation for
the highest normal derivative and the induction (6.6.36)–(6.6.40)
give the same bounds for all normal derivatives. The convergent Taylor
series is the extension, and the equation continues by analyticity.
This invocation is qualitative; it supplies no numerical collar width.

Compactness of ∂B gives a finite covering and a common ε_B>0. Shrink
the boundary neighborhoods to tubular charts. Intersections can be
taken to meet the exterior side; there both local extensions equal
U_B. Analytic uniqueness glues the extensions in their overlaps. Thus
there is one single-valued W on G_B together with the full inward
collar of width ε_B. The chosen δ is less than ε_B/2. The part of
G_C not already in G_B is exactly that thin toroidal layer. Therefore
W is defined on **all** G_C. No continuation into K0 or the other
deep material of C is used anywhere in this proof.

The coordinates on Ω are

 X(θ,φ,t)=((R0+(a-t)cosθ)cosφ,
          (R0+(a-t)cosθ)sinφ,(a-t)sinθ),  0<t<δ.

They are orthogonal, |X_t|=1, and their volume factor is
J_t=(a-t)(R0+(a-t)cosθ). Since δ<1/k,

 J_min/J_max ≥ ((a-δ)(R0-a))/(a(R0+a)) ≥21/40.

Applying the one-dimensional Dirichlet inequality to t-slices of
smooth compactly supported u, then using H¹_0 density, gives

 ∫_Ω|∇u|² ≥ (21/40)π²δ^-2 ∫_Ω|u|² > k²∫_Ω|u|².          (1.1)

Tangential energy has only been dropped as a nonnegative term; no
angular mode is omitted. This proves nonresonance of the full layer.

Let P=P_C and V=U_C. Exterior uniqueness implies W=V+Pg, g=W|Γ_C,
because W-V is outgoing and has trace g. The actual source/radiation
normalizations are those of native edce6d1507222d53, part 1. Here is
a construction of the required fixed analytic kernel bounds that
does not use a spherical expansion of this housing. Let
Φ_k(z)=exp(ik sqrt(z·z))/(4π sqrt(z·z)), with the positive real square
root on positive real arguments. For real x off C, the Dirichlet
Green function, as a function of y, is

 G_C(x,y)=Φ_k(x-y)-E_C[Φ_k(x-·)|Γ_C](y),
 P_y(x)=∂_{ν_C,y}G_C(x,y).                                 (1.2)

The full fixed exterior solver E_C is bounded in the usual Sobolev
Dirichlet spaces, by the fixed outgoing inverse and boundary elliptic
estimates; an elementary construction of that inverse is also given
in §4 below. The sign in (1.2) follows from (Δ+k²)Φ_k=-δ and the
normal pointing from material into exterior. Green's formula then
gives Pf=∫_ΓC P_y f(y)dS_y.

The real K is at distance at least 3δ/4 from Γ_C. For z within a
sufficiently small fixed complex neighborhood of K, and y in Γ_C,
Re((z-y)·(z-y))>0 uniformly. The above square-root branch, Φ_k(z-y),
and all required y derivatives are holomorphic in z and bounded.
Apply the fixed linear solver and its DtN to this boundary function:

 P_y(z)=∂_{ν_y}Φ_k(z-y)-Λ_C[Φ_k(z-·)|Γ_C](y).               (1.3)

For a fixed sufficiently high Sobolev index, its trace estimates and
Sobolev embedding bound the right side and one tangential y derivative
uniformly. A bounded complex-linear map preserves Banach-valued
holomorphy, so this constructs the single-valued holomorphic extension,
not merely a real-analytic germ. Choose η with the same bounds on
O_{2η}. Define finite constants

 K_X,0=sup_y ||P_y||_X,
 K_X,1=sup_y ||∇_ΓC,y P_y||_X.                             (1.4)

The same fixed exterior solution followed by its complete far-field
map gives y→P_y^∞ in C¹(Γ_C;C⁰(S²)). One direct way to see the
uniform angular bound is to use Green's formula on one fixed outer
sphere, where the far-field kernel is an exponential exp(-ikθ·x)
and its normal derivative. The traces there are smooth in y, and
the sphere is compact. No angular truncation occurs. Put

 K_Y,j=max(K_X,j,4π K_∞,j),  j=0,1,

where K_∞,j are these complete far-field bounds. Thus P maps finite
trace measures into Y, and its kernel is Lipschitz in the source point
for that norm. As V=p-P(p|Γ_C), it has the same fixed holomorphic
extension. So does W=V+Pg. This proves the observation-domain and
bounded-norm assertions before any m or h is selected.

On a smaller fixed complex tube, Cauchy's formula additionally
controls every fixed real derivative on the entire real collar and
on ∂B by its X norm. The width and constants are fixed housing data.
They are not radii of analytic continuation through the drilled wall.

## 2. Actual three-profile data, real Gram and passive compatibility

Both W and V are invariant under rotations about the d-axis: rotating
their complete problems leaves B or C and p unchanged, and uniqueness
identifies the rotated fields. In particular g is axisymmetric.

Suppose Re g and Im g were linearly dependent over R. There would be
a phase χ for which Im(e^-iχ g)=0. That imaginary part of W has zero
trace on both walls of Ω. Equation (1.1) makes it zero in Ω, and
unique continuation on the connected G_C makes it zero in G_B. But
along x=td its imaginary part is sin(kt-χ)+O(t^-1). Taking a sequence
on which the sine equals one is a contradiction. This includes the
possibility g=0. Thus f1=Re g and f2=Im g are independent.

Choose the third real profile

 f3(y)=y1/sqrt(y1²+y2²) on Γ_C.

It is smooth, analytic, nonzero and has azimuthal modes ±1, whereas
f1,f2 have azimuthal mode zero. They are real-linearly independent.
Set H_j^0=Pf_j, F_j^0=(Pf_j)^∞, G^0=(F^0)*F^0, and
b_j^0=4πF_j^0(-d). Complex field spaces use the Hermitian L² far-field
inner product; all finite matrix norms below are operator norms.

The Gram is real symmetric on **any** fixed real housing for real
profiles. To prove this here, exterior reciprocity gives
∫f_i Λ_C f_j=∫f_j Λ_C f_i, with bilinear duality. The complete
conjugated Green identity gives

 ∫_ΓC(f_i Λ_C f_j-f_j conjugate(Λ_C f_i))
                    =2ik∫_S² conjugate(F_i^0)F_j^0.

Its left side is twice i times the real number
Im∫f_iΛ_Cf_j. Thus every entry of G^0 is real. Far-field vanishing
for P(∑z_j f_j) forces that entire outgoing field to vanish by Rellich

exec
/bin/bash -lc "sed -n '153,327p' ../fact_graph/facts/affc6ad13adab66d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Proposition: the complete finite construction

Choose, before the grid and geometry are frozen, a point θ_* such that

 Im(conjugate(g(θ_*))g'(θ_*))≠0,
 g(θ_*+π)≠0.                                             (S1)

The proof establishes that such a point exists; the second condition
is not inferred from the first. Put y_*=Y(θ_*,0).
For a sufficiently large even integer n≥8, let s=2π/n and use the
unchanged positive product periodic rule with nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1, and raw rows v_ij=s²J(θ_i)f(θ_i,φ_j).
Make a real perturbation of total size at most s^8, writing r_ij
for the perturbed rows, so all directions are distinct and all
first and third coordinates are nonzero.
Let p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1),
p+=(0,0) and p-=(-1,0).

Replace the one existing p0 row, as in 0344, by its nonzero horizontal
feedback row (Re ζ,Im ζ,0) at y_*. Set e_src=s³/k.
The initial ζ solves the complete passive feedback equation.
It is chosen only once. There are exactly m=n² physical channels;
the original far p0 endpoint has no channel thereafter.

There is a smooth real path, defined on a neighborhood of [0,1],
which changes only three existing whole-row strengths:

 σ_w(τ)=1+τ,
 σ_+(τ)=1+x_+(τ),  σ_-(τ)=1+x_-(τ),
 |x_+(τ)|+|x_-(τ)|≤C s²,  x_+(0)=x_-(0)=0.              (S2)

All other strengths, including that of ζ, equal one. Every multiplier
is positive. Endpoints and all row directions stay fixed.
For these full columns H_τ let ρ_τ=ρ(H_τ). The two balancing variables
solve the exact two-real equation

 q_C(y_*)/ρ_τ+
 Σ_(p≠feedback) σ_p(τ)(r_p1+i r_p2)K_y_p(y_*)
             =-ζ/(2π e_src³).                           (S3)

No complex row is reselected and no free feedback equation is invoked
after the initial design. The scalar multipliers in (S2) are the
actual extra source controls used to maintain (S3).

Let c_τ=ρ_τ c0. The full real symmetric interpolation matrix A_τ
specified in P satisfies

 (A_τ-ikG_τ)c_τ=b_load,τ,
 G_τ≥λ_min(G0)I/2, 3/4<ρ_τ<5/4.                         (S4)

All six entries of A_τ are implemented by the same six cavity controls.
They are not unused controls after another retuning.

Define y_bar=Y(θ_*+π,π), f_bar=f(θ_*+π,π),
D=J(θ_*+π)P_y_bar f_bar^T, and

 r_D=[-Im(c0* b_D)-2k Re〈F0c0,F_Dc0〉]/(kE0),
 L=Dc0+r_D Pg, b_D=4πD^∞(-d), F_D=D^∞.                  (S5)

Here r_D is real. The candidate proves L≠0 in X and, uniformly in
τ∈[0,1],

 R_src(τ):=Pg-ρ_τ H_τc0=(1-τ)s²L+O_Y_plus(s³).          (S6)

This is the COMPLETE original finite-source residual, including raw
quadrature, real-row perturbation, removed row, fixed feedback row,
passive rescaling and the third column. The raw periodic quadrature
error is O(s^4), proved for the actual source kernel without an
assumed analytic strip.

The complete source conormal
q_src,τ=q_C+ρ_τΣ_p σ_p(r_p1+i r_p2)K_y_p
has exposed transverse zeros of opposite index throughout the path.
On its positive-index moving chart Ψ_τ, constants independent of n
give, after reducing a fixed κ>0,

 r_s=κs³,   c s²≤λ_τ≤C s²,
 ||D(q_src,τ∘Ψ_τ)-λ_τI||≤λ_τ/32 on |z|≤2r_s.           (S7)

These charts stay in a preassigned source-free pair of surface
neighborhoods of size O(e_src), with room for the whole center path.
They are not claimed to remain in the initial tiny chart.

There is one finite set of actual routes, with all its original
rounding included, and one strictly positive h_* such that the
literal radius family

 r_p(h_*,τ)=ℓ_p h_*[1+h_*β_p(τ)],
β_p(τ)=β_p(0)+μ^-1 log σ_p(τ),
β_p(0)=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]),             (S8)

together with the SAME six real roots
Re Z(h_*,β(τ),u_h(τ))=t_*² A_τ,
t_*=h_*³exp(-μ/h_*),
gives a smooth path D_τ of actual legal materials. In (S8) radii are
dimensionless; physical radii are divided by k.
The rounding is the full be009 smoothed-min construction at width
h_*²/100. Mouth rims move; the proof accounts for this motion.
No fixed-mouth C1 transmission theorem is imported.

At this SAME h_*, the actual residual R_τ=U_B-U_Dτ satisfies

 sup_(0≤τ≤1)||R_τ-(1-τ)s²L||_X≤s²||L||_X/32,             (S9)
 ||R_(3/4)||_X≤(9/31)||R_0||_X<||R_0||_X/2,
 ||R_(15/16)||_X≤(3/7)||R_(3/4)||_X<||R_(3/4)||_X/2.    (S10)

Both comparisons are against the actual residual before that update,
with no preprocessing that increases it. Along the entire path the
norm is at most (33/31)||R_0||_X. The original physical initial body
is D_0. The design, channel count and h_* do not change.

The complete physical fields, including the complementary field,
original load and actual third coefficient, converge uniformly to
the above source path before h_* is selected. The actual exposed
charts, their inverses, positive annuli and winding margins are paid
uniformly. Channel radii are ≥c_m h_*/k, complete reach is
≥c_m h_*²/k, and the outer gap is ≥δ. For every fixed integer j,
P gives finite bounds for the complete ambient maps and inverses,
their cumulative C^j costs, finite regraphs, full weak inverse,
source maps, and exposed-chart inverse derivatives. These bounds
can be large; no sum over infinitely many updates is asserted.

## Exact obstruction and uncompleted part of H

Let S_n be the real span in X of all
P_y_p and iP_y_p, using EVERY endpoint of the final existing list.
It contains the output of any three-mode solve with those endpoints,
irrespective of the chosen positive strengths and six real A entries.
The candidate constructs the norm-one real functional

 ℓ_n(v)=Re〈r_perp,v〉_X/d_n,
 r_perp=Pg-Π_Sn Pg,  d_n=||r_perp||_X>0.                 (S11)

An explicit finite Gram formula for d_n is given in P.
The independent compact box is as follows. Let σ_w range over
[1/2,5/2], σ_± over [1/2,3/2], and every other final existing
strength, including the feedback strength for this box only, over
[1-ε_b,1+ε_b]. Choose 0<ε_b<1/2 sufficiently small that the complete
Gram stays ≥g_K I for some g_K>0 throughout the box. The three
exceptional rows have size O(s²), so the proof establishes this
choice. Let K_β be its logarithmic image under (S8), and let
K_A={A=A^T real: ||A||≤A_max}, where A_max exceeds the maximum
of ||A_τ|| by one. These boxes are fixed before h is selected.
For each (β,A) in this box, use the same-root domain
D_(h,β,A) and the complete limiting coefficient
c(β,A)=(A-ikG(β))^-1b_load(β). The full physical model error
ε_phys(h)=sup_(K_β×K_A)||U_D(h,β,A)-[V+H(β)c(β,A)]||_X
tends uniformly to zero. We may additionally choose the initial h_* so that
ε_phys(h_*)≤d_n/4. Every state in that entire box then obeys

 ℓ_n(U_B-U_D)≥3d_n/4.                                   (S12)

Consequently a half-step within that box is impossible from a state
with residual norm <3d_n/2. This is a quantitative threshold for that
restricted finite-endpoint family, not a claim that the initial or
first updated residual lies below it. Equations (S9)–(S10) prove the
opposite of an asserted first-step obstruction.

Two finite successful updates do not provide a noncircular full H
input class closed under the required later ordinary inner/outer
motions, with every new target eligible for a further affordable
update. The class cannot be defined as the path's successful
outputs, and the finite-endpoint floor cannot be hidden by such a
definition. The still missing arrow is an actual next-target/control
criterion on an independently specified class allowing the needed
whole-wall motion, proved at this new state with its full costs.

The conclusion is the two finite physical decreases, their complete
path costs and actual chart control, and the restricted-continuation
floor. It makes no assertion that full H reentry is achieved or
impossible. A reusable full-wall target/price class, summable infinite
updates and a distinct legal exact equal-FF4 pair remain outside its
scope.


exec
/bin/bash -lc "sed -n '302,547p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 0. Fixed outgoing inverse, regularity, and the exact inputs

Use the definitions and normal in the statement. Native
`edce6d1507222d53`, part1, provides smooth complete outgoing Dirichlet
fields and, for any two such fields with traces \(f,g\), the identity
\[
\int_\Gamma\{\overline f\Lambda_Dg-g\overline{\Lambda_Df}\}\,dS
=\frac{ik}{8\pi^2}\int_{\mathbb S^2}
                   F_g\overline{F_f}\,d\omega.
\tag{0.1}
\]
Its normal is the same material-outward normal as ours; its normalization
is FF4. Native `2c98210dc59fde04`, part1, gives a finite nonzero
tangential Taylor jet of the actual \(q\) at every point of \(\Gamma\).
Only this finite-order consequence, not its stronger phase-current
conclusions, is needed in Section6.

Here are the fixed-inverse details needed when differentiating or using
interior sources. They also identify why real interior eigenfrequencies
cause no restriction. Choose \(R\) so large that the deformation is
identically the identity near and outside \(S_R\), and put
\(X=B_R\setminus\overline D\). Let
\(\mathcal V=\{u\in H^1(X):u|_\Gamma=0\}\). The full exterior-sphere
outgoing DtN, denoted \(T_R\), is diagonal in all spherical harmonics:
\[
(T_R)_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)},
\quad
\operatorname{Im}(T_R)_\ell
=\frac1{kR^2|h_\ell^{(1)}(kR)|^2}>0,
\quad \ell=0,1,\ldots .
\tag{0.2}
\]
The Wronskian of the real and imaginary radial solutions is \(1/z^2\),
so none of these denominators vanishes on \(z>0\). At fixed \(kR\),
\((T_R)_\ell=-(\ell+1)/R+O((\ell+1)^{-1})\). For clarity, the latter
estimate follows by factoring the exact finite outgoing expression as
\[
h_\ell^{(1)}(z)=-i(2\ell-1)!!z^{-\ell-1}e^{iz}B_\ell(z),\quad
B_\ell(z)=\sum_{m=0}^{\ell}\frac{(-iz)^m}{m!}
 \prod_{j=0}^{m-1}\frac{2(\ell-j)}{2\ell-j}.
\]
For \(\ell\ge1\), the product differs from one by at most
\(m(m-1)/(2\ell)\). The missing exponential tail is bounded using
\(m^2/\ell\ge1\) for \(m>\ell\). Thus on any fixed complex disk
\(B_\ell=e^{-iz}+O(\ell^{-1})\), with differentiated estimates from
Cauchy's formula. This gives the displayed asymptotic. The \(\ell=0\)
mode is retained separately, not discarded.

The form
\[
\mathfrak a(u,v)=\int_X(\nabla u\cdot\nabla\overline v-k^2u\overline v)
 -\langle T_R\gamma_Ru,\gamma_Rv\rangle
\tag{0.3}
\]
is Fredholm of index zero on \(\mathcal V\). Indeed, replacing \(T_R\)
by the real diagonal \(-(\ell+1)/R\) and deleting \(-k^2\) gives a
coercive form. Its gradient and positive outer trace terms control the
\(H^1\) norm: otherwise Rellich compactness gives a nonzero constant
limit with zero outer trace. The set \(X\) is connected, since exterior
paths may have excursions outside \(B_R\) replaced in the obstacle-free
spherical collar. The volume inclusion \(H^1\to L^2\) is compact, and
the difference of sphere operators is compact
\(H^{1/2}(S_R)\to H^{-1/2}(S_R)\) by its diagonal estimate.

If \(\mathfrak a(u,v)=0\) for all \(v\), taking the imaginary part at
\(v=u\) and using (0.2) kills every outer trace coefficient. Extend by
the full outgoing series; the extension vanishes outside the sphere,
and unique continuation makes \(u=0\). Hence (0.3) is invertible.
Unique continuation here is for the constant-coefficient Helmholtz
equation in its actual connected fluid; interior analyticity also follows
by making \(e^{kt}u(x)\) harmonic in four real variables. No material
region is filled with a solution.

A boundary lift and (0.3) solve any smooth boundary trace or compactly
supported volume source. The inverse bounds the \(H^1\) norm by the
appropriate data norms. Fixed-chart Dirichlet elliptic estimates give,
on a smaller collar, \(H^{N+2}\) control by \(H^N\) source and the
\(H^1\) norm. To obtain these estimates one flattens the smooth wall,
uses tangential difference quotients of a cutoff equation, and uses the
equation's nonzero second normal coefficient to recover normal
derivatives; iteration gives each finite \(N\). The same estimates apply
uniformly to a sufficiently small smooth coefficient perturbation on
these fixed charts. In particular \(\Lambda_D:C^\infty\to C^\infty\)
is continuous. These are fixed-geometry statements.

This fixed-inverse argument and the exact formulas in (0.2) are the
carrying construction of historical C054, Appendix F, reproduced at the
scope needed here. Its original proof and review identities are in
SOURCE_SCOPE.md and the preserved source text. They are not new outputs
of this round. The full proposition here remains author-only.

## 1. Actual shape derivative and the scalar material pullback

Extend \(h\nu\) smoothly in a compact tubular neighborhood of the
complete wall, using the nearest-wall projection and a normal cutoff.
For instance, for \(x=y+r\nu(y)\), use
\(V(x)=\chi(r)h(y)\nu(y)\), and extend by zero beyond the collar.
Choose \(\Phi_t=\mathrm{Id}+tV\) for small \(t\); any other smooth
deformation with the same velocity gives the same first derivative.
These are ambient diffeomorphisms, so material connectedness, wall
connectedness, exterior connectedness, and embedded topology persist.

Write \(w_t=U_t\circ\Phi_t\), \(F_t=D\Phi_t\), \(J_t=\det F_t\).
On the fixed \(X\), its variational form has coefficients
\[
A_t=J_tF_t^{-1}F_t^{-T},\qquad n_t=J_t,
\]
and the same whole outer-sphere operator \(T_R\). Its fixed load is
\[
\ell_p(v)=\langle\partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle.
\tag{1.1}
\]
It is fixed because \(p\) is fixed in physical coordinates and
\(\Phi_t\) is the identity near the sphere. The coefficients and the
form are differentiable in operator norm \(\mathcal V\to\mathcal V^*\).
The fixed inverse from Section0 and a Neumann series imply
\(w_t\) is differentiable in \(H^1\). In each fixed collar chart,
the difference-quotient equations have smooth coefficients converging
in every finite coefficient norm. Applying the estimates of Section0
to their remainders gives convergence in every fixed \(H^N\) on a
smaller collar. Finite covering and Sobolev embedding give differentiability
in every smooth seminorm up to the wall. This argument asks for no
uniform estimates over unrelated geometries.

Let \(\dot w=\partial_tw_t|_0\) and
\(v_h=\dot w-V\cdot\nabla U\). Differentiating the physical equation on
compact subsets of \(G\) gives \((\Delta+k^2)v_h=0\). Its trace is
\(-h q\), since \(w_t|_\Gamma=0\) and \(\nabla_\Gamma U=0\). Outside
\(S_R\), the original incident field has derivative zero, and the
derivative satisfies the same outgoing sphere relation. Consequently
\[
v_h=-\mathcal P_D(hq).
\tag{1.2}
\]
This is an actual derivative of the original incident problem. It is
not a choice of independent complex Dirichlet data.

The unit-normal transport is
\[
\nu_t(\Phi_ty)=\frac{F_t(y)^{-T}\nu(y)}{|F_t(y)^{-T}\nu(y)|},
\qquad \dot\nu=-\nabla_\Gamma h
\]
for the purely normal wall velocity. Differentiating the gradient
pullback gives
\[
\left.\partial_t[\nabla U_t(\Phi_ty)]\right|_0
=\nabla\dot w-(DV)^T\nabla U
=\nabla v_h+D^2U\,V.
\]
Thus
\[
\dot{\widetilde q}_0
=\partial_\nu v_h+h\partial_{\nu\nu}U
                  -\nabla_\Gamma h\cdot\nabla_\Gamma U.
\tag{1.3}
\]
In fluid Fermi coordinates the Laplacian at the wall is
\(\partial_{\nu\nu}+H\partial_\nu+\Delta_\Gamma\), with
\(H=\operatorname{div}_\Gamma\nu\). The zero trace and Helmholtz
equation therefore give \(\partial_{\nu\nu}U=-Hq\).
Combining this with (1.2) proves (S1) and (S2).

If one instead pulls back the density \(q_t\,dS_t\), its area derivative
adds \(Hhq\); that is a different convention. A tangential wall velocity
would add tangential material transport. Neither change is made here.
The scalar identities agree with the smooth normal-velocity case of
Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1, Theorem13,
(20) and (26); the derivation above specifies all transport terms
independently of the paper's material-derivative notational issues.

## 2. Full Green kernel, transpose reciprocity, and the far-field kernel

Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For \(z\in G\), define
\[
G_D(x,z)=\Phi_k(x-z)-\mathcal P_D[\Phi_k(\cdot-z)|_\Gamma](x).
\tag{2.1}
\]
The fixed inverse and local boundary estimates show joint smoothness
away from pole collisions, including up to a smooth boundary in a
variable separated from the other variable. Bilinear Green's identity
on a truncated exterior with small pole balls removed gives
\[
G_D(x,z)=G_D(z,x).
\tag{2.2}
\]
The inner-wall values are zero. At the outer sphere the leading
\(ik\)-products of two outgoing fields cancel WITHOUT conjugation and
the remaining integral tends to zero. The pole terms have the same
coefficient because \((\Delta+k^2)\Phi_k=-\delta\).

The same calculation for two smooth outgoing Dirichlet fields gives
\[
\int_\Gamma f\Lambda_Dg\,dS
=\int_\Gamma g\Lambda_Df\,dS.
\tag{2.3}
\]
This is transpose symmetry, not self-adjointness. In particular the
distribution kernel \(K\), with respect to physical area, is symmetric.

Green representation with (2.1) yields
\[
\mathcal P_D f(x)=\int_\Gamma P_y(x)f(y)\,dS_y,
\qquad P_y(x)=\partial_{\nu_y}G_D(x,y).
\tag{2.4}
\]
The sign is positive: the outward fluid normal on the inner wall is
\(-\nu\), while the Green equation has right-hand side \(-\delta\).
If \(f\) is supported away from \(y\), the integration in (2.4) is
separated when taking the normal trace at \(y\). It follows that
\[
K(y,z)=\partial_{\nu_y}\partial_{\nu_z}G_D(y,z),\qquad y\ne z.
\tag{2.5}
\]
This formula does not specify the diagonal finite-part distribution.

For fixed \(x\) in a compact subset of the closed exterior, including
any fixed number of boundary derivatives, (2.1) gives
\[
G_D(x,R\omega)=\frac{e^{ikR}}{4\pi R}
 \{U_D(x;-\omega)+O(R^{-1})\}.
\tag{2.6}
\]
Indeed the free fundamental solution and its whole-wall trace have
the leading plane \(e^{-ik\omega\cdot x}\); the bounded correction
map takes its trace to the corresponding scattered correction. The
remainder is bounded in any chosen smooth data norm before applying
the inverse. Differentiating at \(x=y\in\Gamma\), and using (2.2),
gives the FF4 amplitude
\[
Q(\omega,y)=\partial_\nu U_D(y;-\omega),\qquad
P_y(R\omega)=\frac{e^{ikR}}{4\pi R}Q(\omega,y)+O(R^{-2}).
\tag{2.7}
\]
All mixed derivatives in \(\omega,y\) exist and are continuous, by
the fixed inverse applied to the smooth family of plane traces. Thus
\(Q\in C^\infty(\mathbb S^2\times\Gamma)\). Taking far fields in
(2.4), or taking the limit uniformly in its boundary variable, gives
\[
(\mathcal A_Df)(\omega):=F_{\mathcal P_Df}(\omega)
=\int_\Gamma Q(\omega,y)f(y)\,dS_y.
\tag{2.8}
\]
The other plane directions in (2.6)–(2.7) are only definitions used to
calculate the mathematical kernel. No observation or control beyond
the original \(p\) is introduced.


exec
/bin/bash -lc "sed -n '336,395p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
                    =2ik∫_S² conjugate(F_i^0)F_j^0.

Its left side is twice i times the real number
Im∫f_iΛ_Cf_j. Thus every entry of G^0 is real. Far-field vanishing
for P(∑z_j f_j) forces that entire outgoing field to vanish by Rellich
and its trace to vanish. Real independence implies complex independence
by taking real and imaginary parts, so G^0 is positive definite.
Rotational covariance moreover makes G^0_13=G^0_23=0. Define

 g_*=min(det(G^0_[1,2])/tr(G^0_[1,2]),G^0_33)>0,
 c0=(1,i,0)^T,     E0=c0*G^0c0=G^0_11+G^0_22>0.           (2.1)

These are actual fixed positive numbers, independent of quadrature;
no favorable lower bound over targets or frequencies is asserted.

The linked original-plane load is

 4π(Pf)^∞(-d)=∫_ΓC f ∂_{ν_C}V dS                         (2.2)

for real or complex f. For example, subtract the bilinear exterior
Green identities for Pf and p-P(p|Γ_C); the pure outgoing-outgoing
Wronskian at infinity vanishes and the plane/outgoing Wronskian is
4π(Pf)^∞(-d) with the ordinary far-field convention. Equivalently
evaluate that Wronskian on the outer sphere using the complete plane
and outgoing spherical expansions. This is the same fixed original
p, not a separately chosen port illumination.

The imaginary energy of W in Ω vanishes; W=0 on ∂B and its trace on
Γ_C is g. With the material-to-exterior normal this says
Im∫_ΓC conjugate(g)∂_{ν_C}W=0. Since W=V+Pg and the full outgoing
flux is Im∫conjugate(g)Λ_Cg=k||(Pg)^∞||², (2.2) gives

 Im(c0*b^0)+k c0*G^0c0=0.                                (2.3)

All terms use the same g, actual V and exterior P. The thin-layer
nonresonance proved the independent phases; the optical identity
itself follows from the actual layer field, including every mode.

## 3. Finite target-adapted geometry with protected zero patches

Write f=(f1,f2,f3), and consider the kernel (P_y,4πP_y^∞) into Y.
Partition the compact smooth Γ_C into finitely many positive-area
measurable cells of geodesic diameter at most τ, with boundaries of
area zero and distinct sample points y_p. A finite coordinate atlas
and subdivision of coordinate rectangles provide such a partition.
Set v_p=∫_(cell p) f dS. The induced operator norm from C³ to Y
obeys

 ||∑_p P_(y_p)v_p^T-H^0|| ≤K_Y,1 τ∫_ΓC|f|_2dS.           (3.1)

Here and below the far-field component is included in the notation.
Perturb each v_p to a real r_p with arbitrarily small total
∑|r_p-v_p|, so that it is nonzero, all directions ξ_p=r_p/|r_p|
are distinct, and no ξ_p equals ±e3. At each successive choice only
finitely many rays and two fixed lines are forbidden, so their
complement meets every open ball. The additional error is at most
K_Y,0∑|r_p-v_p|. Therefore

 H_j^m=∑_p r_(p,j) P_(y_p) → H_j^0                        (3.2)


exec
/bin/bash -lc "sed -n '126,291p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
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
/bin/bash -lc "sed -n '997,1140p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## II. Uniform finite-norm material regularity and the physical conormal

We now prove the additional regularity needed in the actual shape
topology. The rank statement is no longer a hypothesis: Part I contains
its entire argument. The estimates in this part also give a precise
finite-order implementation of the smooth-family differentiation used
in Part I §1.

### II.1. One fixed ambient neighborhood and the unchanged physical load

Fix one legal smooth obstacle \(D\), put \(\Gamma=\partial D\), and
write \(\nu\) for its material-outward normal. Choose an outer ball
\(B_R\) containing \(\overline D\) and a compact set \(K\Subset B_R\)
containing a neighborhood of \(\overline D\) and a tubular neighborhood
of the complete wall. Enlarge \(R\)
if a specified finite family has a larger compact support. Throughout
this part all displacements vanish outside \(K\), so an entire
neighborhood of the outer sphere \(S_R\) is fixed.

This fixed-support formulation also covers arbitrary smooth ambient
maps close to identity on a fixed neighborhood of \(\overline D\).
Multiply their displacement by a fixed smooth cutoff equal to one
on that neighborhood and supported in \(K\). The resulting small
map agrees on \(D\) and \(\Gamma\), has the same image obstacle and
the same scalar wall pullback, and its \(C^6\) norm is bounded by
a fixed multiple of the original local \(C^6\) norm. Thus behavior
of an arbitrary ambient map far from the obstacle is irrelevant.

Let \(E^6_K\) be the real Banach space of \(C^6\) vector fields on
\(\mathbb R^3\) supported in \(K\), with the supremum norms of their
derivatives through order six. For \(b\) in a sufficiently small open
ball \(\mathcal B\subset E^6_K\), set
\[
 \Phi_b(x)=x+b(x),\quad F_b=I+Db,\quad
 J_b=\det F_b,\quad A_b=J_bF_b^{-1}F_b^{-T}.
 \tag{R1}
\]
Shrink the ball so \(\|Db\|_\infty<1/2\). For each prescribed \(x'\),
the equation \(x=x'-b(x)\) has a unique solution by the contraction
principle. Thus \(\Phi_b\) is globally bijective; its derivative is
invertible, its inverse is \(C^6\), and \(J_b>0\). The paths
\(I+s b\), \(0\le s\le1\), have the same properties. For smooth \(b\)
they are smooth ambient isotopies. They map the entire material,
boundary, and exterior to their entire images, preserving every legal
CB condition and the ambient-isotopy class.

Put \(X=B_R\setminus\overline D\) and
\(\mathcal V=\{u\in H^1(X;\mathbb C):u|_\Gamma=0\}\). The full
outer-sphere outgoing operator \(T_R\), all of its modes, and the
invertibility of the reference form are proved in Part I §0. On this
same fixed space define
\[
 \begin{split}
 \mathfrak b_b(u,v)
 &=\int_X\big(A_b\nabla u\cdot\nabla\overline v
                    -k^2J_bu\overline v\big)
       -\langle T_R\gamma_Ru,\gamma_Rv\rangle,\\
 \ell_p(v)
 &=\langle \partial_r p-T_R(p|_{S_R}),\gamma_Rv\rangle .
 \end{split}
 \tag{R2}
\]
Here the duality on the outer sphere is linear in its first displayed
argument and conjugate linear in the test trace; the volume form uses
the same convention. Let \(\mathcal B_b:\mathcal V\to\mathcal V^*\)
be the operator of this form.

The load \(\ell_p\) is exactly fixed. In particular no incident
derivative is introduced when \(b\) changes. The pulled-back total
field has zero inner trace, whereas its difference from the physical
plane satisfies the outgoing outer relation. It is therefore the
solution
\[
 u_b=\mathcal B_b^{-1}\ell_p .
 \tag{R3}
\]
For smooth \(b\), change of variables in the full physical problem,
followed by its outgoing uniqueness, identifies this function with
\(U_{\Phi_b(D)}[p]\circ\Phi_b\). For general \(b\in\mathcal B\), (R3)
defines the Banach-space extension used to establish differentiability.
No theorem about merely \(C^6\) competitors is needed.

Because the coefficients in (R1) are obtained by finite matrix
products, determinants, and inverses away from zero determinant,
they depend smoothly on \(b\) in the appropriate finite \(C^j\)
norms. In particular, after a further shrink, with one constant \(C\),
\[
 \begin{gathered}
 A_b\xi\cdot\xi\ge\lambda|\xi|^2,\qquad
 \|A_b\|_{W^{3,\infty}(X)}+\|J_b\|_{W^{3,\infty}(X)}\le M,
                                                        \tag{R4}\\
 \|A_b-A_c\|_{W^{3,\infty}}+\|J_b-J_c\|_{W^{3,\infty}}
                  \le C\|b-c\|_{C^6},                  \tag{R5}\\
 \|A'_b[\eta]\|_{W^{3,\infty}}+\|J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6},                 \tag{R6}\\
 \|A_{b+\eta}-A_b-A'_b[\eta]\|_{W^{3,\infty}}
  +\|J_{b+\eta}-J_b-J'_b[\eta]\|_{W^{3,\infty}}
                  \le C\|\eta\|_{C^6}^2.               \tag{R7}
 \end{gathered}
\]
The derivative maps in (R6) are locally Lipschitz in \(b\), in
operator norm \(E^6_K\to W^{3,\infty}\). All these estimates follow
by differentiating the matrix expressions through three spatial
orders and twice in the displacement. Only finitely many products
occur; the inverses of \(F_b\) are uniformly bounded. No derivative
of a displacement above order six is involved. The integer six is a
conservative choice and is not asserted optimal.

The same calculation at order zero gives
\[
 \|\mathcal B_b-\mathcal B_c\|_{\mathcal L(\mathcal V,\mathcal V^*)}
                 \le C\|b-c\|_{C^1}.
 \tag{R8}
\]
Since \(\mathcal B_0^{-1}\) exists, a Neumann series proves uniform
invertibility on \(\mathcal B\). It follows directly from the inverse
identity and (R3) that \(b\mapsto u_b\) is continuously Fréchet
differentiable in \(H^1(X)\), and, writing
\(z_b[\eta]=du_b[\eta]\),
\[
 \mathcal B_b z_b[\eta]=-\mathcal B'_b[\eta]u_b .
 \tag{R9}
\]
On the chosen ball its \(H^1\) norms satisfy
\[
 \begin{aligned}
 \|u_b\|_{H^1(X)}&\le C,\\
 \|u_b-u_c\|_{H^1(X)}&\le C\|b-c\|_{C^6},\\
 \|z_b[\eta]\|_{H^1(X)}&\le C\|\eta\|_{C^6},\\
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^1(X)}
                  &\le C\|\eta\|_{C^6}^2,\\
 \|z_b[\eta]-z_c[\eta]\|_{H^1(X)}
                  &\le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \end{aligned}
 \tag{R10}
\]
For example the fourth line is obtained by substituting the inverse
resolvent identity twice and using the quadratic coefficient remainder.
The last line follows by subtracting (R9) at \(b,c\) and applying the
uniform inverse. These are estimates for arbitrary elements of the
displacement ball, not just for one smooth curve.

### II.2. Uniform collar estimate with the coefficient norms specified


exec
/bin/bash -lc "sed -n '338,410p' ../fact_graph/facts/affc6ad13adab66d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Fixed kernel bounds and a justified initial choice

The complete native be009 proof §§1–2 gives the actual W,V,g,P of S,
analyticity and axisymmetry of g, independence of Re g and Im g,
real positive G0, and

 Im(c0* b0)+k E0=0.                                      (1.1)

It also gives the full fixed-domain exterior inverse for C.
The native 0344 proof §5 gives, in physical surface distance r,

 Re K_y(x)=1/(2πr³)+O(r^-2),
 |D_x^a D_y^b K_y(x)|≤C_ab r^(-3-a-b),                   (1.2)

off the diagonal for every fixed needed order, and the smooth joint
imaginary kernel

 Im K_y(x)=k∫_S² conjugate(P_x^∞)P_y^∞.                  (1.3)

The real order-zero symbol remainder is included in (1.2).
In local source coordinates its differentiated remainders have their
corresponding orders. These are the complete torus kernels, not a
flat or real-only replacement.

Here is the extension of the fixed source estimates to the master
observer. For real x in the closure of A_plus and y in Γ,
|x-y|≥6/k+δ. The exact formula in be009 §1 is

 P_y(x)=∂ν_y Φ_k(x-y)-Λ_C[Φ_k(x-·)|Γ](y),
 Φ_k(z)=exp(ik|z|)/(4π|z|).                              (1.4)

For every fixed number of x and y derivatives, the first kernel and
the boundary function on the right have bounded corresponding
derivatives on this separated compact product. The fixed complete
DtN maps H^(r+1)(Γ) to H^r(Γ); its bounds at every fixed r follow
from the complete local boundary parametrix corrected by the fixed
outgoing inverse, as used in the accepted proofs. Take r above the
number of required y derivatives plus two. Sobolev embedding on the
two-dimensional Γ bounds those derivatives uniformly in x. The same
reasoning applied after up to two x derivatives gives the H²(A_plus)
bound. Taking one more derivative proves continuity in that norm.
For the full far field, taking the ordinary far field in (1.4) gives

 4πP_y^∞(ω)=∂ν_y exp(-ikω.y)
             -Λ_C[exp(-ikω.(·))|Γ](y).                   (1.5)

All angular derivatives through order two and all fixed source
derivatives of this expression are bounded. Thus, for every fixed j,

 K_j^+=sup_y ||D_y^j(P_y,4πP_y^∞)||_Y_plus<∞.             (1.6)

No observer norm is identified with the old collar norm. Equations
(1.4)–(1.6) establish the required new bounds directly. The old
collar norm may also be included in a product norm when invoking the
accepted source construction; the argument and all finite constants
remain valid on that product.

If Im(conjugate(g)g') were identically zero, on a nonzero interval
g would have constant phase. One fixed real analytic function
Im(exp(-iχ)g) would vanish on that interval and hence on the circle,
contradicting the accepted real independence. Therefore the open
set O={θ:Im(conjugate(g)g')≠0} is nonempty. The analytic function g
is not identically zero, so its zero set has no accumulation on the
circle: a nonzero analytic Taylor series at an accumulation point
would have an isolated first nonzero order, a contradiction.
In particular {θ:g(θ+π)=0} has empty interior. Choose θ_* in its
complement inside O. This proves both conditions (S1) before n is
selected. Set g_*=g(θ_*), ω_*=Im(g'(θ_*)/g_*)≠0.

This is an admissible new initial design selection. It neither claims
that the old R19 maximizing point satisfied the antipodal condition
nor replaces a previously H-qualified design.


exec
/bin/bash -lc "sed -n '1139,1448p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
### II.2. Uniform collar estimate with the coefficient norms specified

Take fixed complete wall collars
\[
 W_0\Subset_\Gamma W_1\Subset_\Gamma W_2
                      \Subset_\Gamma W_3\Subset_\Gamma X\cup\Gamma .
 \tag{R11}
\]
The notation means nested collars on the fluid side, all containing
the complete \(\Gamma\) in their boundary, with positive separation
between their artificial outer boundaries. Their closures are compact
in \(X\cup\Gamma\), away from \(S_R\). They admit one finite collection
of fixed smooth flattened boundary charts. Define the interior
differential operator
\[
 L_b w=\operatorname{div}(A_b\nabla w)+k^2J_bw .
 \tag{R12}
\]
A uniform local Dirichlet estimate, at each of the nested pairs, is
\[
 \|w\|_{H^4(W_i)}
 \le C\big(\|L_bw\|_{H^2(W_{i+1})}
                         +\|w\|_{H^1(X)}\big),
 \quad 0\le i\le2,
 \quad w|_\Gamma=0 .
 \tag{R13}
\]
It applies initially to \(H^1\) weak solutions with the displayed
local forcing; it asserts the stated higher regularity as well as
the bound. The constant depends on the fixed charts and collar
separations, \(k\), the lower ellipticity bound \(\lambda\), and the
finite bounds in (R4). It is uniform for every \(b\in\mathcal B\).

Here are the regularity details behind (R13). Flatten a boundary
chart to a half ball. The transformed leading coefficient is real
symmetric, uniformly positive, and bounded in \(W^{3,\infty}\);
the change of coordinates is fixed and smooth. With a smaller
cutoff, tangential difference quotients of the weak equation may
be tested against their negative opposite difference quotients.
These tests have zero trace on the flat face. The leading form
controls their full first gradients by ellipticity. A coefficient
commutator has the form
\[
  (\delta_\tau a^{ij})\,\partial_j w
\]
or its iterated product-rule version. Each is bounded by the
specified \(L^\infty\) coefficient derivatives times already
controlled Sobolev derivatives of \(w\). Cutoff terms are supported
in the larger chart and contribute its \(H^1\) or lower-order norm.
The Cauchy inequality absorbs the fraction of the leading gradient
norm that comes from the commutators and forcing.

At the first step this gives all second derivatives with a
tangential index. The strong equation then reads
\[
 a^{33}\partial_{33}w
 =f-\sum_{(i,j)\ne(3,3)}a^{ij}\partial_{ij}w
       -\sum_{i,j}(\partial_i a^{ij})\partial_jw-cw ,
 \tag{R14}
\]
where \(f\) is the flattened forcing and \(c\) the bounded
zeroth-order coefficient. Since \(a^{33}\ge\lambda'>0\), it gives
the missing second normal derivative in \(L^2\). For the next
step, differentiate once tangentially, keeping the differentiated
zero Dirichlet trace. The commutator forcing is in \(L^2\):
its divergence expansion contains derivatives of \(a\) through
order two and of \(w\) through order two. Apply the preceding
second-derivative estimate. Differentiate (R14) in the normal
direction to recover the remaining third normal derivative.
The terms with two normal indices and at least one tangential
index have already been controlled.

At the final step, differentiate once tangentially again and use
the third-derivative estimate. Equivalently apply the induction to
each first tangential derivative with forcing in \(H^1\).
Expanding all commutators requires at most three derivatives of
\(a\), two of \(c\), and the already obtained three derivatives of
\(w\). This controls fourth derivatives with a tangential index.
Differentiating (R14) twice normally recovers the pure fourth
normal derivative; its other fourth derivatives have a tangential
index. The forcing now needs two derivatives. Repeated slightly
smaller cutoffs eliminate the lower-order local norms in favor
of the original \(H^1\) norm and the \(H^2\) forcing norm.
Interior charts use the same quotient estimates without a
boundary face. A finite covering yields (R13).

These estimates for complex \(w\) hold for its real and imaginary
parts; the coefficients are real. The zeroth-order term does not
need a favorable sign, since it enters the induction at lower
order and the initial \(H^1\) norm is retained. Difference
quotients justify the derivatives first for weak solutions;
passing to their limits gives the claimed weak derivatives and
the same bound. Thus no smoothness or geometry-independent
resolvent has been assumed in (R13).

For a coefficient pair \(a,n\), the ordinary Leibniz rule also gives
\[
 \|\operatorname{div}(a\nabla w)+k^2 n w\|_{H^2(W)}
 \le C\big(\|a\|_{W^{3,\infty}(W)}
             +\|n\|_{W^{2,\infty}(W)}\big)\|w\|_{H^4(W)} .
 \tag{R15}
\]
Indeed an \(H^2\) derivative of the divergence differentiates the
product at most three times, using at most four derivatives of \(w\).
This is the estimate for each of the difference sources below.

This local argument is the fixed-chart shift mechanism used in
Part I §0 and historical C054 Appendix F. It is also consistent
with the primary nonlimiting material-field result of P.
Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability of
Helmholtz scattering problems via explicit shape calculus*,
arXiv:2011.10344v1 (2020), Theorem 3, first line of (7),
with §5.1 and §6.1. Its precise specialization is: for the
sound-soft branch \(\beta=0\), a \(C^{3,1}\) wall, incident traces
of regularity index \(q_{\rm src}=3\), and displacements in a small
\(W^{4,\infty}\) neighborhood, the pulled-back material solution
depends continuously Fréchet differentiably into local \(H^4\);
its derivative is bounded by the displacement norm. The indices
are \(r_{\rm src}=q_{\rm src}=k_{\rm src}=3\), where the last
symbol is a regularity index and is not the physical wavenumber.
The paper's \(D^c\) is our complete exterior; its \(U\) is the
total field and only \(U-U_{\rm inc}\) is outgoing. Its \(H^s\)
notation includes exterior local or weighted spaces. We use only
the fixed bounded collar interpretation. Our wall and fixed
entire plane satisfy the indicated assumptions. We have proved
the required finite-norm statement by (R2)–(R15) and the
remainders below, rather than depending on that paper's separate
Cauchy-data notation or an unproved passage from directional to
Fréchet differentiability.

### II.3. H4 differences, Fréchet remainder, and derivative continuity

The equation \(L_bu_b=0\), (R10), and (R13) on \(W_2\subset W_3\)
give
\[
 \sup_{b\in\mathcal B}\|u_b\|_{H^4(W_2)}<\infty .
 \tag{R16}
\]
For \(w=u_b-u_c\), the exact local equation is
\[
 L_bw=-(L_b-L_c)u_c,\qquad w|_\Gamma=0 .
 \tag{R17}
\]
Combining (R5), (R10), (R13), (R15), and (R16), now on
\(W_1\subset W_2\), gives
\[
 \|u_b-u_c\|_{H^4(W_1)}\le C\|b-c\|_{C^6}.
 \tag{R18}
\]
There is no unknown high-order norm on the right: (R16) supplies
the norm of \(u_c\) in the larger collar uniformly.

The \(H^1\) derivative in (R9) has homogeneous inner trace and obeys
\[
 L_bz_b[\eta]=-L'_b[\eta]u_b,\qquad
 L'_b[\eta]w
  =\operatorname{div}(A'_b[\eta]\nabla w)+k^2J'_b[\eta]w .
 \tag{R19}
\]
The same estimate proves
\[
 \|z_b[\eta]\|_{H^4(W_1)}\le C\|\eta\|_{C^6}.
 \tag{R20}
\]
To verify a genuine Fréchet expansion in the strong space, put
\[
 r=u_{b+\eta}-u_b-z_b[\eta],\quad
 \Delta L=L_{b+\eta}-L_b,\quad
 R_L=\Delta L-L'_b[\eta].
\]
The exact remainder equation, including both coefficient and
solution remainders, is
\[
 L_br=-\Delta L\,(u_{b+\eta}-u_b)-R_Lu_b,\qquad
 r|_\Gamma=0 .
 \tag{R21}
\]
The first source is \(O(\|\eta\|_{C^6}^2)\) in \(H^2(W_1)\)
by (R5), (R15), and (R18). The second has this same bound by
(R7), (R15), and (R16). Its global \(H^1\) norm is already
quadratic by (R10). Applying (R13) on \(W_0\subset W_1\) yields
\[
 \|u_{b+\eta}-u_b-z_b[\eta]\|_{H^4(W_0)}
                         \le C\|\eta\|_{C^6}^2 .
 \tag{R22}
\]

For completeness, the derivative is continuous in the required
operator norm as well. Subtracting (R19) at \(b,c\), with the
same direction \(\eta\), gives
\[
 \begin{split}
 L_b\big(z_b[\eta]-z_c[\eta]\big)
 ={}&-(L_b-L_c)z_c[\eta]\\
    &-(L'_b[\eta]-L'_c[\eta])u_c
      -L'_b[\eta](u_b-u_c).
 \end{split}
 \tag{R23}
\]
Use (R20) for the first source, the Lipschitz derivative bound
following (R7) for the second, and (R18) for the third. Each is
bounded in \(H^2(W_1)\) by
\(C\|b-c\|_{C^6}\|\eta\|_{C^6}\). Together with the last line of
(R10), (R13) gives
\[
 \|z_b[\eta]-z_c[\eta]\|_{H^4(W_0)}
              \le C\|b-c\|_{C^6}\|\eta\|_{C^6}.
 \tag{R24}
\]
Equations (R18), (R20), (R22), and (R24) prove that
\[
 \mathcal B\longrightarrow H^4(W_0),\qquad b\longmapsto u_b,
 \quad\text{is continuously Fréchet differentiable}.
 \tag{R25}
\]
The \(H^4\) assertion here is not obtained by differentiating a
norm whose finiteness was assumed: (R16) and (R20) establish that
finiteness from the weak inverse first. Only one fixed complete
wall is covered; there is no compactness assumption on a class of
obstacles.

If higher smooth seminorms along a specified smooth family are
needed for Part I §1, the identical argument uses the Dirichlet
\(H^s\) estimate with forcing in \(H^{s-2}\), coefficient bounds
through \(s-1\), and a sufficiently high finite displacement norm.
For each fixed integer \(s\), a smooth finite family has those
uniform bounds locally. Repeating (R17)–(R24) at that fixed \(s\)
gives the corresponding differentiability. No single estimate
uniform in \(s\) is required or asserted.

### II.4. Correct physical normal factor and joint parameter regularity

The material-outward unit normal of \(\Phi_b(D)\) satisfies
\[
 \nu_{\Phi_b(D)}(\Phi_b(y))
       =\frac{F_b(y)^{-T}\nu(y)}{a_b(y)},\qquad
 a_b(y)=|F_b(y)^{-T}\nu(y)|>0 .
 \tag{R26}
\]
Since \(u_b|_\Gamma=0\), its tangential gradient on the reference
wall is zero, so \(\nabla u_b=(\partial_\nu u_b)\nu\) there.
The gradient transform and (R26) therefore give the exact identity
\[
 \begin{split}
 q_{\Phi_b(D)}(\Phi_b(y))
 &=\frac{F_b^{-T}\nu\cdot F_b^{-T}\nabla u_b}{a_b}\\
 &=a_b\,\partial_\nu u_b .
 \end{split}
 \tag{R27}
\]
This is a scalar material pullback. There is no surface-area
Jacobian or normalization by a phase.

On the fixed smooth wall, the trace theorem and the
two-dimensional Sobolev embedding give
\[
 H^4(W_0)\ \xrightarrow{\ \partial_\nu|_\Gamma\ }\ 
 H^{5/2}(\Gamma)
 \ \hookrightarrow\ C^{1,\alpha}(\Gamma),
               \qquad 0<\alpha<\tfrac12 .
 \tag{R28}
\]
One may obtain the first map by flattening to a half space:
the \(H^3\) trace of a first derivative is \(H^{5/2}\); a
partition of unity gives the global trace. In two tangential
dimensions the Fourier Sobolev inequality gives
\(H^{5/2}\hookrightarrow C^{1,\alpha}\) for every
\(\alpha<5/2-1-2/2=1/2\). The smooth fixed normal is a
bounded multiplier.

The map \(b\mapsto a_b\) is continuously Fréchet differentiable
into \(C^5(\Gamma)\), by (R26), the \(C^6\) matrix bounds, and
the lower bound on \(a_b\). Multiplication by \(C^5\) functions
is bounded on \(H^{5/2}(\Gamma)\): in local charts the integer
derivatives through order two use Leibniz, and the remaining
half derivative is controlled by the difference-quotient
seminorm and the bounded third derivatives of the multiplier.
This also gives continuous dependence of that multiplier
operator on its \(C^5\) argument.

Consequently (R25)–(R28) prove
\[
 \mathcal Q_D:\mathcal B\longrightarrow C^1(\Gamma;\mathbb R^2),
 \qquad
 \mathcal Q_D(b)=q_{\Phi_b(D)}\circ\Phi_b,
 \quad\text{is }C^1 .
 \tag{R29}
\]
For nonsmooth elements of \(\mathcal B\), the right side means
the extension \(a_b\partial_\nu u_b\); it agrees with the actual
physical quantity on every smooth displacement. This proves
continuity for arbitrary smooth ambient maps small in \(C^6\),
which is the needed topology assertion.

In particular, for any finite smooth fields \(V_1,\ldots,V_N\)
supported in \(K\), take \(b_t=\sum_jt_jV_j\) with \(t\) in a
small open ball in \(\mathbb R^N\). Then
\[
 Q(t,y)=\mathcal Q_D(b_t)(y)
 \tag{R30}
\]
is jointly \(C^1\) in \(t,y\). In local wall coordinates its
parameter derivatives are evaluation of the \(C^1\)-valued
derivatives in (R29); its spatial derivatives are the
continuous first derivatives of \(\mathcal Q_D(b_t)\).
Their joint continuity follows from the \(C^1\) norm, on the
compact reference wall. This is stronger than the existence
of separate directional derivatives.

### II.5. The usual smooth shape charts are covered

exec
/bin/bash -lc "sed -n '633,710p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 4. The actual off-diagonal singularity, with its error estimate

We prove, rather than assume from a symbol alone, the directional
estimate (S5). The elementary local layer construction used here is
the one in Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal
Variants*, §2.2, equations (2.2.1)–(2.2.9), in the current author PDF
specified in SOURCE_SCOPE.md. Its local statement is: on a smooth
compact boundary the single and double layers of a Laplace fundamental
solution are pseudodifferential operators of order \(-1\), the single
layer is elliptic with symbol of magnitude \(1/(2|\xi|_g)\), and the
Green boundary identity gives the DtN symbol by a parametrix. Taylor
uses a fundamental solution of \(\Delta\) and the outward normal of a
bounded interior; ours uses \((\Delta+k^2)\Phi_k=-\delta\) and the
material-outward normal for an exterior solution. All signs and the
Helmholtz passage are derived below. Taylor's positivity/self-adjointness
of the interior Laplace DtN is not applied to our outgoing operator.

Define the boundary layers
\[
(Sf)(y)=\int_\Gamma\Phi_k(y-z)f(z)\,dS_z,\qquad
(Cf)(y)=\int_\Gamma\partial_{\nu_z}\Phi_k(y-z)f(z)\,dS_z.
\tag{4.1}
\]
The letter \(C\) here denotes only the double-layer boundary operator.
Both kernels in (4.1) are locally integrable on a smooth surface.
They satisfy
\[
S,C\in\Psi^{-1}(\Gamma),\qquad
\sigma_{-1}(S)(y,\xi)=\frac1{2|\xi|_{g(y)}}.
\tag{4.2}
\]
Here \(\Psi^j\) means that in each scalar-function chart, after
cutoffs, the operator has a symbol \(a(x,\xi)\) with
\(|\partial_x^\alpha\partial_\xi^\beta a|
 \le C_{\alpha\beta}\langle\xi\rangle^{j-|\beta|}\),
and a smooth kernel remainder. The principal symbols in use have
remainders one order lower.

The local calculation giving (4.2) is as follows. In a smooth chart
\(\kappa\), put \(w=x-z\), \(g=(D\kappa)^TD\kappa\), and
\(J_\Gamma=\sqrt{\det g}\). The leading kernel of \(S\), expressed
relative to coordinate Lebesgue measure, is
\[
\frac{J_\Gamma(x)}{4\pi\sqrt{w^Tg(x)w}}.
\tag{4.3}
\]
The tangent-plane Fourier transform of \((4\pi|w|)^{-1}\) in two
variables is \((2|\xi|)^{-1}\), with convention
\(\widehat f(\xi)=\int e^{-iw\cdot\xi}f(w)\,dw\).
Changing variables by \(g(x)^{1/2}\) cancels the Jacobian factor in
(4.3) and gives its symbol in (4.2).

For completeness, the lower-order classification is local and does
not use an inverse problem. Taylor-expand \(\kappa(x-w)\), its area
density and its normal about \(x\), writing \(w=r\theta\).
The distance is \(r\) times a positive smooth function of
\((x,r,\theta)\). The free kernel has expansion
\[
\Phi_k(r)=\frac1{4\pi r}+\frac{ik}{4\pi}+O(r).
\tag{4.4}
\]
Expansion to any finite order in \(r\), with differentiated
remainders, yields homogeneous weak-singularity terms starting at
degree \(-1\). Their Fourier transforms give symbols of orders
\(-1,-2,\ldots\); smooth polynomial terms are absorbed into the
smooth localized kernel. The remainder estimates follow by splitting
into dyadic annuli in \(w\) and integrating by parts in its Fourier
transform. For the double layer, the normal factor satisfies
\[
\nu(\kappa(x-w))\cdot(\kappa(x)-\kappa(x-w))=O(r^2).
\]
It multiplies a radial derivative divided by \(r\), whose leading
order is \(r^{-3}\); hence its expansion also starts at degree
\(-1\). This proves the claimed orders, including uniform symbol
estimates after any finite chart differentiation. The term
\(ik/(4\pi)\) in (4.4) is smooth; the other Helmholtz corrections
have lower order. In particular the Laplace layer construction read
in the primary source applies with exactly the symbol in (4.2).

codex
The cited quadratic remainder supports the load cancellation, and the far-field normalization is consistent with the formula for \(r_*\). I’m now checking the uniform profile construction and the geometry bounds, including their dependence on each parameter.
exec
/bin/bash -lc "sed -n '411,558p' ../fact_graph/facts/affc6ad13adab66d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Complete periodic quadrature and the fixed initial feedback

For each column use the Y_plus-valued periodic function
T_j(θ,φ)=J(θ)f_j(θ,φ)(P_Y(θ,φ),4πP_Y(θ,φ)^∞).
Equation (1.6), with four and then five source derivatives, makes
T_j a C4 periodic Banach-valued function with bounded derivatives.
For its Fourier coefficients, integrate twice by parts using
(1-∂θ²-∂φ²)²:

 ||hat T_j(l)||≤M4(1+|l|²)^-2,   l∈Z².                  (2.1)

The sequence on the right is summable in two dimensions. Hence the
Fourier series converges absolutely in the observation Banach space.
Its sum equals T_j: convolution with the product Fejér kernels
converges uniformly to a continuous periodic Banach-valued function
by uniform continuity, and both functions have the same coefficients.
The finite periodic rule therefore may be applied term by term.
Every nonconstant frequency surviving the rule has l=nq, q≠0.
Arbitrary grid shifts contribute only factors of modulus one, so

 ||H_raw-H0||_(C³→Y_plus)
 ≤C M4 Σ_(q≠0)(1+n²|q|²)^-2 ≤C_Q s^4.                  (2.2)

This is cancellation in the actual periodic rule, not a sum of
absolute local second remainders and not a new set of weights.
The positive weights satisfy Σw_p=4π²bR0, and max|v_p|≤Cs².

For completeness an explicit admissible perturbation is available.
Enumerate all m=n² rows. Let a=s^8/(sqrt(3)m),
N=3m+10, t_l=l/(N+1), 1≤l≤N, and try
v_p+a(t_l,t_l²,t_l³). The first and third coordinates exclude at
most four choices. Nonparallelism to each previously chosen nonzero
row excludes at most three, because at least one cross-product
component is a nonzero polynomial of degree at most three.
It cannot vanish identically since its three vector coefficients
would make e1,e2,e3 all parallel to that row. Fewer than N choices
are excluded. Select the first allowed one. Then

 Σ_p |r_p-v_p|≤s^8.                                     (2.3)

Every direction is distinct, all first and third coordinates are
nonzero, and no direction is a cavity pole. The full observation
cost is ≤K_0^+s^8.

Delete p0 as reference coefficient data only. Its limiting endpoint
is y_bar, a fixed distance from y_*. This costs O(s²) in the full
three-column norm and in every fixed conormal derivative near y_*.
Write H^- for the remaining columns and
S^-(x)=Σ_(p≠p0)(r_p1+i r_p2)K_y_p(x).
The positivity/optical computation in accepted 0344 §2, using
(1.1), supplies a fixed neighborhood of H0 on which

 G≥λ0 I/2, E≥E0/2, 3/4<ρ<5/4,
 |ρ-1|≤C||H-H0||, ||D^jρ||≤C_j                         (2.4)

for each fixed j, where λ0=λ_min G0. The norm can be the product
observer just described. The load uses point evaluation of the
smooth full far field at -d, controlled by (1.5); no estimate of
arbitrary L² point values is used.

We reconstruct the source background estimates needed for feedback.
Use local coordinates u=(θ-θ_*,φ), and put
A_*=R0+b cosθ_*, R(u)=(b²u1²+A_*²u2²)^(1/2).
At observer y_* the complete kernel has expansions

 Re K_Y(u)(y_*)=(2π)^-1 R(u)^-3+O(|u|^-2),
 ∂θ Re K_Y(u)(y_*)=3b²u1/(2πR(u)^5)+O(|u|^-3),
 ∂φ Re K_Y(u)(y_*)=3A_*²u2/(2πR(u)^5)+O(|u|^-3).         (2.5)

These follow by differentiating
dist_Γ(y_*,Y(u))²=R(u)²+O(|u|³), with observer derivatives
∂θ r²=-2b²u1+O(|u|²), ∂φ r²=-2A_*²u2+O(|u|²), and
using (1.2). All observer derivatives hold every source point fixed.

Let Λ=(Z+1/2)² and use an even smooth cutoff supported in a fixed
small coordinate square. In each shell r≤|u|<2r, r≥cs, the number
of grid points is at most C(r/s)². Consequently

 s²Σ |u|^-p ≤ C, C log(2/s), C s^(2-p)
 according as p<2, p=2, p>2.                             (2.6)

The positive convergent lattice constants are

 a_lat=J_*/(2π) Σ_(l∈Λ)R(l)^-3,
 b_lat=3J_*b²/(2π) Σ_(l∈Λ)l1²R(l)^-5,
 χ_lat=b_lat/a_lat∈(0,3).                               (2.7)

Write the unperturbed sum as g_*A_s+E_s, with A_s real:
A_s=Σ_(p≠p0)w_p Re K_y_p and
E_s=Σw_p(g_p-g_*)Re K_y_p+iΣw_p g_p Im K_y_p.
Oddness of the leading terms in u1 or u2, with the even cutoff,
and (2.5)–(2.6) give at y_*

 A_s=a_lat/s+O(log(2/s)),   dA_s=O(s^-1),
 E_s=O(1),
 ∂θ E_s=(b_lat/s)g'(θ_*)+O(log(2/s)),
 ∂φ E_s=O(log(2/s)).                                    (2.8)

In detail, for the value of E_s the linear g' u1 leading kernel
sum cancels; the remaining summands are bounded by Cs²|u|^-1.
For its θ derivative the uncancelled term is
3s²J_*b²g' u1²/(2πR(u)^5); its infinite sum gives b_lat g'/s.
Every error is bounded by Cs²|u|^-2. The φ derivative leading
term has u1u2 and cancels. For dA_s the constant-J degree-minus-four
term is odd; all errors sum to O(s^-1). The tails outside the
cutoff are bounded, and (1.3) pays all imaginary-kernel sums.
Perturbation (2.3) costs O(s^(5-j)) in derivative order j≤3
on a small cell disk; its distance to every original node is ≥cs/k.
Thus it does not change any displayed leading term.

For β^-=q_C+ρ(H^-)S^- these estimates imply

 |β^-(y_*)|~s^-1, |dβ^-(y_*)|≤C/s,
 Im(dβ^-/β^-)(y_*)=χ_lat ω_* dθ+O(s log(2/s)).            (2.9)

For the ratio, write β^-=ρ g_*A_s+Q with Q=O(1).
Then dβ^-/β^-=[dA_s/A_s+dQ/(ρg_*A_s)]/
[1+Q/(ρg_*A_s)]. The first numerator term is real and bounded;
its imaginary contribution after division is O(s). Equation (2.8)
gives the second term and (2.9). There is no differentiation of
a moving-grid asymptotic.

On the whole small cell disk (2.6) also gives
||β^-||_Cj+||S^-||_Cj≤C_j s^(-1-j), j≤3.                 (2.10)

Now set e=e_src=s³/k and H(ζ)=H^-+P_y_*(Re ζ,Im ζ,0).
Use the exact accepted feedback map, here restated:

 ζ=-2πe³[q_C(y_*)/ρ(H(ζ))+S^-(y_*)].                    (2.11)

Its value at zero has magnitude comparable to e³/s. Its Lipschitz
constant is at most C e³, by (2.4). On a disk of radius C'e³/s,
choose C' large enough for the center value and then s small enough
that the Lipschitz constant is ≤1/4. The map sends that disk strictly
into itself. Its unique fixed point satisfies |ζ|~e³/s~s^8:
the upper bound is the disk radius, and the lower bound follows
by subtracting the at-zero value and using the 1/4 contraction.
The difference of ρ from ρ(H^-) is O(s^8).

The final feedback row is horizontal and nonzero; every other row
has nonzero third component. Directions remain distinct and avoid
the poles. All endpoints are distinct. The scalar source constant

 C_s=-ζ/(2πe³)=q_C(y_*)/ρ(H(ζ))+S^-(y_*)                 (2.12)

has magnitude comparable to s^-1. This completes the initial finite
source selection. It is not yet a physical body.


exec
/bin/bash -lc "sed -n '632,681p' ../fact_graph/facts/affc6ad13adab66d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 4. The complete leading residual and its nonvanishing

Let D_s=s^-2 P_y_p0 r_p0^T. Smoothness of f,J,P away from the observer
and (2.3) imply D_s=D+O(s) in the full column Y_plus norm, where D
is defined in S. The far neighbor is only distance O(s/k) from p0
in source coordinates. Thus

 P_y_w r_w^T=P_y_p0 r_p0^T+O_Y_plus(s³).                 (4.1)

The near balances add O(s²) times rows of norm O(s²), hence O(s^4).
The fixed feedback contributes O(s^8). Using (2.2) and (2.3),

 H_τ=H0-(1-τ)s²D+O_Y_plus(s³),                          (4.2)

uniformly on [0,1]. The same estimate holds in the product with
the old collar norm and in the smooth full far-field norms used
for b and G. No estimate singles out only the first two columns.

Write N(H)=-Im(c0*b(H)), E(H)=||F(H)c0||².
At H0, N=kE0 and ρ=1. Differentiation gives precisely r_D in (S5).
Since E is bounded away from zero, the quotient has bounded second
derivative on the fixed column neighborhood. Taylor's formula in
(4.2) therefore gives

 ρ_τ=1-(1-τ)s²r_D+O(s³),
 Pg-ρ_τH_τc0=(1-τ)s²(Dc0+r_DPg)+O_Y_plus(s³).            (4.3)

The leading field cannot vanish. Indeed Dc0 is
J(θ_*+π)g(θ_*+π)P_y_bar with a nonzero coefficient.
Suppose L=0 in X. It vanishes on the open exterior annulus,
and analyticity of homogeneous Helmholtz solutions propagates
that equality throughout the connected G_C. On every open
source-free part of Γ, P_y_bar has zero trace whereas Pg has
trace g. Hence r_D g=0 on Γ\{y_bar}. If r_D≠0 this contradicts
nonzero analytic g. If r_D=0 it would give P_y_bar=0 in G_C,
which is impossible: its conormal on nearby source-free wall
points is K_y_bar, with the nonzero r^-3 leading term (1.2).
This proof uses neither a cancellation-blind lower bound nor
continuity of singular fields through the source point.
Put L_X=||L||_X>0.

Let C_R be a fixed bound for the remainder in (4.3). Choose the
initial n sufficiently large that C_R s≤L_X/64, as well as all
earlier source conditions. Then, before any physical transfer,

 sup_τ ||R_src(τ)-(1-τ)s²L||_X≤s²L_X/64.                (4.4)

The value of L_X depends only on the fixed initial housing, target,
and selected θ_*. It does not depend on n or h.


exec
/bin/bash -lc "sed -n '763,903p' ../fact_graph/facts/affc6ad13adab66d.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. One physical radius corridor and uniform same-root transfer

All rows and endpoints have now been chosen once. Fix the finite
disjoint routes of accepted be009 §3/0344 §6, straight and normal
near both ends, with inner directions ξ_p=r_p/|r_p| and route lengths
ℓ_p in dimensionless coordinates. All positive strength changes
leave ξ_p and the outer endpoints unchanged, so these SAME routes
serve the whole path. Fix the protected six-control patch once.
Let γ>0 be the complete entrance/exit cell constant from the accepted
proof and set β_p(0)=μ^-1 log(|r_p|/
[γ sqrt(3/(4π))ℓ_p³]).
Then (S8) has limiting row σ_p r_p. Its positivity follows from
h max|β_p|≤1/2. At the feedback row σ=1 and its original β is fixed.

It is useful to work on an independent box somewhat larger than the
path. Allow σ_w in [1/2,5/2], σ_± in [1/2,3/2], and the other
existing strengths in [1-ε_b,1+ε_b], with 0<ε_b<1/2 chosen so that
their total additional column norm is below one eighth of the
fixed neighborhood in (2.4). The three exceptional rows have total
column norm O(s²), so for the already small s the whole box retains
G≥g_K I for some g_K>0. Shrink ε_b if necessary. The feedback can
also be included in this latter interval for the box, although its
strength along our path is exactly one. All directions stay fixed.
Let K_β be the compact logarithmic image of these intervals.
Let K_A={A real symmetric:||A||≤A_max}, where A_max exceeds by one
the explicit uniform bound from (3.5). These boxes are chosen before
h. They are not defined by successful residual reduction.

The actual rounded domain is precisely the be009 formula

 Dhat_(h,β)={F_(h,β)>0},
 F_(h,β)=m_(h²/100)(G_in,G_C,G_1(β),...,G_m(β)),          (6.1)

in dimensionless coordinates, with
G_p=(dist(z,γ_p)²-r_p(h,β)²)/(2r_p(h,β))
in the fixed tube neighborhood, and the accepted fixed extensions.
Here m_ε is the specified smooth convolution of min. The actual
material is T_u(k^-1 Dhat_(h,β)), with the original six-control
ambient map T_u. Formula (6.1) includes the changing mouths and
all rounded junctions. There is no use of an interior-core or a
fixed-lip transmission formula.

We give the uniformity argument instead of differentiating a C0
limit. In the accepted complementary-inverse proof, all geometric
limits are the same cavity K0 plus exterior G_C as h tends to zero.
For any sequence h_l→0, β_l∈K_β, take a convergent subsequence of β_l.
All radii divided by h_l lie in fixed positive bounded intervals,
all limiting arcs and control supports are fixed, and the relative
rounding width tends to zero. The weak-limit and compact-energy
contradiction in be009 §4 therefore applies to this sequence.
It gives one uniform complementary inverse bound M_W and one
complex u ball for all β∈K_β. In particular,

 ||w_j-φ_j||_H1≤C(h^(3/2)+|u|), ||Z(h,β,0)||≤Ch³,
 D_u Re Z(h,β,0)→L                                    (6.2)

uniformly in β, where L is the SAME invertible six-quadratic
Gram from be009 (4.4). Second u derivatives are uniformly bounded.
For a bounded A∈K_A the root contraction thus has the same ball
|u|≤C_Ah³ and contraction constant ≤1/2, uniformly in (β,A).
It gives the unique root in that ball

 Re Z(h,β,u_h(β,A))=t_h² A,  t_h=h³exp(-μ/h).             (6.3)

At a fixed positive h the boundary (6.1) is a smooth finite
parameter family. Local ambient pullbacks put its complete weak
problems on fixed spaces. The nonzero wall gradient and implicit
function theorem give these pullbacks directly; §8 supplies their
costs and a choice preserving K0 as a set. Differentiating the
bounded-inverse weak equations gives smooth dependence on parameters.
Their scalar moment constraints are pulled back as well. On the
fixed set K0 their transformed densities are smooth functions of
parameters with all finite spatial derivatives; zero extension
outside the same K0 introduces no moving characteristic function.
The physical moments have the fixed right inverse given by the
three φ_j. Their pulled-back finite Gram is invertible locally,
so no moment derivative is discarded.
The unique root (6.3) therefore is smooth at fixed h.
This statement uses ordinary fixed-h smoothness, not normalized
C1 convergence in β. Local roots agree on overlaps by their
uniqueness in the same ball, so the path never switches roots.

The accepted receiver and transmission proof §§6–7 is uniform on
compact β boxes. More explicitly, its positive deficit in the
weight μ/h-C_* can be chosen using max_Kβ |β|, its fixed route
curvatures and the same straight end lengths. The shared receiver
coercivity contradiction has the same limiting complete exterior
problem. Both cell blowups have bounded positive radius ratios,
and the uniqueness argument identifies every subsequential limit
even for varying β. This is the explicit compact-β C0 assertion
in be009 §7. The holomorphic u estimate is uniform on |u|≤ch²;
its use at (6.3) still costs only C h t_h in trace L1.
Thus at the SAME roots, uniformly on K_β×K_A,

 μ_h,j=t_h^-1 Tr_Γ(w_h,j^phys)dS,
 max_j||μ_h,j||_TV≤M_TV,
 e_mass(h):=sup_(β,A)max_jΣ_p
   |μ_h,j(aperture p)-σ_p r_pj|→0,
 d_ap(h)≤C_m h/k.                                       (6.4)

The full complementary trace has norm ≤C_bg h³.
All constants here are for the now frozen finite design and box.
No rate uniform in n is asserted.

The linked actual identities are exactly

 Z=Re Z-ikG_h, G_h=F_h*F_h,
 b_h=4πF_h(-d), Zα_h=b_h,
 U_D=w_h^phys α_h+v_h^phys.                              (6.5)

The full lift volume forcings cancel the complementary forcing,
as in accepted be009 §5. Let H(β) denote the limiting source
columns, G(β)=H(β)^∞*H(β)^∞ and b(β)=4πH(β)^∞(-d).
The limiting coefficient on the box is
c(β,A)=(A-ikG(β))^-1 b(β); it need not have third coordinate zero.
On the constructed path it equals ρ_τc0 by (3.5).
Put C_c=sup_K |c|<∞, H_K=sup_K||H|| and

 e_H^+(h)=sqrt(3)[K_0^+e_mass(h)+K_1^+d_ap(h)M_TV],
 Δ_b(h)=sup_K||t_h^-1b_h-b||,
 Δ_G(h)=sup_K||t_h^-2G_h-G||,
 e_c(h)=2(Δ_b+kΔ_G C_c)/(kg_K).                          (6.6)

The first estimate controls the full normalized lift columns by
the exact exterior Poisson formula and (1.6). The full far-field
convergence, including its C0 norm, controls Δ_b and Δ_G, with
Δ_G≤(2sup||F||+δ_F)δ_F. Hence all three moduli tend to zero.
For Δ_G≤g_K/2, taking imaginary energy in the exact normalized
matrix equation gives ||t_hα_h-c||≤e_c(h).
In particular the actual third coefficient is retained.

Define the COMPLETE model-error bound

 E_plus(h)=C_bg K_0^+h³+e_H^+(h)C_c+
                         (H_K+e_H^+(h))e_c(h)→0.        (6.7)

It follows on the whole box that
||U_D-[V+H(β)c(β,A)]||_Y_plus≤E_plus(h).
This is a uniform C0 finite-path transfer. For anchored increments
its bound is 2E_plus(h). It is never differentiated.


exec
/bin/bash -lc "sed -n '784,836p' ../fact_graph/facts/9c6765dbbdd8695f.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
\tag{4.10}
\]
where the principal part can be smoothly cut off for \(|\xi|<1\);
that change has a bounded smooth off-diagonal kernel.

The inverse Fourier transform of \(e^{-t|\xi|}\) is the half-space
Poisson kernel
\[
\frac{t}{2\pi(t^2+|z|^2)^{3/2}},\qquad t>0.
\]
Its normal derivative at \(t=0\), for \(z\ne0\), is
\((2\pi)^{-1}|z|^{-3}\). Differentiating the multiplier gives
\(-|\xi|\), so the off-diagonal kernel of the principal term in
(4.10) has exactly this POSITIVE coefficient.

We need an actual bound for the remainder. Split \(r_0\) into
frequency annuli \(|\xi|\asymp2^j\), \(j\ge0\), and a low-frequency
piece. The symbol estimates and integration by parts give, for any
fixed \(N\), the bound
\[
|k_j(0,z)|\le C_N2^{2j}(1+2^j|z|)^{-N}.
\tag{4.11}
\]
For \(2^j|z|\le1\), summing the geometric series of \(2^{2j}\)
is \(O(|z|^{-2})\). For \(2^j|z|>1\), choose \(N>2\); the
remaining geometric series has the same bound. The low-frequency
and smoothing terms are bounded. Consequently the coordinate kernel
satisfies
\[
K(y_0,\kappa(z))J_\Gamma(z)
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),\qquad z\ne0.
\tag{4.12}
\]
All constants in (4.11) are uniform in the direction of \(z\), so
the remainder in (4.12) is uniform. Since this graph chart has
\(J_\Gamma(z)=1+O(|z|^2)\), division by its positive area density
gives
\[
A(z):=\operatorname{Re}K(y_0,\kappa(z))
=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}).
\tag{4.13}
\]
In particular \(A(z)>0\) for every sufficiently small nonzero \(z\),
with a direction-independent lower bound \(A(z)\ge c|z|^{-3}\).
By Section3,
\[
B(z):=\operatorname{Im}K(y_0,\kappa(z))
=B(y_0,y_0)+O(|z|),\qquad B(y_0,y_0)>0.
\tag{4.14}
\]
The symbol calculation alone would not give (4.14). It comes from
the complete outgoing radiation identity and per-point nonvanishing.


exec
/bin/bash -lc "rg -n 'b_h|Z.*alpha|physical|complement|Schur|w_j|t_h|\\(4\\.' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "MorreyBoundary1966", "authors": ["Charles B. Morrey Jr."], "title": "Multiple Integrals in the Calculus of Variations", "year": 1966, "cited_for": "Section 6.6, printed pp.260–265, analytic Dirichlet boundary extension, equations (6.6.24)–(6.6.40); only the scalar uniformly elliptic analytic-coefficient zero-Dirichlet specialization used in P section 1.", "grounded_by": {"arxiv": "2211.06836v2", "theorem_id": "Theorem 4.6"}, "paper_id": "MorreyBoundary1966", "scope": "Qualitative local analytic continuation across each analytic boundary piece; compactness gives a positive complete collar for this fixed torus, without a numerical or uniform width.", "url": "https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf"}, {"key": "MaQianWuZhang2023", "authors": ["Hui Ma", "Chao Qian", "Jing Wu", "Yongsheng Zhang"], "title": "Symmetry of hypersurfaces with symmetric boundary", "arxiv": "2211.06836v2", "year": 2023, "cited_for": "Definitions 4.4–4.5 and Theorem 4.6, section 4.1.2, printed p.12: exact grounding of Morrey boundary analyticity. Scalar Helmholtz specialization and complementing condition checked in unchanged P section 1.", "paper_id": "arXiv:2211.06836v2", "theorem_id": "Theorem 4.6", "url": "https://arxiv.org/abs/2211.06836v2", "version_checked": "2026-10-22, arXiv version history displays v2 revised 2023-12-23."}]
11:# Same-body toroidal physical approximation and actual conormal zeros
41:outgoing Dirichlet Poisson operator on G_C, with physical-area kernel
80:For every ε>0 there is a finite physical channel design and h_ε>0 such
96:   Choose finite distinct inner directions ξ_p and physical outer
107:   positive radius and the full complement is retained.
111:       q_h=∂_{ν_Dh}U_Dh,      t_h=h³ exp(-μ/h),
124:       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)→0.        (S2)
129:   at least a_m/(2t_h) in s coordinates. On the annulus
132:       |q_h(Ψ_±(s))|≥a_m r_m/(4t_h),
148:       ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1
149:                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (S4)
151:   Simultaneously, for 0<h<h_geo,m, the physical channel radii are
163:M/real-wall-residual, or changing-body physical-response budget. In
192:connected solid torus with analytic embedded boundary. Its complement
193:is connected: the complement of that disk in the meridional half-plane
212:complementing condition follows directly: the decaying principal
391:complement meets every open ball. The additional error is at most
460: Dhat_h={m_(h²/100)(G_in,G_C,G_1,...,G_m)>0},              (3.5)
472:one-sided full wall, with Dhat_h in k(C\closure(K0)).
501:D_(h,u)=T_u(k^-1 Dhat_h). These changes preserve every connectedness
505:## 4. Complete complementary inverse and real outgoing Schur root
518: J_u=det DT_u,       A_u=J_u DT_u^-1 DT_u^-T.              (4.1)
520:Boundary duality in (4.1) is bilinear. Energy tests below explicitly
524:We first justify the entire closed-cavity complement. The radial
537:on its full orthogonal complement. No other cavity mode is removed.
583:by the full cavity complement and the complete exterior inverse.
594:physical complex bodies.
596:Let w_j∈φ_j+W_h be B_u-orthogonal to W_h and put
597:Z_ij=B_u(w_i,w_j). At u=0 integration by parts in K0 gives
602: ||w_j-φ_j||_H1≤C(h^(3/2)+|u|),
603: ||Z(h,0)||≤Ch³.                                         (4.2)
606:trace bound on w_j-φ_j. In particular (4.2) is O(h^(3/2)) on the
612: D_u Z_ij[v]=(D_u B_u[v])(w_i,w_j).                        (4.3)
619:by φ_i,φ_j in (4.3) costs O(h^(3/2)). Hence the six-coordinate
622: u↦-R³q0²∫_S² f_u Y Y^T.                                 (4.4)
633: u↦L_h^-1(t_h²A-Re Z(h,0)-R_h(u)),
638:and t_h²=o(h³). Therefore there is the same actual real root
640: Re Z(h,u_h(A))=t_h²A,       |u_h(A)|≤C_Ah³.               (4.5)
648:v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,
650: B_u(w_j,v)=∑_i Z_ij ℓ_i(v).
652:For real u write w_j^phys=w_j∘T_u^-1 and
655: -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)
664: U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
665: (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)
669:evaluated outside the entire source and material. The complementary
671:-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
672:exactly in U_D. This explains both physical homogeneity and the
676:∑z_jw_j has moment vector z. Insert its complex conjugate in its
694:identity on its nonzero support. Its complementary residual is
697:norm O(h^(3/2)). The full complementary inverse thus implies
726:Schur convention in (4.1) is not used for a quadratic energy.
758:in the argument restricts physical cut data to real values.
761:Indeed φ_j=0 outside the cavity and (4.2) bounds the field there
766:back as r_p³. This uses all transverse modes. The physical
799: ∑||wgt_p w_j||_L2(tube p)²≤Ch⁴,
800: ||w_j||_H1(rec)≤Ch^(3/2)e^-μ/h,
801: ||Tr_ΓC w_j||_L1≤Ch³e^-μ/h.                              (6.4)
840:supported away from the straight ends. Since physical tube measure
894:## 7. Entire aperture cells, physical row weights and same-root transfer
929:At u=0 extend w_j-φ_j through the material by zero and beyond the
931:norm is O(h³) by (4.2). Blow up an inner mouth by its dimensionless
976:L¹ mass tends to zero. Restoring physical area r_p²/k² and using
979: ∫_(aperture p)Tr_ΓC w_j^phys dS
990:six complex controls, on |u|≤ch², with L¹ norm at most C t_h by
993: ||D_u Tr_ΓC w_j||_(C6→L1)≤Ct_h/h².
997: ||Tr w_j(u_h(A))-Tr w_j(0)||_L1≤C_A h t_h.                (7.4)
1004:μ_(h,j)=t_h^-1 Tr_ΓC w_j^phys dS. Then
1074:d_h be the maximum geodesic distance on the physical Γ_C from an
1084: ||t_h^-1 w^phys-H^m||_(C3→Y)≤e_H(h).                     (8.6)
1093: Δ_G(h)=||t_h^-2G_h-G^m||,
1094: Δ_b(h)=||t_h^-1b_h-b^m||.
1098:of t_h^-1F_h-F^m, and the load error by 4π times its C⁰ norm.
1099:Using (4.5), (5.2), (5.3) at the same root gives
1101: [A_m-ik t_h^-2G_h](t_hα_h)=t_h^-1b_h.
1105: ||t_hα_h-c^m||≤(2/(k g_m))
1135:In the reference variables, (4.2), (5.4) and (8.7) give
1137: ||t_h U_Dh∘T_(u_h)-∑_j c_j^m φ_j||_H1(B_T)
1138:                 ≤C_m(h^(3/2)+e_c,m(h)+t_h).              (9.1)
1140:Indeed t_hα_h stays bounded, w_j-φ_j=O(h^(3/2)), the coefficient
1160: ||t_h q_h∘Ψ_±-a_m(s1+i s2)||_C1(|s|≤r_m)
1161:       ≤C_m(h^(3/2)+e_c,m(h)+t_h)=:e_q,m(h)→0,             (9.2)
1167:with R². Write t_h q_h∘Ψ_±=a_m s+E_h(s). The map
1175:singular value at least a_m/(2t_h). Since Ψ_± is a smooth chart
1179:|t_h q_h|≥a_m r_m/2-a_m r_m/16≥a_m r_m/4.
1183: Im(conjugate(t_hq_h)∂_θ(t_hq_h))
1185: |t_hq_h|²≤(1+1/8)²a_m²r².
1192:The nonzero annulus, its positive physical radii, and the derivative
1208:are bounded by C_m k h^-2 in physical units.
1241:| Smallest physical channel radius | at least c_m h/k |
1244:| Polar chart physical radius | Rr_m, independent of h |
1246:| Actual annular conormal lower bound | a_m r_m/(4t_h) |
1251:Then take h below the geometric, complementary, Schur and transfer
1263:thresholds can change. The very small full Schur scale t_h² also
1279:One fixed inward toroidal housing supports a complete target-adapted three-moment physical source. The unchanged proof couples the full original-plane approximation to actual protected degree-one conormal zero charts on the same finite positive-h body, and explicitly excludes a residual/reach or nonlinear correction budget and an exact CB pair.

exec
/bin/bash -lc "sed -n '376,405p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

exec
/bin/bash -lc "sed -n '646,690p' ../fact_graph/facts/be009316fe50f7a8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

The three moments give the direct decomposition
v=∑ℓ_j(v)w_j+t, t∈W_h. Therefore for every v∈V_h,

 B_u(w_j,v)=∑_i Z_ij ℓ_i(v).

For real u write w_j^phys=w_j∘T_u^-1 and
σ_j=(φ_j/J_u)∘T_u^-1. The exact volume-forcing equation is

 -(Δ+k²)w_j^phys=∑_i Z_ij σ_i.                            (5.1)

This is not discarded when a lift is used outside the cavity. Let
v_h∈W_h solve B_u(v_h,t)=L_p(t), t∈W_h, where

 L_p(t)=<∂_r p-Λ_Tp,Tr t>.

The actual full total field and its coefficient vector satisfy

 U_D=w^phys α_h+v_h^phys,    Zα_h=b_h,
 (b_h)_j=L_p(w_j)=4π(F_h)_j(-d),                          (5.2)

where F_h has the ordinary far-field columns of the lifts. The last
equality is the complete plane/outgoing Wronskian on S_T. It is
evaluated outside the entire source and material. The complementary
field retains the opposite forcing
-(Δ+k²)v_h^phys=-∑_j(b_h)_jσ_j, so (5.1) and (5.2) cancel it
exactly in U_D. This explains both physical homogeneity and the
linked original load without prescribing any individual port load.

The bilinear form is symmetric, hence Z^T=Z. For z∈C³, the field
∑z_jw_j has moment vector z. Insert its complex conjugate in its
form equation and take imaginary energy at S_T. The radiation
term is k||F_hz||², with every angular component present. It follows
that

 (Z-Z*)/(2i)=-kF_h*F_h.

Because Z^T=Z, its Hermitian imaginary part is its entrywise imaginary
part, a real symmetric matrix. Consequently

 G_h=F_h*F_h is real symmetric,
 Z=Re Z-ikG_h.                                           (5.3)

All cross terms are retained. A real symmetric A and positive G give
||(A-ikG)^-1||≤1/(kλ_minG), by taking the imaginary part of the

exec
/bin/bash -lc "sed -n '300,401p' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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


exec
/bin/bash -lc 'rg --files runs/20261023T103332Z_851d2656841c' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
runs/20261023T103332Z_851d2656841c/log.md

codex
The profile and geometry estimates check out, and the finite-design discussion stays within the cited facts’ scope. I found no critical errors or gaps in the seven-section proof. I’m writing a “correct” verdict for the stated leading-source family result.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1f408a5fe6ac122ebd5154561fa5e0d4e2c43153
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1f408a5fe6ac122ebd5154561fa5e0d4e2c43153
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1f408a5fe6ac122ebd5154561fa5e0d4e2c43153
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..1f408a5fe6ac122ebd5154561fa5e0d4e2c43153
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261023T103332Z_851d2656841c/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
114,752
{
  "verification_report": {
    "summary": "The complete proof passes at its stated scope. All seven sections were checked in textual order, and the statements and relevant proof passages of be009316fe50f7a8, affc6ad13adab66d, 9c6765dbbdd8695f, and edce6d1507222d53 were checked against their uses. Section 1 proves nonconstant phase of the actual conormal, selects one point valid for every sufficiently small gap, and obtains the scalar trace expansions. In particular, 9c's quadratic H4 remainder and physical normal trace support the quadratic conormal remainder required for the load cancellation. Section 2 establishes the moving Poisson-column estimate in the complete Y_plus norm; the physical-area Jacobian is included exactly once. Section 3 correctly computes the load and cross-term expansions, proves gamma > 0 and r_delta = r_* + O(delta), retains rho(H_delta^0) = 1, and establishes the scaling of the full three-column Gram. Section 4 proves z > 0 using the half-turn projection and the noncancellable Poisson-kernel singularity, yielding all bounds in (4). Section 5 constructs one real analytic profile uniformly for the specified gap interval. Its heat regularization preserves the fixed-order derivative bounds, and the explicit parameter choices give (6), the epsilon^(-j-2) bound, and the linear price (8). Section 6 justifies the ambient diffeomorphisms, inverse displacement and normal/area estimates, reach reserve, and 3delta/4 separation while leaving the inner material fixed. Section 7 agrees with affc's fixed-design source expansion and complete physical Schur identities, retaining the complementary field and all three coefficients. It does not promote these into a uniform finite-h estimate, nonlinear decrease theorem, or recurrence. The statement is self-contained, and no prohibited justification or inherited unproven conditional narrowing was found. There are no critical errors or gaps.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
