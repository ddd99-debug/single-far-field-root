# A complete actual Cauchy-disk cycle and its outer compensation

AUTHOR_RESEARCH; no new independent acceptance. This uses019's fixed regular-height closed cone, whose reverse-ray input is the scoped author candidate in review_001. It computes an actual source representation, including the rim tube and both Green traces. It does not yet prove a new forward Q region or a finite endpoint budget.

## 1. Paid source system

Fix ONE j from019, write a=a_j, b=r_j, R=R_*, Y=(R,a+i b), and fix 0<T0<b. Keep the same original actual fields U_sigma, p_sigma and s_sigma=U_sigma-p_sigma. By019 they are holomorphic, with both source derivatives bounded, on a full neighborhood of the compact closed cone

    T0<=T<=b, |X-R|<=b-T, v=(X,a+iT).                (C1)

In particular the closed bottom disk is paid, including every original incident rim point. This uses actual q_D and the full005 germ, not arbitrary Cauchy functions. The separate full-sharp label is retained. Denote the actual bottom traces of a chosen f by

    F(X)=f(X,a+iT0), G(X)=partial_T f(X,a+iT)|T=T0.

Thus partial_(v3)f=-iG on that source plane. All formulas below apply separately to f=U_sigma,p_sigma,s_sigma.

Use alpha_sigma[f]=(f grad_v Phi_sigma-Phi_sigma grad_v f) contracted with dv1 wedge dv2 wedge dv3. The source-plane orientation is +e3. No moved Dirichlet trace is assigned zero.

## 2. An explicit closed lifted disk, with its missing rim supplied

First take a real-Wick target y=(X,a+i t) near Y and put tau=t-T0>0. On the source plane v=(V,a+iT0), q=|V-X|^2-tau^2. Choose epsilon>0 small compared with tau, and set rho_epsilon=sqrt(tau^2-epsilon^2).

Take two copies of the disk |V-X|<=rho_epsilon. On the first use root r=+i sqrt(tau^2-|V-X|^2) and positive planar orientation; on the second use its negative root and NEGATIVE planar orientation. They have uncancelled circle boundaries. Join those boundaries by the explicit annulus

    r=epsilon exp(i phi), pi/2<=phi<=3pi/2,
    V=X+sqrt(tau^2+r^2) e(theta), 0<=theta<=2pi,     (C2)
    v3=a+iT0,

where e(theta)=(cos theta,sin theta), and the square root is the one near positive tau. Its orientation is dr wedge dtheta: at the first end it cancels the positive disk boundary, and at the second it cancels the negative disk boundary. The resulting lifted two-cycle V_epsilon(y) is CLOSED and avoids q=0. Its annulus lies in the paid full collar of the bottom rim for sufficiently small epsilon. The root r in(C2) is a kernel-cover coordinate; the source field remains the same glued f on every face.

Both disks and the annulus are essential. The two disks alone would not be a cycle and their double-layer integral would diverge at the rim. The angular ends theta=0,2pi match with the same source germ, root and orientation; no unmatched angular side is suppressed.

## 3. Full two-term calculation and the actual tube coefficient

On the disks let s=sqrt(tau^2-|V-X|^2)>0 and

    K(tau,rho)=cosh(kappa s)/(2pi s).

The two kernel roots give Phi_sigma(+is)-Phi_sigma(-is)=-i K, independently of sigma. Differentiating the COMPLETE source kernel gives partial_(v3)(Phi_sigma(+is)-Phi_sigma(-is))=partial_tau K. Since partial_(v3)f=-iG, the sum of the two oriented disk forms is exactly

    [F partial_tau K+K G] dV.                       (C3)

This is the full C contribution. It includes the double layer and the derivative trace; it is not only the J jump.

On the annulus use polar source coordinates rho=sqrt(tau^2+r^2). Then dV=r dr wedge dtheta and partial_(v3)q=-2i tau. Direct substitution in alpha gives

    alpha_sigma[f]=[-i tau F exp(sigma i kappa r)
                         (sigma i kappa r-1)/(4pi r^2)
                    +i G exp(sigma i kappa r)/(4pi)] dr wedge dtheta. (C4)

