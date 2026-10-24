from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil,importlib.util,subprocess
ROOT=Path(__file__).resolve().parent
OLD=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
A=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_W1_RECOVERY_20261024/activations/20261024T053315Z')
assert not A.exists(),'Existing activation: inspect; do not overwrite'
s=importlib.util.spec_from_file_location('prior_channel',OLD/'publication/archive_post_pharos_001.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
m.ch.OP=ROOT/'guard_http';m.ch.OP.mkdir(exist_ok=True);m.ch.WRITE=False
branch='author/rethlas-cb-w1-recovery-20261024'
assert m.remote_ref(branch) is None,'Existing recovery branch: inspect before action'
pr=m.ch.api('pulls/91');assert pr['base']['repo']['private'] is True
guard={'at':datetime.now(timezone.utc).isoformat(),'local':m.repo_local(),'main':m.remote_ref('main')['object']['sha'],'pr91_head':pr['head']['sha'],'new_branch':branch,'new_branch_absent':True}
for p in ['input','runtime','reading','lineage','math','publication','terminal','native']: (A/p).mkdir(parents=True,exist_ok=True)
def sv(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
checks=[]
for line in (ROOT/'input/CHECKSUMS.sha256').read_text().splitlines():
 h,n=line.split(None,1);n=n.strip();b=(ROOT/'input'/n).read_bytes();assert hashlib.sha256(b).hexdigest()==h;checks.append({'path':n,'sha256':h,'bytes':len(b),'match':True})
for p in (ROOT/'input').iterdir():shutil.copyfile(p,A/'input'/p.name)
shutil.copyfile(ROOT/'INPUT_BINDING.json',A/'input/INPUT_BINDING.json')
sv(A/'input/CHECKSUM_VERIFICATION.json',{'all_match':True,'files':checks})
(A/'input/USER_ACTIVATION.txt').write_text('接续 `RETHLAS_CB_POST_PHAROS_20261024`。读取并执行仓库固定提交 `844cf22cb339ee5695d5f37b89a066a682870d58` 中的 `prompts/RETHLAS_CB_W1_RECOVERY_20261024/TASK.md` 及其引用附件。\\\n按新的 `READING_AMENDMENT.md` 替换旧的全量阅读前置门槛；继承已有底账、23 份阅读回执及未读游标。完整读清本轮承重依赖后，实际开展 W1 恢复研究，同时推进历史补读。严格区分新的联合初始化与旧冻结状态，并按实际证明范围收束。',encoding='utf8')
sv(A/'runtime/START_GUARD.json',guard)
sv(A/'RUN_CONTRACT.json',{'task_id':'RETHLAS_CB_W1_RECOVERY_20261024','activation_id':'RETHLAS_CB_W1_RECOVERY_20261024_20261024T053315Z','T0':'2026-10-24T05:33:15Z','fixed_deadline':None,'persistent_goal':False,'task_commit':'844cf22cb339ee5695d5f37b89a066a682870d58','source_commit':'4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f','base':'c207ee8e8d811b3f01bd59aea960ed97370ef84d','branch':branch,'max_roles':3,'max_native':1,'max_author_jobs':4,'max_native_calls':2,'status':'INPUT_READY','new_joint_selections_max':1,'author_jobs_started':0,'native_verification_calls':0,'old_goals_readonly':True,'autocontinuation':False})
sv(A/'reading/INHERITED_LEDGER.json',{'prior_activation':str(OLD),'fixed_math_commit':'137322ff935e40306dcc131da9c4b03d83ed428c','prior_receipt_commit':'c207ee8e8d811b3f01bd59aea960ed97370ef84d','files':[{'path':n,'sha256':hashlib.sha256((OLD/'reading'/n).read_bytes()).hexdigest(),'bytes':(OLD/'reading'/n).stat().st_size} for n in ['READ_RECEIPTS.jsonl','READ_MANIFEST.jsonl','REMAINING_UNIQUE_CONTENT.json','HISTORICAL_FACT_LOCATOR.json','HISTORICAL_RUN_LOCATOR.json','PUBLIC_LOG_SECTION_INDEX.jsonl.gz']],'inherited_complete_unique':23,'history_complete':False,'new_gate':'DIRECT_DEPENDENCIES_NOT_GLOBAL_HISTORY'})
allq=json.loads((OLD/'reading/UNIQUE_CONTENT_INITIAL.json').read_bytes());facts=json.loads((OLD/'reading/HISTORICAL_FACT_LOCATOR.json').read_bytes());qmap={x['sha256']:x for x in allq}
ids=['ac6edaca56e3ddfa','a29d2dae13ff679c','9c6765dbbdd8695f','edce6d1507222d53','affc6ad13adab66d','3079f11ab880c409','be009316fe50f7a8','91c17995419db195']
core=[]
for fid in ids:
 rows=[x for x in facts if x['path'].endswith('/'+fid+'.md') and x['dimension']==3];assert rows,fid
 sha=rows[0]['sha256'];core.append({**qmap[sha],'fact_id':fid})
extra=['bd63be8abc13b219e4eb0982ebc9d97ffadffa244d7669f305a1517a72800b96','43eb7aa5e00f927f281054d9921ce36410feef115122935cb885cf003d3dba84','93b8af730d0b97cf07472300b1a5d033378ed52310e8a092bd52904d6f099660','0415ffb1556db288085288826934652dd63072cee834715eeb9a00fc03648e6c']
for sha in extra:core.append(qmap[sha])
# The original 3D problem already read in the previous activation.
problem=next(x for x in allq if x['sha256'].startswith('5fac288'))
core.append(problem)
def stage(w,items):
 (w/'input/public_corpus').mkdir(parents=True);(w/'results/staged_002').mkdir(parents=True)
 for x in items:
  src=next((OLD/'native'/r/'input/public_corpus'/(x['sha256']+x['ext'])for r in ['reader_A','reader_B']if(OLD/'native'/r/'input/public_corpus'/(x['sha256']+x['ext'])).is_file()),None)
  assert src is not None,x['sha256'];b=src.read_bytes();assert hashlib.sha256(b).hexdigest()==x['sha256']
  (w/'input/public_corpus'/src.name).write_bytes(b)
 sv(w/'input/QUEUE.json',items)
 shutil.copyfile(OLD/'native/reader_A/read_staged.py',w/'read_staged.py')
 for name in ['AGENTS.md'] :shutil.copyfile(OLD/'native/reader_A'/name,w/name)
 shutil.copytree(OLD/'native/reader_A/mcp',w/'mcp',ignore=shutil.ignore_patterns('__pycache__'))
 (w/'.codex').mkdir()
 cfg=(OLD/'native/reader_A/.codex/config.toml').read_text().replace(str(OLD/'native/reader_A').replace('\\','/'),str(w).replace('\\','/'))
 (w/'.codex/config.toml').write_text(cfg,encoding='utf8')
 for name in ['TASK.md','READING_AMENDMENT.md','MATHEMATICAL_TARGET.md','EXECUTION_CONTRACT.md','SOURCE_LOCK.json']:shutil.copyfile(A/'input'/name,w/'input'/name)
 (w/'data').mkdir();(w/'data/W1.md').write_bytes((A/'input/MATHEMATICAL_TARGET.md').read_bytes())
stage(A/'native/author_001',core)
# Finite archive-only batch: resume exact 4137 cursor, plus one prior dependency statement.
hist_ids=['4137c40c3effdb9e']
hist=[]
for fid in hist_ids:
 x=next(x for x in facts if x['path'].endswith('/'+fid+'.md')and x['dimension']==3);hist.append({**qmap[x['sha256']],'fact_id':fid})
stage(A/'native/history_001',hist)
sv(A/'reading/DIRECT_SOURCE_BINDING.json',core)
sv(A/'reading/HISTORY_BATCH_001.json',hist)
runner=(OLD/'runtime/native_reader_staged_008.py').read_text().replace("assert role in ['reader_A','reader_B']","assert role in ['author_001','author_002','author_003','author_004','history_001','history_002','history_003']").replace("(role+'_staged_002')","role").replace('rh_post_pharos_finite_reader','rh_w1_finite_role')
(A/'runtime/native_role_001.py').write_text(runner,encoding='utf8')
print(json.dumps({'activation':str(A),'guard':guard,'core':[{'id':x.get('fact_id'),'sha':x['sha256'],'bytes':x['bytes']}for x in core],'history_bytes':sum(x['bytes']for x in hist)}))
