from pathlib import Path
from fractions import Fraction as Q
import json,re
base=Path(__file__).parent
statement=(base.parents[2]/'phase_074'/'SUBMITTED_STATEMENT_REQ2.md').read_text(encoding='utf-8-sig')
data=json.loads((base/'radial_width_certificate.json').read_text())
raw={s:re.search(r'beta'+re.escape(s)+r'\^2=\[([^\]]+)\]',statement).group(1).split(',') for s in ['+','-']}
for s,key in [('+','exact_beta_plus'),('-','exact_beta_minus')]:
 assert [Q(x.strip()) for x in raw[s]]==list(map(Q,data[key]))
bp=list(map(Q,data['exact_beta_plus']));bm=list(map(Q,data['exact_beta_minus']))
record={'exact_beta2_arrays_match_phase074':True,'radius_semantics':'r=6+Bernstein; never squared radius','positive_axis':{'rho_plus':str(8+bp[8]),'rho_minus':str(4+bm[8]),'oriented_difference':str(4+bp[8]-bm[8])},'negative_axis':{'rho_plus':str(4+bp[0]),'rho_minus':str(8+bm[0]),'oriented_difference':str(-4+bp[0]-bm[0])},'scope':'Only positive directed width bounded; no symmetrization'}
(base/'geometry_input_audit.json').write_text(json.dumps(record,indent=2));print(json.dumps(record,indent=2))
