# C2 continuation02 — compatible stress dual for the full negative budget

AUTHOR/UNVERIFIED. Same Stage08, original T0/account/model. The explicit
quota continuation override has been read. No native submission, descendants,
physical construction, or mathematical computation. All old bodies preserved.

## First formulas saved near the 2026-10-13 04:21 UTC clock reading

For the actual own field U, put H=Re(grad U tensor grad bar U), r=|U|^2,
and Q=G minus the closed prescribed collar. The complete cost is

    N(X,a)=int_Q [tr(H M_-)+r W_-]
             +int_Gamma |q|^2(-X.nu)_+,
    M=2 sym DX+(a-div X)I,
    W=k^2(div X-a)-Delta a/2.

For every measurable Z,z,b with 0<=Z<=H, 0<=z<=r and 0<=b<=|q|^2,

    N(X,a)>=-int_Q [Z:M+z W]-int_Gamma b X.nu.       (D1)

The SHARP convex support minorant at each point is

    sup_(0<=Z<=H,0<=z<=r)(-Z:M-z W)
      =tr((H^(1/2) M H^(1/2))_-)+r W_-.

This is in general strictly below tr(H M_-)+r W_-. We must not assert
the latter is convex. No Schur inverse or desired infimum is introduced.

The simultaneous interior adjoint equations needed for a genuine dual are

    K=2Z-(tr Z-k^2 z)I,
    div K=0,
    Delta z/2+k^2 z-tr Z=0.                         (D2)

These follow by varying X AND a in (D1); the Delta z term cannot be
discarded. Boundary and interface conditions, and evaluation on the
actual physical choice Z=H,z=r,b=|q|^2, are being derived next.

Current first unpaid implication: the dual is a LOWER certificate. It
does not furnish the requested upper comparison by E_s/2+E_D/k.

## 1. Exact pointwise support inequality and the nonconvex remainder

All matrices below are real symmetric and all contractions are real
trace contractions. Write U=u+iv, D=(grad u,grad v), and w=(u,v)^T.
Thus H=DD^T, r=w^T w, and tr(H M_-)=grad bar U.M_-grad U. The full
own-wall density is h=|q|^2. No covariance is replaced by tr(H)I.

For arbitrary M,W and 0<=Z<=H, 0<=z<=r,

    tr(H M_-)+r W_- >= -tr(ZM)-zW.                    (D3)

Indeed its EXACT slack is

    tr((H-Z)M_-)+tr(ZM_+)+(r-z)W_-+zW_+.             (D4)

Every term is nonnegative: tr(AB)>=0 for A,B positive semidefinite,
as seen by diagonalizing either factor. This requires neither
commutation nor operator convexity. At a wall, with t=X.nu and
0<=b<=h, the additional exact slack is

    h(-t)_+ + bt = (h-b)(-t)_+ + b(t)_+.             (D5)

The sharp independent linear support bound in (D3) is

    Phi_H,r(M,W)=tr((H^(1/2) M H^(1/2))_-)+r W_- .  (D6)

To prove this including singular H, diagonalize H. If 0<=Z<=H then
Z kills ker H (a positive matrix with zero quadratic value on a vector
kills that vector), and Z=H^(1/2) Q H^(1/2) with 0<=Q<=I on range H.
Maximizing -tr(Q H^(1/2)MH^(1/2)) selects precisely its negative
spectral subspace. The scalar interval separately selects z=r when
W<0 and z=0 when W>0. All expressions are finite-dimensional and
continuous; measurable maximizers can be taken as spectral projectors.

Moreover these are ALL homogeneous linear minorants: testing a proposed
minorant -tr(ZM) on M>=0 forces Z>=0, and testing on M<=0 forces Z<=H.
The scalar tests force 0<=z<=r. Thus no larger convex support function
can be obtained by forgetting differential compatibility. Its missing
matrix cost is explicitly

    tr(H M_-)-tr((H^(1/2)MH^(1/2))_-)
      = [tr(H|M|)-tr|H^(1/2)MH^(1/2)|]/2 >=0.         (D7)

The original integrand is in general NOT convex. This is a matrix
check, not a physical counterpair: take H=diag(1,0), A=diag(0,1), and
B=[[-1,1],[1,-1]]. Then tr(HA_-)=0, tr(HB_-)=1, whereas

    tr(H((A+B)/2)_-)=1/4+3/(4sqrt(5))>1/2.

Embed these two-by-two matrices by a zero third row/column if desired.
For their mean the relaxed value (D6) is exactly 1/2. Hence a duality
claim for the original cost cannot be obtained from its pointwise
convex relaxation without also paying (D7).

