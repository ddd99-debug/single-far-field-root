"""Smooth admissible whole-wall repairs of the finite-wave candidate.
Uses the saved fully coupled discrete response, never free source charges.
Every repaired radius is an analytic periodic function, not a clipped grid.
"""
import math,json,pathlib,argparse
from finite_wave_diagnostic import PI,perturb,field
def run(state,nt=24,np=32):
    st=state['inner'];src=[(tuple(y),) for y in st['sources']];qs=[complex(*q) for q in st['charges']]
    allrows=[[] for _ in range(7)];rsteps=[[] for _ in range(7)];phase=[[] for _ in range(7)]
    for it in range(nt):
      t=2*PI*(it+.231)/nt
      for ip in range(np):
        p=2*PI*(ip+.317)/np;b=2+PI+perturb(t,p)[0];r=b
        er=(math.cos(t)*math.cos(p),math.cos(t)*math.sin(p),math.sin(t))
        for j in range(7):
          x=((7+r*math.cos(t))*math.cos(p),(7+r*math.cos(t))*math.sin(p),r*math.sin(t))
          u,q=field(x,src,qs,er)
          allrows[j].append(abs(u));rsteps[j].append(r-b)
          phase[j].append(abs((u*q.conjugate()).imag)/math.sqrt(abs(q)**2+.01))
          # Smooth real response step, stays in |r-b|<1.4 for every angle.
          # Positive regularizer makes every operation analytic even q=0.
          raw=(u*q.conjugate()).real/(abs(q)**2+.01)
          r=b+1.4*math.tanh((r-b-raw)/1.4)
    def stats(v):
      return {'min':min(v),'max':max(v),'rms':math.sqrt(sum(x*x for x in v)/len(v))}
    return {'exact_admissibility':'All iterates are smooth periodic radii; |r-(2+pi+h)|<1.4, so clearance from inner wall >pi-1.4, radius<2+pi+.37+1.4<7. Thus both exterior and torus hole remain connected. This is an exact property of the finite-source-induced candidate geometry, not exact physical matching.','field_status':'The fixed inner total field is MFS approximate; no certified physical error bound. Independent baseline outer response is saved separately. No farfield after repair is inferred.','nt':nt,'np':np,'iterations':[{'j':j,'trace':stats(allrows[j]),'radial_offset':stats(rsteps[j]),'phase_component':stats(phase[j])} for j in range(7)]}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('state');ap.add_argument('out');args=ap.parse_args()
    ans=run(json.loads(pathlib.Path(args.state).read_text()));pathlib.Path(args.out).write_text(json.dumps(ans,indent=2));print(json.dumps(ans,indent=2))

