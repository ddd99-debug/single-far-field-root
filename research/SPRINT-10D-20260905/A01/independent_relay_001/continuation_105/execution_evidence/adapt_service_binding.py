"""Bind the current prepared proof layout without changing mathematical bytes.

Preserves the inherited helper. No service, Goal, model, Git or remote call.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

here = Path(__file__).resolve().parent
target = here / 'audit_actual_service_binding.py'
prior = target.read_bytes()
preserved = here / 'audit_actual_service_binding.inherited_001.py'
assert not preserved.exists()
preserved.write_bytes(prior)
source = prior.decode('utf-8')
old = """proof_file = packet_binding.get('proof', 'PROOF.md')
assert '/' not in proof_file and '\\\\' not in proof_file
expected = {'statement': (packet / 'STATEMENT.md').read_bytes(),
            'proof': (packet / proof_file).read_bytes()}
"""
new = """proof_file = packet_binding.get('proof')
if proof_file is None:
    assert 'proof_with_dependencies_sha256' in packet_binding
    proof_file = 'PROOF_WITH_DEPENDENCIES.md'
assert '/' not in proof_file and '\\\\' not in proof_file
expected = {'statement': (packet / 'STATEMENT.md').read_bytes(),
            'proof': (packet / proof_file).read_bytes()}
assert sha(expected['statement']) == packet_binding['statement_sha256']
expected_proof_hash = packet_binding.get('proof_with_dependencies_sha256',
                                         packet_binding.get('proof_sha256'))
assert sha(expected['proof']) == expected_proof_hash
source_packet_name = packet_binding.get('source_packet')
source_packet = (P / source_packet_name).resolve() if source_packet_name else packet
assert source_packet.is_relative_to(P.resolve())
standalone_proof = source_packet / 'PROOF.md'
assert sha(standalone_proof.read_bytes()) == packet_binding['proof_sha256']
if source_packet_name:
    dependency = source_packet / 'DEPENDENCIES.md'
    assert sha(dependency.read_bytes()) == packet_binding['dependencies_sha256']
    assert (source_packet / 'STATEMENT.md').read_bytes() == expected['statement']
    separator = b'\\n\\n# Exact full internal dependency corpus for this submission\\n\\n'
    assert expected['proof'] == standalone_proof.read_bytes() + separator + dependency.read_bytes()
"""
assert source.count(old) == 1
source = source.replace(old, new)
old_hash_line = "'standalone_proof_sha256': sha((packet / 'PROOF.md').read_bytes()),"
assert source.count(old_hash_line) == 1
source = source.replace(old_hash_line,
    "'standalone_proof_sha256': sha(standalone_proof.read_bytes()),\n"
    "    'standalone_proof_source': standalone_proof.relative_to(P).as_posix(),")
target.write_text(source, encoding='utf-8', newline='\n')
receipt = {
    'schema': 'c105-service-layout-adaptation-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'inherited_sha256': hashlib.sha256(prior).hexdigest(),
    'current_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'basis': 'Current verification01 binding explicitly names source_packet and the combined-proof hash; use those exact files and require literal complete-proof concatenation.',
    'failed_service_audits': 0,
    'mathematical_source_bytes_changed': False,
    'actual_calls_or_returns_inferred': False,
    'new_service_Goal_model_Git_remote_requests': 0
}
(here / 'SERVICE_BINDING_LAYOUT_ADAPTATION.json').write_text(
    json.dumps(receipt, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps(receipt, indent=2))
