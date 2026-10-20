'use strict';
// Exact integer interval arithmetic, fixed-point scale 10^80.
// All generated intervals are outward rounded. No floating-point value is
// used in a mathematical bound. Floating-point discovery supplies ONLY
// the finite integer vector w, which is then treated as exact input.
const fs=require('node:fs'),path=require('node:path');
const DIGITS=80,S=10n**BigInt(DIGITS);
const floorDiv=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b;if(a<0n&&a%b!==0n)q--;return q;};
const ceilDiv=(a,b)=>-floorDiv(-a,b);
const I=(l,u=l)=>[l,u];
const Z=I(0n),ONE=I(S);
const int=x=>I(BigInt(x)*S);
const rat=(a,b)=>I(floorDiv(BigInt(a)*S,BigInt(b)),ceilDiv(BigInt(a)*S,BigInt(b)));
const plus=(a,b)=>I(a[0]+b[0],a[1]+b[1]);
const minus=(a,b)=>I(a[0]-b[1],a[1]-b[0]);
const neg=a=>I(-a[1],-a[0]);
function times(a,b){
  const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return I(floorDiv(p.reduce((x,y)=>x<y?x:y),S),ceilDiv(p.reduce((x,y)=>x>y?x:y),S));
}
function over(a,b){
  if(b[0]<=0n&&b[1]>=0n)throw new Error('interval division through zero');
  const lo=[],hi=[];
  for(const x of a)for(const y of b){lo.push(floorDiv(x*S,y));hi.push(ceilDiv(x*S,y));}
  return I(lo.reduce((x,y)=>x<y?x:y),hi.reduce((x,y)=>x>y?x:y));
}
const absUpper=a=>{const x=a[0]<0n?-a[0]:a[0],y=a[1]<0n?-a[1]:a[1];return x>y?x:y;};
const widen=(a,r)=>I(a[0]-r,a[1]+r);
const sq=a=>a[0]>=0n?times(a,a):a[1]<=0n?times(neg(a),neg(a)):I(0n,ceilDiv(absUpper(a)**2n,S));
const sum=xs=>xs.reduce(plus,Z);
function isqrt(x){
  if(x<2n)return x;
  let r=1n<<BigInt(Math.ceil(x.toString(2).length/2));
  for(;;){const t=(r+x/r)/2n;if(t>=r)return r;r=t;}
}
const sqrtI=a=>I(isqrt(a[0]*S),isqrt(a[1]*S)+1n);
const sqrt2=sqrtI(int(2));
const CI=(r=Z,i=Z)=>[r,i];
const ca=(a,b)=>CI(plus(a[0],b[0]),plus(a[1],b[1]));
const cs=(a,b)=>CI(minus(a[0],b[0]),minus(a[1],b[1]));
const cm=(a,b)=>CI(minus(times(a[0],b[0]),times(a[1],b[1])),plus(times(a[0],b[1]),times(a[1],b[0])));
const cr=(a,r)=>CI(times(a[0],r),times(a[1],r));
const cc=a=>CI(a[0],neg(a[1]));
const cd=(a,b)=>{const den=plus(sq(b[0]),sq(b[1])),num=cm(a,cc(b));return CI(over(num[0],den),over(num[1],den));};
const cab=a=>absUpper(a[0])+absUpper(a[1]);
const cnorm2=a=>plus(sq(a[0]),sq(a[1]));
const ipow=n=>[CI(ONE),CI(Z,ONE),CI(neg(ONE)),CI(Z,neg(ONE))][((n%4)+4)%4];
const powI=(n,k)=>k>=0?int(BigInt(n)**BigInt(k)):rat(1n,BigInt(n)**BigInt(-k));
function dec(x,places=DIGITS){
  const sign=x<0n?'-':'',v=x<0n?-x:x,t=v.toString().padStart(DIGITS+1,'0');
  return sign+t.slice(0,-DIGITS)+'.'+t.slice(-DIGITS).slice(0,places);
}
const reportI=a=>({lower:dec(a[0]),upper:dec(a[1])});
function atanReciprocal(q,K=160){
  let s=Z;
  for(let j=0;j<K;j++)s=plus(s,rat(j%2?-1n:1n,BigInt(2*j+1)*BigInt(q)**BigInt(2*j+1)));
  const rem=rat(1n,BigInt(2*K+1)*BigInt(q)**BigInt(2*K+1));
  return widen(s,rem[1]);
}
function logRatio(q,K=160){
  // log((q+1)/(q-1)) = 2 sum 1/((2j+1)q^(2j+1)).
  let s=Z;
  for(let j=0;j<K;j++)s=plus(s,rat(2n,BigInt(2*j+1)*BigInt(q)**BigInt(2*j+1)));
  const rem=rat(2n*BigInt(q*q),BigInt(2*K+1)*BigInt(q*q-1)*BigInt(q)**BigInt(2*K+1));
  return I(s[0],s[1]+rem[1]);
}
const pi=minus(times(int(16),atanReciprocal(5)),times(int(4),atanReciprocal(239)));
const log2=logRatio(3),log3=logRatio(2);
function eulerGamma(){
  const N=1024n,B=[[1n,6n],[-1n,30n],[1n,42n],[-1n,30n],[5n,66n],[-691n,2730n]];
  let h=Z;for(let n=1n;n<=N;n++)h=plus(h,rat(1n,n));
  let v=minus(minus(h,times(int(10),log2)),rat(1n,2n*N));
  for(let j=1;j<=B.length;j++)v=plus(v,rat(B[j-1][0],B[j-1][1]*BigInt(2*j)*N**BigInt(2*j)));
  // Euler--Maclaurin periodic-Bernoulli remainder after B12,
  // |R| <= |B12|/(12 N^12), a deliberately non-sharp bound.
  const err=rat(691n,32760n*N**12n);
  return widen(v,err[1]);
}
const gamma=eulerGamma();
const MAX=800,K=100;
function jSeries(n,z){
  const x=BigInt(z/2),u=x*x;
  let term=ONE;
  for(let j=1;j<=n;j++)term=times(term,rat(x,BigInt(j)));
  let s=term;
  for(let j=1;j<=K;j++){term=times(term,rat(-u,BigInt(j*(n+j))));s=plus(s,term);}
  const next=times(term,rat(-u,BigInt((K+1)*(n+K+1))));
  const ratio=rat(u,BigInt((K+2)*(n+K+2)));
  const bound=over(I(absUpper(next)),minus(ONE,ratio))[1];
  return widen(s,bound);
}
function ySmall(n,z,J){
  const x=BigInt(z/2),u=x*x,log=z===2?Z:log3;
  let term=ONE,hk=Z,hn=Z;
  for(let j=1;j<=n;j++){term=times(term,rat(x,BigInt(j)));hn=plus(hn,rat(1,j));}
  let s=times(term,minus(plus(hk,hn),times(int(2),gamma)));
  for(let j=1;j<=K;j++){
    term=times(term,rat(-u,BigInt(j*(n+j))));
    hk=plus(hk,rat(1,j));hn=plus(hn,rat(1,n+j));
    s=plus(s,times(term,minus(plus(hk,hn),times(int(2),gamma))));
  }
  const next=times(term,rat(-u,BigInt((K+1)*(n+K+1))));
  const rho=rat(u,BigInt((K+2)*(n+K+2))),den=minus(ONE,rho);
  const bracket=plus(over(int(2*(n+K+1)+2),den),over(times(int(2),rho),sq(den)));
  s=widen(s,times(I(absUpper(next)),bracket)[1]);
  const finite=n===1?rat(2,z):Z;
  return over(minus(minus(times(times(int(2),log),J),finite),s),pi);
}
function disk(z){
  const J=Array.from({length:MAX+1},(_,n)=>jSeries(n,z));
  const Y0=ySmall(0,z,J[0]),Y1=ySmall(1,z,J[1]);
  const hs=[CI(J[0],Y0)],factors=[ONE,rat(z,2)];
  hs[1]=cr(CI(J[1],Y1),times(pi,factors[1]));
  const Y2=minus(times(rat(2,z),Y1),Y0);
  for(let n=2;n<=MAX;n++){
    factors[n]=times(factors[n-1],rat(z,2*(n-1)));
    const ys=n===2?times(times(pi,factors[n]),Y2):
      minus(hs[n-1][1],times(rat(z*z,4*(n-1)*(n-2)),hs[n-2][1]));
    hs[n]=CI(times(times(pi,factors[n]),J[n]),ys);
  }
  const q=hs.map((v,n)=>cd(cr(cm(CI(Z,neg(ONE)),ipow(n)),
    n===0?over(int(2),times(pi,int(z))):times(rat(2,z),factors[n])),v));
  return {J,hs,q};
}
const A=disk(2),B=disk(6);
const m=A.hs.map((v,n)=>cd(B.hs[n],v));

module.exports={DIGITS,S,I,Z,ONE,int,rat,plus,minus,neg,times,over,absUpper,widen,sq,sqrtI,sqrt2,CI,ca,cs,cm,cr,cc,cd,cab,cnorm2,ipow,powI,dec,reportI,A,B,m};

