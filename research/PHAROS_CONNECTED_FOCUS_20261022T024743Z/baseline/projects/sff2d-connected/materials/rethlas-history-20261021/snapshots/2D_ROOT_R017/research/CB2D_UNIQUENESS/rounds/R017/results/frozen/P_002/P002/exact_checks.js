"use strict";
// Author-side coefficient checks only. No PDE discretization or proof service.
// Coefficients are BigInt; arrays are polynomials in tau in increasing order.
const trim=p=>{p=p.slice();while(p.length>1&&p.at(-1)===0n)p.pop();return p;};
const add=(p,q)=>trim(Array.from({length:Math.max(p.length,q.length)},(_,i)=>(p[i]||0n)+(q[i]||0n)));
const neg=p=>p.map(x=>-x);
const sub=(p,q)=>add(p,neg(q));
const scale=(p,c)=>trim(p.map(x=>x*c));
const mul=(p,q)=>{const r=Array(p.length+q.length-1).fill(0n);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]+=p[i]*q[j];return trim(r);};
const zero=p=>trim(p).every(x=>x===0n);
const str=p=>trim(p).map(String);
const tau=[0n,1n], twoTau=[0n,2n];
function primitiveResidual(A,B,C){
  // Primitive is exp(2*tau*x)*(A+B*cos(2x)+C*sin(2x))/(4*tau).
  const got=[mul(twoTau,A),add(mul(twoTau,B),scale(C,2n)),sub(mul(twoTau,C),scale(B,2n))];
  const target=[[0n,2n,0n,2n],[0n,2n,0n,-2n],[0n,0n,4n]];
  return got.map((p,i)=>sub(p,target[i]));
}
const corrected=primitiveResidual([1n,0n,1n],[0n,0n,-1n],[0n,1n]);
const wrong1=primitiveResidual([1n],[1n],[0n,1n]);
const wrong2=primitiveResidual([1n,0n,1n],[1n,0n,-1n],[0n,2n]);
const endpoint=sub(add([1n,0n,1n],[0n,0n,-1n]),[1n]);
// Complex leading flux checks, exact integer arithmetic at several parameter values.
// A=n.a, B=a.d, D=n.d; this algebraic identity does not need the geometric constraints.
const complexMul=(z,w)=>[z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]];
const conj=z=>[z[0],-z[1]];
const fluxChecks=[];
for(const t of [1n,2n,5n])for(const k of [1n,3n])for(const A of [-1n,0n,1n]){
  const c=t*t+k*k;
  const outgoing=2n*complexMul([t*A,k],conj([t,k*A]))[0]-A*c+A*c;
  const residual=outgoing-2n*c*A;
  const B=2n,D=-3n;
  const plane=2n*complexMul([t*A,k*D],conj([t,k*B]))[0]-A*c+A*c;
  const planeResidual=plane-2n*(t*t*A+k*k*B*D);
  fluxChecks.push({tau:String(t),k:String(k),A:String(A),outgoing_residual:String(residual),plane_residual:String(planeResidual)});
}
const passed=corrected.every(zero)&&zero(endpoint)&&!wrong1.every(zero)&&!wrong2.every(zero)&&fluxChecks.every(r=>r.outgoing_residual==="0"&&r.plane_residual==="0");
const report={
  scope:"AUTHOR exact coefficient sanity checks; not an obstacle computation, numerical certificate, independent audit, or whole proof verification",
  arithmetic:"BigInt polynomial and Gaussian-integer arithmetic",
  corrected_primitive_residuals:corrected.map(str),
  endpoint_numerator_minus_one:str(endpoint),
  rejected_guess_1_residuals:wrong1.map(str),
  rejected_guess_2_residuals:wrong2.map(str),
  outgoing_and_plane_flux_checks:fluxChecks,
  checks_passed:passed
};
console.log(JSON.stringify(report,null,2));
if(!passed)process.exitCode=1;