There is a useful more tightly coupled support bound. The actual
four-by-four field covariance is

    C=[D;w^T][D;w^T]^T
      =[[H,grad r/2],[grad r^T/2,r]].

For any 0<=R<=I_2, put Z=D R D^T, z=w^T R w. The corresponding
four-by-four matrix [D;w^T]R[D;w^T]^T lies between 0 and C; its off
diagonal entries are not declared independent. Define

    E_U(M,W)=D^T M D+W w w^T.

Then, pointwise,

    tr((E_U(M,W))_-) <= Phi_H,r(M,W)
                             <= tr(H M_-)+r W_-.        (D8)

The first term is the support maximum over this SAME R in both blocks.
For a variable R(x), that pointwise maximum is not yet a differential
dual certificate. Section 5 gives all of its bulk defects explicitly.

## 2. The complete differential range of (M,W)

The primal coefficients must come from ONE real smooth pair, with
X-d and a compactly supported, and the prescribed pair on a full
neighborhood of the closed collar. They cannot be optimized pointwise.

Here is an exact compatibility test on the FULL ambient R^3, useful
also for locating what an own-domain-only test would omit. Let m=tr M.
Any legal pair necessarily satisfies

    div X=3a-m,
    (-Delta+4k^2)a=2(W+k^2m),
    E:=sym DX=[M+(2a-m)I]/2.                            (D9)

The unique decaying solution of the middle equation is

    a(x)=2 int_R3 exp(-2k|x-y|)/(4pi|x-y|)
                                      [W(y)+k^2m(y)]dy. (D10)

This kernel is checked directly: off zero its radial Laplacian is
4k^2 times itself, and its -Delta flux through a shrinking sphere is
one. Integrating the homogeneous equation against its solution gives
uniqueness for a decaying smooth solution, by truncation. Thus (D10)
is not an optional freely chosen scalar. For a compact multiplier it
must actually be compactly supported; exponential decay alone is not
enough.

Once a is compact, the remaining full-space condition is the Saint
Venant system, written here without a topological shortcut:

    partial_k partial_l E_ij + partial_i partial_j E_kl
     -partial_i partial_l E_kj -partial_k partial_j E_il=0
                   for every i,j,k,l.                  (D11)

For completeness (D11) is sufficient on R^3. The one-form with k
component partial_j E_ik-partial_i E_jk is closed by (D11). Integrate
it to an antisymmetric omega_ij; integration around rectangles, then
subdivision of a spanning surface, proves path independence in R^3.
Choose its additive constant to be zero outside a ball containing
supp E. Next each row of E+omega is a closed one-form, since

    partial_k omega_ij=partial_j E_ik-partial_i E_jk.

Integrate these rows to Y_i and choose the exterior constants zero.
Then DY=E+omega, sym DY=E, and Y is compactly supported. Smoothness
follows from the displayed derivatives. The exterior of a ball is
connected, so the choices do make both omega and Y zero there. Two
compact solutions differ by a rigid motion, which must be zero:
sym DY=0 implies its second derivatives vanish by the same formula.

Consequently (D9)--(D11), compactness of (D10), and the direct checks

    Y=V_loc-d, a=a_loc near the closed collar

are necessary and sufficient for smooth compact M,W on all R^3 to
be the coefficients of a legal pair X=d+Y,a. No field U is extended
into material in this test; only mathematical multiplier coefficients
are defined there. If M,W are given only on an own exterior, one must
still supply a global extension passing these tests, or equivalently
all period and boundary compatibility data. Local Saint Venant
equations on a domain with handles are not asserted sufficient.

## 3. A genuine weak dual, including every interface and scalar trace

Fix one own exterior and Q=G minus the closed collar. Integrals over
Q retain all its components and all hidden fluid. Take locally
integrable Z,z satisfying the bounds in (D3), and measurable b on the
ENTIRE original wall with 0<=b<=h. All pairings below are finite for
compact coefficient perturbations. Set, as ambient distributions,

    A=1_Q Z, zeta=1_Q z,
    K_Q=2A-(tr A-k^2 zeta)I,
    R_X=div K_Q-b nu delta_Gamma,
    R_a=-tr A+k^2 zeta+Delta zeta/2.                    (D12)

Choose a fixed closed collar neighborhood K on which the prescribed
multiplier pair is fixed. The complete admissibility condition is

    <R_X,Y>+<R_a,c>=0

for EVERY smooth compact Y,c vanishing near K. Equivalently both
residual distributions are supported in K. This condition is exact,
not just an interior PDE. For any two legal pairs with the same
prescription, integration by parts shows that

    L_Z,z,b(X,a)=-int_Q[Z:M+zW]-int_Gamma b X.nu         (D13)

