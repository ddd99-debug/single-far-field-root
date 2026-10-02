'use strict';
// R2 complete byte audit of submission02. Reads only the two permitted packets and R2.
// This does not execute certificate code or a verifier. Outputs are exclusive-create.
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const R2=path.resolve(__dirname,'..'),T003=path.resolve(R2,'../..');
const oldDir=path.join(T003,'submission01_equator'),newDir=path.join(T003,'submission02_equator');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const rd=(dir,p)=>fs.readFileSync(path.join(dir,p));
const output=(p,b)=>fs.writeFileSync(path.join(__dirname,p),b,{flag:'wx'});
const json=(p,o)=>output(p,JSON.stringify(o,null,2)+'\n');
function inventory(dir,rel=''){
 let out=[];for(const d of fs.readdirSync(path.join(dir,rel),{withFileTypes:true}).sort((a,b)=>a.name.localeCompare(b.name))){
  const p=rel?rel+'/'+d.name:d.name;assert(!d.isSymbolicLink(),'no source symlinks');
  if(d.isDirectory())out.push(...inventory(dir,p));else {assert(d.isFile());const b=rd(dir,p);out.push({path:p,bytes:b.length,sha256:sha(b)});}
 }return out;
}
const expectedS='ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d';
const expectedOld='c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981';
const expectedNew='f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2';
const oldProof=rd(oldDir,'PROOF.md'),newProof=rd(newDir,'PROOF.md'),statement=rd(newDir,'STATEMENT.md');
assert.strictEqual(sha(statement),expectedS);assert.strictEqual(sha(oldProof),expectedOld);assert.strictEqual(sha(newProof),expectedNew);
assert(statement.equals(rd(oldDir,'STATEMENT.md')));
const revisionBytes=rd(newDir,'REVISION_DIFF.json'),revision=JSON.parse(revisionBytes);
assert.deepStrictEqual(Object.keys(revision).sort(),['revision_utc','predecessor','reason','statement_unchanged',
 'mathematical_hypotheses_claim_lemmas_and_executable_unchanged','old_statement_sha256','new_statement_sha256',
 'old_proof_sha256','new_proof_sha256','edits','acceptance'].sort());
assert.strictEqual(revision.edits.length,4);
assert.strictEqual(revision.old_statement_sha256,expectedS);assert.strictEqual(revision.new_statement_sha256,expectedS);
assert.strictEqual(revision.old_proof_sha256,expectedOld);assert.strictEqual(revision.new_proof_sha256,expectedNew);
const textOld=oldProof.toString('utf8'),textNew=newProof.toString('utf8');
assert(Buffer.from(textOld).equals(oldProof)&&Buffer.from(textNew).equals(newProof),'UTF-8 roundtrip');
const names=['equator_certificate.cjs','check_coverage.cjs'];
const sourceOld='The exact NIST pages and equation TeX are downloaded in the pinned primary-source extracts under `sources/`.';
const sourceNew='The supplied primary-source files are four NIST equation TeX extracts in `sources/`. The complete formulas and conventions actually used are printed and derived here. Downloaded HTML pages remain separate stage provenance; they are not asserted to be present in this frozen packet.';
// Build a complete independent whitelist rather than trusting the declared diff.
const allowed=[['`BYTE_BINDING.json`','`BINDING.json`'],[sourceOld,sourceNew]];
for(const name of names){const code=rd(oldDir,'code/'+name).toString('utf8');
 allowed.push([code+'\n```',code+'```']);
}
let current=textOld;const changes=[];
for(let i=0;i<4;i++){
 const e=revision.edits[i],[before,after]=allowed[i];
 assert.deepStrictEqual(Object.keys(e).sort(),['label','position_at_application','old_text','new_text'].sort());
 assert.strictEqual(e.old_text,before);assert.strictEqual(e.new_text,after);
 const position=current.indexOf(before);assert(position>=0);assert.strictEqual(current.lastIndexOf(before),position,'unique change site');
 assert.strictEqual(position,e.position_at_application);
 const beforeSHA=sha(Buffer.from(current));
 current=current.slice(0,position)+after+current.slice(position+before.length);
 changes.push({index:i+1,label:e.label,utf16_position_at_application:position,
  old_chars:before.length,new_chars:after.length,old_bytes:Buffer.byteLength(before),new_bytes:Buffer.byteLength(after),
  old_text_sha256:sha(Buffer.from(before)),new_text_sha256:sha(Buffer.from(after)),
  intermediate_input_sha256:beforeSHA,intermediate_output_sha256:sha(Buffer.from(current)),
  change:i<2?{old_text:before,new_text:after}:{only_change:'remove exactly one LF immediately before closing code fence',source:names[i-2]}});
}
assert(Buffer.from(current).equals(newProof),'whitelisted changes reconstruct ALL new proof bytes');
// Inverse reconstruction makes absence of any extra change explicit as well.
for(let i=3;i>=0;i--){const [before,after]=allowed[i];const at=current.indexOf(after);assert(at>=0&&at===current.lastIndexOf(after));
 current=current.slice(0,at)+before+current.slice(at+after.length);}
