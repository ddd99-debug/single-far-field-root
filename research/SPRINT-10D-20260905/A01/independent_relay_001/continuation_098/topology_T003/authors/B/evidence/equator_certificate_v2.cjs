// Exact outward fixed-point interval certificate for a finite upper bound
// on the COMPLETE K=40 equatorial real field. No external packages.
// All arithmetic used for acceptance is BigInt; Number only counts loops.
'use strict';
const fs=require('fs');
const DIGITS=100,S=10n**BigInt(DIGITS),N=40,M=180;
const down=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b;if(a<0n&&a%b)q--;return q;};
const up=(a,b)=>-down(-a,b), min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
const I=n=>[BigInt(n)*S,BigInt(n)*S], Z=I(0),ONE=I(1);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(min(p),S),up(max(p),S)];};
const div=(a,b)=>{if(b[0]<=0n&&b[1]>=0n)throw Error('division through zero');const p=[ [a[0]*S,b[0]],[a[0]*S,b[1]],[a[1]*S,b[0]],[a[1]*S,b[1]] ];return [min(p.map(([x,y])=>down(x,y))),max(p.map(([x,y])=>up(x,y)))];};
const imul=(a,n)=>mul(a,I(n)),idiv=(a,n)=>div(a,I(n)),rat=(n,d)=>div(I(n),I(d));
const abs=a=>[0n,max([a[0]<0n?-a[0]:a[0],a[1]<0n?-a[1]:a[1]])];
const mag=a=>abs(a)[1],point=x=>[x,x];
const pow=(a,n)=>{let b=ONE;while(n){if(n%2)b=mul(b,a);a=mul(a,a);n=Math.floor(n/2);}return b;};
const format=a=>{let v=a.toString(),s='';if(v[0]==='-'){s='-';v=v.slice(1);}v=v.padStart(DIGITS+1,'0');return s+v.slice(0,-DIGITS)+'.'+v.slice(-DIGITS);};
const dump=a=>a.map(format);
function trig(x){ // Taylor terms through m=M; rigorous geometric tail.
 let st=x,ct=ONE,s=x,c=ONE,xx=mul(x,x);
 for(let m=1;m<=M;m++){ct=neg(idiv(mul(ct,xx),(2*m-1)*(2*m)));st=neg(idiv(mul(st,xx),2*m*(2*m+1)));c=add(c,ct);s=add(s,st);}
 const nc=idiv(mul(abs(ct),xx),(2*M+1)*(2*M+2));
 const ns=idiv(mul(abs(st),xx),(2*M+2)*(2*M+3));
 // For |x|<=40 all subsequent absolute term ratios <=1600/(361*362)<1/2.
 if(mag(x)>40n*S)throw Error('trig range');
 const ec=2n*mag(nc),es=2n*mag(ns);
 return {s:add(s,[-es,es]),c:add(c,[-ec,ec])};
}
function bessel(x,n=N+1){const {s,c}=trig(x),xx=mul(x,x);
 const j=[div(s,x),sub(div(s,xx),div(c,x))],y=[neg(div(c,x)),neg(add(div(c,xx),div(s,x)))];
 for(let l=2;l<=n;l++){j[l]=sub(div(imul(j[l-1],2*l-1),x),j[l-2]);y[l]=sub(div(imul(y[l-1],2*l-1),x),y[l-2]);}
 return {j,y};
}
const K=I(40),B=bessel(K),C=[],a=[],den=[];
let cc=ONE;
for(let l=0;l<=N;l+=2){if(l)cc=idiv(imul(cc,l-1),l);C[l]=cc;den[l]=add(mul(B.j[l],B.j[l]),mul(B.y[l],B.y[l]));a[l]=div(mul(imul(cc,2*l+1),B.y[l]),den[l]);}
const sumAbsA=a.filter(Boolean).reduce((v,q)=>add(v,abs(q)),Z);
function finite(c){const T=bessel(c);let V=Z,items=[];
 for(let l=0;l<=N;l+=2){const w=sub(mul(T.j[l],B.y[l]),mul(B.j[l],T.y[l]));
 const jp=l?sub(T.j[l-1],div(imul(T.j[l],l+1),c)):neg(T.j[1]);
 const yp=l?sub(T.y[l-1],div(imul(T.y[l],l+1),c)):neg(T.y[1]);
 const wp=sub(mul(jp,B.y[l]),mul(B.j[l],yp));
 const g=mul(c,w),gp=add(w,mul(c,wp));V=add(V,mul(a[l],g));items.push({l,g,gp});}
 return {V,items};
}
function cell(lo,hi){
 if((lo+hi)%2n!==0n||(hi-lo)%2n!==0n)throw Error('midpoint/radius must be represented exactly');
 const c=point((lo+hi)/2n),h=point((hi-lo)/2n),v=add(ONE,div(I(N+1),point(lo))),vh=mul(v,h);
 if(vh[1]>=S)return null;
 const f=finite(c);let bound=Z;
 for(const q of f.items)bound=add(bound,mul(abs(a[q.l]),add(abs(q.gp),mul(v,abs(q.g)))));
 const error=div(mul(h,bound),sub(ONE,vh)),upper=f.V[1]+error[1];
 return {ok:upper<0n,upper,center_upper:f.V[1],error:error[1],c:c[0]};
}
const logPath=process.argv[2]||'results/c018_topology/T003/authors/B/raw/equator_certificate_v2.jsonl';
const fd=fs.openSync(logPath,'wx');const log=o=>fs.writeSync(fd,JSON.stringify(o)+'\n');
function assert(b,message,data={}){log({check:message,pass:!!b,...data});if(!b)throw Error(message);}
log({type:'exact_interval_certificate',utc:new Date().toISOString(),digits:DIGITS,angular_upper_bound_N:N,trig_terms:M,scale:S.toString(),all_acceptance_arithmetic:'BigInt directed rational fixed-point intervals'});
log({type:'source_coefficients',K:dump(K),coefficients:a.map((value,l)=>value?{l,interval:dump(value)}:null).filter(Boolean)});
assert(B.y[40][1]<0n,'y40 negative',{interval:dump(B.y[40])});
assert(sub(B.y[41],B.y[40])[1]<0n,'y41 less than y40',{interval:dump(sub(B.y[41],B.y[40]))});
assert(B.j[40][0]>0n,'j40 positive',{interval:dump(B.j[40])});
// Small endpoint t in (0,1/10]. Bound t^41 times the finite upper sum.
const eps=rat(1,10);let df=1n,dfac=[];for(let l=0;l<=41;l++){if(l)df*=BigInt(2*l-1);dfac[l]=df;}
let small=Z;
for(let l=0;l<=38;l+=2){let regular=idiv(imul(pow(eps,l+41),2*(2*l+1)),dfac[l+1]);let singular=imul(pow(eps,40-l),2n*BigInt(2*l+1)*dfac[l]);small=add(small,add(regular,singular));}
small=add(small,div(mul(mul(imul(abs(a[40]),2),abs(B.y[40])),pow(eps,81)),I(dfac[41])));
const negative=mul(mul(mul(rat(3,4),neg(a[40])),B.j[40]),I(dfac[40]));
assert(sub(small,negative)[1]<0n,'small endpoint upper bound negative',{epsilon:dump(eps),scaled_upper:dump(sub(small,negative))});
// Outer endpoint, derivative V'>0 on [40-delta,40].
const delta=rat(1,100),lower=sub(K,delta),v=add(ONE,div(I(N+1),lower));
const d0=neg(div(a.filter(Boolean).reduce(add,Z),K));
assert(mul(v,delta)[1]<S,'outer majorant denominator positive');
const derr=div(mul(mul(sumAbsA,pow(delta,2)),pow(v,2)),mul(K,sub(ONE,mul(v,delta))));
assert(sub(d0,derr)[0]>0n,'outer endpoint derivative positive',{delta:dump(delta),derivative_lower:dump(sub(d0,derr)),d0:dump(d0),error:dump(derr)});
// Exhaustive finite subdivision, no sampling inference. All cells are enclosures.
let accepted=0,visited=0,maxDepth=0;const stack=[[eps[0],lower[1],0]];
while(stack.length){const [lo,hi,depth]=stack.pop();if(++visited>200000)throw Error('finite cell budget exceeded');maxDepth=Math.max(maxDepth,depth);const q=cell(lo,hi);
 if(q&&q.ok){accepted++;log({cell:accepted,lo:format(lo),hi:format(hi),upper:format(q.upper),center_upper:format(q.center_upper),variation_bound:format(q.error),depth});}
 else {if(depth>=32||hi-lo<4n)throw Error('unresolved cell '+format(lo)+' '+format(hi));if((lo+hi)%2n)throw Error('inexact subdivision midpoint');const mid=(lo+hi)/2n;stack.push([mid,hi,depth+1],[lo,mid,depth+1]);}
 if(visited%2000===0)console.log(JSON.stringify({progress:true,visited,accepted,pending:stack.length,maxDepth}));
}
log({finished:true,utc:new Date().toISOString(),accepted,visited,maxDepth,coverage:['0<t<=1/10 analytic inequality','1/10<=t<=3999/100 exact interval cells','3999/100<=t<40 derivative inequality'],conclusion:'Re U_40(t,0)<0 for every 0<t<40, conditional on proof of signed infinite tail and stated enclosure lemmas'});fs.closeSync(fd);console.log(JSON.stringify({finished:true,accepted,visited,maxDepth,logPath}));
