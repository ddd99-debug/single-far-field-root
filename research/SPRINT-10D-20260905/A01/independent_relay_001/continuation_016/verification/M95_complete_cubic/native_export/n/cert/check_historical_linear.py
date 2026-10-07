from pathlib import Path
import ast
import difflib
import hashlib
import json

base = Path(__file__).resolve().parent
raw = (base.parent/'prompt.md').read_bytes()
extracts = [
    ('certify_linear.py','cf7b7c7916e1dafd6f2ce98f1df48f251573b750fd49a5b84f49c23362bfbcd5'),
    ('06_linear_certificate.json','1a4cb7e5714f98cd96cc0eb6f45f934972af078f1318b9d166493eda0df2e9fb'),
]
receipts = []
for name, digest in extracts:
    marker=('# Complete accompanying file: '+name).encode()
    p=raw.index(marker)
    f=raw.index(b'```',p+len(marker))
    start=raw.index(b'\n',f)+1
    end=raw.index(b'\n```',start)
    body=raw[start:end]
    variants=[body, body+b'\n', body.rstrip(b'\r\n')+b'\r\n',
              body.replace(b'\r\n',b'\n').rstrip(b'\r\n')+b'\n']
    data=next(v for v in variants if hashlib.sha256(v).hexdigest()==digest)
    (base/'submitted'/name).write_bytes(data)
    receipts.append({'name':name,'sha256':digest,'bytes':len(data),'packet_start_byte':start})
historical=json.loads((base/'submitted/06_linear_certificate.json').read_bytes())
current=json.loads((base/'submitted/01_block_02_certificate.json').read_bytes())
common=set(historical)&set(current)
differences={k:{'historical':historical[k],'current':current[k]} for k in common if historical[k]!=current[k]}
assert set(differences)<= {'scope','python'}
assert historical['blocks']==current['blocks']
old_code=(base/'submitted/certify_linear.py').read_text(encoding='utf-8')
new_code=(base/'root/results/relay001/continuation_016_quadratic_continue/certify_blocks.py').read_text(encoding='utf-8')
def definitions(code):
    return {node.name:ast.dump(node,include_attributes=False) for node in ast.parse(code).body
            if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name!='main'}
assert definitions(old_code)==definitions(new_code)
(base/'historical_to_current_code.diff').write_text(''.join(difflib.unified_diff(
    old_code.splitlines(keepends=True),new_code.splitlines(keepends=True),
    fromfile='submitted/certify_linear.py',tofile='current/certify_blocks.py')),encoding='utf-8')
result={'scope':'Historical supplied linear dependency inspection only; historical source not executed',
        'extraction_receipts':receipts,
        'all_shared_function_and_class_definitions_identical':True,
        'identical_shared_certificate_keys':sorted(common-set(differences)),
        'shared_field_differences':differences,
        'current_only_keys':sorted(set(current)-set(historical)),
        'historical_only_keys':sorted(set(historical)-set(current)),
        'm0_specialization': 'Current order=0 gives kappa=j*(j-1)/(2*(2*j+1)) and start=2, exactly historical matrix.',
        'all_LU_and_inverse_bound_fields_identical':True}
(base/'historical_linear_receipt.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
