#!/usr/bin/env python3
"""Full chosen-resolution residual with a lower-resolution numerical Jacobian.
Neither the Jacobian nor finite collocation zero is an infinite-dimensional certificate.
"""
import argparse,json,time
from pathlib import Path
import mpmath as mp
from continue_two_walls import Model,solve
p=argparse.ArgumentParser();p.add_argument('--state',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--amplitude',default=None);p.add_argument('--M',type=int,default=256);p.add_argument('--JM',type=int,default=104);p.add_argument('--Q',type=int,default=112);p.add_argument('--dps',type=int,default=110)
a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);mp.mp.dps=a.dps;s=json.loads(a.state.read_text());N=s['N'];x=[mp.mpf(v) for v in s.get('next_unknowns',s['unknowns'])];oldamp=mp.mpf(s['amplitude']);amp=mp.mpf(a.amplitude) if a.amplitude else oldamp
if amp!=oldamp:
 for j in list(range(N))+[N+1,N+2]:x[j]*=amp/oldamp
start=time.time();m=Model(N,a.M,a.Q);r,_,d,ac,h=m.evaluate(x,amp,False);print('FULL_RESIDUAL',d,flush=True)
state={'amplitude':str(amp),'unknowns':[mp.nstr(v,a.dps) for v in x],'outgoing_corrections':[[mp.nstr(mp.re(v),a.dps),mp.nstr(mp.im(v),a.dps)] for v in ac],'outer_nodes':[mp.nstr(v,a.dps) for v in m.xo],'outer_displacements':[mp.nstr(v,a.dps) for v in h],'diagnostic':d,'N':N,'M':a.M,'Q':a.Q,'dps':a.dps,'finite_system_converged':max(abs(v) for v in r)<abs(amp)*mp.mpf('1e-24'),'full_physical_zero_certified':False,'approximate_jacobian_M':a.JM}
if not state['finite_system_converged']:
 jmodel=Model(N,a.JM,a.Q);_,J,jd,_,_=jmodel.evaluate(x,amp,True)
 for i in range(J.rows):J[i,N]/=abs(amp)
 step,history=solve(J,-r,mp.mpf('1e-55'));step[N]/=abs(amp)
 damping=min(mp.mpf(1),mp.mpf('.1')/abs(step[N])) if abs(step[N])>1 else mp.mpf(1)
 state['next_unknowns']=[mp.nstr(x[i]+damping*step[i],a.dps) for i in range(len(x))];state['step_u']=mp.nstr(step[N],40);state['step_geometry_max']=mp.nstr(max(abs(step[j]) for j in range(N)),40);state['damping']=str(damping);state['preconditioner_refinement']=history
 print('STEP u',state['step_u'],'geometry',state['step_geometry_max'],flush=True)
state['seconds']=time.time()-start;(a.out/'state.json').write_text(json.dumps(state,indent=2));print('SAVED seconds',state['seconds'],'finite_convergence',state['finite_system_converged'],'physical_certificate',False,flush=True)
