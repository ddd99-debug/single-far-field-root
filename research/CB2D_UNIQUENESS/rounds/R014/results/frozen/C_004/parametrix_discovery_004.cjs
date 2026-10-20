'use strict';
const fs=require('node:fs'),path=require('node:path');
const c=require('./two_field_003.cjs');
const {C,add,sub,mul,scale,conj,abs,div,qA,qB,m,get,principal}=c;
function fft(re,im){
 const N=re.length;
 for(let i=1,j=0;i<N;i++){let bit=N>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;
  if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let len=2;len<=N;len<<=1){const ang=-2*Math.PI/len,wr0=Math.cos(ang),wi0=Math.sin(ang);
  for(let i=0;i<N;i+=len){let wr=1,wi=0;
   for(let j=0;j<len/2;j++){const k=i+j,l=k+len/2,vr=re[l]*wr-im[l]*wi,vi=re[l]*wi+im[l]*wr;
    re[l]=re[k]-vr;im[l]=im[k]-vi;re[k]+=vr;im[k]+=vi;
    const t=wr*wr0-wi*wi0;wi=wr*wi0+wi*wr0;wr=t;}}}
}
const N=8192,K=160,Fcut=60,Qcut=40;
const re=new Float64Array(N),im=new Float64Array(N);
for(let j=0;j<N;j++){const z=div(C(1),principal(2*Math.PI*j/N));re[j]=z[0];im[j]=z[1];}
fft(re,im);
const b={};for(let n=-K;n<=K;n++)b[n]=Math.round(re[(n+N)%N]/N*1e16)/1e16;
const F={},A={},D={};
for(let n=-Fcut;n<=Fcut;n++)F[n]=scale(conj(get(qB,n)),3**n);
for(let n=-Fcut-Qcut;n<=Fcut+Qcut;n++){
 let z=C(0);for(let j=-Fcut;j<=Fcut;j++)z=add(z,mul(F[j],get(qA,n-j)));
 A[n]=z[1];
}
for(let n=-K-Fcut;n<=K+Fcut;n++){
 let z=C(0);for(let j=-K;j<=K;j++)if(F[n-j])z=add(z,scale(F[n-j],b[j]));
 D[n]=z;
}
const BA={};let defect=0;
for(let n=-K-Fcut-Qcut;n<=K+Fcut+Qcut;n++){
 let z=0;for(let j=-K;j<=K;j++)z+=(A[n-j]||0)*b[j];
 BA[n]=z-(n===0?1:0);defect+=Math.abs(BA[n]);
}
const bnorm=Object.values(b).reduce((s,x)=>s+Math.abs(x),0);
const Cnorm=Object.values(D).reduce((s,x)=>s+abs(x),0);
let Qmoment=0;for(let n=1;n<80;n++)Qmoment+=2*n*abs(qA[n]);
const report={status:'UNCERTIFIED_DISCOVERY',seed:[2,6],N,K,Fcut,Qcut,
 bL1:bnorm,CF_L1:Cnorm,q2FirstMoment:Qmoment,BA_minus_I_L1:defect,
 bEdgeMax:Math.max(...Object.entries(b).filter(([n])=>Math.abs(Number(n))>140).map(([,v])=>Math.abs(v))),
 reciprocalMaxImagCoefficient:Math.max(...Array.from(im,x=>Math.abs(x/N))),
 crudeOriginalDiagonalComparisonAt64:12*15833*4.174*8/64,
 commutatorBoundNumerator24:Cnorm*Qmoment*24,
 commutatorAt128:Cnorm*Qmoment*24/(128*127),
 commutatorAt256:Cnorm*Qmoment*24/(256*255),
 b:Object.fromEntries(Object.entries(b).map(([k,v])=>[k,Math.round(v*1e16).toString()])),
 bDenominator:'10000000000000000',F,A,CF:D,BAdefect:BA};
fs.writeFileSync(path.join(__dirname,'parametrix_discovery_004.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify({...report,b:'stored',F:'stored',A:'stored',CF:'stored',BAdefect:'stored'},null,2));
