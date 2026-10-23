# closureprice complete full-source price candidate

AUTHOR_UNVERIFIED. No native gate authorized or performed.

<!-- BEGIN S.md -->
# Full leading-source family: a real outer-response price

execution_backend: PHAROS. Worker closureprice, bounded expansion round 1.
Status: AUTHOR_UNVERIFIED. This entire statement and its internal proof are
one candidate. No native fact_submit is authorized or performed.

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
Every Cartesian multiindex through order two occurs once in the
volume norm. The sphere norm uses the function, covariant gradient
and covariant Hessian, with ordinary area 4 pi. Inner products are
conjugate-linear in the first variable. Real pairings are their real
parts. Restriction Y_plus -> X has norm at most one.
T=diag(-1,-1,1) acts on both observations by pullback.
Write A_B f=Obs E_0(q f), for REAL smooth wall functions f on Sigma.
Thus the original residual U_B-U_D has outer shape derivative -A_B f.

For each delta put f_delta=(Re g_delta,Im g_delta,cos phi),
H_delta^0=(E_delta f_delta,1,E_delta f_delta,2,E_delta f_delta,3),
c0=(1,i,0)^t, F_delta^0=(H_delta^0)^infinity,
G_delta^0=(F_delta^0)^*F_delta^0,
E_delta^0=||(F_delta^0)c0||_L2(S2)^2.
For any three-column map Hc with real boundary source profiles define
b(Hc)=4 pi Hc^infinity(-d), G(Hc)=(Hc^infinity)^*Hc^infinity,
rho(Hc)=-Im(c0^*b(Hc))/(k||Hc^infinity c0||_L2^2).
These are the complete three-column load and Gram conventions of
fact_id affc6ad13adab66d; no third equation is removed.

## Candidate family theorem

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

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete internal proof of the full-source family candidate

AUTHOR_UNVERIFIED. This proof belongs to S.md as one whole object.
Its native predecessors are be009316fe50f7a8, affc6ad13adab66d,
9c6765dbbdd8695f, and edce6d1507222d53 at the exact scopes specified
below. R27 and R29 supplied leads and notation only. Their needed
small-gap arguments are derived here; no author packet is a premise.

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

For a fixed chosen delta, native affc at source parameter zero gives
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
at the same real six-root solution. Let t_h=h^3 exp(-mu/h) be the
accepted aperture scale, w_h its complete moment-normalized lifts,
v_h the complete complementary original-plane field,
Hhat_h=w_h/t_h, Fhat_h=Hhat_h^infinity,
Ghat_h=Fhat_h^*Fhat_h, bhat_h=4pi Fhat_h(-d).
With the SAME real Schur target A_n put
Mhat_h=A_n-ik Ghat_h,
c_h=Mhat_h^-1 bhat_h,
c_n=(A_n-ikG_n)^-1b_n=rho_n c0.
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


<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# Result of the bounded full-source probe

AUTHOR_UNVERIFIED. execution_backend: PHAROS. Worker closureprice.
One complete candidate is in S.md and P.md; no native gate was called.

The proposed cancellation survives the actual-PDE audit. The candidate
proves a stronger form: the complete passive coefficient has an explicit
finite limit r_* and r_delta=r_*+O(delta). With Q=E_B q_B and ordinary
far fields, that limit is

r_* = J/[k||Q^infinity||_2^2] {
 Im(conjugate(q_B(y))(Lambda_B q_B)(y))
 -2k Re[q_B(y)<Q^infinity,P_B,y^infinity>] }.

Both original-load and full radiation cross terms remain.
The curvature contribution in the second-order product is real.
The denominator is delta^2||Q^infinity||^2+O(delta^3), with a proved
positive coefficient, not an assumed favorable Gram margin.

The entire normalized leading defect converges at rate O(delta) in
the full master Y_plus:
L_delta/delta -> Z=-J q_B(y)Obs P_B,y-r_*Obs(E_B q_B).
Its T-odd projection is a nonzero physical Poisson difference, so
||L_delta||_X is bounded above and below by fixed multiples of delta.
This turns all approximation estimates into relative ones.

For every fixed relative tolerance epsilon, one real smooth bump plus
the real constant -r_* is heat-smoothed to one globally real analytic
profile f_epsilon. The SAME profile approximates the WHOLE target
L_delta/delta for every 0<delta<=delta_epsilon, in Y_plus relative
to its X norm. The explicit fixed-order profile price is
||f_epsilon||Cj<=C_j epsilon^(-j-2), independent of delta,n,h.
The actual linear normal height s^2 delta f_epsilon costs at most
C_j epsilon^(-j-2) e_lead, where e_lead=s^2||L_delta||_X.
Forward/inverse ambient maps and physical normal/area changes are
also paid at each fixed order. The profile has no open zero patch.

