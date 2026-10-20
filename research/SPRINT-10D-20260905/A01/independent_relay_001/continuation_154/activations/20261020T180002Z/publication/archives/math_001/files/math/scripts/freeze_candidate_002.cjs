// Freeze only this workspace's author candidate. No review or model call.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=path.resolve(__dirname,'../../..');
const src=path.join(root,'results/c154/candidate_001');
const dst=path.join(root,'results/c154/candidate_002');
const carried=path.join(dst,'carried_candidate_001');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const rel=p=>path.relative(root,p).split(path.sep).join('/');
const checkInside=p=>{if(!p.startsWith(root+path.sep))throw Error('outside workspace');};
checkInside(dst);checkInside(src);
if(fs.existsSync(path.join(dst,'FREEZE.json')))throw Error('already frozen; no overwrite');
const oldReceipt=JSON.parse(fs.readFileSync(path.join(src,'FREEZE.json'),'utf8'));
for(const x of oldReceipt.objects){
  const p=path.resolve(root,x.path);checkInside(p);
  const b=fs.readFileSync(p);
  if(b.length!==x.bytes||sha(b)!==x.sha256)throw Error(`candidate001 changed: ${x.path}`);
}
fs.mkdirSync(carried,{recursive:true});
const copies=[];
for(const n of fs.readdirSync(src)){
  const p=path.join(src,n);if(!fs.statSync(p).isFile())throw Error('unexpected original directory');
  const q=path.join(carried,n);if(fs.existsSync(q))throw Error('copy target exists');
  const b=fs.readFileSync(p);fs.writeFileSync(q,b,{flag:'wx'});
  const c=fs.readFileSync(q);if(!b.equals(c))throw Error('copy differs');
  copies.push({source:rel(p),copy:rel(q),bytes:b.length,sha256:sha(b)});
}
// One whole review text, containing complete carrying bodies, not old verdicts.
const names=['STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE.md','UNPROVED.md'];
const oldNames=['STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE.md','UNPROVED.md','CARRYING_FOUNDATION.md'];
const packet=[
 '# C154 candidate_002: complete author packet for independent native review\n\n',
 'AUTHOR_RESEARCH. No independent review has run in this author activation. ',
 'The coordinator owns the subsequent native review. Review the final scoped ',
 'statement and every carrying proof body as a whole; old status labels are ',
 'not mathematical premises. Conditional research notes outside this folder ',
 'are not hypotheses of the physical theorem.\n\n'
];
for(const n of names){
  packet.push(`\n# BEGIN FINAL ${n}\n\n`,fs.readFileSync(path.join(dst,n)),`\n# END FINAL ${n}\n`);
}
for(const n of oldNames){
  packet.push(`\n# BEGIN UNCHANGED CARRIED CANDIDATE_001 ${n}\n\n`,
    fs.readFileSync(path.join(carried,n)),`\n# END UNCHANGED CARRIED CANDIDATE_001 ${n}\n`);
}
fs.writeFileSync(path.join(dst,'REVIEW_PACKET.md'),Buffer.concat(packet.map(x=>Buffer.isBuffer(x)?x:Buffer.from(x))),{flag:'wx'});
function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>{
  const p=path.join(d,e.name);return e.isDirectory()?walk(p):[p];});}
const objects=walk(dst).sort().map(p=>{const b=fs.readFileSync(p);return{path:rel(p),bytes:b.length,sha256:sha(b)};});
const receipt={status:'FROZEN_AUTHOR_CANDIDATE',independent_verification:'NOT_RUN; COORDINATOR_OWNED',
 frozen_at:new Date().toISOString(),unconditional_scope:'rho<rho_star for all k,d; all rho for k<=k_dagger; complete eigenspace strict pairing',
 prohibited_promotions:['A154','provisional density premise L','multipole radius estimate W','global compact source history'],
 original_candidate_001_preserved:true,exact_copies:copies,objects};
fs.writeFileSync(path.join(dst,'FREEZE.json'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({status:receipt.status,frozen_at:receipt.frozen_at,files:objects.length,
 candidate001_unchanged:true,review_packet:rel(path.join(dst,'REVIEW_PACKET.md')),
 review_packet_sha256:sha(fs.readFileSync(path.join(dst,'REVIEW_PACKET.md')))},null,2));
