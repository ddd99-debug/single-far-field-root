# Primary-source and theorem audit

RH_MODE = AUDIT_RH. Only the supplied proof, fresh reasoning, and public primary sources were used. Retrieval order was the configured arXiv theorem search, followed by built-in web retrieval for unmatched statements. Similar returned theorems were inspected and rejected as substitutes. Temporary failures of TeX endpoints were resolved from the same primary sources' HTML equations; no retrieval failure was interpreted as mathematical falsity.

## Scalar transfer coefficient

[Dufva, Sarvas and Sten, PIER B 4 (2008), 79–99](https://www.jpier.org/ac_api/download.php?id=07121203), definitions (1)–(4), translation convention (41), and outgoing-to-regular equation (49) were checked. Their word 'incoming' denotes the regular radial function j_l; outgoing denotes h_l^(1) with exp(+ikr). In their psi_l(t+r) convention the present upper source corresponds to t=-R e_z. The condition is r<R. In azimuthal degree zero, all angular conjugations are harmless because Y_l0 is real. The factor 4pi, triple-harmonic normalization and Y_p0(-e_z) give the stated sqrt((2n+1)(2l+1))(2p+1)(-1)^p W; the remaining phase is i^(n-l+p). All source surface and target trace conversions agree. This validates individual transfer entries only.

## Wigner and Gaunt identities

[DLMF 34.3.5](https://dlmf.nist.gov/34.3#E5) gives the all-zero 3j symbol under the triangle conditions, including vanishing for odd total degree. Squaring with J=2s gives the exact factorial W used in the code. [DLMF 34.3.19, .21 and .22](https://dlmf.nist.gov/34.3#E19) confirm respectively the Legendre product, triple-Legendre integral and spherical Gaunt normalization. The variable substitution mu=cos(theta) supplies the exact measure used here.

## Radial identities

[DLMF 10.49](https://dlmf.nist.gov/10.49) equations .1 and .6 match the finite outgoing Laurent polynomial; .17 and .18 match the positive modulus-squared identity on positive real arguments. For complex separation arguments the proof uses polynomial absolute bounds, not positivity. [DLMF 10.53.1](https://dlmf.nist.gov/10.53#E1) matches the Bessel power series. [DLMF 10.51.2](https://dlmf.nist.gov/10.51#E2) distinguishes the backward derivative formula requiring l>=1 from the forward formula valid at l=0. [DLMF 10.50.1](https://dlmf.nist.gov/10.50#E1) gives W(j_l,y_l)=r^-2; linearity gives W(j_l,h_l)=i r^-2. It validates the self-DN sign and the annular example's w_l'(1)=1.

## Addition and incidence

[DLMF 10.60.1–.2](https://dlmf.nist.gov/10.60#E1), with the geometry defined in [10.23.6](https://dlmf.nist.gov/10.23#E6), have u=R, v=r and alpha=arccos(mu). Their domain reduces to r<R. Combining the sine and spherical-y sums gives precisely h_0(w), including its -i coefficient. [DLMF 10.60.7](https://dlmf.nist.gov/10.60#E7) supplies the coefficient-one incident expansion. Part 3 also independently derives the monopole coefficient from the distributional flux jump, so its phase is checked in two ways.

## Standard theorem applications and hypotheses

Exterior Dirichlet uniqueness is used only for a fixed bounded smooth obstacle and real k>0 in its connected exterior. It concerns two outgoing fields with the same boundary trace. The imaginary part of Green's identity for their difference, whose trace vanishes on every obstacle component, makes its far-field L2 norm zero. [Colton, MSRI Publications 47 (2003), Theorem 3.1](https://library.slmath.org/books/Book47/files/colton.pdf) then gives zero exterior field by Rellich's lemma. Its scalar formulation (2-3) agrees with the present convention. This argument permits disconnected obstacle components and imposes no interior nonresonance condition. It is not an inverse uniqueness theorem.

The Banach perturbation lemma follows here from the norm-convergent geometric series for I+A_N^-1(A-A_N), whose perturbation norm is strictly below one. Brouwer is applied in its standard finite-dimensional form: a continuous self-map of a nonempty compact convex rectangle has a fixed point. Continuity, self-mapping, and nonsingularity of C0 are established separately. The real smooth implicit function theorem is applied to one real equation with its transverse derivative equal to one; all nearby zeros are captured, and any negative-t extension is merely smooth. Legendre completeness and uniform termwise integration use the usual L2 orthogonality on [-1,1]. The sharp derivative bound used by the code also follows from P_l'=sum_(j=l-1,l-3,...) (2j+1)P_j and |P_j|<=1, whose coefficient sum is l(l+1)/2.

No source supplies the new physical critical-circle conclusion. That conclusion depends on the independently audited infinite-system estimates and the reproduced exact arithmetic. No source or previous verifier verdict was used to certify the floating physical phase diagnostic.
