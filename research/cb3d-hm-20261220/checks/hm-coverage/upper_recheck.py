from upper_nonradial import *
def top_sensitivity():
 data=[json.loads(x) for x in (root/'upper-scan.jsonl').read_text().splitlines()]
 v=max((x for x in data if x['points']),key=lambda x:x['points'][0][1])
 k=complex(*v['points'][0])
 op.graph=shape(v['h'],v['power'])
 for p in [6,8,10]:
  b=op.Block(p,v['m'])
  pen=b.pencil(0)
  for L in [13,16,19]:
   z=approx(b,pen,L=L)
   z=z[np.argmin(abs(z-k))]
   yield dict(seed=v,p=p,L=L,rootnear=[z.real,z.imag],dist=abs(z-k),
              full_svmin=la.svdvals(b.mat(k,pen))[-1])
def nonradial_sensitivity():
 data=[json.loads(x) for x in (root/'upper-nonradial.jsonl').read_text().splitlines()]
 v=max(data,key=lambda x:x['best'][1])
 k=complex(*v['best'])
 g=profile(v['h'],v['power'],v['c'],v['d'])
 for p,m in [(5,3),(6,3),(6,4),(7,4)]:
  b=Nonradial(p,m)
  pen=b.pencil(g,v['coef'])
  a=newton(b,pen,k)
  yield dict(seed=v,p=p,m=m,steps=a)
if __name__=='__main__':
 with (root/'upper-recheck.jsonl').open('w',encoding='utf8') as fp:
  for test in (top_sensitivity,nonradial_sensitivity):
   for entry in test():
    print(entry,flush=True)
    print(json.dumps(entry),file=fp,flush=True)
