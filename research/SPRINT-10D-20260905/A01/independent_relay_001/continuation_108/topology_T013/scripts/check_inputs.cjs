// Read-only frozen-input byte check. This does not audit mathematical validity.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out='results/c018_topology/T013/evidence/INPUT_INTEGRITY.json';
const manifest=JSON.parse(fs.readFileSync('INPUT_MANIFEST_C108.json','utf8'));
const rows=manifest.entries.map(e=>{
 const full=path.resolve(root,e.staged_path);
 if(!full.startsWith(root+path.sep))throw Error('Outside workspace path');
 const bytes=fs.readFileSync(full),sha=crypto.createHash('sha256').update(bytes).digest('hex');
 return {path:e.staged_path,bytes:bytes.length,sha256:sha,expected_bytes:e.bytes,expected_sha256:e.sha256,match:sha===e.sha256&&bytes.length===e.bytes};
});
const result={utc:new Date().toISOString(),manifest:'INPUT_MANIFEST_C108.json',baseline:manifest.baseline,count:rows.length,all_match:rows.every(r=>r.match),proof_audit:false,entries:rows};
fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n',{flag:'wx'});
process.stdout.write(JSON.stringify({count:result.count,all_match:result.all_match,output:out})+'\n');
if(!result.all_match)process.exitCode=1;
