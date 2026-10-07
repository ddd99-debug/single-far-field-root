"""Hostile repair: penalize peak target defects rather than only mean square.
Same unit plane and fully refitted inner numerical response; no new field load.
"""
import response_search as rs
from response_search import json,ROOT
class Peak(rs.Model):
    def __init__(self,L=4,ns=28,**kw):
        super().__init__(L=L,ns=44,nfit=113,nout=65,nphi=128,source_factor=.8,reg=1e-16)
    def evaluate(self,x):
        r,meta=super().evaluate(x);n=self.nout
        # r contains U/sqrt(n). Multiplying each complex pair by |U|^3
        # makes the squared norm exactly mean |U|^8 before old-wall terms.
        for j in range(n):
            w=(n*(r[j]*r[j]+r[n+j]*r[n+j]))**1.5
            r[j]*=w;r[n+j]*=w
        r[2*n:]=[100*z for z in r[2*n:]]
        return r,meta
rs.Model=Peak
x=json.loads((ROOT/'repair_b.json').read_text())['x']
rs.run('peak_c',x,L=4,steps=35)
