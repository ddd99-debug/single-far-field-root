import json,hashlib
from pathlib import Path
p=Path(__file__).resolve().parent
d=json.loads((p/'CURRENT_RESPONSE.json').read_text())
fixture={'scope':'Minimal exact rational fixture; replaces CURRENT_RESPONSE.json only in a fresh reproduction subdirectory','M':d['M'],'Q':d['Q'],'beta2_strings':d['beta2_strings'],'eta_rational':d['eta_rational'],'base':[{'coeffs':s['coeffs']} for s in d['base']],'selected_derivative_coeffs':d['selected_derivative_coeffs'],'rows':[{'beta_rational':d['rows'][-1]['beta_rational'],'shapes':[{'coeffs':s['coeffs']} for s in d['rows'][-1]['shapes']]}]}
(p/'EXACT_FIXTURE.json').write_text(json.dumps(fixture,indent=2),encoding='utf-8')
old=p.parents[2]/'phase_074'
proof=(old/'SUBMITTED_PROOF_REQ2.md').read_text(encoding='utf-8-sig')
foundation=proof[proof.index('# Appendix F0:'):proof.index('# Appendix D:')]
geometry=proof[proof.index('## 4. Finite endpoint geometry'):proof.index('The proof data appendix gives')]
(p/'CARRYING_FOUNDATIONS.md').write_text('# Exact reused carrying proof text\n\nSource: phase_074/SUBMITTED_PROOF_REQ2.md. Frozen statements and source text; no verdict replaces these proofs. New work is in PROOF.md.\n\n'+geometry+'\n\n'+foundation,encoding='utf-8')
print('exact_fixture_bytes',len((p/'EXACT_FIXTURE.json').read_bytes()))
