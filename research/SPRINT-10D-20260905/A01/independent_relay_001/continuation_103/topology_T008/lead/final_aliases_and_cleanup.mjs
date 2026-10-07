import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base=path.resolve('results/c018_topology/T008'),dir=path.join(base,'evidence/math_output_aliases');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const aliases=[];
for(const rel of ['reviews/R1/reproduction_01/EXECUTION.json','reviews/R1/reproduction_01/node.stdout.txt','reviews/R1/reproduction_01/node.stderr.txt','evidence/SERVICE01_RAW_RETURN.json']){
 const b=fs.readFileSync(path.join(base,rel)),name=rel.replace(/[^a-zA-Z0-9._-]/g,'_')+'.txt';
 fs.writeFileSync(path.join(dir,name),b,{flag:'wx'});aliases.push({source:rel,source_sha256:sha(b),alias:'evidence/math_output_aliases/'+name,alias_sha256:sha(b),bytes:b.length,kind:'BYTE_EXACT_FILE_ALIAS',scope:rel.includes('SERVICE')?'Actual mathematical service return; not private model event stream':'Exact mathematical reproduction command/return/streams only'});
}
const source='reviews/R2/EXECUTION_RECORDS_01.json',src=fs.readFileSync(path.join(base,source)),obj=JSON.parse(src);
const record=obj.records.find(r=>r.sequence===4);if(!record)throw Error('Missing R2 actual math run');
const out=Buffer.from(record.result.output,'utf8'),outname='R2_exact_reproduction_actual_output.txt';
fs.writeFileSync(path.join(dir,outname),out,{flag:'wx'});
const recbytes=Buffer.from(JSON.stringify(record,null,2)+'\n'),recname='R2_exact_reproduction_actual_record.txt';fs.writeFileSync(path.join(dir,recname),recbytes,{flag:'wx'});
aliases.push({source,source_sha256:sha(src),selection:'records entry with sequence=4; exact returned output string decoded as UTF8',alias:'evidence/math_output_aliases/'+outname,alias_sha256:sha(out),bytes:out.length,kind:'EXACT_OUTPUT_FIELD_EXTRACTION_NOT_WHOLE_SOURCE_ALIAS',complete_record_alias:'evidence/math_output_aliases/'+recname,record_alias_sha256:sha(recbytes),scope:'Only the actual exact mathematical reproduction; raw proof-reading corpus excluded'});
fs.writeFileSync(path.join(base,'evidence/FINAL_ADDITIONAL_MATH_ALIAS_BINDING.json'),JSON.stringify({aliases},null,2)+'\n',{flag:'wx'});
const replace=(name,from,to)=>{const p=path.join(base,name);let t=fs.readFileSync(p,'utf8');if(!t.includes(from))throw Error('Missing cleanup target '+name);fs.writeFileSync(p,t.replace(from,to));};
replace('EXACT_ZERO_CONTROL_SET.md','The reflection-symmetric physical test under development restricts both','The reflection-symmetric physical test restricts both');
replace('ATTEMPTS_AND_FAILURES.md','The directed source-center addition is now frozen as submission02 and under\ntwo fresh reviews.','The directed source-center addition is frozen as submission02. Both fresh\nreviews returned and its one actual service call returned correct with no gaps.');
replace('DEPENDENCY_SCOPE.md','and final evidence will be recorded in EVIDENCE_STATUS/REVIEW_COVERAGE.','and final evidence are recorded in EVIDENCE_STATUS/REVIEW_COVERAGE.');
const req=path.join(base,'REQUEST_RECORD.md');let txt=fs.readFileSync(req,'utf8');txt=txt.replace('# Actual owned request ledger','# Actual owned request ledger\n\nFINAL STATE: three authors and two reviewers returned/closed, one actual verifier\nrequest returned correct, owned pending0. Earlier checkpoint paragraphs below\nare chronological records; the final returned-evidence section controls.');fs.writeFileSync(req,txt);
fs.appendFileSync(path.join(base,'COMPUTATION_ACCOUNT.md'),'\nFinal bookkeeping: one PowerShell rg command used unsupported brace-list syntax\nand failed before running rg (ParserError); subsequent checks use an ordinary\ndirectory/glob form. No mathematical computation or source mutation occurred.\nR1 execution/streams and the exact R2 reproduction record/output now also have\nexplicit .txt aliases; bindings distinguish byte-copy files from decoded exact\nJSON output-field extraction. Raw proof-read corpora remain LOCAL_ONLY.\n');
console.log(JSON.stringify({additional_aliases:aliases.length,math_scope:'Exact reproduction and actual verifier returns only',frozen_math_changed:false},null,2));
