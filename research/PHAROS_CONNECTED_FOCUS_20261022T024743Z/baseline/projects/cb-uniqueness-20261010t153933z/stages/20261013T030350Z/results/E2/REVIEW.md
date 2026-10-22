# E2 self-audit — not independent verification

This file records author checks only. No native or independent acceptance.

- (2.1): d numerator=2 da wedge db and dS wedge numerator=2S da wedge db;
  coefficient is 2epsilon^2, not epsilon^2.
- Zero extension: alpha_epsilon is C^1 across BOTH actual walls because its
  numerator is t^2 Im(bar A dA). No finite-regulator wall delta was silently
  added; limiting wall layers are retained.
- Wall normal: inward conormal q at inner wall, -r at outer wall. Its phase
  one-form is unchanged by -1, but odd angular amplitude h changes sign.
- (4.2): exact imaginary quotient is [-eta dt+eta dx_c+T d eta]/denominator.
  This checks the negative half-turn sign and positive gamma pairing.
- The critical n^3 scale is |U|~n*|t+i gamma n^2| at |t|~n^2; taking
  epsilon=lambda n cannot resolve it. Full critical current is not replaced
  by the simpler regularized q trace.
- (5.1): exceptional-set removal is specific to a degree-one Lipschitz
  amplitude composition. It uses finite total variation dominated by accepted
  nu plus bounded gradients. It is not a proof of zero phase-curl defect.
- Odd m removes the regular interior-sheet term; the outer physical wall is
  -R_m, and m=1 recovers the usual Green identity with correct signs.
- (6.3)/(8.2): coefficient is 3^2-1=8. All zero quotients are defined as zero;
  they remain bounded by the corresponding source/field amplitude.
- (8.2) strictness: equality produces a constant phase for bar p U^m on an
  open positive-energy set. Analytic continuation concerns the REAL ANALYTIC
  function Im(conjugate(c)bar p U^m), not a falsely homogeneous Helmholtz
  equation for U^m. Its infinity asymptotic contradicts the fixed plane.
- No full global phase, H1=0, exterior hidden equality, free source, resonance
  removal, or sign of an unanalysed critical stratum is used.
- Remaining main gap: no independent lower bound on the SAME nonlinear source
  residual, and no global all-stratum phase-defect exclusion.
- Latest §9 transition formulas are undergoing direct author audit. They must
  not be credited as native accepted or as an independent reviewer verdict.

03:44 additional author checks:
- Section9's gamma=0 extension re-proves the analytic root construction from
  the physical PDE; it does not invoke e1a beyond its accepted |gamma|>0 scope.
