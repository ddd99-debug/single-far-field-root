from pathlib import Path
import json,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];S=R/'native/R1/results/R007_R1';F=R/'reviews/reference/R1_first'
assert (S/'FIRST_REPORT_FREEZE_002.json').is_file();assert not F.exists();F.mkdir(parents=True)
names=['FIRST_REPORT_002.md','FIRST_REPORT_002.sha256','FIRST_REPORT_FREEZE_002.json','READ_LEDGER_002.json'];rows=[]
for name in names:
    b=(S/name).read_bytes();(F/name).write_bytes(b);rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
assert rows[0]['sha256']=='d24c88748fe0754c781dcdc5558c07fa376d9334927cc062fa0848619b02c1da'
(F/'FROZEN_MANIFEST.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'author_response_supplied_before_freeze':False,'later_author_A002_additions_reviewed':False},indent=2)+'\n',encoding='utf-8')
shutil.copytree(F,R/'native/A/input/inbox/R1_REFERENCE_FIRST')
shutil.copytree(R/'reviews/reference/author_final_delta',R/'native/A/input/inbox/A002_VERSION_DELTA')
prompt='''# CB2D-R007 A: bounded response to frozen source review, preserve all versions

Resume the same native A session/problem cb2d/CB2D-R001-20261016. Read AGENTS.md and input/RUN_CLOCK.json; initialize/read native memory and append the actual response. No new model, agent, Goal, service, Git operation or physical experiment. The same HARD_END is 2026-10-18T21:21:40.818543Z; this bounded response can finish as soon as complete. Do not use time or tokens for their own sake.

The first independent R1 source review is now frozen and supplied in input/inbox/R1_REFERENCE_FIRST. Its FIRST_REPORT_002.md SHA256 is d24c88748fe0754c781dcdc5558c07fa376d9334927cc062fa0848619b02c1da. Read it fully and verify the binding. It reviewed ONLY A002 snapshot d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc (28087 bytes), not your later final source proof 113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21 (36141 bytes). Their exact saved delta is also supplied. A separate C review of your final version is underway; no C verdict is supplied or assumed.

The source theorem proofs passed within the stated scope. The explicit issue is the quotient in (1.2) at Q_q=Q_barq=0. Give a precise corrected statement in a NEW addendum: keep the unconditional reverse-triangle inequality, specify where division by |Q_q|+|Q_barq| is legal, retain the q!=0 qualifier on determinant implications, and retain all zero and rank-degenerate cases without a mu-null assertion. Check the reviewer's diagnosis rather than simply agree. Do not change or overwrite A001, A002, their ledgers, checksums, frozen manifests or any prior file.

Write results/R007_A/A003_REVIEW_RESPONSE.md and A003_QUALIFIED_COMPARISON_ADDENDUM.md, plus RESULT_003.md, READ_LEDGER_003.json, STATE_DELTA_003.json and CHECKSUMS_003.sha256. State precisely which earlier source theorem claims are independently checked, which later Hartogs/density/reflection additions remain outside that first review, and that this response does not independently accept its own correction or the new additions. No new source exclusion is to be asserted. Preserve the actual first-report and response chronology, and do not backfill an earlier acceptance.

This is a local review response while B/main continue the full M/N2 task. It is not a terminal round decision or a reason for the whole round to stop. No whole-problem verifier or Lean submission is warranted.
'''
p=R/'input/prompts/A_RESPONSE_003.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
print('R1 first report frozen; A_RESPONSE_003 exact visible prompt saved.')
