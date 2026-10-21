'use strict';
const fs=require('fs'),path=require('path');
const {jy,jyd,a,b,qcoef,add,sub,sc,mul,div,abs2,conj}=require('./source_probe_001.js');
const NN=60,th0=.15493205957644976;
const q=n=>qcoef(n,b),lam=n=>div(jyd(Math.abs(n),b),jy(Math.abs(n),b));
function evq(th){let v=[0,0],d=[0,0];for(let n=-NN;n<=NN;n++){let z=mul(q(n),[Math.cos(n*th),Math.sin(n*th)]);v=add(v,z);d=add(d,mul([0,n],z));}return {q:v,theta:d};}
function dq(l,sine,th){let v=[0,0];for(let n=-NN+l;n<=NN-l;n++){let prod=sine?sc(mul([0,1],sub(q(n+l),q(n-l))),.5):sc(add(q(n-l),q(n+l)),.5),z=sc(mul(add(lam(n),[1/b,0]),prod),-1);v=add(v,mul(z,[Math.cos(n*th),Math.sin(n*th)]));}return v;}
const base=evq(th0),rows=[];for(let l=1;l<=10;l++){if(l===2)continue;for(let sine of [false,true])rows.push({l,sine,dq:dq(l,sine,th0),weight:1+l*l});}
let T=[[0,0],[0,0]];for(const r of rows)for(let i=0;i<2;i++)for(let j=0;j<2;j++)T[i][j]+=r.dq[i]*r.dq[j]/r.weight**2;
const det=T[0][0]*T[1][1]-T[0][1]**2,y=[(-T[1][1]*base.q[0]+T[0][1]*base.q[1])/det,(T[0][1]*base.q[0]-T[0][0]*base.q[1])/det];
for(const r of rows)r.coefficient=(r.dq[0]*y[0]+r.dq[1]*y[1])/r.weight**2;
const pred=rows.reduce((z,r)=>add(z,sc(r.dq,r.coefficient)),base.q),cost={C0:0,C1:0,C2:0};for(const r of rows){cost.C0+=Math.abs(r.coefficient);cost.C1+=r.l*Math.abs(r.coefficient);cost.C2+=r.l*r.l*Math.abs(r.coefficient);}
const out={status:'DISCOVERY_ONLY_TANGENT_NOT_EVENT',a,b,theta:th0,base,point_jacobian_covariance:T,det,rows,linear_prediction:pred,sum_costs:cost,strain_bound:cost.C0/(b-a)+(cost.C0+cost.C1)/a};
fs.writeFileSync(path.join(__dirname,'event_tangent_output_002.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));
