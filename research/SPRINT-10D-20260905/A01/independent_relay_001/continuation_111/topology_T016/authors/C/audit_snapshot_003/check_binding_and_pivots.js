'use strict';
// Author-C replay inspection. Uses the exact frozen author-A interval core;
// this is not a code-independent certificate implementation.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const C=require('./trial_core_002.js');
const {I,zero,one,uI,m,T,V,df}=C;
const here=__dirname;
const frozen=fs.readFileSync(path.join(here,'A_RETURN_FROZEN.json'));
const replay=fs.readFileSync(path.join(here,'RECURRENCE_TRIAL_002.json'));
const parsed=JSON.parse(replay);
const positive=i=>i.lo>0n, nonzero=i=>i.lo>0n||i.hi<0n;
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const checks=[];
for(const r of parsed.runs){
 if(r.failed)throw Error('trial failed');
 let sum=0n;
 for(const q of r.inner_residual.concat(r.outer_residual))sum+=I.from(q).mag();
 checks.push({type:r.type,all41_residuals:r.inner_residual.length+r.outer_residual.length===41,
  full_l1_exact_equal:sum===I.from(r.dual_l1_upper).hi,
  all12_head_pivot_ranges_nonzero:r.pivots.length===12&&r.pivots.every(p=>nonzero(I.from(p))),
  N_lower_exceeds_108_7:I.from(r.N_enclosure).lo>I.dec('108.7').hi,
  N:r.N_enclosure,error:r.error});
}
const recurrence_pivots=[];
for(let n=12;n<=31;n++){
 const p=T(n,n,uI);
 recurrence_pivots.push({n,range:p.out(),excludes_zero:nonzero(p)});
}
const G35=I.q(20000n*70n**35n,df(69));
let max=0n,maxrow=-1;
const finite_source_bounds=[];
for(let n=0;n<=31;n++){
 const v=V(n,uI);finite_source_bounds.push({n,range:v.out(),mag:new I(v.mag()).out()});
 if(v.mag()>max){max=v.mag();maxrow=n;}
}
const out={kind:'HOSTILE_AUTHOR_CHECK_NOT_NONAUTHOR_REVIEW',same_bytes:frozen.equals(replay),
 frozen_sha256:sha(frozen),replay_sha256:sha(replay),checks,recurrence_pivots,
 all_recurrence_pivots_nonzero:recurrence_pivots.every(p=>p.excludes_zero),
 finite_source_bounds,max_finite_source_row:maxrow,max_finite_source:new I(max).out(),
 G35:G35.out(),finite_source_below_G35:max<G35.lo,
 execution:'Exact replay plus finite interval inspections; no new scattering or scan.'};
fs.writeFileSync(path.join(here,'C_CHECK.json'),JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify({same_bytes:out.same_bytes,replay_sha256:out.replay_sha256,
 checks:checks.map(x=>({type:x.type,all41:x.all41_residuals,l1:x.full_l1_exact_equal,pivots:x.all12_head_pivot_ranges_nonzero,Ngt108_7:x.N_lower_exceeds_108_7})),
 all_recurrence_pivots_nonzero:out.all_recurrence_pivots_nonzero,
 finite_source_below_G35:out.finite_source_below_G35},null,2));
