// Exact small algebra reconstruction. BigInt rational coefficients only.
// No floating scattering, interval replay, parameter scan or external packages.
import {writeFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {dirname,join} from 'node:path';
const outdir=dirname(fileURLToPath(import.meta.url));
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;};
const rat=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error('zero denominator');if(b<0n){a=-a;b=-b;}const d=gcd(a,b);return {a:a/d,b:b/d};};
const plus=(x,y)=>rat(x.a*y.b+y.a*x.b,x.b*y.b);
const times=(x,y)=>rat(x.a*y.a,x.b*y.b);
const neg=x=>rat(-x.a,x.b);
const divide=(x,y)=>rat(x.a*y.b,x.b*y.a);
const lt=(x,y)=>x.a*y.b<y.a*x.b;
const eq=(x,y)=>x.a===y.a&&x.b===y.b;
const txt=x=>String(x.a)+(x.b===1n?'':'/'+String(x.b));
const check=(x,msg)=>{if(!x)throw Error(msg);};
const zero=rat(0),one=rat(1);
const poly=entries=>new Map(entries.map(([e,c])=>[e.join(','),typeof c==='object'?c:rat(c)]).filter(([,c])=>c.a!==0n));
const add=(p,q)=>{let r=new Map(p);for(const [m,c]of q){const d=plus(r.get(m)||zero,c);if(d.a)r.set(m,d);else r.delete(m);}return r;};
const scale=(p,c)=>new Map([...p].map(([e,v])=>[e,times(v,c)]).filter(([,v])=>v.a));
const mul=(p,q)=>{let r=new Map();for(const [m,c]of p)for(const [n,d]of q){const es=m.split(',').map(Number),fs=n.split(',').map(Number);const e=es.map((v,i)=>v+fs[i]).join(',');r=add(r,new Map([[e,times(c,d)]]));}return r;};
const power=(p,n,dim)=>{let r=poly([[Array(dim).fill(0),one]]);for(let j=0;j<n;j++)r=mul(r,p);return r;};
const same=(p,q)=>p.size===q.size&&[...p].every(([m,c])=>q.has(m)&&eq(c,q.get(m)));
const show=(p,names)=>[...p].sort(([a],[b])=>{const aa=a.split(',').map(Number),bb=b.split(',').map(Number);const da=aa.reduce((x,y)=>x+y,0),db=bb.reduce((x,y)=>x+y,0);if(da!==db)return da-db;for(let i=0;i<aa.length;i++)if(aa[i]!==bb[i])return aa[i]-bb[i];return 0;}).map(([e,c])=>txt(c)+e.split(',').map((v,i)=>Number(v)?'*'+names[i]+(v==='1'?'':'^'+v):'').join('')).join(' + ')||'0';
const P0=poly([[[0],1]]),X=poly([[[1],1]]),X2=poly([[[2],1]]);
const A=[P0,P0],B=[new Map(),scale(X,rat(-1))];
for(let l=1;l<6;l++){A.push(add(scale(A[l],rat(2*l+1)),scale(mul(X2,A[l-1]),rat(-1))));B.push(add(scale(B[l],rat(2*l+1)),scale(mul(X2,B[l-1]),rat(-1))));}
const lift=(p,which)=>new Map([...p].map(([e,c])=>[which==='a'?e+',0':'0,'+e,c]));
const divisor=poly([[[0,1],1],[[1,0],-1]]);
function divideBminusA(p){let rem=new Map(p),q=new Map();while(rem.size){const degree=Math.max(...[...rem.keys()].map(e=>Number(e.split(',')[1])));if(degree===0)break;const term=new Map([...rem].filter(([e])=>Number(e.split(',')[1])===degree).map(([e,c])=>{const [i,j]=e.split(',').map(Number);return [i+','+(j-1),c];}));q=add(q,term);rem=add(rem,scale(mul(term,divisor),rat(-1)));}check(!rem.size,'remainder b-a');check(same(mul(q,divisor),p),'division identity');return q;}
const PP=poly([[[1,0],1]]),HH=poly([[[0,1],1]]);
const seven=[poly([[[0,0],2]]),HH];
for(let m=2;m<=6;m++)seven.push(add(mul(HH,seven[m-1]),scale(mul(power(PP,2,2),seven[m-2]),rat(-1))));
function symmetrize(p){let out=new Map();for(const [e,c]of p){const [i,j]=e.split(',').map(Number);check(eq(p.get(j+','+i)||zero,c),'symmetry');if(i===j)out=add(out,poly([[[i,0],c]]));else if(i>j){check((i-j)%2===0,'even degree');out=add(out,scale(mul(power(PP,j,2),seven[(i-j)/2]),c));}}return out;}
const seedH=poly([[[0],15],[[1],5],[[2],rat(2,5)]]);
function substitute(p){let out=new Map();for(const [e,c]of p){const [i,j]=e.split(',').map(Number);out=add(out,scale(mul(poly([[[i],1]]),power(seedH,j,1)),c));}return out;}
const rows=[],reduced=[];
for(let l=1;l<=6;l++){const det=add(mul(lift(A[l],'b'),lift(B[l],'a')),scale(mul(lift(B[l],'b'),lift(A[l],'a')),rat(-1)));const quotient=divideBminusA(det),symmetric=symmetrize(quotient),red=substitute(symmetric);reduced.push(red);rows.push({ell:l,A_l:show(A[l],['x']),B_l:show(B[l],['x']),Q_l_p_h:show(symmetric,['p','h']),Q_l_at_seed:show(red,['p'])});}
const coefficients=[[1],[9,3],[],[-4725,-3150,-600,-32],[-382725,-255150,-48195,-2457,rat(-9,5)],[-39293100,-23856525,-3206385,163863,rat(189126,5),rat(5901,5)]];
coefficients.forEach((v,l)=>check(same(reduced[l],poly(v.map((c,i)=>[[i],c]))),'Q_'+(l+1)));
const positive=plus(plus(times(rat(163863),rat(5)),times(rat(189126,5),rat(25))),times(rat(5901,5),rat(125)));
check(eq(positive,rat(1912470))&&lt(positive,rat(3206385)),'Q6 sign bound');
let rem=poly([[[4],1],[[5],-4],[[6],6],[[7],-4],[[8],1]]),quotient=new Map();const denominator=poly([[[0],1],[[2],1]]);
while(rem.size&&Math.max(...[...rem.keys()].map(Number))>=2){const d=Math.max(...[...rem.keys()].map(Number));const term=poly([[[d-2],rem.get(String(d))]]);quotient=add(quotient,term);rem=add(rem,scale(mul(term,denominator),rat(-1)));}
check(same(rem,poly([[[0],-4]])),'pi remainder');
let polyIntegral=zero;for(const[e,c]of quotient)polyIntegral=plus(polyIntegral,divide(c,rat(Number(e)+1)));
check(eq(polyIntegral,rat(22,7)),'pi upper integral');
let atanLower=zero;for(let j=0;j<8;j++)atanLower=plus(atanLower,rat(j%2?-1:1,2*j+1));
check(lt(rat(3,4),atanLower),'pi lower');
check(lt(times(rat(22,7),rat(22,7)),rat(10)),'pi2<10');
check(eq(plus(times(rat(22,7),rat(22,7)),rat(5)),times(rat(27,7),rat(27,7))),'b<7');
const norm08=[241n,263n,873n,731n].reduce((s,x)=>s+x*x,0n),norm09=[203n,318n,407n,843n].reduce((s,x)=>s+x*x,0n);
check(norm08===1423740n&&norm08<1200n**2n,'old norm08');check(norm09===1018631n&&norm09<1010n**2n,'old norm09');check(lt(rat(40),rat(53365,1200))&&lt(rat(40),rat(41181,1010)),'old boundary margin');
const beta=v=>divide(times(rat(2,25),rat(2,25)),plus(plus(one,times(rat(9,100),rat(9,100))),times(v,v)));
check(eq(beta(rat(1,10)),rat(64,10181)),'fixed v margin');check(eq(beta(rat(3,20)),rat(32,5153)),'extended v margin');
const result={scope:'Small exact identities only; no old certificate run',arithmetic:'BigInt rationals, integer exponents',recurrence:'A_(l+1)=(2l+1)A_l-x^2 A_(l-1), same B',determinant:'phi_l(b)=(b-a)Q_l/(ab)^(l+1) for b-a=2n*pi',seed_substitution:'h=a^2+b^2=(2p^2+25p+75)/5',rows,Q6_positive_upper:txt(positive),Q6_negative_p2_margin:txt(plus(rat(3206385),neg(positive))),pi_upper_division:show(quotient,['x']),pi_upper_remainder:'-4/(1+x^2)',pi_upper_integral:txt(polyIntegral),pi_lower_eight_terms:txt(atanLower),pi_lower_margin:txt(plus(atanLower,rat(-3,4))),old_boundary_squares:[String(norm08),String(norm09)],beta_squared_fixed:txt(beta(rat(1,10))),beta_squared_extended:txt(beta(rat(3,20))),all_assertions_passed:true};
const payload=JSON.stringify(result,null,2)+'\n';writeFileSync(join(outdir,'exact_checks.json'),payload);process.stdout.write(payload);