Here F and G are evaluated at the actual complex annulus source, not its real projection. Because exp(z)(z-1)=-1+O(z^2) and F(X+sqrt(tau^2+r^2)e)=F(X+tau e)+O(r^2), the only singular annular term is

    i tau F(X+tau e)/(4pi r^2) dr wedge dtheta.

Its integral from r=+i epsilon to r=-i epsilon is

    tau/(2pi epsilon) integral_0^(2pi) F(X+tau e(theta)) dtheta.   (C5)

The remainder is O(epsilon), with a constant from the PAID source collar and its derivatives. In particular there is no logarithmic r^-1 dr residue. The G term tends to zero on this annulus, but its integral over the two disks remains in(C3).

The pointwise double layer in(C3) has the opposite leading divergence. More exactly, differentiating the truncated integral with epsilon held fixed produces its moving-circle term

    tau cosh(kappa epsilon)/(2pi epsilon)
          integral_0^(2pi) F(X+rho_epsilon e(theta)) dtheta,

which differs from(C5) by O(epsilon). Thus the COMPLETE limiting cycle integral is

    I_V[f](y)=partial_tau integral_(|V-X|<tau) K(tau,|V-X|)F(V)dV
                    +integral_(|V-X|<tau) K(tau,|V-X|)G(V)dV.     (C6)

The derivative is of the entire disk integral, including its rim. Equivalently rescale V=X+tau w, |w|<1, before differentiating; all weights are integrable and both F and grad F appear. The bare interior derivative integral alone is not(C6).

For sufficiently small positive epsilons, the cycles are homologous through the paid collar with q nonzero. The complete alpha is closed there, so their integrals agree exactly, not only asymptotically. Consequently(C6) equals I_(V_epsilon)[f] for any one such fixed epsilon. All full kernel phases and all C-anti-invariant terms have been retained.

## 4. Actual three-variable identity and source-face accounting

The kernel in(C6) has Fourier transform sinh(tau sqrt(kappa^2-|xi|^2))/sqrt(kappa^2-|xi|^2). Equivalently direct differentiation and the polar initial limit give the Wick equation partial_tau^2-Delta_X-kappa^2, initial value0 and initial derivative delta. Thus(C6) is the complete Cauchy solution with data F,G. On the strict cone below Y it equals the original actual f: the original field solves that equation on the whole past domain, and a localized positive modified wave energy gives zero for their zero-data difference. One can also differentiate their analytic Cauchy series at the bottom and use analytic identity on each compact strict subcone. The actual field and all its data are analytic there, so this latter argument requires no global distributional Cauchy uniqueness theorem.

Fix V_epsilon at Y, not at a running target. Its compact source/cover cycle has nonzero q; hence its complete Green integral is holomorphic in a full three-complex-variable target neighborhood. For nearby targets the explicit cycle(C2) moves inside the same paid collar. At a fixed nearby target, the small deformation from the old to the new cycle has a nonzero kernel gap, so complete Stokes identifies the two integrals. The real-Wick equality(C6) on an open strict-past set therefore identifies the FULL holomorphic target germ. In particular

    I_V[U_sigma]=U_sigma, I_V[p_sigma]=p_sigma,
    I_V[s_sigma]=s_sigma                                  (C7)

on a genuine full neighborhood of Y. The sign can be checked directly on p: its bottom velocity is G=-kappa delta_3 F for sigma=+; the cosh and sinh factors give the SAME p at the target. The reciprocal phase gives the full-sharp identity. Original coefficient-one normalization is untouched.

There is a concrete closed source homotopy within(C1): move the source slice T0 to T1<b, carrying both disks and their connecting annulus. Choose the annular size sufficiently small on the compact truncated range so all faces stay in the already supplied full collar. Its boundary consists of V_(T1)-V_(T0); the disk-rim boundary faces are exactly cancelled by the annular faces. No additional lateral face is omitted. Complete Stokes gives equality of the two cycle integrals. Close to the apex this cycle is inside the005 local germ. Comparing its computed value(C7) with a paid small cap Q there, whose integral is -f, retains the possible closed-cycle period explicitly:

    I_(V+boundary Q)[f]=f-f=0.                       (C8)

