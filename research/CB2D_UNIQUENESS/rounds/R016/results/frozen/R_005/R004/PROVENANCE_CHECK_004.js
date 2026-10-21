'use strict';
// Read only in cwd; write only new R004 evidence, with exclusive-create semantics.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const cwd=process.cwd(),out=path.resolve('results/cb2d/CB2D-R001-20261016/R004');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
function safe(p){let a=path.resolve(p);if(!a.startsWith(cwd+path.sep))throw Error('outside cwd');return a;}
function write(n,o){fs.writeFileSync(path.join(out,n),JSON.stringify(o,null,2)+'\n',{flag:'wx'});}
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);}
let sources=[...walk('input/inbox/R_FOURTH_INPUT'),...walk('input/inbox/R_CW_SOURCE_009'),'data/cb2d/CB2D-R001-20261016.md',...['USER_REQUEST.md','TASK.md','MATH_START.md','SOURCE_MAP.json','MANIFEST.json','PROJECT_BINDING.json','RUN_CLOCK.json'].map(p=>'input/'+p)];
let hashrows=sources.map(p=>({path:p.replaceAll('\\','/'),sha256:sha(safe(p)),bytes:fs.statSync(p).size,body_read_not_implied_by_hash:true}));
let manifest=JSON.parse(fs.readFileSync('input/inbox/R_FOURTH_INPUT/MAIN_003/FROZEN_MANIFEST.json','utf8').replace(/^\uFEFF/,''));
let main=manifest.files.map(e=>{let p=safe(path.join('input/inbox/R_FOURTH_INPUT/MAIN_003',e.path));return{path:e.path,present:fs.existsSync(p),expected:e.sha256,actual:sha(p),matches:sha(p)===e.sha256,bytes_match:fs.statSync(p).size===e.bytes};});
if(main.some(r=>!r.matches||!r.bytes_match))throw Error('input manifest mismatch');
let cw=JSON.parse(fs.readFileSync('input/inbox/R_CW_SOURCE_009/EXTERNAL_READING_RECORD_009.json','utf8').replace(/^\uFEFF/,''));
if(sha('input/inbox/R_CW_SOURCE_009/CWMonkSIMA2008.pdf')!==cw.pdf_sha256)throw Error('CW mismatch');
write('INPUT_HASH_CHECK_004.json',{at_utc:new Date().toISOString(),sources:hashrows,frozen_main_entries:main,main_all_match:true,CW_pdf_receipt_match:true,read_scope_in_separate_ledger:true});
let preservation=[];
for(let d of ['results/cb2d/CB2D-R001-20261016','results/cb2d/CB2D-R001-20261016/R002','results/cb2d/CB2D-R001-20261016/R003']){
 let mf=path.join(d,'CHECKSUMS.sha256'),entries=fs.readFileSync(mf,'utf8').replace(/^\uFEFF/,'').trim().split(/\r?\n/).map(line=>{let m=line.match(/^([a-fA-F0-9]{64})\s+(.+)$/);if(!m)throw Error('manifest line');let p=safe(path.join(d,m[2].replace(/^\*/,'')));return{path:path.relative(cwd,p).replaceAll('\\','/'),expected:m[1].toLowerCase(),actual:sha(p),matches:m[1].toLowerCase()===sha(p)};});
 if(entries.some(e=>!e.matches))throw Error('prior artifact changed');preservation.push({manifest:mf.replaceAll('\\','/'),manifest_sha256:sha(mf),entries,all_match:true});
}
let first=sha(path.join(out,'FIRST_REPORT_004.md'));if(first!=='f7c6a35c5b7f797e90de7d20639b106f0f3d3ea3174c867b451a4963243b64cf')throw Error('first report altered');
write('PRIOR_STAGE_PRESERVATION_004.json',{at_utc:new Date().toISOString(),prior_stages:preservation,R004_first_report_sha256:first,R004_first_report_unchanged:true,old_files_written:false});
console.log(JSON.stringify({source_files_hashed:hashrows.length,frozen_MAIN003_entries:main.length,main_all_match:true,old_manifest_entries_checked:preservation.reduce((s,m)=>s+m.entries.length,0),all_old_entries_match:true,first_report_unchanged:true}));
