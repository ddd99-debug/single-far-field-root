"""Existing approved private publication GET flow only; no remote mutation."""
from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json
A=Path(__file__).resolve().parents[1];R=A.parent;H=A/'runtime/publication';H.mkdir()
spec=importlib.util.spec_from_file_location('prior',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
p.BASE='eac923c9d14d15485c5b3537ae128502d3cd7ca2';p.OP=H/'snapshot_get_only';p.OP.mkdir()
pr,_=p.api('pulls/91');issue,_=p.api('issues/89');comments=p.comments()
head=p.git('ls-remote','origin','refs/heads/'+p.BRANCH).decode().split()[0]
p.need(head==p.BASE,'Actual increment exists; read before launching')
p.check_pr(pr,head);p.need(pr['head']['repo']['private'] is True,'Privacy changed')
snapshot={'pr':pr,'issue':issue,'comments':comments,'local_head':p.git('rev-parse','HEAD').decode().strip(),'index_path':str(p.REPO/'.git/index'),'local_index_sha256':p.sha((p.REPO/'.git/index').read_bytes())}
p.save(H/'SNAPSHOT.json',snapshot);(H/'LOCAL_STATUS.z').write_bytes(p.git('status','--porcelain=v1','-z'))
p.save(H/'PR_TITLE.txt.json',{'title':pr['title']})
(H/'PR_TITLE.txt').write_text(pr['title']+'\n',encoding='utf-8')
receipt={'observed_utc':p.now(),'actual_remote_head':head,'baseline':p.BASE,'increment':False,'private':True,'draft_open_unmerged':True,'Issue89_state':issue['state'],'comments':len(comments),'latest_comment_id':comments[-1]['id'] if comments else None,'remote_writes':0,'snapshot_sha256':p.sha((H/'SNAPSHOT.json').read_bytes())}
p.save(H/'SNAPSHOT_RECEIPT.json',receipt);print(json.dumps(receipt))
