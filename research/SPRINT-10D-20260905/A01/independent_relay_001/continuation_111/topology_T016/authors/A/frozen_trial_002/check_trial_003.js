'use strict';
// Author self-check of saved arithmetic and the actual finite-support residual.
// No new trial, solve, cutoff, interval subdivision, or physical experiment.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const {I,zero,one,sum,m,uI,T,V,ell,df,OUT}=require('./trial_core_002.js');
const p=path.join(OUT,'RECURRENCE_TRIAL_002.json'),j=JSON.parse(fs.readFileSync(p,'utf8'));
const i=a=>I.from(a),checks=[],assert=(b,s)=>{checks.push({claim:s,pass:!!b});if(!b)throw Error(s);};
for(const r of j.runs){assert(!r.failed,'run succeeded: '+r.type);let raw=r.inner_residual.concat(r.outer_residual).map(i),l1=raw.reduce((s,x)=>s+x.mag(),0n);assert(l1<=i(r.dual_l1_upper).hi,'sum of ALL 41 residual coordinates is covered');assert(i(r.center).lo>0n,'signed center is positive');assert(i(r.N_enclosure).lo>I.dec('108.7').hi,'complete enclosure exceeds108.7');for(let q of r.pivots)assert(!(i(q).lo<=0n&&i(q).hi>=0n),'nonzero uniform pivot');}
let mid=j.runs[0],psi=mid.psi.map(i),direct=[];for(let c=0;c<=40;c++)direct.push(ell(c,m).sub(sum(psi.map((z,n)=>z.mul(T(n,c,m))))));
for(let c=0;c<=40;c++){let via=i(mid.inner_residual.concat(mid.outer_residual)[c]),d=direct[c];assert(d.lo<=via.hi&&via.lo<=d.hi,'direct residual overlaps signed recurrence coordinate '+c);}
let dl1=new I(direct.reduce((s,z)=>s+z.mag(),0n)),g35=I.q(20000n*70n**35n,df(69)),vm=g35.hi,imax=-1;
let vmaxFinite=0n;for(let n=0;n<32;n++){let z=V(n,uI);if(z.mag()>vmaxFinite){vmaxFinite=z.mag();imax=n;}if(z.mag()>vm)vm=z.mag();}
assert(vmaxFinite<g35.lo,'all actual finite source row bounds0..31 below G35');
const err=dl1.mul(I.q(8)).mul(new I(vm).mul(one.add(I.q(55n,10n**21n))));assert(i(mid.center).lo-err.hi>I.dec('124.9').hi,'direct full41-coordinate residual independently retains midpoint lower124.9');
const out={kind:'AUTHOR_SELF_CHECK_NOT_INDEPENDENT_REVIEW',checks,source_sha256:crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'),finite_V_max_row:imax,finite_V_max_upper:new I(vmaxFinite).out(),G35:g35.out(),direct_midpoint_dual_l1:dl1.out(),direct_midpoint_error:err.out(),direct_midpoint_residual:direct.map(z=>z.out())};
fs.writeFileSync(path.join(OUT,'AUTHOR_SELF_CHECK_003.json'),JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify({checks:checks.length,all_passed:checks.every(c=>c.pass),finite_V_max_row:imax,finite_V_max_upper:out.finite_V_max_upper,direct_midpoint_error:out.direct_midpoint_error},null,2));
