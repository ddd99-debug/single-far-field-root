"""Exact simplification of the remaining pole; no physical assignments."""
from pathlib import Path
base=Path(__file__).with_name('stage11a_round04_highcoeff.py').read_text()
exec(base.split('# Full marked-origin constant freedom')[0])
dat=json.loads(Path(__file__).with_name('stage11a_round04_reduced_residue.json').read_text())
vals={key:s.sympify(val,locals={str(z):z for z in jets}) for key,val in dat.items()}
for val in vals.values():
    for z in val.free_symbols:
        if z not in jets:
            nn=str(z);stem=nn.rstrip('0123456789');jj=int(nn[len(stem):]) if nn[len(stem):] else 0;jets[z]=(stem,jj)
Q0=d1-d2+vals['B'];RR=vals['R'];VV=vals['Vaux'];VS=vals['Vstar']
eff=vals['eff_J']; ff=vals['free']
HH=-5*a*a+2*e*e-VV
remainder=s.expand(eff-2*Q0-RR/2-tau*(dx(HH)+2*u*HH))
H=HH-VS/16+tau*tau/2-l*u/2-u*u-dx(u)/4
check=s.expand(eff-2*Q0-RR/2-tau*(dx(H)+2*u*H))
assert check==0,check
OUT=Path(__file__).with_name('stage11a_round04_compact_pole')
OUT.with_suffix('.txt').write_text('eff-2Q0-R/2-tau(D+2u)(-5a^2+2e^2-Vaux) =\n'+str(s.factor(remainder))+'\n\nFull compact identity residual = '+str(check)+'\nH = '+str(H)+'\n')
OUT.with_suffix('.json').write_text(json.dumps({'remainder':str(remainder),'Hbase':str(HH),'H':str(H),'identity_residual':str(check)},indent=2))
print('terms',len(s.Add.make_args(remainder)),flush=True)
