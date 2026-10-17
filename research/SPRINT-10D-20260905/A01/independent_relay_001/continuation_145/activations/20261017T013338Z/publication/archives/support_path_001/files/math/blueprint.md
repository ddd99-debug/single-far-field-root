# C145 complete working proof and failure record

CHECKPOINT. ACTIVE AUTHOR_RESEARCH. This working compilation is not a proof of T_QN and not a frozen packet. The actual native correct receipt covers ONLY the frozen review_001 A/B/C statement, as recorded in ACCEPTANCE_REVIEW_001.json. It does not cover005 onward. The original clock continues; the outer coordinator owns independent review.

---

Source file: DERIVATION_001_PROJECTED_AND_WEIGHTED_CYCLE.md

# Actual C145 calculation 001: the complete cycle and its cut weighted moments

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C145_20261017T013338Z; T0 remains 2026-10-17T01:33:38Z.
This is a calculation on the actual C144003 source object, not an assertion
that it has reached a far sphere. No independent acceptance is claimed.

## 1. Actual inputs and notation

Fix the ONE actual same-Q apex Y=R+i B e of C144002, and one t in (0,B/2).
Write tau=B-t. C144003 supplies the actual full two-phase source field on
a full neighborhood of the closed disk |X|<=tau at height t. Choose a
positive epsilon in its allowed small-cycle range, decreasing it if needed
so the slightly larger disk of radius a=sqrt(tau^2+epsilon^2) at height t
and all radial connecting strips below lie in that SAME paid neighborhood.
This is possible at this fixed positive t. No uniform collar is claimed.
Let rho0=sqrt(tau^2-epsilon^2). Use an oriented real frame (e1,e2,e).

The actual lifted V_t consists of D_+ with orientation dX1 wedge dX2 and
root +i sqrt(tau^2-|X|^2), D_- with opposite orientation and opposite root,
and A with r=epsilon exp(i phi), pi/2<=phi<=3pi/2,
v=R+sqrt(tau^2+r^2)e_theta+i t e. Its orientation is dr wedge dtheta.
Every face has the SAME source-field label f, where f=U_sigma,p_sigma,s_sigma.
The root label is not a source-field label. These conventions are precisely
those of the complete frozen C144003 proof section 4.

Let psi be any entire Helmholtz test and set

    beta_psi[f]=iota_(f grad psi-psi grad f) Omega,
    H_t(X)=f(R+X+i t e) partial_e psi(R+X+i t e)
                         -psi(R+X+i t e) partial_e f(R+X+i t e),
    M_t(a;f,psi)=integral_(|X|<=a) H_t(X) dX1 dX2.

Both source traces are retained. beta is closed wherever this actual f
is defined. No claim that f is entire is made.

## 2. The complete unweighted regular-test period is zero

The projected disk integrals cancel exactly. On A,

    beta_psi[f]=H_t(sqrt(tau^2+r^2)e_theta) r dr wedge dtheta.

Set z=r^2. Its path runs once counterclockwise around |z|=epsilon^2,
starting at -epsilon^2. For each theta the function
H_t(sqrt(tau^2+z)e_theta) is holomorphic in the closed z disk and a collar,
by the actual source neighborhood and the branch near tau. Hence

    B_(pi_*V_t)(f,psi)= (1/2) integral_0^(2pi) integral_(|z|=epsilon^2)
                        H_t(sqrt(tau^2+z)e_theta) dz dtheta = 0. (1)

Equation (1) retains BOTH disks and the annulus. It is not a statement
about root-weighted radiation coefficients.

## 3. Splitting the annulus exposes the exact retained moment

Cut A at phi=pi. Denote

    C_+=D_+ + A_[pi/2,pi],
    C_-=D_- + A_[pi,3pi/2].

Their projected boundaries are respectively c_a and -c_a, where c_a is
the positively oriented real circle |X|=a at height t. The source label
on both sides of this cut is the SAME f. The first half z path is the
lower semicircle from -epsilon^2 to +epsilon^2; the second is the upper
semicircle back. Holomorphic path independence of this ONE-variable
integrand, including the actual full source derivative, gives exactly

    B_(pi_*C_+)(f,psi)=M_t(a;f,psi),
    B_(pi_*C_-)(f,psi)=-M_t(a;f,psi).                 (2)

Therefore their formal signed projection has moment 2M_t(a;f,psi) and
boundary 2c_a. It is an OPEN weighted chain, not the zero relative class
of the real shell. Regularity of psi has removed its own square-root
appearance, not the multiplicity or the new boundary.

## 4. Explicit regular test and radiation calibration

For the real normalized harmonic Y_00=1/sqrt(4pi), use the ORIGINAL
physical coordinates and the explicit entire test

    psi_00(v)=(1/sqrt(4pi)) sum_(n>=0) (-1)^n kappa^(2n)(v.v)^n/(2n+1)!.

Thus the concrete retained moment is the finite disk integral (2) with
this displayed psi and its differentiated power series. This includes
every actual source mode through f; l=0 is a displayed coefficient, not
a truncation of the field. The same calculation holds for every regular
solid spherical test psi_lm.

On a genuine far collar with positive standard distance r0, a positive
root face contributes +i kappa B h_l^+, while a negative root in Phi_+
uses Phi_+(-r0)=-Phi_-(r0) and contributes +i kappa B h_l^-.
Consequently the CUT assignment (+ on C_+, - on C_-) would have

    a_lm=+i kappa M_t(a;f,psi_lm),
    b_lm=-i kappa M_t(a;f,psi_lm).                   (3)

This is the exact coefficient of the cut allocation, not an actual
continued branch. Its missing seam is explicit. It is invalid to attach
this allocation to V_t at a far collar without paying a successor chain.
The standard Wronskian then gives eta_lm=-2i b_lm/[kappa L^2 h_l^+(kappa L)].
For the original sigma=- kernel, negative roots give -Phi_+; the unwanted
outgoing coefficient has the opposite sigma-dependent prefactor.

## 5. An exact obstruction to transporting the fixed projection unchanged

Fix theta. Following A from its first rim to its second, and identifying
the coincident projected endpoints, gives a loop ell in the source plane.
At target Y, q_Y(ell)=epsilon^2 exp(2i phi), of winding number ONE about 0.
For a sufficiently large real target y (uniformly in direction), all
q_y(v), for v on the compact projected cycle, lie in a disk about |y|^2
of radius less than |y|^2. Their winding along ell is ZERO.

Thus there is NO target path to such a far point along which the SAME
fixed projected ell avoids q=0 at every parameter. Winding is homotopy
invariant in C\{0}. This identifies a compulsory crossing for this
specific complete cycle; it is not a renewed search for the fixed-real-
source odd loop excluded in C143008. The source loop here is the actual
complex rim of V_t. Source motion or additional faces are necessary.

## 6. Relation to the actual two-wall pairing and remaining calculation

On the real shell, with material-to-fluid normals,

    B_(Gamma_K-Gamma_D)(e,psi)
      =-integral_GammaK psi q_K + integral_GammaD psi q_D=0. (4)

The same relative pairing for s=e-p is zero with BOTH traces retained.
Equations (1) and (4) do not remove (2): its boundary is c_a and its
formal signed boundary is 2c_a. No homology between that open chain and
the closed real two-wall relative boundary has been constructed.

Next calculation on this SAME object: reduce M_t to the actual base
disk plus its complete lateral flux, retain contact jets, and test
whether the actual full sequence M_t(U,psi_lm) can vanish. If it cannot,
any proposed outgoing cut allocation needs an explicitly nonzero
compensating incoming sequence; the correction cannot be declared zero.

## Dependencies and scope

Read in full: C144 FINAL_RESULT; review001/002/003 statements, complete
proofs and dependency statements; C144025; C143002 and005 complete proofs
and their dependency statements; C048 Appendix F section2. C144008 is not
used. SOURCE_BINDINGS contains 197 entries; all local SHA-256 values were
checked and matched. No mathematical status follows from that byte check.
NIST DLMF10.47/10.50 were read for the standard radial conventions only.
No external paper theorem is used in (1)-(5).

First unproved arrow: the cut allocation (3) plus a PAID complete
successor/correction -> an actual useful continuation with a controlled
incoming defect. No far collar, full K exterior annulus, whole-wall trace
or same-branch target identification is claimed by this file.


---

Source file: DERIVATION_002_ACTUAL_MOMENT_AND_TWO_WALL_SPLIT.md

# C145 calculation 002: the actual open-disk moment cannot vanish in all modes

AUTHOR_RESEARCH, not independently verified. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. Same activation and same V_t as001.
No new illumination, obstacle restriction, or source-field replacement.

## 1. A complete entire testing family, without a hidden square root

Let Y_lm be any fixed real orthonormal spherical harmonic basis and
H_lm(v)=|v|^l Y_lm(v/|v|) its real homogeneous harmonic polynomial,
extended polynomially to C^3. Define

    psi_lm(v)=kappa^l H_lm(v)
       sum_(n>=0) (-kappa^2 v.v)^n/[2^n n! (2l+2n+1)!!].       (6)

This is an entire Helmholtz function, equal to the regular spherical
Bessel test on real space. In particular psi_00 is exactly001's power
series. All dots and Green pairings are bilinear.

The elementary sphere identity, including normalization, is

    integral_S2 exp(i kappa omega.v) Y_lm(omega) dOmega
                         =4pi i^l psi_lm(v).                   (7)

Here is a direct derivation. The normalized spherical average of the
exponential is j0(kappa sqrt(v.v)): odd moments vanish and the degree2n
moment is (v.v)^n/(2n+1), initially by real rotation and then by polynomial
identity. Apply H_lm(partial_v) to this normally convergent power series.
For a harmonic homogeneous polynomial H of degree l,

    H(partial_v)(v.v)^n
      =2^l n!/(n-l)! H(v)(v.v)^(n-l), n>=l,

and it is zero for n<l. Leibniz expansion gives this formula: terms that
contract two indices of H are traces and vanish by harmonicity; the
remaining l distinct radial differentiations have the displayed factor.
Comparing the resulting series with (6) gives (7). Differentiation under
the compact sphere integral is legitimate for all complex v.

## 2. Injectivity of all regular-test moments on this actual flat open disk

Set v=R+X+i t e, |X|<=a, X.e=0, and

    F(X)=f(v), h(X)=partial_e f(v),
    M_lm=M_t(a;f,psi_lm).

Both are the supplied actual analytic traces on a neighborhood of the
closed disk. Suppose M_lm=0 for EVERY l,m. Integrate the continuous
function A(omega)=M_t(a;f,exp(i kappa omega.v)) against Y_lm and use (7)
and its source derivative. Each coefficient is4pi i^l M_lm=0. Completeness
of the real spherical harmonics gives A=0 on S2. Completeness can be
seen from polynomial approximation on the sphere and the decomposition
of each homogeneous polynomial into harmonic polynomials times powers
of |omega|^2. No truncation or uniform inverse estimate is used.

For any real tangential xi with |xi|<kappa set eta=sqrt(kappa^2-|xi|^2)>0
and choose the TWO mathematical test directions

    kappa omega_+=xi+eta e, kappa omega_-=xi-eta e.

These are test functions only, not new physical incident waves. Factoring
their nonzero common-coordinate exponentials out of the disk integral gives

    i eta Fhat(xi)-hhat(xi)=0,
   -i eta Fhat(xi)-hhat(xi)=0,

