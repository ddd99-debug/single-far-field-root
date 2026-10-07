// R1 clarification audit only. No frozen code is executed.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const root = process.cwd();
const rel = 'results/c018_topology/T004/';
const own = path.resolve(root, rel, 'reviews/R1');
const hash = b => crypto.createHash('sha256').update(b).digest('hex');
function at(dir, name) {
  const p = path.resolve(dir, name);
  if (!p.startsWith(path.resolve(dir) + path.sep)) throw Error('Path escape');
  return p;
}
function bind(p) { const b = fs.readFileSync(p); return {bytes:b.length, sha256:hash(b)}; }
function verifyPacket(name, expected) {
  const dir = path.resolve(root, rel, name);
  const manifest = bind(at(dir, 'MANIFEST.json'));
  if (manifest.sha256 !== expected) throw Error('Manifest mismatch');
  const parsed = JSON.parse(fs.readFileSync(at(dir, 'MANIFEST.json'), 'utf8'));
  const entries = parsed.entries.map(e => {
    if (/(^|\/)reviews\//i.test(e.path)) throw Error('Peer access forbidden');
    const actual = bind(at(dir,e.path));
    const matches = actual.bytes === e.bytes && actual.sha256 === e.sha256;
    if (!matches) throw Error('Entry mismatch: '+e.path);
    return {path:e.path, ...actual, matches};
  });
  return {directory:rel+name+'/', manifest, entries, all_match:true};
}
function lineDiff(oldText,newText) {
  const a=oldText.split(/\r?\n/), b=newText.split(/\r?\n/);
  const dp=Array.from({length:a.length+1},()=>new Uint32Array(b.length+1));
  for(let i=a.length-1;i>=0;i--) for(let j=b.length-1;j>=0;j--)
    dp[i][j]=a[i]===b[j]?dp[i+1][j+1]+1:Math.max(dp[i+1][j],dp[i][j+1]);
  let i=0,j=0; const changes=[];
  while(i<a.length || j<b.length) {
    if(i<a.length && j<b.length && a[i]===b[j]) {i++;j++;}
    else if(j<b.length && (i===a.length || dp[i][j+1]>=dp[i+1][j])) changes.push({operation:'add',new_line:++j,text:b[j-1]});
    else changes.push({operation:'remove',old_line:++i,text:a[i-1]});
  }
  return changes;
}
const base=verifyPacket('review_packet01','168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f');
const next=verifyPacket('review_packet02','2c40bb1a797a33ce35eea343d8491c3187b0d37d862a21c7317008ccf67a425c');
const checksumText=fs.readFileSync(at(own,'CHECKSUMS.sha256'),'utf8');
const protectedFiles=checksumText.trim().split(/\r?\n/).map(line=>{
  const m=line.match(/^([0-9a-f]{64})\s+(.+)$/); if(!m)throw Error('Checksum syntax');
  const actual=bind(at(own,m[2]));
  if(actual.sha256!==m[1])throw Error('Preserved original differs: '+m[2]);
  return {path:m[2],...actual,original_checksum_matches:true};
});
protectedFiles.push({path:'CHECKSUMS.sha256',...bind(at(own,'CHECKSUMS.sha256'))});
const ledger=JSON.parse(fs.readFileSync(path.resolve(root,rel,'review_packet02/CHANGE_BINDINGS.json'),'utf8'));
const changes=ledger.changes.map(row=>{
  const old=base.entries.find(e=>e.path==='lead/'+row.path);
  const current=next.entries.find(e=>e.path===row.path);
  if(!old||!current)return {path:row.path,status:'OUTSIDE_COMPOSED_LEAD_FILES_NOT_INSPECTED',ledger:row};
  const a=fs.readFileSync(path.resolve(root,base.directory,old.path),'utf8');
  const b=fs.readFileSync(path.resolve(root,next.directory,current.path),'utf8');
  return {path:row.path,actual_base:old,actual_new:current,
    ledger_before_matches_base:row.before_sha256===old.sha256 && row.before_bytes===old.bytes,
    ledger_after_matches_new:row.after_sha256===current.sha256 && row.after_bytes===current.bytes,
    ledger:row,direct_base_to_new_line_diff:lineDiff(a,b)};
});
const result={checked_utc:new Date().toISOString(),base,new_packet:next,protected_original_files:protectedFiles,changes};
fs.writeFileSync(at(own,'ADDENDUM02_INTEGRITY.json'),JSON.stringify(result,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({base_matches:base.entries.length,new_matches:next.entries.length,protected_originals:protectedFiles.length,changes},null,2));
