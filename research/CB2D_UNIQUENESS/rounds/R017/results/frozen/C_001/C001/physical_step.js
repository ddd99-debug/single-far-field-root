'use strict';
// One real, area-preserving geometric step driven by the ORIGINAL physical output.
// DISCOVERY only. Full continuous source error and inverse bound remain UNKNOWN.
const P=require('./physical_probe.js'),fs=require('fs'),path=require('path'),PI=Math.PI;
function derivative(outer,power){
  const g=outer.g,N=g.N,{V,K}=P.sourceOperators(g),A=new Float64Array(2*N*N),rhs=new Float64Array(2*N);
  for(let i=0;i<N;i++)for(let j=0;j<N;j++){const a=2*(i*N+j),b=2*(j*N+i),w=g.speed[j]/g.speed[i];A[a]=w*K[b]+V[a+1];A[a+1]=w*K[b+1]-V[a];if(i===j)A[a]+=.5;}
  for(let i=0;i<N;i++){const v=g.r*Math.sin(g.t[i]),h=v**power*(Math.cos(g.alpha)*g.nx[i]+Math.sin(g.alpha)*g.ny[i]);rhs[2*i]=h*outer.q[2*i];rhs[2*i+1]=h*outer.q[2*i+1];}
  const sol=P.solve(A,rhs,N),mu=sol.x,F=new Float64Array(1024),h=2*PI/N;
  // Boundary value is +h q, so this is derivative of F_D-F_Omega.
  for(let a=0;a<512;a++){const c=Math.cos(2*PI*a/512),s=Math.sin(2*PI*a/512);let re=0,im=0;for(let j=0;j<N;j++){const ph=-(c*g.x[j]+s*g.y[j]),cr=Math.cos(ph),ci=Math.sin(ph),w=h*g.speed[j]*(c*g.nx[j]+s*g.ny[j]+1),mr=mu[2*j],mi=mu[2*j+1];re+=w*(mi*cr+mr*ci);im+=w*(-mr*cr+mi*ci);}F[2*a]=re;F[2*a+1]=im;}
  return{F,linear_residual:P.maxabs(P.subtract(P.matvec(A,mu,N),rhs)),mu_interleaved:Array.from(mu)};
}
function slope(R,dR){let s=0;for(let i=0;i<R.length;i++)s+=R[i]*dR[i];return s*2*PI/512/(P.norm2(R)*Math.sqrt(2*PI/512));}
const N=Number(process.argv[2]||512),inner=P.forward(P.geometry(N,3,1,PI/5,0,0,.04)),outer=P.forward(P.geometry(N,5,1,PI/5,0,0,.04));
const R=P.subtract(inner.F,outer.F),db=derivative(outer,2),dg=derivative(outer,3),gb=slope(R,db.F),gg=slope(R,dg.F);
let step;
if(process.argv[3])step=JSON.parse(fs.readFileSync(path.join(__dirname,process.argv[3]),'utf8')).step;
else{const n=Math.hypot(gb/25,gg/125),s=1;step={delta_beta:-s*gb/(625*n),delta_gamma:-s*gg/(15625*n),physical_sup_budget:s*Math.SQRT2,selection:'one unit in scaled (25 beta,125 gamma) coefficient metric; selected by physical-output derivative'};}
const beta=1+step.delta_beta,gamma=.04+step.delta_gamma,inclusion_margin=2-9*Math.abs(step.delta_beta)-27*Math.abs(step.delta_gamma);
if(!(inclusion_margin>0 && gamma>0))throw new Error('unpaid geometric step');
const changed=P.forward(P.geometry(N,5,beta,PI/5,0,0,gamma)),RR=P.subtract(inner.F,changed.F),tr=P.fieldAt(inner,changed.g),J=P.subtract(tr.dn,changed.q),weights=changed.g.speed.map(v=>v*2*PI/N);
const rec={status:'AUTHOR_DISCOVERY_NOT_CERTIFIED',timestamp:new Date().toISOString(),N,inner:P.pack(inner),outer_before:P.pack(outer),outer_after:P.pack(changed),step,beta,gamma,inclusion_margin,physical_before:P.norm2(R)*Math.sqrt(2*PI/512),physical_after:P.norm2(RR)*Math.sqrt(2*PI/512),physical_derivative_beta:gb,physical_derivative_gamma:gg,predicted_change:gb*step.delta_beta+gg*step.delta_gamma,actual_change:(P.norm2(RR)-P.norm2(R))*Math.sqrt(2*PI/512),outer_trace_L2_after:P.norm2(tr.U,weights),outer_normal_L2_after:P.norm2(J,weights),derivative_beta:db,derivative_gamma:dg,full_source_error_bound:'UNKNOWN',full_annular_kernel:'UNKNOWN',GL2_source_residual:'UNKNOWN',continuation_inverse_radius:'UNKNOWN'};
rec.derivative_beta.F=Array.from(db.F);rec.derivative_gamma.F=Array.from(dg.F);
P.save('raw_physical_step_'+N+'.json',rec);
console.log(JSON.stringify({N,beta,gamma,step,inclusion_margin,before:rec.physical_before,after:rec.physical_after,gb,gg,predicted:rec.predicted_change,actual:rec.actual_change,T_after:rec.outer_trace_L2_after,J_after:rec.outer_normal_L2_after,before_forward:outer.diagnostics,after_forward:changed.diagnostics}));
