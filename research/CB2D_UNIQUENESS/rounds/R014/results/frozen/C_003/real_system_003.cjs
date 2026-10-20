'use strict';
const fs=require('node:fs'),path=require('node:path');
const {C,add,sub,mul,scale,conj,abs,div,qA,qB,e,T,get,evalEven,lentry,rhs}=require('./two_field_003.cjs');
function norm(x){return Math.hypot(...x);}
function householder(matrix,b) {
  const R=matrix.map(row=>Float64Array.from(row)),y=Float64Array.from(b);
  const nr=R.length,nc=R[0].length,diagonal=[];
  for(let j=0;j<nc;j++){
    const v=Float64Array.from({length:nr-j},(_,k)=>R[j+k][j]);
    const nv=norm(v);
    if(nv===0)throw new Error('zero column '+j);
    v[0]+=v[0]>=0?nv:-nv;
    const vn=norm(v);for(let k=0;k<v.length;k++)v[k]/=vn;
    for(let c=j;c<nc;c++){
      let d=0;for(let k=0;k<v.length;k++)d+=v[k]*R[j+k][c];
      for(let k=0;k<v.length;k++)R[j+k][c]-=2*v[k]*d;
    }
    let d=0;for(let k=0;k<v.length;k++)d+=v[k]*y[j+k];
    for(let k=0;k<v.length;k++)y[j+k]-=2*v[k]*d;
    diagonal.push(R[j][j]);
  }
  const x=new Float64Array(nc);
  for(let j=nc-1;j>=0;j--){
    let v=y[j];for(let c=j+1;c<nc;c++)v-=R[j][c]*x[c];
    x[j]=v/R[j][j];
  }
  let inverseFrobeniusSquared=0;
  for(let col=0;col<nc;col++){
    const u=new Float64Array(nc);
    for(let j=nc-1;j>=0;j--){
      let z=j===col?1:0;
      for(let k=j+1;k<nc;k++)z-=R[j][k]*u[k];
      u[j]=z/R[j][j];
      inverseFrobeniusSquared+=u[j]*u[j];
    }
  }
  return {x:Array.from(x),diagonal,tailResidualNorm:norm(y.slice(nc)),
    inverseFrobeniusNorm:Math.sqrt(inverseFrobeniusSquared)};
}
function matrixEntry(n,j) {
  if(j===0)return (n===0?1:Math.SQRT2)*lentry(n,0);
  return (n===0?1/Math.SQRT2:1)*(lentry(n,j)+lentry(n,-j));
}
function inspectResolution(M,N) {
  const mat=Array.from({length:N+1},(_,n)=>Array.from({length:M+1},(_,j)=>matrixEntry(n,j)));
  const b=Array.from({length:N+1},(_,n)=>(n===0?1:Math.SQRT2)*rhs(n));
  const sol=householder(mat,b),h=sol.x;
  const residual=mat.map((row,n)=>row.reduce((s,x,j)=>s+x*h[j],0)-b[n]);
  const checkN=110;
  const resExtended=Array.from({length:checkN+1},(_,n)=>
    h.reduce((s,x,j)=>s+matrixEntry(n,j)*x,0)-(n===0?1:Math.SQRT2)*rhs(n));
  let hmin=Infinity,hmax=-Infinity,gmin=Infinity,gmax=-Infinity;
  let maxUnprojected=0,maxPhase=0;
  const hfour=Array.from({length:M+1},(_,n)=>C(h[n]/(n===0?1:Math.SQRT2)));
  const prod=[];
  for(let n=0;n<=100;n++){
    let z=C(0);
    for(let j=-M;j<=M;j++)z=add(z,scale(get(qA,n-j),h[Math.abs(j)]/(j===0?1:Math.SQRT2)));
    prod.push(mul(get(e,n),z));
  }
  const sampleCount=4096;
  for(let j=0;j<sampleCount;j++){
    const th=2*Math.PI*j/sampleCount;
    const hv=evalEven(hfour,th,1,M)[0],qb=evalEven(qB,th);
    const v=sub(evalEven(prod,th,1,100),evalEven(T,th));
    const quotient=div(v,qb),gv=quotient[0];
    hmin=Math.min(hmin,hv);hmax=Math.max(hmax,hv);
    gmin=Math.min(gmin,gv);gmax=Math.max(gmax,gv);
    maxPhase=Math.max(maxPhase,Math.abs(quotient[1]));
    maxUnprojected=Math.max(maxUnprojected,abs(sub(v,scale(qb,gv))));
  }
  return {M,N,checkN,sampleCount,rhsNorm:norm(b),controlL2:norm(h),
    residualNorm:norm(residual),extendedResidualNorm:norm(resExtended),
    residualFirst20:residual.slice(0,20),fullResidual:residual,
    residualTailNorm:norm(resExtended.slice(N+1)),
    controls:h,sampledControlRange:{h:[hmin,hmax],g:[gmin,gmax]},
    sampledMaxUnprojected:maxUnprojected,sampledMaxQuotientImag:maxPhase,
    finiteInverseFrobeniusNorm:sol.inverseFrobeniusNorm,
    qrDiagonalAbs:sol.diagonal.map(Math.abs)};
}
if(require.main===module){
  const reports=[];
  // The two resolutions test one and the same fixed operator and actual RHS.
  for(const [M,N] of [[32,64],[64,96]])reports.push(inspectResolution(M,N));
  const out={status:'UNCERTIFIED_BINARY64_DISCOVERY',seed:{a:2,b:6},
    equation:'P^-1 Im(conj(q6) E(q2 h)) = P^-1 Im(conj(q6) T)',
    controlBasis:'orthonormal real cosine basis; sine sector homogeneous by parity',
    notes:['All reported samples and finite residuals are diagnostic only.',
      'The unbounded-output inverse problem is not certified by these finite solves.'],
    reports};
  fs.writeFileSync(path.join(__dirname,'real_system_probe_003.json'),JSON.stringify(out,null,2)+'\n');
  console.log(JSON.stringify({...out,reports:reports.map(({controls,qrDiagonalAbs,fullResidual,...r})=>r)},null,2));
}
module.exports={householder,matrixEntry};
