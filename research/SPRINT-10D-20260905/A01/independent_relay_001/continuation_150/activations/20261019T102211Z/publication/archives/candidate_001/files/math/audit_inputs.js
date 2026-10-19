// Offline byte bindings only. Reading bytes here is not mathematical reading.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(), refs='data/c150.refs', out='results/c150';
const read=p=>fs.readFileSync(path.join(root,p));
const json=p=>JSON.parse(read(p).toString('utf8').replace(/^\uFEFF/,''));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const must=(ok,msg)=>{if(!ok)throw Error(msg)};
const sources=json(refs+'/FIXED_SOURCE_MAP.json');
const checked=sources.map(s=>{const p=path.resolve(root,s.local);must(p.startsWith(root+path.sep),'path boundary');const raw=read(s.local);must(raw.length===s.bytes&&sha(raw)===s.sha256,s.id);const blob=crypto.createHash('sha1').update(Buffer.from('blob '+raw.length+'\0')).update(raw).digest('hex');must(blob===s.git_blob_sha1,s.id+' blob');return {id:s.id,local:s.local,bytes:raw.length,sha256:sha(raw),exact:true};});
const fixed=fs.readdirSync(path.join(root,refs,'fixed_input')).filter(n=>fs.statSync(path.join(root,refs,'fixed_input',n)).isFile()).sort().map(n=>{const p=refs+'/fixed_input/'+n,b=read(p);return {path:p,bytes:b.length,sha256:sha(b)};});
for(const l of read(refs+'/fixed_input/CHECKSUMS.sha256').toString().trim().split(/\r?\n/)){const m=l.match(/^([a-f0-9]{64})\s+\*?(.*)$/);must(!!m,'checksum syntax');must(sha(read(refs+'/fixed_input/'+m[2]))===m[1],m[2]);}
const proof=read(refs+'/proof2'),request=json(refs+'/math_review_002_REQUEST.json');
must(Buffer.from(request.proof).equals(proof),'proof inline byte equality');
must(Buffer.from(request.statement).equals(read(refs+'/review_002_STATEMENT')),'statement inline byte equality');
const inline=request.dependencies.map(d=>{const raw=Buffer.from(d.proof_inline);must(raw.length===d.bytes&&sha(raw)===d.sha256,d.path);must(proof.includes(raw),d.path+' included');return {path:d.path,sha256:sha(raw),bytes:raw.length,bound_in_proof2:true,historical_scope:d.consumed};});
fs.writeFileSync(path.join(root,out,'INPUT_BYTE_AUDIT.json'),JSON.stringify({round:'c150',mode:'offline binding only; NOT re-verification of C149',sources:checked,fixed_input:fixed,inline_dependencies:inline,new_mathematical_acceptance:false,backend_attestation:'UNKNOWN'},null,2)+'\n');
console.log(JSON.stringify({restored_sources_checked:checked.length,fixed_files_checked:fixed.length,inline_dependencies_bound:inline.length,new_verification:false}));
