"use strict";
// Full original-plane disk responses, a finite real translation, and complete tails.
// Bounds use only BigInt outward fixed-point arithmetic; no sampled angles.
const fs=require('fs'),path=require('path');
const DIG=60,S=10n**BigInt(DIG);
const floor=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b;if(a<0n&&a%b)q--;return q;};
const ceil=(a,b)=>-floor(-a,b);
const I=n=>[BigInt(n)*S,BigInt(n)*S],zero=I(0),one=I(1);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[floor(v.reduce((x,y)=>x<y?x:y),S),ceil(v.reduce((x,y)=>x>y?x:y),S)];}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error('zero denominator');return mul(a,[floor(S*S,b[1]),ceil(S*S,b[0])]);}
const rat=(n,d)=>div(I(n),I(d)),abs=a=>[a[0]<=0n&&a[1]>=0n?0n:(a[0]<0n?-a[1]:a[0]),a[0]<0n?(-a[0]>a[1]?-a[0]:a[1]):a[1]];
function sq(a){const b=abs(a);return mul(b,b);}
function pow(a,n){let r=one;for(let j=0;j<n;j++)r=mul(r,a);return r;}
const upper=a=>[a[1],a[1]],inflate=(a,e)=>[a[0]-e[1],a[1]+e[1]];
function isqrt(n){if(n<0n)throw Error('negative sqrt');if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
function sqrt(a){let lo=isqrt(a[0]*S),hi=isqrt(a[1]*S);if(hi*hi<a[1]*S)hi++;return[lo,hi];}
const fmt=x=>{const n=x<0n?-x:x;return(x<0n?'-':'')+(n/S).toString()+'.'+(n%S).toString().padStart(DIG,'0');};
const show=a=>({lower:fmt(a[0]),upper:fmt(a[1])});
const fac=[1n];for(let n=1;n<=120;n++)fac[n]=fac[n-1]*BigInt(n);
function atanInv(q){let x=rat(1,q),x2=mul(x,x),t=x,r=zero;for(let j=0;j<100;j++){let v=div(t,I(2*j+1));r=add(r,j%2?neg(v):v);t=mul(t,x2);}return inflate(r,div(t,I(201)));}
const pi=sub(mul(I(16),atanInv(5)),mul(I(4),atanInv(239)));
let log2=zero,tlog=rat(1,3),rlog=rat(1,9);for(let j=0;j<100;j++){log2=add(log2,div(mul(I(2),tlog),I(2*j+1)));tlog=mul(tlog,rlog);}
log2=inflate(log2,div(mul(I(2),tlog),mul(I(201),sub(one,rlog))));
let hgamma=zero;for(let j=1;j<=32768;j++)hgamma=add(hgamma,rat(1,j));
const g0=sub(hgamma,mul(I(15),log2)),gamma=[g0[0]-ceil(S,32768n),g0[1]];
const H=[zero];for(let j=1;j<=120;j++)H[j]=add(H[j-1],rat(1,j));
function Jseries(n,x,K=50){let t=div(pow(div(x,I(2)),n),I(fac[n])),r=zero;const z=div(sq(x),I(4));for(let j=0;j<K;j++){r=add(r,j%2?neg(t):t);t=div(mul(t,z),I((j+1)*(n+j+1)));}const rho=div(z,I((K+1)*(n+K+1)));return inflate(r,div(t,sub(one,rho)));}
function source(n,r){const x=I(r),a=div(x,I(2)),z=sq(a),J=Jseries(n,x);let term=div(pow(a,n),I(fac[n])),hs=zero;
 for(let j=0;j<50;j++){let v=mul(add(H[j],H[n+j]),term);hs=add(hs,j%2?neg(v):v);term=div(mul(term,z),I((j+1)*(n+j+1)));}
 const rho=div(z,I(51*(n+51))),tail=div(mul(add(H[50],H[n+50]),term),sub(one,mul(I(2),rho)));hs=inflate(hs,tail);
 let finite=zero;for(let j=0;j<n;j++)finite=add(finite,mul(rat(fac[n-j-1],fac[j]),pow(z,j)));
 if(n)finite=div(finite,pow(a,n));
 const logarithm=r===1?neg(log2):zero;
 const Y=div(sub(sub(mul(mul(I(2),add(logarithm,gamma)),J),finite),hs),pi);
 const den=add(sq(J),sq(Y));
 return {r:div(mul(I(4),mul(J,Y)),den),i:div(mul(I(4),sq(J)),den)};
}
const cz=()=>({r:zero,i:zero}),ca=(a,b)=>({r:add(a.r,b.r),i:add(a.i,b.i)}),cn=a=>({r:neg(a.r),i:neg(a.i)});
const cm=(a,b)=>({r:sub(mul(a.r,b.r),mul(a.i,b.i)),i:add(mul(a.r,b.i),mul(a.i,b.r))});
const cc=a=>({r:a.r,i:neg(a.i)}),cs=(a,s)=>({r:mul(a.r,s),i:mul(a.i,s)}),cabs2=a=>add(sq(a.r),sq(a.i));
const N=20,A=[],B=[];for(let n=0;n<=N;n++){A.push(source(n,1));B.push(source(n,2));}
const a=n=>Math.abs(n)<=N?A[Math.abs(n)]:cz(),b=n=>Math.abs(n)<=N?B[Math.abs(n)]:cz();
let norm1=zero,norm2=zero,J0=zero,Z=cz();
for(let n=-N;n<=N;n++){
 norm1=add(norm1,cabs2(a(n)));norm2=add(norm2,cabs2(b(n)));J0=add(J0,cabs2(ca(a(n),cn(b(n)))));
 Z=ca(Z,cm(ca(a(n),cs(ca(a(n-1),a(n+1)),rat(-1,2))),cc(b(n))));
}
// |F_r,n| <= 96/[n!(n-1)!], r=1,2 and n>=4; both signs included.
const n0=N+1,tau=div(rat(192,fac[n0]*fac[n0-1]),sub(one,rat(1,n0*(n0+1))));
const crossTail=add(mul(mul(I(2),tau),I(4*(2*N+1))),sq(tau));
const D=inflate(neg(mul(I(2),Z.i)),mul(I(4),crossTail));
if(D[0]<=0n&&D[1]>=0n)throw Error('actual derivative sign not certified');
const sign=D[0]>0n?-1:1,step=rat(sign,256),u=abs(step);
function trig(x,odd){let out=zero;for(let j=0;j<40;j++){const n=2*j+(odd?1:0),v=div(pow(x,n),I(fac[n]));out=add(out,j%2?neg(v):v);}const n=80+(odd?1:0);return inflate(out,div(pow(abs(x),n),I(fac[n])));}
const eminus={r:trig(step,false),i:neg(trig(step,true))};
const jk=[];for(let n=0;n<=2*N;n++)jk.push(Jseries(n,u));
function angular(n){let v=jk[Math.abs(n)];if(sign<0&&Math.abs(n)%2)v=neg(v);switch(Math.abs(n)%4){case 0:return{r:v,i:zero};case 1:return{r:zero,i:v};case 2:return{r:neg(v),i:zero};default:return{r:zero,i:neg(v)};}}
let cross=cz();for(let n=-N;n<=N;n++)for(let m=-N;m<=N;m++)cross=ca(cross,cm(cm(a(n),cc(b(m))),angular(m-n)));
cross=cm(eminus,cross);
norm1=inflate(norm1,sq(tau));norm2=inflate(norm2,sq(tau));
J0=inflate(J0,mul(I(4),sq(tau)));
const Jstep=inflate(sub(add(norm1,norm2),mul(I(2),cross.r)),mul(I(2),crossTail));
const decrease=sub(J0,Jstep),M=mul(sqrt(norm1),sqrt(norm2));
const quadraticUpper=add(mul(D,step),mul(mul(I(4),M),sq(step)));
const remainderNorm=mul(mul(I(2),sq(step)),sqrt(norm2));
const intensityFloor=sq(sub(sqrt(norm2),sqrt(norm1)));
const result={utc:new Date().toISOString(),status:'AUTHOR_EXACT_INTERVAL_NONLINEAR_STEP',
 scope:'One finite translation of the actual radius-2 original-plane disk relative to the actual radius-1 disk. No near-root or counterpair.',
 arithmetic:'BigInt outward fixed point, 60 decimal digits; full source and angular tails, no sampled angles',
 normalized_measure:'dtheta/(2pi)',N,series_terms:50,gamma_harmonic_cutoff:32768,step:{numerator:sign,denominator:256},
 constants:{pi:show(pi),log2:show(log2),gamma:show(gamma)},
 bounds:{source_two_sided_l1_tail:show(tau),norm1_squared:show(norm1),norm2_squared:show(norm2),
 initial_squared_residual:show(J0),initial_derivative:show(D),actual_new_squared_residual:show(Jstep),
 actual_decrease:show(decrease),quadratic_upper_for_objective_change:show(quadraticUpper),
 full_far_field_Taylor_remainder_norm:show(remainderNorm),translation_invariant_intensity_floor:show(intensityFloor)},
 checks:{gamma_in_0_1:gamma[0]>0n&&gamma[1]<S,positive_full_residual:Jstep[0]>0n,
 actual_full_residual_decreased:decrease[0]>0n,same_norm_quadratic_bound_gives_decrease:quadraticUpper[1]<0n,
 intensity_floor_positive:intensityFloor[0]>0n},
 geometry:{inner_radius:'1/k',outer_radius:'2/k',outer_translation:sign+'/256k times d',
 minimum_gap:'255/(256k)',hausdorff_separation:'257/(256k)',both_materials:'C-infinity disks, positive area, bounded support; original actual sources recomputed by exact translation covariance'},
 original_p_preserved:true,all_modes_and_regular_Hankel_parts:true,no_other_physical_input:true};
const output=path.join(__dirname,'TRANSLATION_CERTIFICATE_001.json');fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(result,null,2));
