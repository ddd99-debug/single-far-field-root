from pathlib import Path
import importlib.util,json
from decimal import Decimal as D
p=Path(__file__).resolve().parent
s=p.joinpath('mixlib2.py').read_text(encoding='utf-8')
beg=s.index('    h=[D(0)]*(N+1);hist=[]')
end=s.index('    last_iteration_error=err',beg)
code='''    mat=[[(-rows[i].get(j,D(0))+(D(1) if i==j else D(0))) for j in range(N+1)]+[g[i]] for i in range(N+1)]
    det=D(1);pivot_min=None
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]))
        if z!=j:mat[z],mat[j]=mat[j],mat[z];det=-det
        pv=mat[j][j];det*=pv;pivot_min=abs(pv) if pivot_min is None else min(pivot_min,abs(pv))
        if pv==0:raise ArithmeticError('zero finite pivot')
        for i in range(j+1,N+1):
            fac=mat[i][j]/pv
            if fac:
                for c in range(j,N+2):mat[i][c]-=fac*mat[j][c]
    h=[D(0)]*(N+1)
    for j in range(N,-1,-1):h[j]=(mat[j][-1]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
    err=max(abs(h[i]-g[i]-sum(v*h[j] for j,v in rows[i].items() if j<=N)) for i in range(N+1));it=0;hist=[]
    original_det_sign=1
    for nn in range(N+1):
        if entry(nn+3,nn)<0:original_det_sign=-original_det_sign
    if det<0:original_det_sign=-original_det_sign
'''
s=s[:beg]+code+s[end:]
s=s.replace("'N':N,","'N':N,'bulk_det_sign':original_det_sign,'normalized_det':str(det),'pivot_min':str(pivot_min),")
p.joinpath('corelib.py').write_bytes(s.encode('utf-8'))
spec=importlib.util.spec_from_file_location('corelib17',p/'corelib.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
out=[]
for uu in ['0','.01','.02','.03','.04','.05','.06','.07','.08','.09','.1']:
    u=D(uu);eps=D('.1');r0=m.run(48,eps,u,False);r1=m.run(48,eps,u,True)
    a,b=map(D,r0['defects_rows012'][1:]);c,d=map(D,r1['defects_rows012'][1:]);det=a*d-b*c
    item={'u':uu,'v':'.1','bulk_det_sign':r0['bulk_det_sign'],'compat_det':str(det),'augmented_det_sign':r0['bulk_det_sign']*(1 if det>0 else -1),'residual':r0['last_iteration_error'],'compat':[[str(a),str(c)],[str(b),str(d)]],'scope':'FINITE EXPLORATION ONLY'}
    out.append(item);print(json.dumps(item),flush=True)
p.joinpath('coreprobe.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
