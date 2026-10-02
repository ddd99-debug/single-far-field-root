import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base='results/c018_topology/T002', src=base+'/evidence/submission01_shifted', dst=base+'/evidence/submission02_shifted';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
if(fs.existsSync(dst)) throw Error('Refusing to overwrite revised freeze');
const originalBinding=JSON.parse(fs.readFileSync(src+'/BINDING.json','utf8'));
for(const f of originalBinding.files) {const b=fs.readFileSync(src+'/'+f.path);if(b.length!==f.bytes||sha(b)!==f.sha256)throw Error('Original changed: '+f.path);}
fs.cpSync(src,dst,{recursive:true});
let statement=fs.readFileSync(src+'/STATEMENT.md','utf8'), proof=fs.readFileSync(src+'/PROOF.md','utf8');
const edits=[];
function edit(text,file,before,after){const count=text.split(before).length-1;if(count!==1)throw Error(file+' expected one match, found '+count);edits.push({file,before,after});return text.replace(before,after);}
const old='They are nonnested, have no common relatively open wall, and meet only on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2.';
const repaired='They are nonnested and have no common relatively open wall. Their boundaries intersect exactly on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2. The materials themselves overlap and both contain the open ball B_(47a/160)(0).';
statement=edit(statement,'STATEMENT.md',old,repaired);
proof=edit(proof,'PROOF.md',old,repaired);
proof=edit(proof,'PROOF.md','the two materials in STATEMENT.md are legal nonnested SC and CB, have connected common fluid, and meet only on the stated right-angle circle.','the two materials in STATEMENT.md are legal nonnested SC and CB and have connected common fluid. Their boundaries intersect exactly on the stated right-angle circle; both materials contain the open ball B_(47a/160)(0).');
proof=edit(proof,'PROOF.md','The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness.','The coefficient of exp(ikr)/r is (-i)^(l+1)a_lm/k in every mode; under the present convention s=exp(ikr)f/(4pi r)+O(r^-2), the corresponding coefficient of f is 4pi*(-i)^(l+1)a_lm/k. Thus zero far field forces all a_lm=0 by spherical harmonic completeness.');
proof=edit(proof,'PROOF.md','The following source extract includes the exact finite-order statement and full signed-frequency proof, plus its elementary PDE context.','The following source extract includes the exact finite-order statement and full signed-frequency proof, plus its elementary PDE context. Only the PDE-context far-field normalization sentence has been restated to make the present 4pi convention explicit; the complete original source is retained unchanged in C033_COMPLETE_SOURCE.md.');
if(!proof.includes(statement))throw Error('Embedded statement mismatch');
for(const [f,s]of [['STATEMENT.md',statement],['PROOF.md',proof],['REQUEST.json',JSON.stringify({statement,proof},null,2)+'\n']])fs.writeFileSync(dst+'/'+f,s);
const changed=['STATEMENT.md','PROOF.md','REQUEST.json'].map(f=>({path:f,old_sha256:sha(fs.readFileSync(src+'/'+f)),new_sha256:sha(fs.readFileSync(dst+'/'+f)),old_bytes:fs.statSync(src+'/'+f).size,new_bytes:fs.statSync(dst+'/'+f).size}));
const repair={created_at_utc:new Date().toISOString(),old_packet:'submission01_shifted',new_packet:'submission02_shifted',original_disposition:'AUDIT_FAILED literal material-intersection clause; NOT_SUBMITTED to service',scope:'Explicit material overlap and boundary-only circle intersection. No geometry, control, jet operator, energy, or full matching change. Far-field amplitude convention clarified without changing the zero-data implication. Old originals and source copies unchanged.',edits,changed};
fs.writeFileSync(dst+'/REPAIR_DIFF.json',JSON.stringify(repair,null,2)+'\n');
let diff='# Complete assertion repair and affected scope\n\n'+repair.scope+'\n\nThe original complete literal object is not correct as written. R1 informal AUDIT_FAILED and R2 informal PROVED (with interpretation) are retained independently. There was no service request or rejection for submission01.\n';
for(const e of edits)diff+='\n## '+e.file+'\n\nBefore:\n\n> '+e.before+'\n\nAfter:\n\n> '+e.after+'\n';
fs.writeFileSync(dst+'/REPAIR_DIFF.md',diff);
const bind={stage:'C097 / topology_T002',freeze:'submission02_shifted',frozen_at_utc:new Date().toISOString(),prior_packet:'submission01_shifted',review_status:'ADDENDA_PENDING',verifier_status:'NOT_SUBMITTED',CB:'UNRESOLVED',SC:'UNRESOLVED',files:[]};
function walk(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())walk(p);else{const rel=path.relative(dst,p).replaceAll('\\','/');if(['BINDING.json','CHECKSUMS.sha256'].includes(rel))continue;const b=fs.readFileSync(p);bind.files.push({path:rel,bytes:b.length,sha256:sha(b)});}}}
walk(dst);fs.writeFileSync(dst+'/BINDING.json',JSON.stringify(bind,null,2)+'\n');fs.writeFileSync(dst+'/CHECKSUMS.sha256',bind.files.map(f=>f.sha256+'  '+f.path).join('\n')+'\n');
fs.writeFileSync(base+'/STATEMENT.md',statement);fs.writeFileSync(base+'/PROOF.md',proof);fs.writeFileSync(base+'/blueprint.md',proof);
for(const f of originalBinding.files)if(sha(fs.readFileSync(src+'/'+f.path))!==f.sha256)throw Error('Original mutated');
console.log(JSON.stringify({packet:dst,changed,bound_files:bind.files.length,original_unchanged:true},null,2));
