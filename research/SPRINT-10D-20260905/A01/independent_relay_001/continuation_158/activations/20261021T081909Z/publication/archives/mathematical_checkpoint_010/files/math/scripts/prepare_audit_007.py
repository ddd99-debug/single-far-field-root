"""New rational audit of unchanged surface006; retain original allowances."""
from pathlib import Path
from fractions import Fraction as F
import ast,json,hashlib,math
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_006'
u=F(1,2**53);eta=F(1,2**1074);epi=F(1,2**51)
etheta=epi+u*(F(22,7)+epi)*(2+u)+10*eta
assert etheta<F(1,2**49)
efinal=(F(1,2**40)+F(1,2**49))/16+u*(1+F(1,2**40))/16+u*(1+(F(1,2**40)+F(1,2**49))/16+u*(1+F(1,2**40))/16)+10*eta
adopt=F(1,2**44)+F(1,2**51);assert efinal<adopt
def atan_bounds(x,n):
    s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0));d=(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(s,s+d),max(s,s+d)
a,b=atan_bounds(F(1,5),30);c,d=atan_bounds(F(1,239),10);pl=16*a-4*d;pu=16*b-4*c
PI2=F(float.fromhex('0x1.921fb54442d18p+0'))
assert max(abs(PI2-pl/2),abs(PI2-pu/2))<F(1,2**52)
trig=42*F(1,2**52)+F(1,2**44)+40*u/(1-40*u)*4+20*u+F(787,1000)**18/math.factorial(18)+1000*eta
assert trig<F(1,2**40)
orig=ROOT/'data/c158.refs/dependencies/C157/fetched/math/certify_surface_002.py'
def funcs(p):return {n.name:ast.dump(n,include_attributes=False) for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)}
fo,fn=funcs(orig),funcs(O/'certify_surface_002.py')
assert all(fo[n]==fn[n] for n in ['sincos','face_chart'])
surface=(ROOT/'results/c158/scripts/surface_006.py').read_text()
assert 'P=16;n=40' in surface and 'nodes=sincos(theta)[1]' in surface
s=(O/'audit_frequency_surface_001.py').read_text()
s=s.replace('F(1,2**42)','(F(1,2**44)+F(1,2**51))')
s=s.replace('FREQUENCY_IEEE_AUDIT_001.json','FREQUENCY_IEEE_AUDIT_007.json')
target=O/'audit_surface_007.py';assert not target.exists();target.write_text(s)
def hx(x):return [hex(x.numerator),hex(x.denominator)]
rec=dict(status='EXACT_SAME_NODE_GRAPH_REFINEMENT',theta_error=hx(etheta),affine_error=hx(efinal),adopted_node_error=hx(adopt),
    trig_error=hx(trig),machin_pi_bracket=[hx(pl),hx(pu)],helper_AST_identity=True,
    surface_script_sha256=hashlib.sha256(surface.encode()).hexdigest(),
    audit_source_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
    note='No node rerun or numerical cancellation assumed; old audit retained.')
(O/'NODE_GENERATION_BOUND_007.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(dict(theta_error=float(etheta),affine_error=float(efinal),adopted=float(adopt))))
