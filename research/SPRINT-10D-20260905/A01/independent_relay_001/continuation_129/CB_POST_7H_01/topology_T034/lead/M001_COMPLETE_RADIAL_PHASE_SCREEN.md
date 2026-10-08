# M001 — direct screen on the SAME actual prolate pair

AUTHOR_RESEARCH. All calculations below are in normalized y, k=1, focal half-distance f=2, original plane exp(iy3). Physical far fields are F_x=F_y/k; physical normals and wall speeds must be restored separately. This is an actual-response calculation, not a matched-state claim or a new confocal exclusion.

## Complete old source structure used

M read FULL T025/review_packet005 STATEMENT_A, PROOF_A, ENDPOINT_DETAIL_A and DEPENDENCIES_AND_DELTA_A (tool56e66c). No verdict is imported. Its sections2–3 reconstruct the regular real L2(-1,1) angular basis S_n for A_f=-d_mu((1-mu^2)d_mu)+f^2 mu^2, regular at both poles, with S_n(1)>0 and S_n(-1)=(-1)^n S_n(1). The outgoing radial H_n has H_n(xi)=exp(if xi)/xi+O(xi^-2) and conserved flux (xi^2-1)Im(conj(H_n)H_n')=f. It never vanishes for real xi>1. The incident projection I_n(xi)=int exp(if xi mu)S_n(mu)dmu solves the SAME radial equation.

From the actual incoming/outgoing coefficients at infinity, exact radial uniqueness yields

    I_n=A_n H_n+B_n conjugate(H_n),
    A_n=S_n(1)/(i f),   B_n=-S_n(-1)/(i f).

Thus the actual scattered coefficient on xi=x_j is

    z_jn=-I_n(x_j)/H_n(x_j)=-A_n-B_n r_jn,
    r_jn=conjugate(H_n(x_j))/H_n(x_j)=exp(-2i theta_jn).

Use a continuous real phase on [x1,x2], not a principal-argument jump. It has

    theta_n'(xi)=f/[(xi^2-1)|H_n(xi)|^2]>0,
    Delta_n=theta_n(x2)-theta_n(x1)>0.

The normalized physical far field is 4pi f sum z_jn S_n(theta3). Therefore the FULL paired energy, restored to physical x, is

    E=||F1-F2||^2/2
     =(64 pi^3/k^2) sum_(n>=0) S_n(1)^2 sin^2(Delta_n).       (M1)

This is not a finite modal approximation. The actual forward response is smooth in both real level parameters, so its L2 derivative and these orthogonal coefficient sums agree. The old proof reconstructs the required fixed-body smooth forward maps. These facts justify the identity/derivative, not a new useful uniform tail or step bound.

## Exact natural two-wall directions and first sign gap

Moving x1 upward and x2 downward at real nonnegative rates v1,v2 corresponds to actual normal speeds h_j=dot(x_j) h_xi(x_j,mu), where h_xi=f sqrt((xi^2-mu^2)/(xi^2-1)). These are complete smooth whole-wall velocities, not independently selected modal controls. Differentiation gives

    -E'=(64 pi^3/k^2) sum_n S_n(1)^2 sin(2Delta_n)
                       [v1 theta_n'(x1)+v2 theta_n'(x2)].     (M2)

The positive radial flux DOES NOT give the sign of sin(2Delta_n). The actual pair x1=5/4,x2=3 has not been shown to have all phase differences in a single favorable interval. No radius scan or substitution of a thin-shell regime is allowed. High n give small phase gaps and favorable tail signs under a suitable full asymptotic proof; that does not settle the finite low contributions or a useful total lower bound. Two scalar level gradients can vanish even though the full wall gradient need not; no converse is asserted.

For nonconfocal real multiplication by h(mu), products S_n S_m enter. One may not independently optimize each Delta_n without showing that the SAME real h and actual q produce that modal action. A positive mode or formal positive diagonal multiplier is not a realized real shape response. This is the first nonautomatic step to test with A/B, rather than declaring (M1)–(M2) a result.

## A real obstacle to copying the sphere order argument

The old regular incident projection also gives an exact finite-Fourier identity. Continue the regular solution P_n across xi=1; its equation is the same angular ODE there. By its normalization P_n= S_n/S_n(1) wherever both regular continuations are defined. Consequently

    int_-1^1 exp(if z mu) S_n(mu)dmu = eta_n S_n(z),
    eta_n=I_n(1)/S_n(1) !=0.                                 (M3)

Nonzero eta_n follows from the nonzero original incoming coefficient, not a numerical eigenvalue. The angular function is entire through both regular endpoints. The left side gives exponential type at most f; along z=i tau, Watson's elementary endpoint split with S_n(-1)!=0 yields leading S_n(-1) exp(f tau)/(f tau). Thus even ONE S_n has order1 and nonzero type f. This explicitly differs from Legendre polynomials.

Accordingly, arbitrarily rapid decay of a spheroidal coefficient sequence alone does not imply the order-at-most1/2 bound used in the spherical proof: a sequence supported at one n is already a countercheck to that implication. This is a FUNCTION-SPACE diagnostic, not a claim that such a sequence is the actual residual of our pair or an actual-F obstruction. Any successful source correlation must use more of the exact SAME original-plane residual than coefficient decay alone. It may exploit its precise radial factors, a full endpoint identity, or another genuine structure; none is supplied by simply importing S2.

## Current status

The old prolate theorem already excludes an exact equal-data pair inside this confocal class. The current question is a useful COMPLETE actual real response and finite cost, especially for a lawful nonconfocal departure. (M1)–(M3) are reconstructed interfaces and a fragile-transfer test, not new CB coverage, inverse or controlled near-root. The first unpaid arrow is a favorable bound for the actual full modal/product sum realized by a single legal pair of real wall speeds, with its strong nonlinear cost.
