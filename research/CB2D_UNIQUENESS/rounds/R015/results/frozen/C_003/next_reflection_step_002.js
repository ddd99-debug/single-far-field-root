'use strict';
// Executed continuation of the frozen C_001 endpoint; discovery only.
// Run from the C workspace: node results/R015_C/next_reflection_step_002.js
const fs=require('fs'),path=require('path'),p=require('./nonlinear_probe_001.js');
const dir=__dirname,inp=JSON.parse(fs.readFileSync(path.join(dir,'endpoint_exact_decimal_input_001.json')));
const x=inp.states.find(z=>z.name==='endpoint').x_decimal.map(Number),eps=2e-5,M=26,L=384;
const cur=p.refEval(x,M,L),J=[];
for(let j=0;j<x.length;j++){
 const xp=x.slice(),xm=x.slice();xp[j]+=eps;xm[j]-=eps;
 const ep=p.refEval(xp,M,L).vector,em=p.refEval(xm,M,L).vector;J.push(ep.map((v,l)=>(v-em[l])/(2*eps)));
}
function solve(a,b){a=a.map(r=>r.slice());b=b.slice();const n=b.length;
 for(let k=0;k<n;k++){let z=k;for(let i=k+1;i<n;i++)if(Math.abs(a[i][k])>Math.abs(a[z][k]))z=i;[a[k],a[z]]=[a[z],a[k]];[b[k],b[z]]=[b[z],b[k]];
 for(let i=k+1;i<n;i++){const q=a[i][k]/a[k][k];for(let j=k+1;j<n;j++)a[i][j]-=q*a[k][j];b[i]-=q*b[k];}}
 for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)b[i]-=a[i][j]*b[j];b[i]/=a[i][i];}return b;
}
function project(z){if(z.reduce((s,v)=>s+Math.abs(v),0)<=.7)return z;const a=z.map(Math.abs).sort((a,b)=>b-a);let sum=0,t;
 for(let j=0;j<a.length;j++){sum+=a[j];const u=(sum-.7)/(j+1);if(j===a.length-1||u>=a[j+1]){t=u;break;}}
 return z.map(v=>Math.sign(v)*Math.max(0,Math.abs(v)-t));
}
const n=x.length,G=Array.from({length:n},()=>new Array(n).fill(0)),rhs=new Array(n).fill(0);
for(let i=0;i<n;i++){for(let l=0;l<cur.vector.length;l++)rhs[i]-=J[i][l]*cur.vector[l];for(let j=0;j<n;j++){for(let l=0;l<cur.vector.length;l++)G[i][j]+=J[i][l]*J[j][l];}G[i][i]+=.1;}
let d=solve(G,rhs),size=d.reduce((s,v)=>s+Math.abs(v),0);if(size>.15)d=d.map(v=>v*.15/size);
const trials=[];let accepted=false;
for(let k=0;k<10;k++){
 const xn=project(x.map((v,j)=>v+d[j]*2**(-k))),delta=xn.map((v,j)=>v-x[j]);const z=p.refEval(xn,M,L);
 const pred=cur.vector.map((v,l)=>v+delta.reduce((s,w,j)=>s+w*J[j][l],0)),rem=z.vector.map((v,l)=>v-pred[l]);
 const trial={backtrack:k,x_before:x,x_after:xn,delta,old_norm:p.norm(cur.vector),new_norm:p.norm(z.vector),eta:p.norm(pred)/p.norm(cur.vector),beta:p.norm(rem)/p.norm(cur.vector),boundary:z.boundary,geometry:p.geometry(xn,'reflection')};
 trials.push(trial);console.log(JSON.stringify(trial));if(trial.new_norm<trial.old_norm){accepted=true;break;}
}
fs.writeFileSync(path.join(dir,'next_step_output_002.json'),JSON.stringify({status:'DISCOVERY_ONLY',M,L,accepted,trials,limitations:'No actual derivative, continuum response-error, or root certificate. New endpoint must be rationalized and enclosed separately.',at_utc:new Date().toISOString()},null,2));

