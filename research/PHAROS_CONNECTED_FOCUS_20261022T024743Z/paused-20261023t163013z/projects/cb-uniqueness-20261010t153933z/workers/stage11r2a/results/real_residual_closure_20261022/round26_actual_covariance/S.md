# R26 — the actual composed Poisson covariance

execution_backend: PHAROS. Worker stage11r2a.
Status: AUTHOR_RESEARCH / INCOMPLETE_ACTUAL_REAL_COUPLING.
This packet is one unverified proof attempt. No fact_submit is authorized.
The requested nonzero physical pairing is NOT established, and no actual
PDE noncontrollability obstruction is established.

## Fixed problem and source

Retain precisely fact_id affc6ad13adab66d and its original parameters:
k>0, d in S², coefficient-one p(x)=exp(ik d·x), e3=d, the solid torus
B of major radius R0=32/k and minor radius a=8/k, its accepted inward
housing C of minor radius b=a-delta, and the already chosen delta>0.
The original U_B continues as W to the whole exterior G_C by
fact_id be009316fe50f7a8. Write Sigma=partial B, Gamma=partial C,
q=partial_N U_B, g=W|Gamma, with the material-to-fluid normals.

For E=B,C let a_B=a, a_C=b,
Y_E(theta,phi)=((R0+a_E cos theta)cos phi,
               (R0+a_E cos theta)sin phi,a_E sin theta),
J_E(theta)=a_E(R0+a_E cos theta).
Let P^E_y be the COMPLETE outgoing physical-area point Poisson column.
Its boundary trace is the surface delta at y.

The source point theta0=theta_star+pi, ybar=Y_C(theta0,pi), coefficient
c=c_del=J_C(theta0)g(theta0)≠0, and real r_D are exactly those in affc.
The leading residual is L=c P^C_ybar+r_D P_Cg, not a reselected source.

The observation is exactly
X=H²(A;C) plus H²(S²;C), A={50/k<|x|<52/k},
with the second component the full complex FF4 coefficient
v(r omega)=exp(ikr)F_v(omega)/(4pi r)+O(r^-2).
On A every Cartesian multiindex of order at most two is counted once.
On S² use the function and its first two covariant derivatives.
The complex inner product is conjugate-linear in its first entry.
A_plus={46/k<|x|<54/k} is unchanged.

For real f on Sigma define Kf=Obs E_B^+(q f). The actual outer
derivative of U_B-U_D, with D and all its knobs frozen, is -Kf.
No complex density is a physical control.

The exact half-turn T(x1,x2,x3)=(-x1,-x2,x3) is an X isometry.
Consequently
L_-=(L-TL)/2=(c/2)(P^C_ybar-P^C_Y_C(theta0,0)).
For the full adjoint density
b_v(y)=Re(q(y)<v,Obs P^B_y>_X),
the original tests are J0=integral_Sigma chi b_L² dS and
Jminus=integral_Sigma chi b_Lminus² dS. The cutoff chi is the real
fixed-patch test of R25. Neither test is certified positive here.

## New PDE-specific work inside this attempt

For m>=1 and E=B,C define the real angular-source column
V^E_m(theta)=integral_0^(2pi) P^E_Y_E(theta,psi) cos(m psi) dpsi.
Its trace is delta(eta-theta)cos(m phi)/J_E(theta); it is the full
outgoing solution, with ALL meridional and spherical degrees retained.
The corresponding incoming column is the complex conjugate on real
space. Set U_m=V^C_m(theta0).

The internal proof obtains, for every fixed number j of meridional
source derivatives, constants C_j,A_j depending on the original fixed
bodies, k and the fixed observer, such that
||Im V^E_m||_{C^j_source H²(A_plus)}
 <= C_j exp[-2m log(m+2)+A_j(m+1)],                       (1)
||F_(V^E_m)||_{C^j_source H²(S²)}
 <= C_j exp[-m log(m+2)+A_j(m+1)].                        (2)