- Ordered (s,t) Jacobian is -n^2|b|^2 eta_s, so the actual vortex degree and
  the derivative of the half-turn wall trace both have sign -sign(gamma').
- For ell>0, the exact positive denominator permits the trace limit through
  gamma=0; the further ell->0 limit is asserted only at an isolated simple
  gamma zero. Arbitrary higher critical degeneracy is not classified.
- Critical-layer energy coefficient has a factor2 at each fixed n, followed
  by integral0^delta n dn=delta^2/2; final coefficient is1. Coordinate
  conversion j g^{tt}ds=|grad t|d length is retained.
- Section10 retains every E mode. f_m is H^-1 by its realized Dirichlet
  potential, not assumed L2 near vortices. To identify its pairing with a
  smooth eigenfunction v, take interior cutoffs of v: their H1 convergence
  and uniform convergence at the zero trace justify both weak and L1 limits.
- Weighted Gram positivity and strict projection bound are checked component
  by component, so no unnoticed shell simple-connectedness is required.
  The far-field contradiction for equality uses the connected ACTUAL G_-.

04:10 targeted review of MAIN05 (full text through its fixed angular-scalar
repair Section4 was read; this is exposed advice, not a native predecessor):
- Its transverse Hessian and strain signs check: Hess h in the orthonormal
  polar frame is r^-2[[0,-h'],[-h',h'']], so the principal strain is the
  displayed trace-free two-by-two block and has one negative eigenvalue.
- The full three-dimensional leading longitudinal entry is retained. Covariance
  positivity gives the stated rank-two lower coefficient; O(1/r) geometric
  terms and O(epsilon^2/r^4) regularization errors are integrable/lower order
  on the chosen annulus after fixing K and the tube radius.
- The fixed-angular scalar estimate is correct at its stated scope:
  integral A''=0 and Q>=m give m[(ell-a0)_++2(a0)_+]>=m ell>0.
  It is not an estimate for regulator-dependent changing angular profiles.
- E2 §11's rank-two OUTER source zero gives an actual vortex on BOTH sides
  of Gamma_+, because U is smooth through that physical wall in G_-. E2 §9's
  analytic gamma-simple-zero construction also has a two-sided n continuation.
  To feed MAIN05 one must STILL check that a positive-length exterior segment
  lies outside its EXCLUDED INTERACTION REGION and where its coefficient c>0.
  MAIN05's excluded region is not automatically E2's nested shell Omega.
- A higher-order vortex need not produce a logarithm. Conditionally, if an
  actual transverse leading term is a(x+i sigma y)^m, m>=2, the phase strain
  is O(r^-2) but the true gradient covariance is O(r^(2m-2)); the annular
  negative density is O(r^(2m-4)), giving radial integral r^(2m-3)dr, finite
  at0. This is a logical scope check, not a construction of a physical pair.
  Thus a nonzero period alone must never be substituted for MAIN05's rank-two
  hypothesis. E2's exact all-stratum regulator still keeps those cases.

04:10 Section12 author audit:
- The measurable phase representative is obtained by an actual smooth phase
  submersion in a noncritical physical wall collar; Fubini plus averaging gives
  a smooth representative on a fixed interval and extends its trace to n=0.
- Norm rigidity is propagated ONLY inside each shell component. Its unit-modulus
  Helmholtz field is a plane by the local Bochner identity. The complete compact
  physical boundary, not an arbitrary small patch, rules out a different plane.
- Outside the shell only J cross d and Im(U/p), actual analytic functions in
  connected G_-, are continued. No shell eigenmode leaves its physical domain.
- T is closed as an isometric phase pullback. E+T is closed because E is finite
  dimensional. Positivity of Delta_A is therefore a proved nonmembership result,
  not the definition of a desired source separator.

04:10 Section13 author audit:
- The uniform phase law uses rho^2|alpha|^2, NOT rho|alpha|^2. Passing to the latter
  requires the explicit bound rho<=Rmax; this factor is present in Lambda_-.
- The angular amplitude equation retains W's two physical walls and DOUBLE
  regular-sheet term. Both +/-1 Fourier kernel modes are bounded, not inverted.
- For odd-mode Gram entries the differences are even, so +/-1 kernel moments
  never need inversion. Uniform coercivity is for this mathematical Gram only.
- Infinite source b is ell2 by |B_m|<=||q||_1+||r||_1 and division by m^2-1.
  Infinite sums are taken in weighted Hilbert space; no unproved derivative or
  physical-PDE convergence of an infinite angular series is asserted.

04:23 Section14 consumer audit:
- The separator is bounded because conditional expectation contracts L-infinity
  and its finite spectral correction is smooth. Dominance |f_sep|<=C nu supplies
  the ACTUAL whole-space H^-1 domain; no division by A's zeros is made.
- Its weak complementary solution uses an explicitly real L2-orthonormal full
  Dirichlet spectral basis. The complement is the usual L2 complement, distinct
  from the earlier weighted-A projections. Full resonant coefficients vanish
  by the proved annihilation and are retained as zero equations.
- The conormal difference equals +Delta_A^2, with shell-outward minus sign on
  the inner wall. This is a complete nonzero response fee, not an omitted trace.

## Continuation self-audit, through Section18

This is the author's own check, not an independent review or native acceptance.
Sections16--17 keep the complete source mu=q delta_- -r delta_+ in global
H^-1, distinguish it from Dirichlet H^-1(Omega), and keep m=+/-1 without a
zero-denominator division. The all-phase radial limit pays its mixed term
using the explicit uniform integral of |D_w|^2 G/rho, then absolute continuity
of the bulk phase measure near rho=0. The resulting W source Gram is NOT the
bulk A Gram; only finite W matrices are claimed positive definite.

Section18 was checked by expanding both integration-by-parts signs. Its
positive variance identity uses c_v''+c_v=-W_v, a''+a=k^2 M-W, and
int |v|^2 W=2int rho|grad v|^2-k^2int rho|v|^2-int |v|^2 A.
The full source variance is on the left of(18.7); changing that sign would
make a false coercivity claim. The conditional mean is proved Lipschitz
before it is tested against the finite circle measures. No auxiliary shell
eigenfunction is analytically continued outside the shell.

The first missing exclusion step remains an additional sign/control on the
explicit bulk derivative and mass differences in(18.7), or an independent
comparison with the complementary z source in Section14. No main target has
been closed, and none of these helper calculations has been submitted.