where Fhat(xi)=integral_Da F(X) exp(i xi.X)dX, and likewise for hhat.
Therefore both transforms vanish on the OPEN real disk |xi|<kappa.
The densities extended by zero have compact support, so their Fourier
transforms are entire in two complex variables. Successive one-variable
identity theorems make both identically zero. Fourier injectivity then
gives F=h=0 on the disk. Equivalently, all polynomial moments vanish and
polynomial approximation on a containing square proves this injectivity
directly for these continuous compactly supported densities.

At a disk interior point, all tangential derivatives of F and h vanish.
The Helmholtz recursion partial_e^2 f=-(Delta_X+kappa^2)f then annihilates
every normal Taylor coefficient. Holomorphy gives f=0 on a FULL source
neighborhood. This proves

    all_lm M_t(a;f,psi_lm)=0  ==>  f has the zero local germ.     (8)

The converse is immediate. This proof uses the open disk, both actual
Cauchy traces and the full angular family, with no resonance exclusion.

## 3. Apply (8) to the actual fields, not freely chosen source data

For f=U_sigma, the zero local germ would continue through the paid cone
overlaps to the original physical exterior. That would make the original
total field identically zero there, impossible because U_sigma=p_sigma
plus a decaying outgoing/incoming scattered field and |p_sigma|=1 on
real space. For f=s_sigma, the same argument would make the physical
scattered field zero, contrary to its boundary value -p_sigma on the
nonempty complete Gamma_D. For f=p_sigma the exponential is never zero.
Consequently, for EACH of these actual fields,

    (M_t(a;f,psi_lm))_(l,m) is NOT the zero sequence.             (9)

This conclusion does not identify a universally nonzero l,m, and it
does not assert a lower norm bound. It does disallow declaring the entire
weighted half-chain contribution zero by the unweighted identity001(1).

## 4. A fully paid downward comparison and its exact side term

Decrease epsilon if necessary so a<B. The cylinder

    W_a={R+X+i T e: |X|<=a, 0<=T<=t}

carries the SAME f. For T<=B-a it is in the strict source cone, and its
real base is a compact subset of the actual empty fluid disk. The only
part above that strict cone has thickness a-tau and lies arbitrarily
close to the already paid fixed positive-height cone as epsilon decreases.
Choose epsilon so that it lies in the supplied source collar for
C_(t/2), using a-tau<t/2. Actual open overlaps identify the labels there.
No limit at the real material contacts is needed for this smaller disk.

Orient the cylindrical side by (T,theta). With rho=a its exact pairing is

    S_t(a;f,psi)=-i a integral_0^t integral_0^(2pi)
                      [f partial_rho psi-psi partial_rho f]
                      (R+a e_theta+i T e) dtheta dT.             (10)

Stokes gives M_t=M_0+S_t. Direct differentiation checks the sign:

    dM_T/dT=-i a integral_0^(2pi)
                         (f partial_rho psi-psi partial_rho f)dtheta.

Thus source-branch difference on THIS comparison is exactly zero by the
paid overlap proof; the SIDE integral (10) remains. No arbitrary global
source-branch difference has been set to zero.

## 5. Exact comparison with the full real-shell zero pairing

Write z_e(v)=e.(v-R), Pi={z_e=0}, Omega=K\closure(D), and E_a for the real
disk |X|<=a. It is disjoint from closure(D). All planar pairings below
use normal +e. Let GammaK^+={v in Gamma_K:z_e(v)>0} and likewise GammaD^+.
Define the possible FLAT contact interface

    A_D^+={v in Gamma_D intersect Pi:nu_D(v)=+e},

with its actual area measure. It may have positive area for smooth D;
no generic-plane hypothesis is imposed. K has no positive-area planar
patch because its Hessian is positive definite. Sets of transverse
plane/wall intersection have zero surface area.

For the actual total field f=U_+ (or its full minus phase), the precise
half-shell identity is

    B_(Omega intersect Pi)(e,psi)
       =-integral_GammaK^+ psi q_K
          +integral_GammaD^+ psi q_D
          +integral_A_D^+ psi q_D.                              (11)

To retain all contacts rigorously, first apply Green identity to
Omega intersect {z_e>epsilon} at regular positive epsilon, then let
epsilon decrease to0 through regular values. The planar lower face is
oriented -e. Smooth one-sided traces bound all integrands. At a.e. point
of Gamma_D intersect Pi the surface normal is +/-e (the exceptional
transverse intersection has area0). The limiting upper slice contains
the flat material interface precisely where the fluid is above, namely
nu_D=+e. There e=0 and partial_e e=q_D, so its +e-oriented beta density
is -psi q_D. Hence the limiting slice is the open-shell planar pairing
MINUS the A_D^+ term. Moving this term to the other side proves (11).
The same statement follows by smooth-domain divergence and slicing; it
does not continue the field through D. The entire hidden shell is used.

Splitting E_a into its exterior-K and shell parts, and subtracting the
COMPLEMENT of E_a in the full planar shell section, gives the requested
actual difference, for every entire psi:

    M_t(a;U,psi)
      = S_t(a;U,psi)
        +B_(E_a\closure K)(u_K,psi)
        -B_((Omega intersect Pi)\E_a)(e,psi)
        -integral_GammaK^+ psi q_K
        +integral_GammaD^+ psi q_D
        +integral_A_D^+ psi q_D.                                 (12)

All terms on the right are specified actual fields/traces or the paid
cylinder. None is renamed as an unspecified R. Zero-measure cuts may
be assigned either side. Formula (12) is exact at the level of actual
integrals; it does not evaluate their unknown numerical values.

The full two-wall pairing is

    -integral_GammaK psi q_K+integral_GammaD psi q_D=0.             (13)

It does not set the upper-wall expression in (12) to0. Indeed (9) proves
that the COMPLETE right side of (12) cannot vanish for every psi_lm.
This is a same-object failure of the proposed deletion, not a constructed
nonunique obstacle pair and not a contradiction in the hypothesis of T_QN.

For s=U-p, use EXACT linearity:

    M_t(s,psi)=M_t(U,psi)-M_t(p,psi),
    S_t(s,psi)=S_t(U,psi)-S_t(p,psi).                             (14)

On each real wall the complete scattered traces are
(-p,q-partial_nu p). On A_D^+ its density is
-p partial_e psi-psi(q_D-partial_e p), not zero. Equation (14) retains
these plane and interface terms without falsely setting either to zero.

## 6. Explicit plane charge, with no restriction on the original delta

For psi(v)=exp(i kappa omega.v), write Pi_e for tangential projection and
d=|Pi_e(omega+delta)|. The original PLUS plane gives the exact finite integral

    M_t(a;p,psi)=i kappa (omega.e-delta.e)
       exp(i kappa (omega+delta).R-kappa t (omega+delta).e)
       [2pi a J1(kappa a d)/(kappa d)],                         (15)

where the bracket at d=0 is pi a^2. This follows by integrating the
angular exponential on the real disk. It is an analytic formula, not
a floating scattering computation. For delta.e!=0, choose the TEST
omega=-delta to obtain -2i kappa(delta.e)pi a^2. If delta.e=0, choose
omega close to -delta but with omega.e!=0; the bracket stays close to
the nonzero disk area. Thus a plane-test pairing is nonzero in every
incident direction, consistently with (9). Equation (7) then converts
this fact to at least one nonzero regular-test coefficient.

## Scope and first open arrow

Equations (9),(12),(15) are a concrete further calculation on the SAME
actual complete cycle. They show its cut weighted moment requires an
actual compensation. They do not construct that successor, prove the
incoming defect of an actual returned branch is zero, or exclude an
original competitor. The first unproved arrow remains the paid complete
successor/correction that turns the cut allocation into a useful genuine
continuation with controlled defect. The standard detector is not itself
the new constraint, and no correct label is inherited for this draft.


---

Source file: DERIVATION_003_PAID_SOURCE_ENVELOPE_PERIOD_LAW.md

# C145 calculation 003: an explicitly paid source envelope and its period law

AUTHOR_RESEARCH. No native review has been requested. This is a NEW route
on the same V_t and physical outer cap, after the nonzero open-moment test.
It constructs the source domain used in the period calculation; it does
NOT assert existence of a target transport to a far sphere inside it.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

## 1. The physical principal-root source domain is imaginary-star-shaped

For z=x+i b, x,b real, let Disk(z) be the real closed disk centered at x,
perpendicular to b and of radius |b|. At b=0 it is the singleton {x}.
Define the open domain

    A0={x+i b: x in G_D, Disk(x+i b) disjoint from closure(D)}.   (16)

Equivalently x is in G_D and, for every v in Gamma_D,
(z-v)^2 is outside (-infinity,0]. Indeed its imaginary part is
2b.(x-v), and on that zero plane its real part is |x-v|^2-|b|^2.
A disk centered in fluid which misses the wall is wholly in fluid.
The equivalence proves openness using compactness of Gamma_D. On A0
the original principal-root full Green formula defines one holomorphic
U_sigma=p_sigma-S_sigma q_D^sigma, including its already paid exterior
plane reduction. The full scattered two-layer expression is retained.

For 0<=lambda<=1, define H_lambda(x+i b)=x+i lambda b. The disks shrink,
so A0 is invariant under H_lambda, and H_0 maps it to G_D. This is an
explicit deformation retraction. It uses no convexity or star-shapedness
of D. All physical source directions and all boundary components allowed
by the fixed task remain present.

## 2. Attach the actual cone using a concrete contraction-invariant set

Fix 0<T_*<t, and use the SAME actual accepted apex R+i B e. In its
oriented real frame set

    F={R+X+i T e: 0<=T<=B,
                   |X|<=min(B-T,B-T_*), X.e=0}.                (17)

F is a compact convex subset of a maximal totally real three-plane.
Every point at T>=T_* has its actual full germ from C144002. Every point
with0<T<T_* is in the strict cone, and the real base is a compact disk
strictly inside the empty fluid disk. Thus every point of F has an actual
full holomorphic source germ before any finite cover is taken.

These germs glue on sufficiently small balls centered on F. The segment
between two centers is in F; if their balls intersect, a point of that
segment is in the intersection. A small perturbation into the strict
cone gives an open maximal-totally-real overlap on which both labels are
the original principal-root field. Holomorphic identity on the connected
ball intersection identifies both full germs. At base points the same
match starts in actual real fluid. This is the explicit convex gluing
argument, not equality of values on the escape curve.

Consequently, for some d>0, the convex full complex tube

    A1={z:dist_Hermitian(z,F)<d}                               (18)

has that SINGLE matched U_sigma, both source derivatives, and the full
sharp label. Choose d also smaller than the distance of the real base
disk in (17) from closure(D). Real projections of A1 are then in G_D.
H_lambda maps F into F and contracts Hermitian distances, so A1 is
invariant under H_lambda. Its real slice is a convex fluid neighborhood
of the base disk. A0 intersect A1 is also invariant and retracts onto
that same convex real slice, hence it is connected.

The two fields agree on A0 intersect A1 by their actual open match and
holomorphic identity. Hence

    A=A0 union A1                                             (19)

is a SINGLE-VALUED, actually paid source-field domain, invariant under
H_lambda and retracting to G_D. Decrease the001 epsilon if needed so the
whole fixed V_t lies in A1. The fixed physical outer sphere lies in A0.
This construction does not claim an ambient germ at any real D contact.
It does not claim the field is defined on every imaginary segment outside A.

## 3. Exact period of a closed source chain inside this particular A

