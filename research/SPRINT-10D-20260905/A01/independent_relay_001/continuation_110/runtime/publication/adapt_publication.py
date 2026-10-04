"""Stage-only adaptation of the existing additive private publication entry.
No Git/API mutation, credentials, configuration change or mathematical verdict.
"""
from pathlib import Path
import hashlib, json

H=Path(__file__).resolve().parent
old=H.parents[2]/'continuation_109/runtime/publication'
before='c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4'
after='215e54d7d8a09a54c02757001b024d0c7838bde9'
rows=[]
for name in ('c109_contract.py','publish_stage.py','inspect_and_bind_current_whitespace.py'):
    source=old/name
    raw=source.read_bytes()
    text=raw.decode('utf-8').replace(before,after)
    text=text.replace('c109','c110').replace('C109','C110')
    text=text.replace('continuation_109','continuation_110').replace('stage109.index','stage110.index')
    text=text.replace('A01-C108-T','A01-C109-T').replace('C108: #89; CB/SC UNRESOLVED.','C109: #89; CB/SC UNRESOLVED.')
    if name=='publish_stage.py':
        text=text.replace('Archive C110 actual outgoing DtN and critical analytic collar',
                          'Archive C110 actual real compatibility and source-specific research boundary')
    destination=H/name.replace('c109','c110')
    assert not destination.exists(), str(destination)
    destination.write_bytes(text.encode('utf-8'))
    rows.append({'source':str(source),'source_sha256':hashlib.sha256(raw).hexdigest(),
        'destination':destination.name,'destination_sha256':hashlib.sha256(destination.read_bytes()).hexdigest()})
receipt=H/'HELPER_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({'schema':'c110-stage-only-publication-adaptation-v1',
    'baseline':after,'adapted':rows,'old_sources_changed':False,
    'platform_or_policy_changed':False,'Git_or_API_mutations':False,
    'current_adjudication_required':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stage':'C110','adapted':len(rows),'Git_or_API_mutations':False}))
