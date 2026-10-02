// Explicit packet byte binding. Writes only within this script's author round2 directory.
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname,sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
function inventory(dir,prefix=''){let out=[];for(const e of fs.readdirSync(dir,{withFileTypes:true})){const rel=prefix+e.name;if(e.isDirectory())out.push(...inventory(path.join(dir,e.name),rel+'/'));else if(e.isFile()&&!['BINDING.json','CHECKSUMS.sha256'].includes(rel))out.push(rel);}return out.sort();}
const names=inventory(root),files=names.map(p=>({path:p,bytes:fs.statSync(path.join(root,p)).size,sha256:sha(path.join(root,p))}));
const core=['STATEMENT.md','PROOF.md','JET_COMPATIBILITY.md','CLOSED_FORM_IDENTITY.md','ORIGINAL_PLANE_MATCHING.md','DEPENDENCY_SCOPE.md'];
const binding={schema:'C097.author.round2.byte_binding.v1',frozen_utc:new Date().toISOString(),role:'C',branch_id:'C097-C-round2-reflected-rational',
 same_native_id:'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',terminal_verdict:'CHECKPOINT',
 author_object:'Complete scoped shifted-reflection all-scale exclusion with supported real controls',
 review_status:'NOT_SUBMITTED by author',verifier_status:'NOT_SUBMITTED by author',CB:'UNRESOLVED',SC:'UNRESOLVED',
 core:Object.fromEntries(core.map(n=>[n,files.find(f=>f.path===n).sha256])),
 scope:'Every listed file is bound. BINDING.json is itself covered by CHECKSUMS.sha256. The checksum manifest excludes only itself.',
 files};
fs.writeFileSync(path.join(root,'BINDING.json'),JSON.stringify(binding,null,2)+'\n');
const manifest=[...files.map(f=>({path:f.path,sha256:f.sha256})),{path:'BINDING.json',sha256:sha(path.join(root,'BINDING.json'))}].sort((a,b)=>a.path.localeCompare(b.path));
fs.writeFileSync(path.join(root,'CHECKSUMS.sha256'),manifest.map(f=>f.sha256+'  '+f.path).join('\n')+'\n');
let mismatches=[];for(const e of manifest)if(sha(path.join(root,e.path))!==e.sha256)mismatches.push(e.path);
console.log(JSON.stringify({frozen_utc:binding.frozen_utc,bound_files:manifest.length,core:binding.core,binding_sha256:sha(path.join(root,'BINDING.json')),checksums_sha256:sha(path.join(root,'CHECKSUMS.sha256')),readback_mismatches:mismatches},null,2));
if(mismatches.length)process.exitCode=1;

