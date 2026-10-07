"""Resolve the old trace of the specific large-direction apparent improvement.
Different source placement/resolution are independent diagnostics, not proofs.
"""
import math,cmath,json,time,hashlib
from pathlib import Path
from joint_response import Joint
from kernel_reference import qrsolve
from coupled_peak import Coupled
P=Path(__file__).resolve().parent
class SourceJoint(Joint):
    def __init__(self,sfc):
        super().__init__(64,96,193,321,65,256,1e-17);self.sfc=sfc
    def response(self,x):
        key=tuple(x[:5]+x[10:])
        if self.cache and self.cache[0]==key:return self.cache[1]
        src=[];nodes=[]
        for n,common in [(self.ni,False),(self.nc,True)]:
            for j in range(n):
                th=math.pi*(j+.5)/n;u=math.cos(th);r=(self.sfc if common else .8)*(self.cr(x,u) if common else self.radii(x,u)[0]);src.append((r*math.sin(th),r*u+(x[14] if common else 0)))
        for n,common in [(self.nfi,False),(self.nfc,True)]:
            for j in range(n):
                th=math.pi*j/(n-1);u=math.cos(th);r=self.cr(x,u) if common else self.radii(x,u)[0];nodes.append((r*math.sin(th),r*u+(x[14] if common else 0)))
        A=[self.row(r,z,src) for r,z in nodes];b=[-cmath.exp(1j*z) for r,z in nodes];c,qd,cs=qrsolve(A,b,self.reg)
        err=[sum(a*v for a,v in zip(row,c))-bb for row,bb in zip(A,b)];data=(src,c,err,qd,cs);self.cache=(key,data);return data
    def config(self):return {**super().config(),'source_factor_inner':.8,'source_factor_common':self.sfc}
def run():
    start=time.time();raw=(P/'LINEAR_HOSTILE.json').read_bytes();j=json.loads(raw);row=next(q for q in j['rows'] if q['fraction']==.1);y=row['y'];out=[]
    for sfc in [.8,.9]:
        C=Coupled();C.model=SourceJoint(sfc);m=C.model;x,c=C.split(y);resp=m.response(x);vi=[];vc=[];vt=[];mus=[-1+2*i/512 for i in range(513)]
        for u in mus:
            sn=math.sqrt(max(0,1-u*u));a=m.radii(x,u)[0];rc=m.cr(x,u);b=C.radius(u,c)
            vi.append(m.value(a*sn,a*u,resp));vc.append(m.value(rc*sn,x[14]+rc*u,resp));vt.append(m.value(b*sn,b*u,resp))
        M,V=C.mass(y,resp,40,10)
        r={'config':m.config(),'inner_fit_max':max(map(abs,resp[2][:m.nfi])),'common_fit_max':max(map(abs,resp[2][m.nfi:])),'inner_independent_max':max(map(abs,vi)),'common_independent_max':max(map(abs,vc)),'target_independent_max':max(map(abs,vt)),'target_rms':math.sqrt(sum(abs(z)**2 for z in vt)/len(vt)),'mass_40_10':M,'volume':V,'geometry_float':C.geometry(y,4097),'QR_min':resp[3],'scaled_coef_max':resp[4],'source':resp[0],'coefficients':[[z.real,z.imag] for z in resp[1]],'target_values':[[u,z.real,z.imag] for u,z in zip(mus,vt)],'inner_values':[[u,z.real,z.imag] for u,z in zip(mus,vi)],'common_values':[[u,z.real,z.imag] for u,z in zip(mus,vc)]};out.append(r)
        print(json.dumps({k:v for k,v in r.items() if not isinstance(v,list)}),flush=True)
    data={'status':'ACTUAL_FINITE_REFITS_NOT_CERTIFIED_UD','input_sha256':hashlib.sha256(raw).hexdigest(),'fraction':.1,'y':y,'reports':out,'elapsed':time.time()-start}
    (P/'HOSTILE_REFIT.json').write_text(json.dumps(data,indent=2))
if __name__=='__main__':run()
