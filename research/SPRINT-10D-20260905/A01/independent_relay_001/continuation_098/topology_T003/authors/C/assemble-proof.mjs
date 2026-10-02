import fs from 'node:fs';
import path from 'node:path';
const base=path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/,'$1'));
const read=p=>fs.readFileSync(path.join(base,p),'utf8');
fs.writeFileSync(path.join(base,'PROOF.md'),read('PROOF_CORE.md')+'\n```javascript\n'+read('equator-certificate-v2.mjs')+'```\n\n'+read('PROOF_END.md'));
