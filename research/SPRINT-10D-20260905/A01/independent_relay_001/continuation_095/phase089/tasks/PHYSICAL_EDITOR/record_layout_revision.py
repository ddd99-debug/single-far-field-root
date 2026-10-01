"""Record the bounded E0 display-only repair and verify token preservation."""
from pathlib import Path
import hashlib, json, re, difflib
from datetime import datetime, timezone

task=Path(__file__).resolve().parent
phase=task.parent.parent
prior=task/'revisions/pre_layout_v001'
specs=[('sections/physical_realization.tex','ph:torus-definition','1667-1673',
        'db5f8bc76fea1b8fa2fefe17cbc37d52260e7eea682673d1a958cd808d149d20',35.54),
       ('appendices/torus_operator.tex','ph:cfie foundational layer definitions','1675-1679',
        'c15ef6f43a69d194bbffffee3761ad4b9790ce05e95d8812200165dbcb9ede52',22.52)]

def normalized(text):
    text=re.sub(r'\\(?:begin|end)\{aligned\}', '', text)
    text=text.replace('&','').replace('\\\\','')
    text=re.sub(r'\\(?:left|right|bigl|bigr|qquad|quad)\b','',text)
    text=text.replace('\\,','')
    return re.sub(r'\s+','',text)

changes=[]
diffs=[]
for rel,label,old_lines,expected,overflow in specs:
    current=phase/'manuscript'/rel
    old=prior/current.name
    old_bytes=old.read_bytes(); new_bytes=current.read_bytes()
    assert hashlib.sha256(old_bytes).hexdigest()==expected
    before=old_bytes.decode('utf-8');after=new_bytes.decode('utf-8')
    assert normalized(before)==normalized(after), ('Non-layout token change',rel)
    lines=after.splitlines()
    if rel.startswith('sections'):
        first=next(i+1 for i,x in enumerate(lines) if '\\label{ph:torus-definition}' in x)
        last=next(i+1 for i,x in enumerate(lines) if i+1>first and '\\end{equation}' in x)
    else:
        first=next(i for i,x in enumerate(lines) if x=='Use')+2
        last=next(i+1 for i,x in enumerate(lines) if i+1>first and x=='\\]')
    changes.append(dict(file='manuscript/'+rel,label=label,new_lines=f'{first}-{last}',
        old_proof_lines=old_lines,classification='E0',
        parent_reported_overfull_pt=overflow,
        parent_reported_build='First assembled build successful, 47 pages',
        prior_sha256=expected,current_sha256=hashlib.sha256(new_bytes).hexdigest(),
        prior_archive=old.relative_to(phase).as_posix(),
        exact_nonlayout_token_preservation=True))
    diffs.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),
       fromfile='pre_layout_v001/'+current.name,tofile='manuscript/'+rel))

(task/'LAYOUT_REVISION.diff').write_text(''.join(diffs),encoding='utf-8')
result=dict(utc=datetime.now(timezone.utc).isoformat(),
    scope='Bounded E0 layout repair requested by lead after first real compilation',
    carrying_mathematics_changed=False,
    prior_packet_manifest_sha256='009a006c4c4ea31440bda584da835d7c38a3d5f1e6e2b805f67313e98838bcf1',
    local_compile='NOT_RUN_BY_ROLE; assembled compilation remains lead owned',
    check='Only aligned, ampersands, row breaks, whitespace and delimiter/spacing commands normalized',
    changes=changes)
(task/'LAYOUT_REVISION_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
