# C011 current mathematical scope checkpoint

All three complete statements, complete submitted proofs and complete native RESULT files were independently read. Their substantive arguments respect the scoped boundaries described below; no mandatory mathematical scope correction was found in these inputs or terminal results. This is a current research checkpoint, not a fresh verification verdict, final delivery, publication clearance or recommendation to stop the ongoing research. The root reports the same lead's postcomparison research running at handle 75036; this check neither inspected nor controlled it.

## Exact dependencies and actual coverage

| Input | Complete carrying argument | Exact conclusion |
|---|---|---|
| **M63_smooth_two_exterior_countertest_v1** | Explicit smooth three-ball geometries and two common-exterior components; analytic nonzero complex square-root branches with the same germ at infinity; exact Helmholtz/outgoing formulas; a nonzero hidden value difference; quantitative trace bound. | Two admissible **geometries** carry supplied same-plane-plus-outgoing fields that agree on the unbounded overlap and cannot glue on the union. Both complete boundary traces satisfy **abs(U)>=1/2**. These are not physical sound-soft fields. |
| **M64_uniform_physical_hidden_separation_v1** | Full physical equality gives equal jets at visible contacts. The fully appended M61 proof, including its instantiated boundary-frequency result, excludes opposite-normal visible tangencies. Geometric Lemma 2.1 handles single-boundary, transverse and equally oriented tangent charts, then compactness gives a common collar. | For each one original physical equal-data pair, if hidden common-exterior components exist, their entire union has **positive distance from G_infinity**. The constant depends on that pair; no finite-component assumption is used. This is a genuine necessary restriction on a hypothetical original pair. |
| **M65_two_disjoint_balls_backflow_v1** | Exact unit-sphere layer identities and controlled Sobolev operator remainders; a small background ball with nonzero transverse current; exact Green-layer solution after adding a much smaller ball; projected boundary phase current; real-curvature cancellation and an exterior normal Taylor expansion. | At every prescribed k,d, an obstacle consisting of **two separated analytic balls** has the actual coefficient-one physical current J·d<0 on an exterior open set. Choose the background radius first, then projection direction, then added radius, then normal displacement. No joint uniform limit or finite scan is used. |

The new M65 whole-boundary equations are solved exactly. Its initial one-ball calculation only supplies transverse current; it does not prove negative incident-direction current until the second ball is added. Proposition 5 separately gives real-imaginary independence and, **if** a bounded Lipschitz exterior region has both components in H_0^1, multiplicity at least two. It neither constructs that region nor disproves a stronger multiplicity bound under additional hypotheses.

## Unsupported combinations to exclude

| Tempting inference | Missing implication / precise reason it does not follow |
|---|---|
| M63 is an original same-far-field counterpair, or disproves gluing under the complete physical assumptions. | It fails the Dirichlet condition at every boundary point, quantitatively. Equal outgoing data cannot replace that condition. The Kaiser mechanism attribution is disclosed and is not a new physical realization theorem. |
| M64 eliminates all hidden common-exterior components or propagates equality into them. | A positive collar only separates them from the visible exterior. It gives neither their absence nor field equality, contact classification, gluing, number, or a separation constant uniform over different pairs. |
| M63's separated hidden branches plus M64's positive collar produce a physical non-gluing counterpair. | M63 already has positive separation but still lacks Dirichlet. M64's physical hypothesis cannot be transferred to M63's different fields by combining conclusions. |
| M65 supplies the missing Dirichlet property for M63. | M65 uses a different obstacle and a different total field. Its two balls are two components of **one** physical obstacle, not the two obstacles of an equal-data pair. No common far-field datum or hidden branch from M63 is preserved. |
| M65's backflow constructs an ambiguity-producing bounded complex nonzero cell, phase period, or whole-zero-boundary exterior region. | Only a local current sign is constructed. The cell/trace/topology antecedents are not supplied. In particular no conditional positivity or higher multiplicity claim on such a region is refuted. |
| General physical backflow is a new C011 restriction failure. | The complete C006 cup theorem already proves both current signs for every k,d, and its scaled refinement even has no exterior zeros or phase periods. M65's additional scope is the explicit **two disjoint analytic balls** geometry. |
| Three terminal native correct results jointly settle the original Goal. | None of the three produces distinct full-Dirichlet obstacles with the same prescribed-plane far field or excludes every such pair. M64 restricts possible pairs; M63 and M65 test different proposed bridges. |

M64's appended historical M61 v1 still contains the old informal list of separated/rational-angle residual examples. That list is not an exhaustive classification of hidden contacts. Both M64's own statement and its native RESULT explicitly keep hidden contacts unclassified. M65's submitted author text says verification was pending; this is preparation history preserved in the actual input, not the current status. Its complete terminal result is now available.

## Evidence and limits of this checkpoint

| Candidate | Complete proof SHA256 | Native RESULT SHA256 |
|---|---|---|
| M63 | `fd3ef77dcf40f1bf9b5abf0952ed8092590d0b14f1cde4daf8870bbf17f8ea3e` | `c42f986c95fa5ec0ac73ec5693c6d73820c612f3ca174cfc10e5178e64197e89` |
| M64 | `490b4c2637db14b92f00af95c6675bc4344fd4a1fb061b37e1dbb736bae3d6ab` | `de8d6cf001ef55cf9746fb78ee819d9a76901d1a04775153a932c75fb8d0ebb5` |
| M65 | `2077b7eb1bf2e0ce5231a0f717799967f99541ee71d34589df99d98bd7e87c29` | `b79a3bc9daa7766a1a0602c48f0973f9b9d136408cbe0303ccf442a213cd59ac` |

The three run IDs are `20260909T033352Z_bf84db0c6797`, `20260909T033352Z_6c9289add177`, and `20260909T033651Z_c85af2b4cc28`. The exported completion rows and per-run bindings agree; the native JSON digests match and all three record correct / zero critical errors / zero gaps. These recorded verdicts are not proof premises. Statement, proof, RESULT, binding and JSON bytes are snapshotted and hashed in `INPUT_BINDING.json`. The exact request/prompt correspondence is reported by the root's existing export binding; this bounded check did not repeat the full transport export or access private live logs.

The previous targeted cup comparison remains frozen at `../c011_prior_scope_comparison/backflow_comparison/`: complete C006 proof SHA `89d1934e5f0660ff421a7b972b2092160942febc0f7f123bd9d6a3fe6ec664d2`, complete cup proof SHA `acb39efe1804ffe16a009e54112507a9d4ada15bb221b07e84c87c7c3f2ef2e0`, comparison manifest SHA `3bcafbd1fd4734b92b17db21834b9763420fd3c84f5ed72c79ed456619908c93`. Those full proofs were read for that comparison; its scope boundary is retained here, not inferred from a PASS label.

The native reports explicitly separate source/operational limitations from proof obligations: M63 preserved an unsuccessful broad hashing attempt on a live log and regenerated its stable-file list; M64's initially provisional dependency check is explicitly discharged by the subsequent complete retained-proof audit; M65's unsuccessful floating reconnaissance and SciPy import are not proof evidence. This checkpoint does not authenticate every historical source-access event or rerun those operations. No new native call, numerical replay, external retrieval, Lean build, Git mutation, B action or worker was used. It does not alter the original Goal, and supplies no final stopping or delivery decision.
