# M004/v1 — all-azimuthal completion test for the actual cap seam

Author-side derivation, not nonauthor review. C2/004 read FULL. Its original bytes and stated axisymmetric scope are preserved. This note proposes a stronger carrying interface that must be checked before adoption.

## The exact local collar and source

Use C2's dimensionless X coordinate, with local surfaces |X|=1+mu and |X|=1-mu at their exposed equatorial circle. Suppose a full angular product collar of their common exterior belongs to the actual unbounded common fluid O. Global obstacles need NOT be axisymmetric. They may be changed away from this collar; their actual fields must always be recomputed and all true walls remain.

Under hypothetical equal complete far fields, the two actual total fields agree in O. Let u denote that common field there. The original nonzero plane and connected own exterior imply that its real part has a nonzero finite jet at each seam point, by the full old C033 finite-boundary-order lemma applied on one OWN smooth wall. This uses neither propagation into hidden fluid nor an arbitrary prescribed density.

## Kelvin/parabolic transform with every angular mode retained

As in C2/004 set Z=X/|X|^2, R=|Z|, v(Z)=R^-1 u(Z/R^2).
Set xi=R+Z_3=a^2, eta=R-Z_3=b^2, and let phi be the unchanged azimuth.
Then rho_Z=ab and the FULL Laplacian gives
  Delta_Z v = (v_aa+a^-1 v_a+v_bb+b^-1 v_b)/(a^2+b^2)
                 + (ab)^-2 v_phiphi.
The local domain is a<1,b<1 near a=b=1, for ALL phi in S^1.
For W=sqrt(ab)v the complete transformed equation is
  W_aa+W_bb+(1/a^2+1/b^2)W_phiphi
    +[1/(4a^2)+1/(4b^2)+16 kappa^2/(a^2+b^2)^3]W=0.
Both true zero faces are a=1 and b=1. No outgoing condition has been imposed on this auxiliary local transform; the original outgoing scattered field supplies the actual u.

Take the exact Fourier coefficients W_m(a,b)=(2pi)^-1 integral W exp(-im phi) dphi for EVERY integer m. In the full angular collar each satisfies
  (partial_a^2+partial_b^2)W_m+Q_m W_m=0,
  Q_m=(1/4-m^2)(a^-2+b^-2)+16 kappa^2/(a^2+b^2)^3.
Therefore
  partial_a partial_b Q_m(1,1)=24 kappa^2>0
for EVERY m. The m-dependent term is separated in a and b; it does not change the mixed derivative. No m=0 inverse or lower bound is transferred to m!=0.

## Why modewise finite-jet contradiction suffices without a uniform inverse

C2's local lemma states that a real smooth solution in a quadrant, zero on both faces and having ANY finite nonzero vanishing order, must have Q_xy(0)=0. Its all-order angular solvability proof must be independently checked. If valid, apply it to real and imaginary parts of each W_m. Since the mixed derivative above is nonzero, EVERY derivative of EVERY W_m at the corner must vanish.

The common field comes from smooth own-boundary extensions and has a smooth jet along the compact full seam. For fixed a,b derivative order, differentiation under the compact phi integral is lawful at the corner, using those true-side limits. Thus the Fourier coefficients of the smooth periodic jet function partial_a^j partial_b^l W(1,1,phi) are all zero. Completeness of Fourier characters gives that function identically zero. This holds for all j,l, and then for its phi derivatives too. All three-dimensional jets of the actual u vanish at the seam. The smooth invertible coordinates and nonzero gauge preserve vanishing order. This contradicts the actual own-wall finite-order lemma.

This argument requires neither a bound uniform in m nor convergence of a formal Taylor series. It uses complete Fourier coefficients of each fixed smooth jet function. It does NOT infer that an arbitrary flat mode vanishes in the quadrant; the contradiction is with the actual full physical field's nonflat boundary jet.

## Proposed physical scope, not yet accepted

If all interfaces check, this excludes equal original-plane far fields for ANY pair having this complete exposed local rotational collar, even when the rest of the materials and actual fields are nonaxisymmetric. A definite subclass is C1's lawful ball-like cap pair with arbitrary smooth small ambient diffeomorphisms supported away from the collar. Such diffeomorphisms preserve each CB/SC topology and whole connected exterior. They change both actual scattering responses; the local contradiction does not freeze those responses.

There is no claim for a short azimuthal arc without a full product collar: endpoint terms would invalidate the direct Fourier decomposition. No general-CB theorem, quantitative residual bound, matching construction, near-root or global continuation follows. This is a candidate new local physical exclusion; nearest-prior novelty remains to be adjudicated by full relevant sources.

## Questions to settle before freeze

1. Independently verify C2's exact all-even-leading-order mixed-potential compatibility integral, including every lower Taylor term.
2. Check the three-dimensional Kelvin identity, full angular coefficient and positive gauge; no mode omitted.
3. Pay common smooth jets at two own-wall corners and full-circle access in the actual cap construction.
4. Compare with C033, C103 and related corner/phase arguments without using verdicts or claiming global firstness.
5. Return this exclusion to the main construction problem: a design could change the seam geometry or remove it entirely. Lack of matching control there remains unknown, not impossible.

