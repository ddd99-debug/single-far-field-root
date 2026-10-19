'use strict';
const fs=require('fs');
// Exact BigInt polynomial ring Z[x,w], no numerical zero tests.
const p=(...terms)=>new Map(terms),zero=()=>new Map(),c=n=>p(['0,0',BigInt(n)]),x=p(['1,0',1n]),w=p(['0,1',1n]);
function add(...ps){const q=zero();for(const a of ps)for(const[k,v]of a){const n=(q.get(k)||0n)+v;if(n)q.set(k,n);else q.delete(k);}return q;}
const sc=(p,n)=>new Map([...p].map(([k,v])=>[k,v*BigInt(n)]).filter(([,v])=>v));
function mul(a,b){let q=zero();for(const[k,v]of a)for(const[l,u]of b){const e=k.split(',').map(Number),f=l.split(',').map(Number),s=e.map((a,j)=>a+f[j]).join(',');q=add(q,p([s,v*u]));}return q;}
function pow(p,n){let a=c(1);for(let i=0;i<n;i++)a=mul(a,p);return a;}
function diff(p,j){const q=zero();for(const[k,v]of p){const e=k.split(',').map(Number);if(e[j]){const n=v*BigInt(e[j]);e[j]--;q.set(e.join(','),n);}}return q;}
const fp=t=>add(sc(pow(t,3),4),sc(t,2));
const px=fp(x),pw=fp(w),h=add(c(1),x),Zx=sc(mul(h,pw),-1),Zw=mul(h,px),chi=add(pow(px,2),pow(pw,2));
const lie=f=>add(mul(diff(f,0),Zx),mul(diff(f,1),Zw));
const on0=f=>new Map([...f].filter(([k])=>k.split(',')[1]==='0'));
const first=on0(lie(chi)),second=on0(lie(lie(chi))),expected=sc(mul(mul(pow(x,2),pow(h,2)),pow(px,2)),-48);
const residual=add(second,sc(expected,-1));if(first.size||residual.size)throw Error('exact normal derivative failed');
const out={evidence:'AUTHOR_RESEARCH_EXACT_ARITHMETIC_ONLY',ring:'Z[x,w]',checks:[{claim:'chi_zeta at w=0 equals zero',passed:first.size===0},{claim:'chi_zetazeta at w=0 equals -48*x^2*(1+x)^2*fp(x)^2',passed:residual.size===0}],scope:'Derivative identity only; flow domains, source graphs, convex hull and margins require the proof.'};
fs.writeFileSync('results/c148/logs/normal_four_source_check_001.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out,null,2));