has the SAME value: their difference is the pairing in (D12). Thus
any explicit feasible triple supplies a genuine lower certificate
N(X,a)>=L_Z,z,b(X_0,a_0) for the entire legal class, evaluated at any
one legal reference pair. No minimizer, strong duality, or attainment
of a desired infimum is assumed.

If the prescription is only stated near closure(Omega) with no common
neighborhood fixed for the class, require the residuals to be supported
in closure(Omega) itself. The physical certificates below meet this
stronger condition, so their bounds apply to that full legal class.

If a free piece of the original wall is smooth and Z,z have smooth
one-sided traces there, the distribution condition reduces to ALL of

    div K=0,        -tr Z+k^2z+Delta z/2=0  in Q,
    K nu=b nu,      z=0,   partial_nu z=0 on Gamma.     (D14)

Indeed variation in X gives the traction condition; integration of
(z/2)Delta a twice gives independent coefficients of the trace of a
and of its normal derivative, hence both scalar traces. On any free
interior interface, traction, z, and its normal derivative must match.
On an interface lying in the prescribed collar these boundary pairings
are loads, not zero conditions. Formula (D12) also covers corners,
intersection curves, or interfaces where such trace language is
inconvenient; it is the definition used in the proof.

This simultaneously enforces the vector and scalar adjoint of the
actual map (X,a)->(M,W). In particular satisfying div K=0 alone is not
a certificate. The explicit primal range test in Section 2 and this
weak adjoint test describe the two sides of the same coupled map.

## 4. Physical stress calibration, exact slack, and the measured gap

Take the concrete physical triple

    Z=H, z=r on Q,             b=|q|^2 on ALL Gamma.   (D15)

The actual Helmholtz equation gives, by differentiation,

    Delta r/2=tr H-k^2r,
    T=2H-(tr H-k^2r)I,             div T=0.            (D16)

On the complete Dirichlet wall, grad U=q nu, r=0,
partial_nu r=0, and T nu=|q|^2nu. Thus this triple satisfies
all (D14) conditions on every free wall. More globally, zero extension
of the full own-field tensors, WITHOUT removing the collar, obeys

    div(1_G T)=|q|^2nu delta_Gamma,
    -1_G tr H+k^2 1_G r+Delta(1_G r)/2=0.              (D17)

The two zero scalar traces remove both possible boundary distributions.
Removing Omega only adds residuals supported in its closure. This
proves the precise distributional certificate (D12), including the
other collar side when that side lies in this obstacle's own fluid.
Nothing is identified across hidden common-fluid components.

Let

    I_s=int_Omega_s [grad bar U.M_loc grad U+W_loc|U|^2].

The entire accepted collar identity of f8b gives I_s=C(s)-P_s and
I_s>=E_s/2. The force identity and compact multiplier current give

    L_H,r,h=Fwd+I_s=:A_s.                              (D18)

For a direct sign check, on the full own exterior
int_G B_(X,a)(U)+int_Gamma X.nu |q|^2=-Fwd.
Subtracting the collar integral and changing sign gives (D18).
This is the full prescribed-collar value, not merely its energy bound.

For EVERY legal X,a define the completely explicit positive slack

    P(X,a)=int_Q [tr(H M_+)+r W_+]
                       +int_Gamma h(X.nu)_+.

Equations (D4)--(D5) now give the exact same-state comparison

    N(X,a)=Fwd+I_s+P(X,a),
    N(X,a)-(E_D/k+E_s/2)
                =Fgap+(I_s-E_s/2)+P(X,a)>0.            (D19)

This does not establish uniqueness: the desired independently derived
upper bound would contradict the necessary identity, and is still
missing. It does show precisely what the physical dual certifies and
which explicit nonnegative slack an upper-bound construction must
handle. There is no freedom to shift a favorable matrix term into W
without preserving the scalar equation in (D14).

The universal lower in (D19) agrees with the accepted f8b/84c2 lower
demand. The new content here is its fully compatible dual realization,
the correct convex support relaxation and its lost cost, and the
stronger explicitly optimized physical certificates below. We do not
claim the already accepted inequality as a new fact.

## 5. Correlated real/imaginary stresses and their measured evaluation

For any CONSTANT real symmetric 0<=R<=I_2 define

    Z_R=D R D^T, z_R=w^T R w,
    b_R=(Re q,Im q)R(Re q,Im q)^T.                     (D20)

All pointwise bounds hold, and polarization of (D16) proves BOTH bulk
equations and ALL wall traces. This is a genuine family of feasible
duals built only from the two real components of the one original
field. A constant phase rotation or real combination is a mathematical
test, not a second physical incidence.

