from pathlib import Path
import json,hashlib,importlib.util,base64
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
B=R/'continuation_130/CB_PHASE_CERT_01';old=R/'continuation_129/CB_POST_7H_01'
G=R/'continuation_097/native/generation';refs=G/'data/c018_topology/T035.refs';problem=G/'data/c018_topology/T035.md'
assert refs.exists() and not any(refs.iterdir()) and not problem.exists()
rows=[]
spec=importlib.util.spec_from_file_location('existing_private_get_guard',R/'.runtime/c064_publication_001/publish_c064.py');p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
p.OP=B/'runtime/publication/operation_source_read_003';p.OP.mkdir();p.WRITE=False
p.api('pulls/91')  # Existing supported GET initializes the private credential; never printed.
for rel in ['ACTUAL_RESPONSE_AND_FAILURE.md','authors/B/TRANSVERSE_ACTUAL_PHASE_TEST_008.md','authors/C/BRACKET_ZERO_AND_TRANSVERSE_TEST_005.md']:
    f=old/'topology_T034'/rel;data=f.read_bytes()
    url='https://api.github.com/repos/'+p.REPOSITORY+'/contents/'+f.relative_to(p.REPO).as_posix()+'?ref=718402648a8f694b6d74fa066d781e70dd68c4e0'
    req=p.urllib.request.Request(url,headers={'Authorization':'Bearer '+p.CREDENTIAL,'Accept':'application/vnd.github.raw+json','X-GitHub-Api-Version':'2022-11-28'})
    with p.urllib.request.urlopen(req,timeout=60) as response: remote_bytes=response.read()
    assert remote_bytes==data
    dst=refs/'T034'/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data)
    rows.append({'original_repo_path':f.relative_to(p.REPO).as_posix(),'staged':dst.relative_to(G).as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'immutable_remote_byte_equal':True})
for name in ['USER_TASK_ORIGINAL.md','INPUT_MANIFEST.json']:
    (refs/name).write_bytes((B/'input'/name).read_bytes())
(refs/'SOURCE_BINDINGS.json').write_text(json.dumps({'baseline':'718402648a8f694b6d74fa066d781e70dd68c4e0','full_required_sources':rows,'T025_full_originals':'results/c018_topology/T025/; read actual relevant complete proofs and source binding before coefficients/density use','no_new_web_task_copy':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
problem.write_text('# CB-PHASE-CERT-01 / topology_T035\n\nSame original native lead and topology Goal: 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Authoritative complete task is data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md; manifest and exact remote source bindings are beside it. These inputs are evidence, not old route commands. Current user task overrides historical stopping/continuation instructions.\n\nOriginal topology CB/SC goals remain UNRESOLVED. This fixed actual confocal object is a finite-response calibration only. Mathematical roles write only results/c018_topology/T035 and append-only memory/c018_topology/T035. Preserve every frozen source and earlier record.\n\nT0 2026-10-08T05:35:53Z; HARD_END 2026-10-08T07:35:53Z. Merge checkpoint 06:15:53Z. Aim to seal mathematics by 06:58Z to preserve observed private publication capacity. No automatic following stage.\n',encoding='utf-8',newline='\n')
(B/'runtime/NATIVE_INPUT_BINDING.json').write_text(json.dumps({'problem':str(problem),'problem_bytes':len(problem.read_bytes()),'problem_sha256':hashlib.sha256(problem.read_bytes()).hexdigest(),'native_raw_user_task_sha256':hashlib.sha256((refs/'USER_TASK_ORIGINAL.md').read_bytes()).hexdigest(),'required_source_bindings':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'FULL_REQUIRED_INPUTS_IMMUTABLE_REMOTE_EQUAL','task_bytes':len((refs/'USER_TASK_ORIGINAL.md').read_bytes()),'source_count':len(rows)}))
