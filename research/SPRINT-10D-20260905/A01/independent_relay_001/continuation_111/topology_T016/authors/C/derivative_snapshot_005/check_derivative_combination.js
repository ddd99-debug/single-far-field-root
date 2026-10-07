'use strict';
// C's separate assembly from the exported four entry Taylor-model bounds.
// It reuses the audited rational interval primitives, not the Jet class.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const {I,zero}=require('./reproduction001/trial_core_002.js');
const root=__dirname,p=path.join(root,'derivative002','DETERMINANT_DERIVATIVE_001.json');
const bytes=fs.readFileSync(p),frozen=fs.readFileSync(path.join(root,'LEAD_RETURN_FROZEN.json'));
const data=JSON.parse(bytes),sym=x=>new I(-x.mag(),x.mag());
const sum=a=>a.reduce((s,x)=>s.add(x),zero);
function range(c){return c.reduce((s,x,i)=>s.add(i===0?x:i%2?sym(x):new I(x.lo<0n?x.lo:0n,x.hi>0n?x.hi:0n)),zero);}
function model(d,der){return {c:(der?d.derivative_coefficients:d.value_coefficients).map(I.from),r:I.from(der?d.derivative_remainder:d.value_remainder)};}
function prod(a,b){const c=Array(17).fill(zero);for(let i=0;i<9;i++)for(let j=0;j<9;j++)c[i+j]=c[i+j].add(a.c[i].mul(b.c[j]));return {c,r:a.r.mul(range(b.c)).add(b.r.mul(range(a.c))).add(a.r.mul(b.r))};}
const ds=data.details;
const get=(row,ph)=>ds.find(d=>d.row===row&&d.phase===ph);
const terms=[[1,0,true,2,1,false,1],[1,0,false,2,1,true,1],[1,1,true,2,0,false,-1],[1,1,false,2,0,true,-1]];
let coeff=Array(17).fill(zero),rem=zero,err=zero;
const products=[];
for(const [ra,pa,da,rb,pb,db,sgn] of terms){
 const a=get(ra,pa),b=get(rb,pb),z=prod(model(a,da),model(b,db));
 coeff=coeff.map((x,i)=>x.add(sgn===1?z.c[i]:z.c[i].neg()));rem=rem.add(sgn===1?z.r:z.r.neg());
 const va=I.from(da?a.approx_derivative:a.approx),vb=I.from(db?b.approx_derivative:b.approx);
 const ea=I.from(da?a.derivative_error:a.error),eb=I.from(db?b.derivative_error:b.error);
 const pe=ea.mul(new I(vb.mag())).add(eb.mul(new I(va.mag()))).add(ea.mul(eb));err=err.add(pe);
 products.push({left:[ra,pa,da?'derivative':'value'],right:[rb,pb,db?'derivative':'value'],sign:sgn,error:pe.out()});
}
const approx=range(coeff).add(rem),full=approx.add(sym(err));
const residual_checks=data.adjoints.map((a,i)=>{
 const vn=a.residual.reduce((s,r)=>s+I.from(r.value).mag(),0n);
 const dn=a.residual.reduce((s,r)=>s+I.from(r.derivative).mag(),0n);
 return {row:i+1,count:a.residual.length,value_l1_equal:vn===I.from(a.norm).hi,
  derivative_l1_equal:dn===I.from(a.derivative_norm).hi,
  all_pivots_nonzero:a.pivots.every(p=>{const z=I.from(p);return z.lo>0n||z.hi<0n;})};
});
const out={kind:'AUTHOR_C_SEPARATE_DETERMINANT_PRODUCT_ASSEMBLY_NOT_NONAUTHOR_REVIEW',
 byte_identical_replay:bytes.equals(frozen),sha256:crypto.createHash('sha256').update(bytes).digest('hex'),
 residual_checks,products,error:err.out(),approx:approx.out(),full:full.out(),strictly_negative:full.hi<0n,
 note:'Assembles all16-degree polynomial products before range evaluation; includes exported polynomial/remainder cross terms and all four value/derivative error products. No derivative of an unknown TM remainder.'};
fs.writeFileSync(path.join(root,'C_DERIVATIVE_CHECK.json'),JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify({byte_identical_replay:out.byte_identical_replay,sha256:out.sha256,residual_checks,strictly_negative:out.strictly_negative,full_short:full.short()},null,2));