Why the qualifier CONSTANT matters: if R=R(x) is smooth, the exact
interior residuals are

    (R_X)_i=2 sum_l (partial_i w)^T R_l partial_l w
       -sum_l (partial_l w)^T R_i partial_l w+k^2w^T R_i w,
    R_a=2 sum_l (partial_l w)^T R_l w+(1/2)w^T(Delta R)w,
    R_i=partial_i R.                                   (D21)

Product differentiation proves these expressions; terms containing
Delta w=-k^2w and Hess w cancel. Thus maximizing the local two-by-two
support in (D8) by an arbitrary R(x) would incur exactly these unpaid
forces. For R=fI they read R_X=T grad f and
R_a=grad f.grad r+(r/2)Delta f. The full wall conditions alone do not
annihilate these bulk terms.

Here the constant-R certificate can be evaluated from measured and
collar data, with no unknown source inverse. Let

    W_d=int_Gamma (d.nu) (Re q,Im q)^T(Re q,Im q),
    G_s=int_Omega_s [D^T M_loc D+W_loc w w^T],
    D_s=-W_d+G_s.                                     (D22)

Its value is exactly tr(R D_s). Trace W_d=-Fwd, and trace G_s=I_s.
For an explicit reference calculation, compact perturbation of the
translation gives int_G B_R(X,a)+int_Gamma b_R X.nu=tr(RW_d):
the difference from X=d,a=0 has zero exterior flux by the conserved
real-component stress. Removing the prescribed collar adds
tr(RG_s). The translation itself need not obey the collar prescription
to serve in this calculation; every evaluated X,a does obey it.
The missing complex entry in W_d is also measured:

    int_Gamma (e.nu)q^2=-2ik(d.e)F(-d)   for every real e. (D23)

This uses the SAME known full FF4, at its backward observation point.
It requires no incident-direction derivative. Here is its complete
proof with sign and normalization. The original derivative
v_e=(e.grad-ik d.e)U is outgoing, has boundary value (e.nu)q, and
far field F_ve(omega)=ik[e.(omega-d)]F(omega). For any outgoing w
with boundary g on this same own wall, Green's representation and
the normalization Phi=exp(ik|x-y|)/(4pi|x-y|) give

    F_w(-d)=int_Gamma[g partial_nu p-p partial_nu w].

One can verify the sign by the exterior Green formula
w=Dg-S(partial_nu w). The ordinary bilinear (not Hermitian) Green
identity between w and the original outgoing s gives
int_Gamma[w partial_nu s-s partial_nu w]=0: its far-sphere integral
tends to zero because the equal outgoing ik terms cancel, and all
remaining terms are O(1/R). On the wall s=-p, so this identity changes
the preceding expression to F_w(-d)=int_Gamma g q. Set w=v_e and
evaluate its displayed far field at -d to obtain (D23).

All fields in this argument live on the original own exterior; no
solution in the material, extra datum, or interior inverse enters.
Smoothness and differentiated far-field expansions follow either by
differentiating the accepted compact original-source representation
or by its kernel directly. Every complete wall component is retained.

Define the explicit complex collar functional

    J_s=int_Omega_s [grad U.M_loc grad U+W_loc U^2],
    beta_s=2ik F(-d)+J_s,       A_s=Fwd+I_s.

Then (D22)--(D23) give the ENTIRE real two-by-two matrix

    D_s=(1/2)[[A_s+Re beta_s, Im beta_s],
               [Im beta_s, A_s-Re beta_s]].            (D24)

Its eigenvalues are (A_s+/-|beta_s|)/2. Since A_s>0 at the actual
conditional collar, the best value in this EXPLICIT constant-R
physical family is

    Dphys_s=tr((D_s)_+)
          =A_s+(|beta_s|-A_s)_+/2.                     (D25)

This is a two-by-two spectral calculation, not the infimum of the
unknown primal budget. It is attained by R=I when |beta_s|<=A_s,
and otherwise by the rank-one projector onto the positive eigenline.
That line has angle arg(beta_s)/2. Hence the certificate itself,
not just its value, is explicitly constructed from actual data.

For the selected R=R_* the full upper/lower gap is also exact. Put

    S_R=int_Q {tr((H-Z_R)M_-)+tr(Z_R M_+)
                         +(r-z_R)W_-+z_R W_+}
       +int_Gamma{(h-b_R)(-X.nu)_++b_R(X.nu)_+} >=0.

