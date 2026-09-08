# Frozen hostile review of the ideal cubic-sector theorem

Freeze UTC: 2026-09-08T22:21:39.140972+00:00

**Finding: no material mathematical gap found in the complete final ideal theorem or its stated localized-symbol consequence.** The full independent derivation is retained in `INDEPENDENT_DERIVATION.md`; the conclusion is not based on a native verdict or on the finite replay alone.

The exact reviewed sources are:

| Source | SHA-256 |
| --- | --- |
| Final IDEAL_CUBIC_SECTOR_WATSON.md | be1fa516952e292cdf9c26a8a1a49e0bf3a07265301cdf46ccc74eb7dfed9999 |
| Final STATEMENT.md | fa818162fb85c58329a13e258f6daed19c97b498a2a2429cdef801e393a38aea |
| Author FREEZE_MANIFEST.json | d6509424641e6ebff43f7235c45e332591e9560b86f049b34fe4d5ee4756ee2d |
| Exact check source | 4a9885624e82bbfdb74b0645a38dbd83984f4ec50779abd58c3a90c171e3d573 |
| Original and independent replay JSON | cf4770a988d5ca8fc5bec12835367fcaf5926dead0067cc3e7dfd053335761a7 |

All 15 files listed by the author manifest were hash-checked and snapshotted, together with that manifest. The initial full proof was read before freeze; its 20161-byte draft is preserved. The final full diff was inspected and mechanically recomputed. Its only changes make 0≤p explicit and add the global order-at-most-one-third proof. The final statement, complete checking program, actual output, source note, and reproduction instructions were read and checked.

## Mathematical coverage

- Recomputed the exact two-beta representation, the principal-root gap throughout the closed sector, the constant 1/(4sqrt(3)), and the correction 7/18−19/36=−5/36. Checked every compact endpoint remainder and the nonprincipal-root tails.
- Verified the larger-sector Cauchy argument, all fixed derivative formulas, the polynomial-kernel ratio 2(1−1/w+O(w^{-2})), the shifted 19/36 coefficient, and the ordinary derivative correction m(4−m)/3.
- Rechecked the complete shifted angular integral, its σ² phase/scaling factors, the degree-seven and degree-four polynomial normalizations, and the distinction between the full kernel and its principal Taylor comparison.
- Checked the full u≥0 error integral: the four endpoint exponents sum to 4, producing |t|^{-2}|w|^4e^{3Re w}. The exact lower bound gives relative O(w^{-5}). Separately checked the entire u<0 region with the three-root Hölder estimate, including the endpoint where a relative perturbation in s would be invalid.
- Verified all fixed-scaling uniformity and the exact σ³ scaling ratio. The result is available for every fixed cutoff δ; it makes no uniform δ→0 claim.
- Checked the real signed localized measure, its endpoint atom and C^1 density, the retained O(δ^l) coefficient error, the first correction ρ(1)/w, the lower-order entire addition, and all normalized derivatives. The coefficient hypothesis gives the added global entire order bound directly.

## Interface with completed transfer

For the actual W_R or W_R# covered by the complete symbol and first-Born dependencies, the theorem supplies every hypothesis of the completed-transfer relative estimate: a global E_σ bound with σ<1, eventual nonvanishing on a slightly larger sector away from Stokes, and G'/G=O(|t|^{-2/3}). No missing half-plane or infinite-translation assumption is required; the completed-transfer proof already handles its long translation ray by global growth.

This is not a blanket certification of an unidentified D/Q factor or a leading-term cancellation. A formal W/w with w proportional to t^{1/3} is not itself a global entire G. The exact entire D/Q expression must first be shown to have the asserted nonzero asymptotic and derivative bound. This application boundary was sent promptly to root and Meitner; the latter confirmed the intended use of the exact entire expression, with its separate proof. The working final-contrast snapshot is motivation only.

## Replay and independence

One independent run of the unchanged check program was performed in this review directory, using the existing Python interpreter with `-B -X utf8`. It exited 0. All 277 records and every other JSON field match the original, and the two output files are byte-identical. `REPLAY_COMPARISON.json` records the complete comparison. The checks are exact finite Fraction algebra; they do not prove dominant-root selection, full angular tails, or sector remainders.

The reviewer authored earlier actual-symbol and completed-transfer results and had prior M33/actual-load involvement. That history is disclosed; this is not a history-blind review of every dependency. The ideal Watson manuscript was not authored by this reviewer. No source or prior frozen file was changed; no native verifier request, Git/GitHub operation, publication, B/Goal action, installation, account operation, or recursive worker was performed.

This audit does not prove the pending actual completed contrast or original unrestricted coefficient-one-plane obstacle uniqueness Goal. The original Goal remains unresolved.
