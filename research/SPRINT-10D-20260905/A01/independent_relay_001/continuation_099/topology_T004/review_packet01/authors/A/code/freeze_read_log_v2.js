'use strict';
// Corrected read-log generator; no numerical artifacts overwritten.
const m=require('./joint_mfs'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const base=process.cwd();
if(path.resolve(m.root,'../../../../..')!==base)throw Error('wrong working directory');
const reads=[
 ['data/c018_topology/T004.md','entire'],['data/c018_topology/T004.refs/USER_TASK.md','entire'],['BOUNDARY_C099.json','entire'],['INPUT_MANIFEST_C099.json','output partially truncated; source navigation only'],
 ['.agents/skills/direct-proving/SKILL.md','entire'],['.agents/skills/construct-counterexamples/SKILL.md','entire'],['.agents/skills/search-math-results/SKILL.md','entire'],
 ...['REAL_CONTROL_COMPATIBILITY.md','GEOMETRY_AND_EQUATIONS.md','ATTEMPTS_AND_FAILURES.md','STATEMENT.md','PROOF.md','CENTERED_SPHERE_SEED_TEST.md','DEPENDENCY_SCOPE.md'].map(n=>['inputs/c099/continuation_097/topology_T002/authors/A/round2/'+n,'entire; proof split after initial truncation']),
 ['inputs/c099/continuation_069/phase063/SUBMITTED_STATEMENT_REQ2.md','entire'],['inputs/c099/continuation_069/phase063/SUBMITTED_PROOF_REQ2.md','initial batched output truncated; only returned fragments read; not carrying'],['inputs/c099/continuation_090/phase084/SUBMITTED_STATEMENT_REQ1.md','entire; not carrying'],
 ['INPUT_INCREMENT_C099_001_MATH004.json','entire'],['inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md','entire'],['inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md','entire'],['results/c018_topology/T004/lead/CURRENT_AND_RELATIVE_FLUX.md','entire'],
 ['results/c018_topology/T004/authors/A/downloads/1608.01035.txt','lines1-85,170-299, indexed occurrences; setup/BIE definitions and representation'],
 ['results/c018_topology/T004/authors/A/downloads/Fairweather_Karageorghis_Martin_2003.txt','sections1 and3, conditioning cautions; selected lines40-135,410-559; one combined output truncated'],
 ['results/c018_topology/T004/authors/A/downloads/Spence_2014.txt','selected sections1.2,3.1,4.3 and proof5; output partly truncated; no estimate imported as numerical certificate']
];
const lines=reads.map(([name,scope])=>{const f=path.resolve(base,name);if(!f.startsWith(base+path.sep))throw Error('workspace violation');const b=fs.readFileSync(f);return {logged_utc:m.stamp(),role:'A',path:name,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex'),read_scope:scope,hash_note:'hash of complete file; does not mean unread portions were read'};});
const dest=path.join(m.root,'READ_LOG.jsonl');if(fs.existsSync(dest))throw Error('append-only log already exists; no overwrite');
fs.writeFileSync(dest,lines.map(x=>JSON.stringify(x)).join('\n')+'\n');console.log(JSON.stringify({files:lines.length,path:dest}));