assert(Buffer.from(current).equals(oldProof));
const payloads=[...textNew.matchAll(/```javascript\n([\s\S]*?)```/g)].map(m=>Buffer.from(m[1]));
assert.strictEqual(payloads.length,2);
const fenceChecks=names.map((name,i)=>{const b=rd(newDir,'code/'+name);assert(b.equals(rd(oldDir,'code/'+name)));
 assert(payloads[i].equals(b),'exact bytes, no newline normalization or trimming');
 return {path:'code/'+name,bytes:b.length,sha256:sha(b),fence_payload_sha256:sha(payloads[i]),exact_equal:true};});
const marker='### Statement\n\n',start=textNew.indexOf(marker);assert(start>=0&&start===textNew.lastIndexOf(marker));
const embedded=textNew.slice(start+marker.length).split('\n### Proof')[0];
assert(embedded.startsWith(statement.toString()));
const suffix=embedded.slice(statement.toString().length);assert(/^\n*$/.test(suffix));
const oldInv=inventory(oldDir),newInv=inventory(newDir),oldMap=new Map(oldInv.map(e=>[e.path,e])),newMap=new Map(newInv.map(e=>[e.path,e]));
const comparison=oldInv.map(e=>{const n=newMap.get(e.path);assert(n,'no removal');return {path:e.path,old_bytes:e.bytes,new_bytes:n.bytes,
 old_sha256:e.sha256,new_sha256:n.sha256,byte_identical:rd(oldDir,e.path).equals(rd(newDir,e.path))};});
const changed=comparison.filter(e=>!e.byte_identical).map(e=>e.path).sort();
assert.deepStrictEqual(changed,['BINDING.json','CHECKSUMS.sha256','PROOF.md']);
const added=newInv.filter(e=>!oldMap.has(e.path));assert.deepStrictEqual(added.map(e=>e.path),['REVISION_DIFF.json']);
const bindingChecks=[],checksumChecks=[];
for(const [label,dir] of [['submission01',oldDir],['submission02',newDir]]){
 const bind=JSON.parse(rd(dir,'BINDING.json'));
 for(const e of bind.files){const b=rd(dir,e.path);assert.strictEqual(b.length,e.bytes);assert.strictEqual(sha(b),e.sha256);}
 const rows=rd(dir,'CHECKSUMS.sha256').toString().trim().split(/\r?\n/).map(s=>s.split(/  /));
 for(const [h,p] of rows)assert.strictEqual(sha(rd(dir,p)),h);
 assert.deepStrictEqual(rows.map(x=>x[1]).sort(),bind.files.map(x=>x.path).sort());
 bindingChecks.push({packet:label,files_verified:bind.files.length});checksumChecks.push({packet:label,rows_verified:rows.length});
}
const oldBinding=JSON.parse(rd(oldDir,'BINDING.json')),newBinding=JSON.parse(rd(newDir,'BINDING.json'));
const topDiff=[];for(const key of [...new Set([...Object.keys(oldBinding),...Object.keys(newBinding)])].sort()){
 if(key==='files')continue;if(JSON.stringify(oldBinding[key])!==JSON.stringify(newBinding[key]))
 topDiff.push({key,old:Object.hasOwn(oldBinding,key)?oldBinding[key]:null,new:Object.hasOwn(newBinding,key)?newBinding[key]:null});}
