'use strict';
// R participating review: reproduce only the frozen polynomial algebra.
const fs=require('fs'),path=require('path'),crypto=require('crypto'),cp=require('child_process');
const dir=__dirname,root=path.resolve(dir,'../..'),source=path.join(root,'input/inbox/P_002/ALGEBRA_REPLAY_002.mjs');
const text=fs.readFileSync(source,'utf8'),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const copy=text.replace('./ALGEBRA_OUTPUT_002.json','./P002_ALGEBRA_OUTPUT_004.json');
if(copy===text||copy.replace('./P002_ALGEBRA_OUTPUT_004.json','./ALGEBRA_OUTPUT_002.json')!==text)throw Error('path-only replacement failed');
const name='P002_ALGEBRA_REPLAY_004.mjs';
for(const n of [name,'P002_ALGEBRA_OUTPUT_004.json','P002_ALGEBRA_STDOUT_004.log','P002_ALGEBRA_STDERR_004.log','P002_ALGEBRA_RECEIPT_004.json'])if(fs.existsSync(path.join(dir,n)))throw Error('refusing overwrite '+n);
fs.writeFileSync(path.join(dir,name),copy);
const started=new Date().toISOString(),r=cp.spawnSync(process.execPath,[name],{cwd:dir,encoding:'utf8',windowsHide:true});
fs.writeFileSync(path.join(dir,'P002_ALGEBRA_STDOUT_004.log'),r.stdout||'');
fs.writeFileSync(path.join(dir,'P002_ALGEBRA_STDERR_004.log'),r.stderr||'');
const report=JSON.parse(fs.readFileSync(path.join(dir,'P002_ALGEBRA_OUTPUT_004.json'))),original=JSON.parse(fs.readFileSync(path.join(root,'input/inbox/P_002/ALGEBRA_OUTPUT_002.json')));
const receipt={started_utc:started,finished_utc:new Date().toISOString(),node:process.version,exit_code:r.status,signal:r.signal,source_sha256:sha(text),copy_sha256:sha(copy),change:'output filename only',predicates_identical:JSON.stringify(report.predicates)===JSON.stringify(original.predicates),predicate_count:report.predicate_count,all_passed:report.all_passed,scope:'implementation replay of P polynomial code only; independent mathematical derivation is in the review; no PDE or terminal verification'};
fs.writeFileSync(path.join(dir,'P002_ALGEBRA_RECEIPT_004.json'),JSON.stringify(receipt,null,2));console.log(JSON.stringify(receipt,null,2));
if(r.status!==0||!receipt.all_passed||!receipt.predicates_identical)process.exitCode=1;
