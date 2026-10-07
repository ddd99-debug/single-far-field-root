# Reproduction and exact scope
All statements/proofs in actual requests are UTF-8 strings written with Python write_bytes. Do not rebuild over frozen submitted files.
- Req1 binds S.md/P.md, response resp1; BIND1 checks exact strings and both returned representations.
- Req2b binds S2.md/P2b.md, response resp2; BIND2 preserves its actual wrong0/1 result.
- Req3c binds S3.md/P3c.md, response resp3; BIND3 checks the complete repaired statement/proof and both representations.
The save1/2/3 scripts contain the complete actual response objects and the deterministic assertions. Inspect or adapt them read-only rather than overwriting frozen response files.
- prove.py assembled complete phase020 P2 plus K. The earlier full certificate is included as proof evidence; no new author numerical computation is claimed. The actual req1 independent verifier reports its own replay.
- global.py/packg.py materialized the failed standalone endpoint packet; translate.py/packt.py materialized unsubmitted stronger drafts; repair.py inserted the exact missing premise and produced the actual req3c packet.
- D.md contains exact symbolic downstream tests; it is outside the accepted candidates.
- Primary retrieval/extraction records and PDFs are local. LIT.md names which proofs were read, what was not imported, and how the actual physical test differs.
- All unchanged phase020 files from the phase-start inventory are checked by close.py; older files were not written.
No software was installed. The existing Python and Poppler were used. No Lean/Horizon build, new formal proof, original target completion or final nonauthor audit is asserted.
