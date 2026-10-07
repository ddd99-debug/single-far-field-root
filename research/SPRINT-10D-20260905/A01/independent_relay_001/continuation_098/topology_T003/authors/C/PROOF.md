# Complete author proof: the K40 equatorial-ray obstruction

This is a computer-assisted mathematical proof at author level. The
integer certificate actually returned complete=true. It is not a floating
scattering residual. No nonauthor or verifier acceptance is claimed.

Hypotheses are exactly STATEMENT.md. Throughout t=kr, K=40. Dependence on
k is restored by t=kr; the plane incidence is never rescaled in amplitude.

## Definitions and elementary identities

Use the real solutions j_l,y_l of

    (t^2 f')'=[l(l+1)-t^2]f,                       (1)

normalized by j0=sin(t)/t, y0=-cos(t)/t,
j1=sin(t)/t^2-cos(t)/t and y1=-cos(t)/t^2-sin(t)/t.
For either solution,

    f_(l+1)=(2l+1)f_l/t-f_(l-1),
    f_l'=l f_l/t-f_(l+1),
    j_l y_l'-j_l' y_l=1/t^2.                       (2)

The identities follow from the displayed elementary starting functions
and induction in the recurrence (or differentiation of the finite
Hankel formula below). These are real functions for positive real t.
The Wronskian in(2) ensures j_l,y_l are never simultaneously zero;
thus h_l^(1)(t) has no positive-real zero.

## Lemma 1: the complete actual series is legitimate on punctured space

The exact elementary series and finite formula are

    j_l(z)=z^l sum_(m>=0)(-z^2/2)^m/[m!(2l+2m+1)!!],
    h_l^(1)(z)=(-i)^(l+1)exp(iz)/z
          sum_(m=0)^l (l+m)!/[m!(l-m)!] [i/(2z)]^m.       (3)

They can be obtained from the l=0 functions by(2). In particular,

    |j_l(z)| <= z^l/(2l+1)!! exp[z^2/(2(2l+3))],
    |h_l^(1)(z)| <= (2l-1)!! z^(-l-1) exp(z)             (4)

for real z>0. The first bound compares each double-factorial ratio with
(2l+3)^m. For the second, reverse the finite sum relative to m=l;
the absolute j-th reversed coefficient ratio is

    (2z)^j/j! product_(s=0)^(j-1)(l-s)/(2l-s) <= z^j/j!.

The same reversed sum, divided by -i(2l-1)!! z^(-l-1), tends to1 for
fixed z: its normalized expression is exp(iz) times a finite sum whose
j-th term tends to(-iz)^j/j!, and is dominated by z^j/j!. Thus at z=K
the denominator |h_l^(1)(K)| is at least one half of
(2l-1)!! K^(-l-1) for all sufficiently large l. The finitely many
remaining denominators are nonzero by(2).

Consequently the l-th scattered term, including the factor2l+1 and
using |P_l(mu)|<=1 for real |mu|<=1, is bounded on a<=t<=b by a fixed
constant times

    (2l+1) K^(2l+1)/[(2l+1)!! a^(l+1)].                  (5)

The root test makes this summable for every a>0,b<infinity. The incident
series has the same compact convergence directly from(4). The series
is therefore locally uniformly convergent on punctured space. Its
summands solve Helmholtz, so its sum is a distributional solution there;
interior elliptic estimates give convergence of every derivative on
smaller compact sets, and analytic regularity gives a real-analytic
solution. This proves the needed interchange with equatorial evaluation.

The complete plane-wave expansion is
exp(it mu)=sum_l(2l+1)i^l j_l(t)P_l(mu). At t=K each radial bracket in
the stated U is zero. Outside the sphere the remainder is outgoing.
For an explicit uniform check, choose T>K. In the finite formula(3),
the absolute polynomial in1/t for t>=T is bounded termwise by its value
at1/T. After multiplication by the rapidly decreasing j_l(K)/h_l(K),
the resulting majorant and its differentiated version are summable by
(5). Thus the complete scattered series has the uniform outgoing
asymptotics and Sommerfeld derivative, not merely outgoing summands.
Exterior Dirichlet uniqueness therefore identifies U with the actual
total field there. The argument above, not any physical extension into
solid, constructs its continuation for all t>0.

Formula provenance: these full special-function identities also appear
in the frozen C097 A round2 PROOF sections3,5,7 and
CENTERED_SPHERE_SEED_TEST. That exact proof was read; no verdict is used.
Their original public formula identifiers are DLMF10.49.6,10.53.1 and
10.60.7 (paper_id=DLMF-Ch10; no arXiv id). The needed identities and
inequalities are reproduced and derived here.

## Lemma 2: positivity of the entire omitted even tail

Define

    w_l(t)=j_l(t)y_l(K)-j_l(K)y_l(t),
    c_n=binomial(2n,n)/4^n,
    a_(2n)=(4n+1)c_n j_(2n)(K)/[j_(2n)(K)^2+y_(2n)(K)^2].

Algebra gives the original radial bracket i w_l(t)/h_l^(1)(K).
Since odd P_l(0)=0 and i^(2n)P_(2n)(0)=c_n>0, the EXACT full field obeys

    Im U(t,0)=sum_(n>=0) a_(2n)w_(2n)(t).               (6)

This uses Im[i/h_l(K)]=j_l(K)/|h_l(K)|^2 and Lemma1.

For l>=40, l(l+1)>1600. The regular j_l starts positive near0 by(3).
A first zero b<=K would, upon multiplying(1) by j_l and integrating
from0 to b, give

    integral_0^b [t^2(j_l')^2+(l(l+1)-t^2)j_l^2]dt=0,

which is impossible. The boundary term at0 tends to0 since
j_l(t)~t^l/(2l+1)!!. Thus j_l(K)>0. Also
w_l(K)=0 and w_l'(K)=-1/K^2, so w_l is positive just inside K.
If it had any other zero in(0,K), the same integration between that
zero and K would be impossible. Hence w_l(t)>0 on(0,K).

Every even term l>=40 in(6) is therefore positive throughout(0,40).
In particular the finite sum

    S38(t)=sum_(l=0,2,...,38) a_l w_l(t)                  (7)

is a strict lower bound for the full imaginary field. This is an
inequality for the COMPLETE series. No assertion that a finite number
of modes equals the field is made, and no uncertain tail is discarded.

## Lemma 3: a uniform central-endpoint argument on0<t<=2

The exact integer computation below encloses j_l(K)w_l(2) in a strictly
positive interval for all20 even l<=38. In particular j_l(K) is nonzero.

For these orders j_l(t)>0 on(0,2]: at l=0, the alternating sine series
gives sin(t)>=t-t^3/6>0; for even l>=2, the preceding energy argument
applies because l(l+1)>4. By(2), y_l/j_l is strictly increasing there.
The identity

    j_l(K)w_l(t)=j_l(K)^2 j_l(t)
                  [y_l(K)/j_l(K)-y_l(t)/j_l(t)]          (8)

shows that positivity at t=2 implies positivity for every0<t<=2.
Since each denominator and c_n in(6) is positive, S38(t)>0 on that
ENTIRE interval. This handles arbitrary approach to0 analytically;
it does not extrapolate a finite grid or assume finite-order singularity.

## Lemma 4: a uniform outer-endpoint argument on399/10<=t<40

Put delta=40-t and v_l(delta)=t w_l(t). By(1),(2),

    v_l(0)=0,  v_l'(0)=1/40,
    v_l''+[1-l(l+1)/(40-delta)^2]v_l=0.                 (9)

For all l<=38 and0<=delta<=1/10, the coefficient Q_l in square brackets
is between0 and1, since38*39=1482<(399/10)^2. Before any first positive
zero of v_l, concavity yields v_l(delta)<=delta/40. Its integral equation
then gives

    v_l(delta)>=delta/40-(1/40)integral_0^delta(delta-s)s ds
               =delta/40-delta^3/240>0.

This excludes such a first zero up to1/10 and establishes throughout
that interval

    (599/600)delta/40 <= v_l(delta) <= delta/40.          (10)

Let Apos=sum_(a_l>0)a_l and Aneg=sum_(a_l<0)a_l over even l<=38.
The exact coefficient enclosures determine every sign and certify

    (599/600)Apos+Aneg >301.                             (11)

Multiplying(10) with the appropriate inequality for each coefficient sign
gives

    S38(t)>=delta/(40t)[(599/600)Apos+Aneg]>0.            (12)

This includes every positive delta<=1/10. The original wall delta=0
has not been counted as an interior point or divided by without a bound.

## Lemma 5: rigorous variation of the finite sum between rational points

For a compact cell [a,b] in[2,399/10], let m be its rational midpoint,
h its halfwidth, and choose a rational C>=1+39/a. Now use v_l(t)=t w_l(t)
as a function of t, not delta. Then

    v_l''=[l(l+1)/t^2-1]v_l.

For0<=l<=38, the vector Z_l=(v_l,v_l'/C) satisfies a first-order system
whose matrix has infinity norm at most C: its first row norm is C,
and its second is |l(l+1)/t^2-1|/C<=C. Indeed
|l(l+1)/t^2-1|<=1+1482/a^2<(1+39/a)^2<=C^2.
The integral inequality for this system, iterated into the exponential
series, gives

    |v_l(t)-v_l(m)| <= M_l(exp(C h)-1),
    M_l=max(|v_l(m)|,|v_l'(m)|/C).                       (13)

The same bound holds on both sides of m by reversing the independent
variable. Whenever0<=x=C h<1, the exponential power series yields
exp(x)-1<=x/(1-x). It follows for V(t)=t S38(t) that

    V(t)>=V(m)-sum_l |a_l| M_l x/(1-x).                 (14)

Every quantity on the right can be outward enclosed using rational
arithmetic. The derivative used in that evaluation is the exact identity

    v_l'(m)=(l+1)w_l(m)
         -m[j_(l+1)(m)y_l(K)-j_l(K)y_(l+1)(m)].         (15)

Only the finite lower sum is evaluated. The original infinite field is
still controlled by Lemma2.

## Lemma 6: actual finite exact computation and reproducibility

`equator-certificate-v2.mjs`, reproduced below, implements(14). It uses
BigInt integers and outward endpoints at scale S=10^100. All multiplication
and division round outwards. No floating-point operation decides a sign,
interval endpoint, stopping condition, or proof inequality. Small integer
loop indices represent exactly the displayed finite recurrences.

At a rational argument m in[0,40], sine is enclosed by its Taylor
polynomial through degree361 and cosine through degree360, with a common
remainder bound40^362/362!. These are both Taylor polynomials through
degree361 because the degree361 cosine coefficient is zero. Lagrange's
remainder is bounded as stated since derivatives of sine and cosine have
absolute value at most1 on the real line. Rounded polynomial evaluation
is by interval operations; the exact positive remainder bound is computed
with integers. A non-point trig interval is additionally widened by its
radius, using |sin'|,|cos'|<=1.

The actual v2 run began2026-10-02T12:29:24.108Z and ended
2026-10-02T12:29:24.554Z, with process exit0. It examined527 cells,
accepted264, reached maximum depth11, and returned complete=true with
an empty failures array. It certified all20 products in Lemma3 and
the bracket in(11). Each accepted cell has a strictly positive rational
lower bound from(14), and their union is[2,399/10]. Thus S38>0 on this
entire middle interval.

`check-certificate.mjs` separately checks adjacency and full coverage,
the20 endpoint inequalities, all coefficient signs, the stored enclosure
arithmetic, chosen constants and rational midpoint radii. It returned
PASS. This is an integrity check, not a nonauthor review. Reproduction:

    node results/c018_topology/T003/authors/C/equator-certificate-v2.mjs
    node results/c018_topology/T003/authors/C/check-certificate.mjs

The JSON certificate has all264 exact cell endpoints, midpoint enclosures,
growth constants, variation errors and positive lower endpoints, rather
than just a success label. The executable below regenerates it. Any
budget or depth failure makes complete=false and cannot support this proof.

The earlier v1 natural-interval implementation did hit its cell budget;
its complete raw output and source remain preserved. It is not a premise
of this result. The numerical scouts also remain explicitly nonrigorous.

## Executable finite certificate

The following is the exact successful v2 source. Its disk bytes are bound
by BINDING.json along with the returned certificate and complete proof.

```javascript
// Exact rational interval certificate, v2. Preserves v1 and uses ODE variation bounds.
import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const DIG=100,S=10n**BigInt(DIG),L=39;
function floor(a,b){if(b<0n){a=-a;b=-b;}let q=a/b;return a<0n&&a%b!==0n?q-1n:q;}
function ceil(a,b){return -floor(-a,b);}
const I=(a,b=a)=>[a,b],integer=n=>I(BigInt(n)*S);
const neg=a=>[-a[1],-a[0]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[floor(p.reduce((x,y)=>x<y?x:y),S),ceil(p.reduce((x,y)=>x>y?x:y),S)];}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error('interval division contains zero');const f=[floor(a[0]*S,b[0]),floor(a[0]*S,b[1]),floor(a[1]*S,b[0]),floor(a[1]*S,b[1])];const c=[ceil(a[0]*S,b[0]),ceil(a[0]*S,b[1]),ceil(a[1]*S,b[0]),ceil(a[1]*S,b[1])];return[f.reduce((x,y)=>x<y?x:y),c.reduce((x,y)=>x>y?x:y)];}
function square(a){if(a[0]>=0n)return[floor(a[0]*a[0],S),ceil(a[1]*a[1],S)];if(a[1]<=0n)return square(neg(a));return[0n,ceil((a[0]*a[0]>a[1]*a[1]?a[0]*a[0]:a[1]*a[1]),S)];}
function absup(a){return (-a[0]>a[1]?-a[0]:a[1]);}
let factorial=1n;for(let n=2n;n<=362n;n++)factorial*=n;
const tail=ceil(40n**362n*S,factorial);
function sincos(x){
 if(x[0]<0n||x[1]>40n*S)throw Error('trig domain');
 const m=(x[0]+x[1])/2n,h=(x[1]-x[0]+1n)/2n;const X=I(m),XX=square(X);
 let st=X,ct=integer(1),ss=st,cc=ct;
 for(let n=1;n<=180;n++){st=neg(div(mul(st,XX),integer((2*n)*(2*n+1))));ct=neg(div(mul(ct,XX),integer((2*n-1)*(2*n))));ss=add(ss,st);cc=add(cc,ct);}
 return{sin:[ss[0]-tail-h,ss[1]+tail+h],cos:[cc[0]-tail-h,cc[1]+tail+h]};
}
function bessel(t){const {sin,cos}=sincos(t);const j=[div(sin,t)],y=[neg(div(cos,t))];j.push(sub(div(j[0],t),div(cos,t)));y.push(sub(div(y[0],t),div(sin,t)));for(let l=1;l<L;l++){const p=div(integer(2*l+1),t);j.push(sub(mul(p,j[l]),j[l-1]));y.push(sub(mul(p,y[l]),y[l-1]));}return{j,y};}
const B=bessel(integer(40)),coef=[];let c=integer(1),apos=integer(0),aneg=integer(0);
for(let l=0;l<=38;l+=2){if(l)c=div(mul(c,integer(l-1)),integer(l));const a=div(mul(mul(integer(2*l+1),c),B.j[l]),add(square(B.j[l]),square(B.y[l])));coef.push({l,a});if(a[0]>0n)apos=add(apos,a);else if(a[1]<0n)aneg=add(aneg,a);else throw Error('undecided coefficient sign');}
function atpoint(t){const T=bessel(t),modes=[];let V=integer(0);
 for(const {l,a}of coef){const w=sub(mul(T.j[l],B.y[l]),mul(B.j[l],T.y[l]));
 const cross=sub(mul(T.j[l+1],B.y[l]),mul(B.j[l],T.y[l+1]));
 const v=mul(t,w),vp=sub(mul(integer(l+1),w),mul(t,cross));
 V=add(V,mul(a,v));modes.push({l,a,w,v,vp,jKw:mul(B.j[l],w)});}
 return{V,modes};}
const small=atpoint(integer(2));if(small.modes.some(m=>m.jKw[0]<=0n))throw Error('small endpoint positivity failed');
const nearOuter=sub(add(apos,aneg),div(apos,integer(600)));if(nearOuter[0]<=0n)throw Error('outer endpoint positivity failed');
function enclose(a,b){const mid=(a+b)/2n,h=(b-a+1n)/2n;
 const C=I(add(integer(1),div(integer(39),I(a)))[1]); // exact rational upper C>=1+39/a
 const x=mul(C,I(h));if(x[1]>=S/2n)return null;
 const growth=div(x,sub(integer(1),x));const P=atpoint(I(mid));let err=0n;
 for(const m of P.modes){const scaleDerivative=div(m.vp,C),M=I(absup(m.v)>absup(scaleDerivative)?absup(m.v):absup(scaleDerivative));
 err+=mul(mul(I(absup(m.a)),M),growth)[1];}
 return {mid,halfwidth:h,C:C[0],x_upper:x[1],mid_V:P.V,error:err,lower:P.V[0]-err,upper:P.V[1]+err};}
const start=2n*S,end=399n*S/10n,stack=[{a:start,b:end,depth:0}],accepted=[];let cells=0,maxDepth=0,minRatio=null;
const failures=[];const began=new Date().toISOString();
while(stack.length){const cell=stack.pop();cells++;if(cells>25000){failures.push({reason:'cell budget',remaining:stack.length+1});break;}const v=enclose(cell.a,cell.b);
 if(v&&v.lower>0n){accepted.push({...cell,...v});maxDepth=Math.max(maxDepth,cell.depth);const denom=ceil(cell.b*(40n*S-cell.a),S);const ratio=floor(v.lower*S,denom);if(minRatio===null||ratio<minRatio)minRatio=ratio;}
 else if(cell.depth>=20){failures.push({...cell,reason:'max depth',enclosure:v});break;}else{const m=(cell.a+cell.b)/2n;stack.push({a:m,b:cell.b,depth:cell.depth+1},{a:cell.a,b:m,depth:cell.depth+1});}
 if(cells%1000===0)console.log(JSON.stringify({cells,accepted:accepted.length,stack:stack.length,maxDepth}));}
const result={method:'outward-rounded BigInt intervals with radial ODE variation bounds',scale_digits:DIG,K:40,L_finite:38,began,ended:new Date().toISOString(),cells,accepted_count:accepted.length,maxDepth,small_endpoint_modes:small.modes.map(m=>({l:m.l,jKw:m.jKw})),outer_endpoint:{apos,aneg,lower_test:nearOuter},min_normalized_lower:minRatio,failures,complete:failures.length===0&&stack.length===0,coefficients:coef,accepted};
fs.writeFileSync(path.join(base,'equator-certificate-v2.json'),JSON.stringify(result,(_k,v)=>typeof v==='bigint'?v.toString():v,2)+'\n');
console.log(JSON.stringify({...result,accepted:undefined,coefficients:undefined,small_endpoint_modes:undefined},(_k,v)=>typeof v==='bigint'?v.toString():v,2));
if(!result.complete)process.exitCode=2;
```

## Main theorem: source-specific equatorial sign and absence of an inner wall

### Statement

Fix k>0,d in S2,p(x)=exp(ik d.x),R=40/k and the complete U_R defined in
STATEMENT.md. For every0<r<R, Im U_R(r,mu=0)>0. There is no bounded open
E with0 in E, closure(E) compactly inside B_R, and U_R=0 on all of
boundary(E). This includes all smooth embedded ball interiors in the
T003 target. Only this K40 source is decided.

### Proof

Lemmas3,4,6 cover respectively(0,2],[399/10,40),[2,399/10], and prove
S38(t)>0 on their union(0,40). Lemmas1,2 give
Im U_R(t/k,0)>S38(t)>0, including the entire positive even tail.

Choose any unit e perpendicular to d. Since0 is interior to E, an initial
segment{se:0<=s<epsilon} lies in E. Let b be its first exit distance.
Boundedness and closure(E) compactly inside B_R imply0<b<R, and the
first exit point be belongs to boundary(E). At that point mu=0 and
Im U_R(b,0)>0, contradicting the alleged complete zero wall.
This argument neither supposes E is star-shaped nor asserts uniqueness
of a ray intersection; it uses just its first exit. It does not use axial
root multiplicity, analyticity of the wall, or a highest singular mode.

For completeness, test the physical equivalence without changing domains.
If E is smooth,0 in E, closure(E) compactly inside B_R, its own exterior
G_E is connected, and the continued U_R has zero trace on its complete
wall, then0 does not belong to G_E. The analytically continued field is
source-free everywhere on G_E. On its unbounded part its decomposition
is the unchanged coefficient-one plane p plus the sphere's outgoing
scattered field. Hence the outgoing exterior Dirichlet uniqueness theorem
identifies this field with E's actual total field, so their full far fields
coincide. Conversely, same far fields imply equality of scattered fields
outside B_R by the full outgoing spherical expansion and Rellich's lemma.
Both total fields are analytic on connected G_E, so equality continues
through G_E. Traces give the complete zero-wall condition. Thus the
excluded wall would indeed have been an actual equal-data competitor;
the exclusion has tested the original physical matching target.

The exterior uniqueness invoked here has its standard exact real-k scope:
the outgoing difference solves Helmholtz in a connected smooth exterior
and has zero full Dirichlet trace. The imaginary Green identity and
radiation condition imply zero far field; the complete outgoing harmonic
expansion then vanishes outside a ball, and analytic continuation gives
zero on the connected exterior. No interior nonresonance is required.
Only the scattered difference is outgoing, never the total field.

### Evidence boundary and first open arrow

There is no identified unsupported mathematical line in this complete
author argument. Its finite inequality is supported by the exact
integer program and full returned enclosures, while the infinite tail
and both endpoints are analytical. It remains an AUTHOR result pending
the lead's independent nonauthor reconstruction and verifier decision
on exact bound bytes. That independent validation is the first open
acceptance arrow; the author has called neither service nor reviewer.
No later edit inherits any acceptance. General CB/SC uniqueness and
other sources remain unresolved; this proof supplies no global reduction.