This improves an initial source FAMILY, not merely one isolated
odd pairing. It does not extend automatically to the source after
moving B. Delta is an initial housing parameter, not an iteration
parameter; n and h are selected only after the profile and delta.

Still unpaid in this packet:

- The delta-dependent finite-grid remainder C_src(delta)s^3 must be
  compared to s^2 delta, with the full feedback/phase/chart constraints.
- At one same positive h, the actual complementary field, all normalized
  columns, the original load, full Gram and all three coefficients in
  P(37)--(38) must satisfy a relative bound against s^2 delta.
- A finite nonlinear outer-step remainder must be paid against the
  actual pre-update residual. R29's M/L and first-reuse module are
  deliberately not re-proved or assumed here.
- The next physical B, q_B, operator, continuation and complete residual
  need a new source-family characterization and affordable real price.
  The original parallel-housing family is not an invariant class.

Route worth continuing: YES, after independent whole review.
Recommended next step: main should arrange the whole-object review and,
if warranted, its sole scheduled native gate; then test the actual
new-target representation under ordinary outer motion, rather than
repeating the initial angle argument. No recurrence or exact CB pair
is claimed.

Gate rule: the exact PARALLEL12_COMMON.md in the activation directory
states, "No native fact_submit authorized in these expansion probes;
no automatic successor. Main schedules the sole gate later."
This instruction controls this bounded return. All new mathematical
claims remain author-level until such a gate accepts the whole object.


<!-- END RESULT.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Self-audit and stress tests

AUTHOR_UNVERIFIED. This is an author check, not independent verification.

1. Original load and sign. Native be009 (2.2) gives 4pi P^infinity(-d)=q_C.
   Contracting the REAL point row with c0^* yields conjugate(g), whereas
   D c0 yields g. P(16) has -delta|q|^2 and the real curvature coefficient
   -3H|q|^2/2. The full far-field cross term has two minus signs and a
   positive delta^2 product before its subtraction in r_delta.
2. Normal versus area. The scalar pullback q_delta has derivative
   Lambda_B q+Hq for inward speed -1. Its physical area is NOT included.
   DPsi^-T nu=nu for the parallel map; J_delta/J0 belongs only in the
   integral. The point-source weight J_delta is counted exactly once.
3. Rate countertest. Limits alone are inadequate: g=-delta+i delta^(3/2),
   q_delta=1 satisfies both proposed leading limits, but the imaginary
   product is -delta^(3/2), not O(delta^2). GM bd5fca446c25ae2b records
   this weaker-inference counterexample. It is not an actual-PDE example.
   The present proof uses the native quadratic scalar shape remainder
   and the actual analytic third-order trace remainder, excluding it.
4. Full denominator. gamma is positive by actual outgoing uniqueness.
   The complete three-column Gram is controlled after the scaling
   diag(delta,delta,1). It is not bounded below uniformly without that
   scaling. Cross entries with column three vanish only by exact
   symmetry; all finite-h third coefficients remain in the unpaid error.
5. Full passive component. P(21)'s exact integral is -1. Bounded does
   not mean negligible. The real constant -r_* remains in the profile
   and the even source remains in Z and all norms.
6. Exact observation. The half-turn is isometric for every individual
   Cartesian multiindex and every spherical tensor term. No arbitrary
   rotational invariance of the Cartesian norm is asserted. The
   separated Green loads pay volume derivatives through order two;
   indexed plane tests pay the complete FF4 H2 term.
7. Relative signal. Actual Poisson singularity proves z>0 before using
   any remainder as a relative error. O(delta) for L_delta/delta is
   O(delta^2) for L_delta. Neither a weak absolute error nor an
   unspecified odd-only angle is substituted.
8. Analytic selection. Heat smoothing is positive convolution in angular
   coordinates, not physical area. The resulting physical-mass error
   is paid by P(26)--(27). The Fourier multiplier proves analyticity
   without a finite-frequency truncation of physical observations.
9. Cost scale. sigma depends on the requested fixed epsilon;
   delta<=delta_epsilon is then chosen before n,h. The height amplitude
   is s^2 delta, not s^2 or e/delta. Its Cj cost is linear in e_lead.
   Actual e differs from e_lead until finite-source and finite-h
   errors are paid. P Section 7 states the exact comparison.
10. Geometry. Only the outer body's map is applied to it. The inner
    complete material, six roots, channels and reach are unchanged.
    A cutoff supported on a collar may overlap the inner position,
    but the independent inner map is identity. Gap and ambient inverse,
    complete reach, normal and area costs are accounted for.
11. Scope. This is one full INITIAL source-family theorem for fixed B.
    The executed new B generally loses the half-turn structure and
    does not inherit the old W. No new-target, first-reuse, invariant
    controller, all-control impossibility, or original counterexample
    is inferred. N51/N55 failed upper certificates do not provide lower
    prices for this actual real outer control.
