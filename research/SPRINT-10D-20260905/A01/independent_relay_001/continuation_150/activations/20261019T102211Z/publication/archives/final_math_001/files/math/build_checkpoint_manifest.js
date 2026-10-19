// A local byte snapshot only. Reading bytes for hashes does not claim mathematical reading.
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const base=process.cwd(),root='results/c150/',manifest=root+'ARTIFACT_MANIFEST.json',checksums=root+'CHECKSUMS.sha256';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
if(process.argv.includes('--verify')){
 const lines=fs.readFileSync(checksums,'utf8').trim().split(/\r?\n/);let n=0;
 for(const line of lines){const m=line.match(/^([a-f0-9]{64})  (.+)$/);if(!m)throw Error('Bad checksum line');if(sha(fs.readFileSync(m[2]))!==m[1])throw Error('Snapshot mismatch: '+m[2]);n++;}
 console.log(JSON.stringify({mode:'VERIFY_SNAPSHOT',files:n,pass:true,mathematical_verification:false}));process.exit(0);
}
const list=[];
function walk(p){for(const e of fs.readdirSync(p,{withFileTypes:true})){const q=p+'/'+e.name;if(e.isDirectory())walk(q);else if(e.isFile())list.push(q);}}
for(const p of ['results/c150','memory/c150','data/c150.refs'])walk(p);
list.push('AGENTS.md','data/c150.md');
const reads=JSON.parse(fs.readFileSync(root+'READ_SCOPE.json','utf8'));
for(const x of reads.additional)if(x.path.startsWith('.agents/'))list.push(x.path);
const uniq=[...new Set(list)].filter(p=>p!==manifest&&p!==checksums).sort();
const records=uniq.map(p=>{const abs=path.resolve(base,p);if(!abs.startsWith(base+path.sep))throw Error('Outside workspace: '+p);const b=fs.readFileSync(p);return {path:p,bytes:b.length,sha256:sha(b),snapshot_only:true,operational_owner:p.includes('/review_')&&/\/(NATIVE_|ACTUAL_RESPONSE|ACCEPTANCE|OWNED_PROCESS|PRE_SUBMISSION)/.test(p)?'coordinator':'local artifact',mathematical_read_claim:false};});
const frozen=[];
for(let i=1;i<=7;i++){
 const d=root+'review_'+String(i).padStart(3,'0')+'/',f=d+'CHECKSUMS.sha256';
 for(const line of fs.readFileSync(f,'utf8').trim().split(/\r?\n/)){const m=line.match(/^([a-f0-9]{64})  (.+)$/);if(!m)throw Error('Bad frozen checksum');const p=d+m[2];if(sha(fs.readFileSync(p))!==m[1])throw Error('Frozen bytes changed: '+p);frozen.push({path:p,pass:true});}
}
const at=new Date().toISOString(),state=JSON.parse(fs.readFileSync(root+'STATE_DELTA.json','utf8'));
fs.writeFileSync(manifest,JSON.stringify({utc:at,scope:'Exact local snapshot of all C150 result/memory/reference files plus input, native AGENTS and read local skills; no external files',verdict:'CHECKPOINT',review007_status:state.review_007.status,backend_attestation:'UNKNOWN',hashing_is_not_mathematical_reading:true,read_scope:'results/c150/READ_SCOPE.json',self_reference_policy:'Manifest excludes itself and root CHECKSUMS; CHECKSUMS includes manifest and excludes itself',pending_runtime_files:'Coordinator-owned operation files may be added or changed after this snapshot; regenerate only after reading any actual new return',frozen_packet_byte_checks:frozen,records},null,2)+'\n');
const rows=records.map(x=>x.sha256+'  '+x.path);rows.push(sha(fs.readFileSync(manifest))+'  '+manifest);fs.writeFileSync(checksums,rows.join('\n')+'\n');
for(const rec of records)if(sha(fs.readFileSync(rec.path))!==rec.sha256)throw Error('File changed during snapshot: '+rec.path);
console.log(JSON.stringify({utc:at,files:records.length+1,frozen_files_verified:frozen.length,review007:state.review_007.status,manifest,checksums,pass:true}));
