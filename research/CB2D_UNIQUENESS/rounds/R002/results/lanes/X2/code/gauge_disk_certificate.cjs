'use strict';
// Exact rational interval certificate. No packages or floating-point arithmetic
// enter the interval calculation. Decimal endpoints are multiples of 10^-60.
const fs=require('fs');
const SCALE=10n**60n;
function floorDiv(a,b){if(b<0n){a=-a;b=-b;}let q=a/b,r=a%b;if(r<0n)q--;return q;}
function ceilDiv(a,b){return -floorDiv(-a,b);}
function rat(a,b=1n){a=BigInt(a);b=BigInt(b);return {lo:floorDiv(a*SCALE,b),hi:ceilDiv(a*SCALE,b)};}
const ZERO=rat(0),ONE=rat(1);
function add(a,b){return {lo:a.lo+b.lo,hi:a.hi+b.hi};}
function neg(a){return {lo:-a.hi,hi:-a.lo};}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){const vals=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi];let lo=vals[0],hi=vals[0];for(const v of vals){if(v<lo)lo=v;if(v>hi)hi=v;}return {lo:floorDiv(lo,SCALE),hi:ceilDiv(hi,SCALE)};}
function div(a,b){if(b.lo<=0n&&b.hi>=0n)throw Error('zero denominator');const nums=[a.lo,a.hi],dens=[b.lo,b.hi];let lo=null,hi=null;for(const n of nums)for(const d of dens){const l=floorDiv(n*SCALE,d),h=ceilDiv(n*SCALE,d);if(lo===null||l<lo)lo=l;if(hi===null||h>hi)hi=h;}return {lo,hi};}
function scale(a,n){return mul(a,rat(n));}
function widen(a,e){if(e<0n)throw Error('negative error');return {lo:a.lo-e,hi:a.hi+e};}
function assert(c,s){if(!c)throw Error(s);}
function dec(n){const sign=n<0n?'-':'';if(n<0n)n=-n;const d=n.toString().padStart(61,'0');return sign+d.slice(0,-60)+'.'+d.slice(-60);}
function show(a){return [dec(a.lo),dec(a.hi)];}
const fact=[1n];for(let n=1;n<=180;n++)fact.push(fact[n-1]*BigInt(n));
function arctanReciprocal(d,M){d=BigInt(d);let s=ZERO;for(let j=0;j<M;j++){const t=rat(1n,BigInt(2*j+1)*d**BigInt(2*j+1));s=j%2?sub(s,t):add(s,t);}return widen(s,rat(1n,BigInt(2*M+1)*d**BigInt(2*M+1)).hi);}
const pi=sub(scale(arctanReciprocal(5,60),16),scale(arctanReciprocal(239,20),4));
let log2=ZERO;const LOG_M=64;
for(let j=0;j<LOG_M;j++)log2=add(log2,rat(2n,BigInt(2*j+1)*3n**BigInt(2*j+1)));
const logTail=rat(9n,4n*BigInt(2*LOG_M+1)*3n**BigInt(2*LOG_M+1));
log2={lo:log2.lo,hi:log2.hi+logTail.hi};
let harmonic=ZERO;const EULER_N=4096;
for(let j=1;j<=EULER_N;j++)harmonic=add(harmonic,rat(1,j));
const gammaUpper=sub(harmonic,scale(log2,12));
const gamma={lo:gammaUpper.lo-rat(1,EULER_N).hi,hi:gammaUpper.hi};
// H_N-log N-1/N < gamma < H_N-log N, proved by integral comparison.
function J(n){const M=32;let s=ZERO;for(let m=0;m<=M;m++){const t=rat(1n,fact[m]*fact[m+n]);s=m%2?sub(s,t):add(s,t);}return widen(s,rat(1n,fact[M+1]*fact[M+1+n]).hi);}
let h=ZERO,s0=ZERO,s1=ZERO;const YM=32;
for(let m=1;m<=YM;m++){h=add(h,rat(1,m));const t=div(h,rat(fact[m]*fact[m]));s0=m%2?add(s0,t):sub(s0,t);s1=m%2?add(s1,scale(t,m)):sub(s1,scale(t,m));}
h=add(h,rat(1,YM+1));
const next=div(h,rat(fact[YM+1]*fact[YM+1]));
// Subsequent absolute term ratios are <1/2 for both series.
s0=widen(s0,2n*next.hi);s1=widen(s1,2n*BigInt(YM+1)*next.hi);
const twoPi=div(rat(2),pi);
const N=12,js=[];for(let n=0;n<=N;n++)js.push(J(n));
const ys=[mul(twoPi,add(mul(gamma,js[0]),s0)),
          mul(twoPi,sub(sub(mul(gamma,js[1]),div(js[0],rat(2))),s1))];
for(let n=1;n<N;n++)ys.push(sub(scale(ys[n],n),ys[n-1])); // x=2
let sr=ZERO,si=ZERO;
for(let n=0;n<=N;n++){
 const den=add(mul(js[n],js[n]),mul(ys[n],ys[n]));
 const r=div(js[n],den),im=neg(div(ys[n],den));
 let ar,ai;
 switch(n%4){case 0:ar=r;ai=im;break;case 1:ar=neg(im);ai=r;break;case 2:ar=neg(r);ai=neg(im);break;case 3:ar=im;ai=neg(r);}
 sr=add(sr,scale(ar,n?2:1));si=add(si,scale(ai,n?2:1));
}
function trig(kind){const M=40;let s=ZERO;for(let j=0;j<=M;j++){const n=2*j+(kind==='sin'?1:0);const t=rat(2n**BigInt(n),fact[n]);s=j%2?sub(s,t):add(s,t);}const n=2*(M+1)+(kind==='sin'?1:0);return widen(s,rat(2n**BigInt(n),fact[n]).hi);}
const sin2=trig('sin'),cos2=trig('cos');
const finite=div(sub(mul(cos2,si),mul(sin2,sr)),pi);
const a1=neg(ys[1]),a2=neg(ys[2]),aN=neg(ys[N]);
assert(a1.lo>0n&&a2.lo>=a1.hi,'Y recurrence positivity base not certified');
assert(aN.lo>0n,'Y_N lower bound not positive');
// a_(n+1)=n*a_n-a_(n-1)>=(n-1)*a_n for n>=2.
// sum_(n>N) 1/a_n <= N/((N-1)^2 a_N).
const tail=div(rat(2*N),mul(pi,mul(rat((N-1)*(N-1)),{lo:aN.lo,hi:aN.lo})));
const certified=widen(finite,tail.hi);
assert(certified.hi<0n,'required strict negative sign not certified');
const report={
 claim:'For k>0, R=2/k, d arbitrary, Re[q(R d)/(k exp(2i))]<0.',
 physical_model:'Actual sound-soft disk, original coefficient-one incident plane wave.',
 precision_scale:'10^-60; all interval operations use directed BigInt rational rounding',
 mode_cutoff:N,all_signed_modes:'m=0 and paired +/-m; infinite remainder bounded analytically',
 pi:show(pi),gamma:show(gamma),J0:show(js[0]),J1:show(js[1]),Y0:show(ys[0]),Y1:show(ys[1]),
 recurrence_a1:show(a1),recurrence_a2:show(a2),recurrence_aN:show(aN),
 finite_sum:show(finite),tail_bound:dec(tail.hi),certified_interval:show(certified),
 conclusion:'Strict negative boundary derivative certified; Re(exp(-ik d.x)U) is negative just outside x=R d.',
 target_counterexample:false
};
process.stdout.write(JSON.stringify(report,null,2)+'\n');
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(report,null,2)+'\n');

