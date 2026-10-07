import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=process.cwd(),base=path.join(root,'inputs/c107'),out=path.join(root,'results/c018_topology/T012/corpus_gate');
const parse=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''));
const jsonl=p=>fs.readFileSync(path.join(base,p),'utf8').split(/\r?\n/).filter(Boolean).map(JSON.parse);
const blobs=jsonl('BLOB_INDEX.jsonl');
const graph=parse(path.join(base,'COMMIT_PARENTS.json'));
const ancestry=new Map();
function ancestors(c){if(ancestry.has(c))return ancestry.get(c);const s=new Set([c]);for(const p of graph[c]||[])for(const a of ancestors(p))s.add(a);ancestry.set(c,s);return s;}
const short=p=>p.replace('research/SPRINT-10D-20260905/A01/independent_relay_001/','A01/');
let output=[];const emit=x=>output.push(typeof x==='string'?x:JSON.stringify(x));
const mode=process.argv[2], pattern=process.argv[3], limit=Number(process.argv[4]||80);
const write=(name,value)=>fs.writeFileSync(path.join(out,name),value,{flag:'wx'});
if(mode==='lookup'){
 const re=new RegExp(pattern,'i');let count=0;
 for(const r of blobs){const a=r.aliases.filter(a=>re.test(a.path));if(a.length){count++;if(count<=limit)emit({oid:r.blob_oid,lines:r.line_count,bytes:r.bytes,paths:a.map(a=>short(a.path)),intro:r.minimal_locatable_commits,order:r.earliest_order});}}
 emit({count,displayed:Math.min(count,limit)});
}else if(mode==='units'){
 const re=new RegExp(pattern,'i');let count=0;
 for(const r of jsonl('CLAIM_INDEX.jsonl'))if(re.test(r.heading)){count++;if(count<=limit)emit({id:r.id,path:short(r.path),heading:r.heading});}
 emit({count,displayed:Math.min(count,limit)});
}else if(mode==='hits'){
 const re=new RegExp(pattern,'i');let count=0;
 for(const h of jsonl('C106_PRIOR_HITS.jsonl'))if(re.test(h.category+' '+(h.paths||[]).join(' ')+' '+JSON.stringify(h.matches||[]))){count++;if(count<=limit)emit({category:h.category,oid:h.blob_oid,paths:(h.paths||[]).slice(0,2).map(short),matches:(h.matches||[]).slice(0,2)});}
 emit({count,displayed:Math.min(count,limit)});
}else if(mode==='prepare'){
 const scope=parse(path.join(base,'CORPUS_SCOPE.json')),coverage=parse(path.join(base,'CORPUS_COVERAGE.json'));
 const refs=parse(path.join(base,'REMOTE_REFS.json')),hits=jsonl('C106_PRIOR_HITS.jsonl'),units=jsonl('CLAIM_INDEX.jsonl');
 const categories={};for(const r of hits){(categories[r.category]??=new Set()).add(r.blob_oid);}
 const hitSet=new Set(hits.map(h=>h.blob_oid));
 const branches=[];
 for(const ref of refs.refs){const reach=ancestors(ref.oid);const represented=blobs.filter(b=>b.aliases.some(a=>a.introduced_commits.some(c=>reach.has(c))));branches.push({...ref,ancestor_vertices:reach.size,represented_blobs:represented.length,theme_hit_blobs:represented.filter(b=>hitSet.has(b.blob_oid)).length,screen_level:'MACHINE_INDEX_AND_THEME_HITS_ONLY',excluded_by_name:false,semantic_status:'INCOMPLETE'});}
 write('N_BRANCH_SCREEN_v001.json',JSON.stringify({utc:new Date().toISOString(),basis:'Supplied REMOTE_REFS and COMMIT_PARENTS; no Git/network access; all represented readable ref classes retained including infra',branches},null,2));
 const mandatory=blobs.filter(b=>b.aliases.some(a=>/continuation_(033|065|066|068|081|082|083|084|085|086|087|088|093|095|096|097|098|099|100|101|102|103|104|105)\/|phase035\//i.test(a.path)));
 write('N_MANDATORY_ENTRANCE_BLOBS_v001.jsonl',mandatory.map(b=>JSON.stringify({...b,N_semantic_status:'UNADJUDICATED_AT_INVENTORY'})).join('\n')+'\n');
 write('N_ALL_UNADJUDICATED_UNITS_v001.jsonl',units.map(u=>JSON.stringify({id:u.id,blob_oid:u.blob_oid,path:u.path,line_start:u.line_start,line_end:u.line_end,status:'UNADJUDICATED_MACHINE_UNIT',note:'Full source reading and 13 scoped adjudications do not adjudicate every machine-extracted unit'})).join('\n')+'\n');
 const mismatches=[];for(const b of blobs){const c=[...new Set(b.aliases.flatMap(a=>a.introduced_commits))];const mins=c.filter(x=>!c.some(y=>x!==y&&ancestors(x).has(y)));if(JSON.stringify([...mins].sort())!==JSON.stringify([...b.minimal_locatable_commits].sort()))mismatches.push({oid:b.blob_oid,computed:mins,index:b.minimal_locatable_commits});}
 const manifest=parse(path.join(root,'INPUT_MANIFEST_C107.json'));const bindings=manifest.entries.map(e=>{const bytes=fs.readFileSync(path.join(root,e.staged_path));const hash=crypto.createHash('sha256').update(bytes).digest('hex');const matched=blobs.filter(b=>b.sha256===hash);return {...e,actual_bytes:bytes.length,actual_sha256:hash,match:bytes.length===e.bytes&&hash===e.sha256,blob_oids:matched.map(b=>b.blob_oid)};});
 write('N_INPUT_BINDINGS_v001.json',JSON.stringify(bindings,null,2));
 const inventory={utc:new Date().toISOString(),scope_source:'inputs/c107/CORPUS_SCOPE.json',scope_gaps:scope.gaps,coverage,parsed_blobs:blobs.length,parsed_units:units.length,parsed_prior_hits:hits.length,parsed_parent_vertices:Object.keys(graph).length,parsed_remote_refs:refs.refs.length,categories:Object.fromEntries(Object.entries(categories).map(([k,v])=>[k,v.size])),mandatory_blobs:mandatory.length,ancestor_minimum_mismatches:mismatches,semantic_all_corpus_audit:false};
 write('N_MACHINE_INVENTORY_v001.json',JSON.stringify(inventory,null,2));emit(inventory);emit({bindings:bindings.length,all_bindings_pass:bindings.every(b=>b.match)});
}else throw Error('Unknown mode');
const receipt={utc:new Date().toISOString(),argv:process.argv.slice(1),output};
fs.appendFileSync(path.join(out,'N_NODE_REQUEST_OUTPUT.jsonl'),JSON.stringify(receipt)+'\n');
console.log(output.join('\n'));