The observation norms of V^E_m and these source derivatives also have
fixed upper bounds. Equation (1) concerns the physical field on the
real annulus. It does NOT assign an outgoing FF4 to Im V^E_m.

The proof uses the exact outgoing/incoming sphere operators, their
full fixed-domain inverses for BOTH B and C, and a resolvent identity.
It is not an inference from the free Green kernel. The FF4 part in
the covariance is bounded by the PRODUCT of (2).

For odd m>=5 define the actual full-X covariance
Gamma_m(theta)=sum_{n in {m-4,m,m+4}} <U_n,V^B_m(theta)>_X
              =S_m(theta)+i T_m(theta),                 (3)
where S_m,T_m are real. Then, with fixed constants for each j,
||T_m||_{C^j} <= C_j exp[-2m log(m+2)+A_j(m+1)].           (4)
The neighbors in (3) are exact terms of the original norm. They are
not truncation errors and have not been discarded.

Put a_c(theta)=Re(conj(c)q(theta)),
b_c(theta)=Im(conj(c)q(theta)).
The actual plane and zero-Cauchy-data uniqueness imply that a_c cannot
vanish on any nonempty meridional interval. Thus there is a compact
interval I inside any chosen nonempty band core, and a_*>0, with
|a_c|>=a_* on I. This selects a test support only; c, q, theta_star,
delta and the illumination stay fixed.

The exact m-th cosine coefficient of b_Lminus is
 -(1/pi²) beta_m(theta), where
 beta_m=a_c S_m-b_c T_m.                                 (5)
This is where the phase of c_del relative to the ACTUAL q_B enters.

## The first lower estimate that was tried and not proved

One sufficient actual test, for any one odd m>=5, is
a_* ||S_m||_{L²(I)}
 > ||b_c||_{L∞(I)} ||T_m||_{L²(I)}.                      (6)
For example, a fixed lower bound C0 exp(-C1 m) for ||S_m|| on an
unbounded odd sequence would combine with (4) to pay (6).
No such lower estimate for the signed SUM (3) was obtained.

If a nonzero beta_m were certified, choose a real nonnegative smooth
meridional cutoff zeta supported where that coefficient is nonzero.
The physical profile
f_m(Y_B(theta,phi))=-zeta(theta) beta_m(theta) cos(m phi)
would obey the exact identity
(L,K f_m)_R=(1/pi) integral J_B zeta beta_m² dtheta>0,     (7)
and for every fixed j,
||f_m||_Cj <= C_j(1+m)^j ||zeta beta_m||_Cj.               (8)
It would be one real smooth physical B-wall profile with finite Cj
bounds, independent of n and h after m is fixed. Equations (7)-(8)
are not a constructed nonzero instance: their decisive premise remains
unproved. No step of the R25 nonlinear ledger has been activated.

## Lower-bound attempts and exact limit

P§7 tests two direct PDE mechanisms. The nested-boundary identity
for a single diagonal mode gives a positive SELF energy, but the
actual cosine coefficient includes the two neighboring cross terms.
A Dirichlet truncation at high azimuth has a positive scalar Green
kernel; its real boundary condition and derivative-weighted observer
are not the actual composed covariance. Neither argument controls
cancellation in (3) relative to (4).

The source-specific Cauchy attempt uses the original singularity of
P^C_ybar and the incoming problem. It proves the nontrivial phase
statement above and the radiation estimate, but does not turn the
single real adjoint equation into zero Cauchy data. The covariance
has already smoothed the source singularity across both separated
boundaries and the complete observer. No contradiction follows
without a lower transfer estimate.

If Jminus vanished globally, (5) would force factorially small S_m
on I for every odd m>=5. This is a precise necessary cancellation
condition from the actual PDE, NOT a proof that it occurs or is
impossible. Failure of this minus test says nothing decisive about
the even part of J0 or other physical real profiles.

No norm, source, delta, finite design, positive h, root, or body was
changed. No geometric escape, H eligibility, actual net descent,
verified intermediate fact or exact CB pair is claimed.

