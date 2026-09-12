from pathlib import Path
import json,importlib.util
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
s=p.joinpath('c2.py').read_text(encoding='utf-8').split('eq=Eq(80);')[0]
p.joinpath('c2lib.py').write_bytes(s.encode('utf-8'))
spec=importlib.util.spec_from_file_location('c2r17',p/'c2lib.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
D,Z=m.D,m.Z
old=json.loads(p.joinpath('C2.json').read_text(encoding='utf-8'))[-1];u=D(old['u']);eq=m.Eq(100)
cs,sn=D(old['cos_chi']),D(old['sin_chi']);J=[D(x) for x in old['second_compat_rows012'][1:]]
def det2(a,b):return a[0]*b[1]-a[1]*b[0]
cols=[]
for l in [1,2,4]:
    base=Z(eq.jb[l])-eq.E[l]*eq.ja[l]
    for ph in [Z(1),Z(0,1)]:
        f=[Z()]*(eq.lim+1);f[l]=base*ph
        C=eq.run(u,[f])[1];cols.append({'l':l,'phase':ph.out(),'C':[r[0] for r in C[1:]]})
left,right=max(((i,j) for i in range(len(cols)) for j in range(i+1,len(cols))),key=lambda ij:abs(det2(cols[ij[0]]['C'],cols[ij[1]]['C'])))
A,B=cols[left]['C'],cols[right]['C'];dd=det2(A,B)
controls=[det2([-x for x in J],B)/dd,det2(A,[-x for x in J])/dd]
step=D('1e-10');Cm=eq.run(u-step)[1];Cp=eq.run(u+step)[1];C0=eq.run(u)[1]
cu=[((rp[0]-rm[0])*cs+(rp[1]-rm[1])*sn)/(2*step) for rp,rm in zip(Cp[1:],Cm[1:])]
cchi=[-r[0]*sn+r[1]*cs for r in C0[1:]]
gauge_det=det2(cu,cchi)
gauge=[det2([-x/2 for x in J],cchi)/gauge_det,det2(cu,[-x/2 for x in J])/gauge_det]
out={'scope':'AUTHOR FINITE TEST; no all-mode interval certificate of these NEW second-order values','u':str(u),'incidence_columns':[dict(c,C=[str(x) for x in c['C']]) for c in cols],'selected_columns':[left,right],'selected_determinant':str(dd),'q_second_derivative_control_coefficients':[str(x) for x in controls],'remaining_second_residual':[str(J[j]+controls[0]*A[j]+controls[1]*B[j]) for j in range(2)],'base_gauge_Cu':[str(x) for x in cu],'base_gauge_Cchi':[str(x) for x in cchi],'base_gauge_determinant':str(gauge_det),'base_gauge_first_jet_repair':[str(x) for x in gauge],'limits':'Finite q2 controls preserve W first field; base-gauge repair changes W by u_prime partial_u U0+chi_prime iU0 and cannot be called the same first field. Neither proves convergence or a nonzero-parameter pair.'}
p.joinpath('C2_FIX.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
print(json.dumps(out),flush=True)
