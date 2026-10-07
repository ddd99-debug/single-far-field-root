import math,json
from pathlib import Path
bp=list(map(float,['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']))
bm=list(map(float,['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']))
def radial(mu,c,b):
 lo,hi=3.8,10.
 for _ in range(48):
  s=(lo+hi)/2;q=math.sqrt(s*s+c*c-2*c*s*mu);t=((s*mu-c)/q+1)/2;r=6+sum(b[j]*math.comb(8,j)*t**j*(1-t)**(8-j) for j in range(9))
  if q<r:lo=s
  else:hi=s
 return (lo+hi)/2
rows=[(mu,radial(mu,2,bp)-radial(mu,-2,bm)) for mu in [-1+2*j/1000 for j in range(1001)]]
print(json.dumps({'max':max(rows,key=lambda q:q[1]),'min':min(rows,key=lambda q:q[1])}))
