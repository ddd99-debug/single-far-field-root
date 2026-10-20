'use strict';
const fs=require('node:fs'),path=require('node:path');
const {qA,qB,m}=require('./operator_004.cjs');
const N=400,M=480,O=580,J=680,Fcut=60,Qcut=40,DEN=1e14;
const F={};
for(let k=-Fcut;k<=Fcut;k++)F[k]=[qB[Math.abs(k)][0]*3**k,-qB[Math.abs(k)][1]*3**k];
function entry(n,j){
 let out=0;
 for(let l=Math.max(n-Fcut,j-Qcut);l<=Math.min(n+Fcut,j+Qcut);l++){
  const f=F[n-l],mm=m[Math.abs(l)],q=qA[Math.abs(l-j)],t=l<0?3**(2*l):1;
  out+=t*((f[0]*mm[0]-f[1]*mm[1])*q[1]+(f[0]*mm[1]+f[1]*mm[0])*q[0]);
 }
 return out;
}
function cosine(n,j){
 if(j===0)return (n===0?1:Math.SQRT2)*entry(n,0);
 return (n===0?1/Math.SQRT2:1)*(entry(n,j)+entry(n,-j));
}
const mat=Array.from({length:O+1},(_,n)=>Float64Array.from({length:M+1},(_,j)=>cosine(n,j)));
const R=mat.map(x=>Float64Array.from(x)),vs=[];
for(let j=0;j<=M;j++){
 const v=Float64Array.from({length:O+1-j},(_,k)=>R[j+k][j]);
 const norm=Math.hypot(...v);v[0]+=v[0]>=0?norm:-norm;
 const vn=Math.hypot(...v);for(let k=0;k<v.length;k++)v[k]/=vn;
 for(let c=j;c<=M;c++){
  let d=0;for(let k=0;k<v.length;k++)d+=v[k]*R[j+k][c];
  for(let k=0;k<v.length;k++)R[j+k][c]-=2*v[k]*d;
 }
 vs.push(v);
}
const Q=Array.from({length:O+1},(_,i)=>Float64Array.from({length:M+1},(_,j)=>i===j?1:0));
for(let j=M;j>=0;j--){
 const v=vs[j];
 for(let c=0;c<=M;c++){
  let d=0;for(let k=0;k<v.length;k++)d+=v[k]*Q[j+k][c];
  for(let k=0;k<v.length;k++)Q[j+k][c]-=2*v[k]*d;
 }
}
const inverse=[];
for(let i=0;i<N;i++){
 const z=new Float64Array(M+1);
 for(let j=0;j<=M;j++){
  let t=j===i?1:0;
  for(let k=0;k<j;k++)t-=R[k][j]*z[k];
  z[j]=t/R[j][j];
 }
 const row=new Float64Array(O+1);
 for(let n=0;n<=O;n++){
  let t=0;for(let j=0;j<=M;j++)t+=z[j]*Q[n][j];
  row[n]=Math.round(t*DEN)/DEN;
 }
 inverse.push(row);
}
const full=Array.from({length:O+1},(_,n)=>Float64Array.from({length:J+1},(_,j)=>cosine(n,j)));
let err2=0,finiteErr2=0,crossErr2=0,r2=0,maxerr=0;
for(let i=0;i<N;i++){
 for(const x of inverse[i])r2+=x*x;
 for(let j=0;j<=J;j++){
  let t=-(i===j?1:0);
  for(let n=Math.max(0,j-100);n<=Math.min(O,j+100);n++)t+=inverse[i][n]*full[n][j];
  err2+=t*t;if(j<=M)finiteErr2+=t*t;else crossErr2+=t*t;maxerr=Math.max(maxerr,Math.abs(t));
 }
}
const report={status:'UNCERTIFIED_FINITE_BLOCK_DISCOVERY',N,M,O,J,Fcut,Qcut,
 inverseFrobenius:Math.sqrt(r2),errorFrobenius:Math.sqrt(err2),
 finiteErrorFrobenius:Math.sqrt(finiteErr2),crossErrorFrobenius:Math.sqrt(crossErr2),maxerr,
 denominator:DEN.toFixed(0),inverse:inverse.map(row=>Array.from(row,x=>Math.round(x*DEN).toString()))};
fs.writeFileSync(path.join(__dirname,'finite_block_004.json'),JSON.stringify(report)+'\n');
console.log(JSON.stringify({...report,inverse:'stored'},null,2));
module.exports={entry,cosine};
