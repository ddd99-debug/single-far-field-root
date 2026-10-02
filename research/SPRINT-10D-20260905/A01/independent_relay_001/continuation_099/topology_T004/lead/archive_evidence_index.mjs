import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const base='results/c018_topology/T004',sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function walk(p){return fs.readdirSync(p,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(p+'/'+e.name):[p+'/'+e.name]);}
const publicFiles=walk(base).filter(p=>p.includes('/downloads/')).map(p=>{const b=fs.readFileSync(p);return{path:p,bytes:b.length,sha256:sha(b),archive:'LOCAL_ONLY_PUBLIC_PAPER_OR_EXTRACT'};});
const selected=walk(base+'/authors/A/logs').filter(p=>/\.(json|jsonl)$/.test(p)&&!p.includes('ARXIV_QUERY'));
selected.push(...walk(base+'/authors/C/axial_attack').filter(p=>p.endsWith('.json')));
const aliases=[];const limit=900000;
fs.mkdirSync(base+'/mathematical_evidence_txt',{recursive:true});
for(const src of selected.sort()){
 const b=fs.readFileSync(src),stem=src.slice((base+'/').length).replaceAll('/','__'),parts=[];
 for(let i=0;i<b.length;i+=limit){const out=base+'/mathematical_evidence_txt/'+stem+(b.length>limit?'.part'+String(i/limit+1).padStart(3,'0'):'')+'.txt';const part=b.subarray(i,Math.min(i+limit,b.length));fs.writeFileSync(out,part,{flag:'wx'});parts.push({path:out,bytes:part.length,sha256:sha(part)});}
 aliases.push({source:src,bytes:b.length,sha256:sha(b),archive:'INTENDED_MATHEMATICAL_EVIDENCE_UNCERTIFIED_FIELDS_EXACT_GEOMETRY_ONLY',concatenation:'binary concatenate parts in listed order; no inserted separators or newline conversion',parts});
}
const out={utc:new Date().toISOString(),kind:'LOCAL_PREPARATION_ONLY_ROOT_CURATES',public_papers_and_full_text:publicFiles,mathematical_aliases:aliases,source_provenance_documents:['DEPENDENCY_SCOPE.md','authors/A/READ_LOG.jsonl','authors/B/READ_LOG.md','authors/C/READ_LOG.md'],note:'Raw model/native event streams are not aliased here. Original public PDFs and complete extracted text, including frozen packet copies, stay local. No publication performed.'};
fs.writeFileSync(base+'/ARCHIVE_EVIDENCE_INDEX.json',JSON.stringify(out,null,2)+'\n',{flag:'wx'});
const checks=aliases.map(a=>({source:a.source,ok:sha(Buffer.concat(a.parts.map(p=>fs.readFileSync(p.path))))===a.sha256&&a.parts.every(p=>p.bytes<1000000)}));
fs.writeFileSync(base+'/evidence/MATH_ALIAS_CHECK.json',JSON.stringify({utc:new Date().toISOString(),checks,all_match:checks.every(x=>x.ok)},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({public_local_only_files:publicFiles.length,aliases:aliases.length,parts:aliases.reduce((s,a)=>s+a.parts.length,0),all_byte_exact:checks.every(x=>x.ok),public_file_max_bytes:Math.max(...publicFiles.map(f=>f.bytes))}));
