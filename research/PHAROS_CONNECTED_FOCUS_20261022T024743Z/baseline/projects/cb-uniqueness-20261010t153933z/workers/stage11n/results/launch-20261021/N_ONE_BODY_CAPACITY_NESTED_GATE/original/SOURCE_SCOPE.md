# Sources, dependence, and limits of the one-body N candidate

Stage11a, continuation round13; 2026-10-21 UTC / 2026-10-22 Asia/Shanghai.
Execution backend: PHAROS. **AUTHOR_UNVERIFIED.**

The candidate statement and integrated proof are in
[STATEMENT.md](STATEMENT.md) and [PROOF.md](PROOF.md). This source card is
not a verification verdict. No native fact was submitted or created.
The current TASK explicitly reserves a later whole-proof gate for main.

## The precise mathematical increment

One fixed smooth reference A0 is assumed to have its actual original-p
field nowhere zero on its entire connected exterior and its second
Dirichlet eigenvalue greater than k², with multiplicities retained.
Only D is required to be close to A0 in the Newtonian capacity of the
closed symmetric difference. B is an arbitrary legal strictly nested
competitor, in either order.

For larger B the proposed new consumer is PROOF §4: uniform outgoing
confinement, the full unnormalized shell restriction, its minimum
support-volume scale, and a limit that retains both the zero extension
and its gradient. Dividing that limit by the fixed nowhere-zero
reference field produces a locally H1 function with zero gradient on
the whole connected reference exterior. Its bounded support forces it
to vanish, contrary to a mass lower bound derived from the fixed
reference sublevel sets. The division is never applied at the reference
wall and never divides a physical field by its amplitude.

For smaller B, PROOF §§2 and 5 use lower stability of the second
Dirichlet eigenvalue and C029's two-real-directions mechanism. No
continuity or bound for the unknown smaller obstacle's scattering
response is asserted. This is the particular replacement for the
unpaid re-anchoring step that a naive transfer of C043 would leave.

The ordinary response-continuity lemma is attributed to its existing
framework. No literature-priority claim is made for it or for the
compactness technique. The task-level increment is removal of the
second body's near-reference hypothesis, conditional on the two
independent reference properties.

## Primary external dependency

