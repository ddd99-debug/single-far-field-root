# Complete angular-energy obstruction at the finite decreasing departure

Status: AUTHOR_RESEARCH pending independent audit and fresh submission.
Original problem UNRESOLVED. The radial Poincare and positive-weight
identities are classical methods, not priority claims. The new carrying
input proposed here is their exact application to the complete current
physical pair after a finite real correction beyond the old width test.

## Exact pair and statement

Use normalized y=k O^T x with Oe3=d; k,d and the coefficient-one incident
plane remain fixed in physical coordinates. Set c_plus=2e3,c_minus=-2e3.
For mu=omega3 let r_j(mu)=6+sum_(l=0)^8 beta_jl B_l^8((mu+1)/2).
The obstacles are the complete radial solids about their own centers.
The following strings are exact rational numbers:

    beta_plus=[-0.10847225390155567,1.8,1.0625338804389408,
               -0.2,-0.2,-0.2,-0.2,-0.2,1.0000000000000004]
    beta_minus=[-0.2,0.6459301464936247,-0.2,-0.2,-0.2,
                -0.2,-0.2,1.8,1.8].

Let Omega=D_plus minus closure(D_minus). For every complex v in H01(Omega),

    integral_Omega |grad v|² > (1001/1000) integral_Omega |v|²

when v is nonzero. In particular the COMPLETE Dirichlet spectrum is above
frequency one. The two actual original-unit-plane far fields cannot agree.
In physical coordinates the spectral bound is (1001/1000)k².

Both directed origin-ray widths exceed pi: the positive axial difference is
8000000000000001/2500000000000000 and the negative axial difference is
390847225390155567/10^17. Thus the old maximum-width<=pi test does not
establish this exclusion. The new angular term does. This does not rule out
the whole broad beta box, arbitrary further controls, or original obstacles
outside this specified geometry. A decreasing nonzero far-field residual
is completely consistent with this exclusion.

## 1. Whole geometry and true origin rays

