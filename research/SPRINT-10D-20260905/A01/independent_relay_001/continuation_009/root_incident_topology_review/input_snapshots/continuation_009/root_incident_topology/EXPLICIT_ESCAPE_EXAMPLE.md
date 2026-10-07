# An unconditional non-tempered jet example

This accompanies PROOF.md and does not depend on the pending actual-contrast theorem. Set k=1, zeta=(sqrt(2),0,i), so zeta dot zeta=1, and define

    v(x)=exp(i sqrt(2) x_x-x_z).

It is a globally holomorphic Helmholtz solution. On x=(0,0,-s), |v(x)|=exp(s), so Claim A of PROOF.md proves v is not tempered and has no real-direction spherical-distribution representation. This is a complex-direction incident field, not an original admissible plane incidence.

The finite spherical approximants required in Claim B exist explicitly. The complex-direction plane-wave expansion is

    v(r theta)=sum_(l>=0) (2l+1)i^l j_l(r) P_l(zeta dot theta).

For each l, P_l(zeta dot theta), restricted to real theta in S^2, is a complex spherical harmonic of degree l. Indeed r^l P_l((zeta dot x)/r) is a homogeneous harmonic polynomial when zeta dot zeta=1; this follows by substituting the Legendre differential equation into the Cartesian Laplacian. The displayed expansion follows from the entire one-variable identity exp(i r t)=sum (2l+1)i^l j_l(r)P_l(t), first on real t in [-1,1] and then for every complex t by uniform compact convergence. The finite polynomial formula for P_l bounds it and its fixed derivatives on compact t sets by a polynomial times a fixed geometric factor. Combined with the double-factorial decay of j_l on bounded r, this proves compact convergence with all spatial derivatives; the regular origin extension follows from the solid harmonics. Thus its degree-L partial sum is a finite regular wave with a smooth finite harmonic density by equation (4) in PROOF.md.

Choose those partial sums to achieve the explicit tolerances (6), and apply the dyadic formula (7). With U0=0 and p=exp(i x_z), the resulting

    I(epsilon)=epsilon p+epsilon^2 V(epsilon), I(0)=0,

is C^infinity in the local smooth-field topology, is distribution-Herglotz at every epsilon, and has I''(0)=2v outside the distribution-Herglotz class. The choice U0=0 is solely a transparent functional example. The same proof permits the actual auxiliary dipole U0 without changing the escaping second jet. This explicitly disproves the inference from pointwise membership plus local C^2 smoothness to distribution-Herglotz membership of the second jet. It does not disprove a claim requiring C^2 in the density-distribution topology.

No scattering pair is asserted in this unconditional example; the separate physical O(epsilon^3) application uses the full M47 correction instead of this v. All claims here have complete proofs independent of a numerical residual or native verdict. Fresh status: NOT_SUBMITTED at writing.
