"""R1 read-only hash/diff/map checks; writes only beside this script."""
from pathlib import Path
import csv, hashlib, json, difflib, re
from datetime import datetime, timezone

O = Path('staged_continuation/continuation_095/phase089')
OUT = O/'reviews/R1'
F = O/'review_freeze/v003'
I = Path('staged_continuation/continuation_095/input')
sha = lambda b: hashlib.sha256(b).hexdigest()
def bound_source(p):
    marker = 'continuation_093/phase087/'
    if marker in p:
        return I/'frozen_candidate'/p.split(marker,1)[1]
    marker = 'continuation_094/phase088/'
    if marker in p:
        return I/'c094_audit'/p.split(marker,1)[1]
    raise ValueError(p)

proof = (I/'frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_bytes()
minimal = (F/'revision/CORRECTED_PROOF_MINIMAL.md').read_bytes()
old = proof.decode('utf-8').splitlines(keepends=True)
new = minimal.decode('utf-8').splitlines(keepends=True)
ops = []
for op,a,b,c,d in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
    if op != 'equal':
        ops.append(dict(operation=op,old_start=a+1,old_end=b,new_start=c+1,new_end=d,
                        old_text=''.join(old[a:b]),new_text=''.join(new[c:d])))
diff = ''.join(difflib.unified_diff(old,new,fromfile='frozen/SUBMITTED_PROOF_REQ1.md',
                                  tofile='revision/CORRECTED_PROOF_MINIMAL.md'))
maprows = list(csv.DictReader((F/'SOURCE_MAP.csv').open(encoding='utf-8-sig',newline='')))
evidence = json.loads((F/'SOURCE_MAP_EVIDENCE.json').read_text(encoding='utf-8-sig'))
map_checks = []
for idx,(row,ev) in enumerate(zip(maprows,evidence),1):
    src = bound_source(row['old_path'])
    raw = src.read_bytes()
    rawlines = raw.decode('utf-8-sig').splitlines(keepends=True)
    lines = raw.decode('utf-8-sig').splitlines()
    a,b = int(row['old_line_start']),int(row['old_line_end'])
    span = ''.join(rawlines[a-1:b])
    note = dict(row=idx,new_id=row['new_id'],source=str(src).replace('\\','/'),
                source_hash=sha(raw),span_hash=sha(span.encode()),
                evidence_keys_match=(row['new_id']==ev['new_id'] and row['old_path']==ev['old_path']
                   and a==ev['start'] and b==ev['end']),
                source_hash_match=sha(raw)==ev['source_sha256'],
                span_hash_match=sha(span.encode())==ev['span_sha256'],
                first_match=lines[a-1]==ev['first_line'],last_match=lines[b-1]==ev['last_line'])
    loc=row['new_location']
    m=re.fullmatch(r'(.+):(\d+)(?:-(\d+))?',loc)
    if m:
        dst=F/m[1];dl=dst.read_text(encoding='utf-8-sig').splitlines()
        x,y=int(m[2]),int(m[3] or m[2])
        note['new_range_valid']=1<=x<=y<=len(dl)
        if re.fullmatch(r'(?:an|ph):[A-Za-z0-9_-]+',row['new_id']):
            label=row['new_id']
            note['label_in_declared_range']=('\\label{'+label+'}') in '\n'.join(dl[x-1:y])
    map_checks.append(note)

historical=(F/'HISTORICAL_HEADING_MAP.md').read_text(encoding='utf-8-sig')
hchecks=[]
for m in re.finditer(r'## Frozen P lines (\d+)--(\d+)\s+```text\n(.*?)\n```',historical,re.S):
    a,b=int(m[1]),int(m[2]); actual=''.join(old[a-1:b]).rstrip('\n')
    hchecks.append(dict(start=a,end=b,exact_quote_match=actual==m[3],quote_sha256=sha(m[3].encode())))

report=dict(utc=datetime.now(timezone.utc).isoformat(),binding_sha256=sha((F/'INPUT_BINDING.json').read_bytes()),
            proof_bytes=len(proof),proof_sha256=sha(proof),proof_lines=len(old),
            minimal_sha256=sha(minimal),minimal_diff_matches=(diff==(F/'revision/MINIMAL_CORRECTION.diff').read_text(encoding='utf-8')),
            minimal_operations=ops,map_rows=len(maprows),evidence_rows=len(evidence),map_checks=map_checks,
            historical_quotes=hchecks,
            limitation='Read-only stdlib hash/diff checks, not certificate replay or mathematical verifier.')
(OUT/'STRUCTURAL_CHECKS_V003.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(dict(utc=report['utc'],proof_sha256=sha(proof),proof_lines=len(old),minimal_diff_matches=report['minimal_diff_matches'],
  minimal_operations=[{k:v for k,v in o.items() if not k.endswith('_text')} for o in ops],
  map_rows=len(maprows),evidence_rows=len(evidence),
  failures=[x for x in map_checks if not all(v for k,v in x.items() if k.endswith(('_match','_valid','_range')))],
  historical_quotes=len(hchecks),historical_mismatches=[x for x in hchecks if not x['exact_quote_match']]),indent=2))
