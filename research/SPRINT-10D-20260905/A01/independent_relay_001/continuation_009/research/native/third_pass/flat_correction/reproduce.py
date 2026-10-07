"""Finite exact checks and primary-source text extraction only.

No finite computation here verifies FC1--FC4 or the original inverse problem.
Run with the already installed interpreter from the isolated workspace root.
"""
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path
import json

ROOT = Path.cwd().resolve()
REF = ROOT / 'data/relay001/continuation_009_third_pass.refs/flat_correction'
LOG = ROOT / 'logs/relay001/continuation_009_third_pass/flat_correction'

def add(a, b):
    n=max(len(a),len(b))
    return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(n)]

def scale(a,c): return [F(c)*v for v in a]
def shift(a): return [F(0)]+a
def mul(a,b):
    q=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): q[i+j]+=x*y
    return q
def derivative(a): return [i*a[i] for i in range(1,len(a))]
def integral(a): return sum((2*x/F(i+1) for i,x in enumerate(a) if i%2==0),F(0))

P=[[F(1)],[F(0),F(1)]]
for l in range(1,10):
    P.append(scale(add(scale(shift(P[l]),2*l+1),scale(P[l-1],-l)),F(1,l+1)))

moments=[]
for l in range(1,11):
    for j in range(1,11):
        value=integral(mul([F(1),F(0),F(-1)],mul(derivative(P[l]),derivative(P[j]))))
        expected=F(2*l*(l+1),2*l+1) if l==j else F(0)
        assert value==expected,(l,j,value,expected)
        moments.append({'l':l,'j':j,'value':str(value)})

# In units kappa_R/R, the second-order scalar Taylor contribution on g=3ez
# is -g1^2 + 9z*g1 = 18 z^2. Adding g2=-18 z^2 cancels it.
g1=[F(0),F(3)]
second=add(scale(mul(g1,g1),-1),scale(shift(g1),9))
assert second==[F(0),F(0),F(18)]
assert add(second,[F(0),F(0),F(-18)])==[F(0),F(0),F(0)]

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style'): self.skip+=1
        if self.skip: return
        if tag=='math':
            alt=dict(attrs).get('alttext')
            if alt: self.parts.append('\n[MATH '+alt+']\n')
        if tag in ('p','div','section','tr','h1','h2','h3'): self.parts.append('\n')
    def handle_endtag(self,tag):
        if tag in ('script','style') and self.skip: self.skip-=1
    def handle_data(self,data):
        if not self.skip: self.parts.append(data)

extracted=[]
for name in ['DLMF_10_19','DLMF_14_7']:
    src=REF/(name+'.html'); parser=Text()
    parser.feed(src.read_text(encoding='utf-8'))
    dst=REF/(name+'.txt')
    dst.write_text(''.join(parser.parts),encoding='utf-8')
    extracted.append(str(dst.relative_to(ROOT)))

out={'scope':'Finite exact algebra only; not proof verification',
     'arithmetic':'fractions.Fraction, exact rational',
     'moment_checks':moments,
     'implicit_second_order_coefficient':'18 z^2 before correction, zero after -18 z^2',
     'extracted_primary_texts':extracted,
     'status':'PASS_FINITE_IDENTITIES_ONLY'}
LOG.mkdir(parents=True,exist_ok=True)
(LOG/'exact_checks.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':out['status'],'checks':len(moments)+2,'log':str((LOG/'exact_checks.json').relative_to(ROOT))}))