Equation(C8) is a COMPUTED period for these actual fields; it is not a classification of arbitrary periods or a claim of an unconstructed global homology.

If one uses local Green primitives to evaluate the annulus instead, their overlap differences and closed-edge periods must reproduce(C4)-(C6). In particular their total is not zero merely because every local form has a primitive. Source-germ differences on overlaps vanish here ONLY because019 proved the open matching; a root flip still contributes alpha_C[f] as in001. No unspecified additional closed cycle has been appended.

## 5. The original exterior charge and all original source pieces

Choose a fixed physical outer sphere S_L large enough to contain D,K, the present source system and its target neighborhood with the strict bounds used in007. On it retain the ACTUAL original physical traces. The complete exterior identities give

    I_(S_L)[s_sigma]=0, I_(S_L)[p_sigma]=-p_sigma,
    I_(S_L)[U_sigma]=-p_sigma.                         (C9)

On a nonincident incoming open target set, the ORIGINAL Gamma_D two-term source formula has

    I_(GammaD)[s_sigma]=s_sigma,
    I_(GammaD)[p_sigma]=0,
    I_(GammaD)[U_sigma]=s_sigma.                       (C10)

All original wall traces in(C10) remain (-p_sigma,q_D^sigma-partial_nu p_sigma) for s, and (0,q_D^sigma) for U. Combining(C7)-(C10) gives the complete transition identity

    I_(GammaD)[s_sigma]=I_(S_L)[s_sigma]+I_V[s_sigma],
    I_(GammaD)[U_sigma]=I_(S_L)[U_sigma]+I_V[U_sigma],  (C11)
    0=(-p_sigma)+p_sigma   for the plane terms.

The identity is initially between actual incoming germs and then continues to the full apex neighborhood by the matches already proved. The left side at incidence denotes that continued actual representation, not a new principal-root evaluation. In the integer convention I[p]=-n p, n(S_L)=1 and n(V)=-1; the complete new source system S_L+V has the original exterior charge0. Dropping S_L because its scattered integral is locally zero loses the nonzero -p total/plane term.

Equations(C2)-(C5) account for the two initial disk pieces and their compensating rim tube. The source-slice homotopy accounts for its two end caps and matching sides. Equation(C8) retains and computes the local closing period. Equations(C9)-(C11) retain the physical outer cap and all original wall pieces. This supplies a complete actual local representation. It does not assert that an arbitrary later source deformation has these same periods or labels.

## 6. The first actual extension inequality and its present limit

The closed bottom disk now has a paid source collar of some fixed width d>0 and finite value/gradient bounds M, obtained in019 for this fixed j. Thus the Cauchy construction is valid for nearby real-Wick targets satisfying, with strict margin,

    |X-R|+(t-T0)<(b-T0)+d,
    or |X-R|+t<b+d.                                  (C12)

The same paid collar bounds the small complex perturbations needed for the full target germs. This is an actual finite domain calculation, not a claim of a target-local sphere that travels to infinity.

However d is not known to exceed the old005 output radius or the displacement needed to a chosen later Q target. Along the original escape, the sufficient inequality at the source height of this construction also requires the real-height perturbation to remain in the collar. Neither r_j->b nor Y_j->Y_* controls d_j from below. Hence one cannot choose j large and infer that the old Y_* or a fixed new forward target lies in this particular fixed-cycle representation neighborhood. The already paid U_* provides function continuation inside B_*, but does not automatically preserve this fixed source representation there.

First unproved forward arrow: pay a source-domain enlargement or an actual source-cycle surgery after the moving initial footprint in(C12) leaves this supplied collar. Its first uncovered face is the new portion of the bottom Cauchy footprint, including its normal trace and the corresponding rim tube. Neither compactness nor the old real first-disk sign pays that face. This is more concrete than an unnamed common correction, but still not a complete forward successor.

The continuing calculation must use the new closed-cone source domain to resolve that face or derive an actual incompatibility. No T_QN claim, endpoint product estimate or new review packet is made here. Dependencies are019, the complete actual source/plane conventions in002/C048 and001/007, and the displayed elementary kernel calculation. No arbitrary density, independent loading, source-free entire consumer or external characteristic theorem is used.
