// Freeze byte identities of the scoped candidate; does not perform verification.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.resolve(__dirname,'../../..');
const dir=path.join(root,'results/c154/candidate_001');
const source=fs.readFileSync(path.join(root,'data/c154.refs/c153_proof.md'));
const start=Buffer.from('# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md');
const end=Buffer.from('# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md');
const i=source.indexOf(start),j=source.indexOf(end,i);
if(i<0||j<0)throw Error('carrying body missing');
const body=source.subarray(i,j+end.length);
const carrying=path.join(dir,'CARRYING_FOUNDATION.md');
if(fs.existsSync(carrying)&&!fs.readFileSync(carrying).equals(body))throw Error('would change frozen dependency');
fs.writeFileSync(carrying,body);
const names=['STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE.md','UNPROVED.md','CARRYING_FOUNDATION.md'];
const objects=names.map(name=>{const b=fs.readFileSync(path.join(dir,name));
 return {path:`results/c154/candidate_001/${name}`,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex')};});
const receipt={status:'FROZEN_AUTHOR_CANDIDATE',independent_verification:'NOT_RUN',
  frozen_at:new Date().toISOString(),objects,source_slice:{source:'data/c154.refs/c153_proof.md',
  byte_start:i,byte_end_exclusive:j+end.length,normalization:'none; exact source bytes'}};
const target=path.join(dir,'FREEZE.json');
if(fs.existsSync(target))throw Error('freeze receipt already exists; use new candidate for revisions');
fs.writeFileSync(target,JSON.stringify(receipt,null,2)+'\n');
console.log(JSON.stringify(receipt,null,2));
