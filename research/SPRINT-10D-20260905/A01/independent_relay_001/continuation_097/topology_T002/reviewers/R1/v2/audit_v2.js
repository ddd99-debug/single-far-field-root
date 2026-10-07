'use strict';
// NONAUTHOR R1: inspect both complete packets and own prior artifacts only.
// Edits below are explicit reviewer expectations, not instructions executed from input.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),cp=require('node:child_process'),assert=require('node:assert/strict');
const out=__dirname,r1=path.resolve(out,'..'),base=path.resolve(out,'../../../evidence');
const p1=path.join(base,'submission01_shifted'),p2=path.join(base,'submission02_shifted');
const readLog=new Map();
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function read(root,name,category){const full=path.resolve(root,name);assert(full.startsWith(root+path.sep));const b=fs.readFileSync(full);readLog.set(category+'/'+name,{category,path:name,bytes:b.length,sha256:hash(b)});return b;}
const text=(root,name,cat)=>read(root,name,cat).toString('utf8');
function inventory(root,dir=''){let out=[];for(const e of fs.readdirSync(path.join(root,dir),{withFileTypes:true})){const name=dir?dir+'/'+e.name:e.name;if(e.isDirectory())out.push(...inventory(root,name));else if(e.isFile())out.push(name);else throw Error('unexpected entry');}return out.sort();}
const files1=inventory(p1),files2=inventory(p2);const map1={},map2={};
for(const name of files1)map1[name]=read(p1,name,'submission01_shifted');
for(const name of files2)map2[name]=read(p2,name,'submission02_shifted');
const mainHashes={
 'STATEMENT.md':'b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d',
 'PROOF.md':'e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841',
 'REQUEST.json':'c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049'};