Let Z be a compact integer-oriented finite piecewise C1 closed two-chain
in A, with the SAME f=U_sigma, s_sigma or p_sigma on all its pieces.
For any entire Helmholtz test psi, beta_psi[f] is closed on A. The explicit
homotopy H_lambda pays every source germ and every side face, and gives

    B_Z(f,psi)=B_(H_0 Z)(f,psi).                               (20)

The real closed chain H_0 Z lies in G_D. It has an integer index n(Z)
around the connected material D. One elementary description is the
degree/winding of its oriented real surface about any point of D; it is
constant on connected D and zero near infinity. No source point of the
chain lies in D. It is also unchanged by homotopy in G_D.

For completeness, the needed filling statement is concrete. A closed
oriented triangulated real surface bounds the three-current given by its
locally constant winding multiplicity; the boundary identity follows
simplex by simplex by coning a triangulation to a point. Approximate a
piecewise C1 chain within its positive fluid clearance and use the short
homotopy to transfer this identity. Its winding is the constant n on a
full collar of closure(D). Subtract n times a small outward parallel
body of D. The remaining filling is compactly supported in G_D. Stokes
for the smooth closed form beta, followed by the parallel-wall limit,
therefore gives B_(H_0 Z)=n B_GammaD. This retains arbitrary genus of D;
no ball-like material or simply connected exterior has been used.

Put mu_lm^sigma=integral_GammaD psi_lm q_D^sigma. For the total field,
B_GammaD(U_sigma,psi_lm)=-mu_lm^sigma. For the scattered field the two
plane terms have zero complete regular-test pairing on the closed
Gamma_D, by Stokes inside D for the two entire tests p_sigma,psi_lm.
For p alone the result is zero. Thus

    B_Z(U_sigma,psi_lm)=B_Z(s_sigma,psi_lm)=-n(Z) mu_lm^sigma,
    B_Z(p_sigma,psi_lm)=0.                                  (21)

The actual shell, with both complete zero walls, proves

    mu_lm^sigma=integral_GammaK psi_lm q_K^sigma.              (22)

This pays the precise source-class membership used here. It is NOT a
classification of cycles with other source branches, unpaid contacts,
or source support outside A. Root labels have not been discarded; (21)
will be applied separately to their CLOSED far-sheet components.

## 4. Projection class of the actual initial compensated system

Let Z0=S_L+V_t with exactly C144003's orientations and actual sources.
The projected V_t is a closed chain inside the contractible A1, so its
index is0. This follows also from the explicit radial filling in001.
The physical sphere S_L has index1. Therefore

    n(pi_*Z0)=1.                                             (23)

The original complete plane Green charge of Z0 is0, as already computed
in C144003/025. Index(23) and that lifted plane charge are DIFFERENT
invariants. Equating them would be an error. The former concerns source
projection around D; the latter concerns kernel-target incidence.

## 5. Conditional far-sheet law with its FULL hypotheses displayed

Suppose a genuinely supplied full Green transport starts at Z0 and ends
in a compact closed lifted source cycle Z_gamma, with all source paths
in A and all source-field labels the single f just constructed. Assume
the transport retains every boundary/cut/interface face and integer
multiplicity. Its projection is then homologous to pi_*Z0 in A. Further
suppose an actual far real target collar is reached, at radius L1 larger
than4 times the Hermitian source support bound plus4. These are REQUIRED
transport facts, not consequences of the source norm or the definition of A.

On that whole far exterior the standard root r0 near |y| is single-valued:
|(y-v)^2-|y|^2|<=2|y||v|+|v|^2<|y|^2. The transported closed cycle splits
into CLOSED components Z_+,Z_- on the positive and negative roots. A
seam between these roots cannot remain on this trivial cover. If it does,
the proposed cycle is incomplete and this law does not apply.
Write n_+=n(pi_*Z_+), n_-=n(pi_*Z_-). Equations(20)-(23) give

    n_++n_-=1,    B_+=-n_+ mu,    B_-=-n_- mu.                 (24)

Here the indices are concrete integers of the actual supplied chains,
not free coefficients fitted to a field. In particular all remaining
closed-source moments have been calculated, not assumed zero.

## 6. Full mode calibration, with a legitimate complete far collar

For any fixed compact complex source chain, both value and radial
derivative of its Green field on r>=L1 are smooth in every direction.
Uniform expansion of sqrt((r theta-v)^2) near r gives far amplitude

    A_sigma(theta)=(1/(4pi)) B(f,exp(-sigma i kappa theta.v)).

Both source derivatives can be passed through this expansion by the
same compact nonzero kernel gap. Equation002(7) gives its harmonic
coefficients (-sigma i)^l B_lm. Separation of the Helmholtz equation in
the COMPLETE real spherical harmonic basis then yields coefficient
sigma i kappa B_lm in front of h_l^sigma. The radial asymptotic
h_l^sigma~(-sigma i)^(l+1)exp(sigma i kappa r)/(kappa r) fixes the factor.
Smooth sphere data and the explicit outgoing/incoming radial series
justify both traces and their Sobolev convergence as in the complete
C048 foundation. There is no finite-mode truncation or stable inverse claim.

At a negative root Phi_sigma(-r0)=-Phi_(-sigma)(r0), including its source
derivative. Applying (24) therefore identifies the WHOLE resulting
scattered field on the far collar as

    s_gamma^sigma=-n_+ S_sigma q_D^sigma
                         +n_- S_(-sigma) q_D^sigma,
    U_gamma^sigma=U_phys^sigma+n_- C q_D^sigma,
    C=Phi_++Phi_-.                                           (25)

Equality of all radial coefficients identifies the full fields; it is
not a pointwise scalar comparison. Equation(25) itself continues to the
whole real exterior of K, since both fixed real-source potentials there
are defined. It does not identify a separate previously traveled target
path with that continuation without an actual overlap argument.

The unwanted radial coefficient and DtN defect are exactly

    b_bad,lm^sigma=-sigma i kappa n_- mu_lm^sigma,
    eta_lm^sigma=-2 n_- mu_lm^sigma/[L1^2 h_l^sigma(kappa L1)]. (26)

These are NEW conditional restrictions for this explicitly constructed
source envelope, not a proof that any unknown transfer satisfies them.

## 7. Relation to001's actual open moment: the compensator is not zero

For the cut allocation of001, b_cut=-sigma i kappa M_lm(f). If it is part
of a complete transport satisfying section5, the SUM of its remaining
wrong-sign faces must have the exact coefficient

    b_remaining,lm^sigma=sigma i kappa
                                [M_lm(f)-n_- mu_lm^sigma].    (27)

This formula retains the cut circle, complete sides and all matching
faces in b_remaining; they are not silently omitted. It follows from
the concrete source homotopy and the actual index, rather than naming
an arbitrary residual. For f=p the closed moments are0, so

    b_remaining(p)=sigma i kappa M(p),                        (28)

which is a nonzero sequence by002. For U and s their difference in(27)
is precisely(28). The plane charge thus survives every correct closing
of the cut source chain. If n_-=0, (9) makes the complete compensator
nonzero for U and s as well, even though the FINAL incoming defect is0.

## 8. Conditional whole-wall consequence; exact use of C143007

If the branch in(25), continued through its fixed real exterior formula,
has zero trace on the WHOLE Gamma_K, n_- must be0. Suppose otherwise.
Since U_phys=0 there, C q_D^sigma=0 on Gamma_K. On that wall
S_sigma q_D^sigma=p_sigma, so the explicitly constructed function

    W=2p_sigma-sigma J q_D^sigma, J=Phi_+-Phi_-                (29)

vanishes there. W is ENTIRE Helmholtz and bounded on real space: p has
modulus1 and the compact real-source J potential has the actual smooth
sphere amplitude. This verifies the exact class BEFORE using C143007A.

Imported result: paper_id=local-C143-packet007;
theorem_id=T_bounded_entire_quartic_rigidity(A); arXiv_id=not applicable.
Complete statement: for P=sum(y_j^4+y_j^2)-1 and every kappa>0, an entire
Helmholtz function bounded on real R3 and zero on a nonempty relatively
open real two-dimensional patch of {P=0} is identically zero. Its full
proof, statement and dependency boundary were read. Fixed source commit
1bdb3f888da5c291455c3030442eb1c7bc67aa0a and the exact path/hash are in
data/c145.refs/SOURCE_BINDINGS.json. This applies to W, NOT to Cq itself
or to an unspecified branch difference.

It would give W=0. But Jq=O(1/r) on real rays by its smooth compact-source
Herglotz amplitude, whereas |2p_sigma|=2. Contradiction. Thus n_-=0 and
the full eta in(26) is0. The original plane coefficient and full sharp
were never changed. This consequence still requires both ACTUAL far
arrival and the full real-wall trace of the same returned branch.

## 9. Exact remaining gap, novelty and failure boundary

The constructed A and identities(20)-(24) are actual source facts about
the already paid V_t system. Equations(25)-(29) are conditional consumers
whose full transport/return hypotheses are exposed. No actual forward
target path to the required far collar has been supplied in this file.
No full K-exterior zero-wall return or same-branch path to a distant
common Q zero is inferred merely from the construction of A.

The first unproved arrow is: construct a USEFUL complete transport of
Z0 staying in this A (or explicitly compute its departures/source-label
changes) to an actually reached exterior collar connected to the common
Q zero continuation. The previous open problem has not been declared
solved by restricting to A. An actual chain that exits A invalidates
this particular period reduction and must retain its extra contribution.

This differs from assuming all corrections are J-type: the paid law
explicitly permits n_- Cq, normally a non-entire actual field. It differs
from the old arbitrary whole-source deck-flip exclusion by deriving the
integer moment class for a specified new paid source envelope. Its
contribution to T_QN remains conditional until the displayed arrow is
paid. No independent correctness or global novelty claim is made.


---

Source file: DERIVATION_004_COMPLETE_PHYSICAL_RETURN.md

# C145 calculation 004: one completed return of the actual compensated cycle

AUTHOR_RESEARCH, not independently reviewed. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY. This completes a particular return
which was only conditional in003. It does NOT supply the forward Q path
required for T_QN. Its purpose is to separate that remaining obstruction
from a return which can actually be constructed. The ordinary Green and
Wronskian calibrations used here are not claimed as new results.

## 1. Statement and actual dependencies

Use exactly003's paid single-valued source domain A=A0 union A1, the same
apex Y=R+i B e on Q, and the actual complete cycle V_t of C144 review003.
Fix both full source fields U_sigma, with the original p_sigma and
s_sigma=U_sigma-p_sigma. The starting compensated Green system is
Z0=S_L+V_t, so I_Z0[U_sigma]=s_sigma near Y. The sphere S_L is enlarged
once, if necessary, with its physical outward orientation and positive
roots, so L>|R|+B+4 and it contains K. This change is the real exterior
Green identity; its complete annular side has no missing boundary.

There is a complete actual continuation of this system from Y to R, then
to the entire real exterior of K and a full large spherical collar. All
source germs used in this construction belong to A. On that collar the
returned total field equals U_phys^sigma, its wrong radiation coefficients
are all zero, and its value and normal trace equal the physical two traces.
Its return to every point of Gamma_K has zero Dirichlet trace. The original
plane contribution is retained throughout. No statement is made that the
target path used here stays on Q.

The carrying sources are the complete C144 review002 and003 proofs,
003 sections1-4 (the explicitly constructed A), and the complete C048
Appendix F physical foundation already read with C143 packet002. They
are not replaced by their verdicts. The proof below supplies the actual
source homotopies missing from a bare same-path Green assertion.

