'use strict';
// Two SEPARATE original-plane forward fits. No shared-source least-squares map.
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js');
const A=3.83170597,B=7.01558667,modes=p.modesShell,M=26,L=384;
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),l1=a=>a.reduce((s,v)=>s+Math.abs(v),0);
function project1(x,b=.65){if(l1(x)<=b)return x.slice();let lo=0,hi=Math.max(...x.map(Math.abs));for(let k=0;k<60;k++){const t=(lo+hi)/2;if(x.reduce((s,v)=>s+Math.max(0,Math.abs(v)-t),0)>b)lo=t;else hi=t;}return x.map(v=>Math.sign(v)*Math.max(0,Math.abs(v)-hi));}
const project=x=>[...project1(x.slice(0,8)),...project1(x.slice(8))];
function forward(x,base,mm=M,ll=L){const mat=p.matrix([t=>p.graph(t,x,base,modes)],mm,base,ll),c=p.cls(mat.ar,mat.ai,mat.br,mat.bi);return {c,ff:p.ff(c,mm,base),boundary:p.residual(mat,c,ll).per[0]};}
function evaluate(x,mm=M,ll=L){const f=forward(x.slice(0,8),A,mm,ll),g=forward(x.slice(8),B,mm,ll),v=[];for(let j=0;j<2*mm+1;j++)v.push(Math.sqrt(2*Math.PI)*(f.ff.r[j]-g.ff.r[j]),Math.sqrt(2*Math.PI)*(f.ff.im[j]-g.ff.im[j]));return {vector:v,norm:p.norm(v),fields:[f,g],M:mm,L:ll};}
function jac(x,z){const eps=2e-5,J=[];for(let i=0;i<x.length;i++){const a=x.slice(),b=x.slice();a[i]+=eps;b[i]-=eps;const za=evaluate(a),zb=evaluate(b);J.push(za.vector.map((v,k)=>(v-zb.vector[k])/(2*eps)));}return J;}
function qp(x,E,J){const G=J.map((a,i)=>J.map((b,j)=>dot(a,b)+(i===j?.05:0))),g=J.map(a=>dot(a,E)),lip=Math.max(...G.map(r=>r.reduce((s,v)=>s+Math.abs(v),0)));let y=x.slice(),v=y.slice(),t=1,it;
 for(it=0;it<12000;it++){const grad=G.map((r,i)=>g[i]+dot(r,v.map((u,j)=>u-x[j]))),yn=project(v.map((u,i)=>u-grad[i]/lip)),tn=(1+Math.sqrt(1+4*t*t))/2,change=p.norm(yn.map((u,i)=>u-y[i]));v=yn.map((u,i)=>u+(t-1)/tn*(u-y[i]));y=yn;t=tn;if(change<1e-12&&it>100)break;}
 const d=y.map((v,j)=>v-x[j]),grad=G.map((r,i)=>g[i]+dot(r,d)),pr=project(y.map((v,j)=>v-grad[j]/lip));return {y,iterations:it,projected_gradient_residual:lip*p.norm(y.map((v,j)=>v-pr[j])),gradient:g};}
function geometry(x){const walls=[A,B].map((base,j)=>{const z=x.slice(j*8,j*8+8),a=l1(z),d=z.reduce((s,v,i)=>s+modes[i][0]*Math.abs(v),0),dd=z.reduce((s,v,i)=>s+modes[i][0]**2*Math.abs(v),0),m=base-a,R=base+a;return {base,budget:a,rmin:m,rmax:R,L:d,K:dd,reach_lower:4*m*m/(Math.PI**2*(R+2*d+dd))};});return {walls,gap_lower:walls[1].rmin-walls[0].rmax,core_radius:3.1,support_radius:B+.65,regularity:'finite real trigonometric, real analytic'};}
function run(){const prior=JSON.parse(fs.readFileSync(path.join(__dirname,'shell_output_001.json'))),old=project(prior.final.x.map(v=>Math.round(v*1e8)/1e8)),circle=new Array(16).fill(0);
 const baselines=[{name:'spectral_circle_prototype_rationalized',x:circle},{name:'frozen_common_fit_endpoint_rationalized',x:old}].map(s=>({...s,result:evaluate(s.x),geometry:geometry(s.x)}));
 baselines.forEach(s=>console.log(JSON.stringify({baseline:s.name,E:s.result.norm,boundary:s.result.fields.map(f=>f.boundary),geometry:s.geometry})));
 const selected=baselines.reduce((a,b)=>a.result.norm<b.result.norm?a:b);let x=selected.x.slice(),z=selected.result;const log=[];
 for(let it=0;it<4;it++){const J=jac(x,z),q=qp(x,z.vector,J);let delta=q.y.map((v,j)=>v-x[j]),size=l1(delta);if(size>.3)delta=delta.map(v=>v*.3/size);let accepted=false;
  for(let bt=0;bt<7;bt++){const d=delta.map(v=>v*2**-bt),xn=x.map((v,j)=>v+d[j]),zn=evaluate(xn),pred=z.vector.map((v,k)=>v+d.reduce((s,w,j)=>s+w*J[j][k],0)),rem=zn.vector.map((v,j)=>v-pred[j]);
   const r={it,bt,old:z.norm,new:zn.norm,eta:p.norm(pred)/z.norm,beta:p.norm(rem)/z.norm,remainder:p.norm(rem),step_l1:l1(d),delta:d,x_before:x,x_after:xn,geometry:geometry(xn),boundary:zn.fields.map(f=>f.boundary),qp:q,accepted:zn.norm<z.norm-1e-7};log.push(r);console.log(JSON.stringify({...r,qp:undefined,x_before:undefined,x_after:undefined,delta:undefined}));if(r.accepted){x=xn;z=zn;accepted=true;break;}}
  if(!accepted)break;
 }
 const final={x,E:z.norm,geometry:geometry(x),fields:z.fields};const dense=[A,B].map((base,j)=>{const mat=p.matrix([t=>p.graph(t,x.slice(j*8,j*8+8),base,modes)],M,base,4096,.5);return p.residual(mat,z.fields[j].c,4096).per[0];});final.offgrid_boundary=dense;
 fs.writeFileSync(path.join(__dirname,'two_field_output_003.json'),JSON.stringify({classification:'DISCOVERY_ONLY',physics:{k_normalized:1,d_normalized:[1,0],incoming_coefficient:1,separate_original_forward_problems:true},A,B,M,L,modes,baselines,selected: selected.name,log,final,at_utc:new Date().toISOString()},null,2));
}
if(require.main===module)run();module.exports={evaluate,forward,geometry,A,B,modes,project};
