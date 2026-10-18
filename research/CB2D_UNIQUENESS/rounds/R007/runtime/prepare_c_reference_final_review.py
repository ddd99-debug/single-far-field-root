from pathlib import Path
import json,shutil,datetime
R=Path(__file__).resolve().parents[1];G=R/'native/C'
assert (R/'runtime/dispatches/C_002/COMPLETION.json').is_file()
assert (R/'runtime/dispatches/A_002/COMPLETION.json').is_file()
src=R/'results/frozen/A_002';dst=G/'input/frozen_A002_final';assert not dst.exists();shutil.copytree(src,dst)
old=R/'reviews/reference/frozen_v1';shutil.copytree(old,G/'input/earlier_A002_review_object')
shutil.copytree(R/'reviews/reference/author_final_delta',G/'input/A002_author_delta')
prompt='''# CB2D-R007 C: independent check of the final source theorem and its added proofs

Resume the same native C session, not a new main/problem/Goal. Same problem cb2d/CB2D-R001-20261016. Read AGENTS.md and input/RUN_CLOCK.json, initialize/read native memory, and preserve all C001/C002/first challenge artifacts. No nested model, extra role, other-workspace read, Goal/service/Git operation, physical matching or auxiliary incidence. HARD_END remains 2026-10-18T21:21:40.818543Z; soft handoff 2026-10-18T17:00:00Z is not a minimum. Use the authorized gpt-6-astra/ultra. A_002 has completed, so this review replaces its slot while B attacks the actual nonlinear endpoint system and main retains synthesis responsibility.

A now has a mature full-source theorem that was NOT supplied to your C002 challenge. Its exact final author file is input/frozen_A002_final/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md, SHA256 113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21, 36141 bytes. Verify first, then read in full. R1 is separately reviewing an earlier A002 snapshot. No R1 report or new author response is supplied to you. The earlier snapshot and exact author delta are supplied only to distinguish version scope, not as an accepted verdict. Freeze SOURCE_THEOREM_FIRST_REPORT_003.md and SHA256 before receiving any later author response or R1 finding.

Independently reconstruct the complete source-domain conclusion and all NEW final additions. This is not an audit of your own C001/C002 or your earlier erratum additions. It is also not a full M/N2 validation: the author explicitly excludes no actual mixed-arrival class.

Pay especially:
- The second proof using the original full E/J/log decomposition and U^ii=0. Are the expressions truly holomorphic on (D x C) union (C x D*) with the fixed original logs? Check the two Cauchy coefficient bounds on radii (r,R),(R,r), the geometric-mean estimate for every R, domain connectedness and actual matching. No arbitrary Cauchy datum, analytic inner wall, or zero-surface filling is allowed.
- The original endpoint proof, entire-coordinate growth and exact splitting on the REFINED coordinate cover. The sum alone descends to the total-log cover; keep opposite individual period changes and actual integers. Verify all complete source-face derivative jumps and physical-corner trace signs added in (1.3)-(1.4).
- The new actual-density recovery (2.5), its fixed-geometry backwards Volterra uniqueness, and why its input is not free or automatically analytic across the transverse source boundary. Preserve every regular source term, remote arc and endpoint.
- The new physical-sheet comparison (3.4). Do not impose the physical zero wall at a mixed sheet without the prescribed transport. Reconstruct what is true for all phases and for each actual integer.
- The entire two-wall transition K_f and the new reflection coupling K_barq=-K_q#. Derive it from conjugacy-compatible initial logs, exchanged coordinate covers and the full companion E^c, rather than pointwise conjugation at a mixed point. Determine any precise chart/path qualification needed.
- The rank/residual and full moving-endpoint statements, including zero q, both Q values zero, and all d/Delta-degenerate sectors. Check the inequality domains explicitly. No original-mu null claim may be inserted.

Use full bearing originals and verified-hash reuse of those read in your own earlier stages. Do not infer proof validity from A's ledger or a correct tag. Keep READ_LEDGER_003.json. Your task is to find the first real gap or give a narrowly scoped reconstruction, with mathematical reasoning and exact object/version binding. If you supply a new repair proof, freeze the original finding first and label your addition as author work; your own report cannot independently accept it.

Also give a nonleading route assessment grounded in this new input: what does this specific source theorem genuinely pay toward the original positive-mu witness, and what does it fail to pay? State whether its entire transition/reflection provides any concrete unused global constraint that main should test. Do not replace that assessment with 'need a new theorem', a new determinant, generic positivity or mere file completion. The goal remains full M/direct N2, and current local proofs do not settle it.

Save results/R007_C/SOURCE_THEOREM_FIRST_REPORT_003.md, SOURCE_THEOREM_FIRST_REPORT_003.sha256, SOURCE_THEOREM_FREEZE_003.json, REVIEW_SCOPE_003.md, RESULT_003.md, READ_LEDGER_003.json, STATE_DELTA_003.json, DEPENDENCY_GRAPH_003.mmd and CHECKSUMS_003.sha256. Old packets remain unmodified. Only scoped AUDIT_FINDING_ONLY is available if the source theorem passes; original R005 C scope, M/N2/X2/CB2D and corner/hidden-fluid coverage remain separate. No whole-problem verifier or Lean call without a complete original blueprint. Return a checkpoint, not the whole-round terminal decision.
'''
p=R/'input/prompts/C_REFERENCE_003.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
(R/'runtime/C_REFERENCE_FINAL_REVIEW_BINDING.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'author_final_sha256':'113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21','R1_report_or_author_response_supplied':False,'scope':'new final A002 object including added source proofs and reflection; not C own proofs, not full M/N2','capacity_replaces':'completed A_002'},indent=2)+'\n',encoding='utf-8')
print('C_REFERENCE_003 visible prompt saved and final author object bound.')
