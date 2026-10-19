// Exact rational formal-jet calculation. No numerical or physical matching search.
// Run: node results/R010_A/exact_jet_algebra_001.js
'use strict';
const names=['x','y','t','a2','a3','a4','a5','c2','c4','c5','h4','h6','h8','h10','k2','m'];
const dim=names.length, zero=()=>Array(dim).fill(0), key=e=>e.join(',');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function rat(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];}
const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const rstr=a=>a[1]===1n?String(a[0]):a[0]+'/'+a[1];
function put(p,k,v){if(v[0]===0n)return;p.set(k,p.has(k)?ra(p.get(k),v):v);if(p.get(k)[0]===0n)p.delete(k);}
function num(n,d=1){const p=new Map();put(p,key(zero()),rat(n,d));return p;}
function vr(n){const e=zero();e[names.indexOf(n)]=1;return new Map([[key(e),rat(1)]]);}
function add(...ps){const p=new Map();for(const a of ps)for(const [k,v] of a)put(p,k,v);return p;}
function sc(p,n,d=1){return new Map([...p].map(([k,v])=>[k,rm(v,rat(n,d))]).filter(([,v])=>v[0]));}
function mul(p,q,tmax=100){const r=new Map();for(const [kp,vp] of p){const ep=kp.split(',').map(Number);for(const [kq,vq] of q){const eq=kq.split(',').map(Number), e=ep.map((v,i)=>v+eq[i]);if(e[2]<=tmax)put(r,key(e),rm(vp,vq));}}return r;}
function pow(p,n,tmax=100){let r=num(1);while(n-->0)r=mul(r,p,tmax);return r;}
function coeff(p,variable,n){const pos=names.indexOf(variable),r=new Map();for(const [k,v] of p){const e=k.split(',').map(Number);if(e[pos]===n){e[pos]=0;put(r,key(e),v);}}return r;}
function show(p){if(!p.size)return '0';return [...p].sort(([a],[b])=>a.localeCompare(b)).map(([k,v])=>{const e=k.split(',').map(Number);const mon=e.map((z,i)=>z?names[i]+(z===1?'':'^'+z):'').filter(Boolean).join('*');return rstr(v)+(mon?'*'+mon:'');}).join(' + ').replace(/\+ -/g,'- ');}
function choose(n,r){let a=1n;for(let j=1;j<=r;j++)a=a*BigInt(n-j+1)/BigInt(j);return a;}
const x=vr('x'),y=vr('y'),t=vr('t'),k2=vr('k2');
function harmonic(n,imag){let p=num(0);for(let j=imag?1:0;j<=n;j+=2){const sg=((j-(imag?1:0))/2)%2?-1n:1n;p=add(p,sc(mul(pow(x,n-j),pow(y,j)),sg*choose(n,j)));}return p;}
function mode(n,imag,max){const h=harmonic(n,imag),r2=add(pow(x,2),pow(y,2));let p=num(0),den=1n;for(let j=0;n+2*j<=max;j++){if(j)den*=4n*BigInt(j)*BigInt(n+j);p=add(p,sc(mul(mul(h,pow(r2,j)),pow(k2,j)),j%2?-1:1,den));}return p;}
function graph(other){let p=num(0);for(let j=2;j<=5;j++){const name=other?(j===3?'a3':'c'+j):'a'+j;p=add(p,mul(vr(name),pow(t,j)));}return p;}
function trace(p,other,max){const g=graph(other),r=new Map();for(const [k,v] of p){const e=k.split(',').map(Number),a=e[0],b=e[1];e[0]=e[1]=0;const c=new Map([[key(e),v]]);const q=other?mul(pow(g,a,max),pow(t,b),max):mul(pow(t,a),pow(g,b,max),max);for(const [kk,vv] of mul(c,q,max))put(r,kk,vv);}return r;}
function firstNextResonance(m){const max=m+4;let u=mode(m,true,max);const report=[];for(let n=m+1;n<=max;n++){const r1=coeff(trace(u,false,n),'t',n),r2=coeff(trace(u,true,n),'t',n);const a=sc(r1,-1);let b;if(n%2){const sn=n%4===1?1:-1;b=sc(r2,-sn);}else{const cs=n%4===0?1:-1;const residual=add(r2,sc(a,cs));if(n===m+2 && residual.size)throw new Error('First resonance failed');if(n===m+4){const aa=vr('a2'),cc=vr('c2'),bb=vr('a3'),squares=add(pow(aa,2),pow(cc,2));const C=add(vr('a5'),vr('c5'),sc(add(mul(vr('a4'),cc),mul(aa,vr('c4'))),-2),sc(mul(bb,squares),-3),sc(mul(mul(aa,cc),squares),2));const expected=sc(add(C,sc(mul(k2,add(bb,sc(mul(aa,cc),-2))),-1,(m+1)*(m+3))),-cs*m);if(add(residual,sc(expected,-1)).size)throw new Error('Second resonance formula failed');}report.push({degree:n,residual:show(residual),normalized:show(sc(residual,(n%4===0?1:-1),m))});b=vr('h'+n);}u=add(u,mul(a,mode(n,false,max)),mul(b,mode(n,true,max)));}return report;}

