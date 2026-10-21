'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out=path.resolve('results/cb2d/CB2D-R001-20261016/R005'),src=path.resolve('input/inbox/R_FIFTH_INPUT/C_003'),replay=path.join(out,'replay');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
function write(p,o){fs.writeFileSync(p,JSON.stringify(o,null,2)+'\n',{flag:'wx'});}
let m=JSON.parse(fs.readFileSync(path.join(src,'FROZEN_MANIFEST.json'),'utf8').replace(/^\uFEFF/,''));
let entries=m.files.map(e=>{let p=path.resolve(src,e.path);if(!p.startsWith(src+path.sep))throw Error('input path');let present=fs.existsSync(p),actual=present?sha(p):null;return{...e,present,actual,matches:actual===e.sha256,bytes_match:present&&fs.statSync(p).size===e.bytes};});
write(path.join(out,'INPUT_HASH_CHECK_005.json'),{at_utc:new Date().toISOString(),manifest_sha256:sha(path.join(src,'FROZEN_MANIFEST.json')),entries,all_match:entries.every(e=>e.matches&&e.bytes_match),body_read_not_implied_by_hash:true});
if(entries.some(e=>!e.matches||!e.bytes_match))throw Error('input missing or mismatch');
fs.mkdirSync(replay);
let needed=['source_certificate_attempt_003.js','dd_source_003.js','exact_constants_003.js','finite_enclosures_003.js','analytic_budget_003.js','round_majorants_003.js','full_round_budget_003.js','arithmetic_range_audit_003.js','arithmetic_angle_audit_003.js','final_enclosure_003.js','source_seed_N256_T7_003.json'];
let copied=needed.map(n=>{fs.copyFileSync(path.join(src,n),path.join(replay,n),fs.constants.COPYFILE_EXCL);let s=sha(path.join(replay,n));if(s!==sha(path.join(src,n)))throw Error('copy mismatch');return{path:n,sha256:s,unchanged:true};});
let expected=entries.filter(e=>/_output_003\.json$/.test(e.path)||e.path==='source_residual_N1280_T24_003.json').map(e=>({path:e.path,sha256:e.sha256,bytes:e.bytes}));
write(path.join(out,'REPLAY_INPUTS_AND_EXPECTED_005.json'),{at_utc:new Date().toISOString(),copied,expected,seed_solve_will_not_run:true,external_full_text_copied:false});
let preservation=[];
for(let suffix of ['', '/R002','/R003','/R004']){
 let d=path.resolve('results/cb2d/CB2D-R001-20261016'+suffix),mf=path.join(d,'CHECKSUMS.sha256');
 let rows=fs.readFileSync(mf,'utf8').replace(/^\uFEFF/,'').trim().split(/\r?\n/).map(l=>{let a=l.match(/^([a-f0-9]{64})\s+(.+)$/i);if(!a)throw Error('manifest');let p=path.resolve(d,a[2].replace(/^\*/,''));if(!p.startsWith(root+path.sep))throw Error('old path');let actual=sha(p);return{path:path.relative(root,p),expected:a[1].toLowerCase(),actual,matches:actual===a[1].toLowerCase()};});
 if(rows.some(r=>!r.matches))throw Error('prior stage mismatch');preservation.push({manifest:path.relative(root,mf),manifest_sha256:sha(mf),rows,all_match:true});
}
write(path.join(out,'PRIOR_STAGE_PRESERVATION_005.json'),{at_utc:new Date().toISOString(),preservation,first_report_sha256:sha(path.join(out,'FIRST_REPORT_005.md')),old_writes:false});
console.log(JSON.stringify({input_entries:entries.length,all_input_match:true,copied:copied.length,old_entries:preservation.reduce((s,x)=>s+x.rows.length,0)}));