12. Dependencies and process. Every carrying source is a native fact
    retrieved directly. The proof internally reconstructs the needed
    R27/R29 leads. No native submission, mathematical computation,
    subagent, protected-store mutation or outward publication occurred.


<!-- END SELF_AUDIT.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "status": "AUTHOR_UNVERIFIED",
  "worker": "closureprice",
  "branch": "EXPAND12_FULL_SOURCE_PRICE",
  "order": [
    "Fix original k,d,unit p,B,Cartesian X/Y_plus and native analytic W.",
    "Choose theta_* from actual q_B phase and nonzero antipodal value; define y,J,Q,gamma,r_*,Z,z.",
    "Fix full exterior collar map, weak sphere45/k and its uniform inverse/kernel constants.",
    "Choose preliminary gap bounds for the actual trace/conormal expansions, gamma denominator and complete scaled Gram; derive C_r,C_L.",
    "Choose delta_0 additionally satisfying C_L delta_0<=z/2.",
    "Given epsilon in (0,1/4], choose sigma,tau and delta_epsilon from P(28); choose the ONE real analytic f_epsilon.",
    "Select any initial delta in (0,delta_epsilon], restrict available collar width to 4delta if needed.",
    "Only then select finite even n, s=2pi/n, all rows/routes/feedback/control patches and all same-design restrictions.",
    "Only then select one strictly positive h at the actual six-root; h is fixed during any future motion."
  ],
  "uniform_delta_range": "0<delta<=delta_epsilon; no arbitrary-accuracy assertion at fixed positive delta.",
  "constants": {
    "gamma": "|| (E_B q_B)^infinity ||_L2^2 >0, ordinary far field",
    "r_star": "Exact real formula S(2), includes full original load and radiation cross term",
    "z": "||-J q_B(y)Obs(P_B,y-P_B,Ty)/2||X >0",
    "preliminary_delta": "Minimum of fixed collar/map bounds, (2K0 C_operator)^-1, phase margins divided by their Taylor constants, gamma/(2C_E), lambda_min(G_*)/(2C_Gram), available_width/4, 1/(2k); constants are defined on a preceding fixed compact small map interval.",
    "delta_0": "Further minimum with z/[2(1+C_L)]; C_L comes from bounded quotient on the preliminary interval, so no circular choice.",
    "sigma": "min(sigma_0, epsilon*z/[12*(1+C_loc)])",
    "delta_epsilon": "min(delta_0, epsilon*z/[12*(1+C_L)])",
    "sqrt_tau": "min(1, epsilon*z*sigma^3/[12*(1+C_an)])",
    "F_j": "|r_*|+J*A_j*B_j/J_min * sigma^(-j-2)",
    "C_upper": "||Z||Y_plus+C_L*delta_0",
    "a_geom": "P(34): min(c1*sigma^3, eta_B*sigma^4/(1+V_2), rho0*sigma^2/[4*(1+V_0)])"
  },
  "paid": {
    "passive": "r_delta=r_*+O(delta), uniformly bounded",
    "full_target": "||L_delta/delta-Z||Y_plus<=C_L delta",
    "signal": "(z/2)delta<=||L_delta||X<=||L_delta||Y_plus<=C_upper delta",
    "relative_domain": "||L_delta||Y_plus/||L_delta||X<=2C_upper/z",
    "real_analytic_approximation": "One f_epsilon for every eligible delta; error <=epsilon ||L_delta||X/delta in full Y_plus",
    "linear_price": "||s^2 delta f_epsilon||Cj<=2 F_j e_lead/z, e_lead=s^2||L_delta||X",
    "ambient_inverse": "C_j s^2 delta sigma^(-j-2), P(30)--(31)",
    "normal_area": "C_j s^2 delta sigma^(-j-3), P(32)--(33)",
    "gap": "At least 3delta/4 if s^2 F_0<=1/4; inner complete geometry unchanged"
  },
  "unpaid": {
    "source": "C_src(delta)s<=eta(z/2)delta, plus every actual affc initial phase/chart/feedback/route condition",
    "physical": "Full same-root error P(37)--(38)<=eta s^2(z/2)delta at one positive h; no uniform-in-delta h modulus",
    "nonlinear": "Actual finite outer response remainder against e_actual, not supplied by the linear price",
    "new_target": "A source/real-price characterization for the actual moved B and its next residual; old W and parity are not inherited",
    "iteration": "No invariant return, nonstalling, summability, positive limiting separation or exact pair"
  },
  "gate": {
    "authorized": false,
    "rule": "PARALLEL12_COMMON.md reserves the sole native gate to main; no automatic successor."
  },
  "mathematical_computation": false,
  "external_refs": []
}


<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SOURCE_LEDGER.md -->
# Exact source and reading ledger

