from pathlib import Path
import json,re,hashlib
p=Path(__file__).resolve().parent
text=(p/'input/SUBMITTED_PROOF_REQ1.md').read_text(encoding='utf-8')
blocks=re.findall(r'```json\s*\n(.*?)\n```',text,re.S)
parsed=[json.loads(s) for s in blocks]
fresh=json.loads((p/'CERT.json').read_text())
rad=json.loads((p/'radial_replay.json').read_text())
check={'number_of_embedded_json_blocks':len(parsed),'first_certificate_exact_structural_match':fresh==parsed[0],'radial_intervals_exact_match':rad['phi_l_b']==parsed[1]['phi_l_b'],'radial_b_squared_match':rad['b_squared_upper']==parsed[1]['b_squared_upper']}
assert all(check[k] for k in check if k!='number_of_embedded_json_blocks')
(p/'REPLAY_COMPARISON.json').write_text(json.dumps(check,indent=2)+'\n')
print(json.dumps(check))