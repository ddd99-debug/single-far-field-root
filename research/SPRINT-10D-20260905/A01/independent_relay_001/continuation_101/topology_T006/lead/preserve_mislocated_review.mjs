import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const role=process.argv[2];if(!['R1','R2'].includes(role))throw Error('explicit reviewer');
const src=path.resolve('reviews',role),stage=path.resolve('results/c018_topology/T006'),dest=path.join(stage,'reviews',role);
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
if(!fs.existsSync(src))throw Error('no original directory');
if(fs.existsSync(dest))throw Error('stage destination exists; do not overwrite');
const files=[];
function copy(d,rel=''){for(const e of fs.readdirSync(d,{withFileTypes:true})){
 const r=path.join(rel,e.name),s=path.join(src,r),t=path.join(dest,r);
 if(e.isDirectory()){copy(s,r);continue;}
 const b=fs.readFileSync(s);fs.mkdirSync(path.dirname(t),{recursive:true});fs.writeFileSync(t,b,{flag:'wx'});
 files.push({original_path:path.relative(process.cwd(),s).replaceAll('\\','/'),stage_copy:path.relative(process.cwd(),t).replaceAll('\\','/'),bytes:b.length,sha256:sha(b),copy_sha256:sha(fs.readFileSync(t))});
}}
copy(src);
const record={utc:new Date().toISOString(),role,cause:'Lead prompt abbreviated writable directory as reviews/ROLE instead of full results/c018_topology/T006/reviews/ROLE; reviewer followed that literal path',scope_exception:'New review outputs were created inside workspace but outside the current stage-only writable paths',originals_modified_or_deleted_by_lead:false,copy_mode:'byte-exact wx into authorized current-stage path',files,mathematical_revision:false,root_handoff:'Original misplaced files retained untouched; root owns any disposition. No Goal/Git/config/source mutation.'};
fs.writeFileSync(path.join(stage,'evidence',role+'_PATH_PRESERVATION.json'),JSON.stringify(record,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify(record,null,2));