## 2. Shrink the double disk/annulus on its own paid cone

Write tau0=B-t and epsilon0=c tau0, with c>0 chosen sufficiently small.
If necessary first decrease the annular radius inside the already paid
source tube. This is a homotopy of the full cycle, not deletion of its rim.
For 0<tau<=tau0 put epsilon=c tau and use the same cycle at height B-tau:

    w=v-Y=rho e_theta-i tau e,
    D_+: 0<=rho<=sqrt(tau^2-epsilon^2),
         r=+i sqrt(tau^2-rho^2), orientation +dX1 wedge dX2,
    D_-: same projection, opposite orientation, opposite root,
    Ann: r=epsilon exp(i phi), pi/2<=phi<=3pi/2,
         rho=sqrt(tau^2+r^2), orientation dphi wedge dtheta.

The square root rho has positive real part. Every source is within
C c^2 tau of the closed positive cone, for an absolute C once c<=1/4.
Choose C c^2 tau0 smaller than the already constructed A1 tube width.
Thus every intermediate complete cycle, with both actual source traces,
is in A1. Every root is nonzero: on the disks |r|>=epsilon and on the
annulus |r|=epsilon. The form

    alpha_sigma^r[f]=iota_(f grad_v Phi_sigma-Phi_sigma grad_v f) Omega

is closed on the lifted nonincident source domain. Stokes on the full
three-chain therefore preserves its Green period. For sufficiently small
tau the whole cycle lies in an actual complex ball about Y contained in A1.
No limiting evaluation at tau=0 is used.

## 3. An explicit local root homotopy, including the two disk labels

Keep this small positive tau and epsilon. On the whole cycle set zeta=w/r;
then zeta.zeta=1. Its r values lie in the closed left half-plane, away
from zero, and |r|>=epsilon. First use

    r_s=(1-s)r-s epsilon,  w_s=r_s zeta,  0<=s<=1.

No r_s is zero, and |r_s|<=|r|. The sources stay in the same small ball.
At its end r=-epsilon. Write zeta=x+i y with real x,y. The quadric gives
x.y=0 and |x|^2=1+|y|^2. Retract it explicitly by

    zeta_s=sqrt(1+(1-s)^2|y|^2) x/|x|+i(1-s)y.

This preserves zeta_s.zeta_s=1 and decreases its Hermitian norm, so
w_s=-epsilon zeta_s stays in the same paid ball. Finally rotate
r=-epsilon exp(i theta), 0<=theta<=pi, and set w=r n, where n=x/|x|.
The endpoint has r=+epsilon and w=epsilon n. This last rotation also
stays in the ball and avoids every kernel incidence. The actual source
field remains the SAME single-valued f throughout all three homotopies.

The orientation and original disk labels can be seen directly. On D_+
the retraction has n=-e; on D_- it has n=+e. On the annulus, Re(rho/r)<0
in its interior and Re(-i tau/r)=-(tau/epsilon)sin(phi). Consequently
the half pi/2<=phi<=pi sweeps the southern hemisphere, and the other
half sweeps the northern hemisphere. Their orientations are the negatives
of the outward spherical orientations. One can also check their degree
from the sign of the polar coordinate as phi increases. The final cycle
is therefore the inward real sphere about the COMPLEX center Y, on the
positive root. The upper-root and lower-root disk pieces have NOT been
assigned fixed opposite far signs: their explicit root paths above end
on the same positive root, with the inherited hemispherical orientations.

All maps are finite piecewise smooth chain homotopies; the collapsed poles
are harmless chain maps. Equivalently one can perturb the polar caps and
take their smooth limit inside the same positive kernel gap. On the final
sphere ordinary Green identity gives I[f]=f(Y), as it must. In particular
the plane period is +p_sigma, not zero. This proves that its regeneration
charge has not been mistaken for an error to be removed.

## 4. Move the local cycle to real fluid, with its outer cap retained

Use the target path y_lambda=R+i lambda B e, 1>=lambda>=0. It belongs to
A by the actual contraction constructed in003. Its compact image has a
positive source-tube clearance. Choose one small a>0 so all translated
complex balls B_C(y_lambda,2a) lie in A and the real ball B_R(R,2a)
misses closure(D). At each target use the inward sphere

    C_lambda={v=y_lambda+a omega:omega in S2}, r=a,

with its SAME f label. A preliminary radius change in the paid ball joins
section3 to C_1. Both traces are holomorphic there. The complete germ
represented by C_lambda is f(y) near y_lambda; consecutive target balls
overlap and identify their full fields, not just scalar values.

Keep the outer S_L fixed. For v in S_L,

    Re (v-y_lambda)^2 >=(L-|R|)^2-B^2>0.

Its physical roots therefore remain on the same sheet throughout this
target path. Its complete period is -p_sigma for U_sigma and p_sigma,
and zero for s_sigma. These identities start in real fluid inside S_L
and extend holomorphically across the displayed common kernel-gap domain.
Thus S_L+C_lambda continues precisely s_sigma and retains total plane
charge -p_sigma+p_sigma=0. The corresponding total field is obtained by
adding the unchanged p_sigma.

## 5. A real filling pays the entire obstacle wall and hidden fluid

Take a sufficiently small fixed outward parallel body D_h, with smooth
boundary Gamma_Dh contained in K and disjoint from B_R(R,a). Its boundary
is in real fluid A0; no germ on or across the actual material wall is
assumed. In the real region

    W=B_L minus (closure(D_h) union closure(B_a(R)))

the actual f is defined, including every portion of the shell which might
be hidden from the common exterior. For target R the positive-root Green
form is nonsingular throughout W. Its oriented boundary identity is

    partial W=S_L-S_a(R)-Gamma_Dh,
    I_(S_L+C_0)[f]=I_Gamma_Dh[f].

This is a full three-chain replacement in A, with no unpaid contact face.
It can be used at the fixed positive h; sending h down to zero merely
recovers the known smooth one-sided traces. For the total field they give

    I_GammaD[U_sigma]=-S_sigma q_D^sigma.

For s_sigma BOTH traces are (-p_sigma,q_D^sigma-partial_nu p_sigma).
Their plane double/single-layer combination is zero in the exterior,
so the same expression follows. For p_sigma the complete exterior
period is zero. Thus this actual return yields

    U_return^sigma=p_sigma-S_sigma q_D^sigma=U_phys^sigma.

No material interior or unobservable fluid component has supplied a
surrogate field. The limiting density is the actual q_D from the same
shell e. The real shell Green identity with outward shell normals
nu_K and -nu_D supplies the full relation to the actual q_K.

## 6. Full collar, all modes, both traces, and the actual defect

Continue the fixed real Gamma_Dh representation through G_Dh, in
particular through the COMPLETE exterior of K. There it is the actual
physical field by the preceding open identity. Choose L1>4M+4, where
M bounds the real support Gamma_Dh. The entire collar around S_L1,
including all angular modes and both traces, is therefore paid.

With the normalization of001-003 and
mu_lm^sigma=integral_GammaD psi_lm q_D^sigma, its coefficients are

    s_return^sigma=sum_lm (-sigma i kappa mu_lm^sigma)
                         h_l^sigma(kappa r) Y_lm(theta),
    b_bad,lm^sigma=0,   eta_lm^sigma=0.

The complete physical expansion and differentiated convergence are the
same calibrated C048 foundation, with no interior spectral restriction.
On the whole exterior of K the ACTUAL branch difference is

    U_return^sigma-U_phys^sigma=0.

It follows in particular that the returned branch has both physical
traces and zero Dirichlet trace on every point of Gamma_K. This zero
difference was proved by an explicit completed return. It was not inferred
by deleting V_t or setting an unspecified remainder to zero.

The formal opposite-sign cut coefficient in001 is a DIFFERENT operation.
It cannot be assigned to the transported halves in section3: their root
paths have been calculated and both end positive. Thus one must not call
sigma i kappa M a measured remaining incoming coefficient of this return.
It is the compensation required if one compares with that formal cut
allocation, not the radiation of an already arrived open source piece.

For a regular test beta_psi, the open pieces retain their side integrals.
After the local deformation and target descent, the southern inward
hemisphere has period +M_real(a;f,psi), the northern one its negative,
by Stokes on the two real half-balls. Their initial periods were +M_t
and -M_t. Hence their actual swept side periods are respectively
M_real-M_t and its negative. This records the exact nonzero side obligation
instead of inferring it away from the zero period of their closed sum.

## 7. What this pays, and the first remaining arrow

This constructs ONE full physical return of the already paid local
system. It supplies the far collar, both traces, radiation identity and
complete real K-wall return for that path. It does not construct a useful
forward zero-preserving path. The contraction y_lambda is generally off Q;
zero Dirichlet values on Q are not transported as zero along it.

The remaining arrow is to connect the initial Q-zero germ to a NEW
distant common Q-zero target on the SAME branch as this returned physical
field, by an actual Q continuation with all source changes paid. A direct
physical path from a far real point to a safe far Q point defines the
physical value there, but does not establish that it is zero. No new
constraint on the hypothetical pair follows from this return alone.

Correctness status: author derivation only. Novelty: explicit completion
and root-label accounting for this particular C145 source system, using
standard local Green topology; no global novelty claim. State increment:
003's return can now be instantiated, but its useful Q-arrival premise
remains open. Contribution to T_QN: organization/payment of one arrow,
not a new original-pair exclusion. This is not a review-ready bearing
packet and does not justify stopping the C145 research.

Reproduce by tracking (w,r) in section3, taking the three real boundary
orientations in section5, and retaining both wall traces before reducing
the plane terms. The calculations are exact; no numerical scattering,
parameter search, model test or independent verifier was used.


---

Source file: DERIVATION_005_ACTUAL_NONPHYSICAL_RETURN_AND_SOURCE_LABELS.md

# C145 calculation 005: an actual nonphysical return of the SAME cycle

AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY, V2_FULL_HISTORY. No independent
review is requested. This computes a genuine continuation difference,
not a formal sign allocation and not a proof of T_QN. The large root
reversal is the already proved C143 packet001 mechanism, reused after
reading its complete proof and dependencies. Its novelty is not claimed.
The present calculation joins it to004's actual V_t return, keeps both
kernel and source-field labels, and computes their DIFFERENT Green laws.

## 1. A supplied path and the exact place it leaves A

Fix an actual point a in D; this is a construction parameter, not a new
centering assumption on D. Let M bound |v-a| for every v in Gamma_D and
Gamma_K. Choose L>4M+4 and connect the real endpoint R in004 through
the connected real G_D to b=a+L e1. All these connectors have the physical
branch. At b use the loop

    y=a+L exp(i theta)e1,       0<=theta<=pi,
    y=a+L(cos theta e1+sin theta e2), pi<=theta<=2pi.

On the first half every original source satisfies
|q_v(y)|>=L^2-2LM-M^2>0; on the real half |q_v(y)|>=(L-M)^2.
A small full complex tube about the compact path has a uniform positive
gap, so the fixed real-source integrals and their source derivatives
give full holomorphic germs there. These are actual q_D, not newly loaded
sources. The same construction applies to q_K. Scaling v-a to zero
preserves the gaps and proves that EVERY source root has winding one.
Thus the roots all reverse. At theta=pi/2 the real part of y is a in D.
Since every real projection of003's A lies in G_D, this path genuinely
leaves A. It is an OFF-Q path, not a reopening of the fixed-source odd-loop
in-Q construction excluded by the complete C143 packet008 proof.

