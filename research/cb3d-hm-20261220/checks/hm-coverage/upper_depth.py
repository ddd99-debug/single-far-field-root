from upper_box import *
def seed():
 return 3.2838434901070785,5,-1.9759936431806713,-0.0709635384575531
if __name__=='__main__':
 with (root/"upper-depth.jsonl").open("w",encoding="utf8") as fp:
  for h in [1.5,2.,3.28,4.,5.,6.,8.,10.,14.,20.]:
   for p in [7,10,13,16]:
    op.graph=profile(h,*seed()[1:])
    b=op.Block(p,1); pen=b.pencil(0)
    z=3.83+(1.3-.8j)/max(1.5,h)**2
    a=newton(b,pen,z)
    print(h,p,a[-1],flush=True)
    print(json.dumps(dict(h=h,p=p,init=[z.real,z.imag],steps=a)),file=fp,flush=True)
