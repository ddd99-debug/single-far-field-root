from pathlib import Path
import json,hashlib,time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
old=(p/'F.md').read_bytes().decode().replace('\r\n','\n')
code=old.split('```python\n',1)[1].split('\n```',1)[0]
code=code.split('answers=[solve_point',1)[0]
code=code.replace("cover(D('.08'),D('.09'))",'').replace('q0,p0=precondition(D(0),D(0));assert q0<1','')
ns={};exec(compile(code,'full_radial_matrix_foundation','exec'),ns)
(p/'rad.py').write_bytes(code.encode())
I=ns['I'];D=ns['D'];F=ns['F'];A=ns['A'];rhs=ns['rhs'];row=ns['row'];mm=ns['mm'];M=ns['M'];er=ns['er'];ei=ns['ei'];N=ns['N'];L=ns['L'];UP=ns['UP'];gamma=ns['gamma'];alpha=ns['alpha'];beta=ns['beta'];v=ns['v'];df=ns['df']
def appsolve(rows,force):
    mat=[[rows[n].get(c,I(0)).mid() for c in range(N+1)]+[force[n].mid()] for n in range(N+1)]
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]));assert mat[z][j]!=0
        mat[j],mat[z]=mat[z],mat[j];pv=mat[j][j]
        for i in range(j+1,N+1):
            f=mat[i][j]/pv
            if f:
                for c in range(j,N+2):mat[i][c]-=f*mat[j][c]
    h=[D(0)]*(N+1)
    for j in range(N,-1,-1):h[j]=(mat[j][-1]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
    return h
def a2(r,c):return beta*sum((mm(r,j)*ei[j]*mm(j,c) for j in M[c]),I(0))
def a1(r,c,u):return (alpha*ei[r]+beta*ei[c])*mm(r,c)+2*u*a2(r,c)
def r1(r):return beta*sum((mm(r,c)*ns['fi'][c] for c in range(max(0,r-3),r+4)),I(0))/gamma
um=I('.085');rr=[row(n,um) for n in range(N+1)];rows=[r for r,g in rr]
h0=appsolve(rows,[g[0] for r,g in rr])
force=[]
for n in range(N+1):
    r=n+3;den=ns['D0'][n] if n<L else A(r,n,um)
    force.append((r1(r)-sum((a1(r,c,um)*I(h0[c]) for c in range(max(0,n-3),min(N,n+9)+1)),I(0)))/den)
h1=appsolve(rows,force)
(p/'h.json').write_bytes(json.dumps({'u':'0.085','h0':[str(x) for x in h0],'h1':[str(x) for x in h1]},indent=2).encode())
def poly(r):
    cs=range(max(0,r-6),min(N,r+6)+1)
    q0=sum((A(r,c,um)*I(h0[c]) for c in cs),I(0))-rhs(r,um,0)
    q1=sum((A(r,c,um)*I(h1[c])+a1(r,c,um)*I(h0[c]) for c in cs),I(0))-r1(r)
    q2=sum((a1(r,c,um)*I(h1[c])+a2(r,c)*I(h0[c]) for c in cs),I(0))
    q3=sum((a2(r,c)*I(h1[c]) for c in cs),I(0))
    return [q0,q1,q2,q3]
polys=[poly(n+3) for n in range(N+4)]
cp=poly(1)
ui=I('.08','.09');delta=I('.005')
res=I(F(20000*70**(N+4),df(2*(N+4)-1))).hi
where=-1
for n,co in enumerate(polys):
    den=ns['D0'][n] if n<L else A(n+3,n,ui)
    val=sum((I(x.mag())*delta**j for j,x in enumerate(co)),I(0))/I(min(abs(den.lo),abs(den.hi)))
    assert not den.lo<=0<=den.hi
    if val.hi>res:res=val.hi;where=n
err=(I(8)*I(res)).hi
cs=range(0,8)
rowsum=sum((I(A(1,c,ui).mag()) for c in cs),I(0))
variation=sum((I(cp[j].mag())*delta**j for j in range(1,4)),I(0))
extra=variation+rowsum*I(err)
bound=cp[0]+I(-extra.hi,extra.hi)
out={'claim':'full parameter C00 enclosure with fixed N200 linear polynomial approximate solution and analytic infinite residual','parameter':['.08','.09'],'mid':'.085','N':N,'uniform_inverse_upper_used':'8 (5.623/(1-.288140)<8 from full carrying proof)','normalized_residual_upper':str(res),'max_row_n':where,'solution_error_upper':str(err),'center_C00':cp[0].out(),'C00_variation_upper':str(variation.hi),'low_row_sum_upper':str(rowsum.hi),'C00_enclosure':bound.out(),'positive':bound.lo>0,'source_sha256':hashlib.sha256((p/'F.md').read_bytes()).hexdigest()}
(p/'ODD.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out),flush=True)
