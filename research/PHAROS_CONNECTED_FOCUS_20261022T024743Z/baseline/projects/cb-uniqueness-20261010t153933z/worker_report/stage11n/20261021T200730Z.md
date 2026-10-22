# stage11n round22 — original-wall conormal shape rank

execution_backend: PHAROS. Report timestamp: 2026-10-21 20:07:30 UTC.
Status: COMPLETE AUTHOR_UNVERIFIED RESULT; no fact_submit authorized or made.
Route worth continuing: **yes**.

## Assignment and completed outcome

The current TASK.md asked for one complete proof or a precise failed
interface for the real rank of the scalar material conormal derivative
at an actual conormal zero on an arbitrary original legal three-dimensional
CB obstacle. It requested the stronger support conclusion in every
punctured wall neighborhood, with the original coefficient-one plane
fixed in physical coordinates. TASK SHA256 remained
`aa59000cd36baf3efc21d6f55dbee03350e724d2c127b715995cc7ac09d62c00`.

A complete proof candidate is now in

`workers/stage11n/results/launch-20261021/X_ORIGINAL_WALL_CONORMAL_RANK/`.

For every such original D, fixed k>0,d,p, every y0 with q(y0)=0, and
every wall neighborhood Sigma of y0, it asserts that

`h -> -[Lambda_D(h q)](y0)`

maps `C_c^infinity(Sigma minus {y0}; R)` onto C as a real vector space.
It constructs two genuine real bump directions, each supported away from
y0, and supplies the full scalar pullback formula
`dot(qtilde) = -Lambda_D(hq)-Hhq`.

All four proposed interfaces have author proofs in the same packet:

1. Fixed outer-sphere inverse and fixed incident load give smooth shape
   differentiability. Normal and gradient transport give the scalar
   formula, with the density convention kept separate.
2. Bilinear outgoing Green proves transpose symmetry. The accepted
   smooth-data skew Green pairing identifies the entire imaginary
   distribution kernel with the smooth FF4 Gram kernel. C054's exact
   source-cutoff proof is reproduced to establish nonzero far field
   for every wall-point Poisson field and hence strictly positive
   imaginary diagonal.
3. An elliptic LEFT PARAMETRIX for the free single layer, the actual
   complete exterior Green identity, and reciprocity give the full
   DtN symbol and smooth remainder handling at all real frequencies.
   A dyadic frequency estimate and the physical-area Jacobian then give
   `Re K(y0,kappa(z)) = (1/(2pi)) abs(z)^(-3) + O(abs(z)^(-2))`,
   uniformly in direction. No interior single layer is inverted.
4. A defect on the punctured support space gives one common real
   annihilator phase. Accepted actual finite nonflatness yields a least
   degree m and `b=O(r^(m+3))`. The degree-m and degree-(m+3) homogeneous
   polynomials have opposite antipodal parity. The positive imaginary
   diagonal gives a contradiction. Curvature/lower kernel errors,
   zeros of the leading polynomial, and possibly zero b_(m+3) are all
   handled explicitly.

This is an author assessment of completeness, not a verification verdict.
No new native fact exists from this round.

## Published evidence and exact binding

One native `gm_add(kind=proof_attempt, verifiable=true)` published the
entire S/P/RESULT/SOURCE_SCOPE/SELF_AUDIT plus source hashes.

- GM entry: `592ef5583cc08207`.
- Native timestamp: `2026-10-21T20:06:11.514497+00:00`.
- Status from native readback: `unverified`; fact_id: null.
- Complete evidence length: **55,795 characters**.
- A subsequent native `gm_get` returned the complete entry; its evidence
  is exactly equal to the assembled full local packet.
- Receipt and hash binding: packet `PUBLICATION.json`.

| File | Lines | SHA256 |
|---|---:|---|
| STATEMENT.md | 110 | `e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1` |
| PROOF.md | 698 | `7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e` |
| RESULT.md | 59 | `3bec5e1f3ce248073e5ff09810a65f6ba6f33e581c057436cb2e81763848b8a2` |
| SOURCE_SCOPE.md | 166 | `920f89c9b031aa62b3f229d30ea6542d526657dc7667a8445eca06e51d356640` |
| SELF_AUDIT.md | 63 | `45d4eb6db556941198fa7ab82630ab9ddb7aed525d754e835c0c2e7fdef78d1a` |

