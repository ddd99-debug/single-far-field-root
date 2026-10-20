'use strict';
// Discovery only: solve a constrained quadratic in the actual real shape controls,
// then recompute the complete finite outgoing fit at every candidate geometry.
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js');
const inp=JSON.parse(fs.readFileSync(path.join(__dirname,'endpoint_exact_decimal_input_001.json')));
const start=inp.states.find(z=>z.name==='endpoint').x_decimal.map(Number);
const dot=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0),l1=a=>a.reduce((s,v)=>s+Math.abs(v),0);
const weights=[start.map(()=>1),p.modesReflect.map(z=>z[0]),p.modesReflect.map(z=>z[0]**2)];
const budgets=[.7,1.81186594,5.83249954];
function wproject(x,w,b){
 if(dot(x.map(Math.abs),w)<=b)return x.slice();let lo=0,hi=Math.max(...x.map((v,j)=>Math.abs(v)/w[j]));
 for(let k=0;k<70;k++){const t=(lo+hi)/2,s=x.reduce((s,v,j)=>s+w[j]*Math.max(0,Math.abs(v)-t*w[j]),0);if(s>b)lo=t;else hi=t;}
 return x.map((v,j)=>Math.sign(v)*Math.max(0,Math.abs(v)-hi*w[j]));
}
function project(x,all=true){
 const nn=all?3:1,cor=Array.from({length:nn},()=>x.map(()=>0));let y=x.slice();
 for(let it=0;it<200;it++){const before=y.slice();for(let k=0;k<nn;k++){const z=y.map((v,j)=>v+cor[k][j]),q=wproject(z,weights[k],budgets[k]);cor[k]=z.map((v,j)=>v-q[j]);y=q;}
 if(p.norm(y.map((v,j)=>v-before[j]))<1e-13&&weights.slice(0,nn).every((w,k)=>dot(y.map(Math.abs),w)<=budgets[k]+1e-12))break;}
 return y;
}
function jac(x,z,M,L){let J=[];const eps=2e-5;
 for(let j=0;j<x.length;j++){let a=x.slice(),b=x.slice();a[j]+=eps;b[j]-=eps;const za=p.refEval(a,M,L),zb=p.refEval(b,M,L);J.push(za.vector.map((v,k)=>(v-zb.vector[k])/(2*eps)));}
 return J;
}
function qp(x,E,J,all=true,lambda=.001){
 const g=J.map(a=>dot(a,E)),G=J.map((a,i)=>J.map((b,j)=>dot(a,b)+(i===j?lambda:0))),lip=Math.max(...G.map(r=>r.reduce((s,v)=>s+Math.abs(v),0)));
 let y=x.slice(),v=y.slice(),t=1,it=0;
 for(;it<12000;it++){const grad=G.map((r,i)=>g[i]+dot(r,v.map((z,j)=>z-x[j]))),yn=project(v.map((z,j)=>z-grad[j]/lip),all),tn=(1+Math.sqrt(1+4*t*t))/2;
 const change=p.norm(yn.map((z,j)=>z-y[j]));v=yn.map((z,j)=>z+(t-1)/tn*(z-y[j]));y=yn;t=tn;if(change<2e-12&&it>100)break;}
 const d=y.map((v,j)=>v-x[j]),grad=G.map((r,i)=>g[i]+dot(r,d)),pr=project(y.map((v,j)=>v-grad[j]/lip),all);
 return {y,d,iterations:it,gradient:g,grad_dot_delta:dot(g,d),projected_gradient_residual:lip*p.norm(y.map((v,j)=>v-pr[j])),unconstrained_budget_pressure:dot(g,x),weights_after:weights.map(w=>dot(w,y.map(Math.abs))),lambda};
}
function run(){let x=start.slice(),M=26,L=384,z=p.refEval(x,M,L);const log=[],diagnostics=[];
 for(let it=0;it<24;it++){
  const J=jac(x,z,M,L),q=qp(x,z.vector,J,true),qn=it===0?qp(x,z.vector,J,false):null;
  if(qn){const d=qn.d.map(v=>v*Math.min(1,.15/l1(qn.d))),xn=x.map((v,j)=>v+d[j]),zn=p.refEval(xn,M,L);diagnostics.push({kind:'L1-only constrained quadratic; not accepted if derivative bounds exceeded',qp:qn,x:xn,E:p.norm(zn.vector),boundary:zn.boundary,geometry:p.geometry(xn,'reflection')});}
  let d=q.d.map(v=>v*Math.min(1,.15/l1(q.d))),accepted=false;
  for(let k=0;k<9;k++){
   const delta=d.map(v=>v*2**-k),xn=x.map((v,j)=>v+delta[j]),zn=p.refEval(xn,M,L),pred=z.vector.map((v,k)=>v+delta.reduce((s,w,j)=>s+w*J[j][k],0)),rem=zn.vector.map((v,j)=>v-pred[j]);
   const row={iteration:it,backtrack:k,qp:q,old:p.norm(z.vector),new:p.norm(zn.vector),eta:p.norm(pred)/p.norm(z.vector),beta:p.norm(rem)/p.norm(z.vector),remainder_norm:p.norm(rem),step_l1:l1(delta),x_before:x,x_after:xn,delta,boundary:zn.boundary,geometry:p.geometry(xn,'reflection')};
   row.accepted=row.new<row.old-1e-9;log.push(row);console.log(JSON.stringify({it,k,old:row.old,new:row.new,eta:row.eta,beta:row.beta,accepted:row.accepted,step:row.step_l1,qp_residual:q.projected_gradient_residual}));
   if(row.accepted){x=xn;z=zn;accepted=true;break;}
  }
  if(!accepted||l1(d)<1e-8)break;
 }
 const A=p.matrix([t=>p.graph(t,x,3.5,p.modesReflect,.35)],M,3.5,4096,.5);
 const out={status:'DISCOVERY_ONLY',at_utc:new Date().toISOString(),M,L,start,budgets,weights,diagnostics,log,final:{x,E:p.norm(z.vector),boundary:z.boundary,offgrid_boundary:p.residual(A,z.c,4096).per,geometry:p.geometry(x,'reflection'),coefficients:z.c},no_actual_response_enclosure_yet:true};
 fs.writeFileSync(path.join(__dirname,'constrained_output_002.json'),JSON.stringify(out,null,2));
}
if(require.main===module)run();
module.exports={project,qp,jac,weights,budgets,dot,l1};
