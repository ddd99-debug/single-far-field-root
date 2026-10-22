# Author audit and failed tests — round04

Status: AUTHOR_UNVERIFIED. This is the author's audit, not an independent
checker verdict or native acceptance. There were zero new fact_submit
calls. The frozen round02 endpoint proof and round03 acceptance packet
remain unchanged. No private worker memory was accessed this round.

## Complete candidate and test outcomes

The complete candidate consists of ACTUAL_FLUID_STATEMENT.md and
ACTUAL_FLUID_PROOF.md, version v02. It is a comparison proposition with
an explicit open observation step; it is not an endpoint-exclusion theorem.
It contains an actual union doubling estimate, the complete conserved
current in all three fluid sectors, and two original-source moments with
their exact nonflat annular forcing. All new claims remain unverified.

1. **Automatic analytic filling of the missing sector.** This implication
   is unavailable. The actual local domain is `{y1>0 or y2>0}`, with only
   the two negative wall halves as its boundary. A zero extension has
   BOTH conormal surface sources. The accepted local construction in
   2c98210dc59fde04 also blocks a general inference from smooth own-fluid
   solutions to analytic material filling. That construction is not a
   genuine regular-C endpoint or a physical scattering counterpair.

2. **A direct C1-Dini theorem on the union.** The union has a reentrant
   edge and is not a C1 domain, so that direct application fails. This
   does not end the frequency route: the separate Lipschitz-domain
   frequency identity has a boundary-sign hypothesis, and the direct
   weighted argument can be adapted. Section 1.2 shifts each center by
   `A_geo r^2(nu1+nu2)` into the actual common fluid, making BOTH physical
   boundary terms nonnegative. It proves uniform whole-field doubling,
   including all nearby twist zeros and accumulating components. Its
   fixed-scale constants and dyadic iteration are fully displayed.
   The remaining failure is the attempted conversion of this whole-field
   norm to a selected finite lower-source observation, not the doubling
   estimate itself.

3. **A ratio estimate based only on the two common walls.** The exact
   same-zero-set premise of Logunov--Malinnikova Theorem 1.2 is false for
   the tested pair of actual phases with distinct even origins m<l.
   There are `(l-gcd(m,l))/2` guaranteed unshared nodal sheets already in
   the common quadrant. The full critical/nodal structure at the endpoint
   is not classified and is not removed. Neither a smooth-unit quotient
   through higher multiplicity nor a common full zero set is assumed.

4. **A new determinant bound from the leading complete sector current.**
   The full general calculation gives
   `F++=c_ml tau AB R^(m+l+2)+O(R^(m+l+3))` and
   `G++=c_ml(m+l+2)delta AB R^(m+l+2)+O(R^(m+l+3))`, with
   `c_ml=2ml[1-(-1)^((m+l)/2)]/[(m+l)(l-m)(m+l+2)]`.
   The coefficients cancel in each complete own-fluid half-disk. At
   m=2,l=4, the common-sector law is exactly
   `(tau Delta_i)'=-8delta Delta_i`, with `Delta2=-Delta1`.
   The interior real nodal sheet carries `-Delta1 R^6/12` leading flux
   per unit edge length; it was retained. Angular weighting adds the
   explicit volume term in (2.4). This tested projection adds no new
   determinant restriction. This says nothing against all possible
   weighted or global current arguments.

5. **Cutoff continuation with a flat discarded load.** The exact identity
   is `Q_b=-integral f_R phi_b`, where
   `f_R=2 grad chi_R.grad(U1^0-U2^0)+(Delta chi_R)(U1^0-U2^0)`.
   Every original wall source, and the actual difference in hidden
   common fluid, is retained. The two exact entire tests give normalized
   source moments converging to the full endpoint two-vector. Their
   annular operator has singular scales `R^(n-1/2),R^(n+1/2)`.
   Thus this actual load is nonflat while every fixed lower conormal
   jet norm is flat. Dropping it changes the source. Retaining it gives
   a useful full-source estimate but no lower-source estimate yet.

## The common unpaid step and a concrete next test

The tests consistently distinguish the full physical field/source from
the selected lower edge state. Smoothness, finite order, whole-field
doubling and current conservation all retain higher endpoint information;
none of the calculated implications places it under lower-state control.
No impossibility theorem for every physical continuation method is claimed.

