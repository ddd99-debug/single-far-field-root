# Genuine verification history

All four exact requests used the native verify_proof_service endpoint
http://127.0.0.1:8092/verify with timeout 3600 seconds, serially, requesting
gpt-6-astra / local ultra. Effective backend routing remains UNVERIFIED.

| Request | Completed local handle | Run ID | Actual outcome and scope |
|---|---|---|---|
| 001 | functions cell14 | 20260908T052746Z_db75b1647b3f | correct, zero errors/gaps; frozen B chain and purity |
| 002 | functions cell24 | 20260908T054704Z_31ef983d8735 | correct, zero errors/gaps; complete chain plus A items1–4 |
| 003 | functions cell33 | 20260908T060321Z_c8791c7a6afc | wrong, 1 critical error, 0 gaps; enlarged item5 chain |
| 004 | functions cell40 | 20260908T062227Z_c8791c7a6afc | correct, zero errors/gaps; entire repaired item1–5 chain |

Request003 was genuinely rejected. The final paragraph said all physical
fields used in the test were outgoing, which is false for item5 total fields
containing the incident wave. The report found no other errors or gaps.
The repair distinguishes outgoing scattered/correction fields from total
fields equal to prescribed incidence plus outgoing scattered remainder.
The exact diff is verification/run004/repair.diff. Request004 rechecked the
entire repaired chain, not merely the changed sentence. No failure was erased.

Exact requests and raw tool responses are under audit/ for request001 and
verification/run002/, run003/, run004/ for the later requests. Source freezes,
standalone statement/proof snapshots and the actual rejected proof remain
preserved. The raw reports are also in append-only memory verification_reports.

No request is live. All accepted outcomes are scoped author-side evidence,
not terminal A/B certification or authorization for original blueprint_verified.md.
