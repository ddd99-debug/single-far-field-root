from pathlib import Path
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
old=A.parents[2]/'continuation_155/activations/20261020T201109Z/runtime'
src=(old/'bind_c155_native_001.py').read_text(encoding='utf8')
src=src.replace('continuation_155/activations/20261020T201109Z','continuation_156/activations/20261021T012247Z').replace('results/c155','results/c156')
start=src.index(' "accepted_if_correct":[')
end=src.index(' "HORIZON_LEAN_VERIFIED":False,',start)
src=src[:start]+''' "accepted_if_correct":json.loads((P/"REQUEST.json").read_bytes())["accepted_if_correct"],
 "not_accepted":json.loads((P/"REQUEST.json").read_bytes())["not_accepted"],
 "main_target":"A156 UNPROVED; mechanism CHECKPOINT only",
 "new_physical_exclusion":False,
'''+src[end:]
src=src.replace('"audit_remaining.py","audit_support.py"):',
    '"audit_remaining.py","audit_support.py","independent_exact_checks.json","reference_search_attempts.json","reference_checks.json"):')
dest=A/'runtime/bind_c156_native_001.py';assert not dest.exists();dest.write_text(src,encoding='utf8',newline='\n')
src=(old/'read_final_native_state_001.py').read_text(encoding='utf8').replace('c155_readonly_final','c156_readonly_final')
dest=A/'runtime/read_final_native_state_001.py';assert not dest.exists();dest.write_text(src,encoding='utf8',newline='\n')
print('Prepared exact-result binder and final read-only client; no model call, no status mutation.')
