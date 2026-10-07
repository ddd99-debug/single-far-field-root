# Frozen non-contributing audit of selected B evidence

Status: FROZEN before independent A additions. POST_REVEAL_AUTHORIZED.
Author: this fresh mathematical lead, who did not generate frozen B's proof.
Target B Git head: c7699df4c96d5c1101f5832fe42ac9f493e4d1f7.
This is a selected dependency audit, not a complete package byte audit and not
an independent final certification of any later joint proof. Native fresh
verification is pending at this freeze; subsequent reports must be appended as
separate artifacts, not silently incorporated into this report.

## Finding and first gaps

No contradiction was found in the inspected C7/C8 operator, crossing and
regularity arguments, C9 formal recursion, C10 smooth realization, or C12/C13
physical chart and obstruction arguments, in their written scopes. Two exact
finite certificates were replayed successfully from byte-identical copies.
This is not a claim that a new native verifier has passed the whole chain.

G_EXACT remains the first missing construction implication: actual mixed
incidence boundary errors flat in the parameter do not yield any nonzero
parameter with zero errors. G_PURE remains separate: the normalized incidence
near parameter zero has an auxiliary component whose value at the origin
diverges. Neither original A nor B is proved. These gaps are acknowledged by
the frozen source; they are not misattributed as false terminal claims by B.

## Exact source checks

All line numbers below refer to the original files under inputs/B/.

1. `proofs/primary/C7_seed_repair_v1/proof.md`, lines 5–110, 150–254,
   295–315, 410–542, 740–770: the outgoing quotient is nonzero by its flux
   Wronskian. The only annular degrees at eigenvalue one are 0 and 3: the
   second radial eigenvalue is above one for positive degree, and strict
   potential comparison orders the first eigenvalues. The weighted operator
   is **W L W**, with W_ll=rho^(-l/2), not a bounded similarity on physical
   equal-width traces. The high input/output split is N versus N+3 and gives
   index -3. Smooth shapes imply its necessary weighted compatibility; the
   converse does not follow from weighted l2 alone. The text explicitly says
   so at line 315. For the repaired plane forcing, equation (31) separately
   proves faster-than-every-exponential decay of the weighted solution; undoing
   W then gives an actual analytic displacement. This specific realization
   argument, not Fredholm index alone, is load-bearing.

2. `proofs/primary/C8_transversality_v1/proof.md`, lines 775–910 and final
   theorem: the finite chart uses a fixed reference left inverse Q. It is not
   an inverse of the physical derivative. After high-block elimination the
   remaining zero-mean kernel of Q has dimension two. The independent rows
   E_0 P detect that entire residual. The estimates for E_A,E_F and their
   derivatives control the full Schur chart, and the determinant derivative
   margin exceeds the reported perturbation by several orders of magnitude.
   The phase/amplitude Jacobian follows by differentiating the determinant
   in its rank-one kernel basis. It establishes transverse linear control.

3. `proofs/primary/C9_formal_jets_v1/proof.md`, lines 1157–1328:
   the domain consists of entire angular functions as a real vector space.
   The trace divided by t is defined **coefficientwise**. The two parameter
   columns come from differentiating the same C8 eliminated system, not
   independent arbitrary controls. Its tail realization argument can be
   applied to each entire source; no uniform parameter-order estimate is
   supplied. The conjugate-polynomial argument for the outer quotient is
   valid because G and G-sharp have no common zeros. The formal flux identity
   is justified by finite truncations on actual annuli. Bijective algebraic
   derivative therefore yields formal coefficients, not a Banach implicit
   function theorem or a convergent family.

4. `proofs/primary/C10_flat_family_v1/proof.md`, lines 1329–1421,
   1423–1495: shrinking cutoffs realize arbitrary entire angular jets in the
   Frechet topology; for a fixed nonzero parameter only finitely many terms
   occur. The explicit fields can be composed on real graphs. The uniform
   physical exterior correction follows from the truncated exterior form,
   the positive imaginary outgoing DtN multipliers, bounded inversion and
   small C1 diffeomorphisms. This corrects each obstacle separately and only
   bounds their far-field difference by their flat traces. It does not give
   a common exact field. The separate full-composition countermodel is
   explicitly auxiliary; its Picard citation is source-dependent and is not
   being imported as a physical no-go. A fresh verifier can review that
   public source, but this audit has not independently retrieved it yet.

