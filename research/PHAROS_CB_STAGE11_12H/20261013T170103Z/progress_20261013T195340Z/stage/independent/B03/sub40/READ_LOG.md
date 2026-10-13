# sub40 read log

All paths below are relative to the project cb-uniqueness-20261010t153933z unless absolute. SHA-256 is recorded for exact mathematical inputs; a complete-read mark is added only after untruncated reading.

- Complete: stages/20261013T170103Z/control/B03_NONAUTHOR_QUESTION.md.
- Complete: PROBLEM.md and OPERATOR.md. Their old historical stage notices do not replace this specific single bounded assignment.
- Complete: stages/20261013T170103Z/authors/B/round03/STATEMENT.md; SHA-256 affb89d5b195ade4d2d6dfde9368f0dd0192081d76ce529fec89ff7b9fe5ab4b.
- In progress: stages/20261013T170103Z/authors/B/round03/PROOF.md; SHA-256 8ba1b9eb5542b32113fb0412fa2abb85c3eb9425e4aad7ff403343cc72085f74. Exact file has 992 lines. Bounded untruncated read so far: lines 1–225.
- Complete: stages/20261013T170103Z/authors/B/round03/DEPENDENCIES.md; SHA-256 27c0e758e337af9f05abc6f6528d852c83171f72ab1e6c42282ca0ba5ff278c1.
- Complete: stages/20261013T170103Z/authors/B/round03/SOURCE_LEDGER.json; SHA-256 e169185ea3b2630f11b5a2483fca91fd2bf2f9e0e96d2319645d289cae4cab12.

Native attempt: fact_get(e134fee5ad2d6fa8, project=cb-uniqueness-20261010t153933z, with_proof=true), returned isError=true and `Error executing tool fact_get`; no proof retrieved and no repeated failing call.

## Complete read and exact dependency binding

The complete frozen B03 proof was subsequently read without truncation in the consecutive ranges 1–225, 226–520, 521–780, and 781–992. Its full 992 lines, including every section of both Parts, have now been read. Its actual size is 44817 bytes; STATEMENT.md is 3615 bytes. The exact assignment SHA-256 is acb79a468a2ecc8d7e1d69d23bb2b3e7563d6777629d269fec3184297035a860.

After the single failed native call, the following CURRENT ACTUAL FACT-GRAPH FILES were read in their entirety, including their statements and complete carrying proofs:

| Actual graph file | Consecutive untruncated ranges | SHA-256 |
| --- | --- | --- |
| fact_graph/facts/e134fee5ad2d6fa8.md | 1–245, 246–470, 471–661 | a197d9f702c8b3fd7c5886f801aa7c6ba7aab93f4d089d6cbfcce64b8b48ec05 |
| fact_graph/facts/2c98210dc59fde04.md | 1–270, 271–555, 556–878 | 60ab6762456a3b3a2242c3d5804d74dcaa866a502fbd3d5e8759244601886bf3 |
| fact_graph/facts/352e15c5acb74e86.md | 1–310, 311–600, 601–889 | 7c1e2bf1dc5e14fc5bffd9c98a3f58e79b5a8970510a7c2923ebf0c5a9cf214e |
| fact_graph/facts/5c672a0e2a039ba2.md | 1–310, 311–600, 601–884 | 4b500b532b527c4af7141cb7c25982d77143dd7ac505c86a82feceded8671c7e |

The graph front matter supplies the fact identities/predecessors. Historical AUTHOR_UNVERIFIED text retained inside old submitted bodies is not a new status judgment and does not convert B03 into an accepted fact.

The following author-listed caches were hashed and their complete mathematical bodies were compared by diff against the graph bodies just read. The three S/P caches differ only by wrapper heading case and the graph's extra terminal separator blank line. The two round02 caches differ only by the missing terminal LF. No mathematical text differs:

- stages/20261013T170103Z/materials/ACCEPTED_e134fee5ad2d6fa8_S_P.md: 37687c5d8af32eedf7f6d68806be5f973d319743df2a6aad58b35e290788ea89.
- stages/20261013T170103Z/materials/ACCEPTED_2c98210dc59fde04_S_P.md: caccc2333e7f40f599199a8b8c8226f7d1b96ebac995a5d142f4d4950926d4a2.
- stages/20261013T170103Z/materials/ACCEPTED_5c672a0e2a039ba2_S_P.md: 5e86eaf49f5aebe3faa89dcf1b836ba8791ecfe5d60c43f7bab76b517932ff1b.
- stages/20261013T170103Z/authors/B/round02/ACCEPTED_STATEMENT.md: f2a07dbab5b9d07249d0e720cd77583178ad1345d7ce6ac3296a7e49df180206.
- stages/20261013T170103Z/authors/B/round02/ACCEPTED_PROOF.md: 9a00c8722b178415926bb21d979145f069f26863057eef2c4f9e34bdbda6ebe1.

A formatting peek at baseline/native/e134fee5ad2d6fa8.json encountered a one-line serialized full response and was display-truncated; it is NOT counted as a full independent baseline read. No mathematical reliance is placed on that peek. The complete untruncated actual-graph reading and body comparisons above are the fallback evidence.

No round02 unverified delayed-Q3 draft, other independent review, native verdict on B03, or historical computation output has been used as a premise. The historical computation values in B03 Part II §7 were checked against the proved rational formula only; their execution provenance was not independently audited or counted as proof.

## Completion integrity

At 2026-10-13T19:32:11Z, all four frozen B03 source files were rehashed. Their hashes remained exactly those recorded above. All four audit artifacts were confirmed present under independent/B03/sub40. The final report includes independent compact complete reference-state formulas (R1)–(R7), the all-origin coefficient derivation, and the full variable-coefficient filtration argument (J1)–(J8). No author source was changed. No mathematical section of B03 remains unchecked; the expressly uncredited historical computation provenance is not a proof dependency.
