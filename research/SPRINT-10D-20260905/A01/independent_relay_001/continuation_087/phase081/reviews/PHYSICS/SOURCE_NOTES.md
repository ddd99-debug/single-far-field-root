# Source and search scope

Three actual native theorem searches are preserved as search_native_sources.json, search_native_density.json and search_native_incidence.json. The first two were off-target for the exact claim and supplied no imported premise. The incidence search found a Funk--Hecke statement and an apparent convention-sensitive photoacoustic identity with an extra i^(-2m); neither retrieved statement was imported without its proof. The normalization used in HOSTILE_TESTS.md is independently fixed by the standard addition theorem and the Legendre integral below.

## Resonant boundary density

O. Steinbach and G. Unger, *Convergence analysis of a Galerkin boundary element method for the Dirichlet Laplacian eigenvalue problem*, RICAM-Report 2010-06, Theorem 2.1. Primary URL: https://www.ricam.oeaw.ac.at/files/reports/10/rep10-06.pdf. Local PDF/text retained. Introduction assumptions and Section 2 through the complete Theorem 2.1 proof were read. HOSTILE_TESTS.md gives the complete real-positive-frequency statement, operator definitions and applicability check. It is context for an elementary independently derived ball identity, not an imported obstacle uniqueness result.

## Incoming harmonic normalization

NIST DLMF, identifier 10.50.1: for integer l>=0 and z!=0,

    W_z(j_l,y_l)=z^(-2),  W_z(h_l^(1),h_l^(2))=-2i z^(-2).

https://dlmf.nist.gov/10.50.E1. Read the formula and derivation note: the radial differential equation fixes the z^(-2) dependence, and the small- or large-argument limits fix the constants. Here z=kR>0, so no branch issue arises.

NIST DLMF, identifier 10.54.2: for integer l>=0,

    j_l(z)=(-i)^l/2 integral_0^pi exp(i z cos(theta)) P_l(cos(theta)) sin(theta) dtheta.

https://dlmf.nist.gov/10.54.E2. Together with Legendre orthogonality this gives the coefficient (2l+1)i^l j_l(z) of P_l in exp(i z cos(theta)). The same plane-wave series is DLMF 10.60.7, https://dlmf.nist.gov/10.60.E7.

NIST DLMF, identifier 14.30.9: with the orthonormal complex spherical harmonics defined in 14.30.1,

    P_l(theta dot omega) = 4 pi/(2l+1) sum_m Y_lm(theta) conjugate(Y_lm(omega)).

https://dlmf.nist.gov/14.30.E9. Orthogonality and parity were also checked in 14.30.8 and 14.30.7. These identities fix the conjugation, phase, and 4 pi normalization in the review test.

J. A. Barcelo, M. Folch-Gabayet, T. Luque, S. Perez-Esteva and M. C. Vilela, *The Fourier extension operator of distributions in Sobolev spaces of the sphere and the Helmholtz equation*, arXiv:2004.01508v1. Local PDF/text retained; read the definitions of the extension operator, harmonic coefficients, equation (25), its surrounding justification, and the complete proof of Theorem 1.2. This paper uses exp(-i x dot xi) and wave number one, so the current positive-phase k convention is obtained by x -> -k x. It distinguishes L2 Herglotz densities from distributional sphere densities; a plane wave uses a Dirac mass, not an L2 density. Only the expansion/definition context is used here; no weighted-space characterization theorem is needed for the hostile tests. Finite measure uniqueness in HOSTILE_TESTS.md is proved directly by harmonic-polynomial density.

No downloaded paper is asserted to solve the original one-incidence obstacle problem. No numerical source or guessed computational output is used.
