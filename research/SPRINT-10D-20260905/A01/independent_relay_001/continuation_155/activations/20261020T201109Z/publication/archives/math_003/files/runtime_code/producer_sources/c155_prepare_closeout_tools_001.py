from pathlib import Path
import hashlib,json
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
R=A/'runtime';old=A.parents[2]/'continuation_154/activations/20261020T180002Z/runtime/read_final_native_state_001.py'
p=R/'read_final_native_state_001.py';assert not p.exists();p.write_text(old.read_text(encoding='utf8').replace('c154_readonly_final','c155_readonly_final'),encoding='utf8',newline='\n')
s=Path('G:/c154_finish_controls_001.py').read_text(encoding='utf8').replace('C154','C155').replace('c154','c155').replace('20261020T180002Z','20261020T201109Z')
s=s.replace('for name in ("NATIVE_REVIEW_LAUNCH_001.json", "NATIVE_REVIEW_LAUNCH_002.json"):\n        value = load(R / name)', 'for name in ("NATIVE_REVIEW_LAUNCH_001.json", "NATIVE_REVIEW_LAUNCH_002.json"):\n        if not (R / name).exists():\n            continue\n        value = load(R / name)')
s=s.replace('"general_A154": "UNPROVED"','"global_W_DC": "UNPROVED"')
s=s.replace('New explicitly realizable regional physical exclusions verified. Two substantive remaining-regime attacks retained with an unpaid weighted correlation estimate; scoped CHECKPOINT, no further dispatch.', 'New all-order actual-source bound and proper physical exclusion independently verified; full remaining two-wall correlated exponent is unpaid. Full target CHECKPOINT with limited success; no further dispatch.')
p=R/'finish_c155_controls_001.py';assert not p.exists();p.write_text(s,encoding='utf8',newline='\n')
archive=A/'publication/archive_nonmodel_002.py';s=archive.read_text(encoding='utf8');before=hashlib.sha256(archive.read_bytes()).hexdigest()
needle="    # Preserve the preceding exact readback only in a later snapshot/commit."
assert needle in s
extra="""    # C155 actual scoped approvals and exact local producer evidence.
    for name in ('SCOPED_APPROVAL_12_AUTHORITY.json','SCOPED_APPROVAL_18_AUTHORITY.json',
                 'CLOSEOUT_PREPARATION_BINDING.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    for name in ('native_review_stderr_001.txt',):
        p=RUN/'runtime'/name
        if p.exists():add('execution_errors/'+name,p)
"""
s=s.replace(needle,extra+needle);archive.write_text(s,encoding='utf8',newline='\n')
v={'no_model_or_goal_action':True,'only_activation_local_code_changed':True,'archive_before_sha256':before,'archive_after_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'prepared_scripts':[{ 'name':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}for p in (R/'read_final_native_state_001.py',R/'finish_c155_controls_001.py')]}
(R/'CLOSEOUT_PREPARATION_BINDING.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf8');print(json.dumps(v))
