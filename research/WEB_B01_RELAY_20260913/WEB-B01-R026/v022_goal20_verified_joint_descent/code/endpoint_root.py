from common import *
import argparse,time
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('9.92');H=I('9.92');J=6
mat=json.loads((RUN/'material_refined.json').read_text());dd=json.loads((RUN/'outer_arrays.json').read_text());arrr={k:[read_cp(x) for x in xs] for k,xs in dd['arrays'].items()};maj={k:iv(x) for k,x in dd['majorants'].items()};rads={k:I(x) for k,x in dd['majorant_radii'].items()}
du,dx,dy=[iv(x) for x in mat['joint_source_du_dx_dy']];dz=C(dx,dy);un=u+du;cn=C(un,v)
U,B,Qp,Vg,Qg=[arrr[k] for k in ('current','b_inc','plane','V','Q')]
p3=w.normalized_legendre(3).scale(H**3)
A1=[Vg[j]+cscale(B[j],C(du))+cscale(Qp[j],dz) for j in range(J+1)]
End=[U[j]+A1[j]+Qg[j] for j in range(J+1)]
Pu=lambda f,un: (f.r-f.i.scale(un/v)).scale(1/alpha)
Qu=lambda f,un: f.i.scale(1/v)-p3*Pu(f,un).scale(beta)
ps=[Pu(x,un) for x in End];qs=[Qu(x,un) for x in End]
Lu=(1+un.ab()/v)/(-alpha);Lq=1/v+beta*p3.norm()*Lu
factors={'current':I(1),'b_inc':du.ab(),'plane':cm(dz),'V':I(1),'Q':I(1)}
Z=I(0)
def tail(rr,der=0):
 out=Z
 for n,f in factors.items():
  r=rads[n];x=rr/r;M=f*maj[n]
  if der==0:t=M*x**(J+1)/(1-x)
  elif der==1:t=M/r*x**J*((J+1)-J*x)/(1-x)**2
  elif der==2:t=M/r**2*x**(J-1)*((J+1)*J/(1-x)+2*(J+1)*x/(1-x)**2+2*x*x/(1-x)**3)
  else:raise ValueError
  out+=t
 return ub(out)
def compose(xs,h,cap=900):
 y=xs[-1]
 for x in reversed(xs[:-1]):y=(y*h+x).crop(cap)
 return y
ball=I('1e-7');pt=ub(Lu*tail(ball));dp=ub((ps[1]-P.scalar(1)).norm()+sum((j*ps[j].norm()*ball**(j-1) for j in range(2,J+1)),Z)+Lu*tail(ball,1))
assert dp.hi<I('.01').lo
assert (ps[0].norm()+dp*ball+pt).hi<ball.lo
print('ROOT_GATE',ps[0].norm().approx(),dp.approx(),pt.approx(),flush=True)
h=P()
for n in range(5):
 h=(h-compose(ps,h)).crop(900)
 print('ROOT_ITERATION',n,h.norm().approx(),flush=True)
 assert h.norm().hi<ball.lo
# local defect plus entire Taylor tails, not a numerical fixed point assertion
hn=h.norm();perr=ub((compose(ps,h).norm()+Lu*tail(hn))/(1-dp));truehn=ub(hn+perr)
m=compose(qs,h);qder=ub(sum((j*qs[j].norm()*truehn**(j-1) for j in range(1,J+1)),Z)+Lq*tail(truehn,1))
merror=ub(qder*perr+Lq*tail(hn));mf=m.add_error(merror)
Hc=P.scalar(alpha*v)+p3.scale(beta*v*(uc-un));g=Hc*mf
result={'scope':'Full finite endpoint field evaluated on its entire exact constant-projection root; NOT yet the true inner-Dirichlet endpoint field','H':H.dump(),'source_du_dx_dy':[x.dump() for x in (du,dx,dy)],'radial_jets':{'p':[x.dump() for x in ps],'balanced_q':[x.dump() for x in qs]},'candidate_root':h.dump(),'candidate_root_error':perr.dump(),'candidate_root_norm':truehn.dump(),'candidate_root_lipschitz':dp.dump(),'balanced_phase_q_derivative_bound':qder.dump(),'balanced_phase_q_at_candidate_root':m.dump(),'balanced_phase_q_error':merror.dump(),'candidate_phase_g':g.dump(),'candidate_m_norm':mf.norm().dump(),'candidate_g_norm':g.norm().dump(),'full_inner_correction_included':False,'entire_inner_defect_bound':ub(iv(mat['old_r0_bound'])+iv(mat['e1_bound'])+iv(mat['e2_bound'])+iv(mat['third_material_trace_remainder_r3'])).dump(),'input_sha256':{p.name:fhash(p) for p in [RUN/'material_refined.json',RUN/'outer_arrays.json']}}
print('END_CANDIDATE_Q',mf.norm().approx(),'G',g.norm().approx(),'ROOT_ERR',perr.approx(),'QDER',qder.approx(),flush=True)
for i in sorted(range(len(g.a)),key=lambda i:abs(g.a[i]),reverse=True)[:10]:print('G_COEFF',i,I(g.a[i],raw=True).approx(),flush=True)
(args.out/'endpoint_candidate_root.json').write_text(json.dumps(result))
