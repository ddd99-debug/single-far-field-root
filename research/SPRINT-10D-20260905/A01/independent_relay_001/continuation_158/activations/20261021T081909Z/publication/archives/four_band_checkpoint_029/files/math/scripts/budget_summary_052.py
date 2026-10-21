"""Display outward rational budgets for the six separately paid families."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158';C=O/'certificate_013'
def load(p):return json.loads(p.read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(x):return [x.numerator,x.denominator]
def hx(v):return F(int(v[0],16),int(v[1],16))
def up(x,digits):return F(-((-x.numerator*10**digits)//x.denominator),10**digits)
def decimal(x,digits):
    v=x*10**digits;assert v.denominator==1
    n=v.numerator;return f'{n//10**digits}.{n%10**digits:0{digits}d}'
records=[];rows1=[];rows2=[]
for key in range(11,17):
    a=load(C/f'ANALYTIC_{key}.json');e=load(C/f'IEEE_{key}.json');p=load(C/f'POINT_CERTIFICATE_{key}.json')
    vals={'A_upper':up(F(*a['coefficient_l1']),3),'M0':F(*a['M0']),'M1':F(*a['M1']),
          'E0_upper':up(F(*a['spatial_E0']),12),'E1_upper':up(F(*a['spatial_E1']),12),
          'V_upper':up(F(*a['frequency_value_tail']),12),'W_upper':up(F(*a['frequency_derivative_tail']),12),
          'surface_value_roundoff_upper':up(hx(e['value_error_hex']),12),
          'surface_derivative_roundoff_upper':up(hx(e['derivative_error_hex']),12),
          'point_interpolation_upper':up(F(*p['interpolation_error']),12),
          'point_node_roundoff_upper':up(F(*p['node_error']),12)}
    bindings={f'{prefix}_{key}.json':sha(C/f'{prefix}_{key}.json') for prefix in ['INPUT','ANALYTIC','IEEE','POINT_IEEE','POINT_CERTIFICATE']}
    records.append(dict(family=key,display_bounds={k:rat(v) for k,v in vals.items()},binding=bindings))
    rows1.append('| '+str(key)+' | '+decimal(vals['A_upper'],3)+' | '+str(vals['M0'])+' | '+str(vals['M1'])+' | '+decimal(vals['E0_upper'],12)+' | '+decimal(vals['E1_upper'],12)+' |')
    keys=['V_upper','W_upper','surface_value_roundoff_upper','surface_derivative_roundoff_upper','point_interpolation_upper','point_node_roundoff_upper']
    rows2.append('| '+str(key)+' | '+' | '.join(decimal(vals[k],12) for k in keys)+' |')
text='''# Actual analytic and arithmetic budgets for all six families

Every displayed decimal is an exact terminating rational rounded upward
from its stored Fraction bound. M0 and M1 are the exact integer ceilings.
The full rational values and bindings remain in the individual certificate
objects; this table is a readable consequence of those objects. It makes
no claim from sampled fitting. These budgets alone are not physical margins.

| Centre | Sum of coefficient moduli A, upper | M0 | M1 | Spatial E0, upper | Spatial E1, upper |
|---|---|---|---|---|---|
'''+ '\n'.join(rows1)+'''

| Centre | Full frequency value tail V | Full derivative tail W | Surface value roundoff | Surface derivative roundoff | Point interpolation | Point node roundoff |
|---|---|---|---|---|---|---|
'''+ '\n'.join(rows2)+'''

The first five-family source class has alpha=.750001,D=.196,Dc=.09;
centre15 alone has alpha=.700001,D=.235,Dc=.128. Its larger coefficient
budget is charged with that separately validated geometry. Every family
uses its own bound in the physical G,T formula, with both continuous tails
and both arithmetic allowances retained. No cancelled term or sampled
maximum is used to reduce any entry.

GRAPH_CONSISTENCY_048.json checks all42 actual source graphs against the
declared parameter substitutions. It does not import bounds across changed
coefficients. RUNTIME_OBSERVATION_051.json records reported runtime metadata
only; it is explicitly not compiler, library or hardware conformance proof.
'''
for path,value in [(C/'BUDGET_SUMMARY_052.json',json.dumps(records,indent=2)+'\n'),(O/'BUDGETS_052.md',text)]:
    assert not path.exists();path.write_text(value,encoding='utf8')
print(text,flush=True)
