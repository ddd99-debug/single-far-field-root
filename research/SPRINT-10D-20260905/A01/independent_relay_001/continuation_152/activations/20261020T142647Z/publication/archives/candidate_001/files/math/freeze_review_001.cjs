// Byte-bound assembly only; no model invocation or mathematical computation.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'../..'),out=path.join(__dirname,'review_001');
const digest=b=>crypto.createHash('sha256').update(b).digest('hex');
const get=p=>fs.readFileSync(path.join(root,p));
const json=(p,o)=>fs.writeFileSync(p,JSON.stringify(o,null,2)+'\n','utf8');
if(fs.existsSync(path.join(out,'REVIEW_READY')))throw Error('Already frozen; refusing overwrite');
fs.mkdirSync(path.join(out,'dependency_bodies'),{recursive:true});
const carrying=[
'results/c152/FIXED_PHYSICAL_FOUNDATION.md','results/c152/PHYSICAL_TRACE_MATCH.md',
'results/c152/RESONANCE_LEDGER.md','results/c152/ATOMIC_AND_TWO_COPY.md',
'results/c152/PHYSICAL_EXCLUSION_SMALL_RHO.md','results/c152/JOINT_COLLISION_FINITENESS.md'];
const provenance=['data/c152.refs/C143_PROOF_002.md','data/c152.refs/C143_DEPENDENCIES_002.md',
'data/c152.refs/C143_PROOF_007.md','data/c152.refs/SRC_080'];
const bindings=[];
let proof='# Complete consumed proof for C152 review_001\n\n'
+'Independently review claims1--5 in the statement for mathematical correctness, dependency sufficiency, novelty scope, actual physical contribution and exclusions. '
+'All carrying bodies follow IN THIS PROOF FIELD. File names and hashes are identifiers, not substitutes for those bodies. '
+'No old verdict is a premise. The high-frequency conditional proposal is not submitted.\n';
for(const [role,files]of[['carrying_derivation',carrying],['provenance_only',provenance]]){
files.forEach((p,i)=>{
const b=get(p),name=`${role}_${String(i+1).padStart(2,'0')}_${path.basename(p)}`;
const dst=path.join(out,'dependency_bodies',name);fs.writeFileSync(dst,b);
proof+=`\n\n# BEGIN COMPLETE BODY: ${p}\nRole: ${role}\n\n${b.toString('utf8').replace(/^\uFEFF/,'')}\n\n# END COMPLETE BODY: ${p}\n`;
bindings.push({source:p,frozen_copy:path.relative(root,dst).split(path.sep).join('/'),
role,bytes:b.length,sha256:digest(b),body_supplied_in_consumed_field:'proof',author_read_scope:'FULL_TEXT'});
});
}
const statement=fs.readFileSync(path.join(out,'STATEMENT.md'),'utf8');
proof+='\n\n# Final restricted theorem\n\n## statement\n'+statement
+'\n\n## proof\nThe complete carrying bodies above prove the claimed chain: real physical foundation and gluing; complete ordered spectrum; genuine doubled physical orbit and exact sector comparison; independent small-radius physical separation; complete analytic branches and nonidentical full physical residual, followed by compactness. '
+'The C143 bodies and old multiplicity proof are supplied for provenance comparison only. Isolated surviving physical collisions remain open.\n';
fs.writeFileSync(path.join(out,'PROOF.md'),proof,'utf8');
json(path.join(out,'REQUEST.json'),{statement,proof});
json(path.join(out,'DEPENDENCIES.json'),{
activation:'C152_20261020T142647Z',
review_scope:['mathematical correctness','dependency sufficiency','novelty','physical contribution','exclusions'],
inherited_acceptance:false,external_paper_theorems_imported:[],
standard_foundations:'Exact hypotheses and carrying constructions are stated in FIXED_PHYSICAL_FOUNDATION and JOINT_COLLISION_FINITENESS; elementary spectral form theory is stated in RESONANCE_LEDGER.',
all_bodies_in_consumed_fields:true,dependencies:bindings,
excluded:'HIGH_FREQUENCY_TEST.md and all unread C150/C151 complex continuation are not premises.'});
json(path.join(out,'DEPENDENCY_BINDINGS.json'),{
activation:'C152_20261020T142647Z',encoding:'UTF-8',source_copies_preserve_original_bytes:true,
proof_concatenation:'Source bodies decoded as UTF-8, optional BOM stripped; embedded line endings preserved. JSON escapes decode to exactly STATEMENT.md and PROOF.md.',
bindings,consumed_fields:['statement','proof'].map(f=>({field:f,file:f.toUpperCase()+'.md',
sha256:digest(fs.readFileSync(path.join(out,f.toUpperCase()+'.md')))}))});
const rb=JSON.parse(fs.readFileSync(path.join(out,'REQUEST.json'),'utf8'));
for(const f of ['statement','proof'])if(!Buffer.from(rb[f]).equals(fs.readFileSync(path.join(out,f.toUpperCase()+'.md'))))throw Error('Field mismatch');
for(const b of bindings)if(digest(get(b.frozen_copy))!==b.sha256)throw Error('Copy mismatch');
function files(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?files(path.join(dir,e.name)):[path.join(dir,e.name)]);}
const manifest=files(out).filter(p=>!['CHECKSUMS.sha256','REVIEW_READY'].includes(path.basename(p))).sort()
.map(p=>`${digest(fs.readFileSync(p))}  ${path.relative(out,p).split(path.sep).join('/')}\n`).join('');
fs.writeFileSync(path.join(out,'CHECKSUMS.sha256'),manifest);
const ready={
status:'REVIEW_READY_NOT_SUBMITTED',activation:'C152_20261020T142647Z',
frozen_at_utc:new Date().toISOString(),requested_model:'gpt-6-astra',requested_reasoning:'ultra',requested_service_tier:'priority',
actual_backend_attestation:'UNKNOWN',scheduling_owner:'coordinator',author_must_not_submit:true,max_timeout_seconds:3600,
request_sha256:digest(fs.readFileSync(path.join(out,'REQUEST.json'))),
manifest_sha256:digest(Buffer.from(manifest)),
wire_requirement:'Pass REQUEST statement/proof unchanged; all dependency bodies are inside proof. Preserve actual wire bytes and return separately.'
};
json(path.join(out,'REVIEW_READY'),ready);
console.log(JSON.stringify({status:ready.status,request_bytes:fs.statSync(path.join(out,'REQUEST.json')).size,
request_sha256:ready.request_sha256,dependency_bodies:bindings.length}));
