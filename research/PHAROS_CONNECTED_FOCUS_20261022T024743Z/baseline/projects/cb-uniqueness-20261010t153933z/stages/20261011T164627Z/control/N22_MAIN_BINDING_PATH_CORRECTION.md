# Transparent correction of the N22 graph-copy pathname check

Fact d3f5f9ce49d040a2; same original stage04. No submission, repair,
graph mutation or mathematical revision was made.

The initial main audit at2026-10-11T19:07:16.304169UTC successfully checked
native acceptance, exact statement/proof, predecessors/glossary/references,
actual graph content, frozen proof identity, actual terminal report, and
the complete203452-byte log. Its sole false field was actual_graph_copy.

Cause: the checker enumerated a.glob('*GRAPH*') in results/max/round22.
The real author graph copy is named ACTUAL_NATIVE_FACT.md. The empty
filename match was recorded as false; there was no observed byte mismatch.
Main then inspected the actual directory and compared the exact path directly.
It equals fact_graph/facts/d3f5f9ce49d040a2.md byte for byte, SHA256
57cbc8c272c4508db9d3a7b055329909f09898ded5340395fe0168775730d443.

The live FACT_BINDING_d3f5f9ce49d040a2_MAIN.json was corrected before the
operator's19:10 relay, with the exact path and a bookkeeping_correction field.
Its all_checks_pass is true. The operator had already frozen the earlier
19:07 live audit; that historical published snapshot is valid evidence of
the initial checker outcome and must remain untouched. This separate file
explains the transition instead of representing the initial audit as passing.
No accepted proof/log/graph or older frozen evidence was overwritten.

The tool transcript contains the initial full audit and subsequent ALL_PASS
readback. Ops also independently compared the real copy at19:05. Main's
correction is based on its own direct byte comparison, not that assertion.
Publication retry of the same commit after network EOF is an ops transport
event, not a new mathematical verdict or permission for another fact call.
