// Byte-exact preservation and packaging inventory only; no publication.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),stage=path.resolve('results/c018_topology/T011');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const rel=p=>path.relative(stage,p).split(path.sep).join('/');
const walk=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>{const p=path.join(d,e.name);if(e.isSymbolicLink())throw Error('Symlink '+p);return e.isDirectory()?walk(p):[p];});
const dest=path.join(stage,'archive_math_aliases');if(fs.existsSync(dest))throw Error('Alias directory exists');fs.mkdirSync(dest);
const chosen=[
 {source:'authors/A/logs/REQUEST_LEDGER.json',scope:'Actual request ledger, not raw retrieval corpus or private transcript'},
 {source:'authors/C/INPUT_IDENTITY_001.log',scope:'Empty failed metadata-run output; not mathematical evidence'},
 {source:'authors/C/INPUT_IDENTITY_002.log',scope:'Input byte/composition check only, not a mathematical certificate'},
 {source:'reviews/R2/RECONSTRUCTION_LOG.jsonl',scope:'Reviewer-authored reconstruction/accounting log only, not raw model events'}
];
const aliases=[];
for(const e of chosen){const p=path.join(stage,e.source),b=fs.readFileSync(p);const name=e.source.replaceAll('/','__')+'.txt';const parts=[];const n=Math.max(1,Math.ceil(b.length/900000));for(let i=0;i<n;i++){const fn=n===1?name:name+'.part'+String(i+1).padStart(3,'0')+'.txt';const data=b.subarray(i*900000,Math.min(b.length,(i+1)*900000));fs.writeFileSync(path.join(dest,fn),data,{flag:'wx'});parts.push({path:'archive_math_aliases/'+fn,bytes:data.length,sha256:sha(data)});}const rebuilt=Buffer.concat(parts.map(p=>fs.readFileSync(path.join(stage,p.path))));if(!rebuilt.equals(b))throw Error('Alias mismatch');aliases.push({...e,original_bytes:b.length,original_sha256:sha(b),concatenate_in_list_order:parts});}
const local=walk(stage).filter(p=>{const r=rel(p);return /(?:^|\/)(?:downloads|LOCAL_ONLY|\.public_local_only)(?:\/|$)/i.test(r)||/LOCAL_ONLY/i.test(r)||/(?:SEARCH\d*|WEB\d*|SEARCH_RETURN|WEB_RETURN|LEAD_SEARCH02)/i.test(path.basename(p))&&!/REQUEST|LOG\.md|ACCOUNT/i.test(path.basename(p));}).map(p=>{const b=fs.readFileSync(p);return {path:rel(p),bytes:b.length,sha256:sha(b),policy:'LOCAL_ONLY public corpus/retrieval, not intended archive'};});
const large=walk(stage).filter(p=>fs.statSync(p).size>1000000).map(p=>({path:rel(p),bytes:fs.statSync(p).size,policy:local.some(e=>e.path===rel(p))?'LOCAL_ONLY':'REVIEW_BEFORE_ARCHIVE'}));
const report={utc:new Date().toISOString(),aliases,local_only:local,files_over_curator_limit:large,source_files_modified:false,public_papers_aliased:false,private_model_streams_aliased:false,mathematical_certificate_programs:0};
fs.writeFileSync(path.join(stage,'ARCHIVE_SCOPE_AND_ALIASES.json'),JSON.stringify(report,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({aliases:aliases.length,local_only:local.length,large,all_aliases_byte_exact:true},null,2));
