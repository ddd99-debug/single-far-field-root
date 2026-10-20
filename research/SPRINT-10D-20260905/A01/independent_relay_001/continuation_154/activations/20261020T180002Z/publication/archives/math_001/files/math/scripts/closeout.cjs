// Local artifact closeout only. No verification service, network, git, or model.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.resolve(__dirname,'../../..');
const out=path.join(root,'results/c154');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const rel=p=>path.relative(root,p).split(path.sep).join('/');
function inside(p){if(!p.startsWith(root+path.sep))throw Error('outside workspace');return p;}
function bind(p){p=inside(path.resolve(root,p));const b=fs.readFileSync(p);return{path:rel(p),bytes:b.length,sha256:sha(b)};}
function writeNew(n,s){fs.writeFileSync(inside(path.join(out,n)),s,{flag:'wx'});}
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>{
  const p=inside(path.join(d,e.name));return e.isDirectory()?walk(p):[p];});}
const verified=[];
for(const n of ['candidate_001','candidate_002']){
  const p=path.join(out,n,'FREEZE.json'),receipt=JSON.parse(fs.readFileSync(p,'utf8'));
  for(const x of receipt.objects){
    const y=bind(x.path);
    if(y.bytes!==x.bytes||y.sha256!==x.sha256)throw Error(`Frozen file changed: ${x.path}`);
    verified.push(y);
  }
}
const second=JSON.parse(fs.readFileSync(path.join(out,'candidate_002/FREEZE.json'),'utf8'));
for(const x of second.exact_copies){
  if(!fs.readFileSync(path.join(root,x.source)).equals(fs.readFileSync(path.join(root,x.copy))))
    throw Error('carrying copy differs');
}
const fullRead=[
 'data/c154.md',
 ...['TASK','ASSESSMENT_AND_DECISION','MATHEMATICAL_PROGRAM','HOSTILE_REVIEW',
     'EXECUTION_CONTRACT','SOURCES','READ_SCOPE','EXTERNAL_DEPENDENCIES']
     .map(n=>`data/c154.refs/fixed_input/${n}.md`),
 'data/c154.refs/ACTUAL_QUARTIC_PATH_001.md',
 'data/c154.refs/ACTUAL_QUARTIC_PATH_002.md',
 'data/c154.refs/POST_CONTACT_ACTUAL_DENSITY_003.md',
 'data/c154.refs/ACTUAL_MULTIPOLE_RADIUS_ATTACK_004.md'
].map(bind);
const retained=['retained_charter.md','retained_isolated_attack.md','retained_operator_test.md'];
const referenceFiles=walk(path.join(root,'data/c154.refs'));
for(const n of retained){
 const hits=referenceFiles.filter(p=>path.basename(p)===n);
 if(hits.length!==1)throw Error('retained source path ambiguity: '+n);
 fullRead.push(bind(hits[0]));
}
const sourceRead={
 status:'SOURCE_READ_RECORD',fixed_input_commit:'06af0dcbfe05d9e0a6b48e58abb71d6720087401',
 fully_read_fixed_and_coordinator_inputs:fullRead,
 carrying_original:bind('data/c154.refs/c153_proof.md'),
 complete_bodies_read_in_original:[
  {lines:'388-537',body:'FIXED_PHYSICAL_FOUNDATION'},
  {lines:'540-615',body:'PHYSICAL_TRACE_MATCH'},
  {lines:'618-814',body:'RESONANCE_LEDGER'},
  {lines:'817-1033',body:'ATOMIC_AND_TWO_COPY'},
  {lines:'1036-1267',body:'PHYSICAL_EXCLUSION_SMALL_RHO'},
  {lines:'1499-1872',body:'C143_PROOF_002'},
  {lines:'1875-1959',body:'C143_DEPENDENCIES_002'},
  {lines:'1962-2448',body:'C143_PROOF_007'}
 ],
 proof_consumption:'Regional candidate consumes the complete fixed physical foundation, supplied verbatim. Other read bodies establish exact old scope and screened-route boundaries; no old verdict is a premise.',
 whole_history_reaudit:false,
 restored_identity_checks:'logs/exact_checks.json verifies all 24 fixed-map source byte lengths, SHA256 and git blob SHA1. Hashing is not a claim to have mathematically read all 24 bodies.',
 local_skills_read:['obtain-immediate-conclusions','construct-counterexamples','search-math-results',
  'propose-subgoal-decomposition-plans','direct-proving','identify-key-failures']
  .map(n=>bind(`.agents/skills/${n}/SKILL.md`)),
 ordinary_external_grounding:[
  {source:'NIST DLMF 10.47, 10.50, 10.19',usage:'fixed-argument spherical functions and Wronskian only'},
  {source:'native theorem search',usage:'retrieval only; no retrieved research-paper theorem imported'},
  {source:'arXiv 2211.06836 HTML and 1208.5511 PDF via built-in web',usage:'background inspected; no theorem imported; local full-paper retrieval requirements not paid'}
 ]
};
writeNew('SOURCES_READ.json',JSON.stringify(sourceRead,null,2)+'\n');
const execution={
 status:'AUTHOR_RESEARCH_EXECUTION_RECORD',
 T0:'2026-10-20T18:00:02.152639Z',hard_end:'2026-10-21T04:00:02.152639Z',
 candidate_001_frozen:'2026-10-20T18:23:33.712Z',
 candidate_002_frozen:second.frozen_at,
 closeout_at:new Date().toISOString(),
 coordinator_stop_boundary:'Freeze strongest complete unconditional candidate at the next saved mathematical boundary; no need to consume ten-hour ceiling.',
 native_memory:'memory/c154; initialized before reasoning; returned workspace directory checked',
 retrievals:[
  {approval_request:18,target:'Costabel-Dauge-Nicaise analytic regularity PDF',
   ordinary_result:'Authentication failed',approval_result:'Declined by activation client',
   explicit_human_refusal_observed:false,automatic_review_reason_observed:false,
   action_after_decline:'Stopped; no retry or alternate route',carrying_input:false},
  {approval_request:27,target:'arXiv 2211.06836 PDF',
   ordinary_result:'Authentication failed',approval_result:'Declined by activation client',
   explicit_human_refusal_observed:false,automatic_review_reason_observed:false,
   action_after_decline:'Stopped; no retry or alternate route',carrying_input:false}
 ],
 correction:'Tool rendering used rejected by user, but this is not evidence of a new human refusal. Coordinator corrected attribution; preserved append-only in memory and adopted here.',
 verification:'No author-side or independent verifier invoked. Whole-candidate native review pending with coordinator.',
 prohibited_work_not_performed:['model role spawn/followup','model-containing helper','Horizon','alternate model API/CLI',
  'environment install/upgrade','account or permission changes','shared config edits','branch actions',
  'canonical/control/PR91 edits','old Goal actions','writing outside workspace'],
 downloads_present:fs.existsSync(path.join(root,'downloads'))?walk(path.join(root,'downloads')).map(bind):[]
};
writeNew('EXECUTION_RECORD.json',JSON.stringify(execution,null,2)+'\n');
// Preserve exact original input as the final target statement; it remains open.
const blueprintParts=[
 Buffer.from('# C154 author blueprint and precise unresolved target\n\nTerminal verdict: CHECKPOINT.\n\nThis is an unverified author packet. The complete scoped physical theorem below is frozen in candidate_002. The original full task is reproduced at the end without changing its bytes; its historical PREPARED/status language is input provenance, not this activation status. A154 and the full remaining regime are unproved. No verified blueprint is produced.\n\n'),
 fs.readFileSync(path.join(out,'candidate_002/REVIEW_PACKET.md')),
 Buffer.from('\n\n# Original full C154 target (unresolved)\n\n## statement\n\n'),
 fs.readFileSync(path.join(root,'data/c154.md')),
 Buffer.from('\n\n## proof status\n\nUNPROVED for the full target. The complete scoped proof is the frozen candidate above. For the remaining rho >= rho_star and k > k_dagger, the first selected open arrow is the actual correlated weighted outgoing moment bound W in ACTUAL_MULTIPOLE_ATTACK.md. The global measure estimate A154 is not a premise. POST_CONTACT_ATTACK.md records a separate conditional source-cycle route with all periods retained; it supplies no additional unconditional exclusion here.\n')
];
writeNew('blueprint.md',Buffer.concat(blueprintParts));
const researchNames=['ACTUAL_MULTIPOLE_ATTACK.md','POST_CONTACT_ATTACK.md',
 'DIAGNOSTICS_AND_OTHER_ATTACKS.md','scripts/geometry_probe.cjs','logs/geometry_probe.json',
 'scripts/exact_checks.cjs','logs/exact_checks.json','logs/exact_checks.stdout.txt'];
