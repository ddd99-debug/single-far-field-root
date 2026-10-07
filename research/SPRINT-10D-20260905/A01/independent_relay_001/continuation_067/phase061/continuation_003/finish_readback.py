from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
s=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
s['utc']=utc;s['readback_repair']='GBK console serialization repaired with ASCII-escaped JSON only; exact submitted research bytes unchanged'
(p/'PROGRESS.json').write_text(json.dumps(s,indent=2)+'\n',encoding='utf-8')
d=json.loads((p/'STATE_DELTA.json').read_text(encoding='utf-8'))
d['utc']=utc;d['archival_error']='Final console GBK print failed on U+00B2; exact reproduction preserved; ensure_ascii=True repaired transport only'
(p/'STATE_DELTA.json').write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
for name in ['RESULT.md','RESUME.md']:
 with (p/name).open('a',encoding='utf-8') as f:f.write('\nFinal readback closeout '+utc+': both verifications completed, no pending work. A console GBK printing failure and ASCII-safe serialization repair are preserved in ERRATA/CLOSEOUT_ERROR; submitted mathematical bytes were unchanged.\n')
with (p/'POST_LOCAL_DECISION.md').open('a',encoding='utf-8') as f:f.write('\n\nFinal decision after the actual second return: req2 completed09:51:45UTC correct0/0; author accepted only exact A-E, with the nonmaterial finite-rank-Q wording correction separately recorded and submitted bytes preserved. The executed downstream tests and researched stopping reason above stand. No next task is dispatched. Closeout UTC '+utc+'.\n')
parent=p.parent
o=json.loads((parent/'PROGRESS.json').read_text(encoding='utf-8'))
o['continuation_003_pointer']={'utc':utc,'path':'continuation_003/PROGRESS.json','status':'CHECKPOINT, exact scoped A-E accepted; readback encoding repair preserved; no pending work','original_status':'UNRESOLVED'}
(parent/'PROGRESS.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (parent/'RESUME.md').open('a',encoding='utf-8') as f:f.write('\nContinuation003 final readback pointer '+utc+': no pending work; see its ERRATA for the retained console-only encoding failure and repair. No original claim or frozen predecessor changed.\n')
manifest=[]
for path in sorted(p.rglob('*')):
 if path.is_file() and path!=p/'CHECKSUMS.sha256':manifest.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(p).as_posix())
(p/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n',encoding='utf-8')
bad=[]
for line in manifest:
 h,n=line.split('  ',1)
 if hashlib.sha256((p/n).read_bytes()).hexdigest()!=h:bad.append(n)
assert not bad
print(json.dumps({'utc':utc,'entries':len(manifest),'files':len(manifest)+1,'mismatches':bad,'manifest_sha256':hashlib.sha256((p/'CHECKSUMS.sha256').read_bytes()).hexdigest()},ensure_ascii=True))
