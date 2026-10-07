# Author hostile test of the complete lens draft002

Attack-prior; C109; AUTHOR_RESEARCH, not independent nonauthor review or acceptance. Exact tested source: results/c018_topology/T014/lead/CRITICAL_COLLAR_DRAFT002.md, SHA256 ef5af4098813df358728ade3b1289fb6dc4437191f7cd6ee97acce94b733c692. Entire draft read. Later edits do not inherit this source binding.

## Reconstructed checks

1. **Physical energy (2).** The real volume is r^3 J M ds dOmega and the inverse meridian metric is (r^2 J)^(-1). Since h^2=rM for h=r^(1/2)sqrt(M), each meridian gradient term becomes exactly |y_s-alpha y|^2 or |y_theta-beta y|^2; the mass term becomes r^2 J|y|^2. Axial data and uniqueness imply the field is axial, so there is no missing azimuthal derivative. This confirms the displayed identity, including its area/normal origin. Applying |a+b|^2<=2|a|^2+2|b|^2 gives the stated G. Positivity/lower metric bounds, rather than complex absolute-value identities, are what justify this REAL energy step.

2. **Slice norm and input cost.** For lambda=l+1, choose t0 with |v(t0)|^2<=T^(-1) integral|v|^2. Integrating (|v|^2)' and using 2lambda|v||v'|<=lambda^2|v|^2+|v'|^2 proves the stated trace inequality. Summing with (l+1)^2<=2(1+l(l+1)) gives C_tr. Continuity into H^(1/2) can be justified without an extra regularity assumption: truncate the harmonic sum; the same estimate makes its tail uniformly small by the cylinder energy tail, while each finite sum is continuous. Positive sigma pays the exact H^(1/2) input lift with C_sigma. No claim at sigma=0 follows from this step.

3. **Capped multiplier (4)-(5).** Laurent/Chebyshev approximation on the theta+eta ellipse gives the displayed residual bound; projecting the residual onto P_j supplies (2j+1), including a harmless enlarged j=0 bound. Multiplication by P_j is a matrix of bandwidth j, at most 2j+1 entries per row and column, each at most one. The exponent increment of min(l,K) is at most |l-n|, and the polynomial weight ratio is at most (j+1)^p. Schur summation yields exactly the stated summable M_* uniformly in K. Thus no infinite analytic norm of y was assumed. The same coefficient estimate controls unweighted multiplication. This reconstructs the whole proof, not only a high-frequency symbol.

4. **Reference Green and every output mode.** The negative DD reference kernel has derivative jump +1. The operator inverted is d_s^2-(l+1/2)^2, whose constant mode is also nonsingular. Exponential rewriting gives 1/[2A_l(1-exp(-2A_lT))]<=c_T/(l+1). The high OUTPUT estimate correctly uses this factor AFTER multiplication. The complementary finite OUTPUT block is bounded by exp(theta_max L) times the actual unweighted physical field. All incoming degrees still contribute to that low block through W; none are suppressed. Choosing L+2>=2c_T T M_* permits absorption without small W. The potentially very large exponential constant is finite and explicit in geometric data, not a uniform smallness claim.

5. **Limit.** For each fixed s the squared harmonic sums increase in K, and the bound is uniform in both K and s. Monotone convergence then bounds every limiting sum by the same constant, and taking the supremum is valid. Uniform convergence of the weighted fields is unnecessary. If the Bochner integral in the one-order step is questioned, coefficientwise measurability, separability of the weighted sequence space, and the uniform norm bound provide strong measurability and integrability. This is not analytic continuation from an already-assumed exact-width norm.

6. **One-order normalized transfer.** At s=0 the inner lift has the exact diagonal stated in the draft and an exponentially decaying scalar remainder. The entire actual far trace is retained and is paid by b-H>0. In the integral, theta(0)-theta(t)<=|t| leaves the factor exp(-|t|/2), while multiplying by (l+1) cancels the reference Green denominator. The resulting R has exactly the advertised same-width one-order bound. Physical injectivity plus compact Fredholm gives a fixed-geometry pure transfer inverse, and R K^(-1) has the asserted safe mapping order. The explicit sphere calculation in SHARP_ORDER_AND_PRIOR_004.md proves the one-order result is sharp in general; no two-order or trace-class upgrade is valid.

These tests did not expose a false inequality in (2)-(10) under the draft's full declared geometry and ordinary physical bound. This is a limited author finding, not an acceptance or a proof that the geometry hypotheses hold at any specified C105 state.

## Precise domain classification at C105

The required NEW real foliation reaches log-radius b>H+2delta, while the original task's real-fluid requirement only reaches delta. The complex annulus additionally reaches exp(b+eta) and exp(-H-eta). A sufficient fit in an already retained symmetric annulus A_(H_ret) is

    H+2delta < b < H_ret-eta,
    H+eta < H_ret,

together with regular, outward, embedded real levels for EVERY s in [log Q,b] and the ordinary forward estimate on a truncated exterior containing this entire shell. A short collar and complex analyticity alone do not supply this real foliation. Global injectivity is also not a substitute for orientation, as Phi=-1/w demonstrates. The actual spheroid example verifies all these conditions independently.

C105 PROOF Part I defines E_H on A_H with twelve bounded derivatives and a limiting width H_infty>max_Q log(1/Q)+sigma_*. Its Parts IV/V and final theorem retain the selected small analytic chart and positive real collars. Those exact statements offer a possible route to verifying longer real levels on a smaller permitted compact annulus, using the actual near-linear map bound. They neither specify the above b at the requested sigma,delta nor by themselves constitute the quantitative whole-foliation/forward certificate at S0. Shrinking sigma or delta would be a changed parameter choice and must be explicit; it cannot be silently used to claim the originally fixed C1.

Accordingly the lens result is a forward theorem on an EXTRA-DOMAIN CLASS until the actual S0 data are checked. It is not proved to be inapplicable to S0, and it is not proved to contain S0 by merely citing its old SECTION membership. In particular no C105 zero-control range grows merely because a non-small forward theorem is available. The C105 source remains (1-t)q_z+t p with c_sec=0, and the state S0 stays on the old section.

## First open arrow for application

Verify a concrete S0 certificate for the longer complex annulus and EVERY farther real level (including the full physical norm bound), at the stated C1 parameters. Until that arrow is closed, do not apply draft002 to that state. Even after it closes, the ordered reflected high operator, all finite core/low-row compatibility, and the actual source-relative nonlinear cost still require their separate proofs; physical injectivity of one outgoing transfer does not supply them.

## Reproduction

Read the byte-bound draft and the displayed rational/exponential identities above. No numerical or model tests were used. This note reports author reconstruction only and requests no reviewer/verifier service.
