"""Exact rational Bernstein geometry bounds for frozen current nonzonal family."""
from fractions import Fraction as F
from pathlib import Path
import math,json
OUT=Path(__file__).resolve().parent
BETA=[['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2'],['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']]
DIR=[[59,-42,19,1,-11],[-59,39,24,-78,35]]
def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def scale(a,c):return [v*c for v in a]
def mul(a,b):
 r=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r
def derivative(a):return [i*a[i] for i in range(1,len(a))]
def power(a,n):
 r=[F(1)]
 for _ in range(n):r=mul(r,a)
 return r
def compose(a,b):
 r=[F(0)]
 for v in a[::-1]:r=add(mul(r,b),[v])
 return r
def bern(a,n=None):
 n=max(len(a)-1,n or 0);return [sum(a[j]*F(math.comb(i,j),math.comb(n,j)) for j in range(min(i,len(a)-1)+1)) for i in range(n+1)]
def split(a):
 rows=[a]
 while len(rows[-1])>1:rows.append([(x+y)/2 for x,y in zip(rows[-1],rows[-1][1:])])
 return [r[0] for r in rows],[r[-1] for r in rows[::-1]]
def extrema(a,depth=8):
 cells=[bern(compose(a,[F(-1),F(2)]))]
 for _ in range(depth):cells=[c for row in cells for c in split(row)]
 return min(min(c) for c in cells),max(max(c) for c in cells)
P=[[F(1)],[F(0),F(1)]]
for l in range(1,4):P.append(scale(add(scale(mul([0,1],P[-1]),2*l+1),scale(P[-2],-l)),F(1,l+1)))
rows=[]
for side in range(2):
 r=[F(6)]
 for j,b in enumerate(BETA[side]):r=add(r,scale(mul(power([F(1,2),F(1,2)],j),power([F(1,2),F(-1,2)],8-j)),F(b)*math.comb(8,j)))
 h=mul([1,0,-1],sum_poly:= [F(0)])
 a=[F(0)]
 for p,d in zip(P,DIR[side]):a=add(a,scale(p,F(d,100)))
 h=mul([1,0,-1],a);hb=extrema(h)
 for t in [F(1,4),F(1,2),F(1),F(3,2),F(2)]:
  rm=add(r,scale(h,-t));rp=add(r,scale(h,t));bounds=[extrema(v) for v in [rm,rp]]
  lo=min(v[0] for v in bounds);hi=max(v[1] for v in bounds)
  # Any own protected-ball ray has 1-mu²<=1/484; sum|Aj| bound suffices there.
  capdis=t*sum(abs(F(d,100)) for d in DIR[side])/484
  record={'side':side,'abs_t':str(t),'radius_lo':str(lo),'radius_hi':str(hi),'radius_lo_display':float(lo),'radius_hi_display':float(hi),'own_ball_radial_margin':str(F(1,20)-capdis),'opposite_ball_margin':str(F(37,4)-hi),'direction_sup_bound':str(max(abs(v) for v in hb)),'radius_between_39_10_and_8':lo>F(39,10) and hi<8,'direction_sup_lt_501_500':max(abs(v) for v in hb)<F(501,500),'center_radial_admissible':lo>0,'protected_exclusive_balls':F(1,20)>capdis and hi<F(37,4)}
  rows.append(record)
rec={'scope':'EXACT rational Bernstein certificates for radial positivity and fixed exclusive balls; no response assertion, with support/reach/cost consequences derived in PROOF.md','beta_exact_strings':BETA,'direction_hundredths':DIR,'depth':8,'rows':rows,'all_radius_and_speed_checks':all(r['radius_between_39_10_and_8'] and r['direction_sup_lt_501_500'] for r in rows),'reach_lower_using_pi_squared_lt_10':str(4*F(39,10)**2/F(3140)),'reach_lower_gt_1_60':4*F(39,10)**2/F(3140)>F(1,60)}
(OUT/'EXACT_GEOMETRY.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))
