from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
groups={
 'MAIN005':(['results/frozen/MAIN_005/PERSONAL_CONFLUENCE_005.md','results/frozen/MAIN_005/RESULT_005.md','results/frozen/MAIN_005/STATUS_TABLE_005.md'],
 'The complete final 30013-byte proof was read untruncated in this R014 run after the earlier draft read. Result and scope table also read. Author work only; this receipt is not independent review.'),
 'P005':(['results/frozen/P_005/C003_C004_RECONSTRUCTION_005.md','results/frozen/P_005/FIRST_REPORT_005.md','results/frozen/P_005/REVIEW_SCOPE_005.md','results/frozen/P_005/RESULT_005.md'],
 'Complete reconstruction, frozen first report, review scope and result read in this R014 run. The execution failure was not silently converted into an earlier success.'),
 'P006':(['results/frozen/P_006/REPLAY_COMPLETION_006.md','results/frozen/P_006/RESULT_006.md'],
 'Complete 6649-byte execution-completion report and 2188-byte result read without truncation at the final coordinator read on 2026-10-20. Direct receipt metadata and all 32 predicate booleans inspected through a structured extraction. Large duplicate numeric/output and preservation arrays were not described as manually reread in full.'),
 'MAIN006':(['results/frozen/MAIN_006/FINAL_MATHEMATICAL_DISPOSITION_006.md','results/frozen/MAIN_006/RESULT_006.md'],
 'Complete final native main disposition and result read before this receipt. Main is the original author/controller, not a new nonauthor reviewer.')
}
assert hashlib.sha256((ROOT/'results/frozen/MAIN_005/PERSONAL_CONFLUENCE_005.md').read_bytes()).hexdigest()=='0127fd08ad9976c30f7086b7c015be5c027ca83e52e79b1e2c18be47bf5b642d'
assert hashlib.sha256((ROOT/'results/frozen/P_005/C003_C004_RECONSTRUCTION_005.md').read_bytes()).hexdigest()=='daaaa7060fba07150b24f007488a790bbb6fb9c4a1353193885b83a25c239af9'
assert hashlib.sha256((ROOT/'results/frozen/P_006/REPLAY_COMPLETION_006.md').read_bytes()).hexdigest()=='ce93cf0db8a3aef130bda1c533e88d5bbd8c99db889971070941f7a6d54ba4d2'
assert hashlib.sha256((ROOT/'results/frozen/MAIN_006/FINAL_MATHEMATICAL_DISPOSITION_006.md').read_bytes()).hexdigest()=='9b0d4fc37284a8fa756924a2f249c06954ad148fd0de485d8eefd94646438ccd','Read any final revision before recording'
assert hashlib.sha256((ROOT/'results/frozen/MAIN_006/RESULT_006.md').read_bytes()).hexdigest()=='b5ae04f45491dca38acb94c4518eb0863b86c39133b3ee921ca6bb428858dbbf','Read any final result revision before recording'
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'reader':'outer coordinator /root','not_independent_mathematical_acceptance':True,
 'exact_earlier_read_timestamps_not_invented':True,
 'groups':{k:{'scope':scope,'files':[{'path':n,'bytes':(ROOT/n).stat().st_size,'sha256':hashlib.sha256((ROOT/n).read_bytes()).hexdigest()} for n in paths]} for k,(paths,scope) in groups.items()}}
with (ROOT/'runtime/COORDINATOR_FINAL_READ_RECEIPT.json').open('x',encoding='utf-8') as f:
 json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print('Final read receipt saved after actual completed-body reads.')
