'use strict';
// Local, non-model artifact finalization only. Never edits frozen packets.
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert');
const dir=__dirname,workspace=path.resolve(dir,'../..');
const bytes=p=>fs.readFileSync(p),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const json=p=>JSON.parse(bytes(p).toString('utf8').replace(/^\uFEFF/,''));
const now=new Date().toISOString();
const ready=json(path.join(dir,'REVIEW_READY.json'));
const packetCheck=ready.files.map(f=>{const b=bytes(path.join(workspace,f.path));assert.equal(b.length,f.bytes);assert.equal(sha(b),f.sha256);return {...f,unchanged:true};});
const sources=[];
for(const suffix of ['001','002','003','004']){
 const bindingPath=path.join(workspace,'data/c136.refs/SOURCE_BINDINGS_'+suffix+'.json');
 const binding=json(bindingPath);
 for(const f of binding.files){
  const rel=f.local||f.local_path;
  // Baseline records may use a workspace-relative path; later bindings use ref-relative paths.
  let p=path.join(workspace,'data/c136.refs',rel);
  if(!fs.existsSync(p))p=path.join(workspace,rel);
  const b=bytes(p);assert.equal(b.length,f.bytes);assert.equal(sha(b),f.sha256.toLowerCase());
  sources.push({path:path.relative(workspace,p).replaceAll('\\','/'),bytes:b.length,sha256:sha(b),binding:'SOURCE_BINDINGS_'+suffix+'.json'});
 }
}
assert.equal(sources.length,28);
const proof=bytes(path.join(dir,'PROOF.md'));
const text=proof.toString('utf8');
const task=bytes(path.join(workspace,'data/c136.md')).toString('utf8').replaceAll('\r\n','\n');
const original=task.split('## 3. 原物理输入与唯一主命题\n\n')[1].split('\n先依据')[0].trim();
const target=text.replaceAll('\r\n','\n').split('## 9. Original general target — not proved\n\n### statement\n\n')[1].split('\n### proof status')[0].trim();
assert.equal(target,original,'Original mathematical target must be byte-equal after line-ending normalization');
fs.writeFileSync(path.join(dir,'blueprint.md'),proof);
assert(!fs.existsSync(path.join(dir,'blueprint_verified.md')));
const state=json(path.join(dir,'STATE_DELTA.json'));
state.author_checkpoint_utc=now;
state.registered_T0_utc='2026-10-14T20:01:22.8997734Z';
state.author_first_observed_utc='2026-10-14T20:04:21Z';
state.elapsed_since_registered_T0_seconds=(Date.parse(now)-Date.parse(state.registered_T0_utc))/1000;
state.research_cutoff_utc='2026-10-14T23:06:22.899773Z';
state.hard_end_utc='2026-10-14T23:56:22.899773Z';
state.author_status='SAFE_CHECKPOINT_READY';
state.outer_lifecycle_status='NOT_MODIFIED_BY_AUTHOR';
state.pending_author_verification_requests=0;
state.dependency_request_001_status='ANSWERED_FOR_EXACT_SCOPE_COMPARISON';
state.new_general_N_input_available=false;
fs.writeFileSync(path.join(dir,'STATE_DELTA.json'),JSON.stringify(state,null,2)+'\n');
const check={checked_utc:now,packet_files:packetCheck,source_records_checked:sources.length,original_target_exact_after_newline_normalization:true,blueprint_is_identical_generated_copy:true,general_target_verdict:'CHECKPOINT',T_N:'OPEN',CB:'OPEN',author_followthrough:'8A-8D AUTHOR_RESEARCH only',native_verdict_scope:'immutable packet001 A-C only',native_review_check:'REVIEW_CHECK_001.json',new_math_verification:false,lean_run:false,canonical_edits:false};
fs.writeFileSync(path.join(dir,'FINAL_AUTHOR_CHECK.json'),JSON.stringify(check,null,2)+'\n');
fs.appendFileSync(path.join(dir,'RESEARCH_LOG.jsonl'),JSON.stringify({at:now,type:'safe_checkpoint',reason:'no concrete new source constraint beyond the unpaid 8C framework',first_open:'exclude PROOF 8A.9 for arbitrary original nested pairs',T_N:'OPEN',CB:'OPEN',lifecycle_owner:'outer_coordinator'})+'\n');
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);}
const files=walk(dir).filter(p=>!['CHECKSUMS.sha256','RESULTS_INDEX.json'].includes(path.basename(p))).sort().map(p=>{const b=bytes(p),rel=path.relative(dir,p).replaceAll('\\','/');let role='AUTHOR_OR_OPERATIONAL_RECORD';if(rel.startsWith('review_001/')||rel.includes('PACKET_001')||rel==='REVIEW_READY.json')role='FROZEN_PACKET_OR_ACTUAL_REVIEW_EVIDENCE';if(rel==='PROOF.md'||rel==='blueprint.md')role='MAIN_MANUSCRIPT_MIXED_SCOPES_EXPLICIT';if(rel.startsWith('EXACT_')||rel.endsWith('.cjs'))role='REPRODUCTION_OR_EXACT_DIAGNOSTIC';return {path:'results/c136/'+rel,bytes:b.length,sha256:sha(b),role};});
const index={created_utc:now,verdict:'CHECKPOINT',T_N:'OPEN',CB:'OPEN',manifest_exclusions:['RESULTS_INDEX.json itself','CHECKSUMS.sha256 itself'],scope:'All result files present at checkpoint; source input files separately inventoried',files,sources};
fs.writeFileSync(path.join(dir,'RESULTS_INDEX.json'),JSON.stringify(index,null,2)+'\n');
const sums=walk(dir).filter(p=>path.basename(p)!=='CHECKSUMS.sha256').sort().map(p=>sha(bytes(p))+'  '+path.relative(dir,p).replaceAll('\\','/'));
fs.writeFileSync(path.join(dir,'CHECKSUMS.sha256'),sums.join('\n')+'\n');
process.stdout.write(JSON.stringify({checkpoint_utc:now,result_files:files.length,source_files:sources.length,checksummed_files:sums.length,packet_unchanged:true,target_exact:true,verdict:'CHECKPOINT'},null,2)+'\n');
