"""Reconstruct and retain earlier wrapper sources from the applied edit sequence.
These snapshots reproduce algorithm versions; source provenance is this script.
No numerical rerun is performed by this archive operation.
"""
from pathlib import Path

base=Path(__file__).parent
v5=(base/'highest_probe_mp.py').read_text(encoding='utf8')
v4=v5.replace(".replace('ctx.prec=192','ctx.prec=384')",'').replace('ctx.prec=384\nhp.float','ctx.prec=256\nhp.float').replace('[(aa*x*p-bb*q).mid() for x,p,q','[aa*x*p-bb*q for x,p,q').replace('flint 384-bit seed, radial values, quadrature and recurrence; midpoint resets in angular recurrences; finite remainder bounds NOT supplied','flint 192-bit seed, radial values, quadrature and recurrence; finite remainder bounds NOT supplied')
v3=v4.replace('p0,p1=p1,(((2*l-1)*x*p1-(l-1)*p0)/l).mid()','p0,p1=p1,((2*l-1)*x*p1-(l-1)*p0)/l')
v2=v3.replace('x=(x-dx).mid()','x-=dx').replace('ws.append((2/((1-x*x)*dp*dp)).mid())','ws.append(2/((1-x*x)*dp*dp))')
start=v2.index('# The base algorithm is unchanged;')
end=v2.index('\nctx.prec=256',start)
v1=v2[:start]+v2[end:]
for version,source in [(1,v1),(2,v2),(3,v3),(4,v4),(5,v5)]:
    dest=base/('highest_probe_mp_archived_v'+str(version)+'.py')
    with dest.open('x',encoding='utf8') as f:f.write(source)
print('Archived wrapper versions 1 through 5 from the retained edit sequence; no numerical run.')