S. N. Chandler-Wilde, D. P. Hewett, A. Moiola, J. Besson,
*Boundary element methods for acoustic scattering by fractal screens*,
Numerische Mathematik **147** (2021), 785–837.
Paper identifier: DOI:10.1007/s00211-021-01182-y.
Theorem identifier: **Lemma 2.5**, with the definitions in §§2.1–2.3,
especially Definition 2.2.
[Published article](https://link.springer.com/article/10.1007/s00211-021-01182-y);
[arXiv 1909.05547v2](https://arxiv.org/abs/1909.05547v2).

The complete applicable statement is recorded in PROOF §1.2. It concerns
arbitrary closed subspaces of one complex Hilbert space, two-sided
Mosco convergence, a fixed compactly perturbed coercive form, and
invertibility on the limiting subspace. It gives eventual uniform
invertibility and strong solution convergence for each fixed ambient
antilinear load. It does not require an empty obstacle reference.

This round read the saved published text
literature/papers/ChandlerWilde_Hewett_Moiola_Besson_2021.txt,
lines 252–489, including dual realization, the form conventions, the
two Mosco conditions, the complete statement and proof of Lemma 2.5.
The printed lemma/proof is on pp.793–794. No new extraction or duplicate
download was performed.

The precise application is checked inside PROOF §1:

- The ambient H is H1(B_L); its outer trace remains free.
- The subspace consists of total fields zero in the smooth volume
  obstacle. It is not a screen source space or a space with zero outer
  trace.
- A Newtonian capacity cutoff provides strong recovery; volume
  convergence plus fixed-ball Sobolev compactness gives the weak
  condition.
- The form is the exact all-mode outgoing form. Its reference inverse
  uses the connected physical exterior.
- The fixed load is exactly the transparent datum for the original
  coefficient-one p.

No screen coercivity theorem, no entire eigenspace source-transfer
claim, no capacity exponent, and no full inverse-operator norm
convergence is imported.

The requested Matlas grounding query was attempted using the exact
authors/title and Lemma 2.5/Mosco/coercive terminology. It returned three
unrelated theorems, not the needed lemma. The official arXiv record and
publisher were then opened. The arXiv record identifies v2, revised
2021-02-01, as the latest version; the version of record was published
2021-02-24. A targeted title/DOI correction search returned the article
and no separate correction. That search is not a claim of exhaustive
erratum coverage. These fallback records, together with the locally
read exact primary lemma, ground the metadata in EXTERNAL_REFS.json.

Daners (2003) was considered through the supplied primary-literature
note only. Its withdrawn Proposition 7.3(2), its nonhomogeneous capacity
constants, and a zero-outer-trace resolvent theorem are not dependencies.
The elementary lower spectral stability required here is proved inside
PROOF §2, rather than cited as a stronger domain-convergence theorem.

## Reviewed historical mechanisms actually used

All historical Git paths below belong to this project's fixed mirror
materials/rethlas-history-20261021/repository.git at commit
5afeef3da02a27edf671e3b35f90083fd504ec03.
The common path prefix is
research/SPRINT-10D-20260905/A01/independent_relay_001/.

| Input | Exact carrying material and this round's reading | Use and scope |
|---|---|---|
| C043 full outgoing framework | continuation_043/phase031/native_phase_031/P.md, lines 1–54, read in full for that range: foundation F, exact radial DtN, ambient coercive-plus-compact form, connected-exterior uniqueness and actual load. Full current C043_PLANE_DISTANCE_SOURCE_BUDGET.md card also read. | Supplies the reviewed exact real-frequency framework. PROOF §1 checks its use on the nonempty reference. The free-plane limit of C043's empty-reference theorem is not substituted for U0. |
| C043 support and confinement mechanisms | The full current scope card, including full restriction/gradient identity, minimum volume, complete outgoing Green tail, farthest-point confinement, and proper re-anchoring. | PROOF §§3–4 give the actual application to this candidate. The support bound is also derived directly by Sobolev; its constant is not claimed to be C043's sharper Fourier constant. No numerical certificate is replayed. |
| C029 general reference criterion | continuation_029/native_phase_015/P5.md, lines 64–91, read in full: original general criterion, actual inclusion proof, zero-extension argument, full two-real-directions proof and second-eigenvalue min–max. | The two-real-directions proof is explicitly applied in PROOF §5. The existing reference singleton criterion alone is not presented as the requested new result. |
| C029 available reference class | continuation_029/native_phase_015/S5.md and actual resp5.json, both read in full. The current C020_C029_POSITIVE_SCOPE_INTERFACE.md §3 and source/review scope were read. | S5 supplies the genuine smooth nonball/nonanalytic references near B_(4/k) with the two assumed properties. Its weighted C3 continuation and complete-mode certificate are not reproved or rerun. |
| C029 actual binding | continuation_029/execution/phase015/RESPONSE_005_BINDING.json and continuation_029/native_phase_015/BIND.json, read in full. | Binding records exact S5/P5 request equality, identical response representations, correct with no critical errors/gaps, and scoped historical acceptance. It does not approve this new candidate. |

The historical C029 bound statement has SHA256
d7d9993c08a1d82ff6d68816fce6d56f3eb5455a68f79cb02a9fa5d379dd217f;
P5 has
8d618416a9691520123d7e3822a937fe11c1bc69606f1786092b3055190e9418.
These are the hashes read from the original binding, not a claim of
newly rechecking the complete certificate or rereading all 485 P5 lines.
The actual response scope is the stated C3 reference class against all
admissible competitors. Its old correct verdict is not transferred to
the present capacity-neighborhood claim.

An initial display of full P5 was truncated. Only the later explicit
lines 64–91, the full S5, full actual response, and full bindings are
credited as this round's original-body reading. Likewise, aggregate
tool output truncations are not treated as full reading of the
underlying C137 proof or the native entrance proof.

## Native facts, memory, and sibling boundary

The full statement of native fact **e069ec44db95bf21** was read and
retained: for the original CB pair with matching data, distinct
obstacles fall into exactly the strict nested N alternative or the
specified exposed-intersection X alternative. That fact does not
exclude either branch. It is cited only for the scope of the remaining
main problem, not as an unstated extension of the new theorem.

Native fact searches for the reference eigenvalue/nonvanishing and
binary-mask capacity interfaces found no matching established theorem
to cite in place of this candidate. The global memory searches found
main's task plan 7545db48110416c7 and the unverified pair-neighborhood
and signed candidates. Their claims were used for scope and
duplication checks only.

The stage11n candidate f6ba7e8044fcb4eb and this worker's previous
candidate dd5879b55eb3dcf2 are not predecessors. Their rates, full
source-transfer claims, and signed budgets are not assumed. The
supplied nonempty-reference literature note and
N_PRIORITY_INDEPENDENT_ARCHITECTURE.md were used to distinguish
ordinary fixed-load continuity from a new arbitrary-competitor
consumer. C137's introductory source/foundation card was checked for
that scope; no C137 source operator or Lemma 7 is used here.

No a47c11bc04d476f2 modulus/source-measure theorem is needed. No
equality on an inaccessible common exterior is assumed: for each
strict pair the entire common exterior is the outer obstacle's
connected own exterior. The complete shells, all their components,
both walls and any eigenspace multiplicities remain present.

The R019 auxiliary entire incidence contains a smooth remainder.
Dividing by its plane coefficient does not produce the fixed load
used in PROOF (8). The present conclusion neither omits that remainder
nor asserts a response bound for such changing loads. No R019
construction is repeated.

## Remaining scope and next decision

The author argument needs no additional reference assumption beyond
those in STATEMENT (R) and the stated smooth/exterior/enclosing-ball
conditions. It has no rate or explicit numerical threshold. It makes
no claim that a moving U_D is zero-free, that capacity forces smooth
boundary convergence, that this neighborhood contains every C3-small
deformation, or that all CB obstacles lie near an eligible reference.

The object is ready for one independent whole-proof reading, with
particular attention to PROOF (18)–(24), the free outer trace in
§1, and the two directions' different uses of the actual field.
Any later native verification is main's decision. No independent
review of this new object has yet occurred.

This round used no helper, mathematical computation, certificate
replay, external publication, manual fact/control edit, or new Goal.
The MCP Pharos calls were operational. Running pharos --version
returned required-subcommand usage (exit 2), so the installed version
was not identified and no version number is invented.