5. `proofs/primary/C12_phase_geometry_v1/proof.md`, lines 19–137,
   145–228: translated coefficient-one plane-scattering balls demonstrate
   the failure of an all-entire-angular conclusion at nonzero parameter.
   The spherical average proves the nonremovable center singularity, and
   uniqueness/continuation gives the contradiction for an entire centered
   trace. This does not assert equal far fields. The phase commutator is
   bounded in fixed Sobolev norms because its real principal degree-one
   multiplier cancels; multiplication by polynomial g has finite bandwidth.
   The real change of second displacement contains a degree-one operator.
   This does not by itself integrate to a bounded nonlinear coordinate map
   or yield estimates at arbitrary analytic width.

6. `proofs/primary/C13_phase_chart_obstruction_v1/proof.md`, root chart,
   equations (55)–(68), and final theorem: the scalar real-root chart is an
   actual analytic map on fixed complex field collars. Green's identity
   makes the fixed projected phase zero equivalent to full phase zero in
   that chart. The polynomial test fields are actual outgoing zero-incidence
   directions. Their inner **phase derivative**, not full nonlinear inner
   phase residual, vanishes. The resulting outer derivative is compact when
   tau-sigma<log(b/a). The singular sequences disprove bounded **left**
   inversion, even with finite gauges/columns, in the stated norm pairs.
   A right-inverse exclusion requires the whole reduced derivative to be
   compact into the actual specified infinite-dimensional output. It cannot
   be inferred merely from the displayed subspace of directions. Threshold
   equalities and geometry-dependent spaces are not covered by the no-go.

7. `attempts/primary/consolidated/purity_compactness.md`, lines 5–32:
   with u^s=e^(ikr)A/r+O(r^-2), the normalized degree-l ball far-field
   coefficient is i sqrt(2l+1) j_l(ks)/(k h_l(ks)). The degree-one difference
   at dimensionless a,b has magnitude
   sqrt(3)(b-a)/(k sqrt((1+a^2)(1+b^2)))>1/k. The algebra and the inequalities
   a<1,b<7,b-a>6 check. Near those balls, the C10 form argument gives the
   required common continuity neighborhood and a gap >1/(2k).

8. The same purity file, lines 34–84: linearity and a uniform boundary
   solution bound imply a positive C1 auxiliary-incidence floor near this
   fixed pair. At the origin q_(0,v)(0)=-exp(ia)/a, and normalization of the
   plane coefficient t gives |q_t(0)|=|1-t|/(a|t|), independent of v or unit
   phase. Thus the t→0 family cannot provide the claimed small-auxiliary
   compact sequence. The compactness proposition remains a conditional
   sufficient route; smooth admissible distinct limits and the convergent
   exterior diffeomorphisms are hypotheses, not results of C10. Neither
   calculation excludes nonlocal continuation or another pair.

9. `formalization/lean/RHKernel.lean`, final theorem
   `exponentialPolynomial_not_eqOn_zero`: the displayed Lean signature is
   exponential-polynomial nonvanishing on a nonempty complex open set.
   It contains no moving-boundary correction, sound-soft far-field equality,
   or purity exit. No fresh Lean build or PDE formalization is claimed.

## Certificate evidence

Replays use the explicitly authorized installed Python executable, operating
on copies inside `audit/replay/C7/` and `audit/replay/C8/`. The frozen inputs
were not executed in place and were not modified.

Both processes returned exit 0. C7 reports
`EXACT_RATIONAL_INTERVAL_COMPUTATION_PASSED`; C8 reports
`EXACT_FINITE_RATIONAL_INTERVAL_COMPUTATION_PASSED`.
Source hashes are respectively
`7d0be4c2108380703a588a591f0718229135e8ebf1171947b8a894963053c358`
and `b98e8874d37cfc76b7d0062e1df7cb01a6c040b715f554397a9e2a3bcb078cb8`.
The complete replay JSON and stdout are preserved. These scripts certify
finite inequalities; the infinite tails and regularity require the proof
arguments above. C11's size certificate is not promoted or load-bearing here.

## Scope discipline for subsequent work

R1–R4 and the analytic-scale addendum will be checked as working propositions,
not used as assumptions. The original obstacle class stays unchanged. Later
repairs and new obstructions are authored A work and require a separate fresh
nonauthor review if used for final promotion. An accepted scoped request must
not produce `blueprint_verified.md` for the original A/B problem.

The native endpoint health response was observed to advertise
`model=gpt-6-astra`, `reasoning_effort=ultra`. Effective backend routing remains
UNVERIFIED. No helper or recursive mathematical team has been spawned.
