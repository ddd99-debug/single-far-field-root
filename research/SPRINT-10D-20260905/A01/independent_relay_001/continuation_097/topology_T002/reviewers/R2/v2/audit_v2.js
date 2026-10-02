'use strict';
// R2 addendum audit: packet reads only; writes confined to this new v2 directory.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict'),cp=require('node:child_process');
const own=__dirname,r2=path.dirname(own),base=path.resolve(r2,'../../evidence');
const old=path.join(base,'submission01_shifted'),fresh=path.join(base,'submission02_shifted');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const reads=[];
function get(root,rel,label){const absolute=path.resolve(root,rel);assert(absolute.startsWith(root+path.sep));const b=fs.readFileSync(absolute);reads.push({root:label,path:rel,bytes:b.length,sha256:sha(b)});return b;}
function inventory(root,prefix=''){let out=[];for(const d of fs.readdirSync(path.join(root,prefix),{withFileTypes:true})){const rel=prefix?prefix+'/'+d.name:d.name;if(d.isDirectory())out.push(...inventory(root,rel));else{assert(d.isFile());out.push(rel);}}return out.sort();}
const oldFiles=inventory(old),newFiles=inventory(fresh);
const oldMap=new Map(oldFiles.map(f=>[f,get(old,f,'submission01_shifted')]));
const newMap=new Map(newFiles.map(f=>[f,get(fresh,f,'submission02_shifted')]));
const changed=oldFiles.filter(f=>newMap.has(f)&&!oldMap.get(f).equals(newMap.get(f)));
const added=newFiles.filter(f=>!oldMap.has(f)),removed=oldFiles.filter(f=>!newMap.has(f));
assert.deepEqual(changed,['BINDING.json','CHECKSUMS.sha256','PROOF.md','REQUEST.json','STATEMENT.md']);
assert.deepEqual(added,['REPAIR_DIFF.json','REPAIR_DIFF.md']);assert.deepEqual(removed,[]);
const exact={
 'STATEMENT.md':'b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d',
 'PROOF.md':'e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841',
 'REQUEST.json':'c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049'};
