'use strict';
// R2 runner. Reads only the allowed packet and this R2 directory; writes only R2.
const fs=require('node:fs'), path=require('node:path'), crypto=require('node:crypto');
const assert=require('node:assert/strict'),cp=require('node:child_process');
const own=__dirname,packet=path.resolve(own,'../../evidence/submission01_shifted');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const readHashes=[];
function read(rel){const p=path.resolve(packet,rel);assert(p.startsWith(packet+path.sep));const bytes=fs.readFileSync(p);readHashes.push({path:rel,bytes:bytes.length,sha256:sha(bytes)});return bytes;}
const binding=JSON.parse(read('BINDING.json'));
// All carrying packet sources are included. AUTHOR_FREEZE_BINDING is not inspected.
const wanted=['STATEMENT.md','PROOF.md','REQUEST.json','C033_COMPLETE_SOURCE.md',...binding.files.filter(f=>f.path.startsWith('author_sources/')).map(f=>f.path)];
const contents=new Map(wanted.map(rel=>[rel,read(rel)]));
for(const row of readHashes){const bound=binding.files.find(f=>f.path===row.path);if(bound){assert.equal(row.bytes,bound.bytes);assert.equal(row.sha256,bound.sha256);}}
const expected={
 'STATEMENT.md':'4849d86d48adb912295db45b0fd459681c8f8ef5c43ac17207fbd864a7387af2',
 'PROOF.md':'25c3e8fd1d19aa94f3cc3fdd1b60019336f714142d2f496f7a5a6a773e043f32',
 'REQUEST.json':'a3283a92f0d52f5e365313eafe50162294e6c1d14ccfb084cb08cd1b10d97ae8'};
for(const[rel,h]of Object.entries(expected))assert.equal(sha(contents.get(rel)),h);
const req=JSON.parse(contents.get('REQUEST.json'));
assert(Buffer.from(req.statement).equals(contents.get('STATEMENT.md')),'request statement differs');
assert(Buffer.from(req.proof).equals(contents.get('PROOF.md')),'request proof differs');
const proof=contents.get('PROOF.md').toString();
const checks=[];
for(const file of ['edge_compatibility.js','edge_compatibility_general.js','edge_identity_general.js','edge_closed_form.js','geometry_moments_shifted.js']){
 const block=proof.split('## Source: '+file)[1];assert(block);const code=block.split('```')[1].replace(/^[^\r\n]*\r?\n/,'');
 assert.equal(code.trim(),contents.get('author_sources/'+file).toString().trim(),'inline code mismatch: '+file);checks.push({file,inline_source_matches:true});
}
fs.writeFileSync(path.join(own,'READ_HASHES.json'),JSON.stringify({packet_relative_to_generation:'results/c018_topology/T002/evidence/submission01_shifted',files:readHashes,binding_entries_verified:true,request_strings_byte_equal:true,inline_code:checks},null,2)+'\n');
function execute(label,file,args=[]){const before=Date.now(),res=cp.spawnSync(process.execPath,[file,...args],{cwd:own,encoding:null,timeout:60000,maxBuffer:16*1024*1024});fs.writeFileSync(path.join(own,label+'.stdout.json'),res.stdout||Buffer.alloc(0));fs.writeFileSync(path.join(own,label+'.stderr.txt'),res.stderr||Buffer.alloc(0));assert.equal(res.status,0,label+' failed');assert(!res.error,label+' execution error');return {data:JSON.parse(res.stdout),meta:{label,command:[process.execPath,file,...args],exit_code:res.status,elapsed_ms:Date.now()-before,stdout_sha256:sha(res.stdout),stderr_sha256:sha(res.stderr)}};}
const runs=[];
const independent=execute('independent_reconstruction',path.join(own,'independent_reconstruction.js'));runs.push(independent.meta);
const authors=[['author_cartesian','edge_compatibility_general.js','general_edge_compatibility.json'],['author_harmonic','edge_identity_general.js','edge_identity_general.json'],['author_closed_form','edge_closed_form.js','edge_closed_form.json'],['author_moments','geometry_moments_shifted.js','geometry_moments_shifted.json']];
for(const[label,file,output]of authors){const result=execute(label,path.join(packet,'author_sources',file));assert.deepEqual(result.data,JSON.parse(contents.get('author_sources/evidence/'+output)));result.meta.output_matches_packet_json=true;runs.push(result.meta);}
const ownMoments=independent.data.moments,authorMoments=JSON.parse(contents.get('author_sources/evidence/geometry_moments_shifted.json')).moments;
for(const[k,v]of Object.entries(ownMoments)){assert.equal(v.polynomial.replaceAll('tau','A0'),authorMoments[k].polynomial);assert.equal(v.interval.lower,authorMoments[k].interval.lower);assert.equal(v.interval.upper,authorMoments[k].interval.upper);}
fs.writeFileSync(path.join(own,'RUN_LOG.json'),JSON.stringify({node_version:process.version,timestamp_utc:new Date().toISOString(),runs,all_author_replays_match:true,independent_all_moment_polynomials_match:true,independent_symbolic_difference:independent.data.universal_identity_difference,independent_Q_cleared_degree:independent.data.Q_cleared_n_degree,service_called:false},null,2)+'\n');
console.log(JSON.stringify({read_files:readHashes.length,request_bytes_match:true,all_replays_match:true,independent_symbolic_difference:independent.data.universal_identity_difference,independent_Q_cleared_degree:independent.data.Q_cleared_n_degree},null,2));
