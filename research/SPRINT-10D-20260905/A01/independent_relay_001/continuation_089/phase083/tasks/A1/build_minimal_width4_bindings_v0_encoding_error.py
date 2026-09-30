"""Minimal-fixture physical, optical and angular binders; preserve prior outputs."""
from pathlib import Path
p=Path(__file__).resolve().parent
s=(p/'ref512_larger_physical_enclosures.py').read_text()
s=s.replace("src=A2/'all_angle_certificate.py'","src=OUT/'minimal_width4_angular_arithmetic.py'")
s=s.replace('REF512_LARGER_','MINIMAL_WIDTH4_')
s=s.replace("A2/'ALL_ANGLE_NORMS_LARGER.json'","OUT/'MINIMAL_WIDTH4_ENDPOINT_NORMS.json'")
(p/'minimal_width4_physical_enclosures.py').write_text(s,encoding='utf-8')
for tail in ['optical_consistency','angular_bounds']:
    s=(p/('ref512_larger_'+tail+'.py')).read_text()
    s=s.replace('ref512_larger_directional_norm_certificate.py','minimal_width4_directional_norm_certificate.py')
    s=s.replace('REF512_LARGER_','MINIMAL_WIDTH4_')
    (p/('minimal_width4_'+tail+'.py')).write_text(s,encoding='utf-8')
