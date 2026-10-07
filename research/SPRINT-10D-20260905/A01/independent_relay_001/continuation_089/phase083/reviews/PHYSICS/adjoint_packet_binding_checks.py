"""Independent binding of the already reviewed A3 proof to its full packet."""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent; A3=OUT.parent.parent/'tasks'/'A3'
binding=json.loads((A3/'CARRYING_INPUT_BINDING.json').read_text(encoding='utf-8'))
packet=(A3/'FULL_PROOF_WITH_INPUTS.md').read_text(encoding='utf-8')
checks=[]
for name,record in binding.items():
    data=(A3/name).read_bytes()
    assert len(data)==record['bytes'] and hashlib.sha256(data).hexdigest()==record['sha256']
    assert (A3/name).read_text(encoding='utf-8').strip() in packet
    checks.append(name)
result={'scope':'Independent full-packet byte/data binding; underlying physical and arithmetic review recorded separately.',
        'packet_sha256':hashlib.sha256((A3/'FULL_PROOF_WITH_INPUTS.md').read_bytes()).hexdigest(),
        'binding_sha256':hashlib.sha256((A3/'CARRYING_INPUT_BINDING.json').read_bytes()).hexdigest(),
        'all_sizes_hashes_and_embedded_components_match':checks}
(OUT/'adjoint_packet_binding_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
