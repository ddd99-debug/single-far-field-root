# C090 nonlinear-budget reader binding

Reader: sub56. Execution backend: PHAROS. Administrative source binding only.

- Project-local read-only mirror: materials/rethlas-history-20261021/repository.git.
- Fixed commit: 5afeef3da02a27edf671e3b35f90083fd504ec03.
- Original prefix: research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_090/phase084/.
- C090_SUBMITTED_PROOF_REQ1.md is the exact git-show copy of SUBMITTED_PROOF_REQ1.md, 27317 bytes, 221 lines; SHA256 558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db.
- C090_req1.json is the exact git-show copy of req1.json; SHA256 fa23d4c8391c5f0e27354c393d9ca242912d43adb08f7d577ed7735bba889924.
- C090_REQUEST_PROOF.txt is jq -j '.proof' of the request. Direct cmp against the exact proof passed.
- C090_REQUEST_STATEMENT.txt is jq -j '.statement' of the request. Direct cmp against sub58's fixed C090__phase084__SUBMITTED_STATEMENT_REQ1.md passed.
- C090_RETURNED_STATEMENT.txt is jq -j '.statement' of the original C090__phase084__resp1_structured.json. Direct cmp against that same statement passed.
- Both decoded statements have SHA256 61e903e4884af125597a85ac680e3df560e716b2a5f7891143625d236032447b.
- Original return: correct, no critical errors or gaps. The original binding records completion at 2026-09-30 10:09:05 UTC and expressly no proof echo. No new verifier was called.

Personal reading: complete proof lines 1–200 and 201–221; complete final statement; complete original return and binding; complete ERRATA; complete ANALYSIS final RESULT (91 lines); complete PHYSICS REVIEW_FINAL_REQ1 (110 lines) and RESULT (17 lines). Original review files and their source manifest remain in subagents/sub58/review_binding/c089_c092/. This does not inherit sub58's proof reading: sub58 explicitly had not read this proof.

The current n27 source S/P hashes were recomputed and match the earlier whole-review card:

- S.md: 8ce5d5f7e3bbc74a957516b28ed564a81dc92e67d580dea4a5e48f194704cd44.
- P.md: 1546312b81e22938627cde4ab8e52e7def2407392a431f4cec9f090e6eb91449.

The new mathematical screen is control/launch-20261021/C_ACTUAL_NONLINEAR_SHAPE_BUDGET_SCREEN.md. Its new arguments are ADVICE_ONLY; this binding does not certify them. No mathematical computation, source-certificate replay, private-memory access, actor creation, fact submission, global-memory write, or external publication occurred.
