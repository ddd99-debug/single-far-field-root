from pathlib import Path
import json, hashlib, datetime, sys
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
tag=sys.argv[1];assert tag.replace('_','').isalnum()
out=ROOT/'delivery'/f'{tag}_EVIDENCE_INVENTORY.json';assert not out.exists()
def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[];checks=[];intervals=[]
stamp=datetime.datetime.now(datetime.timezone.utc)
for d in sorted((R/'dispatches').iterdir()):
    if not d.is_dir():continue
    p=d/'PROMPT_MANIFEST.json'
    if not p.is_file():continue
    pm=read(p);prompt=Path(pm['file']);valid=prompt.is_file() and sha(prompt)==pm['sha256'] and prompt.stat().st_size==pm['bytes']
    row={'stage':d.name,'prompt_saved_manifest':str(p.relative_to(ROOT)),'prompt_sha256':pm['sha256'],'prompt_bytes_unchanged':valid,'dispatch_exists':(d/'DISPATCH.json').is_file()}
    assert valid,row
    if row['dispatch_exists']:
        q=read(d/'DISPATCH.json');row.update(role=q['role'],sent_at=q['at_utc'],requested_model=q['model'],requested_effort=q['effort'],resume_thread=q.get('resume_thread'))
        row['completion']=read(d/'COMPLETION.json') if (d/'COMPLETION.json').is_file() else None
        row['visible_prompt_audit']=read(d/'VISIBLE_DISPATCH_AUDIT.json') if (d/'VISIBLE_DISPATCH_AUDIT.json').is_file() else None
        if (d/'PUBLIC_OBSERVATION.json').is_file():
            observation=read(d/'PUBLIC_OBSERVATION.json');row['native_thread_ids']=observation['thread_ids'];row['actual_model_contexts']=observation['actual_model_contexts'];row['public_lifecycle']=observation['lifecycle']
        else:row['public_observation']='MISSING, no reconstruction'
        start=datetime.datetime.fromisoformat(q['at_utc']);end=datetime.datetime.fromisoformat(row['completion']['at_utc']) if row['completion'] else stamp
        intervals.extend([(start,1,d.name),(end,-1,d.name)])
    else:
        row['classification']='PROMPT_SAVED_NO_DISPATCH_RECORD'
        row['reason_evidence']='runtime/resumption_001/LAUNCH_LOCK_FAILURES_001.json; exact local failures retained'
    rows.append(row)
for folder in sorted((ROOT/'results/frozen').iterdir()):
    manifest=folder/'FROZEN_MANIFEST.json'
    if not manifest.is_file():continue
    m=read(manifest);bad=[]
    for f in m['files']:
        p=folder/f['path']
        if not p.is_file() or sha(p)!=f['sha256'] or p.stat().st_size!=f['bytes']:bad.append(f['path'])
    checks.append({'stage':folder.name,'manifest_sha256':sha(manifest),'entries':len(m['files']),'mismatches':bad})
    assert not bad,checks[-1]
active=0;maximum=0
for when,delta,stage in sorted(intervals):
    active+=delta;maximum=max(maximum,active)
record={'at_utc':stamp.isoformat(),'activation_id':read(R/'RUN_CLOCK.json')['activation_id'],'same_original_clock':read(R/'RUN_CLOCK.json'),'native_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','goal':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','dispatches':rows,'frozen_packet_checks':checks,'all_frozen_bytes_equal':all(not x['mismatches'] for x in checks),'maximum_overlapping_dispatch_intervals':maximum,'interval_scope':'Native sent-to-completion intervals, including failed requests; no token or cost target','backend_weights_identity':'UNKNOWN','raw_private_reasoning_exported':False,'missing_early_R001_plaintexts':'remain missing; not reconstructed'}
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'file':str(out),'stages':len(rows),'frozen_packets':len(checks),'all_frozen_bytes_equal':record['all_frozen_bytes_equal'],'maximum_concurrent':maximum,'pending':[x['stage'] for x in rows if x.get('dispatch_exists') and x.get('completion') is None]}))
