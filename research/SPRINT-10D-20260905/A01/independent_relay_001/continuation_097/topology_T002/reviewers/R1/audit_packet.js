'use strict';
// R1 read-only packet check. All writes are confined to this script's directory.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),cp=require('node:child_process'),assert=require('node:assert/strict');
const out=__dirname,packet=path.resolve(out,'../../evidence/submission01_shifted');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const bindings=JSON.parse(fs.readFileSync(path.join(packet,'BINDING.json'),'utf8'));
let reads=[];
for(const entry of bindings.files){const f=path.resolve(packet,entry.path);assert(f.startsWith(packet+path.sep));const bytes=fs.readFileSync(f);const row={path:entry.path,bytes:bytes.length,sha256:sha(bytes),expected:entry.sha256};assert.equal(row.sha256,entry.sha256);assert.equal(row.bytes,entry.bytes);reads.push(row);}
const bindingBytes=fs.readFileSync(path.join(packet,'BINDING.json'));
reads.push({path:'BINDING.json',bytes:bindingBytes.length,sha256:sha(bindingBytes)});
const proof=fs.readFileSync(path.join(packet,'PROOF.md'),'utf8');
const request=JSON.parse(fs.readFileSync(path.join(packet,'REQUEST.json'),'utf8'));
const requestStrings=Object.entries(request).filter(([,v])=>typeof v==='string').map(([key,v])=>({key,length:v.length,equalsFrozenProof:v===proof,equalsFrozenStatement:v===fs.readFileSync(path.join(packet,'STATEMENT.md'),'utf8')}));
const commands=[['edge_compatibility_general.js',['2','6','10'],'general_edge_compatibility.json'],['edge_identity_general.js',[],'edge_identity_general.json'],['edge_closed_form.js',[],'edge_closed_form.json'],['geometry_moments_shifted.js',[],'geometry_moments_shifted.json']];
const reruns=[];
for(const[script,args,expected]of commands){const r=cp.spawnSync(process.execPath,[path.join(packet,'author_sources',script),...args],{cwd:out,encoding:'utf8',timeout:30000});fs.writeFileSync(path.join(out,script+'.stdout.json'),r.stdout||'');fs.writeFileSync(path.join(out,script+'.stderr.txt'),r.stderr||'');assert.equal(r.status,0);const actual=JSON.parse(r.stdout),record=JSON.parse(fs.readFileSync(path.join(packet,'author_sources/evidence',expected),'utf8'));assert.deepEqual(actual,record);reruns.push({script,args,exit_status:r.status,stderr_empty:!r.stderr,parsed_output_equals_frozen:true});}
const sourceMatches=[];
for(const file of ['edge_compatibility.js','edge_compatibility_general.js','edge_identity_general.js','edge_closed_form.js','geometry_moments_shifted.js']){const heading='## Source: '+file;const start=proof.indexOf(heading);assert(start>=0);const codeStart=proof.indexOf('```javascript',start)+'```javascript'.length,codeEnd=proof.indexOf('```',codeStart);const embedded=proof.slice(codeStart,codeEnd).replace(/\r\n/g,'\n').trim();const local=fs.readFileSync(path.join(packet,'author_sources',file),'utf8').replace(/\r\n/g,'\n').trim();assert.equal(embedded,local);sourceMatches.push({file,embedded_equals_file_ignoring_terminal_whitespace_and_CRLF:true});}
const report={role:'NONAUTHOR_R1',packet:'results/c018_topology/T002/evidence/submission01_shifted',read_hashes:reads,request_keys:Object.keys(request),request_string_binding_checks:requestStrings,sourceMatches,reruns};
fs.writeFileSync(path.join(out,'READ_HASHES.json'),JSON.stringify(reads,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