Status of new candidate: AUTHOR_UNVERIFIED. Historical AUTHOR headers
inside native fact text do not override its native graph membership.

| Source | Actual reading and carrying scope |
|---|---|
| affc6ad13adab66d | Full native statement read; proof Sections 1 and 4 plus adjacent source/physical-transfer passages read. Complete full-source definitions S5--S6, fixed-delta O(s^3) remainder, full three-column passive convention, and finite-h bookkeeping are used. No uniform-in-delta source constant or new nonlinear module is inherited. |
| be009316fe50f7a8 | Native statement/proof retrieved; proof Sections 1--2 read completely. Actual original torus, analytic inward W, physical-area Poisson kernel, original-load reciprocity (2.2), full real Gram and optical identity (2.3) carry the proof. Later cavity/cell sections are not re-reviewed or extended. |
| 9c6765dbbdd8695f | Full native statement read; Part I Sections 1,2,4 and Part II read in full, with the fixed weak-inverse setup recalled through those exact sections. Carries actual scalar shape derivative, quadratic H4/normal-trace remainder, complete smooth-kernel and singularity mechanisms. The moving indexed-load Y_plus estimates are proved internally, not borrowed from an author draft. The entire 146k-character historical source appendix was retrieved but is NOT claimed freshly read in full. |
| edce6d1507222d53 | Native statement retrieved and part 1 read for original exterior/Green/FF4 conventions. No further translation-rotation theorem is used. |
| GM6ef47091c14bfd73, R27 | Full entry retrieved; relevant initial S definitions and small-gap mechanism recalled. AUTHOR awareness only, no premise. |
| GM0c19a97de21509fd, R29 | Full entry retrieved; S1--S6 and P1--P3 read completely. Their phase/Poisson/parity technique is internally reconstructed in the new proof. No claim of a fresh whole review of R29 or inheritance of its M/L/first-reuse conclusions. |
| GMc205f20fad8ecfd9; GM4ae597c8a29173a4 | Main's speculative full-source lead and whole-R27 advice read; neither is correctness evidence. |
| GM50126645108fbcc0, N51 | Complete entry retrieved; statement and common-price limitations read. Failed upper certificates are not lower bounds. |
| GMdc73edd0ad5c6164, N55 | Complete entry retrieved; statement and strain/compensation limitations read. Its specific strain diagnostic does not exclude the present outer-only real profiles. |
| GM170d9b41cc70945e | Search summary read: parity alone cannot control an unbounded even component. No proof step uses this unverified diagnostic. |

Direction files read: local TASK.md; exact activation
PARALLEL12_COMMON.md; PROBLEM.md; current opening of OPERATOR.md;
expert_guidance/GUIDANCE.md in full (overlapping chunks); and the
pinned PHAROS_LONG_TERM_TASK.md in full. The common contract was
initially sought in the worker directory, then resolved at the
activation directory identified by TASK's shared-memory source.
GM81538b12343a4b42 is superseded by GMe210649b2ffe970c.

Skills applied: query-memory, obtain-immediate-conclusions,
direct-proving, and construct-counterexamples. verify-proof was read;
its submission step is not invoked because the more specific current
task contract explicitly prohibits native submission in this probe.
The full candidate is preserved for main's later whole gate.

No new external theorem is used independently of the named native
facts, so no external_refs entry is required for this candidate.
The heat smoothing estimates are proved directly by the Gaussian
kernel and its Fourier multiplier. No mathematical machine check was
used; file assembly, byte comparisons and hashing are administrative.
No other worker's private memory, home configuration, unrelated project
or protected truth-store file was scanned or edited.


<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN STATE_DELTA.json -->
{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED_COMPLETE_CANDIDATE",
  "worker": "closureprice",
  "assignment": "Full leading source defect and real outer price",
  "new_facts": [],
  "native_submissions": 0,
  "gate_in_flight": false,
  "subagents_spawned": 0,
  "mathematical_computations": 0,
  "route_worth_continuing": "yes",
  "main_problem": "Exact legal original CB counterexample unresolved",
  "first_unproved_arrow": "Transfer this source-family structure to the actual next residual after moving B, with finite-h and nonlinear relative errors paid.",
  "automatic_successor": false
}


<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  A["be009: actual W, load, full Gram"] --> N["Full-source family candidate — AUTHOR"]
  B["9c: scalar shape calculus, complete kernels"] --> N
  C["affc: complete leading-source definition"] --> N
  D["edce: original exterior and FF4 conventions"] --> N
  N --> R["Uniform real analytic LINEAR price and geometry"]
  R -. "unpaid finite-h / nonlinear / new-target terms" .-> H["Actual next-state reusable controller — OPEN"]
  H -. "unpaid invariant iteration / legal limit" .-> G["Exact original CB counterexample — OPEN"]


<!-- END DEPENDENCY_GRAPH.mmd -->



