// Artifact assembly and identity checks only; no mathematical computation.
const fs=require('fs');
const path=require('path');
const crypto=require('crypto');
const cp=require('child_process');
const here=__dirname, prior=path.resolve(here,'../round10');
const rd=(dir,name)=>fs.readFileSync(path.join(dir,name),'utf8');
const wr=(name,data)=>fs.writeFileSync(path.join(here,name),data);
const sha=data=>crypto.createHash('sha256').update(data).digest('hex');
const json=(name,value)=>wr(name,JSON.stringify(value,null,2)+'\n');
const parts=['PROOF_CORE.md','SOURCE_COMPARISON.md','SOURCE_APPENDIX.md','RECURRENCE_RECONSTRUCTION.md'];
const proof=parts.map(name=>rd(here,name)).join('\n');
const statement=rd(here,'STATEMENT.md');
wr('PROOF.md',proof);
wr('WHOLE_SIMPLE_C_ENDPOINT.md',statement+'\n'+proof);
const inputs=JSON.parse(rd(prior,'PRECALL_FREEZE.json'));
const unchanged=inputs.entries.map(e=>{const data=fs.readFileSync(path.join(prior,e.name));return {name:e.name,bytes:data.length,sha256:sha(data),pass:data.length===e.bytes&&sha(data)===e.sha256};});
const body=(text,marker)=>text.slice(text.indexOf(marker));
const checks={
  statement_math_unchanged:body(statement,'## 1. Original physical setting')===body(rd(prior,'STATEMENT.md'),'## 1. Original physical setting'),
  core_math_unchanged:body(rd(here,'PROOF_CORE.md'),'## 1. Accepted entrance')===body(rd(prior,'PROOF_CORE.md'),'## 1. Accepted entrance'),
  source_math_unchanged:body(rd(here,'SOURCE_COMPARISON.md'),'## 7. Exact original-source')===body(rd(prior,'SOURCE_COMPARISON.md'),'## 7. Exact original-source'),
  all_B10_pre_call_bytes_unchanged:unchanged.every(e=>e.pass),
  negative_SminusH_retained:proof.includes("SminusH=-xF_H+yF_C-xi1 u'-2tau xi2 u-(Kx+eta1)u/4"),
  entire_proof_parts_in_order:parts.every(name=>proof.includes(rd(here,name))),
  external_refs_unchanged:rd(here,'EXTERNAL_REFS.json')===rd(prior,'EXTERNAL_REFS.json'),
  source_status_unverified:JSON.parse(rd(here,'ACTUAL_SOURCE_BINDING.json')).status==='unverified',
  default_symbolic_checks_pass:JSON.parse(fs.readFileSync(path.resolve(here,'../../../../../computation/B11_literal_fullrow_check.json'),'utf8')).all_pass===true
};
const nativeBindings=[];
for(const [index,id] of [[1,'13151e527ea18cb0'],[2,'e134fee5ad2d6fa8'],[3,'2c98210dc59fde04']]){
  const now=JSON.parse(rd(here,'inputs/NATIVE_RECALL_'+index+'.json')).value.structuredContent.result;
  const old=JSON.parse(rd(prior,'native/fact_'+id+'.json')).structuredContent.result;
  nativeBindings.push({fact_id:id,statement_exact:now.statement===old.statement,predecessors_exact:JSON.stringify(now.predecessors)===JSON.stringify(old.predecessors),statement_sha256:sha(now.statement)});
}
checks.three_fresh_statements_match=nativeBindings.every(e=>e.statement_exact&&e.predecessors_exact);
json('PREDECESSOR_BINDINGS.json',{four_direct_predecessors:['13151e527ea18cb0','352e15c5acb74e86','e134fee5ad2d6fa8','2c98210dc59fde04'],fresh_statement_bindings:nativeBindings,fresh_352_full_proof:JSON.parse(rd(here,'ACTUAL_SOURCE_BINDING.json')).fresh_fact352_exact_saved});
json('ASSEMBLY_CHECKS.json',{at_utc:new Date().toISOString(),checks,all_pass:Object.values(checks).every(Boolean),proof_bytes:Buffer.byteLength(proof),proof_sha256:sha(proof),whole_bytes:Buffer.byteLength(statement+'\n'+proof),whole_sha256:sha(statement+'\n'+proof),unchanged});
for(const name of ['STATEMENT.md','PROOF_CORE.md','SOURCE_COMPARISON.md','SOURCE_APPENDIX.md','PROOF.md','WHOLE_SIMPLE_C_ENDPOINT.md']){
  const p=cp.spawnSync('diff',['-u','--label','B10/'+name,'--label','B11/'+name,path.join(prior,name),path.join(here,name)],{encoding:'utf8'});
  if(![0,1].includes(p.status))throw new Error(p.stderr);
  wr('diffs/'+name.replace('.md','.diff'),p.stdout);
}
const names=['STATEMENT.md','PROOF_CORE.md','SOURCE_COMPARISON.md','SOURCE_APPENDIX.md','RECURRENCE_RECONSTRUCTION.md','PROOF.md','WHOLE_SIMPLE_C_ENDPOINT.md','EXTERNAL_REFS.json','FIRST_LITERAL_CHECK.md','DISCREPANCY_RECORD.md','COMPUTATION_EVIDENCE.md','SOURCE_EXPOSURE_EXCEPTION_LEDGER.md','ACTUAL_SOURCE_BINDING.json','B10_FREEZE_READBACK.json','PREDECESSOR_BINDINGS.json','ASSEMBLY_CHECKS.json'];
const entries=names.map(name=>{const b=fs.readFileSync(path.join(here,name));return {name,bytes:b.length,sha256:sha(b)};});
json('WHOLE_FREEZE.json',{at_utc:new Date().toISOString(),status:'AUTHOR_UNVERIFIED; no native call allocated or made',native_calls_this_round:0,entries});
const readback=entries.map(e=>{const b=fs.readFileSync(path.join(here,e.name));return {name:e.name,pass:b.length===e.bytes&&sha(b)===e.sha256};});
json('WHOLE_FREEZE_READBACK.json',{at_utc:new Date().toISOString(),all_pass:readback.every(x=>x.pass),checks:readback});
console.log(JSON.stringify({checks,all_pass:Object.values(checks).every(Boolean),whole_bytes:Buffer.byteLength(statement+'\n'+proof),whole_sha256:sha(statement+'\n'+proof)},null,2));
