"""Deterministic standalone review text; does not call a verifier."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent;old=p.parents[2]/'phase_074'
d=json.loads((p/'EXACT_FIXTURE.json').read_text(encoding='utf-8'))
base_fixture={'rows':[{}, {'plus_control':d['beta2_strings'][:9],'minus_control':d['beta2_strings'][9:],'plus':d['base'][0],'minus':d['base'][1]}]}
(p/'BASE_DEPENDENCY_FIXTURE.json').write_text(json.dumps(base_fixture,indent=2),encoding='utf-8')
parts=[(p/'PROOF.md').read_text(encoding='utf-8'), '\n# Verbatim fixed-domain/geometry carrying proofs\n', (p/'CARRYING_FOUNDATIONS.md').read_text(encoding='utf-8')]
parts.append('\n# Exact computational appendix\n\nAll code is standard-library Python. Reconstruct files with the headings below in a fresh review directory. The compact fixture is named CURRENT_RESPONSE.json for the new programs. The old base dependency uses the same data under its original UPDATED_FINITE_RESPONSE.json layout. Numeric display floats are descriptive; integer numerators are the enclosures. Current outputs were actually executed by A1. The old base output is explicitly reused historical certificate evidence, whose complete source and exact fixture are included for reconstruction. No verifier has been called by A1.\n')
for name in ['interval_support.py','norm_support.py','current_wall_certificate.py','current_norm_certificate.py','assemble_bounds.py']:
 parts += ['\n## Source '+name+'\n\n```python\n'+(p/name).read_text(encoding='utf-8')+'\n```\n']
parts += ['\n## Input CURRENT_RESPONSE.json\n\n```json\n'+(p/'EXACT_FIXTURE.json').read_text(encoding='utf-8')+'\n```\n']
parts += ['\n## Reused base dependency source updated_whole_trace_certificate.py\n\n```python\n'+(old/'updated_whole_trace_certificate.py').read_text(encoding='utf-8-sig')+'\n```\n']
parts += ['\n## Reused base dependency input UPDATED_FINITE_RESPONSE.json\n\n```json\n'+json.dumps(base_fixture,indent=2)+'\n```\n']
parts += ['\n## Reused historical base certificate output UPDATED_WHOLE_TRACE_CERTIFICATE.json\n\n```json\n'+(old/'UPDATED_WHOLE_TRACE_CERTIFICATE.json').read_text(encoding='utf-8-sig')+'\n```\n']
for name in ['CURRENT_WALL_CERTIFICATE.json','CURRENT_NORM_CERTIFICATE.json','ACTUAL_PHYSICAL_BOUNDS.json']:
 parts += ['\n## Actual new output '+name+'\n\n```json\n'+(p/name).read_text(encoding='utf-8')+'\n```\n']
parts += ['\n# Main selected theorem\n\n'+(p/'STATEMENT.md').read_text(encoding='utf-8')+'\n## Proof\n\nThe complete proof and executable enclosure reconstruction precede this theorem. The current own-wall estimates and exact arithmetic give every claimed interval; coefficient positivity gives the entire legal step; the final normalization returns the same unit-amplitude original plane wave. No claim beyond the displayed scope is made.\n']
(p/'ASSEMBLED_REVIEW_PROOF.md').write_text('\n'.join(parts),encoding='utf-8')
print('assembled_bytes',len((p/'ASSEMBLED_REVIEW_PROOF.md').read_bytes()))

