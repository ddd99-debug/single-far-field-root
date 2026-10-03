import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base=path.resolve('results/c018_topology/T008');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const readj=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''));
const initial=readj(path.join(base,'evidence/INITIAL_INPUT_CHECK.json'));
const old=readj(path.join(base,'evidence/OLD_BOUNDARY_HASHES.json'));
const check=(p,hash,bytes)=>{if(!fs.existsSync(p))return {path:p,match:false,reason:'missing'};const b=fs.readFileSync(p);return {path:p,match:sha(b)===hash&&(bytes===undefined||bytes===b.length),actual_sha256:sha(b),actual_bytes:b.length};};
const oldChecks=old.files.map(f=>check(f.path,f.sha256,f.bytes));
const inputChecks=initial.checks.map(f=>check(f.staged_path,f.sha256,f.bytes));
const packetChecks=[];
for(const packet of ['submission01','submission02'])for(const f of readj(path.join(base,packet,'BINDING.json')).files)packetChecks.push({...check(path.join(base,packet,f.path),f.sha256,f.bytes),packet});
const report={utc:new Date().toISOString(),scope:'Read-only byte integrity, not mathematical verification',protected_count:oldChecks.length,input_count:inputChecks.length,packet_file_count:packetChecks.length,all_match:[...oldChecks,...inputChecks,...packetChecks].every(f=>f.match),old_failures:oldChecks.filter(f=>!f.match),input_failures:inputChecks.filter(f=>!f.match),packet_failures:packetChecks.filter(f=>!f.match)};
const label=process.argv[2]||'CHECKPOINT';
fs.writeFileSync(path.join(base,'evidence',label+'_INTEGRITY.json'),JSON.stringify(report,null,2)+'\n',{flag:'wx'});
// Preserve mathematical outputs as .txt aliases, never alias private streams or public papers.
const mathSources=[
 'lead/radial_exact_polynomials.output.txt',
 'authors/A/exact_legendre_check.stdout.txt','authors/A/exact_legendre_check.stderr.txt',
 'authors/B/EXACT_CHECKS.json','authors/B/exact_checks_powershell.stdout.txt',
 'authors/B/exact_checks_powershell.stderr.txt','authors/B/exact_checks.stdout.txt','authors/B/exact_checks.stderr.txt',
 'authors/C/exact_checks.json','authors/C/EXACT_RUN_RECEIPT.json'
];
for(const r of ['R1','R2']){
 const dir=path.join(base,'reviews',r);
 if(fs.existsSync(dir)){
  const walk=p=>{for(const n of fs.readdirSync(p)){const f=path.join(p,n);if(fs.statSync(f).isDirectory()){if(!/downloads|raw/i.test(n))walk(f);}else if(/radial_exact_polynomials\.output\.txt$/.test(n))mathSources.push(path.relative(base,f).replaceAll('\\','/'));}};
  walk(dir);
 }
}
const aliasDir=path.join(base,'evidence','math_output_aliases');fs.mkdirSync(aliasDir,{recursive:true});
const aliases=[];
for(const rel of mathSources){const src=path.join(base,rel);if(!fs.existsSync(src)){aliases.push({source:rel,status:'PATH_NOT_PRESENT_NOT_INVENTED'});continue;}const b=fs.readFileSync(src),h=sha(b),stem=rel.replace(/[^A-Za-z0-9._-]/g,'_');const parts=[];for(let i=0,part=1;i<b.length||i===0;i+=900000,part++){const chunk=b.subarray(i,Math.min(i+900000,b.length));const name=stem+'.part'+String(part).padStart(3,'0')+'.txt';const dest=path.join(aliasDir,name);if(fs.existsSync(dest)){if(!fs.readFileSync(dest).equals(chunk))throw Error('existing alias differs: '+dest);}else fs.writeFileSync(dest,chunk,{flag:'wx'});parts.push({path:'evidence/math_output_aliases/'+name,bytes:chunk.length,sha256:sha(chunk)});if(!b.length)break;}aliases.push({source:rel,bytes:b.length,sha256:h,scope:'Literal exact math output or failed math launch stream only; no proof-service acceptance',concat_order:parts.map(p=>p.path),parts});}
fs.writeFileSync(path.join(base,'evidence',label+'_MATH_ALIAS_BINDING.json'),JSON.stringify({utc:report.utc,concatenation:'Binary concatenate parts in concat_order to recover source bytes and full sha256',aliases},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({integrity:report,math_alias_sources:aliases.filter(x=>x.parts).length,missing_optional_paths:aliases.filter(x=>!x.parts).map(x=>x.source)},null,2));
if(!report.all_match)process.exitCode=1;
