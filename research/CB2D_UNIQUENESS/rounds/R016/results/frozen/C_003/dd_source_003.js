'use strict';
// Double-double seed arithmetic. This module alone is NOT a validated interval certificate.
const split=134217729;
function sum(a,b){let s=a+b,v=s-a;return [s,(a-(s-v))+(b-v)];}
function prod(a,b){let p=a*b,ca=split*a,cb=split*b,ah=ca-(ca-a),al=a-ah,bh=cb-(cb-b),bl=b-bh;return [p,((ah*bh-p)+ah*bl+al*bh)+al*bl];}
const dd=x=>Array.isArray(x)?x:[x,0];
function add(a,b){a=dd(a);b=dd(b);let s=sum(a[0],b[0]),e=s[1]+a[1]+b[1];return sum(s[0],e);}
const neg=a=>[-a[0],-a[1]],sub=(a,b)=>add(a,neg(dd(b)));
function mul(a,b){a=dd(a);b=dd(b);let p=prod(a[0],b[0]),e=p[1]+a[0]*b[1]+a[1]*b[0]+a[1]*b[1];return sum(p[0],e);}
function div(a,b){a=dd(a);b=dd(b);let q=a[0]/b[0],r=sub(a,mul(b,q));return add(q,(r[0]+r[1])/b[0]);}
const val=a=>a[0]+a[1];
function sqrt(a){a=dd(a);if(a[0]===0)return [0,0];let x=dd(Math.sqrt(val(a)));return add(x,div(sub(a,mul(x,x)),mul(2,x)));}
const PI=[3.141592653589793,1.2246467991473532072e-16],GAM=[.5772156649015329,-4.9429151524306451e-18],LN2=[.6931471805599453,2.3190468138462996e-17];
function sincos(a){a=dd(a);let n=Math.round(val(a)/(2*Math.PI)),x=sub(a,mul(2*n,PI)),xx=mul(x,x),c=dd(1),s=x,tc=c,ts=s;for(let j=1;j<=32;j++){tc=neg(div(mul(tc,xx),(2*j-1)*2*j));ts=neg(div(mul(ts,xx),(2*j)*(2*j+1)));c=add(c,tc);s=add(s,ts);}return {c,s};}
function log(a){a=dd(a);let m=Math.floor(Math.log2(val(a))),r=mul(a,2**(-m)),z=div(sub(r,1),add(r,1)),z2=mul(z,z),p=z,s=z;for(let j=1;j<64;j++){p=mul(p,z2);s=add(s,div(p,2*j+1));}return add(mul(2,s),mul(m,LN2));}
function JYS(r){r=dd(r);let z=div(mul(r,r),4),term=dd(1),J0=dd(1),S=dd(0),H=dd(0),J1=div(r,2),term1=J1,SS1=mul(J1,sub(1,mul(2,GAM))),H1=dd(1);for(let j=1;j<=80;j++){term=neg(div(mul(term,z),j*j));H=add(H,div(1,j));J0=add(J0,term);S=add(S,mul(H,term));term1=neg(div(mul(term1,z),j*(j+1)));H1=add(H1,div(1,j+1));J1=add(J1,term1);SS1=add(SS1,mul(sub(add(H,H1),mul(2,GAM)),term1));}let lg=log(div(r,2)),Y0=mul(div(2,PI),sub(mul(add(lg,GAM),J0),S)),Y1=div(sub(sub(mul(mul(2,lg),J1),div(2,r)),SS1),PI);return {J0,J1,Y0,Y1};}
// Exact decimal b is refined and audited separately; these seed words are not that audit.
const B=[7.015586669815619,0];
for(let it=0;it<3;it++){let h=JYS(B),v=sub(B,div(h.J1,sub(h.J0,div(h.J1,B))));B[0]=v[0];B[1]=v[1];}
function geometry(th,t){let s1=sincos(th),s4=sincos(mul(4,th)),r=sub(B,mul(t,s4.c)),rp=mul(mul(4,t),s4.s),rpp=mul(mul(16,t),s4.c),speed=sqrt(add(mul(r,r),mul(rp,rp))),x=[mul(r,s1.c),mul(r,s1.s)],nu=[div(add(mul(r,s1.c),mul(rp,s1.s)),speed),div(sub(mul(r,s1.s),mul(rp,s1.c)),speed)],curv=div(sub(add(mul(r,r),mul(2,mul(rp,rp))),mul(r,rpp)),mul(mul(speed,speed),speed));return {th,r,rp,rpp,speed,x,nu,curv};}
module.exports={dd,add,sub,mul,div,neg,val,sqrt,log,sincos,PI,GAM,LN2,B,JYS,geometry};
