from pathlib import Path
import json, hashlib
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_113");P=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T018")
receipt=json.loads("{\"schema\":\"c113-supported-desktop-completion-v1\",\"observed_utc\":\"2026-10-05 06:25:38 UTC\",\"native_thread_id\":\"01a0fb2c-a632-7ac3-bb69-45d6ec7d9611\",\"actual_turn_id\":\"01a10a5d-3233-75c3-bdea-3d92b58a64df\",\"actual_turn_status\":\"completed\",\"native_thread_status\":{\"type\":\"idle\"},\"latest_turn\":{\"id\":\"01a10a5d-3233-75c3-bdea-3d92b58a64df\",\"status\":\"completed\",\"error\":null,\"startedAt\":1791175242,\"completedAt\":1791181097,\"durationMs\":5854833},\"cursor\":\"4e037ffe-5d57-44b3-af10-b2dee5778c52:89\",\"source\":\"mcp__codex_app__wait_threads supported compact snapshot\",\"mathematical_verdict_from_process_status\":false}")
for kind,roles in [('AUTHOR',('A','B','C')),('REVIEW',('R1','R2'))]:
    for role in roles:
        data=json.loads((P/'execution001'/f'{kind}_{role}_CLOSE_ACTUAL.json').read_bytes())
        assert 'completed' in data['actual_return']['previous_status'],(kind,role)
def save(path,data):
    assert not path.exists(),str(path)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
save(A/'runtime/SUPPORTED_APP_COMPLETION.json',receipt)
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json',{**receipt,'all_C113_owned_roles_closed':True,'authors_returned_closed':3,'reviewers_returned_closed':2,'owned_pending':0,'service_calls':0,'hidden_global_queue':'UNKNOWN'})
save(A/'runtime/native_execution_001/MATH_TURN_COMPLETED_FROM_SUPPORTED_APP.json',receipt)
print(json.dumps({'actual_turn_status':receipt['actual_turn_status'],'all_owned_roles_closed':5,'receipt_written':True}))

