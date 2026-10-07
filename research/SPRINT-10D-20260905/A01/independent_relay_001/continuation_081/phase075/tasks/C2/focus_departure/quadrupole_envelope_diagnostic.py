"""Selector for exact envelope calculation; no certificate."""
from pathlib import Path
import json
basepath=Path(__file__).parent
scope={};exec((basepath/'quadrupole_diagnostic.py').read_text().split('out=[]')[0],scope)
rho=scope['rho'];bp=scope['bp'];bm=scope['bm'];base=scope['base'];H=scope['H']
out=[]
for sp in [-2,2]:
    for sm in [-2,2]:
        best=(-100,None)
        for j in range(401):
            eta=-1+j/200;gap=rho(eta,2,bp,sp,'+')-rho(eta,-2,bm,sm,'-')
            if gap>best[0]:best=(gap,eta)
        row={'tau_plus':sp,'tau_minus':sm,'sampled_positive_width':best};out.append(row);print(row)
(basepath/'quadrupole_envelope_diagnostic_output.json').write_text(json.dumps({'scope':'UNCERTIFIED selector','rows':out},indent=2))
