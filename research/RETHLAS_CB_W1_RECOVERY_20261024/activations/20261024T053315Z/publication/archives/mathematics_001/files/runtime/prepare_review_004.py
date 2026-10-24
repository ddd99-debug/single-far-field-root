from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
A=Path(__file__).resolve().parents[1]
OLD=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
C157=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z')
O=A/'native/author_001/results/W1'; V=A/'native/verification'; P=A/'coordinator/review_packet_001'; F=V/'data/w1_frozen_packet_001'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert not P.exists() and not V.exists()
for role in ['author_001','history_001']:
 c=json.loads((A/'runtime'/role/'CLOSE.json').read_bytes())
 assert c['native_return_observed'] and c['native_exit']==0
src=Path('C:/Users/dell/src/Rethlas/agents/verification')
V.mkdir(parents=True)
for n in ['api','mcp','schemas','scripts','.agents','.codex']:
 if (src/n).exists():shutil.copytree(src/n,V/n,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for n in ['AGENTS.md','requirements.txt']:shutil.copyfile(src/n,V/n)
for n in ['memory','results','data']: (V/n).mkdir(exist_ok=True)
cfg=(V/'.codex/config.toml').read_text(encoding='utf8')
cfg=cfg.replace('C:/Users/dell/src/Rethlas/agents/verification/mcp/server.py',(V/'mcp/server.py').as_posix()).replace('C:/Users/dell/src/Rethlas/agents/verification/.codex',(V/'.codex').as_posix())
(V/'.codex/config.toml').write_text(cfg,encoding='utf8')
P.mkdir(parents=True); F.mkdir(parents=True)
rows=[]
def freeze(src,rel):
 b=src.read_bytes();q=F/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
 rows.append({'relative_path':str(rel).replace('\\','/'),'bytes':len(b),'sha256':sha(b),'original_path':str(src),'frozen_path':str(q)})
for p in sorted(O.rglob('*')):
 if p.is_file() and '__pycache__' not in p.parts:freeze(p,Path('author')/p.relative_to(O))
facts=json.loads((A/'native/author_001/input/QUEUE.json').read_bytes())
for x in facts:
 p=A/'native/author_001/input/public_corpus'/(x['sha256']+x['ext'])
 assert sha(p.read_bytes())==x['sha256']
 freeze(p,Path('dependencies')/p.name)
for p in sorted((A/'native/author_001/input/review_bindings').glob('*')):
 if p.is_file():freeze(p,Path('historical_review')/p.name)
freeze(A/'reading/HISTORICAL_REVIEW_BINDING.json','HISTORICAL_REVIEW_BINDING.json')
freeze(A/'native/author_001/results/staged_002/PREDECESSOR_READ_SCOPES.md','PREDECESSOR_READ_SCOPES.md')
freeze(A/'native/author_001/input/QUEUE.json','DEPENDENCY_FILE_INDEX.json')
statement=(O/'STATEMENT.md').read_bytes().decode('utf8')
proof=(O/'PROOF.md').read_bytes().decode('utf8')
guide='''

# Coordinator review scope and resolved evidence binding

This is the FIRST independent native review of the exact A/B/C candidate, not a review of optical algebra alone. No new result has an accepted verdict. Independently check the full macro-to-finite-n-to-positive-h existence chain, all original ac6 eligibility/source/root predicates, actual optical occupancy and Y+ estimate, and C's all-dual new-state prices with physical support/area and same-profile quantifiers. The author's old pending-binding sentences are frozen historical drafting state: the coordinator subsequently bound all eight named predecessors to exact originally submitted statement/proof bytes and actual historical returns. That resolves source identity only, not the new proof's correctness.

All frozen artifacts are under data/w1_frozen_packet_001/. Start with DEPENDENCY_FILE_INDEX.json and HISTORICAL_REVIEW_BINDING.json; author/DEPENDENCIES.json and PREDECESSOR_READ_SCOPES.md give consumption scopes. Personally read ac6 and a29 complete original statement/proof, and the exact statements, hypotheses and relevant proof sections of the other actually carrying predecessors. All complete originals are supplied under dependencies/ so no absent proof needs inference from a hash or verdict. Historical return files are under historical_review/. Read original physical problem and normalization, not summaries only. Use named accepted inputs only within exact scope; the literal a29 old-state conclusion cannot be applied unchanged to the new state.

The precise object is AC6_NEW_JOINT_W1_FIRST_OUTPUT. Old AC6_FROZEN_FIRST_OUTPUT P stays unproved and unrefuted. C must rebuild constants after this single new selection, not borrow old constants. No second state, W2 physical useful amplitude, invariant iteration, exact matching or general CB uniqueness is claimed. A/B can be mathematically correct while C fails; explicitly identify scopes in your actual response if a gap arises. Do not treat a source status label or author confidence as evidence. Do not modify frozen inputs. No subagents, recursive model calls, extra verifier, Goal, Pharos or Horizon. Use the existing native memory and write_verification_output tool. No private transcript is to be exported. A formalization claim is not requested.
'''
req={'statement':statement,'proof':proof+guide}
raw=(json.dumps(req,ensure_ascii=False,indent=2)+'\n').encode()
(P/'REQUEST.json').write_bytes(raw);(P/'SUBMITTED_STATEMENT.md').write_bytes(statement.encode());(P/'SUBMITTED_PROOF.md').write_bytes((proof+guide).encode())
save(P/'FILE_MANIFEST.json',{'at':now(),'files':rows})
save(P/'SUBMISSION_BINDING.json',{'at':now(),'request_sha256':sha(raw),'statement_utf8_sha256':sha(statement.encode()),'proof_utf8_sha256':sha((proof+guide).encode()),'author_statement_unchanged':True,'author_proof_prefix_unchanged':True,'appended':'coordinator exact review scope and complete resolved historical bindings','status':'FROZEN_NOT_DISPATCHED','model_requests':0})
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());K.update(status='REVIEW_READY',author_jobs_started=1,native_verification_calls=0,fixed_research_deadline=None,run_id=K['activation_id']);save(A/'RUN_CONTRACT.json',K)
save(A/'runtime/ROLE_REGISTRY.json',{'at':now(),'max_roles_including_root':3,'native_verifications_inflight':0,'roles':[{'role':'author','id':'author_001','state':'completed','owned_processes':[],'closure_evidence':'runtime/author_001/CLOSE.json'},{'role':'history_reader','id':'history_001','state':'completed','owned_processes':[],'closure_evidence':'runtime/history_001/CLOSE.json'}]})
# Reuse the previously exercised owned upstream-native adapter. No service/config change.
runner=(C157/'runtime/native_review_owned_001.py').read_text(encoding='utf8').replace('C157','W1').replace('c157_owned_guard','w1_owned_guard')
runner=runner.replace("D.mkdir()","D.mkdir()\n    K['native_verification_calls']=1;K['status']='REVIEW_IN_FLIGHT';save(A/'RUN_CONTRACT.json',K)")
(A/'runtime/native_review_owned_005.py').write_text(runner,encoding='utf8')
guard='''import ctypes\ndef process_time(pid):\n k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];h=k.OpenProcess(0x1000,False,pid)\n if not h:return None\n try:\n  a,b,c,d=[ctypes.c_uint64() for _ in range(4)]\n  k.GetProcessTimes.argtypes=[ctypes.c_void_p]+[ctypes.c_void_p]*4\n  return a.value if k.GetProcessTimes(h,*[ctypes.byref(x) for x in (a,b,c,d)]) else None\n finally:k.CloseHandle(h)\n'''
(A/'runtime/goal_resource_guard_003.py').write_text(guard,encoding='utf8')
G=A/'runtime/verifier_gate';G.mkdir()
bridge=(C157/'runtime/verifier_gate/native_cli_bridge.py').read_text(encoding='utf8').replace('896a0166b774037a','6257d9e8f63c0f2b').replace('c157_final_native_config_gate','w1_final_native_config_gate')
(G/'native_cli_bridge.py').write_text(bridge,encoding='utf8')
(G/'codex_controlled.cmd').write_text('@echo off\r\n"C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe" "'+str(G/'native_cli_bridge.py')+'" %*\r\n',encoding='utf8')
ro=(OLD/'runtime/read_protected_goals_012.py').read_text(encoding='utf8').replace('RETHLAS_CB_POST_PHAROS_20261024_20261024T035853Z',K['activation_id']).replace('post_pharos_readonly_closeout','w1_readonly_check')
(A/'runtime/read_protected_goals_006.py').write_text(ro,encoding='utf8')
print(json.dumps({'status':'FROZEN_NOT_DISPATCHED','files':len(rows),'request_sha256':sha(raw)}))
