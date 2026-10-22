# C1 continuation01 — actual compact connection: one power gained locally

AUTHOR CANDIDATE; no native submission. The direct override, LIVE_STAGE and original task were read. Same Stage08/main/Goal/account/model; no wallclock replacement. Frozen old theorem preserved byte-for-byte and not reviewed or revised here.

Final selected field-dependent compact rule, with the SAME actual own fields:

    H_j=Im(bar U_j grad U_j)/k, Y_j=H_j-d,
    X_j=(1-kappa)d+eta_s V_loc+(kappa-eta_s)H_j, a=a_loc eta_s.

It is smooth through zeros (using an arbitrary smooth material extension only to define the multiplier), agrees exactly with the prescribed collar and with translation outside a fixed ball. Entire negative wall cost is zero. The original translation cost remains in K_j=N_j-(Fwd+A_d,j)/2.

P23--P25 give ALL coefficient/source terms and a finite complete upper bound. In particular

    div H_j=0, G_j=Im(bar U_j Hess U_j),
    M=M_b+2(kappa-eta_s)G_j/k+R(Y_j,grad(kappa-eta_s)),
    W=W_b+k^2 Y_j.grad(kappa-eta_s).

The pure incident plane cancels in Y_j,G_j; the original plane/source mixed terms remain in the explicit C2.27 realization P8. This is a frozen-source identity, not a source-free quadratic optimizer.

The useful new local estimate is P32--P33. Near the actual crossing circle, V_loc=O(rho), H_j=O(rho^(2m-1)); the cutoff mismatch is V_loc-H_j, not V_loc-d. All negative parts and the scalar Laplacian therefore satisfy

    |N_j(s)-N_j^0|<=C_* s^(2m)<=Lambda_* E_s.

This improves old C1.25's O(s^(2m-1)) by one power. Constants are explicitly paid in P29--P31, and all own hidden fluids remain.

The complete fixed background cost is still

    N_j^0=Fwd+P_j^0, P_j^0>=0,
    N_j(s)=Fwd+P_j^0+R_j(s), |R_j(s)|<=Lambda_*E_s.

The target signed comparison P36 requires R_j to pay the FIXED Fgap and the explicit P_j^0. The final calculation P37--P42 below determines that this chosen R_j instead has a positive leading fee. A different global current/background or local architecture is therefore needed to establish the general source upper bound; no uniqueness is claimed.

The preliminary normalized phase flow J/[k(|U|^2+epsilon^2)] is also fully evaluated in P1--P21. It has an actual wall-layer fee (2k)^-1 int(1-eta)|Im(bar q grad_Gamma q)|, bounded below by Fgap minus an explicit local error using the accepted whole-wall phase identity (Main02). This fee motivates the nonsingular repair, and is NOT claimed for the repaired current.

Further actual evaluation (same continuation, P37--P42): the radial cutoff's ENTIRE leading local fee is now explicit, not just O(E_s). With eta=chi(rho/s),

    Lambda_chi=pi/(m ell_0) [
      m^2 int t^(2m-1)(-t chi'-a chi)_+
      +(a/2)int t^(2m+1)(chi''+chi'/t)_+ ],
    Lambda_chi>=pi(2m+a)/(2ell_0)>1/2,
    N_j(s)=Fwd+P_j^0+Lambda_chi E_s+O(s E_s).

The coefficient is the same for both original own fields; each own half-plane is fully retained. All matrix/scalar/metric errors and background removal are bounded in Section 12. This identifies the actual positive leading fee and proves that this selected implementation does not deliver the target by shrinking s. It is not a universal obstruction to other compact field-dependent connections.
