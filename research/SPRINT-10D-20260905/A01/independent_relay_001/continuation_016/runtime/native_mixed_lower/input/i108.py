"""Rounded diagnostic of the new complete-transform matched amplitude.

Uses actual finite field records. The radial j sum here stops at 20;
the all-j statement and its uniform error bound are analytic, not inferred.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from decimal import Decimal as D
from math import factorial
import json,hashlib
import transform_diagnostics as td
q=td.q
HERE=Path(__file__).resolve().parent;LOG=HERE.parents[2]/'logs/relay001/continuation_016_signed_transform'
src=LOG/'transform_N500_P600.json';report=json.loads(src.read_text(encoding='utf-8'))
q.getcontext().prec=600
a,b=[D(x) for x in report['roots']]
ps=q.poly_basis(550);ss=[[abs(q.fd(v)) for v in p] for p in ps]
walls=[]
for key in ('wall_a','wall_b'):
    raw=report['raw'][key]
    walls.append({k:td.angular([D(x) for x in raw[k]],ss) for k in ('U','V','D','T')})
ja,ya,_,_,_=q.bessel(a,550);jb,yb,_,_,_=q.bessel(b,550)
Q=[y/x for x,y in zip(ya,yb)];Aa,Ab=ja[0],jb[0]
Lambda=2*(b/Ab-b**4/(a**3*Aa))
def J(w,m,z):
    return m*(m-1)*w['V'][m]*w['D'][z]-(z+2)*(z+1)*w['U'][z+2]*w['T'][m-2]
def dd(n,j):
    ns=list(range(n+1,n+2*j+2,2));xs=[D(l*(l+1)) for l in ns];vals=[Q[l] for l in ns]
    for k in range(1,len(ns)):
        vals=[(vals[i+1]-vals[i])/(xs[i+k]-xs[i]) for i in range(len(vals)-1)]
    return vals[0]
rows=[]
for n in (100,200,400):
    ds=[dd(n,j) for j in range(21)]
    for m in (12,18,24,36,48):
        z=n+2-m
        w=m*(m-1)*walls[0]['V'][m]*walls[0]['U'][z]
        lead=-Q[n+1]*w*Lambda/m
        base=J(walls[1],m,z)/Ab-Q[n+1]*J(walls[0],m,z)/Aa
        tail=sum((D(factorial(n+2*j))/D(factorial(n))*ds[j]*J(walls[0],m,z+2*j)/Aa for j in range(1,21)),D(0))
        rows.append({'n':n,'m':m,'q':z,'full_j0_through20_over_lead':str((base-tail)/lead),
                     'j_ge1_correction_over_lead':str(-tail/lead)})
out={'kind':'ROUNDED_ACTUAL_MATCHED_TRANSFORM_DIAGNOSTIC','rows':rows,'radial_j_max':20,
     'input_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'No finite run supplies an infinite tail premise or signed-sum bound.'}
dest=LOG/'matched_transform_N500.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
