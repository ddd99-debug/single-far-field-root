"""Optional standalone rerun of the unchanged beta3 base wall certificates.

This wrapper supplies a self-contained reproduction path from the retained
REPAIR_RESPONSE.json base coefficients. It is not claimed as a new executed run.
"""
from pathlib import Path
p=Path(__file__).resolve().parent
source=(p/'repair_wall_certificate.py').read_text(encoding='utf-8')
assert "for mode in ['derivative','endpoint']:" in source
assert "row=data['rows'][-1];beta=" in source
source=source.replace("for mode in ['derivative','endpoint']:","for mode in ['endpoint']:")
source=source.replace("row=data['rows'][-1];beta=","row={'beta_rational':data['current_beta_strings'],'shapes':data['base']};beta=")
source=source.replace('REPAIR_WALL_CERTIFICATE.json','BASE_WALL_RECHECK.json')
exec(compile(source,str(p/'base_wall_certificate_reproducer.py'),'exec'))
