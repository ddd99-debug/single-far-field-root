# C2 short primary-source inclusion audit

RH_MODE=RETHLAS_ONLY. Exposure=HISTORY_AWARE. Authored 2026-09-26, after reading the exact original input and initializing native memory. This task used only the C082 common packet, designated C081 scope/result and B4/B2 proofs, and the two named public primary papers. No current peer draft was read. Backend identity remains UNVERIFIED.

## Sources actually read

1. Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, arXiv:1912.05139v1, Section 1.1, and the surrounding physical definitions. Local copies: `sources/Ikehata1912.05139.pdf` and `.txt`. Public source: <https://arxiv.org/abs/1912.05139>. The text is a retrospective account, explicitly attributing its classical arguments to Schiffer, Colton–Sleeman and Gintides.
2. Plamen Stefanov and Gunther Uhlmann, *Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*, Proposition 1 and its complete proof, Lemma 1, Theorem 1 and its proof. Local copies: `sources/Stefanov_Uhlmann_obst.pdf` and `.txt`. Author primary PDF: <https://www.math.purdue.edu/~stefanop/publications/obst.pdf>. No arXiv identifier is asserted.

The existing local primary copies were copied into this task directory, not reconstructed from narrative. A targeted public retrieval separately confirms these sources. Actual native theorem search returned unrelated Calderon/medium theorems; none is used. Raw native and web outputs are `source_output_0.json` and `source_output_1.json`.

## Exact classical scope

Ikehata's setup is a bounded C2 domain D in dimension 2 or 3 with connected exterior, one fixed coefficient-one incident plane, fixed positive k, sound-soft boundary, and only the scattered part outgoing. Section 1.1 Steps 2–5 give equality on the unbounded common exterior, a nonempty bounded connected comparison set D*, zero total trace on its entire boundary, H01 membership even though its boundary may be wild, and a Dirichlet eigenvalue k². The argument explicitly warns against using an ordinary trace characterization on the rough comparison boundary. Its subsequent account of Gintides uses independent conjugate eigenfields (equivalently two real phases), first-eigenvalue simplicity, and the second eigenvalue bound. This is already classical; no novelty is claimed here or granted to C081 for these entries.

Stefanov–Uhlmann define an obstacle as a compact C2 set with connected complement. Their filled interior is the complement of the closure of the unbounded common exterior (bars in extracted text must be interpreted consistently with their assertion that this is open). It expressly retains all hidden common-fluid pockets. Proposition 1 states: fix n>=2, k0>0 and theta0; if two such obstacles have identical amplitudes for every observation direction and both filled-interior defects have volume < omega_n k0^(-n), then the obstacles coincide. Its proof selects any connected nonempty defect G, establishes whole-boundary zero and rough H01 approximation, and concludes k0² is a Dirichlet eigenvalue. Lemma 1 gives omega_n <= k0^n Vol(G). The theorem therefore cannot be applied without its small-volume hypothesis. The same proof does supply the necessary rough comparison structure without the small-volume assumption.

Neither paper is being treated as a full arbitrary-size uniqueness theorem. Ikehata's second-eigenvalue restriction and Stefanov–Uhlmann's small-volume bound are precisely the missing inequalities outside their scoped classes.

## Mapping to C081

| Entry | Already in these sources | Exact C081 refinement |
|---|---|---|
| Equality on unbounded common exterior | Yes, Rellich and continuation | Same physical statement |
| Filled comparison defect retains hidden pockets | Explicit in Stefanov–Uhlmann | Same domain bookkeeping |
| Wild boundary and H01 restriction | Explicit in both | Self-contained Lipschitz-zero-extension/distance-cutoff proof |
| Two independent real phases | Explicit via conjugates in Ikehata's Gintides discussion | Applied to each selected nonzero component |
| Select V component of {U != 0} and show V is global | Not stated in the inspected passages | A direct topological refinement: a nonzero path cannot cross the zero boundary of the classical comparison set |
| Current moments, phase period, strong-scattering overshoot | Not asserted in these inspected passages | Additional conclusions; historical C081 acceptance and broader novelty are not inferred from this limited source check |

The global-selection lemma itself needs only a continuous U with whole-boundary zero: any path in its global nonzero set starting inside the comparison set must remain inside. Thus it should be described as the stated refinement of a classical entry, without a priority claim from this two-source check.

## First remaining physical implication

There are two different directions. Constructing an abstract eigencomponent requires full fixed-plane exterior Cauchy matching before it is actual. Given an already ACTUAL bounded global V, that matching is already built into U. The residual V-to-counterpair problem is extracting a complete smooth legal zero wall from the zero separator. The next C2 proof isolates this distinction by filling V and all hidden pockets to obtain an exact rough enlarged obstacle with the same full exterior field.

Scope verdict: CHECKPOINT. No original alternative is resolved.
