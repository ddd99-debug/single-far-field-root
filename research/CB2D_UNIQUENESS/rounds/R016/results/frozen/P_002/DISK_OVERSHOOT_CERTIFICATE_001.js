// Exact rational arithmetic, no imports, no sampled far-field replacement.
// Evaluates Re(exp(-2i) q_(B_2)(2,0)) for k=1,d=e1, all modes paid.
// This file is a function body: new Function(source)() returns the report.
const abs = a => a < 0n ? -a : a;
function gcd(a,b) { a=abs(a); b=abs(b); while(b){let t=a%b;a=b;b=t;} return a; }
function R(a,b=1n) { a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}if(!b)throw Error('zero denominator');let g=gcd(a,b);return [a/g,b/g]; }
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]], sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
const cmp=(a,b)=>{let c=a[0]*b[1]-b[0]*a[1];return c<0n?-1:c>0n?1:0;};
const zero=R(0),one=R(1),two=R(2);
// Outward rational rounding controls denominator growth; it is not floating point.
const scaleBound=10n**24n;
function round(r,up){let a=r[0]*scaleBound,b=r[1],q=a/b,t=a%b;if(t!==0n&&((up&&a>0n)||(!up&&a<0n)))q+=up?1n:-1n;return R(q,scaleBound);}
const out=a=>[round(a[0],false),round(a[1],true)];
const I=a=>out([a,a]);
const ia=(a,b)=>out([add(a[0],b[0]),add(a[1],b[1])]);
const ineg=a=>[neg(a[1]),neg(a[0])];
const isub=(a,b)=>ia(a,ineg(b));
function im(a,b){let x=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];x.sort(cmp);return out([x[0],x[3]]);}
function id(a,b){if(cmp(b[0],zero)<=0&&cmp(b[1],zero)>=0)throw Error('interval division through zero');return im(a,[div(one,b[1]),div(one,b[0])]);}
function sq(a){if(cmp(a[0],zero)>=0)return out([mul(a[0],a[0]),mul(a[1],a[1])]);if(cmp(a[1],zero)<=0)return out([mul(a[1],a[1]),mul(a[0],a[0])]);let u=mul(a[0],a[0]),v=mul(a[1],a[1]);return out([zero,cmp(u,v)>0?u:v]);}
const fac=[1n];for(let n=1;n<=1100;n++)fac[n]=fac[n-1]*BigInt(n);
const H=[zero];for(let n=1;n<=1024;n++)H[n]=add(H[n-1],R(1,n));
function atanInv(n,M){let s=zero;for(let m=0;m<=M;m++)s=add(s,R(m%2?-1:1,BigInt(2*m+1)*BigInt(n)**BigInt(2*m+1)));let e=R(1,BigInt(2*M+3)*BigInt(n)**BigInt(2*M+3));return M%2?[s,add(s,e)]:[sub(s,e),s];}
const pi=isub(im(I(R(16)),atanInv(5,25)),im(I(R(4)),atanInv(239,8)));
let log2lo=zero;const LM=16;
for(let m=0;m<=LM;m++)log2lo=add(log2lo,R(2,BigInt(2*m+1)*3n**BigInt(2*m+1)));
const log2tail=R(18,8n*BigInt(2*LM+3)*3n**BigInt(2*LM+3));
const log2=[log2lo,add(log2lo,log2tail)];
// H_N-log N-1/N < gamma < H_N-log N, with N=1024=2^10.
const gam=isub(I(H[1024]),im(I(R(10)),log2));gam[0]=sub(gam[0],R(1,1024));
if(cmp(gam[0],zero)<=0||cmp(gam[1],one)>=0)throw Error('gamma bound failed');
function jy(n){const M=32;let j=zero,w=I(zero);
  for(let m=0;m<=M;m++){
    const t=R(m%2?-1:1,fac[m]*fac[n+m]);j=add(j,t);
    w=ia(w,im(I(t),isub(I(add(H[m],H[n+m])),im(I(two),gam))));
  }
  const next=R(1,fac[M+1]*fac[n+M+1]);
  const J=[sub(j,next),j];
  // Beyond M, coefficient-weighted absolute terms have ratio <1/2.
  const wr=mul(mul(two,next),add(add(H[M+1],H[n+M+1]),mul(two,gam[1])));
  w=ia(w,[neg(wr),wr]);
  let finite=zero;for(let m=0;m<n;m++)finite=add(finite,R(fac[n-m-1],fac[m]));
  const Y=ineg(id(ia(I(finite),w),pi));return[J,Y];
}
function trig(kind){const M=28;let s=zero;for(let m=0;m<=M;m++){let n=2*m+(kind==='sin'?1:0);s=add(s,R((m%2?-1n:1n)*2n**BigInt(n),fac[n]));}let n=2*(M+1)+(kind==='sin'?1:0),e=R(2n**BigInt(n),fac[n]);return[sub(s,e),s];}
const sin2=trig('sin'),cos2=trig('cos');
const N=16;let sr=I(zero),si=I(zero);
for(let n=0;n<=N;n++){
  let [j,y]=jy(n),den=ia(sq(j),sq(y));
  let a=id(j,den),b=ineg(id(y,den)),rr,ii;
  if(n%4===0){rr=a;ii=b;}else if(n%4===1){rr=ineg(b);ii=a;}else if(n%4===2){rr=ineg(a);ii=ineg(b);}else{rr=b;ii=ineg(a);}
  let c=I(R(n===0?1:2));sr=ia(sr,im(c,rr));si=ia(si,im(c,ii));
}
let z=id(isub(im(si,cos2),im(sr,sin2)),pi);
// For n>=4, |Y_n(2)| >= (n-1)!/(2*pi); see derivation.
const fullTail=R(4*(N+1),BigInt(N)*fac[N]);
z=ia(z,[neg(fullTail),fullTail]);
function decimalBound(r,upper){const scale=100000000n;let a=r[0]*scale,b=r[1],q=a/b,rem=a%b;if(rem!==0n&&((upper&&a>0n)||(!upper&&a<0n)))q+=upper?1n:-1n;let sign=q<0n?'-':'';q=abs(q);return sign+(q/scale)+'.'+(q%scale).toString().padStart(8,'0');}
const checks={gamma_between_zero_and_one:cmp(gam[0],zero)>0&&cmp(gam[1],one)<0,full_upper_negative:cmp(z[1],zero)<0,full_upper_below_minus_004:cmp(z[1],R(-4,100))<0,full_lower_above_minus_005:cmp(z[0],R(-5,100))>0};
if(Object.values(checks).some(x=>!x))throw Error('certificate predicate failed');
return {arithmetic:'exact BigInt rational intervals',k:1,d:[1,0],obstacle:'disk radius 2',point:[2,0],quantity:'Re(exp(-2i) q_B2(2,0))',modes_retained:'0 through 16, paired +/-n',complete_tail_fraction:fullTail.map(String),gamma_interval:[decimalBound(gam[0],false),decimalBound(gam[1],true)],result_interval:[decimalBound(z[0],false),decimalBound(z[1],true)],exact_result_fraction:z.map(r=>r.map(String)),checks,scope:'single-obstacle boundary derivative; no pair, root, or far-field truncation claim'};