The path is now complete:004 takes the original apex germ to b; the
displayed loop is traversed; reverse the real connector and the004 target
descent, using the continued germs. Those last germs are paid explicitly
in section2, so no reverse-path identification is assumed from a scalar
value. At the far real sphere the source cycle is the whole Gamma_Dh
from004 on its negative root, with its original outward orientation and
its original source-field label. Both actual traces are kept.

## 2. Actual continued field and same-shell correlation

Set J=Phi_+-Phi_- and C=Phi_++Phi_- on the physical real branch. Put

    E_sigma=2p_sigma-sigma J q_D^sigma.

The J pairing is entire Helmholtz and bounded on real space; its actual
smooth sphere amplitude is fixed by the original full far field. In
particular it is not an assumed class for an unspecified remainder.
The complete two-layer root reversal gives, on the whole real exterior,

    s_L^sigma=S_(-sigma)q_D^sigma,
    U_L^sigma=p_sigma+S_(-sigma)q_D^sigma
             =E_sigma-U_phys^sigma,
    U_L^sigma-U_phys^sigma=C q_D^sigma.                 (1)

The last difference is ordinarily NOT entire. Since E_sigma is entire
and the matched U_sigma exists throughout A, E_sigma-U_sigma supplies
the full returned source-field label throughout A and identifies all
reverse connectors by their open overlaps. The full sharp is used:
E_- =2p_-+J conjugate(q_D^+), not a new physical illumination.

For the SAME real shell e_sigma, its two-zero-wall Green identity gives
the equality of all entire regular moments of q_D^sigma and q_K^sigma.
Taking the entire plane tests, or the convergent entire series for J,
therefore proves

    J q_D^sigma=J q_K^sigma on ALL C3.                  (2)

Thus E_sigma is the same actual entire field for both walls. On the
complete shell the continued field is E_sigma-e_sigma, with boundary
data on each Gamma_i, i=D,K,

    value: E_sigma,
    material-to-fluid derivative: partial_nu_i E_sigma-q_i^sigma.

Consequently, for every entire Helmholtz test psi,

    B_Gamma_i(E_sigma-e_sigma,psi)
      = integral_Gamma_i [E_sigma partial_nu_i psi
                            -psi partial_nu_i E_sigma]
                           +integral_Gamma_i psi q_i^sigma
      = + integral_Gamma_i psi q_i^sigma.              (3)

The first integral is zero by the bounded-domain Green identity for the
TWO entire fields. The shell difference of(3) is zero. Hence the actual
two-wall zero PAIRING survives this continuation, even though the actual
returned Dirichlet traces are E_sigma, not zero. This is the precise
two-wall correlation; it cannot be promoted to return preservation.
All hidden fluid is the same e_sigma, and both traces are displayed.

## 3. The full V_t Green period: roots and source labels are separate

Use the original Z0=S_L+V_t, evaluated near its original apex; the sphere
radius may be enlarged independently as in004. There are TWO different
operations below. In each line every piece of the complete V_t, including
its full annulus, remains present with its inherited orientation.

Operation A is the ACTUAL continued target representation: retain the
original source f=U_sigma and reverse EVERY kernel root after the loop.
The two disk roots +i sqrt(tau^2-rho^2) and its negative swap; the entire
annular root epsilon exp(i phi) changes to its negative. No multiplicity
or projected sheet is deleted. Since Phi_sigma(-r)=-Phi_(-sigma)(r),

    I_(deck V_t)^sigma[U_sigma]=-U_sigma.

For the outer sphere, the complete Green identity for J gives
I_SL^sigma-I_SL^(-sigma)=-sigma Jq_D^sigma. Since
I_SL^sigma[U_sigma]=-p_sigma inside the sphere,

    I_(deck S_L)^sigma[U_sigma]=p_sigma-sigma Jq_D^sigma.

Their sum is p_sigma-sigma Jq_D^sigma-U_sigma=s_L^sigma, exactly(1).
For the original plane alone the two terms are +p_sigma and -p_sigma;
its total Green charge is still zero. Its local regeneration charge has
changed sign, not vanished. This representation is the deck image of the
complete nonincident source homotopies in004, so it gives a completed
cycle, not the unclosed opposite-sign allocation of001.

Operation B changes the SOURCE FIELD to its returned label
f=U_L^sigma=E_sigma-U_sigma while retaining the ORIGINAL kernel roots.
The local complete period is

    I_Vt^sigma[U_L^sigma]=E_sigma-U_sigma,
    I_Vt^sigma[U_L^sigma-U_sigma]=E_sigma-2U_sigma.      (4)

The outer period is -E_sigma+p_sigma, because E_sigma is entire.
Therefore I_Z0^sigma[U_L^sigma]=-s_sigma. It is NOT s_L^sigma.
The exact additional radiation contribution needed to represent the
actual continued scattered field using these source labels and these
original roots is

    s_L^sigma-I_Z0^sigma[U_L^sigma]=-sigma Jq_D^sigma.  (5)

Equation(5) is a proved entire correction in this specified construction.
It does not turn the actual branch difference Cq in(1) into a J field.
It records exactly what goes wrong if kernel-root transport and source-
field transport are identified. The whole plane coefficient in E_sigma
is 2, and the two sharp phase factors remain the original ones.

## 4. Actual incoming coefficients and complete outer collar

Choose a full real sphere S_R outside4 times the support bound plus4.
The actual returned field(1), both its traces, and its extension through
the WHOLE real exterior of K have been identified. In the complete
harmonic normalization of001-004, with
mu_lm^sigma=integral_GammaD psi_lm q_D^sigma, its wrong radial coefficient
and original-radiation DtN defect are

    b_bad,lm^sigma=-sigma i kappa mu_lm^sigma,
    eta_lm^sigma=-2 mu_lm^sigma/[R^2 h_l^sigma(kappa R)]. (6)

This time(6) belongs to an actually arrived field. The sequence mu is
not identically zero: otherwise the complete physical far field would
vanish, Rellich would give s=0, and the original nonzero plane could not
satisfy the actual sound-soft wall. This uses the full angular basis.
No uniformly selected harmonic, finite truncation or nonresonance is used.

In Operation B, the apparent field -s has the original radiation sign.
The correction(5) cancels all those coefficients and supplies exactly
the wrong-sign sequence(6). Both traces must be retained for this
calculation; a value-only comparison misses the cancellation.

## 5. The full returned Q trace and the failure which remains

Near the initial apex, U_sigma is zero on its paid Q patch. Thus(4) on
that patch equals E_sigma. E_sigma cannot vanish on any open Q patch:
it is entire, Q is connected and smooth (full C143007 proof read), so
such vanishing would continue to the real Gamma_K. The exact bounded-
entire rigidity in C143007A would then imply E_sigma=0. But on real
infinity E_sigma=2p_sigma+O(1/r), a contradiction. Here its bounded-entire
membership is proved before that theorem is used. The alternative
complete argument is C143 packet001 section7, already read.

This returned branch therefore fails the zero-wall requirement at both
the complete real K wall and its continued open Q patch, despite the
exact two-wall pairing(3). It cannot be used as a zero-preserving return
in003. The failure is an actual computed nonzero function, not a claim
that a tool rejection prevents a mathematical proof.

Correctness: author calculation using fully read carrying predecessors.
Novelty: the large loop and nonzero wall defect were already C143 results;
the present state addition is their completed use with the SAME V_t and
the explicit distinction(4)-(5) between source labels and kernel sheets.
Original-target contribution: no new competitor exclusion. This route
computes the requested genuine branch difference but does not close T_QN.

First open arrow: construct a useful Q continuation through the necessary
source changes whose actual return has the zero traces, rather than the
explicit E_sigma trace calculated here. This file is not a review-ready
bearing proof and is not a reason to end the active research.

Reproduction: check the sourcewise q gap and winding, retain the two
layer terms before reduction, replay the deck image of004's homotopies,
then compute(3)-(6) with both full traces. No new numerical experiment,
verifier, role, service change or clock reset has occurred.


---

Source file: DERIVATION_006_FORWARD_ROUTE_SCREEN.md

# C145 forward-route screen after the two actual returns

AUTHOR_RESEARCH; no independent review or new accepted premise.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.

## 1. The hidden-fluid comparison is automatic and is not pursued

Let w=e_sigma 1_(K minus closure(D)) and
g=q_K^sigma delta_GammaK-q_D^sigma delta_GammaD, with the actual
material-to-fluid normals. Distributional integration by parts gives
(Delta+kappa^2)w=-g. Since (Delta+kappa^2)Phi_tau=-delta,
Phi_tau*g=w for either tau, by moving the differential operator onto
the compact distribution w. Thus J*g=0 and C*g=2w on real space.
In the shell the fixed K-source opposite-root evaluation is E_sigma,
whereas the actual D-source returned field of005 is E_sigma-e_sigma.
Their difference is exactly the shell field. Its two normal jumps are
retained by g. This is the SAME complete shell Green identity, not an
additional incoming constraint. No new derivation packet is made from it.

## 2. The coordinator polynomial is an interface, not an arrival

COORDINATOR_002_NULL_RAY_POLYNOMIAL.md and its exact residual output were
read. The variable there is h in Y+h(A-Y); it is the complement of the
positive-height fraction lambda below. Its A4 can have either sign.
No convexity of this quartic, extra root, or applicability to tilted Y_c
is inferred. In particular a root at an already paid source point does
not make the actual field vanish there: a Q path carrying its zero
germ still has to be supplied.

There is a geometric limitation independent of that polynomial. For
ANY of the actual empty-disk apices Y=R+i B e and a circle contact A,
put Y_lambda=A+lambda(Y-A), 0<lambda<1. Its real disk has center
R_lambda=A+lambda(R-A), radius lambda B, and the same normal e.
It is contained in the old empty disk, internally tangent at A. Moreover
its entire positive-height past cone is contained in the old cone:
at height T<=lambda B a new cone point has real displacement from R
bounded by

    |R_lambda-R|+(lambda B-T)
       =(1-lambda)B+lambda B-T=B-T.

Consequently, even a proved additional Q zero on this null segment,
followed by the same empty-disk cone construction, supplies no new
source footprint. At every fixed positive height all these germs are
already paid by C144 review002. This does not rule out a Q connection
that exits the old envelope using other directions; it explains why
finding another scalar quartic root alone would not meet the requested
forward transport goal.

## 3. Decision and first open arrow

Do not make an independent algebraic subproblem or an expanded hidden-
fluid calibration out of sections1-2. The next substantive route must
cross the boundary of the actually paid source/target envelope and pay
the source-label changes there, or extract a nonautomatic two-wall
constraint for that crossing. The first open arrow remains a useful
same-branch Q continuation beyond the paid initial source envelope.

Reproduction: two distributional integrations by parts for section1;
the displayed triangle inequality for section2. No numerical search,
additional illumination, source analyticity, or zero-height germ is used.


---

Source file: FORWARD_ATTEMPTS_007.md

# Forward attempts after006: actual missing data, not a new theorem

AUTHOR_RESEARCH. This is an active failed-path record, not a terminal
result or a review packet. T_QN remains the unchanged target.

## 1. Coordinator003/004 checked in their exact scope

The four-term nonnegative decomposition in Coordinator003 is exact.
For the canonical cone it excludes every Q point with x>=z except the
apex. Coordinator004's perturbation calculation also checks: the gradient
and Hessian bounds follow from the real orthogonal pullback of the
diagonal original quartic; the two interpolated points differ by at most
(5+sqrt(2))delta; multiplying by |w0|<=sqrt(2) gives its stated C0.
The directional quotient uses P(Y)=P(Y0)=0 before dividing by tau.
No old unspecified tilted apex is retrospectively put inside delta0.
These inputs are failure tests, not imported continuation theorems.

