import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=process.cwd();
const stage=path.join(root,'results/c018_topology/T007');
const out=path.join(stage,'evidence/math_text_aliases');
fs.mkdirSync(out,{recursive:true});
const entries=[
 ['authors/C/evidence/COMPUTATION_002.json','C_polynomial_success.receipt.txt','Exact degree-five identity only; no scattering/tail/target certificate'],
 ['authors/C/computations/REQUEST_RESPONSE_001_FAILED.json','C_polynomial_failed.receipt.txt','Invalid initial PowerShell run; errors despite printed PASS/exit0; not credited']
];
const binding=[];
for(const [src,alias,scope] of entries){
 const bytes=fs.readFileSync(path.join(stage,src));
 if(bytes.length>=1000000) throw new Error('Alias unexpectedly requires deterministic split');
 fs.writeFileSync(path.join(out,alias),bytes,{flag:'wx'});
 const hash=crypto.createHash('sha256').update(bytes).digest('hex');
 const got=fs.readFileSync(path.join(out,alias));
 if(!got.equals(bytes)) throw new Error('Alias mismatch');
 binding.push({original_path:src,alias_path:'evidence/math_text_aliases/'+alias,bytes:bytes.length,sha256:hash,byte_exact:true,mathematical_scope:scope});
}
const record={utc:new Date().toISOString(),raw_private_streams_aliased:false,full_public_sources_aliased:false,binding};
fs.writeFileSync(path.join(out,'BINDING.json'),JSON.stringify(record,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(record));
