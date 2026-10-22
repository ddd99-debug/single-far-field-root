"""Exact audit of the written identities; no numerical/physical samples."""
from pathlib import Path
base=Path(__file__).with_name('stage11a_round04_highcoeff.py').read_text()
exec(base.split('# Full marked-origin constant freedom')[0])
dat=json.loads(Path(__file__).with_name('stage11a_round04_reduced_residue.json').read_text())
hi=json.loads(Path(__file__).with_name('stage11a_round04_highcoeff_d3.json').read_text())
def parse(v):
    vv=s.sympify(v,locals={str(z):z for z in jets})
    for z in vv.free_symbols:
        if z not in jets:
            nn=str(z);stem=nn.rstrip('0123456789');jj=int(nn[len(stem):]) if nn[len(stem):] else 0;jets[z]=(stem,jj)
    return vv
vv={key:parse(val) for key,val in dat.items()}
ee={int(key):parse(val) for key,val in hi['coefficients'].items()}
AA=(a*a-e*e)/2; HH=a**4-6*a*a*e*e+e**4
Q0=d1-d2+vv['B']; gamma4=lambda z:dx(z)+4*u*z
raw3=-tau*gamma4(I*(a*a-e*e/2))+tau*I*(a*dx(a)+u*a*a)+a*a*Q0/2
raw3+=5*ee[4]+tau*gamma4(a*e*v)
tests={
 'highest_n6':ee[6], 'highest_n5':ee[5],
 'full_n4':ee[4]+tau*gamma4(HH)/24,
 'full_n3_raw':ee[3]-raw3,
 'full_n3_actual_primitive':(ee[3]-tau*gamma4(a*e*v-AA*I-5*HH/24)).subs(s.Symbol('I1'),Q0/tau-2*u*I),
}
for key,value in tests.items():
    tests[key]=str(s.expand(value)); assert tests[key]=='0',(key,tests[key])
Hc=-5*a*a+2*e*e-vv['Vaux']-vv['Vstar']/16+tau*tau/2-l*u/2-u*u-dx(u)/4
check=s.expand(vv['eff_J']-2*Q0-vv['R']/2-tau*(dx(Hc)+2*u*Hc))
assert check==0;tests['full_pole_adjoint']='0'
# Direct fifth-wall coefficients, including the primitive J coefficient.
raw=parse(json.loads(Path(__file__).with_name('stage11a_round04_residue.json').read_text())['residue_E'])
for z,sgn in [(d1,1),(d2,-1)]:
    check=s.expand(raw.coeff(z)-vv['Vstar']/4-sgn*2*J)
    assert check==0;tests['fifth_'+str(z)]='0'
out=Path(__file__).with_name('stage11a_round04_identity_audit.json')
out.write_text(json.dumps({'status':'ALL_EXACT_IDENTITIES_ZERO','checks':tests},indent=2)+'\n')
print(json.dumps({'status':'ALL_EXACT_IDENTITIES_ZERO','checks':len(tests)}),flush=True)