## 2. A global mixed-problem shortcut has a concrete geometric defect

The local analytic mixed construction in C143005 Parts VI-XI has been
re-read. It requires a complete actual initial footprint, compatible
wall corners and a uniformly timelike boundary on the entire causal
lens. Analytic coefficient bounds alone do not supply those conditions
on a later lens. The old C144007 sections3-4 have also now been read:
they explicitly retain the new exterior source face and exhibit a real
source inside K incident to a forward exterior face after first contact.
That exact countercheck is not rebranded here as a new calculation.

There is additionally a simple exact reason not to extend the *timelike*
mixed problem to every complete canonical past cone. Put

    B=sqrt(2), z=sqrt((sqrt(37)-1)/2),
    T=1, s=sqrt(2), x=sqrt((sqrt(15)-1)/2).

The canonical apex (z,B,iB) and X=(x,s,iT) both belong to Q. The latter
is strictly inside that apex's past cone. Indeed z<8/5 and x>19/16,
so z-x<33/80<sqrt(2)-1; all these inequalities follow by squaring
positive rational quantities. Since s=B, this is the cone inequality.

For F=P(x,s,iT), write S=x^2. At X, S^2+S=7/2, and direct expansion gives

    (F_x^2+F_s^2-F_T^2)/4 =15 S-36<0,

because S<2. Thus this Q patch is spacelike, although the canonical
apex itself is timelike. A single timelike-wall energy argument covering
the whole past region would have a false geometric premise. This does
not assert a singularity of the field and does not exclude a different
transport avoiding or paying that patch. No numerical scan was used.

## 3. Continuing a contact ray FORWARD changes the original source cut

Keep the same actual disk, source contact A, B, n=(R-A)/B, e and t.
For an original REAL wall source v=A+xi n+tau t+u e and a forward ray

    y_h=A+h B(n+i e), h>1,

the exact kernel square is

    q_h(v)=xi^2+tau^2+u^2-2hB xi-2i hB u.           (F1)

Consequently new incidences satisfy u=0 and

    h=(xi^2+tau^2)/(2B xi), xi>0.                  (F2)

The OLD empty disk proves only that the quotient in(F2) is >=1.
It does not put it above the desired forward parameter. At any other
old circle contact A' with xi'>0, q_h(A')=2B xi'(1-h)<0.
Multiple or infinitely many contacts were allowed by C144002 and
remain allowed here. A forward expansion about A cannot discard them.

In the actual smooth slice graph xi=f(tau,0), if
f(tau,0)=(k/2)tau^2+o(tau^2) and k>0, the quotient(F2) tends to1/(Bk).
The accepted curvature inequality k<=1/B permits equality. Hence
transversality alone supplies neither a positive uniform next-source
gap nor the previously used positive-eta strip bounds for all h>1.
The full existing germ pays a short part near h=1; (F1) does not extend
that actual holomorphic radius or identify a later branch.

If an actual supporting slice had xi<=0 for every source, this specific
ray would have no other incidents. That is an explicitly conditional
test, not an added hypothesis on D and not a claim about the selected A.
Even then an off-Q forward ray gives no zero trace at another Q point
without an actual Q connection. Replacing D by a convenient convex
auxiliary source surface would leave the full two traces and its new
cap terms; it would not resolve this issue.

## 4. Where the same-shell relation actually stops

The complete older C144006 source-curtain identity has now been read:
for its precisely specified zero-extension cut field W_E,

    (partial_t-i partial_a)W_E=S(t)(q_E delta_GammaE).

Thus a holomorphic continuation U requires the compensator U-W_E to
cancel that exact defect. Subtracting the D and K equations gives the
same shell Green identity recorded briefly in006; it does not determine
their common compensator. Neither (F1) nor the timelike-wall estimate
supplies the missing full source germ on the new exterior face. This is
the first unsupported implication in these two proposed forward uses.

No generic DtN, angular-moment classification, new source norm, local
regularity theorem, or independent review is proposed from this note.
The operational target remains a paid useful Q continuation leaving
the old source envelope, or a genuinely nonautomatic two-wall constraint
on the source contribution of such a crossing.


---

Source file: DERIVATION_008_FIXED_CONTACT_Q_FAMILY_TEST.md

# Fixed-contact Q families: exact directions and the unpaid source component

AUTHOR_RESEARCH. This is a screened source-removal route on the SAME
actual contact construction, not a new local continuation theorem or a
proof of T_QN. No review of001-004 is repeated. The original clock and
the original two full phases are unchanged.

## 1. The proposed actual input, and the exact direction map

Fix one real contact A of the actual transverse empty disk, and put
nu=nu_D(A). For a candidate unit imaginary direction e with
c=|nu-(nu.e)e|>0, set d=nu.e and

    n=(nu-d e)/c,     t=(e-d nu)/c.

Then t is a real unit vector tangent to Gamma_D at A, c^2+d^2=1,
and, with c+i d=exp(i theta),

    n=c nu-d t,   e=d nu+c t,
    n+i e=exp(i theta)(nu+i t),   -pi/2<theta<pi/2.       (1)

Thus the proposed vertices are EXACTLY

    Y=A+zeta(nu+i t),  Re zeta>0,
    zeta=B exp(i theta),  B>0,  P(Y)=0.                  (2)

Equation(2) imposes the correct radial contact normal. It does not imply
that the disk has empty interior, that every other source contact is
paid, or that Y is reached by the old source-field branch. These remain
separate requirements of the actual reverse-cone construction.

Write a=nu+i t in the ORIGINAL coordinates of P. The complete polynomial is

    F_t(zeta)=P(A)+c1 zeta+c2 zeta^2+c3 zeta^3+c4 zeta^4,
    c1=sum_j(4 A_j^3+2 A_j)a_j,
    c2=6 sum_j A_j^2 a_j^2,
    c3=4 sum_j A_j a_j^3,
    c4=sum_j a_j^4.                                    (3)

Here sum a_j^2=0 removed only the quadratic contribution of sum y_j^2.
No kernel sheet, source multiplicity, or physical Green term was removed.
An orthogonal change to adapted coordinates requires transforming P too.

If N=grad P(Y) and N.a is nonzero, a differentiable tangent-circle
parameter t(tau) has the locally continued algebraic root

    zeta'=-i zeta (N.t')/(N.a).                         (4)

This is an implicit polynomial-root calculation. The actual holomorphic
field is available on this root arc only while its full neighborhood lies
in the already paid field domain. At N.a=0 formula(4) is not used.

## 2. What the neighboring FULL Q germ actually covers

Let Y0=A+B0(n0+i e0) be the actual transverse vertex, with
c0=|e0-(nu.e0)nu|=nu.n0>0, and t0=(e0-(nu.e0)nu)/c0.
For any candidate Y in(2) with Hermitian |Y-Y0|<r<B0, normalize its
imaginary part I to e=I/|I|. The elementary normalization inequality gives

    |e-e0| <= 2r/B0,
    |t-t0| <= 4r/(B0 c0).                              (5)

Indeed projection to nu-perpendicular is a contraction, followed by
normalization of a vector whose reference length is c0. These inequalities
apply to every root and do not rely on a parameter count or simple roots.
For r<B0 c0/8 the image lies in |t-t0|<1/2. In particular the two unit
directions perpendicular to t0 in T_A Gamma_D are not covered by this
neighboring family. Their distances from each of t0 and -t0 are sqrt(2).

The actual full sharp is used as follows, NOT by conjugating U+(Y).
If U- is continued along gamma from its initial full sharp germ, then
overline(U-(bar z)) along the conjugate path bar(gamma) supplies a germ
of U+ near bar Y. The real coefficients of P preserve its Q zero trace.
In(2) this takes (zeta,t) to (bar zeta,-t). Therefore this legitimate
extra input supplies the ANTIPODAL direction arc. The two fields at Y
itself have the same characteristic geometry; having both does not rotate
that geometry into the perpendicular directions.

The exact remaining characteristic components in this proposed inference
are nu+i t_perp and nu-i t_perp, with t_perp perpendicular to t0. Even
granting removal of all components represented by the two arcs in(5)
would not pay a full ambient source germ at A. No uniform continuation
radius or extension of the root arc around the entire tangent circle is
contained in the neighboring-germ hypothesis. This is the failure of
the proposed inference, not a new counterexample to the original pair.

## 3. Coordinator005 checked; the actual-contact distinction

COORDINATOR_005_NULL_DIRECTION_COVERAGE_TEST.md is used only as an exact
geometric pressure test. At A=0, nu=sqrt(2/3)(1,-1/2,-1/2) and
t=(0,1/sqrt(2),-1/sqrt(2)), a=sqrt(2/3)(1,omega,omega^2), omega^3=1,
omega!=1. Both sum a_j^2 and sum a_j^4 vanish, hence F_t=-1. The same
holds at -t. The ball centered at -epsilon nu of radius epsilon is a
legal strictly interior geometric example for epsilon<1/4, since
|y|<1/2 implies sum y_j^4+sum y_j^2<1. It is NOT a same-data example and
is not asserted to furnish the selected C144 contact.

For an unperturbed canonical contact, that last distinction is decisive:
A lies on the circle centered at R=(z,b,0), radius b, so

    |A| >= sqrt(z^2+b^2)-b
         >= rho/[sqrt(1+Lmax^2)+Lmax] >0,
    Lmax=(5/8)^(1/4).                                  (6)

The bound b/z<=Lmax follows from
(b/z)^4=(1+1/z^2-1/z^4)/2<=5/8. Thus A=0 is not an actual canonical
first contact. A sufficiently close NEW tilted selection also avoids0;
no unquantified old tilted vertex is retrospectively assigned a numerical
neighborhood. Formula(5) does not need(6).

There is a further exact algebraic distinction. For every real A!=0 and
real orthonormal nu,t, F_t is nonconstant, hence has at least one finite
complex root. Here is a full proof. If c4=0, put b_j=a_j^2. The equations
sum b_j=sum b_j^2=0 show that, after a permutation,

    a_j=alpha epsilon_j (1,omega,omega^2)_j,
    alpha!=0, epsilon_j in {1,-1}.

This follows because the elementary symmetric functions of the b_j
have s1=s2=0: their cubic is X^3-s3, and s3 cannot be0 unless all a_j=0.
If also c2=0, reality of A implies A_1^2=A_2^2=A_3^2=r^2. For A!=0,
r>0. If c1=0 as well, the real linear relation among 1,omega,omega^2
forces A_j=r eta epsilon_j with a single eta in {1,-1}. But then

    c3=12 alpha^3 r eta !=0.

Thus c1,c2,c3,c4 cannot all vanish. This proves finite-root existence,
NOT Re zeta>0, empty-disk admissibility, a same-branch Q connection,
or a source germ at that root. In particular it does not fill the two
missing directional components identified in section2. A large or an
unreached root cannot be used as a finite paid source chart.

## 4. Why the full Q zero restriction has not paid those components

The actual neighboring Q zeros were used to restrict the vertex family
by(2)-(4); they were not replaced by freely chosen apex values. However,
an algebraic Q point supplies only a target location. Continuing the
scalar zero along the algebraic curve does not continue the transverse
normal trace of U. That trace is exactly needed in the full Green form.
Likewise a change of e may make the new disk meet other portions of D;
the old empty-disk proof does not apply merely because A remains tangent.

