# Source readings and dependency ledger

Stage11r2b, current stage 20261014T075449Z, author round01.
This ledger records this author's own reads, not a sibling's review.
No fact_submit, independent checker, external contact or publication
was performed. Native fact_get/fact_search/gm_search were read-only.

## Current steering and protected scope

Read TASK.md, current stage control/MAIN_INSTRUCTIONS.md, and the current
stage materials/task_packet/{TASK.md,MATH_TARGETS.md,SOURCES.md,
USER_START_INSTRUCTION.md}. The initial attempted reading also opened
the earlier project materials/task_packet/TASK.md; its different hash was
noticed and the CURRENT stage TASK was then read fully. No old instruction
overrides the current ten-hour stage or this bounded author assignment.

Current worker TASK SHA256:
c318741fd93c72ce6079042ba120f200ea9322f1193fd4331bec511180e266ea.

Current stage input hashes:

| Object | SHA256 |
| --- | --- |
| control/MAIN_INSTRUCTIONS.md | ad3047ca8f180a5566c32b96c224167ee0d8a18b05ba84c1637dcbf9eae397ae |
| materials/task_packet/TASK.md | 1fa081379214d4563730cc482b06445a50127954f5e32b6776d7f19b68d2a999 |
| materials/task_packet/MATH_TARGETS.md | 64a5eb21994aff89e614385b388067a1690b862f197618b48587c4e04014d2a8 |
| materials/task_packet/SOURCES.md | 2fc763df911ec6eccfee5291feb20603c54af141a4209c00b91d23c036e4a08a |
| materials/task_packet/USER_START_INSTRUCTION.md | 8a9fce949f8fdf55062c949e9716c959668b9d773edd0cb6d505caa43317bf9c |

The old project packet TASK accidentally read first has hash
7bed4ba4431990078ddeaf3d5eb71b9d14288d2331a04e9d8a0d041c0413bd5b;
it is not the current stage steering. The current packet CHECKSUMS.sha256
was also read; its three entries match the current TASK, MATH_TARGETS
and SOURCES hashes above. Its own SHA256 is
4a6dae1ad68cc2f181b5468a83d06f9e03c18a1cc436bbbb88272e9a85028dc7.
No C064, other project, other worker private memory, global configuration,
or sealed old author file was read. No Git operation was performed.

## Accepted mathematical inputs

The following exact facts were fetched with proof through native fact_get
in this round, and each full returned object is preserved in a
DEPENDENCY_<fact_id>.json file beside the whole manuscript.
Some accepted source bodies retain obsolete AUTHOR_UNVERIFIED prose;
their actual status is supplied by their native fact graph identity,
not by those preserved historical author labels.

| fact_id | Exact role and personal source reading |
| --- | --- |
| e134fee5ad2d6fa8 | Full statement and carrying proof: exposed own-fluid jet entrance; orientation/factorial conversion; undivided first transport; zero-twist arc implies delta=0; finite-order source mechanism. No nonzero-twist inverse is used on a zero arc. |
| 2c98210dc59fde04 | Full statement; proof Sections 1--9 carrying actual field nontriviality, finite boundary order for EACH phase, source jets/current, and phase filtration; Section 10 local flat-wall diagnostic read for the limitation, not a physical counterpair. |
| 352e15c5acb74e86 | Full statement and proof, including exact undivided operator, complete raw finite row, arbitrary harmonic response, all-tower flatness induction, and flat tau implies flat delta. Its finite-order tau classification and Q=1 residues are not new results here. |
| 5c672a0e2a039ba2 | Full statement and proof Sections 1--5 carrying the exact gauge/operator, full wall substitutions and angular projection, including C_0 at n=2; first part of Section 6 also read. Its divided nonzero-twist reduction, periodic inverse and global exclusions are not invoked on the new zero-arc class. |

The strict proposed predecessors of the candidate are e134fee5ad2d6fa8,
2c98210dc59fde04 and 352e15c5acb74e86. Fact 5c672a0e2a039ba2 is a
checked source for the finite algebra; the whole candidate reconstructs
the zero-arc calculation internally rather than enlarging its global
nowhere-zero-twist theorem.

Only these four known graph files were hashed; there was no graph scan:

