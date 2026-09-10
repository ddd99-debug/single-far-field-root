# New explicit author clarifications for the complete combined M97 candidate

STATUS: AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION. These are new
author additions. The complete original bridge, tail, actual-source,
signed-transform and root multiplier documents remain unchanged. No former
verdict or author-side crosscheck is a mathematical premise.

## Elementary polynomial smooth-norm estimate in the scalar bridge

For omega in the unit sphere, the harmonic used in the bridge is exactly

    Y_l(omega)=(omega_x+i omega_y) P_l'(omega_z)
             =rho P_l'(t) exp(i phi), l>=1.

Thus no polar chart or division is required to estimate its smooth norms.
The real Legendre bound |P_j(t)|<=1 on [-1,1] follows, for example, by
expanding and checking the recurrence of
P_j(t)=pi^(-1) integral_0^pi (t+i sqrt(1-t^2)cos(theta))^j dtheta:
the integrand has modulus at most one. This polynomial identity also
extends at t=+-1. From

    P_l'=sum_(j=l-1,l-3,...>=0)(2j+1)P_j

and repeated differentiation, every fixed integer s>=0 has
sup_[-1,1]|P_l^(s)|<=C_s(1+l)^(2s). Indeed the s=0 bound starts the
induction, and summing at most l terms of size (2l+1) times the previous
degree bound gives the next exponent 2s+2. The Cartesian polynomial
(x+i y)P_l'(z), restricted to the sphere, consequently has every fixed
ambient derivative of order <=m bounded by C_m(1+l)^(2m+2).

The smooth tangent rotation fields omega_i partial_j-omega_j partial_i
span the tangent bundle. Repeated application to that Cartesian expression
has bounded smooth coefficients and at most m ambient derivatives. Their
derivatives therefore obey the same polynomial degree bound. On a finite
smooth atlas this proves a C^m(S2) bound by a fixed polynomial in l.
Together with the exact squared L2 norm 4pi l(l+1)/(2l+1) and spherical
Laplacian eigenvalue -l(l+1), the repeated-integration-by-parts and absolute
derivative-summation proof in AUTHOR_BRIDGE_REPAIR gives precisely the
smooth-trace/rapid-coefficient equivalence claimed there. No external
normalized-harmonic estimate is an extra assumption.

## Strong inner D estimate explicitly used by signed Lemma 1

The signed-transform text displays only D_n(a)/U_n(a)=O(1/n) in its
summary (6), while later asserting a RELATIVE O(1/n) difference between
the Taylor coefficient d_(a,n) and L_n D_n(a). That weaker displayed bound
alone does not supply a denominator lower bound. The needed stronger
statement is present in the complete attached actual-source proof,
Lemma 3 equation (22), with its full derivation and actual M02 input:

    D_n(a)/U_n(a)=[2 beta^2/(a n)] [1+O(1/n)],
    D_n(b)/U_n(b)=-2b(1-c)/c+O(1/n).                    (C1)

Here beta=b^2/a, c=(a/b)^2 and all constants refer to the fixed radii.
This COMPLETE stronger statement and its full proof are explicitly
imported as an internal proved lemma of the combined candidate and must
be independently audited, rather than inferred from a former PASS.
Its nonzero leading constants give eventual nonvanishing of D at both
radii, as well as upper and lower comparison with U_n/n at a and U_n at b.

To verify the relative Taylor estimate, divide the exact conversion

    d_(r,n)=L_n sum_(s>=0)(n+1/2)_s D_(n+2s)(r)/s!

by L_n D_n(r), for sufficiently large n. The complete first-field estimate
gives, uniformly in every s>=0,

    |U_(n+2s)(r)/U_n(r)|
       <=C (gamma_r^2/4)^s/(n-1/2)_(2s).

At a, (C1) adds the harmless factor n/(n+2s)<=1; at b it adds a bounded
factor. Thus the sum of absolute relative terms with s>=1 is bounded by

    C sum_(s>=1) (gamma_r^2/4)^s (n+1/2)_s
                                  /[s!(n-1/2)_(2s)]
       <=C[exp(gamma_r^2/(4(n-1/2)))-1]=O(1/n).

The rising-factorial cancellation in the complete signed proof justifies
the inequality for every s, not a finite truncation. This proves the
relative estimate needed there with the genuinely stronger premise (C1).
No coefficient of low degree is discarded. All physical-source estimates
and their complete dependence on M02 remain in the fresh audit scope.

## Root multiplier note is a newly submitted mathematical object

The complete ROOT_MULTIPLIER_CROSSCHECK_NOTE.md, Sections 1--7, is submitted
as explicit AUTHOR mathematics for this fresh audit, including its exact
finite formula, full entire extension and norm bounds, spectral quotient
identification, and the conditional sharp type contraction with a finite
head projection. Its historical AUDIT_FINDING_ONLY label is retained;
that author-side finding is not an acceptance premise. The two finite
diagnostic scripts and complete original outputs supplement the general
proofs and do not prove the infinite statements. The initial output's
no-sharp-type scope predates Section 7; the separate decay output records
the later finite diagnostic without revising that older output.

The three coefficient conventions are different: the actual quotient
G_r=g_r/rho is entire; its even rotated part is C_r(w); and the radial
diagonal multiplier acts on S_l'(w) with the phase i^(l-1) inherited from
P_l'(iw). Neither g_r including its square-root factor nor an ordinary
dilation is substituted for that operator. Conditional exact type of one
image does not determine the type of its difference with another entire
function. The full signed sum, QTAIL, QTAIL4 and both original alternatives
remain unresolved; the new candidate claims no nonzero Borel singularity.
