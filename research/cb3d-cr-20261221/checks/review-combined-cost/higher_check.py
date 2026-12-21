"""Independent checks on the symbolic parameters and the static trace calculation."""
from recurrence_check import *
m=S.symbols("m",positive=True,integer=True)
terms=[-1/(4*(m-1)),-1/(2*(m-2)),m/(4*(m-2)*(m-1))]
assert S.cancel(terms[0]*(m+1)+terms[1]*(m-1)-terms[2]*(m-3)+m/(m-1))==0
freq=[m+1,m-1,m-3]
e=[S.factor((-2*z+(1/(m-1) if j<2 else 0))/((m-5)**2-freq[j]**2)) for j,z in enumerate(terms)]
print("L.2 three coefficients:", *e)
am=S.factor(2*(2*(m-2)*e[0]+4*e[1]-2*(m-4)*e[2]))
bm=R(2,3)*m/(m-1)
assert S.cancel(am + m/((m-3)*(m-1)))==0
assert S.cancel(4*(m-4)/6+6+bm/am)==R(16,3)
print("L.4, L.5:",am,S.cancel(4*(m-4)/6+6+bm/am))
const=H.subs(B,0)+R(119,2880)*y**7+R(127,69120)*y**9
for a in [2,6,10]:
    t,c=trace(14,const,{a:1},op=lambda f:(X+R(1,4))*f,B=0)
    print("base",a,"resonant traces:", [t[j] for j in [2,6,10,14]])
    assert t[6]==0
    if a==2:assert S.expand(t[10]-(X+X**2)/405)==0
    if a==6:assert t[10]==0 and S.expand(t[14]-R(64,9009)-R(244,45045)*X+R(4,1287)*X**2)==0
    if a==10:assert t[14]==0
h=R(8,3)
r0=-2*(h+1+R(2,3))/(h+1-R(2,3))+1
r1=-(4*h+2)*r0-2*(h+3)+R(2,3)
print("M.6 ratios:",r0,r1)
assert (r0,r1)==(-R(17,9),R(358,27))
