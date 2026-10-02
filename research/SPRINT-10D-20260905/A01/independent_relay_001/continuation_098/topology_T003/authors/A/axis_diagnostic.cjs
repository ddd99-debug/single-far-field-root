// C098 AUTHOR A. Arbitrary precision fixed-point diagnostic, NOT interval certified.
// No external packages. Normalized Bessel/Hankel factors prevent coefficient underflow.
const fs = require('fs');
const path = require('path');
const DIGITS = Number(process.env.AXIS_DIGITS || 240);
const S = 10n ** BigInt(DIGITS);
const mul=(a,b)=>a*b/S, div=(a,b)=>a*S/b;
const abs=a=>a<0n?-a:a;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
const cmul=(a,b)=>[mul(a[0],b[0])-mul(a[1],b[1]),mul(a[0],b[1])+mul(a[1],b[0])];
const scale=(a,b)=>[mul(a[0],b),mul(a[1],b)];
const cdiv=(a,b)=>{const den=mul(b[0],b[0])+mul(b[1],b[1]);return [div(mul(a[0],b[0])+mul(a[1],b[1]),den),div(mul(a[1],b[0])-mul(a[0],b[1]),den)];};
const ipow=(a,l)=>{switch((l%4+4)%4){case 0:return a;case 1:return [-a[1],a[0]];case 2:return [-a[0],-a[1]];case 3:return [a[1],-a[0]];}};
function number(s){let [a,b='']=String(s).split('.');return BigInt(a)*S+BigInt((b+'0'.repeat(DIGITS)).slice(0,DIGITS))*(a.startsWith('-')?-1n:1n);}
function format(a,n=45){const sign=a<0n?'-':'';a=abs(a);return sign+(a/S).toString()+'.'+(a%S).toString().padStart(DIGITS,'0').slice(0,n);}
function scientific(a,n=20){if(a===0n)return '0'; const sign=a<0n?'-':'';const ss=abs(a).toString();return sign+ss[0]+'.'+ss.slice(1,n)+'e'+String(ss.length-DIGITS-1);}
function expi(x){let tc=S,ts=x,c=tc,s=ts,x2=mul(x,x);for(let m=1;m<10000;m++){tc=-mul(tc,x2)/BigInt((2*m-1)*(2*m));ts=-mul(ts,x2)/BigInt((2*m)*(2*m+1));c+=tc;s+=ts;if(abs(tc)+abs(ts)<2n)break;}return [c,s];}
function normJ(l,x){let v=S,sum=v,x2=mul(x,x);for(let m=1;m<10000;m++){v=-mul(v,x2)/BigInt(2*m*(2*l+2*m+1));sum+=v;if(v===0n)break;}return sum;}
function normH(x,N){const e=expi(x);const h=[[e[1],-e[0]],cmul([-x,-S],e)];const x2=mul(x,x);for(let l=1;l<N;l++)h.push(sub(h[l],scale(h[l-1],x2/BigInt((2*l-1)*(2*l+1)))));return h;}
const N=Number(process.env.AXIS_N || 700);
const K=40n*S;
const HK=normH(K,N+2);
const JK=Array.from({length:N+1},(_,l)=>normJ(l,K));
function axes(t){
 const h=normH(t,N+2), ep=expi(t),em=[ep[0],-ep[1]],ratio=div(K*K/S,t);
 let w=div(K,t), sums=[[0n,0n],[0n,0n]], ds=[[0n,0n],[0n,0n]], dds=[[0n,0n],[0n,0n]],maxTerm=0n;
 for(let l=0;l<=N;l++){
  const c=scale(cdiv(h[l],HK[l]),mul(w,JK[l]));
  // h_l'(t)=l/t*h_l(t)-h_(l+1)(t), normalized ratio differs by (2l+1)/t.
  const dh=sub(scale(h[l],div(BigInt(l)*S,t)),scale(h[l+1],div(BigInt(2*l+1)*S,t)));
  const d=scale(cdiv(dh,HK[l]),mul(w,JK[l]));
  const dd=sub(scale(c,div(BigInt(l*(l+1))*S,mul(t,t))-S),scale(d,div(2n*S,t)));
  maxTerm=abs(c[0])+abs(c[1])>maxTerm?abs(c[0])+abs(c[1]):maxTerm;
  for(let q=0;q<2;q++){const pow=q===0?l:-l;sums[q]=add(sums[q],ipow(c,pow));ds[q]=add(ds[q],ipow(d,pow));dds[q]=add(dds[q],ipow(dd,pow));}
  w=mul(w,ratio)/BigInt(2*l+1);
 }
 return [ep,em].map((e,q)=>{const f=sub(e,sums[q]),d=sub(ipow(e,q===0?1:-1),ds[q]),dd=sub(scale(e,-S),dds[q]);return {F:f.map(x=>scientific(x)),D:d.map(x=>scientific(x)),DD:dd.map(x=>scientific(x)),phase:scientific(mul(dd[1],d[0])-mul(dd[0],d[1])),maxTerm:scientific(maxTerm)};});
}
if(require.main===module){
const ts=process.argv.slice(2);if(!ts.length)ts.push('40','39.9','39','35','30','25','20','15','10','5','2','1');
console.log(JSON.stringify({type:'configuration',DIGITS,N,note:'diagnostic only, no rounding enclosure; truncated sum with analytical tail supplied separately'}));
for(const t of ts)console.log(JSON.stringify({t,axes:axes(number(t))}));
}
module.exports={S,DIGITS,N,number,format,scientific,axes,expi,normH,normJ,mul,div,add,sub,cmul,cdiv,scale,ipow};
