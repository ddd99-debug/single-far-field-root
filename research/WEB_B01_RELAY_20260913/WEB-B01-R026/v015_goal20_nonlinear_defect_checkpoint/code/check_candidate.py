#!/usr/bin/env python3
"""Oversampling diagnostics of a saved finite outgoing field. Not a zero certificate."""
import argparse,json,time
from pathlib import Path
import mpmath as mp
from continue_two_walls import Model,leg,gauss

def main():
 p=argparse.ArgumentParser();p.add_argument('--state',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--points',type=int,default=256);p.add_argument('--dps',type=int,default=160);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 s=json.loads(a.state.read_text());mp.mp.dps=a.dps
 # Use only the stored field: no new inner collocation solve.
 m=Model(s['N'],s['M'],8);N=s['N'];u=mp.mpf(s['unknowns'][N]);z=mp.mpc(*[mp.mpf(x) for x in s['unknowns'][N+1:N+3]])/m.scale
 kk=[mp.mpf(v) for v in s['unknowns'][:N]];aa=[mp.mpc(*map(mp.mpf,v)) for v in s['outgoing_corrections']]
 xs,ws=gauss(a.points); rows=[];fluxin=mp.mpf(0);fluxout=mp.mpf(0)
 for idx,mu in enumerate(xs+[mp.mpf(-1),mp.mpf(0),mp.mpf(1),mp.mpf(1)/3,mp.mpf(3)/5]):
  ps=leg(mu,max(m.MV,N+4));ri=m.a+mp.fsum(kk[n]*ps[n] for n in range(N));va=m.base(ri,mu,ps,u,z)
  ui=va[0]+mp.fsum(aa[n]*va[4][n] for n in range(m.M));uir=va[1]+mp.fsum(aa[n]*va[5][n] for n in range(m.M))
  hh=mp.mpf(0)
  for it in range(12):
   vb=m.base(m.b+hh,mu,ps,u,z);uo=vb[0]+mp.fsum(aa[n]*vb[4][n] for n in range(m.M));uor=vb[1]+mp.fsum(aa[n]*vb[5][n] for n in range(m.M))
   b=(mp.re(uo)-u/m.v*mp.im(uo))/m.alpha;db=(mp.re(uor)-u/m.v*mp.im(uor))/m.alpha
   if abs(b)<mp.mpf(10)**(-a.dps+30):break
   hh-=b/db
  rows.append({'mu':mp.nstr(mu,60),'inner_value':[mp.nstr(mp.re(ui),60),mp.nstr(mp.im(ui),60)],'inner_abs':mp.nstr(abs(ui),35),'outer_value':[mp.nstr(mp.re(uo),60),mp.nstr(mp.im(uo),60)],'outer_abs':mp.nstr(abs(uo),35),'h':mp.nstr(hh,60),'scalar_derivative':mp.nstr(db,35)})
 out={'input_state':str(a.state),'N':N,'M':m.M,'original_inner_grid':s['M'],'independent_gauss_points':a.points,'dps':a.dps,
      'max_inner_sample':max(rows,key=lambda r:mp.mpf(r['inner_abs'])), 'max_outer_sample':max(rows,key=lambda r:mp.mpf(r['outer_abs'])),
      'rational_points':rows[-5:],'rows':rows,'full_physical_zero_certified':False,'uniform_enclosure':False}
 (a.out/'oversampling.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print('max_inner',out['max_inner_sample']);print('max_outer',out['max_outer_sample']);print('rational points',rows[-5:])
if __name__=='__main__':main()
