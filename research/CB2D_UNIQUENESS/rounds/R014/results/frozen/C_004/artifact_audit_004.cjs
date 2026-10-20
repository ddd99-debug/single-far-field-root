'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const dir=__dirname,root=path.resolve(dir,'../..');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const manifests=[],failures=[];
for(const stage of ['001','002','003']){
 const name=`CHECKSUMS_${stage}.sha256`,text=fs.readFileSync(path.join(dir,name),'utf8'),entries=[];
 for(const line of text.split(/\r?\n/)){
  if(!line.trim())continue;
  const m=line.match(/^([a-fA-F0-9]{64})\s+(.+)$/);
  if(!m)throw new Error('invalid manifest line '+line);
  const target=path.resolve(dir,m[2]);
  if(!target.startsWith(dir+path.sep))throw new Error('manifest path outside own results');
  const actual=sha(target),ok=actual===m[1].toLowerCase();
  entries.push({file:m[2],expected:m[1].toLowerCase(),actual,unchanged:ok});
  if(!ok)failures.push(m[2]);
 }
 manifests.push({manifest:name,manifest_sha256:sha(path.join(dir,name)),count:entries.length,entries});
}
const sources=[
 'input/RUN_CLOCK.json',
 'input/coordinator/COORDINATOR_FULL_SOURCE_SYMBOL_010.md',
 'input/coordinator/COORDINATOR_SYMBOL_CERTIFICATE_012.md',
 'input/coordinator/coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json',
 'input/coordinator/certificate_scripts/certify_symbol_012.py',
 'input/coordinator/certificate_scripts/SYMBOL_CERTIFICATE_011_FAILURE_AND_012_REPAIR.json',
 '.agents/skills/direct-proving/SKILL.md',
 'results/R014_C/PERSONAL_CONSTRUCTION_003.md',
 'results/R014_C/READ_LEDGER_003.md',
 'results/R014_C/RESULT_003.md',
 'results/R014_C/interval_certificate_003.cjs',
 'results/R014_C/interval_certificate_003.json',
 'results/R014_C/dual_exact_003.json',
 'results/R014_C/two_field_003.cjs',
 'results/R014_C/real_system_003.cjs'
].map(name=>{
 const p=path.join(root,name),b=fs.readFileSync(p);
 return {path:name,bytes:b.length,lines:b.toString('utf8').split(/\r?\n/).length,sha256:sha(p)};
});
const old=JSON.parse(fs.readFileSync(path.join(dir,'interval_certificate_003.json'),'utf8'));
const current=JSON.parse(fs.readFileSync(path.join(dir,'range_certificate_004.json'),'utf8'));
const oldReceipt=JSON.parse(fs.readFileSync(path.join(dir,'preservation_receipt_003.json'),'utf8'));
const oldManifestCrosscheck=oldReceipt.old_manifest_hashes.map(x=>{
 const actual=sha(path.join(root,x.path)),unchanged=actual===x.sha256;
 if(!unchanged)failures.push(x.path);
 return {...x,actual,unchanged};
});
const out={status:failures.length?'PRESERVATION_FAILED':'ALL_001_002_003_MANIFEST_ENTRIES_UNCHANGED',
 manifests,oldManifestCrosscheck,failures,source_bindings:sources,
 current_integer_predicates_pass:Object.values(current.checks).every(x=>x===true),
 prior_C003_integer_predicates_recorded_pass:Object.values(old.checks).every(x=>x===true),
 note:'Hashes and parsed predicate records are preservation/provenance checks, not independent mathematical proof reconstruction.',
 old_C003_actual_bounds:{pairing:old.bounds.pairing,adjoint_norm_upper:old.bounds.totalAdjNorm.upper,
 rhs_norm_upper:old.bounds.fNormUpperEnclosure.upper,w_norm_squared_upper:old.bounds.wNormSquared.upper}};
fs.writeFileSync(path.join(dir,'preservation_receipt_004.json'),JSON.stringify(out,null,2)+'\n');
console.log(JSON.stringify({...out,manifests:manifests.map(x=>({manifest:x.manifest,count:x.count,unchanged:x.entries.every(y=>y.unchanged)})),source_bindings:'stored'},null,2));
if(failures.length)process.exitCode=1;
if(process.argv.includes('--finalize')){
 const names=fs.readdirSync(dir).filter(n=>n.includes('_004')&&n!=='CHECKSUMS_004.sha256'&&fs.statSync(path.join(dir,n)).isFile()).sort();
 fs.writeFileSync(path.join(dir,'CHECKSUMS_004.sha256'),names.map(n=>`${sha(path.join(dir,n))}  ${n}`).join('\n')+'\n');
 const checks=fs.readFileSync(path.join(dir,'CHECKSUMS_004.sha256'),'utf8').trim().split(/\r?\n/).map(line=>{
  const m=line.match(/^(\w{64})  (.+)$/);return sha(path.join(dir,m[2]))===m[1];
 });
 console.log(JSON.stringify({new_manifest_count:names.length,all_new_checksums_match:checks.every(Boolean)}));
}
