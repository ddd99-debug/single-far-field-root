"""Additive L72 and L96 physical error binders; L96 uses integrated wall norms."""
from pathlib import Path
p=Path(__file__).resolve().parent
base=(p/'physical_enclosures.py').read_text()
for refined in [False,True]:
 s=base
 tag='REFINED_ESCAPE_' if refined else 'ESCAPE_L72_'
 ds='REFINED_ESCAPE_' if refined else 'ESCAPE_'
 trace_a='TRACE_REFINED_00.json' if refined else 'TRACE_04.json'
 trace_b='TRACE_REFINED_01.json' if refined else 'TRACE_05.json'
 angles='ALL_ANGLE_NORMS_REFINED.json' if refined else 'ALL_ANGLE_NORMS_ESCAPE.json'
 s=s.replace('TRACE_00.json',trace_a).replace('TRACE_01.json',trace_b).replace('ALL_ANGLE_NORMS.json',angles)
 s=s.replace("OUT/'DERIVATIVE_SOURCE_CERTIFICATE.json'",f"OUT/'{ds}DERIVATIVE_SOURCE_CERTIFICATE.json'")
 s=s.replace("OUT/'DIRECTIONAL_NORMS.json'",f"OUT/'{ds}DIRECTIONAL_NORMS.json'")
 s=s.replace("OUT/'PHYSICAL_ENCLOSURES.json'",f"OUT/'{tag}PHYSICAL_ENCLOSURES.json'")
 if not refined:s=s.replace("an['records'][1]","an['records'][5]")
 if refined:
  old="e0=factor_l2*b0;e1=factor_l2*upper(t1['sup_value_upper']);ej=factor_l2*B;ep=factor_point*B"
  new="q0=upper(t0['whole_wall_L2_upper']);G0=upper(t0['whole_wall_gradient_L2_upper']);q1=upper(t1['whole_wall_L2_upper'])\n sqrtA=(512*pi).sqrt();srcL2=sqrtA*d0+eta*(9*G0+7*q0)\n e0=16*(4*pi).sqrt()*sqrtA*q0;e1=16*(4*pi).sqrt()*sqrtA*q1\n ej=16*(4*pi).sqrt()*sqrtA*srcL2;ep=16*sqrtA*srcL2"
  assert old in s;s=s.replace(old,new)
 s=s.replace('AUTHOR exact complete-PDE first-step enclosures','AUTHOR exact complete-PDE escape-step enclosures')
 (p/('refined_escape_physical_enclosures.py' if refined else 'escape_l72_physical_enclosures.py')).write_text(s)
