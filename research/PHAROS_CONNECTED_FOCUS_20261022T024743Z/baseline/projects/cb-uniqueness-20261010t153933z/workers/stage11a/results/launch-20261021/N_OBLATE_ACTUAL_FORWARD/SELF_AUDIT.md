# Author audit of the whole oblate forward construction

execution_backend: PHAROS. This is an author self-audit only.
No independent verification or acceptance is claimed.

1. Geometry: the quadratic inverse has u>0 exactly off the disk.
   The global cutoff diffeomorphism is identity on an open neighborhood
   of K, so D_g is the whole open image of E. Complete material,
   boundary and own-exterior connectedness are paid.

2. Oblate signs: direct metric derivation gives angular energy
   sum|L_j u|²-|Zu|²/P, and the angular operator is
   -Delta+Q(1-eta²). The strong radial equation is
   (P r')'+(QP-lambda+m²/P)r=0. The weak pullback retains every cross
   term and the negative longitudinal correction. Real coercivity is
   used only for xi bounded away from zero.

3. Angular tails: the bounded nonnegative potential has bandwidth two.
   Both compressed tails give a distance-only factorial-square
   envelope, controlling rows, columns, both basis directions, signed
   exponential weights and all relevant Sobolev weights uniformly in m.

4. Analytic multiplication: actual coefficient functions are bounded
   on a preselected larger quadric neighborhood. Degree triangle rules
   and full Schur sums give a same-weight operator bound; the proof does
   not silently lose radius at each Neumann iteration.

5. Duality: Y_t is not (V_t)'. The formula
   W_t D* W_t^-1=(W_-t D W_-t^-1)* uses the negative-weight estimate
   before bounding a weak term. The original load is in Y_t before
   the inverse is applied.

6. Full outgoing inverse: spherical radiation is proved for the
   complete series, including its H^1 extension and Green layer.
   Confocal invertibility follows by restriction and gluing with
   the actual full Poisson operator; no real-part sign for confocal
   DtN or interior nonresonance is assumed.

7. Actual radial modes: projection of an actual Poisson solution,
   physical outgoingness and uniqueness identify the separated mode.
   The bound mu_nm=O(n+1) follows from full physical trace estimates.
   No free radial solution or assumed zero-free complex denominator is
   inserted.

8. Original load and field: the transparent total-field load is
   aP(b)(p'_b-D_b p_b). The original phase, coefficient one, fixed k,d
   and all modes remain. Conormal gluing identifies the actual complete
   exterior solution before inward continuation is defined.

9. Crossing zero: P=1+xi² is bounded away from zero on a fixed
   rectangle through zero. The scaled state includes the full
   m²/P term with |m|<=n; its cost is only exp(L n).
   A strictly larger input weight pays the complete multiplicity
   sum. Cauchy estimates follow only after normal convergence.

10. Physical global domain: the principal branches in P8 exclude the
    focal disk and define a single-valued interior branch. The outer
    Green layer uses the actual Cauchy data on a complete fixed sphere.
    The chosen overlap is exactly one connected complex collar, so
    identity on real points pays gluing on the entire overlap.
    The resulting fixed connected domain contains all real R^3\K.
    The statement never infers a disk value from this domain.

11. Face charts: the explicit B=sqrt(A+sqrt(A²+4a²z²)) is nonzero on
    a common neighborhood of a fixed annulus. The upper and lower
    physical branches have xi of opposite signed continuations and
    eta of opposite sign. Their images stay in fixed compact product
    charts even at height zero. Thus the value and derivative
    difference bounds have no delta singularity.

12. Reference jump: the basis is selected with reflection from the
    start, retaining all eigenspaces; no low-mode parity ordering or
    selected nonzero coefficient is assumed. Strict actual outgoing
    flux forces r(0),r(s) nonzero. The complete odd original loading
    has positive L^2 norm, and Parseval applies to the already normally
    convergent trace. The reference annulus and margin are therefore
    obtained internally, with the r2b26 mechanism credited.

13. Limits and quantifiers: S and epsilon are fixed before all g and
    competitors. For a positive reference margin the extra epsilon_J
    is chosen independently of delta, and then one delta_J works
    uniformly for every g. The filling obstruction uses true value
    jumps of the physical continuation; it does not assert a
    divergent edge-energy integral.

14. Scope and source identity: old C137/C142/prolate acceptance is not
    transferred to this theorem. The source-budget candidate is unused.
    No new exact ellipsoid uniqueness or general CB theorem is claimed.
    The complete new proof still requires a permitted whole gate.
    All 15 administrative source checks passed, and full P readback
    matched the assembled manuscript.

The author found no remaining internal carrying gap in this written
construction. That assessment is not a verifier verdict. The primary
independent-reading targets are P5's dual-weight realization, P8's
entire-overlap gluing, and P9's physical sheet identification.