Consequently this route does NOT supply a new full germ at A, an allowed
source-face crossing through A, or an additional incoming constraint.
The unsupported step would be: the two reached direction arcs plus a
finite root in each other algebraic direction give its actual full source
germ. We discard that step. No new unconditional removability example is
developed, and no generic local-cone strengthening is substituted for it.

Correctness status: author calculation only. Novelty: a route-specific
direction/root audit, not a new pair exclusion. T_QN contribution: none
yet. The main first open arrow remains a useful same-branch Q continuation
beyond the paid source envelope with its actual new source contributions.

Reproduction: substitute(1) into Y, expand the specified P to obtain(3),
differentiate F_t=0 only when its derivative is nonzero, apply the two
normalization bounds in(5), and check the roots-of-unity argument above.
Dependencies are the already read actual C144002 contact/germ statement,
the full sharp definition, elementary polynomial algebra, and the exact
coordinator005 diagnostic in its stated scope. No external theorem,
numerical computation, review call, model role or service change is used.


---

Source file: DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md

# An actual Q approach to a single global support contact

AUTHOR_RESEARCH. This is a new actual open Q path, with a specified
physical field and root lift. Its contact endpoint is NOT yet a paid full
germ. It is not an exclusion of an original pair and does not inherit
review_001. No extra condition on D is imposed.

## Statement and hypotheses

Keep the fixed P, K, kappa, original unit plane and hypothetical equal-data
pair of the TASK. Let r=max{|v_j|: v in closure(D), j=1,2,3}. Then r>0.
Choose an attaining point A and a signed coordinate permutation so that

    A=(r,alpha,beta),     r>=alpha>=beta>=0,
    closure(D) subset {v_1<=r}.

This coordinate change preserves P exactly. The incident direction and
both full phases are transformed covariantly; they are not replaced.
Smoothness gives nu_D(A)=e1. Other points can attain v_1=r; no uniqueness
of the support point, strict convexity, or curvature condition is assumed.

There is an explicit continuous path Y in Q, starting at a real point of
Gamma_K, with the following properties up to a finite endpoint:

    Y=(x,alpha+i B t2,beta+i B t3),
    t2^2+t3^2=1, B>=0, x>r+B.

At the endpoint x=r+B, B>0. Throughout the open path all actual real
sources have their physical principal roots and full U+ and U- germs.
Both continued fields vanish on the local Q germ. At the endpoint the
only real source incidence, even for the whole material closure, is A.
The endpoint quartic is noncharacteristic and its restriction to the
support null leaf has nonzero derivative with positive real part.

The endpoint field germ itself is not included in this statement.

## 1. A source gap for the full supporting tube

In real orthonormal coordinates based at any global support point, write
z_n=nu.(Y-A), z_t for the two tangential coordinates. The open convex set

    T_A={Re z_n > |Im z_t|}

has no restrictions on Im z_n or Re z_t. For any real source v in the
supporting halfspace, set d=Re Y-v and I=Im Y. Then
d_n>=Re z_n>|I_t|. If q_v=(Y-v)^2 were nonpositive real, we would have
d.I=0 and |d|<=|I|. Orthogonality gives

    d_n^2 <= |d|^2 |I_t|^2/|I|^2 <= |I_t|^2,

when I!=0, a contradiction. For I=0, q_v=|d|^2>0 directly.
This inequality is also valid when I_t=0: orthogonality then forces
d_n=0 if I_n!=0. Thus q_v avoids the entire nonpositive real axis.
On every compact subset of T_A the compact actual source wall has a
uniform positive distance from that cut. The principal square root is
therefore holomorphic, with its real positive normalization unchanged.

The original full Green representation, or its already justified exterior
reduction U_sigma=p_sigma-S_sigma q_D^sigma, consequently defines the
actual holomorphic physical fields throughout T_A. This follows by
imaginary contraction to real fluid points and differentiation under the
compact source integral. It includes all source components and densities.
The same argument applies to the full two-layer representation if it is
retained. No replacement of the actual source field is made.

## 2. Explicit imaginary curve

If beta=0, take t=(0,1) in the (2,3) plane and let B increase from0 to
infinity. If alpha=beta>0, take t=(1,-1)/sqrt(2) and again increase B.
In both cases Im P(x,alpha+i B t2,beta+i B t3)=0 identically for real x.

For alpha>beta>0 define

    L(t)=alpha(1+2alpha^2)t2+beta(1+2beta^2)t3,
    C(t)=alpha t2^3+beta t3^3,
    theta0=-atan[alpha(1+2alpha^2)/(beta(1+2beta^2))],
    thetaInf=-atan[(alpha/beta)^(1/3)].

Then -pi/2<theta0<thetaInf<0. Let theta decrease continuously from
theta0 towards thetaInf-pi, set t=(cos theta,sin theta), and put

    B(theta)^2=L(t)/(2 C(t)),   B(theta)>=0.             (1)

On this open angular interval L and C are both negative. Indeed each
has exactly one zero modulo pi: the displayed theta0 and thetaInf,
respectively. Their signs immediately below theta0 are negative.
At theta0, L=0 and C<0; at thetaInf-pi, C tends to0 from below and
L has a negative nonzero limit. Thus B is continuous, starts at0, and
tends to infinity. Monotonicity of B is neither claimed nor needed.
The full exact imaginary part is

    Im P(x,alpha+i B t2,beta+i B t3)
      =2 B [L(t)-2 B^2 C(t)]=0.                        (2)

All three cases give a specified continuous unbounded imaginary curve.
The special cases are essential, not limits with divided zero coefficients.

## 3. The first support contact on Q

At the prospective support boundary x=r+B define

    H(B,t)=Re P(r+B,alpha+i B t2,beta+i B t3)
      =P(A)+(4r^3+2r)B
       +6[r^2-alpha^2 t2^2-beta^2 t3^2]B^2
       +4r B^3+(1+t2^4+t3^4)B^4.                     (3)

Here P(A)<0, r>0, and every coefficient after the constant is
nonnegative, with the linear coefficient strictly positive. Along the
continuous curve of section2, H begins negative and is positive for
large B. Stop at its first zero along that parameter curve. This is a
finite parameter before its unbounded end; B_*>0 there. Before that
first zero H<0. This definition does not assume differentiability of
a contact front or a monotone imaginary radius.

For each preceding parameter put

    S=1-alpha^4-alpha^2-beta^4-beta^2
       +B^2[1+6(alpha^2 t2^2+beta^2 t3^2)]
       -B^4(t2^4+t3^4),
    x=sqrt[(sqrt(1+4S)-1)/2].                          (4)

Equation(3) with H<=0 says
S>=(r+B)^4+(r+B)^2>0. Thus (4) is well defined and continuous, and
x>=r+B, with strict inequality before the endpoint. Equations(2),(4)
give P(Y)=0 exactly. At B=0, x>r and Y is a real Gamma_K point in the
physical fluid. The entire preceding path is in T_A by x-r>B.

The actual fields and both normal traces in full neighborhoods therefore
continue by the original fixed-source formula. The initial physical
Q zero propagates along this path by holomorphic identity on Q. To
justify the use of smooth Q charts everywhere, note the following bound.
Let I_j=B t_j, j=2,3, and N=grad P(Y). Then

    N1=2x+4x^3,
    |Im(N2,N3)| <= B(2+12r^2+4B^2),
    N1 >= 2(r+B)+4(r+B)^3
        > B(2+12r^2+4B^2).                            (5)

Hence Re(N.N)=|Re N|^2-|Im N|^2>0, in particular Q is smooth and
noncharacteristic throughout, including the endpoint. The same path
can be joined to the previous physical starting germ through the real
Gamma_K collar; no new illumination or independent branch is selected.

## 4. The exact endpoint and the unpaid step

At Y_*=(r+B_*,alpha+i B_*t2,beta+i B_*t3), any real v in closure(D)
has d1=r+B_*-v1>=B_*. If q_v is nonpositive real, then d.I=0 and
|d|<=B_*. Equality forces d=(B_*,0,0), so v=A and q_A=0.
Thus A is the ONLY incidence and all other sources avoid the root cut.
The complete incidence disk lies in {v1>=r}, touching that plane only
at A. Its radial normal is exactly nu_D(A)=e1.

For the fixed terminal t, write a=e1+i(0,t2,t3). The restriction
F(zeta)=P(A+zeta a) has the coefficients of (3) as its real coefficients,
while its imaginary part at real B is 2B[L-2B^2 C]. Consequently

    Re F'(B_*)=(4r^3+2r)
       +12[r^2-alpha^2t2^2-beta^2t3^2]B_*
       +12rB_*^2+4(1+t2^4+t3^4)B_*^3 >0.             (6)

This pays transversality of Q with the support null leaf, as well as
noncharacteristicity(5). It does NOT pay a full germ at the incident
endpoint. The source gap is not uniform as v approaches A and the
target approaches Y_*. There has been no evaluation of the singular
source integral there, removal of a density component, or assignment
of a new root sign.

The C143005 real Wick timelike mixed construction cannot simply be
invoked here: at general alpha,beta the fixed Wick slice of P is
complex-valued, rather than its proved real timelike wall. Inequality(5)
does not by itself supply that missing mixed problem or all its traces.
The first remaining step for this specific path is a full actual germ
at this single support contact, or another justified transport past it.

## Scope, dependencies, reproducibility

The path is a real new arrival construction up to its contact endpoint,
not a full contact crossing and not a new incident-period constraint.
It uses the actual original density and unit plane from the complete
C143002/C048 physical foundations, the fixed polynomial, compactness
and elementary algebra. It does not use C144008 or an external theorem.
Check (2) by expanding the two tangential quartics, (3) by substituting
x=r+B, (4) by solving x^4+x^2=S, and (5) componentwise from
Im(2(A_j+iI_j)+4(A_j+iI_j)^3)=I_j(2+12A_j^2-4I_j^2).

The coordinator's inner-representation countercheck remains decisive:
T_A and this source-gap path do not themselves exploit the full zero
wall of D. The same method can approach a support point of an inner
analytic representation surface for U_K. No contradiction follows
without an additional step that uses the actual D zero wall.

Correctness: author derivation only. Novelty: a specified physical Q
approach with one globally supported contact, replacing the earlier
arbitrary-contact direction-count inference. Actual state increment:
the open path, its full phase/root lift and its single-contact geometry
are paid. T_QN contribution: an entry construction, no pair exclusion.


---

Source file: SUPPORT_LEAF_CHECK_010.md

# Support leaf tool: checked conditional boundary and current use

AUTHOR_RESEARCH. The full source text is
data/c145.refs/COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md.
It has been read in full. No external propagation theorem is imported.

The displayed proof gives a valid conditional full-ambient extension
mechanism: in coordinates a=z_n-i z_t, b=z_n+i z_t, s=z_l, the transverse
ball centered at (b,s)=(epsilon,0) of radius epsilon lies in the physical
tube when 2epsilon<m. The source text uses the stronger epsilon<m/4.
The initial germ gives radius 2epsilon over G0. Homogeneous Taylor
coefficient norms have subharmonic logarithms in a. Applying the
two-constants principle at each finite degree and taking r up to epsilon
gives a radius strictly greater than epsilon on every specified compact
a-path. The two finite suprema come from the actual tube and the actual
seed germ; there is no assumed bound on the desired extension.

