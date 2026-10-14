# A flat-kernel normalization check

AUTHOR_UNVERIFIED. This is an analytic check of a local operator,
not a physical obstacle pair, a wall replacement, or a counterexample
to the original uniqueness problem.

On a flat boundary the Hermitian outgoing Helmholtz DtN multiplier is
-Re sqrt(eta²+xi²-k²), with material normal into fluid and the outgoing
branch. Work periodically in s with length L and choose a nonzero
periodic frequency r. Take the purely mathematical real/imaginary
profiles u=epsilon^(n-1)phi_n(t/epsilon) and
v=cos(rs)epsilon^(m-1)phi_m(t/epsilon), and weights A=1,B=cos(rs).
They are operator probes, not the actual h_j amplitudes.

The exact skew pairing is

 -L/(2pi) epsilon^N integral conjugate(hat phi_n(epsilon eta))
      hat phi_m(epsilon eta) [H(0,eta)-H(r,eta)]d eta,

where H(xi,eta)=-Re sqrt(eta²+xi²-k²). In the large-eta region,

 H(0,eta)-H(r,eta)
    =r²/(2|eta|)-(r⁴-2k²r²)/(8|eta|³)+O(|eta|^-5).

The bounded-frequency part contributes O(epsilon^(N+2)), because
both odd profiles have zero mass. Consequently the two displayed
coefficients are

 -L r² K_nm epsilon^N/2,
 +L(r⁴-2k²r²)M_nM_m epsilon^(N+2)log(1/epsilon)/(8pi).

The general leading formula before the physical-amplitude substitution
gives the first: Omega=-r sin(rs) and U V'-V U'=-r sin(rs).
The residue matrix has only its 11 entry xi⁴/8-k²xi²/4 in this
probe. Its skew in (6.2) gives exactly the second coefficient.
This checks the factor two, the material-normal sign, and the potential
term. It does not replace the curved-wall remainder proof.
