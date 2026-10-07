from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
files = {
    'FINITE_ORDER_RETURN_PROOF_V1_INITIAL_40b13928.md': '40b13928ab86d1c0a78825f9b52a91a671d3530872d2729b616c3e1e611bd0be',
    'FINITE_ORDER_RETURN_PROOF_V2_TITLE_ONLY_2310b203.md': '2310b2038af7a8be5f99be926cfd5fd897845453dcd9b2120bff1b9448d9f7e7',
    'FINITE_ORDER_RETURN_PROOF.md': '2fc2a70f68a588536653e6de0ba81d90712f5a7ad7541e930aa6b423446adcf3',
    'ANALYTIC_STATIC_RETURN_PROOF.md': 'b70e56ea010d91be41a48433ae618c9b1a640ecf67ebe2d38dabb95648497634',
}
data = {name: (root / name).read_bytes() for name in files}
for name, wanted in files.items():
    assert hashlib.sha256(data[name]).hexdigest() == wanted, name

initial = data['FINITE_ORDER_RETURN_PROOF_V1_INITIAL_40b13928.md']
title_only = data['FINITE_ORDER_RETURN_PROOF_V2_TITLE_ONLY_2310b203.md']
current = data['FINITE_ORDER_RETURN_PROOF.md']
assert initial.split(b'\n', 1)[1] == title_only.split(b'\n', 1)[1]
old = 'Then 0<A=s/B<s/L<5/6 and B<299/42, hence B²<56.'.encode('utf-8')
new = 'Then 0<A=s/B<s/L<5/6. Using additionally pi<22/7 gives B<44/7+5/6=299/42, hence B²<56.'.encode('utf-8')
assert title_only.count(old) == 1
assert title_only.replace(old, new) == current
report = {
    'status': 'all exact-byte assertions passed',
    'sha256': files,
    'v1_to_v2': 'Only the first heading changed; all bytes after the first newline match.',
    'v2_to_current': {'old': old.decode('utf-8'), 'new': new.decode('utf-8')},
    'mathematical_scope': 'Artifact identity only; this script does not verify a mathematical proof.',
}
text = json.dumps(report, ensure_ascii=True, indent=2)
(root / 'preserved_versions_check.json').write_text(text + '\n', encoding='utf-8')
print(text)
