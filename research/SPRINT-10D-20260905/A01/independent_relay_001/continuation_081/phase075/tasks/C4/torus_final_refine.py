import json,time,math,cmath
from pathlib import Path
out=Path(__file__).parent
summary=[]
for tag,np_,nt,sigma in [('fine80',80,24,.4),('depth30',64,20,.3)]:
 source=(out/'torus_scan_stdlib.py').read_text().replace('.65*a',repr(sigma)+'*a').replace('return dict(R=R,','return dict(coefficients=[[c.real,c.imag] for c in cc],source_locations=ys,R=R,')
 (out/(tag+'_source.py')).write_text(source)
 ns={'__name__':tag+'_source','__file__':str(out/(tag+'_source.py'))}
 exec(compile(source,str(out/(tag+'_source.py')),'exec'),ns)
 start=time.time();r=ns['run'](3.,.8,.15,.7,np_,nt);r.update(source_ratio=sigma,seconds=time.time()-start)
 cc=[complex(*c) for c in r['coefficients']];ys=r['source_locations'];dot=ns['dot'];surf=ns['surf'];G=ns['G'];d=(math.sin(.7),0.,math.cos(.7))
 q=[]
 for i in range(1025):
  x,n=surf(3.,.8,.15,2*math.pi*i/1024,1.59375)
  q.append(1j*dot(n,d)*cmath.exp(1j*dot(x,d))+sum(G(x,y,n)*c for y,c in zip(ys,cc)))
 r['robust_loop']={'theta':1.59375,'winding':sum(cmath.phase(b/a) for a,b in zip(q[:-1],q[1:]))/(2*math.pi),'min_abs':min(map(abs,q)),'max_phase_step':max(abs(cmath.phase(b/a)) for a,b in zip(q[:-1],q[1:])),'samples':[[z.real,z.imag] for z in q]}
 (out/(tag+'.json')).write_text(json.dumps(r,indent=2))
 s={k:v for k,v in r.items() if k not in ['coefficients','source_locations','robust_loop']}
 s['robust_loop']={k:v for k,v in r['robust_loop'].items() if k!='samples'}
 summary.append(s);print(json.dumps(s),flush=True)
 (out/'torus_final_refine_summary.json').write_text(json.dumps(summary,indent=2))
