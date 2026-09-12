# Exact physical and algebraic counterattacks

phase_id=phase_002; execution_id=resume_003. These are newly derived tests, not original counterpairs. The fresh native pass in scoped_rank_one covers only its frozen statement. The nonzero-far-field construction below is AUTHOR_DERIVED / NOT_FRESH_VERIFIED.

## 1. Actual T1 resonance, with its physical kernel determined

The unchanged supplied T1 proof provides V, g0 and two zero walls. The new proof in scoped_rank_one shows V(kx)<0 throughout the intervening annulus C. Hence -V(kx) is the positive principal eigenfunction, k² is its simple first Dirichlet eigenvalue, and -Delta-k² has no negative eigenvalues there. Nevertheless the actual physical kernel on angular distributions is exactly span{g0}. In particular, it is nonzero while its L² kernel is zero.

This is an exact hostile test against discarding resonant directions. Negative eigenmodes of the annular Dirichlet operator supply no exception at all in this example. The surviving mode is its zero eigenmode. It is also a test against declaring all physical angular kernels smooth. It does not test false the assertion that the original coefficient-one single atom is excluded: the exact classification actually excludes every single atom for this specific pair.

## 2. A fresh nonzero-scattering perturbation of the supplied T1

### Statement and hypotheses

Use precisely the V and positive finite atomic probability g0 of T1. Put tau=1/100, r=k|x|, and

    W_tau(x)=V(kx)+tau cos(r)/r,
    v_tau(x)=V(kx)-i tau j0(r),
    s_tau(x)=tau exp(ir)/r,
    g_tau=g0-i tau dS/(4pi).

Then there are two nested analytic radial obstacles with boundaries in the same two T1 bands, both giving the outgoing scattered field s_tau for the same entire incidence v_tau. Their common full complex far field is the nonzero constant tau/k. Their distributional far-field-difference kernel is exactly span{g_tau}.

### Proof

The singularity of W_tau and s_tau is at the origin, which will be strictly inside both obstacles. The incidence is entire since j0 is entire as a radial Helmholtz solution, and the normalized spherical average of exp(ikx·omega) is j0(k|x|). The identity exp(ir)-i sin r=cos r gives v_tau+s_tau=W_tau exactly. Thus the required decomposition is coupled to an actual outgoing field, rather than only to an arbitrary interior eigenfunction.

In both zero bands and the interval between them, 11/4<r<7. Therefore

    |cos r/r| <=4/11,
    |(cos r/r)'| <=4/11+16/121=60/121<1/2.

The total error from j0 is less than 1/50+4/1100<1/32. At the four band endpoints |j0|>1/32 with the alternating signs proved in T1. The derivative perturbation is at most 60/12100<1/200, so the strict derivative bounds of magnitude 2/25 preserve their signs. Each ray consequently has exactly one zero in each band. The analytic implicit-function theorem gives embedded analytic radial graphs. Their bounded radial interiors are smooth, contain the origin, and have connected exteriors.

On the middle interval, j0<=-sin(1/4)/7<-1/32, so W_tau<0. The derivative signs prove the same between each zero and the middle interval. Thus W_tau<0 throughout the smooth connected annulus. Both whole boundaries satisfy the physical sound-soft condition W_tau=0. The explicit s_tau is outgoing and solves Helmholtz in both exteriors; exterior uniqueness identifies it as the actual scattered field. Its normalization is s_tau=(tau/k)exp(ik|x|)/|x|.

To classify the difference kernel, the positive eigenfunction -W_tau makes the annular eigenvalue simple by the ground-state and quotient proof in scoped_rank_one, which only uses smoothness on the closed annulus. If h gives equal far fields for these new obstacles, its inner-obstacle total field equals c W_tau on the annulus and, by unique continuation, throughout the inner exterior. Subtract c s_tau from its outgoing scattered field. The result is the entire Helmholtz solution c v_tau-v_h, so it is zero by entire-outgoing uniqueness. Injectivity of the angular Herglotz transform gives h=c g_tau. Conversely g_tau belongs to the physical kernel by the explicit solution.

### Scope and exact failure tested

This does not use any unsupplied T1b or other construction. It is a fresh calculation from the five permitted references. The atomic part of g_tau has all the distinct positive atoms of g0; adding a smooth density cannot turn it into a single atom. Thus it is not an admissible counterexample to the original plane-wave target.

It refutes the proposed repair that singular distributional kernels arise only when the common far field is zero. It also realizes physical time reversal without antipodal invariance of the full complex angular density: the total field is real and

    J conjugate(g_tau) - ik/(2pi) J conjugate(F g_tau)
      =g0+i tau dS/(4pi)-2i tau dS/(4pi)=g_tau.

The radiation term in that involution is essential.

## 3. Wrong-preimage exception test

Let A=[[2,2],[0,1]], K=diag(2,0), and c=1. The bad boundary eigenspace is W=span(e1). Its inverse image A^{-1}W is also span(e1). Yet f=e2 is orthogonal to that preimage and

    <(I-K)Af,Af>=-(2)^2+1=-3.

The correct exception A*W is span((2,2)), and f pairs nontrivially with it. This finite-dimensional counterexample targets only the unproved implication f perpendicular to A^{-1}W implies Af perpendicular to W. It is not a counterexample to the monotonicity theorem, whose finite-exception conclusion follows using the adjoint pullback.

## 4. Frequency derivative normalization check with actual sphere scattering

This auxiliary check uses an L² incident density Y00, not the original plane. For a ball of radius a, its l=0 scattering eigenvalue is S_a(k)=exp(-2ika). The total radial field is

    U_a(r,theta)=4pi exp(-ika) sin(k(r-a))/(kr) Y00(theta).

Take b-a=pi/k0, with a>0. At k0 the two sphere eigenvalues and far fields agree. For R=S_b* S_a,

    (1/i)R'(k0)=2(b-a),
    integral_(a<|x|<b)|U_a|² dx=8pi²(b-a)/k0².

Therefore k0²/(4pi²) times this volume integral is precisely the derivative above. This checks the constants in GENERAL_PHYSICAL_DERIVATIONS.md and falsifies the step that pointwise frequency equality implies equality of frequency derivatives. No varying-frequency data are assumed in the original problem.

## Reproducibility and first unsupported line

Run the existing Python interpreter on EXACT_CHECKS.py. EXACT_CHECKS.json and EXACT_CHECKS.log retain the exact rational checks. The trigonometric identities and physical proofs are written above; no sampling of the 2048-by-2048 grid or floating residual is used as proof.

The first unsupported extension would be to replace g0, g_tau, or Y00 by delta_d while retaining the same physical construction. None of these tests supplies that extension.
