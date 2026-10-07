"""Current-label adaptation of existing C108 private publication/assembly helpers.
No assembly, Git mutation, network, service, model or Goal operation.
"""
from pathlib import Path
import ast, hashlib, json
H=Path(__file__).resolve().parent
A=H.parents[1]
old=A.parent/'continuation_108/runtime/publication'
rows=[]
for name in ('publish_stage.py','c108_contract.py','finalize_stage.py','curate_stage.py'):
    raw=(old/name).read_bytes()
    value=raw.decode('utf-8')
    value=value.replace('775d031945188554f909ac1c3d1db8028b8598ca','c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4')
    value=value.replace('continuation_108','continuation_109').replace('T013','T014')
    value=value.replace('automatic_C109','automatic_C110')
    value=value.replace('c108','c109').replace('C108','C109').replace('stage108.index','stage109.index')
    if name=='c108_contract.py':
        target_name='c109_contract.py'
    else:
        target_name=name
    if name=='publish_stage.py':
        value=value.replace("old_tail='<!-- A01-C107-T -->\\nC107: #89; CB/SC UNRESOLVED.'",
                            "old_tail='<!-- A01-C108-T -->\\nC108: #89; CB/SC UNRESOLVED.'")
        value=value.replace('Archive C109 known-solution anchors and mechanism discovery',
                            'Archive C109 actual outgoing DtN and critical analytic collar')
    if name=='finalize_stage.py':
        value=value.replace("'P1_SOURCE_SPECIFIC_BRIDGE', 'P2_EXACT_ENDPOINT')",
                            "'P1_SOURCE_SPECIFIC_BRIDGE', 'P2_EXACT_ENDPOINT', 'NEW_NON_SMALL_FORWARD_TOOL')")
    ast.parse(value,filename=target_name)
    target=H/target_name
    assert not target.exists(), str(target)
    target.write_bytes(value.encode('utf-8'))
    rows.append({'name':target_name,'source':str(old/name),
                 'source_sha256':hashlib.sha256(raw).hexdigest(),
                 'current_sha256':hashlib.sha256(value.encode('utf-8')).hexdigest(),
                 'changes':'Current baseline/labels, old compact PR tail, same additive/privacy/state guards; explicit allowed forward-tool result grade'})
receipt=H/'HELPER_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({'schema':'c109-existing-private-helper-adaptation-v1','rows':rows,
    'new_platform':False,'assembly_executed':False,'publication_executed':False,
    'privacy_and_supported_state_guards_preserved':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(H/'ASSEMBLY_HELPER_ADAPTATION.json').write_bytes(receipt.read_bytes())
print(json.dumps({'adapted':len(rows),'assembly_run':False,'Git_network_Goal_model_mutations':False}))

