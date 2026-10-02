'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const own=path.dirname(__dirname),base=path.join(process.cwd(),'results/c018_topology/T003');
const oldDir=path.join(base,'submission01_equator'),newDir=path.join(base,'submission02_equator');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const write=(name,b)=>fs.writeFileSync(path.join(__dirname,name),b,{flag:'wx'});
const need=(v,s)=>{if(!v)throw Error(s);};
function safe(dir,rel){need(!path.isAbsolute(rel),'absolute input path');const p=path.resolve(dir,rel);need(p.startsWith(path.resolve(dir)+path.sep),'path escaped');return p;}
const rd=(dir,rel)=>fs.readFileSync(safe(dir,rel));
function walk(dir,prefix=''){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(dir,e.name),prefix+e.name+'/'):[prefix+e.name]).sort();}
function inventory(dir){return walk(dir).map(name=>{const b=rd(dir,name);return {path:name,bytes:b.length,sha256:sha(b)};});}
function bindingCheck(dir){const binding=JSON.parse(rd(dir,'BINDING.json'));for(const f of binding.files){const b=rd(dir,f.path);need(b.length===f.bytes&&sha(b)===f.sha256,'binding mismatch '+f.path);}const expected=walk(dir).filter(p=>!['BINDING.json','CHECKSUMS.sha256'].includes(p));need(JSON.stringify(expected)===JSON.stringify(binding.files.map(f=>f.path).sort()),'binding inventory incomplete');return binding;}
function checksums(dir){const bytes=rd(dir,'CHECKSUMS.sha256');const items=bytes.toString('utf8').trimEnd().split(/\r?\n/).map(line=>{const m=line.match(/^([a-f0-9]{64})\s+(.+)$/);need(m,'bad checksum row');const rel=m[2].replaceAll('\\','/');need(sha(rd(dir,rel))===m[1],'checksum mismatch '+rel);return {path:rel,sha256:m[1]};});return {manifest_sha256:sha(bytes),items};}
const oldBinding=bindingCheck(oldDir),newBinding=bindingCheck(newDir);
const oldSum=checksums(oldDir),newSum=checksums(newDir),ownSum=checksums(own);
need(sha(rd(own,'BINDING.json'))==='cbca2fee7f815692e4929e2f40eccec3549049a44cf5ce8c61e49a80909488ab','original R1 binding changed');
const oldInventory=inventory(oldDir),newInventory=inventory(newDir);
const paths=[...new Set([...oldInventory,...newInventory].map(f=>f.path))].sort();
const comparison=paths.map(p=>{const a=oldInventory.find(f=>f.path===p),b=newInventory.find(f=>f.path===p);return {path:p,status:!a?'added':!b?'removed':a.sha256===b.sha256&&rd(oldDir,p).equals(rd(newDir,p))?'identical':'changed',old:a||null,new:b||null};});
need(JSON.stringify(comparison.filter(f=>f.status==='changed').map(f=>f.path))===JSON.stringify(['BINDING.json','CHECKSUMS.sha256','PROOF.md']),'unexpected changed file');
need(JSON.stringify(comparison.filter(f=>f.status==='added').map(f=>f.path))===JSON.stringify(['REVISION_DIFF.json']),'unexpected added file');
need(comparison.every(f=>f.status!=='removed'),'file removed');
const statement=rd(newDir,'STATEMENT.md'),oldProof=rd(oldDir,'PROOF.md'),newProof=rd(newDir,'PROOF.md');
need(sha(statement)==='ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d','statement hash');
need(sha(oldProof)==='c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981','old proof hash');
need(sha(newProof)==='f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2','revised proof hash');
const revision=JSON.parse(rd(newDir,'REVISION_DIFF.json'));
need(revision.edits.length===4,'edit count');
need(revision.old_statement_sha256===sha(statement)&&revision.new_statement_sha256===sha(statement)&&revision.old_proof_sha256===sha(oldProof)&&revision.new_proof_sha256===sha(newProof),'revision hash metadata');
let replay=oldProof.toString('utf8');const editEvidence=[];
for(const e of revision.edits){const p=replay.indexOf(e.old_text);need(p>=0&&p===replay.lastIndexOf(e.old_text),'nonunique edit');need(p===e.position_at_application,'edit position');const next=replay.slice(0,p)+e.new_text+replay.slice(p+e.old_text.length);editEvidence.push({label:e.label,utf16_position:p,utf8_byte_position:Buffer.byteLength(replay.slice(0,p)),old_bytes:Buffer.byteLength(e.old_text),new_bytes:Buffer.byteLength(e.new_text),old_text_sha256:sha(Buffer.from(e.old_text)),new_text_sha256:sha(Buffer.from(e.new_text)),before_proof_sha256:sha(Buffer.from(replay)),after_proof_sha256:sha(Buffer.from(next))});replay=next;}
need(Buffer.from(replay).equals(newProof),'declared complete edit replay failed');
// Independent whitelist of the intended changes, not generated from the revision ledger.
let expected=oldProof.toString('utf8');
function replaceUnique(a,b){need(expected.indexOf(a)>=0&&expected.indexOf(a)===expected.lastIndexOf(a),'whitelist unique');expected=expected.replace(a,b);}
replaceUnique('`BYTE_BINDING.json`','`BINDING.json`');
const oldSource='The exact NIST pages and equation TeX are downloaded in the pinned primary-source extracts under `sources/`.';
const newSource='The supplied primary-source files are four NIST equation TeX extracts in `sources/`. The complete formulas and conventions actually used are printed and derived here. Downloaded HTML pages remain separate stage provenance; they are not asserted to be present in this frozen packet.';
replaceUnique(oldSource,newSource);
const codeNames=['equator_certificate.cjs','check_coverage.cjs'];
for(const name of codeNames){const source=rd(newDir,'code/'+name).toString('utf8');replaceUnique(source+'\n```',source+'```');}
need(Buffer.from(expected).equals(newProof),'whitelist failed to reproduce entire revised proof');
const np=newProof.toString('utf8'),blocks=[...np.matchAll(/```javascript\r?\n([\s\S]*?)```/g)];need(blocks.length===2,'fence count');
const fences=blocks.map((m,i)=>{const b=Buffer.from(m[1]),src=rd(newDir,'code/'+codeNames[i]);need(b.equals(src),'fence payload mismatch');need(src.equals(rd(oldDir,'code/'+codeNames[i])),'code changed');need(src.equals(rd(own,'reproduction01/code/'+codeNames[i])),'previously executed code differs');return {file:'code/'+codeNames[i],bytes:b.length,payload_sha256:sha(b),executable_sha256:sha(src),matches_original_and_reproduction_copy:true};});
const statementSection=np.split('## 7. Theorem: complete fixed-source exclusion')[1].split('### Statement')[1].split('### Proof')[0].trim();
need(statementSection===statement.toString('utf8').trim(),'embedded statement mismatch');
const concat=Buffer.concat(['part001','part002'].map(p=>rd(newDir,'certificates/equator_certificate_v3.'+p+'.txt')));
need(concat.length===1101447&&sha(concat)==='d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145','certificate changed');
// Independent line-level diff, including all unchanged text in the alignment.
const a=oldProof.toString('utf8').split('\n'),b=np.split('\n'),dp=Array.from({length:a.length+1},()=>new Uint16Array(b.length+1));
for(let i=a.length-1;i>=0;i--)for(let j=b.length-1;j>=0;j--)dp[i][j]=a[i]===b[j]?1+dp[i+1][j+1]:Math.max(dp[i+1][j],dp[i][j+1]);
let i=0,j=0;const lineEdits=[];while(i<a.length||j<b.length){if(i<a.length&&j<b.length&&a[i]===b[j]){i++;j++;}else if(i<a.length&&(j===b.length||dp[i+1][j]>=dp[i][j+1])){lineEdits.push({operation:'delete',old_line:i+1,new_line:j+1,text:a[i++]});}else{lineEdits.push({operation:'insert',old_line:i+1,new_line:j+1,text:b[j++]});}}
const report={utc:new Date().toISOString(),old_packet:oldInventory,new_packet:newInventory,comparison,identical_payload_files:comparison.filter(f=>f.status==='identical').length,old_binding_files_validated:oldBinding.files.length,new_binding_files_validated:newBinding.files.length,old_checksum_entries_validated:oldSum.items.length,new_checksum_entries_validated:newSum.items.length,statement_sha256:sha(statement),old_proof_sha256:sha(oldProof),revised_proof_sha256:sha(newProof),revision_diff_sha256:sha(rd(newDir,'REVISION_DIFF.json')),declared_edits_replay_byte_exact:true,independent_whitelist_reconstruction_byte_exact:true,editEvidence,lineEdits,fences,embedded_statement_equal_after_outer_whitespace_trim:true,full_certificate_sha256:sha(concat),certificate_bytes:concat.length,arithmetic_rerun:false,old_r1_checksums_validated:ownSum.items.length,old_r1_checksums_manifest_sha256:ownSum.manifest_sha256,original_r1_binding_sha256:sha(rd(own,'BINDING.json')),original_r1_review_sha256:sha(rd(own,'REVIEW.md')),pending_requests:[]};
write('DIFF_EVIDENCE.json',JSON.stringify(report,null,2)+'\n');
write('PROOF_LINE_DIFF.txt',lineEdits.map(x=>`${x.operation==='delete'?'-':'+'} old:${x.old_line} new:${x.new_line} ${x.text}`).join('\n')+'\n');
write('PRESERVATION_BASELINE.json',JSON.stringify({old_packet:oldInventory,original_r1:ownSum.items,old_r1_checksum_file:{path:'CHECKSUMS.sha256',sha256:ownSum.manifest_sha256}},null,2)+'\n');
const summary={same_r1_role:true,statement_sha256:report.statement_sha256,revised_proof_sha256:report.revised_proof_sha256,unchanged_payload_files:report.identical_payload_files,changed_files:comparison.filter(f=>f.status==='changed').map(f=>f.path),added_files:comparison.filter(f=>f.status==='added').map(f=>f.path),complete_replay:true,independent_reconstruction:true,fences,old_r1_files_unchanged:ownSum.items.length+1,pending_requests:[]};
write('check_revision.stdout.txt',JSON.stringify(summary)+'\n');write('check_revision.stderr.txt','');console.log(JSON.stringify(summary));
