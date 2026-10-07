const fs=require('fs');const path=require('path');
const v=require('./interval.cjs'),a=require('./axis_certificate.cjs');
const {rat,show}=v;
const start=Number(process.argv[2]||100),stop=Number(process.argv[3]||800);
// Each cell is [j/20,(j+1)/20]; center=(2j+1)/40, halfwidth1/40.
// Bounds and rational endpoints are exact. User supplies a bounded cell range.
console.log(JSON.stringify({type:'configuration',DIGITS:v.DIGITS,N:a.N,J:a.J,start,stop,cell_denominator:20,rho:'1/2',all_modes:true}));
let failed=[];let count=[0,0];
for(let j=start;j<stop;j++){
const out=a.analyze(rat(2*j+1,40),rat(1,40),rat(1,2));
out.forEach((r,q)=>{if(r.ok)count[q]++;else failed.push({j,axis:q===0?'+':'-'});});
console.log(JSON.stringify({j,left:`${j}/20`,right:`${j+1}/20`,axes:out}));
}
console.log(JSON.stringify({type:'summary',count,failed,finished:true}));
