// Exact integer polynomial checks. No floating-point samples or scans.
'use strict';
const fs = require('fs');
const names = ['b','h','s','v','c','xi','eta','w','zeta','B','theta','x','y'];
const zero = () => new Map();
const key0 = names.map(() => 0).join(',');
function con(n) { return n === 0n ? zero() : new Map([[key0,n]]); }
function vari(name) { const k=names.map(n=>n===name?1:0).join(','); return new Map([[k,1n]]); }
function add(...ps) { const r=zero(); for(const p of ps) for(const [k,v] of p) { const a=(r.get(k)||0n)+v; if(a) r.set(k,a); else r.delete(k); } return r; }
function scale(p,n) { return new Map([...p].map(([k,v])=>[k,v*n]).filter(([,v])=>v)); }
function neg(p) { return scale(p,-1n); }
function sub(a,b) { return add(a,neg(b)); }
function mul(a,b) { const r=zero(); for(const [ka,va] of a) for(const [kb,vb] of b) {const aa=ka.split(',').map(Number),bb=kb.split(',').map(Number);const k=aa.map((n,i)=>n+bb[i]).join(',');const v=(r.get(k)||0n)+va*vb;if(v)r.set(k,v);else r.delete(k);}return r; }
function pow(a,n) { let r=con(1n);while(n--)r=mul(r,a);return r; }
function coeff(a,name,n) {const j=names.indexOf(name),r=zero();for(const [k,v] of a){const es=k.split(',').map(Number);if(es[j]===n){es[j]=0;r.set(es.join(','),v);}}return r;}
const V=Object.fromEntries(names.map(n=>[n,vari(n)]));
const tests=[];
function check(name,p) { if(p.size)throw new Error(name+' failed: '+JSON.stringify([...p].map(([k,v])=>[k,v.toString()]))); tests.push({name,exact_zero:true}); }
const {b,h,s,v,c,xi,eta,w,zeta,B,theta,x,y}=V;
const R=sub(zeta,h),J=sub(B,theta);
const qre=sub(add(pow(R,2),pow(xi,2),pow(eta,2)),add(pow(w,2),pow(J,2)));
const qim=scale(sub(mul(R,w),mul(xi,J)),2n);
// At the explicitly constructed incidence xi=w, eta=0, J=R.
check('incidence real part, xi=w eta=0 J=R',sub(add(pow(R,2),pow(w,2)),add(pow(w,2),pow(R,2))));
check('incidence imaginary part, xi=w J=R',scale(sub(mul(R,w),mul(w,R)),2n));
const BB=add(b,s),ZZ=add(b,mul(v,s)),WW=mul(c,s);
const B2D=sub(mul(add(pow(BB,2),pow(WW,2)),pow(sub(BB,h),2)),mul(pow(BB,2),pow(sub(ZZ,h),2)));
check('full transverse patch derivative B^2 D',sub(coeff(B2D,'s',1),scale(mul(mul(pow(b,2),sub(b,h)),sub(con(1n),v)),2n)));
const z=neg(add(x,y));
check('diagonal plane quartic identity',sub(scale(add(pow(x,4),pow(y,4),pow(z,4)),2n),pow(add(pow(x,2),pow(y,2),pow(z,2)),2)));
// Direct complex-coordinate squaring for (25).
const directRe=add(sub(pow(R,2),pow(w,2)),sub(pow(xi,2),pow(J,2)),pow(eta,2));
const directIm=add(scale(mul(R,w),2n),scale(mul(neg(xi),J),2n));
check('full off-axis kernel real part',sub(directRe,qre));
check('full off-axis kernel imaginary part',sub(directIm,qim));
// F4/F5: h stands for H and B stands for T_c>0. Clear B denominators.
const diskCleared=sub(mul(pow(B,2),sub(add(pow(w,2),pow(B,2)),add(pow(h,2),pow(eta,2)))),mul(pow(w,2),pow(h,2)));
const diskReduced=sub(mul(sub(pow(B,2),pow(h,2)),add(pow(B,2),pow(w,2))),mul(pow(B,2),pow(eta,2)));
check('whole closed-disk contains A after xi=-w H/T_c',sub(diskCleared,diskReduced));
check('source null imaginary b on A-incidence plane',sub(sub(mul(B,w),mul(w,h)),mul(w,sub(B,h))));
// b stands for the ORIGINAL leaf epsilon in this check.
const leafDirect=add(mul(pow(B,2),add(pow(sub(sub(h,B),b),2),pow(eta,2))),pow(sub(mul(B,w),mul(w,h)),2));
const leafReduced=add(mul(pow(B,2),add(pow(add(sub(B,h),b),2),pow(eta,2))),mul(pow(w,2),pow(sub(B,h),2)));
check('full leaf norm on the actual A0-excluded source face',sub(leafDirect,leafReduced));
const dneg=sub(B,h);
const rimEtaB2=mul(sub(pow(B,2),pow(h,2)),add(pow(B,2),pow(w,2)));
const leafRimB2=add(mul(pow(B,2),pow(add(dneg,b),2)),mul(pow(w,2),pow(dneg,2)),rimEtaB2);
const leafRimFormulaB2=add(mul(pow(B,2),pow(b,2)),scale(mul(dneg,add(mul(pow(B,2),add(b,B)),mul(B,pow(w,2)))),2n));
check('F13 exact full leaf norm on the characteristic rim',sub(leafRimB2,leafRimFormulaB2));
// b now stands for the original target b; B=T_c, h=H.
const gRimB2=add(mul(pow(B,2),add(pow(sub(h,b),2),pow(sub(B,b),2))),mul(pow(w,2),add(pow(B,2),pow(h,2))),rimEtaB2);
const gRimFormulaB2=scale(mul(pow(B,2),add(pow(sub(B,b),2),pow(w,2),mul(b,dneg))),2n);
check('F14 exact G-distance on the same characteristic rim',sub(gRimB2,gRimFormulaB2));
const output={arithmetic:'Exact BigInt coefficient polynomial arithmetic',floating_point_samples:0,tests,scope:'Algebra checks only; not proof of source coverage, existence of contours, or target novelty.'};
fs.writeFileSync('results/c149/exact_checks_output.json',JSON.stringify(output,null,2)+'\n','utf8');
console.log(JSON.stringify(output));