Then for EVERY legal multiplier

    N=Dphys_s+S_R*,
    N-(E_D/k+E_s/2)=Fgap+(I_s-E_s/2)
                         +(|beta_s|-A_s)_+/2+S_R*.      (D26)

This identifies all slacks; no favorable upper sign is inferred.
Both original obstacles have the SAME D_s, because their measured F
is the same, and their collar field U is the same on Omega_s subset E.
Their S_R* may differ and includes their separate hidden fluids.
Consequently any convex combination of their budgets keeps exactly
the same Dphys_s lower certificate. Opposite-wall cancellation cannot
remove it.

Within this explicit family one can give a useful sharp comparison
before knowing any additional collar phase. For sufficiently small
collars G_s is positive semidefinite: M_loc is uniformly positive
definite (its limiting diagonal is (1,1,3) or (4,4,2)), W_loc is
bounded, and angular Dirichlet Poincare gives
int_Omega |f|^2<=C s^2 int_Omega |grad f|^2 for every real combination
f of u,v. The last estimate follows directly by integrating f_phi
from a zero side across the bounded angular interval, then inserting
the metric factor lambda_c^2 rho^2; its constant is uniform in small s.
Thus the possibly negative bounded W term is absorbed by the positive
gradient term. This also gives finite explicit geometry constants

    E_s/2 <= I_s <= C_loc E_s,
    C_loc=sup_Omega||M_loc||+C s^2 sup_Omega|W_loc|.     (D27)

Put T_F=Fwd+(2k|F(-d)|-Fwd)_+/2=tr((-W_d)_+). The support formula
and 0<=G_s imply

    max(Fwd+I_s,T_F) <= Dphys_s <= T_F+I_s.             (D28)

Proof: 0<=tr(RG_s)<=tr G_s for 0<=R<=I; take the exact maxima and
also use R=I for the first lower bound. Both bounds are sharp as
matrix comparisons; no upper bound on the primal N follows from the
upper bound on Dphys_s. In particular the exact comparison with the
requested E_D/k scale is already the strictly positive one in (D26).

## 6. The actual phase current fails the missing scalar condition exactly

This explains why the current cannot be substituted for the full
physical stress in (D15) without a new payment. Let

    J=Im(bar U grad U),       rH=(grad r tensor grad r)/4+J tensor J.

The identity is direct expansion in u,v. For epsilon>0 the smooth
choice Z_epsilon=J tensor J/(r+epsilon^2) obeys 0<=Z_epsilon<=H even
at zeros. If one keeps z=r, its scalar adjoint defect is exactly

    -tr Z_epsilon+k^2r+Delta r/2
                  =tr(H-Z_epsilon)>=0.                (D29)

It is NOT zero in general. More strongly, in any free region, every
feasible dual with z=r must have Z=H: the scalar equation and (D16)
force tr(H-Z)=0, and H-Z>=0 then forces the entire matrix to vanish.
Thus the scalar density cannot stay saturated while the unfavorable
amplitude part of the gradient covariance is removed.

Off the actual zero set write locally U=R exp(i theta), R>0. This is
only a local derivative notation, not a global phase chart. With
Z_phase=R^2 grad theta tensor grad theta and z_phase=R^2, the full
stress residuals are

    R_a=|grad R|^2,
    div K_phase=(k^2-|grad theta|^2)grad(R^2)
                         =-2(Delta R)grad R.           (D30)

The proof uses div(R^2 grad theta)=0 and
Delta R+(k^2-|grad theta|^2)R=0. The complementary amplitude pair
Z_amp=grad R tensor grad R,z_amp=0 has precisely the opposite
scalar and vector residuals. Only their sum is the physical
certificate. Formula (D29) is the nonsingular version valid globally;
no phase winding or zero set is removed by (D30).

MAIN04/05 and continuation01 had already identified costs for specific
normalized-phase multipliers. Here their proposed favorable current
split also has an explicit dual obstruction: the missing covariance
is exactly a nonzero scalar residual. This does not impose their
thin-layer or vortex fee on the nonsingular J/k architecture or on
all compact multipliers.

## 7. Evaluate the dual on C1's explicit full angular functional

Exposure: C1 continuation02 PROOF.md, formula (A1), was actually read
at the 04:26:58 UTC tool point while still a working author draft.
Only its printed full functional is used here. The argument below
independently checks its dual value, including the scalar Laplacian,
the full three-by-three matrix and both rays of the own wall. It is
not a verification of another author's uncompleted manuscript.

Fix theta. Let the own tangent fluid be the full half-plane H_j with
angle interval I_j of length pi. Let K be the common sector with
0<t<1 and angle interval I_0 of length ell_0. The actual leading
harmonic polynomial is g=t^m sin(m phi), m>=3. The endpoints of both
I_j and I_0 are its zero rays, as required by the actual wall jet.

