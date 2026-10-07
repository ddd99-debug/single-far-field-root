import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const stage=path.resolve('results/c018_topology/T006');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const roles=[];
for(const role of ['R1','R2']){
 const base=path.join(stage,'reviews',role),lines=fs.readFileSync(path.join(base,'CHECKSUMS.sha256'),'utf8').trim().split(/\r?\n/);
 const checks=lines.map(l=>{const m=l.match(/^([0-9a-f]{64})\s+(.+)$/i);if(!m)throw Error('bad checksum');const p=path.resolve(base,m[2]);if(!p.startsWith(base+path.sep))throw Error('unsafe checksum target');return {path:m[2],match:sha(fs.readFileSync(p))===m[1].toLowerCase()};});roles.push({role,files:checks.length,all_match:checks.every(x=>x.match),checks});
}
const original=path.join(stage,'reviews','R1','exact_checks.final_tool_response.json');
const response=JSON.parse(fs.readFileSync(original,'utf8'));const stdout=Buffer.from(response.output,'utf8');
const alias=path.join(stage,'evidence','R1_EXACT_POLYNOMIAL_OUTPUT.txt');fs.writeFileSync(alias,stdout,{flag:'wx'});
const previous=path.join(stage,'reviews','R1','exact_checks.powershell.stdout.txt');
const aliasBinding={source:path.relative(process.cwd(),original).replaceAll('\\','/'),source_sha256:sha(fs.readFileSync(original)),json_pointer:'/output',alias:path.relative(process.cwd(),alias).replaceAll('\\','/'),bytes:stdout.length,sha256:sha(stdout),alias_byte_exact_to_returned_output_string:true,reviewer_saved_stdout_sha256:sha(fs.readFileSync(previous)),reviewer_saved_stdout_equals_returned_output_bytes:fs.readFileSync(previous).equals(stdout),scope:'Finite exact polynomial identities and byte comparisons only; no infinite-tail/whole-theorem certificate. No arithmetic replay.'};
fs.writeFileSync(path.join(stage,'evidence','R1_MATH_ALIAS_BINDING.json'),JSON.stringify(aliasBinding,null,2)+'\n',{flag:'wx'});
const pathReceipt=JSON.parse(fs.readFileSync(path.join(stage,'evidence','R2_PATH_PRESERVATION.json'),'utf8'));
const preserved=pathReceipt.files.map(x=>({original_path:x.original_path,stage_copy:x.stage_copy,original_unchanged:sha(fs.readFileSync(x.original_path))===x.sha256,stage_copy_unchanged:sha(fs.readFileSync(x.stage_copy))===x.sha256}));
const result={utc:new Date().toISOString(),review_checks:roles,R1_output_alias:aliasBinding,R2_original_and_copy_checks:preserved};
fs.writeFileSync(path.join(stage,'evidence','FINAL_REVIEW_INTEGRITY.json'),JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({review_checks:roles.map(({role,files,all_match})=>({role,files,all_match})),R1_output_alias:aliasBinding,R2_all_originals_and_copies_unchanged:preserved.every(x=>x.original_unchanged&&x.stage_copy_unchanged)},null,2));
if(roles.some(x=>!x.all_match)||preserved.some(x=>!x.original_unchanged||!x.stage_copy_unchanged))process.exitCode=1;
