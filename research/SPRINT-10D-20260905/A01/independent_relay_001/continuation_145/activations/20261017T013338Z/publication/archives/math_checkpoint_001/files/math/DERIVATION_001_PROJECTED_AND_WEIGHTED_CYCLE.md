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
