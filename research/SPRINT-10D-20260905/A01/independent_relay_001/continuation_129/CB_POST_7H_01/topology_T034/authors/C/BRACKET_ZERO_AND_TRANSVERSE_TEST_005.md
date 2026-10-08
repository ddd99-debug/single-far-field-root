# C005 — bracket-zero physical meaning and a paid off-confocal response test

AUTHOR_RESEARCH, SAME J034/v1. M's M003_ACTUAL_FOCAL_CHAIN_TO_ATTACK.md was read FULL after its explicit steering. Its formulas are questions/proposals, not premises. C004 already supplies independent proofs of the endpoint analyticity, logarithmic-band quotient growth and actual normal focal-support obstruction; its lower bound uses a fixed exterior trace and a regular radial comparison, so no new DtN Garding estimate is required.

## 1. The remaining zero-bracket branch is not closed

C004 proves that whole-wall stationarity would imply

  Q Q_-=Q* Q_-*.                                        (1.1)

For the actual E=Q*-Q_-, this is equivalently the undivided identity

  Q E+Q_- E_-+E E_-=0.                                  (1.2)

On real mu, E_-=-conj(E), Q_-=conj(Q)-E. Thus (1.2) is equivalent to Im(Q E)=0 pointwise. It is NOT an automatic consequence of conservation of total radiative flux. No sign has been proved for this actual prolate function, and the old strict sphere moment is inapplicable.

There is a useful exact physical interpretation with no arbitrary source. Use the ACTUAL self far field F_j, and consider the testing source g_self=conj(F_j). This is not the pair's residual source and is NOT substituted for it. Its testing normal is a diagnostic of the SAME body and SAME original physical illumination. The actual coefficient identities give

  A_j,self=8pi^2 i E_j.                                 (1.3)

Indeed F_jn=-4pi f I_n(a_j)/H_jn, conj(I_n)=epsilon_n I_n on the real radial axis, and A_self,n=4pi conj(F_jn)/(P_j H_jn). Consequently the condition(1.1) is equivalent to vanishing of the entire real shape gradient of the SINGLE-body scattering energy ||F_j||^2/2. In particular if the residual pair were stationary, C004 would force each of its two actual prolate members to be a critical shape of its own scattering energy.

This is a sharpened necessary condition, not a contradiction: no theorem excluding such a single-body critical shape has been supplied here. It identifies the physical sign that is still needed. The zero-bracket issue is genuine: for A_self=8pi^2 i E, the algebraic bracket A_self A_self,- - A_self* A_self,-* vanishes IDENTICALLY from E*=-E_-. That diagnostic source comes from an actual self far field; it is not an arbitrary density or matrix. But it is not g=conj(F1-F2), so its automatic bracket must NOT be misreported as a disproof or confirmation of pair stationarity. This is the exact source distinction.

At R=0 the actual residual A is zero and all residual-gradient conditions are automatic. The self-source observation remains separate and gives no CB uniqueness argument.

## 2. An exact nonconfocal perturbation on the SAME actual pair

Keep the outer body fixed and translate the inner spheroid in a transverse direction: D1(tau)=D1+tau e1 in normalized coordinates, D2 unchanged. The original plane is exp(iy3), so its translation factor is exactly1. This is a genuine loss of common foci and axial symmetry for every nonzero tau; it is not an independent complex load or a changed incident plane.

The exact physical far fields in normalized convention are

  F1,tau(theta)=exp(-i tau theta1) F1(theta),
  R_tau=exp(-i tau theta1)F1-F2,
  g_tau=exp(+i tau theta1)conj(F1)-conj(F2).               (2.1)

The two actual fields are their own full translated/fixed exterior solutions. No value of U2 is read in D2. Source g is updated with the physical state; it is not held fixed.

At tau=0 both original far fields are axial, so E'(0)=0 even though the full first-order response L=-i theta1 F1 is NONZERO. In particular m!=0 controls are not physically null. The exact identity is

  E(tau)-E(0)=int_S2 [1-cos(tau theta1)] Re(F1 conj F2)dOmega
            =2pi int_-1^1 [1-J0(tau sqrt(1-mu^2))]
                       Re(F1(mu)conj(F2(mu)))dmu.         (2.2)

The imaginary sine term integrates to zero by the azimuthal symmetry at the baseline, not by discarding it pointwise. Define the ACTUAL signed correlation

  Theta=int_S2 theta1^2 Re(F1 conj F2)dOmega,
  K4=int_S2 theta1^4 |F1 F2|dOmega.

Taylor's elementary cosine remainder, applied to the EXACT field, gives for every real tau

 |E(tau)-E(0)-(Theta/2)tau^2| <= K4 tau^4/24,
 K4<=||F1||_2 ||F2||_2.                                 (2.3)

