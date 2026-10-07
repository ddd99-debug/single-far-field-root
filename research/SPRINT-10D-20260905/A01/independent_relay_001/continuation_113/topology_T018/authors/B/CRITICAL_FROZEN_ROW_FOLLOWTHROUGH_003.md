# Frozen physical row follow-through: explicit critical potential and the unpaid conormal difference

AUTHOR_RESEARCH. This responds to the lead's full LEAD_JOINT_FROZEN_ROW_TEST_002, read in full. All statements use SAME U002 and old S*, with H_g=Hinf-eta, Hc=Hinf-4eta and original t. The current projection is a FROZEN row operation on F+DF. Its coefficient variation is a legitimate target even when D(J_b F) has a derivative term. The latter does not refute this route and is not used as a stopping reason here.

## 1. A definite actual critical-width coefficient bound

Fix 0<epsilon_ang<=eta/4, let hcap=Hc+epsilon_ang and d=H_g-hcap>0, and write epsilon_Phi=||Phi-bw||_(H_g,12). The Laurent coefficient bound of psi=Phi-bw gives

    Dmap=2 exp(hcap) exp(-d)/(1-exp(-d))^2,
    sup|Phi'-b|<=Dmap epsilon_Phi,
    sup|M_r-b|<=Dmap epsilon_Phi.                       (K1)

The suprema cover ALL intermediate current radial levels and angular ellipses of width w(s)+epsilon_ang, w(s)=Hc+s, log Q<=s<=0. Their reciprocal meridian arguments have moduli in [exp(-hcap),exp(hcap)], inside H_g. The same statements hold for actual difference Phi-Phi* with epsilon_Phi replaced by rho_Phi, at fixed Q.

Proof of the divided-difference estimate: for a monomial w^n, its divided difference is a sum of |n| products, also for negative n after factoring the reciprocal powers. Its modulus is at most |n|exp(hcap(|n|+1)). Sum the complete Laurent bound |psi_n|<=epsilon_Phi exp(-H_g|n|). The constant mode contributes zero. This includes both poles by continuity and does not integrate a straight chord through the annular hole.

Let z=Dmap epsilon_Phi<b, m0=b-z, and Jerr=2bz+z^2. Then

    |J-b^2|<=Jerr, |M|>=m0,
    |J/M^2-1|<=2Jerr/m0^2.

For f_r(mu)=J/M^2-1, both f_r(1)=f_r(-1)=0 exactly. Therefore f_r/(1-mu^2) is holomorphic throughout the ellipse. On its boundary |1-mu^2|>=sinh^2(w(s)+epsilon_ang); the maximum principle then gives throughout that ellipse

    |V_Phi(s)|<=Jerr[1+1/(2m0^2 sinh^2(sigma_min+epsilon_ang))]=Vmax,
    sigma_min=Hc-max_(Q in I)log(1/Q)>0.                (K2)

The complete actual potential is V_Phi=e^(2s)(J-b^2)+(J/M^2-1)/(4(1-mu^2)); |e^(2s)|<=1 on the real radial segment. This proves a bound for the potential actually in the whole forward equation, including the removable polar term, rather than an arbitrary surrogate coefficient.

For a scalar f bounded by B on the ellipse of width tau+epsilon_ang, truncating its symmetric Laurent/Chebyshev series gives a degree-(l-1) error <=2B exp(-(tau+epsilon_ang)l)/(1-exp(-(tau+epsilon_ang))). Pairing with P_l gives |f_l^P|<=(2l+1) times that error. The exact complete multiplier Schur bound consequently gives

    ||M_f||_(A_tau^p->A_tau^p)<=B Cmult(p),
    Cmult(p)=2/[1-exp(-(sigma_min+epsilon_ang))]
           *sum_(l>=0)(2l+1)^2(l+1)^|p|exp(-epsilon_ang l). (K3)

Thus M_V<=Cmult(p)Vmax, at p=1/4 AND p=17/4. This is a convergent explicit scalar series, not an unknown multiplier constant or a truncated matrix. It is a genuine coefficient bound on the geometry portion of U002 satisfying z<b, independent of all source amplitudes and t.