The new germs contain both traces and preserve the Helmholtz equation,
the physical branch, and each separately supplied full phase. The
entire plane term keeps coefficient one by holomorphic uniqueness.
Agreement of local extensions is fixed on their open tube intersections;
their radii can be shrunk to balls centered on the leaf, whose overlaps
meet the tube after a small positive-b perturbation. Thus gluing does
not select a new source-field label. No uniform radius at a=0 or infinity
is asserted.

Current actual applicability: DERIVATION_009 supplies a physical Q path
to a single support contact and verifies a simple transverse Q root on
this leaf. It DOES NOT supply a full germ at that endpoint. Consequently
the propagation tool is not yet applied to manufacture that seed, to
assert another Q root is zero, or to claim a complete transport. This
is the exact unresolved use boundary, not a completed target result.

The inner analytic representation-surface countercheck is retained.
Neither the tube nor this conditional extension uses U|Gamma_D=0.
Any later pair exclusion must contain a new step using that actual zero
wall, the correct q_D, and the original incident charge.

No fresh review is requested by the author. The coordinator candidate
and this check do not inherit review_001's correctness label.


# Final target theorem: T_QN remains unproved

## statement

The complete original authoritative input follows verbatim.

# C145：两壁相关源对真正分支差的额外入射约束

状态 PREPARED；网页发布没有启动本机。后附启动语授权一次新的 C145 实际研究，不是只更新待执行配置。接续 C144，终极目标为一般 CB 唯一性；本轮仍聚焦四次参考的严格嵌套子目标，不换几何、不重开物理反例扫描。

## 1. 目标与证据基线

令 P(y)=sum_i(y_i^4+y_i^2)-1，K={P<0}。任意固定 kappa>0、实单位 delta，只用系数一的 p(y)=exp(i kappa delta.y)。主目标 T_QN：任意合法光滑 CB 障碍 D 满足 closure(D) compactly contained in K 时，F_D!=F_K。D不要求包含中心、凸、星形、解析或简单谱，保留全部共振。一般相交、包围及两件任意非四次参考仍在本轮范围外。

C144数学提交4a46bed5453b9030ebf1b89e45c432caefe18f56，终场eec6c9fdd7efae8ca1e3568c936e7e1a908894c3。三项实际correct只覆盖反向正高度区间、固定闭截锥及完整局部循环源费用；没有向前到达、严格端点预算或新原对排除。准确固定路径见SOURCES.md。

本轮的集中难题是：在一项真正有助于向前推进的实际传输中，由同一壳场的两壁相关法向数据，对留下的周期所产生的额外入射分量取得非自动约束。建议检测器是固定真实外球上的出射DtN缺陷；它只是精确接口，不是已经找到的新唯一性机制。若另一项更直接的两壁配对能产生原源矛盾，可采用；不要为检测器另建一套无用的通用求解器。

## 2. 首先纠正本轮究竟研究哪个“周期”

完整阅读C144 DERIVATION_025_CLOSED_CONE_CAP_TEST.md。其局部差链 Pcal 满足 I_Pcal[U]=U、I_Pcal[p]=p、I_Pcal[s]=s，在原四次壁上 I_Pcal[s]=-p，两相绝对乘积为1。这是再生完整场的周期，不是“应该为零但尚未证明”的误差。

不得布置或暗用 I_Pcal[s]=0；也不得直接给它加一个小于1的两相预算。研究对象应为一次已经实际构造的继续，与明确固定的物理分支之间的差，或为这种差提供约束的完整两壁源配对。

必须区分：核根标签、源场自身继续标签、目标场的继续路径、源链取向/重数、全部原平面波补偿。局部恒等再生、同路径两壁相等、随意换成一个新表示面均不是新的分支信息。

## 3. 唯一主实施：额外入射由哪些完整源周期产生？

在一个实际已到达的完整真实球面领圈 S_R 附近，令 Lambda_R^+ 是原出射DtN，Lambda_R^-为入射DtN，均用径向向外法向。对保持标签的继续场 U_gamma^sigma，sigma=+或-，定义

    eta_gamma^sigma=(partial_r-Lambda_R^sigma)(U_gamma^sigma-p_sigma)|S_R。

其中p_+=p、p_-=p^-，负相为从起点定义并一起传输的完整sharp，不是在复目标点随手共轭。原物理分支的eta为0；继续分支不自动为0。球面必须实际有全场及法向迹，不能只知道曲线上的值。

MATH_NOTE给出全部球谐模式下的精确Wronskian检测式，并将额外入射系数写成完整源链对正则整个Helmholtz测试函数的Green周期。先核实这些式子和符号，随后立即用于一个实际传输，而不是把标准DtN或加法定理作为主成果。

核心候选箭头：同一e=u_D|_(K\closure D)的q_K,q_D及实际传输的全部侧面/周期，强制该次有用传输的eta_gamma^sigma为0；或者给出另一个可独立计算、与原零壁/单位入射不相容的精确约束。不要宣称任意继续路径、任意周期或任意源都满足它。

推荐具体计算：将该次传输产生的完整“错误辐射符号”部分，用MATH_NOTE的正则测试周期表示；计算其与两原壁相对边界的差。两壁在实壳中的正则测试恒等式确实为0，但这只能消去已证明属于那个相对类的部分。剩余链、源场分支差、接触界面和原平面波电荷须逐项留下。任务要求证明这个实际剩余量受到新限制，而不是将它改名为未控项后结束。

只需选择一项足以推进原反证的真实传输；不强制先分类全部单值化群、全部周期或全部奇异源。优先采用精确系数恒等式，不强制全模式稳定逆。可用同一壳场的两个真实相位作有限非零配对，但不能增加物理照射。

## 4. 与已有成果的准确接口

A. C144三项局部定理可以提供入侧场、源胚、双盘和环带；不能从其范数上界推出向前到达。第零高度端点仍没有自动给出全复邻域。

B. C144未验收DERIVATION_008_ACTUAL_REAL_SOURCE_MATRIX.md给出了实际两实源的正定Gram候选及全壁配对。若使用，先核实整条承重链。它最多检测已进入对应有限span的部分，不能自动把任意周期投到该span，更不能删除正交余项。

C. C143007只适用于整个且实空间有界的实际差场，或其已支付的紧J周期类。先证明归属才能调用，不以局部零壁/紧源/有限费用代替。

D. C143008已否定仅凭严格嵌套就存在固定原实源避让的奇回路。不继续这种几何搜索。真实继续可以更复杂，但每个跨越必须支付。

E. C144025的再生周期和外球补偿是必保留的校准。外球源积分在局部目标的身份不能未经继续追踪而搬到外球外的目标；穿过补偿源面会改变完整公式。

F. C144012已经保存实际商的原平面波点电荷及其Fourier正则性障碍，不再通过乘掉频率因子恢复成无源整个问题。

## 5. 必须接到原反证，不以“回到了真实外环”冒充完成

eta=0只是分支识别的一项条件。若采用此路线，完整闭合必须同时支付：

1. U_gamma在K外到S_R之间是同一个完整Helmholtz场，并具有原Gamma_K零值；只有局部壁片时先证明全壁传播，不能凭标签假定。
2. eta_gamma^sigma=0由真实两壁关系和完整源传输证明，不由“它应当仍是出射场”证明。
3. 由固定外域唯一性识别该分支为原物理分支。
4. 有一条已经证明合法的同分支路径/重叠，将此识别带到新的四次共同零目标，必要时直到一个足够远的有限Y(Z)。不能在另一条复路径末端直接替换为物理Green值；同一基点相等不消除未证的monodromy。
5. 在该目标使用已有原两相完整尾或其他独立约束，得到严格矛盾。

最高完成标准仍为T_QN。中间进展仅在以下情形有主要价值：已计算的一项实际周期得到新两壁约束；一个此前未付清的传输及辐射分支连接成立；或确实新排除一类原对。仅证明标准检测式、再次增大局部域或改进已有限的费用不单独提交为主突破。

若候选出射闭合过强，保存精确反检验及适用范围，可转向同一个实际周期的非零配对矛盾；不强行把目标式当公理。不得把方法失败说成四次非唯一性。若尚无新机制，应明确记录，不用多份局部工具稿伪装原证明已推进。

## 6. 十小时节奏与精简工作流

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读完整原文。最多3个同时活动模型角色，包含协调器、作者、helper、原生独立验证及Horizon；最多一个原生验证在途。沿用已授权账户与后端，不购买额度，不自动付费后备，不恢复Pharos。

一次新C145。首次本地处理本启动授权（准备、读取、上传均计入）前登记唯一T0，T_stop=T0+36000秒。C145已活动则继承时钟，已结束不复活，有后继不回滚。先核对实际冲突；不要重复待执行归档代替派发。

0—2小时：读C144三个冻结对象的接口及008/025诊断，选定一项真正有助于前向目标的传输；写出完整源链与eta的首个具体系数。标准Wronskian校准应尽快结束。
2—6小时：集中计算实际两壁约束与保留周期，不再派工强化局部锥/范数。每两小时给关键新式、与旧恒等式的区别、下一步尚未用过的实际信息。没有定理不默认停机；换方法须说明具体依据。
6—8小时：争取把新约束接到完整分支/目标识别。成熟对象可以更早核验；不得只把假设越加越强。
第8小时优先冻结最强成熟对象并针对性审查；9.5小时收尾，不开长研究/审查；10小时全部本轮模型硬停止。完成可提前结束；明确方法已被排除而无可执行替代时可按准确检查点收束，不凑时间。真实权限、额度与用户停止等更早限制优先。

## 7. 审查、Archon Horizon、上传与保护

新非作者必须收到完整新陈述、证明、所有实际使用的前件与固定字节绑定。重点检查：再生周期与分支差不混同；全部源及plane电荷；不同根符号的系数；完整球面迹与模式域；两壁恒等式到实际移动周期的非循环性；出射识别之后的合法复路径。原生correct不自动升级root终局裁决，未返不判数学错误。

本机已有Archon Horizon。完整新承重非形式证明及语义冻结后，真实权限和剩余时间允许时可调用。不得升级重装、绕过拒绝、使用sorry/admit或目标等价隐藏公理。只形式化Wronskian、投影或最后一行唯一延拓，不算主难点已形式化。

输出一份连贯PROOF，以及STATEMENT、DEPENDENCIES、ACTUAL_TRANSFER_AND_SHEETS、INCOMING_DEFECT、RESULT、STATE_DELTA和DEPENDENCY_GRAPH。实际未完成部分写首个未证箭头，作者草图不继承审查标签。

实质对象和终场增量上传私有仓库的author/*独立分支，在continuation_145新activation下存放；用固定旧链接复用不变大包。所有新正文、失败/修订及实际响应进入统一索引和SHA-256清单，逐路径远端回读；回复给固定仓库链接，不只给本机路径。保护main、C064、原分叉、canonical/control、PR91、旧冻结证据与其他工作流。不得执行源码中历史任务的启动/合并指令。

启动时建立不依赖剩余额度的保存、硬停和最小归档。旧拓扑Goal只读确认paused，旧计时任务不恢复；停止/保存/上传失败分别记录，旧任务不存在不得阻断归档。截止后仅非模型工具处理已有字节，不再开模型补总结；不自动C146，不等待额度重置后恢复。


## proof status

No complete proof is available. First open arrow: a useful same-branch Q continuation beyond the paid source envelope with every new source-field contribution paid. Current concrete instance: a full germ or another genuine crossing at the single support contact reached in009. No verified blueprint is produced.
