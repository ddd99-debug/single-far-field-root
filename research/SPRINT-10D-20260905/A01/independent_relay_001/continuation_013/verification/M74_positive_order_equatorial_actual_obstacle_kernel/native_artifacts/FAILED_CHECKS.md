# Preserved unsuccessful checks and resolved objections

Run: 20260909T072120Z_1d2715097039

## 1. External reference retrieval

Recorded: 2026-09-09T07:27:05.710935+00:00

**type:** retrieval_attempts_not_mathematical_errors

**details**

- All four initial arXiv exact-reference searches returned nonmatching papers; full results preserved in retrieval/arxiv_initial.json.
- Corrected exact 2009 Rellich/corollary search also returned nonmatches; preserved separately.
- Web opens of Goettingen and CiteSeer PDFs returned Internal Error. Direct primary Goettingen PDF download subsequently succeeded.
- Direct Luke-Potthast CiteSeer retrieval failed with SSL unexpected EOF, preserved in retrieval/download_results.json. The submitted packet explicitly excludes this source from its mathematical premises.

**critical_errors**

None.

**gaps**

None.

## 2. Colton-Kress 2009 Theorem 2.4 and Simon boundary-proof display

Recorded: 2026-09-09T07:36:25.475279+00:00

**type:** resolved_source_caveats

**issues_in_sources_or_audit_not_in_submitted_proof**

- Colton-Kress's most general continuous-data uniqueness discussion defers a regularity bridge. This audit uses the stated standard energy-space exterior solution and smooth trace lifting, then boundary regularity; no inference from bare continuity is made.
- Simon's p.90 difference-quotient display suppresses coefficient-commutator terms and contains typographical omissions. The supporting audit retains them in the exact shifted-coefficient equation and bounds them by the preceding energy estimate. Root independently checked the second-order specialization and sign.

**resolution:** Both required mathematical results and their specializations are valid. These source-reading caveats are preserved but are not critical errors or gaps in the submitted proof.

**critical_errors**

None.

**gaps**

None.

## 3. Boundary-regularity retrieval

Recorded: 2026-09-09T07:37:00.458009+00:00

**type:** retrieval_limitation_not_false_theorem

**details**

- The exact arXiv query returned five related but nonmatching or context-incomplete statements; none was accepted from the extract alone. Raw results are preserved under regularity/arxiv_search_raw.json.
- Direct Hunter-note download failed with SSL EOF; its web view did not give the full higher-order proof at the inspected location. The complete relevant Simon proof was successfully retrieved and checked.

**critical_errors**

None.

**gaps**

None.

## 4. Audit-packet assembly, first attempt

Recorded: 2026-09-09T07:38:37.166970+00:00

**type:** artifact_assembly_error_not_mathematical_finding

**command:** C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/20260909T072120Z_1d2715097039/build_audit_packet.py

**exit_code:** 1

**exception:** KeyError: 'record'

**traceback_location:** build_audit_packet.py line 33, checking events for all_dependencies_resolved

**cause:** The native event stream includes some unwrapped records; the assembly program initially assumed every event had a record envelope.

**preserved_failed_source:** results/20260909T072120Z_1d2715097039/build_audit_packet.failed_v1.py

**repair:** Accept both native raw event records and memory_append envelopes when examining events.

**scope:** No proof finding or final-verdict change. The native verification.json had already been successfully written and schema-validated.

**critical_errors**

None.

**gaps**

None.

