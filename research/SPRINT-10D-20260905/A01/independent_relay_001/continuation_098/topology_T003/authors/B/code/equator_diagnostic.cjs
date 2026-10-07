// Bounded diagnostic only. Decimal fixed-point arithmetic, no interval claim.
// Every omitted angular order is an unvalidated tail in this diagnostic.
const fs=require('fs');
const D=Number(process.env.B_DIGITS||'240'), N=Number(process.env.B_MODES||'240');
const S=10n**BigInt(D), mul=(a,b)=>a*b/S, div=(a,b)=>a*S/b;
const F=x=>{let s=String(x),neg=s[0]==='-';if(neg)s=s.slice(1);let [a,b='']=s.split('.');return (neg?-1n:1n)*(BigInt(a||'0')*S+BigInt((b+'0'.repeat(D)).slice(0,D)));};
const out=a=>{if(!a)return '0';let neg=a<0n;if(neg)a=-a;let s=a.toString(),e=s.length-D-1;return (neg?'-':'')+s[0]+'.'+s.slice(1,32)+'e'+e;};
function trig(x){let c=S,ct=S,s=x,st=x;const xx=mul(x,x);for(let m=1;m<2000;m++){ct=-mul(ct,xx)/BigInt((2*m-1)*(2*m));st=-mul(st,xx)/BigInt(2*m*(2*m+1));c+=ct;s+=st;if(ct===0n&&st===0n)return [s,c];}throw Error('trig cap');}
function bessel(x){const [sx,cx]=trig(x),j=[],y=[-div(cx,x),-div(cx,mul(x,x))-div(sx,x)];let lead=S;
for(let l=0;l<=N;l++){if(l)lead=mul(lead,x)/BigInt(2*l+1);let v=lead,t=lead;const xx=mul(x,x);for(let m=1;m<2000;m++){t=-mul(t,xx)/BigInt(2*m*(2*l+2*m+1));v+=t;if(t===0n)break;if(m===1999)throw Error('series cap');}j.push(v);if(l>=2)y[l]=div(BigInt(2*l-1)*y[l-1],x)-y[l-2];}
return {j,y};}
const K=F(40),B=bessel(K);
function equator(t){const A=bessel(t);let re=0n,im=0n,pe=S,terms=[];for(let l=0;l<=N;l+=2){if(l)pe=pe*BigInt(l-1)/BigInt(l);const w=mul(A.j[l],B.y[l])-mul(B.j[l],A.y[l]);const den=mul(B.j[l],B.j[l])+mul(B.y[l],B.y[l]);const wr=div(mul(w,B.y[l]),den),wi=div(mul(w,B.j[l]),den),fac=pe*BigInt(2*l+1);const ar=mul(fac,wr),ai=mul(fac,wi);re+=ar;im+=ai;if(l%20===0||l===N)terms.push([l,out(ar),out(ai)]);}
return {t:out(t),re:out(re),im:out(im),terms};}
let ts=process.argv.slice(2);if(!ts.length)ts=['5','8','10','15','20','25','30','32','34','36','37','38','39','39.5','39.9','39.99','40'];
console.log(JSON.stringify({kind:'DIAGNOSTIC_NOT_CERTIFICATE',decimal_digits:D,N,K:40,utc:new Date().toISOString()}));
for(const t of ts)console.log(JSON.stringify(equator(F(t))));
