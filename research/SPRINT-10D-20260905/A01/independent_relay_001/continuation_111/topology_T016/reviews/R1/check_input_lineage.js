'use strict';
// Scalar exact algebra and source-text lineage only; the old solver is not run.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const R=__dirname,P=path.resolve(R,'../../packet001');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};
function q(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g];}
function dec(s){let [v,e='0']=String(s).toLowerCase().split('e'),n=v[0]==='-';if(n)v=v.slice(1);let [a,b='']=v.split('.'),z=BigInt(a+b)*(n?-1n:1n),p=BigInt(e)-BigInt(b.length);return p>=0n?q(z*10n**p):q(z,10n**(-p));}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),inv=a=>q(a[1],a[0]);
const cmp=(a,b)=>{let z=a[0]*b[1]-b[0]*a[1];return z<0n?-1:z>0n?1:0;},min=(a,b)=>cmp(a,b)<0?a:b,max=(a,b)=>cmp(a,b)>0?a:b;
const I=x=>x.map(dec),ic=n=>[q(BigInt(n)),q(BigInt(n))],ia=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],ins=(a,b)=>[sub(a[0],b[1]),sub(a[1],b[0])];
function im(a,b){const x=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return[x.reduce(min),x.reduce(max)];}
function ii(a){if(cmp(a[0],q(0n))<=0&&cmp(a[1],q(0n))>=0)throw Error('zero');return[inv(a[1]),inv(a[0])];}
const id=(a,b)=>im(a,ii(b)),ip=(a,n)=>{let x=ic(1);for(let i=0;i<n;i++)x=im(x,a);return x;},has=(a,b)=>cmp(a[0],b[0])<=0&&cmp(a[1],b[1])>=0;
const checks=[];function check(name,ok,details){checks.push({name,ok,...(details?{details}:{})});if(!ok)throw Error(name);}
const c=JSON.parse(fs.readFileSync(path.join(P,'dependencies/C095_CERT.json'),'utf8'));
function atan(n){let s=q(0n);for(let j=0n;j<200n;j++)s=add(s,q(j%2n?-1n:1n,(2n*j+1n)*n**(2n*j+1n)));return[s,add(s,q(1n,401n*n**401n))];}
const pi=ins(im(ic(16),atan(5n)),im(ic(4),atan(239n)));
check('supplied pi contains exact Machin enclosure',has(I(c.pi),pi));
// P(a,pi)=2(a^2+2pi a)^2+15(a^2+2pi a)+75-20pi^2.
// At a>0 it is strictly increasing in a. Checking both endpoints for every
// pi in the supplied certified interval encloses the defined positive root.
function poly(a){const tau=ia(im(a,a),im(ic(2),im(I(c.pi),a)));return ins(ia(ia(im(ic(2),im(tau,tau)),im(ic(15),tau)),ic(75)),im(ic(20),im(I(c.pi),I(c.pi))));}
check('a lower root bracket',cmp(poly([dec(c.a[0]),dec(c.a[0])])[1],q(0n))<0);
check('a upper root bracket',cmp(poly([dec(c.a[1]),dec(c.a[1])])[0],q(0n))>0);
check('b=a+2pi',has(I(c.b),ia(I(c.a),im(ic(2),I(c.pi)))));
check('q=a/b',has(I(c.q),id(I(c.a),I(c.b))));
check('alpha=-1/(ab)',has(I(c.alpha),id(ic(-1),im(I(c.a),I(c.b)))));
check('gamma=-1/a^2',has(I(c.gamma),id(ic(-1),im(I(c.a),I(c.a)))));
const e3=id(im(ip(I(c.q),4),ins(ic(15),im(ic(6),im(I(c.b),I(c.b))))),ins(ic(15),im(ic(6),im(I(c.a),I(c.a)))));
check('beta exact resonant expression',has(I(c.beta),id(ic(-1),im(im(I(c.b),I(c.b)),e3))));
const corpus=fs.readFileSync(path.join(P,'dependencies/C105_PROOF.md'),'utf8');
function extract(name){const anchor='# inputs/c105/C095_v003/'+name+'\n',i=corpus.indexOf(anchor);if(i<0)throw Error(name);const start=corpus.indexOf('\n',corpus.indexOf('```',i))+1,end=corpus.indexOf('\n```',start);return corpus.slice(start,end);}
const duplicates=[];
for(const [old,now] of [['manuscript/sections/central.tex','C095_central.tex'],['manuscript/appendices/infinite_inverse.tex','C095_infinite_inverse.tex'],['manuscript/appendices/analytic_foundations.tex','C095_analytic_foundations.tex'],['manuscript/appendices/certificate.tex','C095_certificate.tex']]){
 const a=extract(old),b=fs.readFileSync(path.join(P,'dependencies',now),'utf8');
 check('embedded proof content '+now,a.trimEnd()===b.trimEnd());duplicates.push({name:now,embedded_sha256:sha(a),standalone_sha256:sha(b),equal_after_removing_final_whitespace:true});
}
const py=extract('reproducibility/original_certificates/seed_interval_fence_exact.py'),portable=fs.readFileSync(path.join(P,'dependencies/C095_seed_interval.py'),'utf8');
const al=py.trimEnd().split('\n'),bl=portable.trimEnd().split('\n');check('old Python equal line counts',al.length===bl.length);
const diffs=al.flatMap((x,i)=>x===bl[i]?[]:[{line:i+1,embedded:x,portable:bl[i]}]);
check('old Python only OS portability changes',diffs.length===2&&diffs[0].embedded==='import json,time'&&diffs[0].portable==='import json,time,os'&&diffs[1].portable.includes("os.name == 'nt' and "));
const embeddedCert=JSON.parse(extract('reproducibility/reproduction_001/CERT.json'));
check('old CERT full parsed equality',JSON.stringify(embeddedCert)===JSON.stringify(c));
fs.writeFileSync(path.join(R,'INPUT_LINEAGE_CHECKS.json'),JSON.stringify({scope:'Exact scalar constant algebra and embedded source/record comparison. No old finite inverse or endpoint solver executed.',checks,duplicates,old_python_differences:diffs,embedded_python_sha256:sha(py)},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({checks:checks.length,all_passed:checks.every(x=>x.ok),duplicates,old_python_differences:diffs},null,2));
