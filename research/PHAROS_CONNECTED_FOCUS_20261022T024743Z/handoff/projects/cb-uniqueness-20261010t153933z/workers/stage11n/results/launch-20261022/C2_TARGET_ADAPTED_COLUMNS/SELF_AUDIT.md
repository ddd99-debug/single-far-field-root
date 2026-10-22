# Scope and proof audit

Status: AUTHOR_UNVERIFIED; an author audit is not a correctness verdict.

The statement and proof are one integrated candidate. Intermediate
calculations have not been submitted as facts or adopted as verified
predecessors. The full final source theorem, including its newly routed
geometry, is not inherited from the old square-port author manuscript.

| Obligation | Location and actual treatment |
|---|---|
| Fixed k,d and unit p | S §1; P §3 and §7 retain the actual load |
| Fixed cavity degree and housing as m varies | R=z_1/k and L=(z_1+1)/k fixed; only vanishing six-coordinate retuning of the reference cavity is used |
| Independent inner/outer mouths | P §1 constructs finite disjoint embedded arcs for the prescribed two endpoint lists |
| Smooth whole material and all connectedness conditions | Mollified-min geometry and complete boundary gluing in P §1; genus m-1 |
| Full closed eigenspace, no omitted angular mode | P §2 isolates the complete three-dimensional kernel by the radial variational comparison |
| Entire outgoing complement | Ambient H¹ compactness/Fredholm argument in P §2 |
| Real symmetric control on the actual opened body | Six bump-weighted quadratic controls; actual outgoing derivative and contraction in P §2 |
| Protected endpoints at the real root | Control support misses every whole tube and both junctions |
| Actual curved transmission, action and amplitude | Exact metric formula, complete transverse corrector and Wronskian in P §5 |
| No false equal-prefactor inference | Formula contains a_p³; β is chosen only after actual route lengths are fixed |
| Full high transverse tail | P §5, complete two-end diagonal blocks on protected straight collars |
| All entrance/exit modes | Complete energy spaces and cell equations in P §6 |
| Exterior interactions at the relevant scale | One shared receiver in P §4; entire Poisson columns and full Gram in P §§3,6 |
| Relative, not polynomial absolute, root transfer | Complex h² control ball, Cauchy derivative t_h/h² and same root O(h³) in P §6 |
| Volume and wall forcing | Exact variational source identity and full original-load decomposition in P §3 |
| Complete observation norm | Fixed bounded holomorphic radial/angular product, strict margins and complete kernel sums in S §1 and P §7 |
| Actual target continuation | Accepted c9b870abbc056ca4 supplies the same-p sphere field; no free entire incoming data |
| Two-phase and full Gram margins | Nonresonant complete collar and explicit third transverse harmonic in P §7 |
| Quadrature affects H,b,G together | Complete Y=X⊕C⁰ far-field estimate and (8.2) |
| Passive correction with nonzero margin | Explicit ρ_m, rank-two singular value and radial derivative in (8.3) |
| Full real symmetric classification | Rank-two sufficiency proved internally in P §8; no rank-one scalar inference |
| Correct quantifiers | Accuracy, then a fixed finite routed family, then all sufficiently small positive h |
| Endpoint tests | c9b870abbc056ca4 / 536348d713ad1b11 / c20a00c4648e849b; no exact-root claim |

The most important new proof step to scrutinize independently is the
chain (4.3) → (5.3) → (5.4) → (6.3). The crude metric estimate alone
only gives a fixed exponential loss. The cancellation
L_⊥χ=2μ²(c·t)ψ_1 and the full weighted L² bound are what make the
Wronskian remainder O(h³), hence the amplitude error O(h²).
If that chain failed, the correct output would revert to a conditional
physical transfer interface; the finite-dimensional passive repair
does not conceal or replace it.

Several deliberate countertests were applied:

- Dropping the a_p³ endpoint factor would assign wrong weights to
  unequal-length equal-action tubes; the candidate retains it.
- Keeping c^0 after quadrature generally violates the optical
  identity; the explicit ρ_m correction uses the new G^m,b^m.
- Omitting the third profile could destroy full three-mode Gram
  conditioning; its transverse harmonic has an explicit nonzero
  far-field norm and is retained even though c^0_3=0.
- A zero Y_a(ξ_p) cannot be divided by; transfer is expressed with
  absolute normalized errors for all three columns.
- An ordinary absolute tube resolvent error cannot be divided by
  exp(-μ/h); no such division is made.
- An exact zero on the chosen spherical outer wall is impossible
  by the accepted endpoint fact, despite the claimed approximation.

No numerical or symbolic computation, extra actor, private-memory read
or write, fact_submit, verifier retry, root control edit, fact/GM backing
file edit, model/account/Goal change, other-project/C158 access, or
external communication/publication occurred. The initial directory
listing displayed local-memory filenames before TASK was loaded; no
private-memory file was opened or used. Public math retrieval and
source PDF text extraction were the only external read operations.