| Accepted raw graph file | SHA256 |
| --- | --- |
| fact_graph/facts/e134fee5ad2d6fa8.md | a197d9f702c8b3fd7c5886f801aa7c6ba7aab93f4d089d6cbfcce64b8b48ec05 |
| fact_graph/facts/2c98210dc59fde04.md | 60ab6762456a3b3a2242c3d5804d74dcaa866a502fbd3d5e8759244601886bf3 |
| fact_graph/facts/352e15c5acb74e86.md | 7c1e2bf1dc5e14fc5bffd9c98a3f58e79b5a8970510a7c2923ebf0c5a9cf214e |
| fact_graph/facts/5c672a0e2a039ba2.md | 4b500b532b527c4af7141cb7c25982d77143dd7ac505c86a82feceded8671c7e |

Native full-object snapshot hashes:

| Snapshot | SHA256 |
| --- | --- |
| DEPENDENCY_e134fee5ad2d6fa8.json | 8542be02d40411eb69b5cf4ccc3a3908a791dae3de98a70a286e5f62f8cb63a9 |
| DEPENDENCY_2c98210dc59fde04.json | 1dacbfd796db9ecf520e8b5bd422891153abbb6dc1a3bedeb52222ef71daab3d |
| DEPENDENCY_352e15c5acb74e86.json | 0c5fd9213bc0b5a5c84835691c0a3c443e7c402b32986f0d1c073ecbecd7d50f |
| DEPENDENCY_5c672a0e2a039ba2.json | 927ebd51af71015c336bfc27a1ff79930ef805a03b32a0614f8209bbc8b00e63 |

No f366 or Q3 author manuscript is used. No external paper is a new
premise: all non-elementary physical inputs are cited by accepted fact_id.
The new finite calculations, Taylor-quotient argument and phase consumer
are internal steps of ONE candidate, and are not treated as accepted
building blocks elsewhere.

## Retrieval and computation

Targeted gm_search and fact_search preceded derivation. They identified
352e15's explicit simultaneous-flat boundary of scope and no accepted
zero-arc second-order/indicial consumer. The first raw formula was saved
and published as finding d4936673a04a3f33. The expanded whole candidate
was published as proof_attempt e1475c04743514f6. These are awareness
records, not facts.

Both mathematical scripts live in project computation/ and were run only
through pharos compute in the DEFAULT tier. No heavy tier, bare Python,
numerical search or physical geometry/root/radius/donor construction ran.

1. stage11r2b_zeroarc_alln_check_v1.py: FAILED before algebra, because
   digit-containing SymPy range names produced an empty tuple.
2. stage11r2b_zeroarc_alln_check.py: corrected independent jet names;
   exact symbolic-n reduction PASS. Later extended with the newly derived
   indicial sign and straight factor identities and output persistence;
   all three exact differences were zero. Full output is
   stage11r2b_zeroarc_alln_check.json.
3. stage11r2b_zeroarc_n2_direct.py: independent monomial Laplacian
   inverse and BOTH wall substitutions, with arbitrary successor Z;
   PASS. Complete output is stage11r2b_zeroarc_n2_direct.json.

These runs supplement the printed all-degree written proof. They neither
replace it nor verify the physical consumer. The original failed script
is preserved. No algebraic discrepancy was found. A later author audit
clarified the source-current quantifier: its A,Z must be taken from
the original COMPLEX field, while the scalar equation also applies to
arbitrary actual real projections. The formula did not change.

## Version status

FIRST_FORMULA.md is the initial compact derivation and paid/unpaid map.
WHOLE_ZERO_ARC_v1.md preserves the complete initial whole manuscript
before the finite-point indicial extension; it still contains one
typographical comma in the notation for leading sections.
WHOLE_ZERO_ARC_v2.md preserves the expanded indicial/whole-loop manuscript
before that source-current quantifier clarification. Its SHA256 is
8481897b989112035200b349d90edeaef8180bd5251b8bc268689550799d7a20.
WHOLE_ZERO_ARC.md is the current whole candidate, with exact source
currents, all-tower Taylor quotient, two-index physical consumer and
the flat-twist point extension and the whole-zero-loop energy consumer.
STATEMENT.md and PROOF.md are exact extracted current review objects;
their declarations and proof sections retain the whole manuscript's
equation numbering. They will be bound in NEW_OUTPUTS.sha256.
No author READY label grants native authorization; main alone controls
the later review queue.
