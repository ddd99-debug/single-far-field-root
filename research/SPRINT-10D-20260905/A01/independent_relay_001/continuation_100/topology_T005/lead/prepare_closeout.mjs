import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base='results/c018_topology/T005';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function put(p,b){fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,b,{flag:'wx'});}
const saved=[];
for(const name of ['RESULT.md','DEPENDENCY_SCOPE.md','COMPUTATION_ACCOUNT.md','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','REVIEW_COVERAGE.md','EVIDENCE_STATUS.md']){
 const source=base+'/'+name,b=fs.readFileSync(source),target=base+'/evidence/pre_closeout_process_snapshot/'+name;
 put(target,b);saved.push({source,target,bytes:b.length,sha256:sha(b)});
}
const aliases=[];
for(const [role,sub] of [['R1','reproduction'],['R2','reproduction01']]){
 const dir=base+'/reviews/'+role+'/'+sub;
 for(const n of fs.readdirSync(dir).sort()){
  if(!/\.(txt|json)$/.test(n))continue;
  const source=dir+'/'+n,b=fs.readFileSync(source),target=base+'/mathematical_outputs/'+role+'_'+n+(n.endsWith('.json')?'.txt':'');
  if(b.length>=1000000)throw new Error('Split before aliasing large mathematical output');
  put(target,b);aliases.push({source,target,bytes:b.length,sha256:sha(b),scope:'Finite exact algebra and source/output reproduction metadata only; no field, topology, infinite-tail or inverse certification'});
 }
}
put(base+'/evidence/PRE_CLOSEOUT_PROCESS_BINDINGS.json',JSON.stringify({utc:new Date().toISOString(),files:saved},null,2)+'\n');
put(base+'/mathematical_outputs/ALIAS_BINDINGS.json',JSON.stringify({utc:new Date().toISOString(),byte_exact:true,raw_private_streams_included:0,files:aliases},null,2)+'\n');
console.log(JSON.stringify({process_snapshots:saved.length,mathematical_aliases:aliases.length,all_below_one_million:true}));
