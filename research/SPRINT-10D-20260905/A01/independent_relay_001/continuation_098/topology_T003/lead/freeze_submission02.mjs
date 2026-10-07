import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';
const base='results/c018_topology/T003',src=base+'/submission01_equator',out=base+'/submission02_equator';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
if(fs.existsSync(out))throw Error('revised freeze exists');
const oldBinding=JSON.parse(fs.readFileSync(src+'/BINDING.json','utf8'));
for(const f of oldBinding.files){const b=fs.readFileSync(src+'/'+f.path);if(b.length!==f.bytes||hash(b)!==f.sha256)throw Error('original freeze changed '+f.path);const p=out+'/'+f.path;fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,b,{flag:'wx'});}
let proof=fs.readFileSync(src+'/PROOF.md','utf8');const edits=[];
function replaceOnce(before,after,label){const p=proof.indexOf(before);if(p<0||proof.indexOf(before,p+1)>=0)throw Error('nonunique repair '+label);edits.push({label,position_at_application:p,old_text:before,new_text:after});proof=proof.slice(0,p)+after+proof.slice(p+before.length);}
replaceOnce('`BYTE_BINDING.json`','`BINDING.json`','correct existing packet binding filename');
replaceOnce('The exact NIST pages and equation TeX are downloaded in the pinned primary-source extracts under `sources/`.','The supplied primary-source files are four NIST equation TeX extracts in `sources/`. The complete formulas and conventions actually used are printed and derived here. Downloaded HTML pages remain separate stage provenance; they are not asserted to be present in this frozen packet.','clarify supplied source extracts versus separately retained pages');
for(const f of ['equator_certificate.cjs','check_coverage.cjs']){const code=fs.readFileSync(out+'/code/'+f,'utf8');replaceOnce(code+'\n```',code+'```','remove extra noncode terminal newline in fence for '+f);}
fs.writeFileSync(out+'/PROOF.md',proof);
const diff={revision_utc:new Date().toISOString(),predecessor:'submission01_equator',reason:'documentary precision after both original independent reports returned',statement_unchanged:true,mathematical_hypotheses_claim_lemmas_and_executable_unchanged:true,old_statement_sha256:oldBinding.statement_sha256,new_statement_sha256:hash(fs.readFileSync(out+'/STATEMENT.md')),old_proof_sha256:oldBinding.proof_sha256,new_proof_sha256:hash(fs.readFileSync(out+'/PROOF.md')),edits,acceptance:'No acceptance transfers automatically; both same reviewers must bind the new statement and proof before service submission.'};
fs.writeFileSync(out+'/REVISION_DIFF.json',JSON.stringify(diff,null,2)+'\n');
const files=[];function walk(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())walk(p);else {const b=fs.readFileSync(p);files.push({path:path.relative(out,p).split(path.sep).join('/'),bytes:b.length,sha256:hash(b)});}}}walk(out);files.sort((a,b)=>a.path.localeCompare(b.path));
const binding={frozen_utc:new Date().toISOString(),scope:'same complete fixed-source theorem; documentary revision only',predecessor_packet:'submission01_equator',statement_sha256:diff.new_statement_sha256,proof_sha256:diff.new_proof_sha256,files};
fs.writeFileSync(out+'/BINDING.json',JSON.stringify(binding,null,2)+'\n');fs.writeFileSync(out+'/CHECKSUMS.sha256',files.map(f=>f.sha256+'  '+f.path).join('\n')+'\n');
console.log(JSON.stringify({statement_sha256:binding.statement_sha256,proof_sha256:binding.proof_sha256,edits:edits.map(e=>e.label),all_other_original_files_identical:oldBinding.files.filter(f=>f.path!=='PROOF.md').every(f=>hash(fs.readFileSync(out+'/'+f.path))===f.sha256)},null,2));
