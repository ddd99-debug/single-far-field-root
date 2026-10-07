"""Check the disclosed statement-only amendment from this run's input envelope."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
packet = (root / 'prompt.md').read_text(encoding='utf-8')
# Preserve the final LF that precedes the request's '. Proof:' separator.
normalized = packet.split('. Statement: ', 1)[1].split('\n. Proof:\n', 1)[0] + '\n'
original = packet.split('# Complete accompanying file: STATEMENT.md\n\n```text\n', 1)[1].split('\n```', 1)[0]
binding = json.loads(packet.split('# Complete accompanying file: NORMALIZATION_BINDING.json\n\n```text\n', 1)[1].split('\n```', 1)[0])
old = ('   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every smooth\n'
       '   first tangent is Wp_beta=Wp+i beta h1 Psi and\n')
new = ('   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every actual\n'
       '   first total derivative for the prescribed linear incident interpolation is\n'
       '   W_beta=(Wp-U0)+i beta h1 Psi. Define its shifted representative by\n'
       '   Wp_beta:=W_beta+U0=Wp+i beta h1 Psi. The real boundary speeds are\n')
assert original.count(old) == 1
amended = original.replace(old, new, 1)
assert amended == normalized
def describe(text):
    data = text.encode('utf-8')
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
source_record = describe(original)
normalized_record = describe(normalized)
assert source_record['bytes'] == binding['source_bytes']
assert source_record['sha256'] == binding['source_sha256']
assert normalized_record['bytes'] == binding['normalized_bytes']
assert normalized_record['sha256'] == binding['normalized_sha256']
report = {
    'input': 'prompt.md', 'input_sha256': hashlib.sha256((root/'prompt.md').read_bytes()).hexdigest(),
    'source_statement': source_record, 'normalized_statement': normalized_record,
    'replacement_count': 1, 'all_other_statement_bytes_preserved': True,
    'auditor_parser_correction': 'The initial audit parser consumed the final LF as part of the Proof delimiter. The preserved v1 assertion failure concerns that extraction only; retaining the delimiter-leading LF gives the exact supplied length and SHA256.',
    'scope': 'Exact LF statement bytes recovered from the current request envelope and preserved accompanying block. Frozen external author files were not opened or modified. The original proof hash is a supplied provenance label; this check does not attest unseen raw source bytes.',
    'passed': True
}
(root/'STATEMENT_BINDING_CHECK.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