## 2. Actual potential DIFFERENCE at the old anchor

For fixed Q=Q*, let epsilon_max=max(||Phi-bw||,||Phi*-bw||) on H_g, zmax=Dmap epsilon_max<b, m0=b-zmax, M0=b+zmax, and jmax=M0^2. With dz=Dmap||Phi-Phi*||_(H_g,12), exact product/reciprocal differences give

    |Delta J|<=2M0 dz,
    |Delta(J/M^2)|<=2M0 dz/m0^2+2jmax M0 dz/m0^4.

Their difference vanishes at both poles. The same boundary maximum argument therefore yields

    Delta Vmax=2M0 dz
      +(2M0 dz/m0^2+2jmax M0 dz/m0^4)
                            /[4sinh^2(sigma_min+epsilon_ang)],
    ||M_(V_Phi-V_Phi*)||<=Cmult(p) Delta Vmax.          (K4)

This is an actual explicit bound for ONE definite operator-difference term required by the old-anchor perturbation. It is not the whole joint certificate. The fixed-Q slice belongs to the same candidate, with the same anchor and sources; it is an ingredient, not an asserted new domain restriction or new object.

If Q changes, the radial resampling, limits and moving weights must also be compared. The literal coefficient change of Phi(rz) is bounded by rho_Phi+sup|w Phi*'(w)| |log(Q/Q*)|, and the complete multiplier weight change is (C12) of coefficient001. This lane does not substitute (K4), which was proved at fixed Q, for the full modulus derivative. No n factor from Q^-N is dropped.

## 3. A concrete all-degree radial majorant and what it still needs

For real current Q with 0<bQ<=3/4, the all-degree small-radius bound in forward002 gives

    |H_l(bQ)|>=(14/23)(2l-1)!!(bQ)^(-l-1).

For every real R<=7, reversing the EXACT finite Hankel polynomial gives

    |H_l(R)|<=exp(7)(2l-1)!!R^(-l-1),
    |j_l(R)|<=exp(49/6)R^l/(2l+1)!!.

These inequalities include l=0. Hence the complete spherical inner-to-outer lift and inner-zero/outer-outgoing Green kernels satisfy

    |D_l(s)|<=CD exp(-(l+1/2)(s-log Q)), CD=(23/14)exp(7),
    |G_l(s,s')|<=CG/(l+1) exp(-(l+1/2)|s-s'|),
    CG=exp(91/6)+(23/14)exp(451/32).                  (K5)

