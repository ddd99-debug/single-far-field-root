from ring_levels import *
def show(out,row):
    out.write(json.dumps(row,allow_nan=False)+'\n');out.flush()
def record(log,M,N,tilt,idx,radN):
    a,b=7.,13.
    for rings in [np.arange(8.,13.),np.linspace(7.4,12.6,5),np.linspace(7.4,12.6,6)]:
        E,D=data(a,b,rings,M,N,tilt)
        I,G,L=disk(E,D,a,b,rings,M,L=idx,N=radN)
        mi,x,m=opt(I+G)
        min0=opt(I)[2]
        show(log,['case',M,N,tilt,idx,radN,rings.tolist(),D[-1].max(),float(mi.min()),m@D[6],min0@D[6],m.tolist(),evaluate(E,D,x)])
        if len(rings)==5:
            for t,y in pairs(rings,D):
                show(log,['self',testpair(t,y,D,rings,I,G,[.01,.1,.5,1,2,3,4,6])])
        if len(rings)==6:
            h=np.array([3.,15.])
            t0=rootpole(h,rings,D,I,G)
            for t in [h,t0[0]]:
                val,e,slope,u,d,cost=sample(t,rings,D,I,G,N=7)
                show(log,['pole',t.tolist(),slope.tolist(),u.real.tolist(),u.imag.tolist(),e.tolist(),cost])
if __name__=='__main__':
    with open('ring_observations.jsonl','w') as log:
        for run in [(34,2048,.37,72,768),(46,4096,.26,96,1536),(58,4096,.45,128,2048)]:
            record(log,*run)