Proof (7.3) states one exact sufficient open test. For fixed integers
p>=0 and a fixed N, let L_(p,n)(R;v) be the maximum, on |t|<=2R, of all
conormal coefficients below degree n-1 and their t derivatives up to p,
for a unit real phase v. A uniform estimate

    ||f_R[v]||_L2 <= C R^(-N) L_(p,n)(R;v)

would conflict with the new sharp lower singular scale and the flatness
of L. It is UNPROVED and is not implied by the doubled whole-field mass.
It is a sufficient interval-observation version of the missing comparison,
not an asserted equivalence with the pointwise transfer problem.

The recommended next route is an estimate using the original global
source relation to control this complete annular response, or a different
global incompatibility that retains it. A repeated finite-order argument,
a stronger superpolynomial LOWER transfer bound, an unproved uniform
ratio constant, or another unweighted leading-current projection does
not address the open step. Main's existing quotient/source work is an
overlap to consult before starting a separate energy derivation.

## Checks performed in the author audit

- The union map uses equality only on E; negative wall halves are not
  assigned the other obstacle's interior field. The flattened coefficient
  matrix is `J DPsi^(-1) DPsi^(-T)`. The zero-extension source signs use
  fluid outward normals `-nu_i`, and there is no edge line source.
- For the two-face frequency proof, both normals are compared with
  `nu1(p)+nu2(p)`. The quadratic shift dominates the two curvature errors
  on the whole ball. The weighted Rellich formula is derived with its
  nonnegative boundary integral, including both faces. The edge excision
  error vanishes by bounded first derivatives; no artificial chart face
  enters the balls. The three shifted radii and all center comparisons
  have the required inequality directions. Compactness gives a positive
  fixed-scale mass uniformly over the real phase circle. No tau inverse
  enters any constant.
- The full current was recomputed from the physical metric and the real
  gauge `W=sqrt(h)U`. The terms `-tau r Kt` and `h^(-2)` are retained.
  Moving-sector boundary terms vanish because the full field is zero on
  each original wall. They do not vanish on an arbitrary real nodal sheet.
- General m,l angular integrals give the stated parity factor. Their
  remainders are uniform only on compact nonzero-twist intervals, not
  uniformly at the endpoint. All later current orders remain present.
- The two endpoint tests are exact entire Helmholtz solutions:
  `cos(kz) Re[(xi1+i xi2)^(n-1)]` and
  `sin(kz)/k Re[(xi1+i xi2)^(n-1)]`. They are test functions for the SAME
  sources, not new illuminations. Compact support of chi_R w justifies
  integration against these unbounded entire functions.
- Both wall conormal expansions, both physical wall maps, both area
  factors and both first cutoff corrections were retained through the
  second-moment order. Every A(0) contribution at that order is odd in t;
  the remaining coefficient is exactly n J_n A'(0). The use of
  tau(0)=0 is explicit. Higher normal harmonics do not enter this degree.
- The L2 singular-value exponents follow independently from the two
  moments and the matching pointwise Taylor upper bounds. The phase
  annihilating A(0) has first total order n+1 because the endpoint
  Wronskian is nonzero. No physical amplitude was divided out.
- The argument needs no adjacent positive-twist component: all lower
  coefficients are flat at the endpoint by smoothness across the zero
  arc. Bounds on their finite-derivative norms are uniform on the whole
  shrinking interval. Critical and accumulating components remain.

No numerical calculation or computation was required. These checks are
written reasoning only and are not a substitute for the authorized
independent checker or native verifier.

## Versions

- FIRST_FORMULA.md: first-round concrete physical union/source formula,
  saved within the requested first 30 minutes.
- CURRENT_AND_SOURCE_v1.md: first complete current/source derivation;
  retained unchanged after v02 was created. Global-memory entry
  547d0d14e355d96e describes that stage.
- ACTUAL_FLUID_STATEMENT.md and ACTUAL_FLUID_PROOF.md, v02: the complete
  self-contained statement and proof, adding the full physical domain
  map, uniform union doubling, general unshared-sheet count, complete
  two-moment source cost and exact unpaid observation inequality.
- SOURCE_READINGS.md: exact readings, expanded external hypotheses and
  non-applicability checks; it claims no unread proof was checked.

The final round index and SHA256 manifest bind these exact bytes. Earlier
round02 and round03 packets are inputs, never overwritten by v02.