const oldFiles=new Map(oldBinding.files.map(e=>[e.path,e]));
const bindingFileDiff=newBinding.files.filter(e=>JSON.stringify(e)!==JSON.stringify(oldFiles.get(e.path)));
assert.deepStrictEqual(bindingFileDiff.map(e=>e.path).sort(),['PROOF.md','REVISION_DIFF.json']);
// Preserve and rebind original reviewer evidence, including old checksums themselves.
const oldR2Checks=rd(R2,'CHECKSUMS.sha256');
assert.strictEqual(sha(oldR2Checks),'40563beba8abddc7300a2510230912f1867ad648e7b6bce3b480bd5fa2a2c404');
const originalEvidence=[];
for(const row of oldR2Checks.toString().trim().split('\n')){const [h,p]=row.split('  ');const b=rd(R2,p);assert.strictEqual(sha(b),h);originalEvidence.push({path:p,bytes:b.length,sha256:h});}
assert.strictEqual(originalEvidence.length,59);
assert.strictEqual(sha(rd(R2,'REVIEW.md')),'5dcf6d20132377fb64f0de2bc71d96a7f7edf0fe335c0ef7fa8b93a64999d496');
const originalLog=Buffer.concat([rd(newDir,'certificates/equator_certificate_v3.part001.txt'),rd(newDir,'certificates/equator_certificate_v3.part002.txt')]);
assert.strictEqual(originalLog.length,1101447);assert.strictEqual(sha(originalLog),'d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145');
assert(originalLog.equals(rd(R2,'reproduction_01/raw/original_reassembled.jsonl')));
const result={utc:new Date().toISOString(),role:'R2',continuation_of_same_reviewer:true,
 statement_sha256:expectedS,old_proof_sha256:expectedOld,proof_sha256:expectedNew,
 revision_diff_sha256:sha(revisionBytes),revision_diff_bytes:revisionBytes.length,
 complete_revision_fields_read:Object.keys(revision),complete_edits:changes,
 exact_whitelist_forward_and_inverse_reconstruction:true,code_fences:fenceChecks,
 embedded_statement_exact_original_bytes:true,extra_separator_lf_count:suffix.length,
 packet_comparison:comparison,added_files:added,removed_files:[],old_inventory:oldInv,new_inventory:newInv,
 changed_binding_top_level_fields:topDiff,changed_binding_file_records:bindingFileDiff,
 packet_binding_checks:bindingChecks,packet_checksum_checks:checksumChecks,
 unchanged_mathematical_supporting_files:comparison.filter(e=>e.byte_identical).length,
 original_reviewer_evidence_verified:originalEvidence,
 original_R2_checksums_sha256:sha(oldR2Checks),original_mathematical_log_sha256:sha(originalLog),
 arithmetic_rerun:false,reason_no_rerun:'All executable and certificate bytes identical; no new numerical or mathematical concern.',
 new_unsupported_mathematical_line:null,new_carrying_mathematics:[],
 provenance_boundary:'Separate HTML stage provenance is outside scope and is not authenticated or used as a premise.'};
json('DIFF_EVIDENCE.json',result);
output('COMPLETE_EDIT_SUMMARY.txt',changes.map(e=>JSON.stringify(e,null,2)).join('\n\n')+'\n');
console.log(JSON.stringify({complete_byte_audit:'completed',changed_files:changed,added_files:added.map(e=>e.path),
 unchanged_files:result.unchanged_mathematical_supporting_files,proof_bytes:newProof.length,
 exact_edits:changes.length,exact_fences:fenceChecks,prior_evidence_verified:59,
 statement_sha256:expectedS,proof_sha256:expectedNew,evidence_sha256:sha(rd(__dirname,'DIFF_EVIDENCE.json'))}));
