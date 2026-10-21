"""Diagnostic partial numerical replay. NEVER an all-node replay or new enclosure."""
import os
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[name]='2'
from audit_local import ROOT,OUT,record
from pathlib import Path
from fractions import Fraction as F
import sys,json,importlib,time,numpy as np
base=ROOT/'v158a/generation';O=base/'results/c158/certificate_013'
sys.path.insert(0,str(O))
from certify_surface_002 import sincos,PI,face_chart
log=OUT/'selected_nodes.jsonl';assert not log.exists()
started=time.time();allresults=[]
def emit(r):
    r['seconds_elapsed']=time.time()-started
    with log.open('a',encoding='utf-8') as f:f.write(json.dumps(r)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='coefficients_hex'}),flush=True)
    allresults.append(r)
n=40;P=16;theta=(2*np.arange(n)+1)*PI/(2*n);nodes=sincos(theta)[1]
grid=((np.arange(P)+.5)*2/P-1)[:,None]+nodes[None,:]/P
for c in range(11,17):
    ev=importlib.import_module(f'ev_{c}');src,coef=ev.load_input()
    sn=json.loads((O/f'SURFACE_NODES_{c}.json').read_text())
    audit=json.loads((O/f'IEEE_{c}.json').read_text())
    allowance=[F(int(audit[k][0],16),int(audit[k][1],16)) for k in ['value_error_hex','derivative_error_hex']]
    for axis,sign,pu,pv in [(0,-1,8,8),(0,1,15,15),(1,1,15,0)]:
        uu=np.repeat(grid[pu],n);vv=np.tile(grid[pv],n);maximum=[0.,0.,0.]
        for b in range(0,n*n,128):
            x,xu,xv=face_chart(uu[b:b+128],vv[b:b+128],axis,sign)
            bounds=ev.evaluate_batch(x,xu,xv,src,coef)
            maximum=[max(a,b) for a,b in zip(maximum,bounds)]
        old=next(p['maxima_hex'] for p in sn['patches'] if (p['axis'],p['sign'],p['pu'],p['pv'])==(axis,sign,pu,pv))
        delta=[abs(F(x)-F(float.fromhex(y))) for x,y in zip(maximum,old)]
        compatible=all(d<=2*allowance[min(i,1)] for i,d in enumerate(delta))
        emit({'kind':'surface_patch','family':c,'index':[axis,sign,pu,pv],'nodes':1600,'maxima_hex':[a.hex() for a in maximum],'saved_maxima_hex':old,'bitwise_equal':[a.hex() for a in maximum]==old,'within_two_forward_error_budgets':compatible,'absolute_differences':[str(d) for d in delta]})
    pev=importlib.import_module(f'point_ev_{c}')
    data=json.loads((O/f'INPUT_{c}.json').read_text())
    fullcoef=np.array([[complex(*(float.fromhex(t) for t in a)) for a in row] for row in data['coefficient_components_hex']])
    pn=[json.loads(s) for s in (O/f'POINT_RUN_{c}.jsonl').read_text().splitlines()]
    n2=16;tt=(2*np.arange(n2)+1)*PI/(2*n2);nn=sincos(tt)[1]
    CM=np.stack([sincos(j*tt)[1]*(1/n2 if j==0 else 2/n2) for j in range(n2)])
    for ir,ik in [(0,0),(7,31),(4,16)]:
        ra=F(3,4)+F(ir,96);rb=ra+F(1,96);ka=F(2*c-1,2)+F(ik,32);kb=ka+F(1,32)
        rho=float((ra+rb)/2)+float((rb-ra)/2)*nn;kap=float((ka+kb)/2)+float((kb-ka)/2)*nn
        val=pev.values(np.repeat(rho,n2),np.tile(kap,n2),src,fullcoef).reshape(n2,n2)
        cc=(CM@val)@CM.T;hh=[[float(a).hex() for a in row] for row in cc]
        saved=next(p for p in pn if (p['ir'],p['ik'])==(ir,ik))
        diff=max(abs(F(float(cc[i,j]))-F(float.fromhex(saved['coefficients_hex'][i][j]))) for i in range(16) for j in range(16))
        emit({'kind':'point_rectangle','family':c,'index':[ir,ik],'nodes':256,'computed_max':float(np.max(abs(val))),'bitwise_equal':hh==saved['coefficients_hex'],'max_coefficient_difference':str(diff),'coefficients_hex':hh})
summary={'scope':'18 selected full surface patches and 18 selected full point rectangles; not an all-node replay','surface_nodes':18*1600,'point_nodes':18*256,'records':len(allresults),'all_bitwise_equal':all(r['bitwise_equal'] for r in allresults),'seconds':time.time()-started}
(OUT/'selected_nodes_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8');record('events',summary);print(json.dumps(summary),flush=True)
