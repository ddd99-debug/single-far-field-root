"""Repair the actual-response test, keeping the original source untouched.
Closer source surface, denser response, tighter old-wall penalty, two starts.
Still floating exploration, not an exterior inverse or a mathematical root.
"""
import response_search as rs
from response_search import math,json,ROOT
class Resolved(rs.Model):
    def __init__(self,L=4,ns=28,**kw):
        super().__init__(L=L,ns=44,nfit=113,nout=65,nphi=128,source_factor=.8,reg=1e-16)
    def evaluate(self,x):
        r,m=super().evaluate(x)
        # Source solve must not exchange a failed old wall for target decrease.
        r[2*self.nout:]=[100*z for z in r[2*self.nout:]]
        return r,m
rs.Model=Resolved
name=rs.sys.argv[1]
if name=='repair_a':x=json.loads((ROOT/'run_a.json').read_text())['x']
elif name=='repair_b':x=[math.log(3.8),.12,-.16,.06,.08,math.log(2.0),-.1,.15,0,0]
else:raise ValueError(name)
rs.run(name,x,L=4,steps=35)