writeNew('RESEARCH_FREEZE.json',JSON.stringify({
 status:'FROZEN_AUTHOR_RESEARCH_NOT_PHYSICAL_PREMISES',frozen_at:new Date().toISOString(),
 scope:'Preserve attempts, exact failures, and original exploratory outputs; no provisional source theorem promoted.',
 objects:researchNames.map(n=>bind(path.join(out,n)))
},null,2)+'\n');
const checks=JSON.parse(fs.readFileSync(path.join(out,'logs/exact_checks.json'),'utf8'));
if(checks.source_identities.length!==24||checks.source_identities.some(x=>!x.match))throw Error('fixed-source identity check failed');
const sourceMap=JSON.parse(fs.readFileSync(path.join(root,'data/c154.refs/FIXED_SOURCE_MAP.json'),'utf8'));
for(const x of sourceMap){
 const p=inside(path.resolve(root,x.local)),b=fs.readFileSync(p);
 const blob=crypto.createHash('sha1').update(Buffer.from(`blob ${b.length}\0`)).update(b).digest('hex');
 if(b.length!==x.bytes||sha(b)!==x.sha256||blob!==x.git_blob_sha1)
   throw Error('fixed source changed: '+x.local);
}
if(fs.existsSync(path.join(out,'blueprint_verified.md')))throw Error('unexpected verified blueprint');
const summary={
 verdict:'CHECKPOINT',frozen_candidate_checks:verified.length,
 candidate_001_preserved:true,carrying_copies_identical:true,
 restored_source_identities:checks.source_identities.length,
 exact_polynomial_checks:checks.checks.length,
 review_packet:bind('results/c154/candidate_002/REVIEW_PACKET.md'),
 no_verified_blueprint:true,first_open_arrow:'W_ACTUAL_CORRELATED_OUTGOING_MOMENTS',
 closeout_at:new Date().toISOString()
};
writeNew('logs/closeout.json',JSON.stringify(summary,null,2)+'\n');
const memoryFiles=walk(path.join(root,'memory/c154'));
writeNew('MEMORY_SNAPSHOT.json',JSON.stringify({at:new Date().toISOString(),
 mechanism:'native MCP append-only records; files read only here for identity binding',
 files:memoryFiles.map(bind)},null,2)+'\n');
const all=[...walk(out),...memoryFiles].filter(p=>path.basename(p)!=='CHECKSUMS.sha256').sort();
const manifest=all.map(p=>`${sha(fs.readFileSync(p))}  ${rel(p)}`).join('\n')+'\n';
writeNew('CHECKSUMS.sha256',manifest);
console.log(JSON.stringify({...summary,manifest_entries:all.length},null,2));