Proof: in phi_l(R)=j_l(R)y_l(bQ)-y_l(R)j_l(bQ), the first term uses |y_l(bQ)/H_l(bQ)|<=1 and the bounds at R_min,R_max. It contributes exp(49/6+7)/(2l+1) times the direct exponential. The second uses |j_l(bQ)/H_l(bQ)|<=(23/14)exp(3/32)(bQ)^(2l+1)/[(2l+1)!!(2l-1)!!], contributing the reflected exponential with constant (23/14)exp(14+3/32). It is no larger than the displayed direct exponential. Multiplication by b exp((s+s')/2)=sqrt(R_min R_max) gives exactly the half-order factor. No finite tail is sampled or omitted.

This particular scalar bound is conditional on bQ<=3/4; it is not silently assumed for the unspecified whole I, nor used to redefine its old coverage. It applies to the actual Q* if that inequality is supplied by the old radius margins. The old theorem supplies more general compact-radius Green bounds without this convenient explicit condition. These very conservative constants are NOT asserted to improve that theorem's sufficient radius.

Let B_Phi=1/2+M_s/(2M)+M_1^-1/2 Lambda_X1 M_1^-1/2 be the ACTUAL outgoing conormal boundary operator, and B0 its spherical value. The exact forward equation is

    y=Dg-G(V_Phi y)+Z[(B_Phi-B0)y(0)], Z_l(s)=-G_l(s,0).

The increasing weight cancels each forward exponential in (K5), including all modes. If

    theta_f=CG[|log Q| Cmult(p)Vmax
                         +||B_Phi-B0||_(A_Hc^p->A_Hc^(p-1))]<1, (K6)

the same whole integral equation gives ||y||_Y<=CD||g||/(1-theta_f). For the old-anchor difference at fixed Q its perturbation term is bounded explicitly by

    CG[|log Q| Cmult(p)Delta Vmax
                       +||B_Phi-B_Phi*||_(A_Hc^p->A_Hc^(p-1))]. (K7)

The old complete forward inverse can precondition (K7); no new REAL inverse is presupposed. The first term in (K7) has been bounded by (K1)–(K4). The second is the first precise unpaid critical-forward term in this attempted instantiation. Normal estimates also require its p=17/4 version and the actual once-differentiated radial kernels. An ordinary L2 combined-field inverse or the smaller separated collar does not pay this critical angular conormal difference. The exact null-distance identity(F8) proves why the naive pointwise-kernel upgrade fails.

C105's rotated variational/resolvent argument DOES already bound this conormal difference by C times the strong geometry change inside its whole old complex neighborhood. Its constant depends on the actual truncated exterior variational inverse, cutoff/trace extension, rotation weights and four differentiated coefficients. This lane has not replaced those by favorable U-wide numerical/symbolic majorants beyond the original sufficient bounds. Merely naming their suprema would not establish theta_f or the anchored joint defect. The known old estimate is legitimately available; no claim that the old derivative is missing or false is made.

## 4. Applying the frozen row to the actual source columns

For current actual source/control coordinates, coefficient001 (C4)–(C10) gives the exact frozen-row normal and source products. In the lead's J1, the diagnostic phase term -i F dchi must be kept BEFORE cancellation. Since I_chi=iI-itp, the net phase source column is exactly -it e^(-i chi)M p, even off zero. The net u column is (1-t)M h+sum c_j M r_j. After division by zeta in the optional trace diagnostic, these become the lead's J3 and still contain M m/t in the u estimate. These are physical frozen-row columns; this argument does not differentiate the row operation itself.

The finite parameter source Hessian is therefore explicitly bounded once both the (K6)-type forward estimate and the actual eta_A/t,eta_B/t multiplier bounds are paid. The mixed geometry/u term remains

    -[(1-t)(-E(a_m H_A)+b_m H_B)
                 +t e^(-i chi)(-E(a_p H_A)+b_p H_B)]/zeta^2, (K8)

in normal coordinates. Actual conformal evaluation adds its tangential trace transport. The m response in(K8) has no automatic t factor. Bounding it requires the SAME actual critical K and normal coefficients just isolated; a small VALUE M m is not a bound for its shape derivative. Thus source/geometry E/t costs have not been erased by phase normalization.

Every finite head of the frozen-row joint operator keeps its full high-input columns and all Pi_N E Q_N feedback. The lower c/t equation remains dc=-c at fixed t. Nothing here replaces the joint operator by D_lambda(c_sec/t). The lead's simultaneous preconditioning may use the coefficients above, but no ||J*^-1(J(S)-J*)||<1 inequality is asserted until these unpaid actual terms and the complete finite feedback have been bounded.

## 5. Scope and first open arrow

New actual estimate: the explicit actual polar potential multiplier and fixed-Q difference (K1)–(K4), plus all-degree ordinary/radial forward constants in forward002 and(K5), for the SAME U002 geometry/source conventions. These are coefficient/forward ingredients, not generic joint inverse algebra. New exact state: none. Beyond old whole sufficient coverage: not established; the comparison is coefficient001(C2)–(C3). Auxiliary incident: still present.

The first precise unpaid arrow is the actual critical conormal difference in(K7), at p=1/4 and17/4 with all geometry/modulus/complex-path terms, to a paid full critical-forward/normal variation suitable for the frozen-row joint defect on U002. C105 pays an old-neighborhood version; no useful larger-region version or signed joint feedback has been supplied here. This is missing evidence, not noninvertibility or physical exclusion.

Reproduction: complete Laurent sums, removable-pole maximum principle, exact radial series/Hankel polynomial and the given full integral equation. No numeric code, public search, service request, model call, or extra author was used. No independent acceptance is claimed.
