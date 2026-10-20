// Exact rational coefficient check for MAIN003. No scattering search,
// floating-point special functions, or angular truncation is used.
"use strict";
const fs = require("fs");
const path = require("path");
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return {n:a/g,d:b/g};}
const add=(a,b)=>Q(a.n*b.d+b.n*a.d,a.d*b.d);
const neg=a=>Q(-a.n,a.d);
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>Q(a.n*b.n,a.d*b.d);
const div=(a,b)=>Q(a.n*b.d,a.d*b.n);
const cmp=(a,b)=>a.n*b.d<b.n*a.d?-1:a.n*b.d>b.n*a.d?1:0;
const min=(a,b)=>cmp(a,b)<0?a:b, max=(a,b)=>cmp(a,b)>0?a:b;
const I=(lo,hi=lo)=>({lo,hi});
const ia=(a,b)=>I(add(a.lo,b.lo),add(a.hi,b.hi));
const im=(a,b)=>{const t=[mul(a.lo,b.lo),mul(a.lo,b.hi),mul(a.hi,b.lo),mul(a.hi,b.hi)];return I(t.reduce(min),t.reduce(max));};
const inv=a=>{if(cmp(a.lo,Q(0))<=0 && cmp(a.hi,Q(0))>=0)throw Error("zero denominator");return I(div(Q(1),a.hi),div(Q(1),a.lo));};
const id=(a,b)=>im(a,inv(b));
function power(a,n){let b=Q(1);while(n--){b=mul(b,a);}return b;}
function atanBounds(x,M){let s=Q(0);for(let j=0;j<=M;j++){let t=div(power(x,2*j+1),Q(2*j+1));s=add(s,j%2?neg(t):t);}let e=div(power(x,2*M+3),Q(2*M+3));let sn=add(s,(M+1)%2?neg(e):e);return I(min(s,sn),max(s,sn));}
function logRatioBounds(x,M){ // log((1+x)/(1-x)), 0<x<1
 let s=Q(0);for(let j=0;j<=M;j++)s=add(s,div(mul(Q(2),power(x,2*j+1)),Q(2*j+1)));
 let tail=div(mul(Q(2),power(x,2*M+3)),mul(Q(2*M+3),sub(Q(1),mul(x,x))));
 return I(s,add(s,tail));
}
const pi=ia(im(I(Q(16)),atanBounds(Q(1,5),12)),im(I(Q(-4)),atanBounds(Q(1,239),4)));
const log2=logRatioBounds(Q(1,3),22),log3=logRatioBounds(Q(1,2),28);
let H128=Q(0);for(let j=1;j<=128;j++)H128=add(H128,Q(1,j));
const log128=im(I(Q(7)),log2);
const log129=ia(log128,logRatioBounds(Q(1,257),5));
const gamma=I(sub(H128,log129.hi),sub(H128,log128.lo));
function bessel0(x){
 const t=Q(x*x,4),M=28;
 let term=Q(1),jSum=Q(1),harm=Q(0),sSum=Q(0);
 for(let j=1;j<=M;j++){
   term=div(mul(term,t),Q(j*j));harm=add(harm,Q(1,j));
   jSum=add(jSum,j%2?neg(term):term);
   let a=mul(harm,term);sSum=add(sSum,j%2?a:neg(a));
 }
 const next=div(mul(term,t),Q((M+1)*(M+1)));
 const hn=add(harm,Q(1,M+1)),sNext=mul(hn,next);
 // M=28 even: J next negative, harmonic series next positive.
 const J=I(sub(jSum,next),jSum), S=I(sSum,add(sSum,sNext));
 const logx=x===2?I(Q(0)):log3;
 const Y=im(id(I(Q(2)),pi),ia(im(ia(logx,gamma),J),S));
 return {J,Y,tail_next_J:next,tail_next_harmonic:sNext,M,
   decreasing_tail_ratio_bound:div(mul(Q(2),t),Q((M+1)*(M+1)))};
}
const b2=bessel0(2),b6=bessel0(6);
function subset(a,l,h){return cmp(a.lo,l)>0 && cmp(a.hi,h)<0;}
const assertions={
 pi:subset(pi,Q(314,100),Q(315,100)),
 gamma:subset(gamma,Q(57,100),Q(59,100)),
 J2:subset(b2.J,Q(22,100),Q(23,100)),
 Y2:subset(b2.Y,Q(50,100),Q(52,100)),
 J6:subset(b6.J,Q(14,100),Q(16,100)),
 Y6:subset(b6.Y,Q(-30,100),Q(-28,100)),
 tails_decrease:cmp(b2.decreasing_tail_ratio_bound,Q(1))<0 && cmp(b6.decreasing_tail_ratio_bound,Q(1))<0
};
// Real and imaginary numerators of H0(2)/H0(6).
const re=ia(im(b2.J,b6.J),im(b2.Y,b6.Y));
const imaginary=ia(im(b2.Y,b6.J),im(I(Q(-1)),im(b2.J,b6.Y)));
assertions.ratio_real_negative=cmp(re.hi,Q(0))<0;
assertions.ratio_imag_positive=cmp(imaginary.lo,Q(0))>0;
if(Object.values(assertions).some(x=>!x))throw Error("rational bound failed");
const output={kind:"AUTHOR_EXACT_RATIONAL_CHECK",physical_parameters:"dimensionless a=2,b=6, original fixed k,d restored by scaling/rotation",method:"Machin alternating arctangent, positive logarithm series, harmonic bounds for Euler constant, complete J0/Y0 series with analytic alternating-tail enclosures",pi,gamma,b2,b6,ratio_numerators:{re,imaginary},assertions,limits:"No full-system inverse, nonlinear root, physical counterpair, independent review or service certification."};
const target=path.join(__dirname,"EXACT_SOURCE_CURVATURE_REPLAY_004.json");
fs.writeFileSync(target,JSON.stringify(output,(_k,v)=>typeof v==="bigint"?v.toString():v,2)+"\n",{flag:"wx"});
console.log(JSON.stringify({all_assertions_pass:true,assertions,output:path.basename(target)}));
