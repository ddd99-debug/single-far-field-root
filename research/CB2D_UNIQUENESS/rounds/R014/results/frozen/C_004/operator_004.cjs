'use strict';
// Fixed a=2,b=6 diagnostic. No external packages. Binary64 is discovery
// arithmetic, not a validated numerical certificate.
const fs = require('node:fs');
const path = require('node:path');
const C = (x,y=0)=>[x,y];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
const mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const scale=(a,s)=>[a[0]*s,a[1]*s];
const conj=a=>[a[0],-a[1]];
const abs=a=>Math.hypot(...a);
const div=(a,b)=>{
  if(Math.abs(b[0])>=Math.abs(b[1])){
    const r=b[1]/b[0],den=b[0]+b[1]*r;
    return [(a[0]+a[1]*r)/den,(a[1]-a[0]*r)/den];
  }
  const r=b[0]/b[1],den=b[1]+b[0]*r;
  return [(a[0]*r+a[1])/den,(a[1]*r-a[0])/den];
};
const ipow=n=>[C(1),C(0,1),C(-1),C(0,-1)][((n%4)+4)%4];
const gamma=0.577215664901532860606512090082402431;
function kahan(xs) {
  let s=0,c=0;
  for(const x of xs){const y=x-c,t=s+y;c=(t-s)-y;s=t;}
  return s;
}
function jseries(n,z) {
  let t=1;
  for(let l=1;l<=n;l++)t*=z/(2*l);
  const terms=[t];
  for(let k=1;k<160;k++) {
    t*=-(z*z/4)/(k*(n+k)); terms.push(t);
    if(k>30 && Math.abs(t)<1e-40*Math.max(1e-300,Math.abs(terms[0])))break;
  }
  return kahan(terms);
}
function ysmall(n,z) {
  let t=1,hk=0,hn=0;
  for(let l=1;l<=n;l++){t*=z/(2*l);hn+=1/l;}
  const terms=[t*(hk+hn-2*gamma)];
  for(let k=1;k<160;k++){
    t*=-(z*z/4)/(k*(n+k));hk+=1/k;hn+=1/(n+k);
    terms.push(t*(hk+hn-2*gamma));
    if(k>30 && Math.abs(t)<1e-45)break;
  }
  return 2/Math.PI*Math.log(z/2)*jseries(n,z)
    -(n===1?2/z:0)/Math.PI-kahan(terms)/Math.PI;
}
function bessels(z,N) {
  const J=Array.from({length:N+2},(_,n)=>jseries(n,z));
  const Y=[ysmall(0,z),ysmall(1,z)];
  for(let n=1;n<N+1;n++)Y.push(2*n/z*Y[n]-Y[n-1]);
  const H=J.map((x,n)=>C(x,Y[n]));
  const wr=[];
  for(let n=0;n<Math.min(N,20);n++)
    wr.push(J[n+1]*Y[n]-J[n]*Y[n+1]-2/(Math.PI*z));
  return {J,Y,H,wronskianMaxError:Math.max(...wr.map(Math.abs))};
}
const N=800,a=2,b=6,A=bessels(a,N),B=bessels(b,N);
function normalizedHankel(z,bes){
  const out=[bes.H[0]],factor=[1,z/2];
  for(let n=1;n<=N+1;n++){
    if(n>1)factor[n]=factor[n-1]*z/(2*(n-1));
    let ys;
    if(n<=2)ys=Math.PI*factor[n]*bes.Y[n];
    else ys=out[n-1][1]-(z*z/4)/((n-1)*(n-2))*out[n-2][1];
    out[n]=C(Math.PI*factor[n]*bes.J[n],ys);
  }
  return {out,factor};
}
const NA=normalizedHankel(a,A),NB=normalizedHankel(b,B);
function normalDerivative(z,nh){
  return nh.out.map((v,n)=>div(scale(mul(C(0,-1),ipow(n)),
    n===0?2/(Math.PI*z):2*nh.factor[n]/z),v));
}
const qA=normalDerivative(a,NA),qB=normalDerivative(b,NB);
const m=NA.out.map((v,n)=>div(NB.out[n],v));
const e=m.map((v,n)=>scale(v,3**(-n)));
const T=A.J.map((v,n)=>mul(ipow(n),sub(C(B.J[n]),scale(e[n],v))));
const get=(v,n)=>v[Math.abs(n)]??C(0);
function evalEven(q,theta,scaleArg=1,cut=80) {
  let val=get(q,0);
  for(let n=1;n<=cut;n++) {
    val=add(val,mul(q[n],C((scaleArg**n+scaleArg**(-n))*Math.cos(n*theta),
      (scaleArg**n-scaleArg**(-n))*Math.sin(n*theta))));
  }
  return val;
}
function principal(theta,cut=80){
  const qa=evalEven(qA,theta,1,cut),qac=evalEven(qA.map(conj),theta,1,cut);
  const qb=evalEven(qB,theta,3,cut),qbc=evalEven(qB.map(conj),theta,3,cut);
  return mul(C(0,-.5),sub(mul(qbc,qa),mul(qb,qac)));
}
function inspect(){
  let minQa=Infinity,minQb=Infinity,minSymbol=Infinity,maxSymbol=0;
  let minQaTheta=0,minQbTheta=0,minSymbolTheta=0,total=0,prev=null,first=null;
  const sampleCount=16384;
  for(let j=0;j<=sampleCount;j++){
    const theta=2*Math.PI*j/sampleCount;
    const qa=abs(evalEven(qA,theta)),qb=abs(evalEven(qB,theta));
    const s=principal(theta),as=abs(s);
    if(qa<minQa){minQa=qa;minQaTheta=theta;}
    if(qb<minQb){minQb=qb;minQbTheta=theta;}
    if(as<minSymbol){minSymbol=as;minSymbolTheta=theta;}
    maxSymbol=Math.max(maxSymbol,as);
    if(prev)total+=Math.atan2(mul(s,conj(prev))[1],mul(s,conj(prev))[0]);
    else first=s;
    prev=s;
  }
  return {sampleCount,minQa,minQaTheta,minQb,minQbTheta,
    minSymbol,minSymbolTheta,maxSymbol,sampledWinding:total/(2*Math.PI),
    endpoints:[principal(0),principal(Math.PI)],first};
}
function lentry(n,j,cut=40) {
  let s=0;
  for(let l=j-cut;l<=j+cut;l++){
    const z=mul(mul(conj(get(qB,n-l)),scale(get(m,l),3**(Math.abs(n)-Math.abs(l)))),get(qA,l-j));
    s+=z[1];
  }
  return s;
}
function rhs(n,cut=65) {
  let s=0;
  for(let l=-cut;l<=cut;l++)s+=mul(conj(get(qB,n-l)),get(T,l))[1];
  return s*3**Math.abs(n);
}
if(require.main===module){
  const out={
    status:'UNCERTIFIED_BINARY64_DISCOVERY',seed:{a,b},
    arithmeticCorrection:'Initial squared-denominator division overflowed at high n; replaced with scaled complex division before use.',
    runtime:process.version,
    besselChecks:[A.wronskianMaxError,B.wronskianMaxError],
    lowModes:Array.from({length:13},(_,n)=>({n,J2:A.J[n],Y2:A.Y[n],
      J6:B.J[n],Y6:B.Y[n],q2:qA[n],q6:qB[n],e:e[n],m:m[n],T:T[n]})),
    highModes:[20,40,60,80,100].map(n=>({n,m:m[n],q2:qA[n],q6:qB[n]})),
    inspection:inspect()
  };
  const outPath=path.join(__dirname,'operator_probe_004.json');
  fs.writeFileSync(outPath,JSON.stringify(out,null,2)+'\n');
  console.log(JSON.stringify(out,null,2));
}
module.exports={C,add,sub,mul,scale,conj,abs,div,ipow,A,B,qA,qB,e,m,T,
  get,evalEven,principal,lentry,rhs};

