# Appendix V. Complete signed crossing coefficient and uniform tail certificate

This appendix uses the canonical F/core quantities explicitly provided in Appendix D. It does not infer any coefficient from an old verdict. The actual selected W=-u_0+A+B exp(2i phi) has A(R)=f_R=(1-mu^2) conjugate(K_R), K_a=G'', K_b=(T_0G)'', and v_R=-(Psi K_R+Psi_- K_R#)/kappa_R.

Write phi_t=u_0+tW+t^2 u_2+... and the AFFINE outer radius b+t v_b+t^2 f_2+..., with f_2=theta^T C_{A,2}theta. Its exact boundary coefficient is
 u_2(R)=F_R-kappa_R Psi f_{R,2},
 F_R=-v_R W'_R+(kappa_R/R)Psi v_R^2,
 f_{a,2}=0.
This uses u_0''(R)=-2 kappa_R Psi/R. Green compatibility against each e_j gives integral theta_j Psi f_2=c_j, where
 c=(b^2 kappa_b^2)^(-1) integral theta [b^2 kappa_b F_b-a^2 kappa_a F_a]dOmega.
If D_2 is the coefficient of Psi^2 in the real quadratic f_2, then c_x+i c_y=(32pi/15) conjugate(D_2), because integral(Psi Psi_-)^2 dOmega=32pi/15 and all other azimuthal terms vanish. Therefore, regardless of the remaining m=0 control,

 D_2=15/(16 b^2 kappa_b^2) conjugate(J_b-J_a),
 J_R=integral_(-1)^1 [R^2 f_R A'_R+R f_R^2]dmu
    =sum_(l>=0) 2/(2l+1)[R^2 f_{R,l} A'_{R,l}+R f_{R,l}^2].          (V1)

To check signs and conjugations, the order -1 part of -v_R W'_R comes from A'_R, with sign +Psi_- K_R#/kappa_R; after multiplication by Psi and R^2 kappa_R it is R^2 f_R A'_R. The order -1 part of (kappa_R/R)Psi v_R^2 gives R f_R^2. The -u_0 and order-2 parts of W' have no contribution to this azimuthal integral. Both products in (V1) are BILINEAR. The full derivative is

 A'_{R,l}=(2l+1)i^l j_l'(R)+(f_{a,l}-(2l+1)i^l j_l(a))h_l'(R)/h_l(a). (V2)

The regular plane derivative in degree one is retained. Its two individual J contributions cancel in their difference because f_{b,1}=t_1 f_{a,1} and b^2 kappa_b t_1=a^2 kappa_a; this does not justify omitting any other signed term.

Here are all omitted-tail bounds used by angle.py. The complete F inverse and directed core give |H_l|_1<=X w_l, w_l=16^l/l!, l>=66, with 10^-12<X<2*10^-12. Thus |G_l|_1<=2X w_l. The F tail estimates imply |t_l|_1<3 for l>=66: use its eta=99/100,U=8/5 and the bound (U/eta)(a/b)^(l+1)(1+epsilon_l)^2<3. Consequently every parity sum of t_l G_l beyond degree65 is at most E_t=9X w_66. This is inserted into EVERY finite outer tail H_l^b, including low rows. G_64,G_65 use enclosed H_66,H_67, not zero terminal values.

For m=2,3,
 P_l^(m)(0)=0 if l-m is odd or negative, and otherwise
 (-1)^((l-m)/2)(l+m)!/[2^l((l-m)/2)!((l+m)/2)!].
Its modulus is <=(l+3)^6. The consecutive ratio of w_l(l+3)^6 for l>=66 is <=(16/67)(70/69)^6<1/3. Since |R kappa_R|>.9, each missing alpha_R or alpha'_R component is bounded by
 E_v=20X w_66 69^6 <1.176*10^-13.                    (V3)

For the complete J sums use |f_{R,l}|_1<=12X(l+1)^2w_l and |A'_{R,l}|_1<=100X(l+1)^3w_l for l>=66. The first follows by inserting G and the full parity-tail bound in f_{R,l}=conjugate[-l(l-1)G_{R,l}+2(2l+1)H_{R,l+2}]. For the second use h_l'=h_{l-1}-(l+1)h_l/R and the F radial estimates: |h_l'/h_l|_1<l+1, |h_l(R)/h_l(a)|_1<=3. The first of those follows from |h_{l-1}/h_l|<=4R/(2l-1) and twice the sum with (l+1)/R being <l+1 for 4<R<8,l>=66. Also |(2l+1)i^l j_l(a)|_1<10^-30 w_l and |(2l+1)i^l j_l'(R)|_1<10^-30(l+1)w_l, since j_l(R)<=8^l/(2l+1)!!, (2l+1)!!>=2^l l!, j_l'=l j_l/R-j_{l+1}, and 133*4^-66<10^-30. Inserting these into (V2), with X>10^-12, gives the stated bound.

Each omitted summand in J_R has modulus <=80000 X^2(l+1)^5w_l^2. Its consecutive ratio is <=(16/67)^2(68/67)^5<1/4, so the full omitted J_R tail is bounded by
 E_J=110000 X^2 67^5 w_66^2 <4.405*10^-37.          (V4)

These bounds keep both high tails and the effects of high outer modes on low rows. No numerical residual is a premise. The finite complex interval arithmetic uses directed Decimal endpoints and exact Fraction constants. Every division excludes zero. Square-root enclosures are checked by directed squaring of both endpoints. angle.py computes D_2=b beta with beta=D_2/b, the roots of (5), and all Gram entries (6). It proves D_2 and the discriminant nonzero, both roots/radii nonzero, AC(AC-B^2)!=0 and Im K<0 at both roots. The values of Im K lie strictly around -0.0244754888848 and -0.000151237624644. Thus the actual limit inequalities, with positive margins, are exact consequences of the infinite inverse and these finite interval operations. The earlier cross.py and v.py outputs are retained as executed intermediate calculations; the load-bearing final computation is angle.py/angle.json.

## Complete executed source and output

```python
"""Signed interval certificate for ALL logarithmic cutoff orders N>=1.
Finite orders 1..2047 are checked; N>=2048 has an analytic geometric bound.
The first-field harmonic tail l>=66 is enclosed analytically in every input.
"""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_alln'}
exec(compile((p/'core.py').read_text(),str(p/'core.py'),'exec'),ns)
R,C,F,rat,D=map(ns.get,['R','C','F','rat','D'])
fact=ns['factorial'];a,b=ns['a'],ns['b'];X=ns['xtail'];T=ns['t'];up=ns['up'];down=ns['down']
def sqrtR(x):
 x=R(x);assert x.lo>=0
 lo=x.lo.sqrt().next_minus();hi=x.hi.sqrt().next_plus()
 if x.lo==0:lo=D(0)
 assert lo>=0 and R(lo).sq().hi<=x.lo and R(hi).sq().lo>=x.hi
 return R(lo,hi)
def absR(z):return sqrtR(z.re.sq()+z.im.sq())
H={l:ns['core_exact'][l-2] for l in range(2,66)}
for l in [66,67]:
 e=(R(X)*rat(F(16**l,fact(l)))).hi;H[l]=C(R(-e,e),R(-e,e))
G={l:H[l]-H[l+2] for l in range(2,66)}
w66=rat(F(16**66,fact(66)))
# The tail of sum_(j>=66) t_j G_j in either parity has L1 bound 9 X w66.
Et=(9*R(X)*w66).hi
gr={l:T[l]*G[l] for l in G}
Hb={}
for l in range(2,68):
 z=sum((gr[j] for j in range(l,66,2)),C())
 Hb[l]=C(z.re+R(-Et,Et),z.im+R(-Et,Et))
fa=[(-l*(l-1)*G.get(l,C())+2*(2*l+1)*H[l+2]).conj() for l in range(66)]
fb=[(-l*(l-1)*gr.get(l,C())+2*(2*l+1)*Hb[l+2]).conj() for l in range(66)]
ha=[C(ns['ja'][l],ns['ya'][l]) for l in range(70)]
hb=[C(ns['jb'][l],ns['yb'][l]) for l in range(70)]
J=[]
# For l>=66, |f_R,l|_1<=12 X(l+1)^2 w_l and |A'_R,l|_1<=100 X(l+1)^3 w_l.
# Each J_R tail is bounded by 110000 X^2*67^5*w66^2.
assert F(16,67)**2*F(68,67)**5<F(1,4)
assert F(133,4**66)<F(1,10**30)
assert D('1e-12')<X<D('2e-12')
EJ=(110000*R(X)*R(X)*67**5*w66*w66).hi
for r,hs,ff in [(a,ha,fa),(b,hb,fb)]:
 hp=[-hs[1]]+[hs[l-1]-C((l+1)/r)*hs[l] for l in range(1,66)]
 ap=[(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(hp[l].re)+(fa[l]-(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(ha[l].re))*hp[l]/ha[l] for l in range(66)]
 jj=sum((C(rat(F(2,2*l+1)))*(C(r*r)*ff[l]*ap[l]+C(r)*ff[l]*ff[l]) for l in range(66)),C())
 J.append(C(jj.re+R(-EJ,EJ),jj.im+R(-EJ,EJ)))
sa,ca=ns['sincos'](a);sb,cb=ns['sincos'](b)
beta=(C(15/(16*b*b*b*cb*cb))*(J[1]-J[0])).conj()
def deriv(l,m):
 if l<m or (l-m)%2:return F(0)
 return F((-1)**((l-m)//2)*fact(l+m),2**l*fact((l-m)//2)*fact((l+m)//2))
assert F(16,67)*F(70,69)**6<F(1,3)
Ev=(20*R(X)*rat(F(16**66*69**6,fact(66)))).hi
vals={}
for label,den,tt in [('a',a*ca,[C(1)]*70),('b',b*cb,T)]:
 assert den.sq().lo>D('.81')
 for m in [2,3]:
  z=-sum((tt[l]*G[l]*C(rat(deriv(l,m))) for l in G),C())/C(den)
  vals[label+str(m)]=C(z.re+R(-Ev,Ev),z.im+R(-Ev,Ev))
aa,ap,bb,bp=[vals[k] for k in ['a2','a3','b2','b3']]


Aa=C(a)*aa;Ab=C(b)*bb;Aap=C(a)*ap;Abp=C(b)*bp
d=C(b-a);gap=Ab-Aa;D2=C(b)*beta
disc=gap*gap-4*d*D2
assert disc.im.lo>0
mag=absR(disc)
root=C(sqrtR((mag+disc.re)/2),sqrtR((mag-disc.re)/2))
rows=[]
for sign in [1,-1]:
 w=(-gap+sign*root)/(2*D2);r=C(a)+Aa*w
 assert absR(w).lo>0 and absR(r).lo>0
 ax=Aap*w;ay=Aa*w;bx=Abp*w;by=Ab*w+2*D2*w*w
 A=1+(ax*ax-ay*ay)/(r*r)
 B=1+(ax*bx-ay*by)/(r*r)
 Cn=1+(bx*bx-by*by)/(r*r)
 det=A*Cn-B*B;K=B*B/(A*Cn)
 assert absR(det).lo>0
 assert K.im.lo>0 or K.im.hi<0
 rows.append({'sign':sign,'w':w.ser(),'r':r.ser(),'A':A.ser(),'B':B.ser(),'C':Cn.ser(),'det':det.ser(),'K':K.ser()})
out={'scope':'Actual affine six-control complex latitude crossing limits, including complete signed second-control moment and infinite harmonic tails. These points are not proved to lie in the physical outgoing continuation domain.', 'D2':D2.ser(),'gap':gap.ser(),'disc':disc.ser(),'rows':rows,'all_assertions_passed':True}
(p/'angle.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))

```

```json
{
  "scope": "Actual affine six-control complex latitude crossing limits, including complete signed second-control moment and infinite harmonic tails. These points are not proved to lie in the physical outgoing continuation domain.",
  "D2": {
    "re": [
      "5950.6068686230146260938392876796536471603543237847631979203463896610063140063387968684658887760105308125762758",
      "5950.6068686230146260938437380455566108767781559165889687426570041265020755620649291847863672998924078043629138"
    ],
    "im": [
      "-23985.852017502103779281113916671477580133924965879680435451618514395752024116777092854866497533785967970148015",
      "-23985.852017502103779281109466305574616417501133715594541084699844348888492368725893034498593439319978441740737"
    ]
  },
  "gap": {
    "re": [
      "711.08580777105056824925451214430334102754169529603837901300745599042744435741378998313618146155524378197927333",
      "711.08580777105344050315412006489931830968483738705328691077833432099901273201010640743510942300233234010216568"
    ],
    "im": [
      "185.53090483356733603366991112970872278064105590081067173884441220933550089702743685405897997513023650871646217",
      "185.53090483357020828756951905030470006278419799182557963661529053990578354288823458560471875368534210814340242"
    ]
  },
  "disc": {
    "re": [
      "394295.61552922504660118933262527138356530187904222351401091543208955996211405325468801005639100120657498173020",
      "394295.61552923019722288785466927012128036149196582320978197840012537933708516503065180522997191442280097605235"
    ],
    "im": [
      "573930.75884923417969742080800565421400499371798648169042445090556106506637580602599032037783741554958469780364",
      "573930.75884923933031911933004965295172005333091049842473321052974621444735779217810924063716840902178308315727"
    ]
  },
  "rows": [
    {
      "sign": 1,
      "w": {
        "re": [
          "-0.0038544490040495226013995917514768247432091502810432607798448866136712092810858596577326298264074983462498946482",
          "-0.0038544490040492763552774399345656913703136399654504201498105857004353995259372588299185562549998259280378805727"
        ],
        "im": [
          "0.0015266788263454719595342611127130409217536019648758512760099436272727871787363374094042304034229825965255867464",
          "0.0015266788263456627973232331684821484677084315054565701219358374599873010105944076708384019780388889622320149766"
        ]
      },
      "r": {
        "re": [
          "7.4956747897003052186435580255912452784167345395283783294732917499426783097831401109894735446697899940980383933",
          "7.4956747897005194631280197728437161364590664397804298961807866584063996394574019218225064733485207578572425586"
        ],
        "im": [
          "-0.38829187118757942457318188803800381359624828796601991853744604734971859232407058677198847492867125455533537195",
          "-0.38829187118739444541956033033253623636385011145867698066917631813654237523575385276707088535870029554186190884"
        ]
      },
      "A": {
        "re": [
          "-24.681967398101215120713528171964956193508621784387394080205403464170038119239723529133003835828320241423896699",
          "-24.681967398091575230572125886101404497079989609316890539469109844515006023480420630810959281569850209865480729"
        ],
        "im": [
          "6.0297321258318577709220826772806328886298697026844962633851962084789308213955785237532325715787866730506328168",
          "6.0297321258391063714735727841694051838200876374120772898434535891530734729463656085098461769015370954788161741"
        ]
      },
      "B": {
        "re": [
          "1.1807521951004612613987614708530263781103731844485444384744574392615334731157683257484575419466412027855738374",
          "1.1807521951005592395066000776827642567887962821822975027186422611008056640780365846886804606616133170123729814"
        ],
        "im": [
          "0.12386895043100441072796415178798829495693416878802872791511300646918877622142820106746549626823159843879786316",
          "0.12386895043109217855368821899590992759525464181849768840941332645495379057763117863266027575956738394348958903"
        ]
      },
      "C": {
        "re": [
          "1.0075877506684534699806179049420886247059267944156291041977911395603753425558946061556793320607471012557157587",
          "1.0075877506684621533920424588224390291873595785479480769255827656623256257327091911470699864127887523188037330"
        ],
        "im": [
          "-0.012135338858445856297185322996976099842011339304568657375377999696305700245701176346484279503503122320458658228",
          "-0.012135338858436514374479011112623626295282465983828392721145714790892336043957591852198203037006737788740218161"
        ]
      },
      "det": {
        "re": [
          "-26.174907399506458821473425866230678366098065869240040746373884844471775667500898509861198486146338564498155851",
          "-26.174907399496134049907360492053814819104195371010083862811657229204239459916011742726803795523102468997883087"
        ],
        "im": [
          "6.0824911976163287867301300281564139966028733046623055740258082536783538164667731505407539694275783735382362308",
          "6.0824911976242638438617575161339497410937817575677661776971562409548065707125780403030727728570595401080021220"
        ]
      },
      "K": {
        "re": [
          "-0.049314287723492025555119416679541636740626395074368430476142583016149092826917852553366204166483090180848890508",
          "-0.049314287723405420180912071260420736409725143711575247828692867743782637510156656657506151026614380093410457101"
        ],
        "im": [
          "-0.024475488884833031694557587786530953001743947810014859874326283899605567476668456372766079248351442706210939514",
          "-0.024475488884778794519951810658761450473462173434710998230631825568065089243999673094796144308361623369281686828"
        ]
      }
    },
    {
      "sign": -1,
      "w": {
        "re": [
          "0.0042125850752353887679679002077156153101803558274028464688529405787278289053342334709691232463321536607006798477",
          "0.0042125850752356350140900647600854237148140087821768751255546906892823313590897376324891055103542197924190680968"
        ],
        "im": [
          "-0.031261579809463978667140011189505163601966959621759973584323976539412092142383351687834197156588180848315031652",
          "-0.031261579809463787829351019627062250737890461424333768576551714676763337510620578672577267748536525288474839965"
        ]
      },
      "r": {
        "re": [
          "-4.1026612878228577884074793218884168562046140504582481342872630600935262567944711966048532756237524530734002394",
          "-4.1026612878226117575323488994307431213496819796261640182408020200383468952902792134249138272891213728666469361"
        ],
        "im": [
          "21.369547381887769902280063973496427127189297985503473963899817008085769207474617462705154334915436592688387603",
          "21.369547381887986667824357782797860592135445137951503851136888297444069436337659327061367979007213555060678832"
        ]
      },
      "A": {
        "re": [
          "-172.12243738776781293440032732714818207339197273512521409313302973216518820866342283629823147428497197949080810",
          "-172.12243738774551515776578724443587916406137812556766207215647469477129841290201241822263292514473806476006067"
        ],
        "im": [
          "-55.201037886675227410396206242162603087353023695389880834874098588511409684245869949577883649956984545669617955",
          "-55.201037886653596733249730611239276446342112106884707997619354175180324468901759982301768956081589052963216146"
        ]
      },
      "B": {
        "re": [
          "-0.4519457330867286246065359454962725953059845391248471262187904266135985145747437950665672528239238648842856723",
          "-0.4519457330863632809399075175759060696873733926071672556982934679571605925355618847447345807265254507805454434"
        ],
        "im": [
          "-0.11959170700741799852519083529537724026835305517433315200764942645512023969961879821077541251969049495687552820",
          "-0.11959170700707282596229807445915277333570449317573616009092775847765559764817496575195400161193592267629798467"
        ]
      },
      "C": {
        "re": [
          "-3.0765322522753779029474791366620017163245483226481935454225673482581259537103153687661183586641029695706140248",
          "-3.0765322522745884058026692585851249183344955305868057791840362064718250025429483070574248568506497380158008061"
        ],
        "im": [
          "-3.0270214020485235577853975519490236638111481661994925522941450727910284614472950058125216699326091019456777371",
          "-3.0270214020476742819400191493131809394477453113572948848041798169221515132165174105646231173787387255945320905"
        ]
      },
      "det": {
        "re": [
          "362.25555409598478288921080393334854731983466143961792674600761662603856046830605307831761796407488492446067510",
          "362.25555409630204311241098015538817768999848347893133272780924998876832219366982110823960196443031706436639748"
        ],
        "im": [
          "690.73797723924861463780478941142081529091564639347531129026383665042370148087603845769587950396667792208279244",
          "690.73797723957281783377788024937974817211937875817414833416561613553740627921424183557512090259345586279749982"
        ]
      },
      "K": {
        "re": [
          "0.00023581710422425505490577245617392053037554121358235452368027401903860291344197881525906417559187385139491060788",
          "0.00023581710422537293493256202470511987860716701423618580529249254291864346017163087401029262053362480639885823451"
        ],
        "im": [
          "-0.00015123762464412398282276439347551175040483894693893252486234314684361337175297001414597173382882570568049038120",
          "-0.00015123762464294879984553357750389902550966308835654673858624235206257267211245225019055106543537376605081892325"
        ]
      }
    }
  ],
  "all_assertions_passed": true
}
```
