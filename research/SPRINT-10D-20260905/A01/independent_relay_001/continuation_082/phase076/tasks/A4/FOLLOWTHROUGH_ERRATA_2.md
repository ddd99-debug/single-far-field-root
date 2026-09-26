# Follow-through scope erratum

Terminal verdict: CHECKPOINT.

Independent R_GEOMETRY identified a missing hypothesis in the application paragraph after Section 2 of FOLLOWTHROUGH.md. The Boolean reweighting theorem allows arbitrary bounded global components of U2 in G2. Erasing a component in E may remove part of E from the candidate exterior. The earlier exposed-collar preservation theorem requires E subset G_A, so the application was overbroad.

FOLLOWTHROUGH_REPAIRED.md keeps the Boolean theorem unchanged and states the required extra hypothesis explicitly. It also proves a sufficient checkable condition: every erased component lies in Omega2=G2 minus closure(E). Then K0 is disjoint from E and the theorem's exact exterior identity G_A=R3 minus K0 guarantees E preservation. Only under that condition (or direct E preservation) is the prior exposed-collar obstruction applied.

Both the earlier theorem-summary sentence and the subsequent application paragraph were qualified. No new mechanism was introduced, and the full-mixture, endpoint-recombination, and hidden-pocket proofs were not changed. The frozen FOLLOWTHROUGH.md, its earlier result and bindings/checksums remain byte-identical. This is a mathematical scope correction, not a runtime issue or service rejection. No verifier, descendant, or new computational experiment was run.

The exact reviewer message was: "Section2 theorem permits ANY bounded global V_i in G2, but its final sentence says erasing a set containing A4 exposed-wall collar is automatically forbidden by repaired preservation. A4 requires E⊂G_A, which need not follow if additional erased components lie in E rather than Omega2. Please qualify that sentence: all erased components lie in Omega2 (or explicitly E remains in G_A). Main Boolean theorem itself checks."

The original problem remains UNRESOLVED. The first open arrow remains a spatial complete-component switch with an entire new smooth zero wall and true hidden-pocket Cauchy matching.

## Second independent wording correction

R_GEOMETRY further observed that Section 3's phrase "U1-U2, not zero" literally asserts nonvanishing in every hidden pocket. That is unsupported and would exclude the equal-field exception correctly retained in Section 6. FOLLOWTHROUGH_REPAIRED_2.md changes it to "not automatically zero" and explicitly says the difference may vanish if the actual branches agree. Neither equality nor nonvanishing is inferred from the far-field data. The component identity and constant-mixture proof are unchanged.

The first repaired FOLLOWTHROUGH_REPAIRED.md is preserved at its exact hash 3afcd1ff46405c19f0ffab2a8f7ac949e589503f7083d18812e8f0a9bb4b5e7f. The CURRENT carrying version is FOLLOWTHROUGH_REPAIRED_2.md. This second repair adds no mechanism, verifier call, descendant, or computation.