There is no unspecified forward nonlinear constant in(2.3). If the same-source Theta were shown negative, then 0<tau^2<=min(1,6(-Theta)/K4) would give E(tau)-E(0)<=Theta tau^2/4<0. K4=0 would force a zero far field and cannot occur for this actual pair. No sign of Theta is asserted in this file: it is the precise first computation for THIS physical second-order direction, not a promised descent.

## 3. Focal source version of that correlation, with a positive kernel but unpaid phase

Using the exact T025 densities of the two actual bodies,

 F_j(mu)=4pi int_-2^2 h_j(t)exp(-i mu t)dt,

Fubini gives the complete same-pair formula

 Theta=64pi^3 Re int_-2^2 int_-2^2 h1(t)conj(h2(u))
              [sin(t-u)-(t-u)cos(t-u)]/(t-u)^3 dt du.     (3.1)

The kernel at zero is1/3. Its value is strictly positive for |t-u|<=4: v->sin v-v cos v increases from0 on[0,pi], decreases on[pi,4], and at4 it is positive since cos4<-1/2 and sin4>=-1. Evenness handles negative v.

This is an actual positive KERNEL on the complete two focal supports, not positivity of the signed CROSS correlation(3.1). The actual h1,h2 are complex and jointly determined by their separate whole zero walls; they cannot be replaced by nonnegative freely chosen densities. An estimate on their relative phase, or a direct bound on(3.1), is still required. The formula isolates a concrete source-specific alternative for A/B, with an exactly paid finite response if that sign can be established. No arbitrary-load example has been presented as a physical obstruction.

## 4. All azimuths, zeros, geometry and strong normalization

Equation(2.1) includes every azimuthal mode. Its phase admits the full convergent Fourier-Bessel expansion
 exp(-i tau sqrt(1-mu^2)cos phi)=sum_(m in Z)(-i)^m J_m(tau sqrt(1-mu^2)) exp(im phi).
Alternatively the nonmodal exact tail bound is
 ||R_tau-R_0+i tau theta1 F1||_2 <=(tau^2/2)||theta1^2 F1||_2.
No finite angular truncation is used in either energy or remainder. At the baseline only the first energy pairing of the m=+/-1 direction vanishes; its far field and second-order cost remain.

The normal control is h_y=e1.nu1, explicitly in the standard spheroid sphere chart

 h_y(theta,phi)=5 sin(theta)cos(phi)/sqrt(25-16 cos(theta)^2).

It is real smooth, has zeros, and involves no division by the physical q. Let C_X be its exact C^{6,1/2} norm in the common prescribed chart convention. Then v=h_y/C_X has norm1 in the shared two-wall space, and the physical normal speed is v/k. Along the translated-body flow, tau=s/C_X, so a physical energy formula is(2.3) divided by k^2 with tau replaced by s/C_X. This records the strong normalization cost explicitly. C_X is a fixed explicit geometry norm, not an unknown forward scattering norm. Its derivatives are bounded because the displayed denominator is at least3; no numerical value is claimed.

For |tau|<=1, every point of the translated inner body has norm<7/2, while the outer ellipsoid contains the ball of radius4sqrt2>7/2. Strict nesting and a gap at least4sqrt2-7/2 are protected. The point(0,0,5) remains in D2 and outside D1(tau), preserving a fixed differentness witness. Each body is rigidly translated or unchanged, so its smoothness, connected entire boundary/exterior, SC topology and intrinsic reach are preserved exactly. A cutoff ambient translation equal to e1 near the complete swept inner body and zero before the outer wall realizes this path within the enclosing normalized radius10. This is not a normal-graph approximation used past its range; the normal component above is its exact shape velocity.

Normal zeros of q_j: none has been excluded anywhere in C002–C005. The homogeneous boundary condition and analytic elliptic regularity do imply q_j is not identically zero (otherwise Cauchy uniqueness would annihilate the actual total field), but no pointwise nonvanishing claim is made. Every factor remains in the complete wall formulas.

## 5. Mechanism boundary

The support migration closes the nonzero-bracket case, under the exact author proof in C004. The remaining actual self-scattering criticality condition(1.1) needs a new signed argument, and the complete transverse response needs the actual sign of(3.1). Neither is settled by the current prior material or conservation alone. These are distinct diagnostic tasks, not two claims of failure of CB. The primary carrying first open arrow remains the actual normal-product exclusion or an equivalent signed response estimate; the transverse formula is a bounded alternative on the same pair with all finite costs already explicit.

Correctness level: AUTHOR_RESEARCH only. No reviewer/service acceptance, formalization, current-peer verdict, numerical scattering, near-root or CB/SC terminal conclusion.
