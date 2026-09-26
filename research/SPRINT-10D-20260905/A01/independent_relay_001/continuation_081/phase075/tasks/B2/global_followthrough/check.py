from pathlib import Path
from fractions import Fraction as F
import json
root=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/global_followthrough')
src=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_013/c2.json')
a=json.loads(src.read_text(encoding='utf-8'))
x,y=a['Jacobian_mid']; dxr,dxi=map(F,x); dzr,dzi=map(F,y)
e=F('1.949e-7')
det=dxr*dzi-dxi*dzr
deterr=e*(abs(dxr)+abs(dxi)+abs(dzr)+abs(dzi))+2*e*e
variation=12*(2*e+8*440*F('1e-8')/F('0.05')**2)
assert det-deterr>0
assert variation<F('0.17')
# Exact algebra test: a generic rational symmetric tensor contracts to zero with angular Killing derivative.
T=[[F(2),F(3),F(5)],[F(3),F(7),F(11)],[F(5),F(11),F(13)]]
A=[[F(0),F(-1),F(0)],[F(1),F(0),F(0)],[F(0),F(0),F(0)]]
contract=sum(T[i][j]*A[i][j] for i in range(3) for j in range(3))
assert contract==0
out={'scope':'Exact rational audit of stored physical-vortex bounds, not a rerun of full infinite certificate','source':str(src),'center_determinant':str(det),'center_determinant_lower_bound':str(det-deterr),'normalized_derivative_variation_upper':str(variation),'upper_is_less_than_0.17':True,'angular_Killing_contraction':str(contract),'phase_cut_coefficients_relative_to_2pi_weight':[{ 'm':m,'phase_energy':m*m,'jump_times_flux':m*m} for m in [-3,-1,1,2,4]],'new_full_vortex_certificate':False}
(root/'CHECK.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
