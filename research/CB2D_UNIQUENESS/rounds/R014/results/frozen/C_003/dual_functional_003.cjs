'use strict';
const fs=require('node:fs'),path=require('node:path');
const {matrixEntry}=require('./real_system_003.cjs');
const {rhs}=require('./two_field_003.cjs');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'real_system_probe_003.json'),'utf8'));
const reports=[];
for(const r of data.reports){
  const denom=10000000000;
  const nums=r.fullResidual.map(x=>Math.round(x/r.residualNorm*denom));
  const w=nums.map(x=>x/denom);
  const f=Array.from({length:w.length},(_,n)=>(n?Math.SQRT2:1)*rhs(n));
  const pair=w.reduce((s,x,n)=>s+x*f[n],0);
  const adj=Array.from({length:161},(_,j)=>w.reduce((s,x,n)=>s+x*matrixEntry(n,j),0));
  reports.push({M:r.M,N:r.N,denom,numerators:nums,pair,dualNorm:Math.hypot(...w),
    adjointNormThrough160:Math.hypot(...adj),adjointMax:Math.max(...adj.map(Math.abs)),
    adjointFirst20:adj.slice(0,20),adjointTailAfter100:Math.hypot(...adj.slice(101)),
    impliedControlL2LowerIfCertified:Math.abs(pair)/Math.hypot(...adj)});
}
const out={status:'UNCERTIFIED_BINARY64_DISCOVERY',reports};
fs.writeFileSync(path.join(__dirname,'dual_functional_probe_003.json'),JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify(out,null,2));
