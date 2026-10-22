# B06 gaps and qualifications — advice only

Object: authors/B/round06/WHOLE.md, v02, 57067 bytes, SHA-256 0d21fb101d4e330eef644a8afad9943ba172ade3e3d2b0b1057f3deb206d6fea. This is a complete nonauthor check, not native acceptance.

## G1. The named independence interval must be the regular-C endpoint interval

**Type:** hypothesis-matching gap in the literal statement; a local scope clarification repairs the intended theorem. No algebraic error or physical counterpair is asserted.

**Location:** B06 STATEMENT.md lines 41–53; PROOF.md lines 23–28. The statement assumes only C(0)≠0, defines n on the named I, and assumes independence of Re A and Im A on that I. It then cites d7d67e80115d22f9 for n≥6 and w0≠0.

**Exact accepted scope:** d7d67e80115d22f9, graph lines 48–66, first shrinks I so C is nonzero there and only then defines the least section and assumes independence on I. Its proof, graph lines 240–244 and 1107–1117, uses regular second-order uniqueness on that same connected interval. The endpoint theorem has not been accepted for an arbitrary longer zero arc containing zeros of C.

**Why this matters:** C(0)≠0 supplies a smaller interval J ending at 0 with C nowhere zero. Independence on an already specified larger I need not persist under restriction to J. Nor can the least section degree be renamed after shrinking while keeping a previously specified A unchanged. The regular ODE argument proves that endpoint dependence forces dependence on J; it does not propagate that dependence through an interior zero of C to all of I. None of the supplied carrying proofs pays such a propagation step. The accepted finite-order theorem concerns the whole physical phase; it does not prevent a selected leading section from disappearing or becoming phase-locked on a subarc while a later section carries the second phase.

**Concrete clarification for an author to make:** choose I inside the regular-C endpoint neighborhood, before defining n and imposing independence. For example: “Choose eta sufficiently small that C(t) is nonzero on [-eta,0]. On I=(-eta,0), let n be … and assume Re A and Im A are independent.” An equivalent precise formulation requires independence on the terminal connected regular-C subarc and defines the relevant least section there. Assuming w0≠0 explicitly is another possible scoped formulation, but it must be labeled as a hypothesis rather than obtained from independence on a longer singular arc.

**Effect:** on this intended local regular-C reading, all checked B06 calculations and source conclusions pass. As literally printed, the inference to w0≠0 (and hence the strictly positive constants, two nonzero singular scales, and the chosen phase normalization in Appendix A) is not fully justified. Identities that do not require w0≠0, including the finite recurrence, smooth-adjoint rank loss, distributional cancellation, and moment expansions with their possibly zero coefficient, are unaffected.

**Review status:** conditional pass with this scope clarification required before treating the current statement as a complete theorem. This advice does not authorize a native call. No author file was edited.

## U1. Explicitly open endpoint exclusion — not a gap in the scoped source theorem

Even with G1 clarified, B06 proves no incompatibility of the original pair. It obtains

    det G_R ~ Lambda R^(4n+12),  Lambda>0,

with an exact Lambda, and proves that the complete complementary original source and complete annular load each radiate the opposite of the local source. This is consistent with the original source equation.

The missing global implication is an independent restriction on those actual compensating sources, such as det G_R=o(R^(4n+12)), or another incompatible original-source condition. B06 explicitly leaves this open. I do not count that absent upper bound as an error in S1–S14, and I do not infer that such a bound is impossible merely because this calculation does not produce it.

The same-origin n≥6 endpoint exclusion, distinct-origin alternatives, singular-C cases, other X geometries, general N, general CB and SC remain open. No extra geometric coverage or pair exclusion is earned by this review.

## No additional unresolved calculation found

The complete recurrence, representative correction, lower derivatives, endpoint concomitants, regular forced adjoints, both source moments, differentiated currents, interface measures, full four-wall Gram, both radiation bounds, both complete limiting profiles, the full successor response and strict convexity, and complementary/annular cancellation were all checked. There is no sampled-only substitute or unmarked unchecked part of that list. Standard inputs and the native-reader fallback are audited separately in SOURCE_AUDIT.md.

The frozen pre-proof reconstruction provisionally treated “independent solutions” on the regular endpoint interval. G1 records the subsequent exact-wording correction; the frozen file has deliberately not been rewritten to conceal that change in assessment.
