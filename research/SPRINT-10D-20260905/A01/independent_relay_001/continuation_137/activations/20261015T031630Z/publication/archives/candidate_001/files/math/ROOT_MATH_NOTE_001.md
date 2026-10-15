# Coordinator contribution — candidate bounds, not an independent verdict

2026-10-15. These are proposed checks for the one author, not additional accepted premises.

For a cubically equivariant deformation H_t=id+tV of the reference annulus, set eta=|t| ||DV||_op,infinity<1. The exact pulled-back Rayleigh quotient on each parity space has the bounds

    (1-eta)^3/(1+eta)^5 * R_0(u)
       <= R_t(u) <= (1+eta)^3/(1-eta)^5 * R_0(u).

They follow separately from Jacobian bounds (1-eta)^3<=J<=(1+eta)^3, singular values of DH_t, and the same weighted L2 denominator. Thus the first eigenvalue lambda_1(t) in V1, normalized by lambda_1(0)=k^2, is bounded between these factors times k^2. No simple-eigenvalue or differentiability premise is needed. The same physical scale a(t)=sqrt(lambda_1(t))/k makes the three mutually orthogonal parity eigenfunctions actual full-domain eigenfunctions at k^2. Orthogonal reflection projection must be used to extend their Euler equations from V1 to all tests.

For eta<=1/4 a crude useful estimate follows from log bounds: a(t)<=exp(5 eta)<4 and |a(t)-1|<=20 eta. The lower bound uses a(t)>=exp(-(9/2)eta), which also yields 1-a(t)<= (9/2)eta. Constants may be enlarged transparently. This yields an explicit positive t-range after multiplying by fixed C4 norms of smooth radial cutoffs, rather than stopping at spectral continuity.

A global realization can be F_t(y)=y+psi(|y|)[(a(t)-1)y+a(t)tV(y)], where psi=1 on a collar of the entire reference annulus and zero near the protected inner ball and outer sphere. If V is supported near the inner wall, this gives the desired scaled inner deformation and scaled outer sphere while keeping both protected regions fixed. Use a fixed finite C4 norm of psi*y and psi*V to get ||F_t-id||_C4<=C_F |t| and an explicit injectivity/determinant margin. Do not assume differentiability of a(t) in t; each fixed F_t is a smooth spatial map.

Fixed-reference reduced inverse: if g0=dist(k^2,spec(A0)\{k^2})>0 and the fixed Dirichlet estimate is ||w||H2<=C_ell(||A0 w||+||w||), then

    ||R0||L2->H2 <= C_ell[1+(k^2+1)/g0].

This is a fixed full-spectrum constant; every member of E0 is retained and killed by R0. It has no moving-spectrum denominator. For pullback coefficient B=DF^-1 DF^-T,

    (A0-AF)u=(B-I):D2u + [J^-1 div(JB)] dot grad u,

so a pointwise tensor/Frobenius norm plus drift-vector norm directly pays d_A. Specify Sobolev and tensor norms before choosing numerical coefficient constants.

These formulas still require the complete source, full-DtN response, kernel derivative bounds, physical bridge and geometry proof. They do not alone establish C137 or general CB.
