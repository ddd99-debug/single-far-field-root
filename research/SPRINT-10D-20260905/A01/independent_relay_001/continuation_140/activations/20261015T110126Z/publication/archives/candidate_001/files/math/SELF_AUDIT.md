# C140 author self-audit before freeze

This is author-side checking only. No independent acceptance is claimed.

| Check | Reconstruction and outcome |
|---|---|
| Frozen object | Same k,d,c and coefficient-one axial plane; arbitrary stated smooth CB D; no focal containment or relative position |
| Angular operator | Positive q^2 eta^2 convention; min-max interval; full infinite Legendre basis |
| Low leakage | Exact compression inverse; gaps >=n j; parity justified before use; n<N covered explicitly |
| High leakage | Positive high compression; gaps >=2j(p+j); both parity chains covered before simplicity |
| Entire angular functions | Normally convergent Legendre sum, not smoothness alone; endpoint nonvanishing and parity proved |
| Plane coefficient bound | Actual integral, absolute scalar product, C^n/n! estimate; no coefficient division |
| Outgoing transform | Finite Hankel polynomials; convergent inverse-power sum for r>sqrt(8); exact degree-two derivative recurrence |
| Recurrence sign/index | Exact BigInt rational residuals vanish for l=0,...,12; analytic recurrence proves all degrees |
| Radial nonzero normalization | Fixed-n flux identifies R_n(x0)!=0; uniform growth comes from a separate physical estimate |
| Monodromy | Simple regular zeros have zero residue; endpoint residues cancel together by parity; individual loops not erased |
| Physical derivative | Explicit H1 lift, fixed inverse beta, exact dS/h_xi=fP d omega pairing; constants independent of n |
| Scaled system | State (r,P r'/sqrt(1+lambda)); induced matrix norm O(n), giving exp(C_K n) |
| Exterior amplitude | Holomorphic at infinity independently proved first; maximum principle from a full compact circle is legitimate |
| Complete tails | (n+1)^2<=4^n and exponential-tail inequality; Cauchy estimates supply each fixed mixed derivative |
| Physical field | Full zero trace, real-analytic axis extension, complete outgoing tail, correct center phase |
| Correlated phases | Sharp on the same conjugation-invariant domain; exact two equations, no free coefficient replacement |
| Infinite ends | (4.7) excludes radial infinity over bounded base disks; tanh then yields a global radial bound |
| Finite ends | Segment values bounded by 1, charged in both comparisons; no field trace/removability assumed |
| Ramification/vertical branches | Strict perturbation uses both squared coordinates; no derivative-at-origin assumption |
| Fiber envelope | Floor handles empty fibers and segment limits; positive maxima attained; harmonic majorants remain nonnegative |
| Constant propagation | Maximum modulus on every local branch, then open/closed locus on connected C |
| Old confocal use | Only after proving an entire second constant-xi wall; exact C048 request 1 and response supplied |
| Competitor closure | Comparison on G_D\Sigma; actual nonzero Neumann points dense; local germ at off-axis points; dense boundary closure |

One incorrect elementary rational bound in the pre-freeze tanh justification
was found and repaired; its exact rejected form remains in
FAILURE_AND_REPAIR_RECORDS.md. All other attacks above left no identified
unsupported implication in the author candidate. This is not a claim of
infallibility or of independent verification.

Reviewer priorities: independently reconstruct Lemmas 1.1–1.3, the outgoing
replacement identity in Lemma 2.1 including its infinite sum, the monodromy
period argument, the fixed-domain normalization (3.3), and both comparisons
in §5 before accepting the final physical closure.

