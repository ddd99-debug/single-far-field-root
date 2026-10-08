# Explicit endpoint estimate supplement for PROOF_A Section5

This supplies a direct bound for the Lipschitz density used in PROOF_A's logarithmic split, without relying on an implicit conversion of spherical smoothness to an eta-coordinate norm.

The normalized angular eigenfunction satisfies

    ((1-eta^2)S_n')'=(f^2 eta^2-lambda_n)S_n,

with zero regular endpoint flux. For -1<eta<=0 integrate from -1 and divide by (1-eta^2). For 0<=eta<1 integrate backwards from 1. In either case,

    |S_n'(eta)| <= (lambda_n+f^2)||S_n||_infinity.

The limiting endpoint derivatives satisfy the same bound by regularity. Ordinary elliptic H2 control on S2 and Sobolev embedding give ||S_n||_infinity<=C_f(1+n)^2; (2.2) gives a polynomial bound for lambda_n. Hence ||S_n'||_infinity<=C_f(1+n)^4. The already proved arbitrary-exponential d_n decay makes both sum d_n S_n and sum d_n S_n' uniformly convergent on [-1,1]. Therefore h(f eta) is C1 and globally Lipschitz on the closed interval. That is all Section5's pointwise split and uniform majorant require. Higher endpoint regularity is not needed for source support, which uses analyticity only on the OPEN interval.

Alternatively bounded continuity alone suffices: in the Newton potential split h(t)-h(t0) near t0=f eta, use its modulus of continuity times the exact logarithmic integral, and bound the complementary interval uniformly. The endpoint-uniform majorant in (5.2) still allows dominated angular projection. No endpoint point-source or distribution is introduced.
