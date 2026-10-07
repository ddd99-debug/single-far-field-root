import fs from 'node:fs';
import crypto from 'node:crypto';
const b='results/c018_topology/T004',sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const changes=JSON.parse(fs.readFileSync(b+'/review_packet02/CHANGE_BINDINGS.json')).changes;
let diff='Complete whole-file unified replacement hunks. Original and revised bytes are separately SHA256-bound; line endings are displayed as text here.\n';
for(const c of changes){const old=fs.readFileSync(b+'/'+c.before_copy),now=fs.readFileSync(b+'/'+c.path);if(sha(old)!==c.before_sha256||sha(now)!==c.after_sha256)throw Error('changed source '+c.path);const a=old.toString('utf8').split(/\r?\n/),z=now.toString('utf8').split(/\r?\n/);diff+='\n--- '+c.before_copy+'\n+++ '+c.path+'\n@@ -1,'+a.length+' +1,'+z.length+' @@\n'+a.map(x=>'-'+x).join('\n')+'\n'+z.map(x=>'+'+x).join('\n')+'\n';}
fs.writeFileSync(b+'/evidence/CLARIFICATION02_FULL_DIFF.txt',diff,{flag:'wx'});
console.log(JSON.stringify({files:changes.length,diff_sha256:sha(Buffer.from(diff)),bytes:Buffer.byteLength(diff)}));
