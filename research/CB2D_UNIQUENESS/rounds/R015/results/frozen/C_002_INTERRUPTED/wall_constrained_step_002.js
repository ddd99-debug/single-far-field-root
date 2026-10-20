'use strict';
// A different constraint representation: solve the quadratic on pointwise full-wall
// support/derivative constraints; every accepted nonlinear endpoint has a continuous guard.
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js'),q=require('./constrained_continuation_002.js'),geo=require('./geometric_continuation_002.js');
const dot=q.dot,solve=geo.solve,n=9;
function constraints(N=256){let rows=[];
 for(let j=0;j<N;j++){
  const t=2*Math.PI*j/N;
  for(let k=0;k<3;k++){
   const a=p.modesReflect.map(([m,s])=>m**k*(s?Math.sin(m*t+k*Math.PI/2):Math.cos(m*t+k*Math.PI/2)));
   const fixed=.35*3**k*Math.sin(3*t+k*Math.PI/2),cap=k===0?1.049:k===1?geo.caps.L-.003:geo.caps.K-.006;
   rows.push({a,b:cap-fixed});rows.push({a:a.map(v=>-v),b:cap+fixed});
  }
 }return rows;
}
const rows=constraints();
function qp(x,E,J){
 const G=J.map((a,i)=>J.map((b,j)=>dot(a,b)+(i===j?.01:0))),g=J.map(a=>dot(a,E));
 const unc=solve(G,g.map(v=>-v)),y0=x.map((v,j)=>v+unc[j]);
 const cs=rows.map(r=>{const v=solve(G,r.a);return {...r,v,den:dot(r.a,v),lambda:0};});let y=y0.slice(),it=0,maxchange=0;
 for(;it<5000;it++){
  maxchange=0;for(const c of cs){const nl=Math.max(0,c.lambda+(dot(c.a,y)-c.b)/c.den),d=nl-c.lambda;c.lambda=nl;if(d!==0){y=y.map((v,j)=>v-d*c.v[j]);maxchange=Math.max(maxchange,Math.abs(d));}}
  if(maxchange<1e-10)break;
 }
 return {y,iterations:it,max_dual_change:maxchange,max_violation:Math.max(...cs.map(c=>dot(c.a,y)-c.b)),active_constraints:cs.map((c,i)=>({i,lambda:c.lambda,slack:c.b-dot(c.a,y)})).filter(c=>c.lambda>1e-8)};
}
function run(){let x=JSON.parse(fs.readFileSync(path.join(__dirname,'constrained_output_002.json'))).final.x,M=26,L=384,z=p.refEval(x,M,L),log=[];
 for(let it=0;it<12;it++){
  const J=q.jac(x,z,M,L),res=qp(x,z.vector,J);let d=res.y.map((v,j)=>v-x[j]),sz=q.l1(d);if(sz>.15)d=d.map(v=>v*.15/sz);let accept=false;
  for(let bt=0;bt<9;bt++){
   const delta=d.map(v=>v*2**-bt),xn=x.map((v,j)=>v+delta[j]),gg=geo.geometry(xn,8192),pred=z.vector.map((v,k)=>v+delta.reduce((s,w,j)=>s+w*J[j][k],0));
   const r={it,bt,x_before:x,x_after:xn,delta,qp:res,geometry:gg,old:p.norm(z.vector),eta:p.norm(pred)/p.norm(z.vector),accepted:false};
   if(gg.feasible){const zn=p.refEval(xn,M,L),rem=zn.vector.map((v,j)=>v-pred[j]);r.new=p.norm(zn.vector);r.beta=p.norm(rem)/p.norm(z.vector);r.remainder_norm=p.norm(rem);r.boundary=zn.boundary;r.accepted=r.new<r.old-1e-7;if(r.accepted){x=xn;z=zn;accept=true;}}
   log.push(r);if(r.accepted){console.log(JSON.stringify({it,bt,old:r.old,new:r.new,eta:r.eta,beta:r.beta,geo:gg,qp_iterations:res.iterations}));break;}
  }
  if(!accept){console.log(JSON.stringify({stalled:it,E:p.norm(z.vector),last:log.at(-1)}));break;}
 }
 fs.writeFileSync(path.join(__dirname,'wall_constrained_output_002.json'),JSON.stringify({status:'DISCOVERY_ONLY',M,L,log,final:{x,E:p.norm(z.vector),geometry:geo.geometry(x,8192),boundary:z.boundary,coefficients:z.c},at_utc:new Date().toISOString()},null,2));
}
if(require.main===module)run();