for(const[name,h]of Object.entries(mainHashes))assert.equal(hash(map2[name]),h);
for(const [packet,m]of [['v1',map1],['v2',map2]]){
 const binding=JSON.parse(m['BINDING.json']);for(const e of binding.files){assert.equal(hash(m[e.path]),e.sha256);assert.equal(m[e.path].length,e.bytes);}
 const checks=m['CHECKSUMS.sha256'].toString('utf8').replace(/^\uFEFF/,'').trim().split(/\r?\n/);
 for(const row of checks){const match=row.match(/^([0-9a-f]{64})\s+(.+)$/i);assert(match,`${packet}: checksum format`);const name=match[2].replace(/\\/g,'/');assert(m[name],`${packet}: file missing`);assert.equal(hash(m[name]),match[1].toLowerCase());}
}
const changes=files1.filter(n=>map2[n]&&!map1[n].equals(map2[n]));
const additions=files2.filter(n=>!map1[n]),deletions=files1.filter(n=>!map2[n]);
assert.deepEqual(changes.sort(),['BINDING.json','CHECKSUMS.sha256','PROOF.md','REQUEST.json','STATEMENT.md']);
assert.deepEqual(additions.sort(),['REPAIR_DIFF.json','REPAIR_DIFF.md']);assert.deepEqual(deletions,[]);
const oldCircle='They are nonnested, have no common relatively open wall, and meet only on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2.';
const newCircle='They are nonnested and have no common relatively open wall. Their boundaries intersect exactly on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2. The materials themselves overlap and both contain the open ball B_(47a/160)(0).';
const edits=[
 {file:'STATEMENT.md',before:oldCircle,after:newCircle},
 {file:'PROOF.md',before:oldCircle,after:newCircle},
 {file:'PROOF.md',before:'the two materials in STATEMENT.md are legal nonnested SC and CB, have connected common fluid, and meet only on the stated right-angle circle.',after:'the two materials in STATEMENT.md are legal nonnested SC and CB and have connected common fluid. Their boundaries intersect exactly on the stated right-angle circle; both materials contain the open ball B_(47a/160)(0).'},
 {file:'PROOF.md',before:'The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness.',after:'The coefficient of exp(ikr)/r is (-i)^(l+1)a_lm/k in every mode; under the present convention s=exp(ikr)f/(4pi r)+O(r^-2), the corresponding coefficient of f is 4pi*(-i)^(l+1)a_lm/k. Thus zero far field forces all a_lm=0 by spherical harmonic completeness.'},
 {file:'PROOF.md',before:'The following source extract includes the exact finite-order statement and full signed-frequency proof, plus its elementary PDE context.',after:'The following source extract includes the exact finite-order statement and full signed-frequency proof, plus its elementary PDE context. Only the PDE-context far-field normalization sentence has been restated to make the present 4pi convention explicit; the complete original source is retained unchanged in C033_COMPLETE_SOURCE.md.'}
];
const repaired={},replacementLocations=[];
for(const file of ['STATEMENT.md','PROOF.md'])repaired[file]=map1[file].toString('utf8');
for(const edit of edits){assert.equal(repaired[edit.file].split(edit.before).length-1,1);const oldText=map1[edit.file].toString('utf8');replacementLocations.push({...edit,old_line:oldText.slice(0,oldText.indexOf(edit.before)).split('\n').length,new_line:map2[edit.file].toString('utf8').slice(0,map2[edit.file].toString('utf8').indexOf(edit.after)).split('\n').length});repaired[edit.file]=repaired[edit.file].replace(edit.before,edit.after);}
for(const file of ['STATEMENT.md','PROOF.md'])assert(Buffer.from(repaired[file],'utf8').equals(map2[file]),`${file}: unaccounted byte change`);
const diff=JSON.parse(map2['REPAIR_DIFF.json']);assert.deepEqual(diff.edits,edits);
for(const e of diff.changed){assert.equal(hash(map1[e.path]),e.old_sha256);assert.equal(hash(map2[e.path]),e.new_sha256);assert.equal(map1[e.path].length,e.old_bytes);assert.equal(map2[e.path].length,e.new_bytes);}
// The required Markdown diff carries unsolicited reviewer-status metadata. Do not print it.
// Compare only its complete quoted before/after mathematical spans with explicit expectations.
const md=map2['REPAIR_DIFF.md'].toString('utf8');
const quoted=md.split(/\r?\n/).filter(l=>l.startsWith('> ')).map(l=>l.slice(2));assert.deepEqual(quoted,edits.flatMap(e=>[e.before,e.after]));
const request=JSON.parse(map2['REQUEST.json']);assert.deepEqual(Object.keys(request).sort(),['proof','statement']);assert.equal(request.statement,map2['STATEMENT.md'].toString('utf8'));assert.equal(request.proof,map2['PROOF.md'].toString('utf8'));
const proof=request.proof;
const mainStart=proof.indexOf('# Main submitted scoped theorem');assert(mainStart>=0);const statementStart=proof.indexOf('## statement',mainStart)+'## statement'.length,statementEnd=proof.indexOf('## proof',statementStart);
assert.equal(proof.slice(statementStart,statementEnd).trim(),request.statement.trim());
assert(!proof.includes('and meet only on'));assert(!request.statement.includes('meet only'));
const sections=[
 ['finite_order_lemma','## Carrying finite-order lemma, reproduced in full','# Geometric and physical lemmas for the new family'],
 ['R2_through_matching','# Lemma R2: actual equality gives even nonzero seam jets','# Exact computation source and raw outputs'],
 ['all_exact_code_outputs','# Exact computation source and raw outputs','# Main submitted scoped theorem']
];
const sectionBindings=sections.map(([name,start,end])=>{const take=b=>{const s=b.toString('utf8');let i=s.indexOf(start),j=s.indexOf(end,i);assert(i>=0&&j>i);return Buffer.from(s.slice(i,j),'utf8');};const a=take(map1['PROOF.md']),b=take(map2['PROOF.md']);assert(a.equals(b));return {name,bytes:b.length,sha256:hash(b),full_bytes_equal:true};});
// Preserve and verify own original report and byte bindings; never rewrite them.
const originalHashes={'REVIEW.md':'0e989c78d94530f938ec8eb2928af9a69eae552ca8be0ca472443c995458c009','BINDING.json':'bf217a551edb8c7b7b7d0fe784c76c58fc5e72a9764db2000f795eec394eac64','CHECKSUMS.sha256':'b37a637c822d8b9f00b83b9d81a6843f18a4bf10c3dd6bcd421a07aa128bd1c3'};
for(const[name,h]of Object.entries(originalHashes))assert.equal(hash(read(r1,name,'R1_original')),h);
const ownBinding=JSON.parse(text(r1,'BINDING.json','R1_original').replace(/^\uFEFF/,''));
for(const e of ownBinding.files){const b=read(r1,e.path,'R1_original');assert.equal(hash(b),e.sha256);assert.equal(b.length,e.bytes);}
// Reuse own independent algorithm unchanged, record a new run and compare exact parsed results.
const run=cp.spawnSync(process.execPath,[path.join(r1,'reconstruct.js')],{cwd:out,encoding:'utf8',timeout:30000});
fs.writeFileSync(path.join(out,'reconstruct_v2.stdout.json'),run.stdout||'');fs.writeFileSync(path.join(out,'reconstruct_v2.stderr.txt'),run.stderr||'');assert.equal(run.status,0);assert.equal(run.stderr,'');
const reconstructed=JSON.parse(run.stdout),prior=JSON.parse(text(r1,'reconstruct.stdout.json','R1_original'));assert.deepEqual(reconstructed,prior);assert.equal(reconstructed.all_N_identity_difference,'0');assert.equal(reconstructed.cleared_residual_degree,4);
const report={role:'NONAUTHOR_R1',packet:'submission02_shifted',supplied_hashes_match:true,changed_files:changes,added_files:additions,deleted_files:deletions,all_remaining_payload_files_byte_identical:true,exact_replacements:replacementLocations,independent_replacement_replay_reproduces_full_statement_and_proof_bytes:true,repair_json_matches_independent_replacements:true,repair_md_all_quoted_changes_match:true,request_bound_to_complete_revised_text:true,main_theorem_statement_equals_complete_revised_statement:true,unchanged_proof_sections:sectionBindings,own_original_artifacts_unchanged:true,independent_reconstruction:{source_sha256:hash(read(r1,'reconstruct.js','R1_original')),exit_status:run.status,stderr_empty:true,output_equals_prior_own_exact_reconstruction:true,all_N_identity_difference:reconstructed.all_N_identity_difference,cleared_residual_degree:reconstructed.cleared_residual_degree},metadata_exposure:'The required complete REPAIR_DIFF.md incidentally disclosed another reviewer disposition. No other report/directory read; no label used as mathematical evidence; no claim of blindness to that metadata.',read_manifest:[...readLog.values()]};
fs.writeFileSync(path.join(out,'READ_HASHES_V2.json'),JSON.stringify(report.read_manifest,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
