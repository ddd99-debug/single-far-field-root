'use strict';
// Finite arithmetic-range audit of every geometry and chord used by the bounded
// residual run. It avoids assuming an accuracy theorem for host sqrt/log2:
// their actual returned seeds/exponents are tested against binary64 bounds.
const fs=require('fs'),path=require('path'),D=require('./source_certificate_attempt_003.js');
const {dd,add,sub,mul,div,val,PI,sincos,grid,T0,TW}=D,u=2**-53,N=1280,NT=24;
let count=0,sqrtSeedCount=0,logCount=0,maxSqrtRatio=0,maxLogExponentDifference=0,maxReducedAngle=0,minChord=Infinity,maxChord=0,rows=[];
const bytes=new ArrayBuffer(8),view=new DataView(bytes);
function exponent(x){view.setFloat64(0,x);return Number((view.getBigUint64(0)>>52n)&2047n)-1023;}
function sqrtCheck(a){if(!(a[0]>0))throw Error('sqrt positive range');let x=Math.sqrt(val(a)),y=x*x,ratio=Math.abs(y-a[0])/(u*a[0]);if(!(Math.abs(a[1])<=u*Math.abs(a[0])&&Math.abs(y-a[0])<=4*u*a[0]))throw Error('sqrt initializer failed '+JSON.stringify({a,x,y,ratio}));maxSqrtRatio=Math.max(maxSqrtRatio,ratio);sqrtSeedCount++;return D.sqrt(a);}
function logCheck(a){let v=val(a);if(!(v>0&&Number.isFinite(v)))throw Error('log range');let m=Math.floor(Math.log2(v)),e=exponent(v),delta=Math.abs(m-e);if(delta>1)throw Error('host log2 exponent outside paid range');maxLogExponentDifference=Math.max(maxLogExponentDifference,delta);logCount++;}
function angleCheck(a){let n=Math.round(val(a)/(2*Math.PI)),r=sub(a,mul(2*n,PI)),v=Math.abs(val(r));if(v>3.142)throw Error('trigonometric reduction range');maxReducedAngle=Math.max(maxReducedAngle,v);}
for(let j=0;j<N;j++){let th=div(mul(2*j,PI),N);angleCheck(th);angleCheck(mul(4,th));if(j){let ss=sincos(div(th,2)).s;logCheck(mul(4,mul(ss,ss)));}}
for(let h=0;h<NT;h++){let start=Date.now(),aa=div(mul(2*h+1,PI),2*NT);angleCheck(aa);let z=sincos(aa).c,t=add(T0,mul(TW,z)),pts=grid(t,N);for(let X of pts){sqrtCheck(add(mul(X.r,X.r),mul(X.rp,X.rp)));angleCheck(X.x[0]);logCheck(div(X.speed,2));}
 for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(i!==j){let dx=sub(pts[i].x[0],pts[j].x[0]),dy=sub(pts[i].x[1],pts[j].x[1]),r=sqrtCheck(add(mul(dx,dx),mul(dy,dy))),rv=val(r);if(!(rv>.025&&rv<17.3))throw Error('Bessel radius range');minChord=Math.min(minChord,rv);maxChord=Math.max(maxChord,rv);logCheck(div(r,2));count++;}
 rows.push({h,ms:Date.now()-start,chord_pairs_checked:count,sqrtSeedCount,logCount,maxSqrtRatio,maxLogExponentDifference,minChord,maxChord,maxReducedAngle});fs.writeFileSync(path.join(__dirname,'arithmetic_range_audit_output_003.json'),JSON.stringify({status:h===NT-1?'ALL_FINITE_ARITHMETIC_RANGES_CHECKED':'IN_PROGRESS',N,NT,rows},null,2));console.log(JSON.stringify(rows.at(-1)));}