Use a fixed smooth compact profile
Z=F e_t+G e_phi+L e_theta and scalar b, smooth in scaled Cartesian
coordinates (including t=0) and smoothly dependent on theta. It is
equal to (-sigma t e_t,a_*) on a full neighborhood of the closed K,
where a_*=1 or 4, and vanishes outside a fixed disk. Put

    Dv=F_t+(F+G_phi)/t,
    B3=[[2F_t+b-Dv, G_t+(F_phi-G)/t, L_t],
        [G_t+(F_phi-G)/t, 2(F+G_phi)/t+b-Dv, L_phi/t],
        [L_t,L_phi/t,b-Dv]],
    Delta_2 b=b_tt+b_t/t+b_phiphi/t^2,
    v_m=(sin(m phi),cos(m phi),0).

This is precisely C1's full matrix, NOT a selected transverse scalar.
Its complete angular negative functional is

    C_j[Z,b]=int_Theta |A(theta)|^2 {
       int_(H_j minus K) [m^2 t^(2m-1) v_m^T(B3)_-v_m
             +(t^(2m+1)/2)sin^2(m phi)(Delta_2 b)_+]
       +m^2 sum_boundary I_j int_0^infty
                         t^(2m-2)(-Z.nu_j^0)_+dt }dtheta. (D31)

The material-outward normal nu_j^0 points INTO H_j. No part of the
two-ray original wall term is deleted. Define the matching POSITIVE
functional by the equally explicit expression

    S_j[Z,b]=int_Theta |A(theta)|^2 {
       int_(H_j minus K) [m^2 t^(2m-1) v_m^T(B3)_+v_m
             +(t^(2m+1)/2)sin^2(m phi)(-Delta_2 b)_+]
       +m^2 sum_boundary I_j int_0^infty
                           t^(2m-2)(Z.nu_j^0)_+dt }dtheta. (D32)

The concrete harmonic-stress dual gives the EXACT evaluation

    C_j[Z,b]= a_* m ell_0 ||A||_L2(Theta)^2/2 + S_j[Z,b],
    C_j[Z,b]>=a_* m ell_0 ||A||^2/2.                   (D33)

Proof. Regard g as independent of the axial coordinate, so its
three-dimensional covariance is grad g tensor grad g and its mass
is g^2. With k=0 they satisfy both dual equations (D16), including
Delta_2(g^2)/2=|grad g|^2. On each own boundary ray g=0 and
|partial_nu g|^2=m^2 t^(2m-2). Integration of the full compact current
over H_j therefore gives

    int_Hj [grad g.B3 grad g-(Delta_2 b)g^2/2]
         +int_boundary Hj (Z.nu_j^0)|partial_nu g|^2=0.

The outer boundary contributes zero since the profile is compact.
The inner circle at t=epsilon contributes O(epsilon^(2m)); hence
there is no omitted vertex flux. On K, the meridian part of B3 is
a_*I_2, its axial diagonal is a_*+2sigma, and Delta_2 b=0. Thus its
signed integral there is

    a_* int_K |grad g|^2
                   =a_* m ell_0/2.

Remove this positive collar term from the preceding complete identity,
then separate positive and negative spectral/scalar/wall parts.
They are exactly (D31)--(D32), proving (D33), including the arbitrary
axial profile L and all of its mixed matrix entries. No convexity of
B3->v_m^T(B3)_-v_m was used.

This is the exact dual value for the PRINTED angular functional,
not a proof that its lower constant is attained. The unused positive
functional S_j is given explicitly, so possible improvements over
the old radial constant still require controlling a stated quantity.

Here is the paid interface to the actual whole field. The background
printed by C1 is

    X_j^0=d+kappa(J_j/k-d), a^0=0,
    M_j^0=2kappa Im(bar U_j Hess U_j)/k
                               +R(J_j/k-d,grad kappa),
    W_j^0=k^2(J_j/k-d).grad kappa,
    R(v,z)=v tensor z+z tensor v-(v.z)I.

It is zero on the ENTIRE original wall, d outside a fixed ball, and
its actual negative budget is exactly

    N_j^0=Fwd+P_j^0,
    P_j^0=int_Gj [grad bar U_j(M_j^0)_+grad U_j
                                      +(W_j^0)_+|U_j|^2]>=0. (D34)

This follows directly from the full own-field stress identity, not
from optimizing any free source. The two hidden-fluid fields remain
separate in P_j^0.

For a FIXED smooth profile as above, the actual local realization has

    N_j(s)=Fwd+P_j^0+R_c s^(2m)C_j[Z,b]+O(s^(2m+1)).  (D35)

