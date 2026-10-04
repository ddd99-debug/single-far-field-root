'use strict';
const fs=require('fs'), path=require('path'), crypto=require('crypto'), cp=require('child_process');
const out=__dirname, packet=path.resolve(out,'../../packet001');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const bindings=JSON.parse(fs.readFileSync(path.join(packet,'SOURCE_BINDINGS.json'),'utf8'));
const checked=bindings.map(b=>{
  const raw=fs.readFileSync(path.join(packet,b.copy));
  let r={path:b.copy,bytes:raw.length,sha256:hash(raw),expected:b.sha256};
  r.matches=r.sha256===b.sha256&&raw.length===b.bytes;
  if(b.kind==='single_path_only_replacement'){
    const text=raw.toString('utf8');
    r.path_replacement_count=text.split(b.to).length-1;
    r.reconstructed_original_sha256=hash(Buffer.from(text.replace(b.to,b.from),'utf8'));
    r.original_hash_matches=r.reconstructed_original_sha256===b.original_sha256;
  }
  return r;
});
const manifest=fs.readFileSync(path.join(packet,'CHECKSUMS.sha256'),'utf8');
const manifestChecks=manifest.trim().split(/\r?\n/).map(line=>{
  const m=line.match(/^([a-fA-F0-9]{64})\s+\*?(.+)$/); if(!m)throw Error('bad manifest line');
  const raw=fs.readFileSync(path.join(packet,m[2]));return {path:m[2],sha256:hash(raw),matches:hash(raw)===m[1].toLowerCase()};
});
fs.writeFileSync(path.join(out,'BINDING_AUDIT.json'),JSON.stringify({utc:new Date().toISOString(),checked,manifestChecks},null,2)+'\n',{flag:'wx'});
if(checked.some(x=>!x.matches||x.original_hash_matches===false)||manifestChecks.some(x=>!x.matches))throw Error('binding mismatch');
const repro=path.join(out,'reproduction001');fs.mkdirSync(repro);
for(const name of ['trial_core_002.js','recurrence_trial_002.js','determinant_derivative_001.js','C095_CERT.json'])fs.copyFileSync(path.join(packet,'code',name),path.join(repro,name),fs.constants.COPYFILE_EXCL);
const records=[];
for(const [code,output,alias] of [['recurrence_trial_002.js','RECURRENCE_TRIAL_002.json','RECURRENCE_TRIAL_002.txt'],['determinant_derivative_001.js','DETERMINANT_DERIVATIVE_001.json','DETERMINANT_DERIVATIVE_001.txt']]){
  const start=new Date().toISOString();
  const r=cp.spawnSync(process.execPath,[code],{cwd:repro,encoding:'utf8',timeout:600000,maxBuffer:1024*1024,windowsHide:true});
  fs.writeFileSync(path.join(out,code+'.stdout.txt'),r.stdout||'',{flag:'wx'});
  fs.writeFileSync(path.join(out,code+'.stderr.txt'),r.stderr||'',{flag:'wx'});
  const raw=fs.existsSync(path.join(repro,output))?fs.readFileSync(path.join(repro,output)):null;
  const expected=fs.readFileSync(path.join(packet,'outputs',alias));
  records.push({start,end:new Date().toISOString(),command:[process.execPath,code],cwd:repro,status:r.status,signal:r.signal,error:r.error?String(r.error):null,source_sha256:hash(fs.readFileSync(path.join(repro,code))),output_sha256:raw?hash(raw):null,expected_sha256:hash(expected),byte_equal:raw?raw.equals(expected):false});
  fs.writeFileSync(path.join(out,'REPRODUCTION_LOG.json'),JSON.stringify({node:process.version,records},null,2)+'\n');
  console.log(JSON.stringify(records[records.length-1]));
  if(r.status!==0||!raw||!raw.equals(expected))process.exit(1);
}