All coefficients lie in[-1/5,9/5]. Bernstein positivity gives
29/5<=r<=39/5 and |r'(mu)|<=8. The radial surfaces are analytic embedded
spheres. Each contains B_(19/5)(0) and is contained in B_(49/5)(0).
For its center c e3, c=plus/minus2, a nonunit outward normal is

    n=omega-(r'/r)(e3-mu omega).

At x=c e3+r omega,

    x dot n=r+c mu-c r'(1-mu²)/r >=r-2-16/r>=151/145>0.

Every origin ray starts inside and ends outside; each wall crossing is
strictly outward. A second crossing would require an intervening inward
crossing, so each origin ray meets the wall exactly once. Let rho_j(eta)
be that unique radius, with eta now the ORIGIN direction's e3 coordinate.
The bodies and their union are origin-radial. Their individual and common
exteriors have radial access to infinity and are connected. The notation
eta and local mu is distinguished in the exact root calculation below.

The complete coefficient box preserves fixed exclusive closed balls
P_j=B_(1/4)(plus/minus7.5e3): own-center distance is at most23/4,
while opposite-center distance is at least37/4. Thus own clearance is at
least1/20 and opposite clearance at least29/20. In particular Omega is
nonempty. Smooth one-sided walls and distinctness do not depend on a
zero residual or on any numerical fit.

## 2. Radial and angular energy retained together

Put L(omega)=(rho_plus-rho_minus)_+. Initially take v smooth and compactly
supported in Omega, extend it by zero, and let w(r,omega)=r v(r,omega).
No obstacle field is being continued through a solid: w here is just a
Sobolev test function. Integration by parts along each ray, with both
endpoint values zero, gives

    integral r² |partial_r v|² dr=integral |partial_r w|² dr.

The cross term from partial_r(w/r) cancels the |w|²/r² term exactly.
The full three-dimensional energy is therefore

    integral_Omega |grad v|²
     =integral[|partial_r w|²+r^(-2)|grad_S w|²] dr dS.

On each nonempty interval of length L(omega), the one-dimensional
Dirichlet sine-series inequality yields

    integral |partial_r w|² dr >=pi²/L(omega)² integral |w|² dr.

Every point has r< R=49/5, and the angular energy is nonnegative. Hence
we may FIRST replace its coefficient r^(-2) by the constant R^(-2).
This ordering matters because the next angular potential can be negative.

For any positive smooth phi on the whole sphere and any complex smooth a,
integration by parts proves the exact identity

    integral_S |grad_S a|²
     =integral_S phi² |grad_S(a/phi)|²
       +integral_S (-Delta_S phi/phi)|a|².

Apply this at each r to the zero extension of w, and choose
phi(omega)=exp(2 eta), eta=omega3. Direct differentiation gives

    -Delta_S phi/phi=4 eta²+4 eta-4.

Combining the preceding NONNEGATIVE-energy comparison and this identity,

    integral_Omega |grad v|²
     >=integral_Omega [pi²/L(eta)²
             +(4 eta²+4 eta-4)/(49/5)²] |v|².

Values where L=0 do not contain Omega and impose no condition. Smooth
compactly supported approximation extends the eventual uniform lower
bound to every v in H01(Omega), including rough intersection seams.
No finite spherical modes or eigenvalue approximations enter this argument.

## 3. Complete exact inequality for this geometry

The producer `escape_angular_certificate.py` encloses origin-ray roots by
integer intervals with common denominator2^100. For s>0 and origin cosine
eta, set

    q=sqrt(s²+4-2c s eta), local_mu=(s eta-c)/q,
    F(s,eta)=q-r(local_mu), c=plus/minus2.

By section1 the unique true root is rho_j(eta). F<0 is the actual inside
side and F>0 the outside side. The exact code encloses q by integer square
root and r by all eight de Casteljau stages. It also intersects q with the
proved geometric bounds s-2<=q<=s+2 and r with[29/5,39/5]. These are valid
REAL geometry bounds, not assumptions about complex continuation.

On an angular cell I, the lower radial bracket is retained only when the
ENTIRE interval evaluation F(s,I) is strictly negative; the upper bracket
is retained only when the ENTIRE evaluation is strictly positive. The
initial brackets3 and10 are justified analytically by distance bounds5<29/5
and8>39/5, and are checked by the clipped intervals. The two35-step searches
need no monotonicity of interval overestimation: every finally retained
endpoint is tested with its required sign. Unique true ray crossing makes
these signs sufficient to enclose every root for every eta in the cell.

Consequently L on I is at most rho_plus.upper-rho_minus.lower. The code
uses the exact minimum of4 eta²+4 eta-4 on I (vertex eta=-1/2 included).
It computes a strict rational LOWER bound for pi from

    pi=16 atan(1/5)-4 atan(1/239),

using16 and15 alternating terms respectively. The first truncated atan
is a lower bound, the second an upper bound. The identity follows by the
tangent addition formula and the angle range0<4atan(1/5)-atan(1/239)<pi/2.

Adaptive dyadic subdivision terminates with13 closed cells whose interiors
are disjoint and whose union is[-1,1]. `ESCAPE_ANGULAR_CERTIFICATE.json`
contains EVERY bracket, cell and rational lower bound. On every cell with
positive width upper bound it checks exactly

    pi_lower² / width_upper²
      + min_I(4 eta²+4 eta-4)/(2401/25) >1001/1000.

No floating point enters these tests. Cells of nonpositive width upper
bound contain no Omega. The actual return reports13 covered cells,
0 unresolved cells and complete=true. The smallest margin is positive;
the producer's exact rational comparisons, not printed decimals, carry it.
The preliminary broad-cell interval failures and their repairs remain
in v0/v1 source and logs; neither failed version produced a theorem claim.

This proves the strict energy bound in the statement. Compactness of H01
in L2 for this bounded open set follows by zero extension to a containing
box and its sine-series tail bound, if a spectral formulation is desired.
The contradiction below needs only the proved energy inequality.

## 4. Return to the unchanged complete physical pair

Assume for contradiction that these two actual original-unit-plane far
fields agree. Their outgoing difference has zero full far field and hence
vanishes outside a sphere by its complete spherical Hankel expansion.
Interior analytic continuation makes U_plus=U_minus on the connected
common exterior, whose radial accessibility was proved in section1.

The ACTUAL U_minus is defined on all of Omega. Its trace is zero on the
whole boundary of Omega: on its own wall by sound softness; on the exposed
plus wall by equality from the common exterior and the plus zero wall;
on intersections by continuity. No opposite field is read in its solid.

Smoothness up to the original minus wall allows U_minus, multiplied by a
large smooth cutoff, to be extended by zero across its OWN solid as a
Lipschitz function. Its whole boundary trace on Omega is zero, so its size
there is bounded by a constant times distance to the complement. Cutting
off an epsilon boundary layer changes the H1 norm by a quantity tending
to zero: the derivative O(epsilon^-1) is canceled by this distance bound,
and the measure of the interior layer tends to zero. Subsequent interior
mollification proves U_minus|Omega belongs to H01(Omega), without assuming
finitely many intersection pieces, a Lipschitz seam or a classical defect
normal. Both actual phases and every old wall are retained.

Testing its genuine Helmholtz equation with its conjugate gives

    integral_Omega |grad U_minus|²=integral_Omega |U_minus|².

The strict energy bound forces U_minus=0 on nonempty Omega. Unique
continuation on its connected true exterior then forces it identically
zero, contradicting U_minus=exp(iy3)+outgoing at infinity. Thus the complete
physical far fields differ. This argument is a STATIC restriction on this
specified pair, not a repairability, continuation-path or arbitrary-class
reduction assumption. All individual scattering problems retain the
nonhomogeneous unit incident sphere data.

## Reproduction, scope and first original gap

Run `escape_angular_certificate.py` with the existing installed interpreter.
It reads only the exact frozen root ESCAPE_CORRECTION geometry and writes
its exact certificate. The finite-wave response is independently bounded
by A2; no response approximation is a premise of the spectral exclusion.

This result demonstrates an actual failure of the proposed inference
"cross both pi-width tests while decreasing the physical residual, hence
the endpoint has escaped thin-defect obstructions." The stronger angular
energy remains an obstruction here. It does NOT prove that passing this
new sufficient test, or increasing the width further, yields matching.
First original open arrow: enough actual full-field correction to a
distinct legal zero endpoint, or an all-original-class impossibility proof.

# Complete standalone exact fixture and producer

Save the following fixture as ESCAPE_CORRECTION.json beside the producer. Only beta_after is read. These exact rational strings coincide with the original raw full-response geometry. The producer historical header says beta2; its actual data and the theorem are the stated width3.2 departure. No other raw solver array is used.

```json
{
  "beta_after": [
    "-0.10847225390155567",
    "1.8",
    "1.0625338804389408",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.0000000000000004",
    "-0.2",
    "0.6459301464936247",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.8",
    "1.8"
  ]
}
```

```python
"""Exact integer outward intervals; certifies origin-ray E+ width at beta2.
Only Python stdlib. No floating point enters any certificate assertion.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,time
S=1<<100
def rat(x):
 q=Fraction(x);p=q.numerator*S;d=q.denominator;return (p//d,-((-p)//d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 p=[x*y for x in a for y in b];return min(p)//S,-((-max(p))//S)
def div(a,b):
 assert b[0]>0
 p=[Fraction(x*S,y) for x in a for y in b]
 return min(p).numerator//min(p).denominator,-((-max(p).numerator)//max(p).denominator)
def sqrt(a):
 assert a[0]>=0
 lo=isqrt(a[0]*S);hi=isqrt(a[1]*S)
 if hi*hi<a[1]*S:hi+=1
 return lo,hi
ONE=rat(1);TWO=rat(2);FOUR=rat(4);SIX=rat(6)
ROOT=Path(__file__).resolve().parent
entry=json.loads((ROOT/'ESCAPE_CORRECTION.json').read_text(),parse_float=str)
bp_s=entry['beta_after'][:9]
bm_s=entry['beta_after'][9:]
bp=list(map(rat,bp_s));bm=list(map(rat,bm_s))
def F(s,mu,c,b):
 q2=sub(add(mul(s,s),FOUR),mul(mul(rat(2*c),s),mu))
 # All evaluated s>=3, |c|=2; true distance >=s-2 independently of mu.
 geometric_lower=((s[0]-2*S)**2)//S
 geometric_upper=-(-((s[1]+2*S)**2)//S)
 q=sqrt((max(q2[0],geometric_lower),min(q2[1],geometric_upper)))
 local=div(sub(mul(s,mu),rat(c)),q);t=div(add(local,ONE),TWO)
 # This geometric local cosine is known analytically in [-1,1].
 t=(max(0,t[0]),min(S,t[1]));omt=sub(ONE,t);p=b[:]
 for j in range(8):p=[add(mul(omt,p[k]),mul(t,p[k+1])) for k in range(len(p)-1)]
 radius_interval=add(SIX,p[0])
 # Real local t lies in[0,1]; exact Bernstein positivity gives29/5<=r<=39/5.
 radius_interval=(max(radius_interval[0],rat(Fraction(29,5))[0]),min(radius_interval[1],rat(Fraction(39,5))[1]))
 return sub(q,radius_interval)
def root(mu,c,b):
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 for _ in range(38):
  mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
  if v[1]<0:lo=mid
  elif v[0]>0:hi=mid
  else:raise RuntimeError('Indeterminate interval sign: increase precision, never guess.')
 return lo,hi

def roots_over_cell(mu,c,b):
 # Retain ONLY certified inside lower and outside upper endpoint signs.
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 left,right=lo,hi
 for _ in range(35):
  mid=(left+right)//2
  if F((mid,mid),mu,c,b)[1]<0:left=mid
  else:right=mid
 lower=left
 left,right=lo,hi
 for _ in range(35):
  mid=(left+right)//2
  if F((mid,mid),mu,c,b)[0]>0:right=mid
  else:left=mid
 upper=right
 assert F((lower,lower),mu,c,b)[1]<0
 assert F((upper,upper),mu,c,b)[0]>0
 return lower,upper

def atan_sum(z,n):return sum(((-1)**j*z**(2*j+1)/(2*j+1) for j in range(n)),Fraction(0))
pi_lower=16*atan_sum(Fraction(1,5),16)-4*atan_sum(Fraction(1,239),15)
target=Fraction(1001,1000)
R2=Fraction(2401,25)
rows=[];unresolved=[]
stack=[(Fraction(-1),Fraction(1),0)]
start=time.time()
while stack:
 left,right,depth=stack.pop();mu=(rat(left)[0],rat(right)[1])
 rp=roots_over_cell(mu,2,bp);rm=roots_over_cell(mu,-2,bm)
 L=Fraction(rp[1]-rm[0],S)
 vertex=max(left,min(right,Fraction(-1,2)))
 angular=(4*vertex**2+4*vertex-4)/R2
 lower=None if L<=0 else pi_lower**2/L**2+angular
 if lower is None or lower>target:
  rows.append({'left':str(left),'right':str(right),'depth':depth,'rho_plus':[str(Fraction(t,S)) for t in rp],
               'rho_minus':[str(Fraction(t,S)) for t in rm],'width_upper':str(L),'angular_lower':str(angular),
               'spectral_lower':None if lower is None else str(lower)})
 elif depth>=18:
  unresolved.append({'left':str(left),'right':str(right),'depth':depth,'width_upper':str(L),'spectral_lower':str(lower)})
 else:
  mid=(left+right)/2;stack.append((mid,right,depth+1));stack.append((left,mid,depth+1))
 if len(rows)+len(unresolved)>10000:raise RuntimeError('Bounded cell budget exceeded; do not invent completion')
out={'scope':'Exact cell test of pi²/L(mu)²+(4mu²+4mu-4)/(49/5)²>1001/1000; applies only after complete radial-angular energy proof',
     'beta_plus':bp_s,'beta_minus':bm_s,'pi_lower':str(pi_lower),'R_squared':str(R2),'target':str(target),
     'covered_cells':len(rows),'unresolved_cells':len(unresolved),'complete':not unresolved,'rows':rows,'unresolved':unresolved,
     'seconds_noncertificate':time.time()-start}
Path(__file__).with_name('ESCAPE_ANGULAR_CERTIFICATE.json').write_text(json.dumps(out,indent=2))
print(json.dumps({k:v for k,v in out.items() if k not in ['rows','unresolved']},indent=2))

```

# Actual exposed complete exact certificate

```json
{
  "scope": "Exact cell test of pi\u00b2/L(mu)\u00b2+(4mu\u00b2+4mu-4)/(49/5)\u00b2>1001/1000; applies only after complete radial-angular energy proof",
  "beta_plus": [
    "-0.10847225390155567",
    "1.8",
    "1.0625338804389408",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.0000000000000004"
  ],
  "beta_minus": [
    "-0.2",
    "0.6459301464936247",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "-0.2",
    "1.8",
    "1.8"
  ],
  "pi_lower": "828181970342875456047538236901018643267241877871089469839021700148006692466227284658561575703702993164/263618508719308187811478793570910891273949373158331643045209127475570588513789703138172626495361328125",
  "R_squared": "2401/25",
  "target": "1001/1000",
  "covered_cells": 13,
  "unresolved_cells": 0,
  "complete": true,
  "rows": [
    {
      "left": "-1",
      "right": "0",
      "depth": 1,
      "rho_plus": [
        "132073805071/34359738368",
        "259045995381/34359738368"
      ],
      "rho_minus": [
        "187063453505/34359738368",
        "168362718005/17179869184"
      ],
      "width_upper": "17995635469/8589934592",
      "angular_lower": "-125/2401",
      "spectral_lower": "49437741446522429657351831051168165498730167734215185690425300052058414257301541125867803122457775551885960977990102995583411904368709759712379973222008839548241078004243899984778794956774650521449705726850323401787429133619/22505370774317373552321259922728173465427958440655074112616084637760290154135238647751688665037470439118180434763799450704038669805630551241632418527835890109139134974971845649546948499308829383380725630559027194976806640625"
    },
    {
      "left": "0",
      "right": "1/4",
      "depth": 3,
      "rho_plus": [
        "96672524045/17179869184",
        "237220851243/34359738368"
      ],
      "rho_minus": [
        "89715455017/17179869184",
        "113197526721/17179869184"
      ],
      "width_upper": "57789941209/34359738368",
      "angular_lower": "-100/2401",
      "spectral_lower": "800084141466018202508640587851445254655769180751267603106350922671231661965567651492903802225929338517151094159858361526104549137287957138934458320998343863120133920150204672518439441717987043133182933481954217321054920825404/232089932983307005982244100758125363015722375751272066502619307417694020374385499523788729379565046998076607221754695555634065792112301410124194596353397449520659802803359343975829844931857426360011231736280024051666259765625"
    },
    {
      "left": "1/4",
      "right": "1/2",
      "depth": 3,
      "rho_plus": [
        "205030563995/34359738368",
        "118885116363/17179869184"
      ],
      "rho_minus": [
        "87760191189/17179869184",
        "239949281255/34359738368"
      ],
      "width_upper": "15562462587/8589934592",
      "angular_lower": "-275/9604",
      "spectral_lower": "28644269948702856804648112372423753529341601120027987949421187398275172458849507435298959097251905926496573688081332888804412834771389600185488770545728394116509995625057371851441035003200408433110399734580895743425998846443/9617681478880388342123201524066748290647730109963193685674238786573157586094439130681807736291799923623782803981063964258370390560329968999488219274875262669492746327075510797754900188527571458507736679166555404663085937500"
    },
    {
      "left": "1/2",
      "right": "3/4",
      "depth": 3,
      "rho_plus": [
        "56138151737/8589934592",
        "255860974703/34359738368"
      ],
      "rho_minus": [
        "21268372711/4294967296",
        "28369381423/4294967296"
      ],
      "width_upper": "85713993015/34359738368",
      "angular_lower": "-25/2401",
      "spectral_lower": "804434305768118508269048971957244222970892615266287695621354443736659955450676362011229352093944910577762557553419206141092041492403903837151067627564755868635877316242280449833341074408500676283613838998213589555399403247279/510569952359514658699355193511568535078434852182558580869539066547042775187701439915169108194044647291181484569435265399137497383113684743773620582775380788350643450530479722580166576130500377672660761163569986820220947265625"
    },
    {
      "left": "3/4",
      "right": "7/8",
      "depth": 4,
      "rho_plus": [
        "15534148629/2147483648",
        "275152527473/34359738368"
      ],
      "rho_minus": [
        "180957136323/34359738368",
        "53145942643/8589934592"
      ],
      "width_upper": "47097695575/17179869184",
      "angular_lower": "125/9604",
      "spectral_lower": "116825138543531801039587831290454821908712167549031905618397230730936328200188714130702945547515766268322642489390175417836414745160804856067286627820604225104901939757372456234521375133820254293003938898921038475260391870147/88087252767536344004033001104190167266977643143581787519048049460343980085966798664610302787129770021536980659132720767251170578642431928360376984816145604729505732302544086030832767159060026074257621075958013534545898437500"
    },
    {
      "left": "7/8",
      "right": "15/16",
      "depth": 5,
      "rho_plus": [
        "272841521237/34359738368",
        "72423483219/8589934592"
      ],
      "rho_minus": [
        "189095211779/34359738368",
        "205803512521/34359738368"
      ],
      "width_upper": "100598721097/34359738368",
      "angular_lower": "1025/38416",
      "spectral_lower": "1893749764809592733492258963233754779632309400786551909276965467385998447978137148233928609263816003011333651660730725782150313686730315162822982794608360773121512553475305113015907044323514365375862513720237128204111338281727/1607528419953680489836084205615264329140715149997148748443630769394018021464055417707447977875066244325431478549351869423840462065377144498533261860002577279993624808995267756663196875854815459661040222272276878356933593750000"
    },
    {
      "left": "15/16",
      "right": "31/32",
      "depth": 6,
      "rho_plus": [
        "144510871903/17179869184",
        "18671439891/2147483648"
      ],
      "rho_minus": [
        "96963446649/17179869184",
        "202512459035/34359738368"
      ],
      "width_upper": "52408072479/17179869184",
      "angular_lower": "5225/153664",
      "spectral_lower": "1910197901453297841149242074108873558335502664858232302693872483354471668314041117789658245773346624871623787325690044186959926718430291333985125836996358000807688378005482645117155928567774405453141486323617808288339853906727/1745139328426486444273798658858724547392233845990240352657317867233481878985449720653047956725030637181606214138306481912805793563864388671664291309381774706821508826313071405765629806605687690534978173673152923583984375000000"
    },
    {
      "left": "31/32",
      "right": "63/64",
      "depth": 7,
      "rho_plus": [
        "37320332649/4294967296",
        "303797635881/34359738368"
      ],
      "rho_minus": [
        "196540194891/34359738368",
        "200891383817/34359738368"
      ],
      "width_upper": "53628720495/17179869184",
      "angular_lower": "23225/614656",
      "spectral_lower": "53757382652171757251333976408571654047164260687611628541792991272031673170707500068163666241685703396100163815520272238344889693226845523696835234028996250616481998877064911364323072925526916524947053205846239172864073770716481/51166608809880423357630336364011116931076974668988419742107146419918270946742180156383427243544268241697313639496400075506967905119298439567921580217937486489200958111610643966577077756952007803192827850580215454101562500000000"
    },
    {
      "left": "63/64",
      "right": "127/128",
      "depth": 8,
      "rho_plus": [
        "303751008769/34359738368",
        "306468008131/34359738368"
      ],
      "rho_minus": [
        "49474171547/8589934592",
        "200086917511/34359738368"
      ],
      "width_upper": "108571321943/34359738368",
      "angular_lower": "97625/2458624",
      "spectral_lower": "862492722889118161220747625799755288608411648350186392793495823168267584585853953195841267545828775430170499577658614036615445562397542460632106497981687248986563900450411622951770436942972082376811135437666636899282364169354321/838845551882523526628642254432721957951727153497749706624203997014121722279408553599991342756748724744199690397473601656724333835092067130808558836986018621856399274817858510104323621625610485352808609604835510253906250000000000"
    },
    {
      "left": "127/128",
      "right": "255/256",
      "depth": 9,
      "rho_plus": [
        "306456161625/34359738368",
        "307840240573/34359738368"
      ],
      "rho_minus": [
        "49646854995/8589934592",
        "49921549219/8589934592"
      ],
      "width_upper": "109252820593/34359738368",
      "angular_lower": "400025/9834496",
      "spectral_lower": "493562778351381448314315906497317182331473616746555750440429174704048852224504139305539043476800808213200037753487507875833526956749952637184406387703202063917662019084085753970836063259996168026592665109321721434689605871606487/485376808603308680290401244909632374304660898532047145411463692750562349527728139653699977516932106609472663725861999745452630788538343988041106279130284709788555689773019491022659277490447493619285523891448974609375000000000000"
    },
    {
      "left": "255/256",
      "right": "511/512",
      "depth": 10,
      "rho_plus": [
        "307837255381/34359738368",
        "154267887213/17179869184"
      ],
      "rho_minus": [
        "198935910171/34359738368",
        "1558486047/268435456"
      ],
      "width_upper": "109599864255/34359738368",
      "angular_lower": "1619225/39337984",
      "spectral_lower": "1975703534761576493141276127170227393278104942204877242071504063355239655565904740792685805657053620443155428374128251130765453917937891508240530432096511756827233549600670055663601924519168850426680344277892316043762543359472823/1953861294045112700555370473637786024618557676510881166193767147073315451917250452609179614569240719829834205883222025365946839829390968294516337632142353314562468266440895374011992302598628157284110784530639648437500000000000000"
    },
    {
      "left": "511/512",
      "right": "1023/1024",
      "depth": 11,
      "rho_plus": [
        "77133756297/8589934592",
        "154442957507/17179869184"
      ],
      "rho_minus": [
        "199110936085/34359738368",
        "199386316869/34359738368"
      ],
      "width_upper": "109774978929/34359738368",
      "angular_lower": "6515225/157351936",
      "spectral_lower": "7905752591624926268141421135511889333830524799284563315787125244833306837306802008359587652282405578788141885114247635380619759922213600162201185415673947102829646447241466189261632279368003959570528113461512358130566988623438167/7840439595515620338320468297512751338168416540486105518350924747074275001290137115580465508300456316154750407459904921787488092514717360478088223639328019982439422017403982936434464079411554848775267601013183593750000000000000000"
    },
    {
      "left": "1023/1024",
      "right": "1",
      "depth": 11,
      "rho_plus": [
        "154442832263/17179869184",
        "77309411329/8589934592"
      ],
      "rho_minus": [
        "99553553385/17179869184",
        "99668195927/17179869184"
      ],
      "width_upper": "55065269273/17179869184",
      "angular_lower": "26137625/629407744",
      "spectral_lower": "1129831562690728768318627684082136657279580017297427579294479031806866198203927009094637793502718473904278032649900823810137876192672059837268771970216644116374381378121969585872846409861197821563227296000804650094048283531026881/1127330285365243398909687849258191261891792529782469439571125333685476361057543355677702935419338780026987676548013967825657123451193080000479557249141116150483787505412031444208884067847975529730319976806640625000000000000000000"
    }
  ],
  "unresolved": [],
  "seconds_noncertificate": 0.3232431411743164
}
```
