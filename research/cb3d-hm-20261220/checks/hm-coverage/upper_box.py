from upper_scan import *
def profile(h,power=2,c=0.0,d=0.0):
 def graph(r,*args):
  x=1-r*r
  b=1-r**(2*power)
  u=-.5*x+h*b*b+c*x*x*r*r+d*x*x*r**4
  v=r-4*power*h*b*r**(2*power-1)+c*(2*r*x*x-4*r**3*x)+d*(4*r**3*x*x-4*r**5*x)
  return u,v
 return graph
def test(g,p,m,L,cap,low=-1.0):
 op.graph=g;b=op.Block(p,m);pen=b.pencil(0)
 v=approx(b,pen,L);v=v[(v.real>.05)&(v.real<cap)]
 z=v[np.argmax(v.imag)]
 top=v[(v.imag>low)]
 return list(map(float,[z.real,z.imag])),[[float(a.real),float(a.imag)] for a in top[np.argsort(-top.imag)]]
if __name__=="__main__":
 rng=np.random.default_rng(74073)
 with (root/"upper-box.jsonl").open("w",encoding="utf8") as fp:
  for j in range(200):
   h=rng.uniform(.6,3.5);power=int(rng.integers(1,6)); c=rng.uniform(-6,9);d=rng.uniform(-8,8);m=int(rng.integers(0,4))
   g=profile(h,power,c,d)
   f,q=g(np.linspace(0,1,1000))
   if min(f)<-.78 or int((np.diff(np.sign(f))!=0).sum())!=2:continue
   datum=dict(h=h,power=power,c=c,d=d,m=m)
   best,top=test(g,7,m,16,9.5,-.1)
   datum.update(best7=best,top7=top)
   if top:
    best,top=test(g,10,m,18,9.5,-.1)
    datum.update(best10=best,top10=top)
    if best[1]>=0:print(datum,flush=True)
   print(json.dumps(datum),file=fp,flush=True)