The usual scaling errors can be checked here without an unsigned
source substitution. In physical orthonormal frames the complete
matrix is B3+O(s); the scalar is
-(Delta_2 b)/(2s^2)+O(s^-1). The actual own-side field and transverse
gradient are s^m A g+O(s^(m+1)) and s^(m-1)A grad g+O(s^m);
its axial gradient is O(s^m). Volume is R_c s^2 t[1+O(s)] and the
actual boundary rays, normals and source traces differ from their
tangent values by O(s) in these scaled expressions. All constants
are uniform on the fixed compact profile support, and the exact
negative-part Frobenius Lipschitz estimate controls eigenvalue
crossings. These bounds give the printed O(s^(2m+1)) error separately
for matrix, scalar and both wall terms.

For exact legalization, inside the tube kappa=1 and X_j^0=J_j/k is
O(rho^(2m-1)). Add the physical vector sZ and, on a cutoff equal to
one near the prescribed collar, subtract X_j^0 and add the difference
between V_loc and its leading radial vector. The latter difference
is O(s^2) with derivative O(s), in the smooth physical collar frame;
it makes the prescription exact and only contributes to the displayed
error. The subtraction of X_j^0 has derivative O(s^(2m-2)); its
whole negative-energy contribution is O(s^(4m-2)), also within that
error for m>=3. The same bound covers the removed background collar.
All these corrections have fixed scaled smooth cutoffs. Scalar b
already equals a_* near the collar. Thus no physical field extension
into material is assumed; only the smooth multiplier is completed
there. Profiles depending on s with unbounded derivatives are outside
(D35).

Since the actual leading collar energy is

    E_s=R_c s^(2m) m ell_0 ||A||^2/2+O(s^(2m+1)),

the complete angular comparison is

    N_j(s)=Fwd+P_j^0+a_* E_s
                          +R_c s^(2m)S_j[Z,b]+O(s E_s). (D36)

It follows for each fixed admissible profile, and for convex
combinations of the two own budgets, that

    N_j(s)-(E_D/k+E_s/2)
       =Fgap+P_j^0+(a_*-1/2)E_s
                          +R_c s^(2m)S_j[Z,b]+O(s E_s)>0

for sufficiently small s. Thus the ENTIRE fixed smooth angular class
around this unchanged nonsingular current background cannot pay the
desired strict gap by its local interpolation. Angular freedom might
improve the radial coefficient, but its dual-certified leading fee
is still at least a_* E_s; a_* is 1 or 4, not below 1/2.

This is a scoped implementation conclusion. It does not exclude
different global backgrounds, profiles changing with s without the
stated derivative control, or every field-dependent multiplier. It
does not infer the conditional cosine entrance for general CB.

