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
