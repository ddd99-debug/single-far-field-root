# Finite-curvature meridional resonance seed and its original-source failure

execution_backend: PHAROS. Worker stage11n, continuation round24.
AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.

## Original construction objective

Fix arbitrary k>0 and d in S^2 before the geometry. The incident field is
p(x)=exp(ik d.x), with coefficient exactly one. A legal CB obstacle is a
nonempty bounded open material D in R^3, with path-connected material,
complete connected compact embedded one-sided smooth boundary, and connected
entire exterior G_D=R^3\closure(D). Handles are permitted. Its actual field
U_D=p+s_D solves (Delta+k^2)U_D=0 throughout G_D, has zero trace on its whole
boundary, and s_D is three-dimensionally outgoing. FF4 means
s_D(r omega)=exp(ikr)F_D(omega)/(4 pi r)+O(r^-2).

The requested endpoint is two distinct such obstacles, preferably strictly
nested, with identical complete complex F_D at every omega. **This packet
does not attain that endpoint.** It gives a concrete spectral construction,
tests the whole physical source space, and identifies why this selected seed
cannot be completed by a sufficiently small deformation.

## Precise author-level partial construction

Let B={ (x,z):1<sqrt(x^2+z^2)<2 }. For |t|<=1/250 define

  F_t(x,z)=(rho,zeta)=(4+exp(t)x, exp(-t)z),
  A_{-,t}=F_t({x^2+z^2<1}),
  A_{+,t}=F_t({x^2+z^2<4}),  Omega_t=A_{+,t}\closure(A_{-,t}).

Revolution is about the zeta axis. These are already two connected solid
tori. The major radius is four and the outer meridional radius is about two;
there is no remote-radius or vanishing-capacity limit.

For the complete axisymmetric Dirichlet operator

  H_rho=-partial_rho^2-rho^-1 partial_rho-partial_zeta^2

on L2(Omega_t,rho d rho d zeta), there exists t_* in (-1/250,1/250)
at which its second and third eigenvalues coincide at lambda_* in (9,11).
This eigenvalue has exactly two real axisymmetric eigenfunctions: one even
and one odd under zeta -> -zeta. All other axisymmetric eigenvalues are
separated. The proof bounds the entire meridional spectrum; it does not
truncate a scattering expansion. The full three-dimensional m!=0 sectors
are not asserted nonresonant. Rotation invariance of both geometry and the
actual axial plane identifies the physical field exactly with the m=0
sector, so those other sectors cannot supply a physical missing column.

There are explicitly defined real analytic normal controls on the complete
outer meridian with an invertible two-by-two derivative for the traceless
part of the isolated spectral matrix. They preserve the full double
eigenvalue under a small freely chosen deformation of both meridians.
Choosing the free deformation as in PROOF.md gives noncircular meridians
with no common horizontal reflection, at every sufficiently small nonzero
parameter epsilon. This is an exact implicit spectral construction, with
the full complementary resolvent retained. It supplies real independent
shell eigenfields phi_1,phi_2; phi_1+i phi_2 vanishes on both complete tori.
It supplies no outgoing continuation of that local shell field.

Let lambda(epsilon)>0 be the common eigenvalue. Rotate by Q e_3=d and
dilate all coordinates by sqrt(lambda(epsilon))/k. Both tori are legal CB,
strictly nested, finite and positive. The shell fields now have frequency k.
All actual forward fields at these geometries still use the fixed original p.

For the resulting actual outer obstacle, write

  q_+(epsilon)=partial_nu U_{D_+(epsilon)}[p],
  r_j(epsilon)=partial_nu phi_j(epsilon) on the entire outer wall,
  R_epsilon(a,b)=a r_1(epsilon)+b r_2(epsilon),  (a,b) in C^2.

After the natural unitary pullback of surface L2 to the reference wall, the
following author-level conclusion is proved internally:

  dist(q_+(0),range R_0)=delta_*>0,
  dist(q_+(epsilon),range R_epsilon)>=delta_*/2
       for every sufficiently small |epsilon|.

The infimum includes every complex phase and amplitude, without bounded-
coefficient assumptions. Thus **none of this sufficiently small, genuinely
nonsymmetric, finite-curvature double-eigenvalue family is an original-plane
matching pair**. The constants epsilon_0 and delta_* are proved positive
but are not numerically evaluated. This is a failure of the selected local
construction, not a theorem about all solid tori or all CB obstacles.

## Complete inverse/control attempt

The packet specifies both exact formulations: (i) the complete original
inner-field outer trace, including any expressly auxiliary finite source
controls required to return to zero; and (ii) the three real spectral rows
plus the full complex outer-normal Cauchy equation, with both complex
eigenfield coefficients. Their complete linearizations are written in
PROOF.md. The spectral three-row inverse is supplied; the original source
equation fails at this seed by the positive distance above.

An additional check rules out treating the physical trace derivative as a
boundedly invertible finite-codimension operator in equal-order L2 or
Sobolev wall spaces. Its transverse outer-phase quotient is a separated-
wall smoothing operator plus finitely many control columns. The adjoint
has normalized weakly-null high-frequency sequences with images tending
to zero. This does not rule out a carefully paid analytic-width-loss
scheme elsewhere, and is not a nonexistence argument for all physical roots.

## Delivery boundary

The construction and its source failure form one author proof attempt.
There is no new fact_id, physical counterexample, source-zero degree,
quantitative analytic global inverse, numerical near-root scan, or claim
of general CB uniqueness. C081 C4, C020, C087, C103 and R019 retain their
precise historical credit and scopes recorded in SOURCE_SCOPE.md.