## Exact sources and attribution

Carrying native facts are `2c98210dc59fde04` part1 for actual finite
nonzero tangential jet, and `edce6d1507222d53` part1 for complete
smooth outgoing Green pairing. Both exact statements were read; edce6
proof §0 was additionally read for the existing solver/regularity scope.
The entire ccec61f8b1a236b2 statement was read to keep its established
backscatter and generic-fluid-point ranks distinct from this new result.

The proposed mechanism and odd-degree comparison are attributed to
sub57's complete `X_CONORMAL_SHAPE_RANK_SCREEN.md`, not claimed as an
independent discovery. Both C054 source cards and sub56's completed
primary-scope note were read. The latter's eigenfunction/resonance
papers are not silently used as fixed-illumination rank theorems.

From the project's fixed history mirror at commit
`5afeef3da02a27edf671e3b35f90083fd504ec03`, C054 P §§1–3 and Appendix F
were read directly, and its original review L1–58/L126–139 was read.
Full original proof/review bytes are preserved in packet SOURCES with
hashes `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc`
and `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d`.
The actual historical review run is `20260917T234708Z_4fd6c40cb31f`.
This supplies exact carrying text for any later authorized whole gate.
It is not a new gate or a relabeling of historical RH workflow.

The one new narrow primary source is Michael Taylor's current
author-hosted *The Dirichlet-to-Neumann Map and Fractal Variants*,
Chapter2 setup/§§2.1–2.2, especially (2.2.1)–(2.2.9), actual printed
pp.8–13. It was downloaded once and extracted once into worker downloads.
The PDF hash is
`925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144`.
PROOF §4 expands its local layer mechanism for the actual Helmholtz
sign/conventions and derives the pointwise error rather than merely
citing a principal symbol. The bounded harmonic self-adjoint result is
not applied to the outgoing operator. The exact URL, text hash,
retrieval outcomes and version limits are in SOURCE_SCOPE.md.

The existing arXiv:2011.10344v1 Theorem13/(20)/(26) and its proof were
read directly at extracted L550–608 for the scalar Cauchy formula.
Its current v1 page was checked. PROOF §1 independently differentiates
the actual material scalar and does not import ambiguous general
material/density notation or a stronger unproved operator norm claim.

## Scope, assessment, and recommended next step

The route is worth continuing because a specific original-wall rank
interface now has a complete author proof, with the two genuinely
different kernel inputs and the finite-order transition paid explicitly.
The highest-value next step is independent reading of the whole packet,
especially PROOF §4's parametrix-to-kernel estimate and §3's smooth
imaginary kernel passage, followed by one whole-result native gate if
main authorizes it. No routine identity needs a separate fact submission.

There is no remaining identified author-level gap within the candidate.
Its first unpaid status transition is independent review/authorized
verification. Beyond that, any finite-parameter compactness, genericity,
or full-fiber consumer remains a separate mathematical problem. This
round provides no same-data path, no spatial transversality of the
present q, no exclusion of an original exposed X circle, and no strict N
or general CB/SC uniqueness theorem. The exponent-three parity does not
transfer automatically to a two-dimensional physical problem.

C054's previous actual positive-radius ranks and C093–C095/R019's
complete-source constructions keep their scopes. The new point-evaluation
argument neither deletes remote common material nor claims source
impossibility. C125's compactly supported two-wall difference obstruction
has a different hypothesis: the present shape field is full outgoing,
generally noncompact, and need not preserve a second wall or far field.

## Operations

Native memory/fact retrieval and theorem search were used. One complete
native GM proof attempt was published and exactly read back. No
fact_submit, mathematical computation, sub-agent/actor/Goal creation,
model/account change, physical construction, external messaging, private
upload, root/control edit, or other-worker private read occurred.
`pharos --version` was unsupported by the installed command parser;
no version was inferred from that failed query. Source hashes and actual
native receipts are retained without claiming an unchecked deployment
version. Public-source download and text/hash operations were not
mathematical computations.

Local memory was updated with this branch and its publication. This
mandatory report completes the assigned bounded author round at its
natural result boundary.
