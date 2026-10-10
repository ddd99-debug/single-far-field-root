from pathlib import Path
from datetime import datetime,timezone
import hashlib,importlib.util,json
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001');H=R/'continuation_133/CB_DEGREE2_LAST_TRIAL_01/runtime/publication'
spec=importlib.util.spec_from_file_location('existing_private_get_guard',R/'.runtime/c064_publication_001/publish_c064.py');p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
assert not (H/'SNAPSHOT.json').exists();op=H/('operation_snapshot_'+p.now().replace(':','').replace('.',''));op.mkdir();p.OP=op;p.WRITE=False
base='9d314eaa2a617f41d75278fb2b4f30fbf5445e2f';author='609bc2a1521f1570cff4396a03b8b1db42061381';archive='archive/a01-cb-degree2-last-trial-01-20261010'
pr,_=p.api('pulls/91');p.check_pr(pr,author);issue,_=p.api('issues/89');comments=p.comments()
first={'pr':pr,'issue':issue,'comments':comments}
pr2,_=p.api('pulls/91');p.check_pr(pr2,author);issue2,_=p.api('issues/89');cs2=p.comments();p.guards_match(first,pr2,issue2,cs2)
assert pr2['head']['repo']['private'] is True
refs=p.git('ls-remote','origin','refs/heads/'+p.BRANCH,'refs/heads/archive/a01-cb-compact-feasibility-01-20261008','refs/heads/'+archive).decode().splitlines()
assert any(x.startswith(base+'\t') for x in refs) and any(x.startswith(author+'\t') for x in refs)
assert not any(x.endswith('refs/heads/'+archive) for x in refs)
head=p.git('rev-parse','HEAD').decode().strip();index_path=p.git('rev-parse','--path-format=absolute','--git-path','index').decode().strip();idx=p.sha(Path(index_path).read_bytes())
assert head=='006686eddaa0575e1fe113c3b28612000d0020ee' and idx=='df2c3183d3377a850d1c32ee3852552597572448d9ec554a0f759e177da0fc12'
assert p.sha((p.REPO/p.POLICY).read_bytes())==p.POLICY_SHA and p.sha(p.EXCLUSIONS.read_bytes())==p.EXCLUSIONS_SHA
snap={'pr':pr2,'issue':issue2,'comments':cs2,'local_head':head,'index_path':index_path,'local_index_sha256':idx,'original_author_head':author,'mathematical_baseline':base,'archive_ref':archive,'classification':'Private additive sibling archive; no author rewrite; no PR write; stable across two complete reads'}
p.save(H/'SNAPSHOT.json',snap);(H/'LOCAL_STATUS.z').write_bytes(p.git('status','--porcelain=v1','-z'))
receipt={'stage':'CB-DEGREE2-LAST-TRIAL-01','observed_utc':p.now(),'actual_original_author_head':author,'mathematical_baseline':base,'new_archive_ref':archive,'new_archive_ref_absent':True,'author_increment':False,'fixed_math_ref_matches':True,'private':True,'PR91_draft_open_unmerged':True,'PR91_head_title_body_untouched':True,'Issue89_state':issue2['state'],'latest_comment_id':max(c['id'] for c in cs2),'remote_writes':0,'local_head':head,'original_index_sha256':idx,'snapshot_sha256':p.sha((H/'SNAPSHOT.json').read_bytes()),'source_helper_sha256':p.sha((R/'.runtime/c064_publication_001/publish_c064.py').read_bytes()),'credentials_or_full_API_documents_exported':False,'global_hidden_queue':'UNKNOWN_UNTOUCHED'}
p.save(H/'SNAPSHOT_RECEIPT.json',receipt);print(json.dumps(receipt,ensure_ascii=False,indent=2))