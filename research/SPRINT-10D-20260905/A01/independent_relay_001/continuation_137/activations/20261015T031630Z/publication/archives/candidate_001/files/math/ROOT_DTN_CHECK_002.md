# Full-DtN foundation check — standard identities, not a new result

Candidate derivation supplied to the author, no independent verdict.

For z>0, the standard exact spherical-Hankel square identity is

    |h_l^(1)(z)|^2=z^-2 sum_{j=0}^l c_lj z^-2j,
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.

Together with j_l y_l'-j_l' y_l=z^-2, it gives for the exact outgoing sphere DtN eigenvalue lambda_l=k h_l'(kR)/h_l(kR):

    -(l+1)/R <= Re lambda_l <= -1/R,
    0<Im lambda_l=k/[(kR)^2 |h_l(kR)|^2]<=k.

Thus |lambda_l| <= (l+1)/R+k. With surface Sobolev norms defined by (1+l(l+1)/R^2)^s against S_R-orthonormal harmonics, one safe operator bound is ||Lambda_out||H1/2->H-1/2 <=1+1/R+k. All harmonics are included.

The weak full-outgoing reference form a0 has

    Re[a0(w,w)+(k^2+1)||w||L2^2] >= ||w||H1^2.

Hence Lax–Milgram plus compactness of the mass term gives Fredholm index zero. A vector in ker a0 has zero outgoing imaginary flux; each Im lambda_l is strictly positive, so its entire outer trace vanishes. The corresponding normal trace vanishes as well. Zero extension across the sphere and interior Helmholtz unique continuation prove w=0. Therefore the fixed reference inverse norm M_ext is finite, without any interior shell nonresonance premise. This proves finiteness rather than obtaining a numerical M_ext.

For the actual unit plane, a direct full-data source upper bound is

    ||(partial_R-Lambda_out)p||H-1/2
      <=sqrt(4pi R^2)[k+(1+1/R+k)sqrt(1+k^2)],

using ||partial_R p||L2<=k sqrt(area) and ||p||H1<=sqrt(area(1+k^2)). Multiplication by the fixed outer trace constant pays its V' norm. This is optional; keeping the exact full-plane source norm is also legitimate, but it is useful to show an explicit finite upper bound without unknown actual scattering response.

Primary sources actually opened: NIST DLMF https://dlmf.nist.gov/10.49 (10.49.17–18 for square identity, 10.49.6 for full finite Hankel formula); https://dlmf.nist.gov/10.50 (Wronskian). These are standard background, not novelty. If used as carrying, include the exact identities and reconstruct their validity from the radial equation/finite formula, or precisely cite their full scope. No unrelated search result is a premise.