for(const[f,h]of Object.entries(exact))assert.equal(sha(newMap.get(f)),h);
for(const map of [oldMap,newMap]){const bind=JSON.parse(map.get('BINDING.json'));for(const f of bind.files){const b=map.get(f.path);assert(b,'missing binding input '+f.path);assert.equal(b.length,f.bytes);assert.equal(sha(b),f.sha256);}for(const line of map.get('CHECKSUMS.sha256').toString().trim().split(/\r?\n/)){const m=line.match(/^([a-fA-F0-9]{64})\s+(.+)$/);assert(m);const rel=m[2].replace(/^\*/, '').replaceAll('\\','/');assert(map.has(rel),'checksum path '+rel);assert.equal(sha(map.get(rel)),m[1].toLowerCase());}}
const diff=JSON.parse(newMap.get('REPAIR_DIFF.json')),diffMd=newMap.get('REPAIR_DIFF.md').toString();
assert.equal(diff.edits.length,5);
const substitutions=[];
for(const file of ['STATEMENT.md','PROOF.md']){
 let rebuilt=oldMap.get(file).toString();
 for(const edit of diff.edits.filter(e=>e.file===file)){
   const occurrences=rebuilt.split(edit.before).length-1;assert.equal(occurrences,1,'nonunique replacement');
   const at=rebuilt.indexOf(edit.before);
   substitutions.push({file,occurrences,byte_offset_in_current_before:Buffer.byteLength(rebuilt.slice(0,at)),before_bytes:Buffer.byteLength(edit.before),after_bytes:Buffer.byteLength(edit.after),before:edit.before,after:edit.after});
   rebuilt=rebuilt.replace(edit.before,edit.after);
   assert(diffMd.includes('> '+edit.before),'markdown diff before missing');assert(diffMd.includes('> '+edit.after),'markdown diff after missing');
 }
 assert(Buffer.from(rebuilt).equals(newMap.get(file)),'undeclared bytes in '+file);
 assert(!rebuilt.includes('meet only'),'stale material-only intersection clause in active '+file);
}
for(const row of diff.changed){assert.equal(oldMap.get(row.path).length,row.old_bytes);assert.equal(newMap.get(row.path).length,row.new_bytes);assert.equal(sha(oldMap.get(row.path)),row.old_sha256);assert.equal(sha(newMap.get(row.path)),row.new_sha256);}
const oldReq=JSON.parse(oldMap.get('REQUEST.json')),newReq=JSON.parse(newMap.get('REQUEST.json'));
for(const[map,req]of[[oldMap,oldReq],[newMap,newReq]]){assert(Buffer.from(req.statement).equals(map.get('STATEMENT.md')));assert(Buffer.from(req.proof).equals(map.get('PROOF.md')));}
let reqRebuilt=oldMap.get('REQUEST.json').toString();
for(const key of ['statement','proof']){const from=JSON.stringify(oldReq[key]),to=JSON.stringify(newReq[key]);assert.equal(reqRebuilt.split(from).length-1,1);reqRebuilt=reqRebuilt.replace(from,to);}
assert(Buffer.from(reqRebuilt).equals(newMap.get('REQUEST.json')),'request altered outside statement/proof strings');
const statement=newMap.get('STATEMENT.md').toString(),proof=newMap.get('PROOF.md').toString(),oldProof=oldMap.get('PROOF.md').toString();
const mainTail=proof.split('# Main submitted scoped theorem')[1];assert(mainTail);
const inProof=mainTail.split('## statement')[1].split('## proof')[0].trim();assert.equal(inProof,statement.trim());
function between(text,start,end){assert(text.includes(start)&&text.includes(end));return text.split(start)[1].split(end)[0].trim();}
const lemmaStart='## Lemma 1: finite boundary vanishing order, with a direct proof';
assert.equal(between(proof,lemmaStart,'# Geometric and physical lemmas for the new family'),between(newMap.get('C033_COMPLETE_SOURCE.md').toString(),lemmaStart,'## Lemma A:'));
const unchangedParts=[
 ['geometry_proof',between(oldProof,'# Lemma R1: actual controlled geometry and topology','# Lemma R2:').split('## proof')[1],between(proof,'# Lemma R1: actual controlled geometry and topology','# Lemma R2:').split('## proof')[1]],
 ['R2_R3_R4_and_five_jet_corollary',between(oldProof,'# Lemma R2: actual equality gives even nonzero seam jets','# Complete generalized jet derivation and algebraic degree certificate'),between(proof,'# Lemma R2: actual equality gives even nonzero seam jets','# Complete generalized jet derivation and algebraic degree certificate')],
 ['complete_jet_matching_code_raw_outputs',between(oldProof,'# Complete generalized jet derivation and algebraic degree certificate','# Main submitted scoped theorem'),between(proof,'# Complete generalized jet derivation and algebraic degree certificate','# Main submitted scoped theorem')]
].map(([section,before,after])=>{assert.equal(before,after);return{section,bytes:Buffer.byteLength(after),sha256:sha(Buffer.from(after)),unchanged:true};});
// Preserve and verify every original R2-bound artifact, including the original binding/checksum files.
const priorBindingBytes=get(r2,'BINDING.json','R2_original'),priorChecks=get(r2,'CHECKSUMS.sha256','R2_original');
assert.equal(sha(priorBindingBytes),'6d0c6cf11db41acc9caf2d8169b7ecba864e9753e3cf93302000ece5ec3e17a8');
assert.equal(sha(priorChecks),'f981ff0e20e202ab22f98a7367c69f56c76661aacf75bbdd005fca7dfc4c6b51');
const priorBinding=JSON.parse(priorBindingBytes),priorMap=new Map();
for(const f of priorBinding.files){const b=get(r2,f.path,'R2_original');assert.equal(b.length,f.bytes);assert.equal(sha(b),f.sha256);priorMap.set(f.path,b);}
const began=new Date().toISOString();
const run=cp.spawnSync(process.execPath,[path.join(r2,'independent_reconstruction.js')],{cwd:own,encoding:null,timeout:60000,maxBuffer:16*1024*1024});
fs.writeFileSync(path.join(own,'independent_reconstruction_v2.stdout.json'),run.stdout||Buffer.alloc(0));fs.writeFileSync(path.join(own,'independent_reconstruction_v2.stderr.txt'),run.stderr||Buffer.alloc(0));
assert.equal(run.status,0);assert(!run.error);assert(run.stdout.equals(priorMap.get('independent_reconstruction.stdout.json')),'independent exact reconstruction changed');
const result=JSON.parse(run.stdout);assert.equal(result.universal_identity_difference,'0');assert.equal(result.Q_cleared_n_degree,4);assert.equal(result.all_assertions_pass,true);
for(const[f,b]of priorMap)assert(fs.readFileSync(path.join(r2,f)).equals(b),'old artifact modified');assert(fs.readFileSync(path.join(r2,'BINDING.json')).equals(priorBindingBytes));assert(fs.readFileSync(path.join(r2,'CHECKSUMS.sha256')).equals(priorChecks));
const log={started_at_utc:began,finished_at_utc:new Date().toISOString(),node_version:process.version,packet_inventory:{changed,added,removed,unchanged:oldFiles.filter(f=>newMap.has(f)&&oldMap.get(f).equals(newMap.get(f)))},all_bindings_and_checksums_match:true,exact_core_hashes:exact,substitutions,complete_diff_verified:true,request_rebuilt_by_only_two_string_replacements:true,final_theorem_statement_matches:true,C033_source_and_entire_finite_order_lemma_unchanged:true,unchanged_parts:unchangedParts,independent_reconstruction:{command:[process.execPath,path.join(r2,'independent_reconstruction.js')],exit_code:run.status,stdout_sha256:sha(run.stdout),stderr_sha256:sha(run.stderr),byte_identical_to_prior:true,universal_difference:result.universal_identity_difference,cleared_degree:result.Q_cleared_n_degree},prior_R2_files_unchanged:true,metadata_exposure:'Required repair files disclose original reviewer disposition labels. No other reviewer report/directory was consulted; labels are excluded from evidence. Original R2 reconstruction predated disclosure.',verifier_called:false,pending_owned_requests:[]};
fs.writeFileSync(path.join(own,'READ_HASHES_V2.json'),JSON.stringify({files:reads},null,2)+'\n');
fs.writeFileSync(path.join(own,'AUDIT_LOG_V2.json'),JSON.stringify(log,null,2)+'\n');
console.log(JSON.stringify({read_records:reads.length,changed,added,complete_diff_verified:true,independent_difference:result.universal_identity_difference,cleared_degree:result.Q_cleared_n_degree,prior_R2_files_unchanged:true},null,2));