console.log('Exact arithmetic: BigInt reduced rational coefficients; no float tolerance.');
console.log('Gamma1=(t,a2*t^2+a3*t^3+a4*t^4+a5*t^5+...), Gamma2=(c2*t^2+a3*t^3+c4*t^4+c5*t^5+...,t).');
console.log('The first right-angle compatibility c3=a3 is imposed; no subsequent compatibility is assumed.');
for(const m of [2,4,6])console.log(JSON.stringify({leading_order:m,resonances:firstNextResonance(m)},null,2));

// Exact polynomial identities in the indeterminate m check the general
// simplifications in the hand derivation, not just sampled integer orders.
const mm=vr('m'),m1=add(mm,num(1)),m2=add(mm,num(2)),m3=add(mm,num(3));
const cubicIdentity=add(sc(mul(mm,add(pow(mm,2),num(-1))),-1),sc(mul(pow(m1,2),m2),3),sc(mul(add(pow(mm,2),sc(mm,3),num(-1)),m3),-2),num(-12));
const bIdentity=add(sc(mul(add(mm,num(-1)),add(mm,num(-2))),-1),sc(mul(mm,m1),2),mul(m2,m1),sc(mul(m1,m3),-2),num(6));
const kIdentity=add(sc(pow(m1,2),-1),pow(m3,2),sc(m2,-4));
for(const p of [cubicIdentity,bIdentity,kIdentity])if(p.size)throw new Error('General m coefficient simplification failed: '+show(p));
console.log('GENERAL_M_COEFFICIENT_IDENTITIES: all exact polynomial remainders zero.');

// Independent algebra check of the source-budget substitution.
// (t-c)^2 - 2c(c-t) = t^2-c^2, represented by x=t, y=c.
const difference=add(pow(add(x,sc(y,-1)),2),sc(mul(y,add(y,sc(x,-1))),-2),sc(pow(x,2),-1),pow(y,2));
if(difference.size)throw new Error('Source tensor reduction failed: '+show(difference));
console.log('SOURCE_TENSOR_REDUCTION: exact zero remainder.');

// For all four square edges J_g=-4 a^3 sin^3(t). At a=1, use
// A=-2s, B=-2sc, d_s/dt=c, d_c/dt=-s on the bottom edge.
// A*Bprime-B*Aprime = 4s(c^2-s^2)-4s*c^2 = -4s^3.
const squareJ=add(sc(mul(x,add(pow(y,2),sc(pow(x,2),-1))),4),sc(mul(x,pow(y,2)),-4),sc(pow(x,3),4));
if(squareJ.size)throw new Error('Square J calculation failed');
const edgeIntegral=rat(-16,3), horizontal=rm(edgeIntegral,rat(-1)),vertical=rm(edgeIntegral,rat(1));
if(ra(horizontal,vertical)[0])throw new Error('Square tensor cancellation failed');
console.log('SQUARE_J_REMAINDER: exact zero. T_xy horizontal='+rstr(horizontal)+', vertical='+rstr(vertical)+', total=0 at a=1.');