At the later 04:37:41 UTC read point, C1's completed author body had
independently reached the same complete identity (its A15), and had
additionally evaluated a concrete angular-window profile through the
ENTIRE functional. Its displayed finite-profile coefficient tends to

    Lambda_ang=L_rad/m+(m/ell_0)I_chi,
    I_chi=int t^(2m-1)chi,
    L_rad=m^2 int t^(2m-1)(-t chi'-a_*chi)_+
               +(a_*/2)int t^(2m+1)(chi''+chi'/t)_+.

Its counted angular transition has a full mixed-matrix fee m^2I_chi/2
per own field; the scalar angular term tends to zero only after being
estimated with sin^2(m phi) at the actual nodal ray. This is consistent
with (D31)--(D33): compared with the radial coefficient
pi L_rad/(m ell_0), it can be smaller while remaining >=a_*. No
unpaid cancellation of D36 follows from that reduction. This comparison
uses its explicit full functional and phase weights; no finite numerical
prototype or claimed optimized coefficient is imported as a premise.

Smooth multiplier extension, if needed in the construction, has an
elementary justification independent of physical material extension.
In finitely many smooth normal wall charts, extend a smooth one-sided
coefficient to negative normal n by the series sum_l n^l f_l(y)/l!
times cutoffs supported in |n|<epsilon_l, where f_l is its normal jet.
Choose epsilon_l decreasing sufficiently fast that every derivative
of order <=l-1 of the l-th term is bounded by 2^-l on each compact
chart. Every fixed-order derivative then has a uniformly convergent
tail. At n=0 its jets are exactly the prescribed f_l. A partition of
unity patches these extensions with the unchanged own-side coefficient.
This constructs a smooth test coefficient only; it asserts no PDE
or equality of original fields inside material.

## 8. Natural proof boundary and concrete unused next input

The requested genuine dual exists: (D15), and more sharply (D20)
with the explicit matrix selection (D24)--(D25). It enforces the
joint scalar/vector compatibility, the entire original wall, all
collar loads, and the full own fluid. The original budget's nonconvex
gap is explicit in (D7); it cannot be erased by a formal convex
optimization. The measured phase family yields the exact lower
comparison (D26), with its actual positive slack fully exposed.

The fixed angular interpolation has also been evaluated through its
FULL functional, not through one attractive matrix entry: (D33) and
(D36) retain scalar-Laplacian and all wall/source terms. It supplies
no upper comparison at the required E_D/k scale.

FIRST UNPAID IMPLICATION: an independent favorable same-state source
estimate sufficient for N<=E_s/2+E_D/k (or a strict-loss substitute).
Nothing here proves it, and neither a convex relaxation, a variable
phase projector with unpaid (D21), nor the full fixed angular class
around X_j^0 supplies it.

CONCRETE UNUSED NEXT INPUT: the actual plane-annihilated field
v=(d.grad-ik)U has measured outgoing energy E_D. To make its stress
useful at this dual interface one must supply an explicit domination
and residual-correction map into Z<=H,z<=r satisfying (D12)/(D14),
including its complete wall traces. Its raw gradient covariance is
not known to lie in range H or below H, and its mass is not known
to be <=r at actual zeros. Merely inserting its conserved stress
does not meet the dual constraints. Alternatively a genuinely new
global background must come with its full positive source slack,
not another local interpolation of the already evaluated one.

All new formulas here are AUTHOR/UNVERIFIED. No fact_submit or review
of the sole pending max2 packet occurred. General N/X/CB/SC remain open.

## 9. New MAIN08 input: sign check and the concrete translation slack

At 04:37:41 UTC the current FOLLOWUP first exposed the MAIN08 pointer;
the full note MAIN_08_BILINEAR_BACKWARD_FORCE.md was then read. Its
unconjugated force agrees with the already saved (D23), derived here
by an outgoing derivative and the own-wall Green representation.
This overlap is not claimed as two new results or independent native
verification. Its real-quadrature pressure is exactly W_d in (D22).

Here is a useful checked interface to the dual rather than another
force-identity restatement. Define actual positive pressure matrices

    Q_+=int_(d.nu>0) (d.nu) q_R q_R^T,
    Q_-=int_(d.nu<0) (-d.nu) q_R q_R^T,
    q_R=(Re q,Im q)^T,       eta_*=min(lambda_min Q_+,lambda_min Q_-).

Both are positive definite for every original field. The extrema of
height d.x on the compact complete wall supply open positive and
negative normal patches. A null real vector for either pressure
matrix would make that real combination of q vanish on such a patch.
The same real component f of U already has zero Dirichlet data there.
In smooth normal coordinates the Helmholtz equation recursively makes
all its normal jets zero when f and its first normal derivative are
zero; tangential derivatives of those zero traces are zero too.
Extension by zero through that small patch is therefore smooth and
solves Helmholtz in a ball. Green representation on a smaller interior
sphere represents it as layer potentials with kernels analytic away
from that sphere. It is analytic in the inner ball, where it vanishes
on an open subset, so it vanishes throughout that ball. Overlapping
balls propagate zero through the connected own exterior by the same
analytic representation. But this nonzero real component equals a
nonzero sine/cosine of the unit plane plus O(1/r) at infinity; it
cannot vanish. This proves eta_*>0 without assuming an extension of
the physical scattering problem through the material.

The unprescribed translation background has N_translation=tr Q_-.
Its best constant-phase stress value is the already computed T_F.
For its optimizing projector R_0, the EXACT dual slack is

    N_translation-T_F
       =tr((I-R_0)Q_-)+tr(R_0 Q_+)
       >=eta_* tr(I-R_0)+eta_*tr R_0=2eta_*>0.         (D37)

Hence

    N_translation>=T_F+2eta_*,
    int_Gamma |d.nu||q|^2
                  >=max(Fwd,2k|F(-d)|)+4eta_*.

This checks MAIN08's strict constant and shows exactly where it enters
the support slack. The translation is a useful background, NOT an
admissible prescribed-collar pair unless its prescription happens to
agree. Nothing transfers its strict 2eta_* to every compact connection;
their complete volume and wall slack is still S_R* in (D26).

MAIN07's strict-current pointer was read but its full note was not
needed and was not used. MAIN04/05 were read at their actual phase
implementation scope; no vortex-existence or all-connection conclusion
was imported. The first unpaid implication and concrete unused input
in Section 8 are unchanged after this follow-up.
