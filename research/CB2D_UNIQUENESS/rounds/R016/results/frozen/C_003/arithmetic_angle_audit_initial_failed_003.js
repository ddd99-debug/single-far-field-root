'use strict';
const fs=require('fs'),path=require('path'),D=require('./dd_source_003.js'),{sub,mul,div,val,PI,sincos}=D,N=1280;
let th=Array.from({length:N},(_,j)=>div(mul(2*j,PI),N)),buf=new ArrayBuffer(8),v=new DataView(buf),maxReduced=0,maxExponentDifference=0,minLogInput=Infinity,count=0;
function checkAngle(a){let n=Math.round(val(a)/(2*Math.PI)),r=sub(a,mul(2*n,PI));maxReduced=Math.max(maxReduced,Math.abs(val(r)));if(maxReduced>3.142)throw Error('angle out of range');}
for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(i!==j){let a=div(sub(th[i],th[j]),2);checkAngle(a);let s=sincos(a).s,x=val(mul(4,mul(s,s))),m=Math.floor(Math.log2(x));v.setFloat64(0,x);let e=Number((v.getBigUint64(0)>>52n)&2047n)-1023;maxExponentDifference=Math.max(maxExponentDifference,Math.abs(m-e));if(maxExponentDifference>1)throw Error('log2 range');minLogInput=Math.min(minLogInput,x);count++;}
for(let l=0;l<24;l++)for(let j=0;j<24;j++)checkAngle(div(mul(l*(2*j+1),PI),48));
for(let n=N;n>=1;n/=n%2===0?2:n)for(let j=0;j<n;j++)checkAngle(div(mul(2*j,PI),n));
let out={status:'ALL_DIFFERENCE_ANGLES_LOG_INPUTS_AND_TRANSFORM_ANGLES_CHECKED',pairs:count,maxReduced,maxExponentDifference,minLogInput};fs.writeFileSync(path.join(__dirname,'arithmetic_angle_audit_output_003.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));
