import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const out='results/c018_topology/T012/corpus_gate',base='inputs/c107',utc=new Date().toISOString();
const read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'');
const parse=p=>JSON.parse(read(p));
const jl=p=>read(p).split(/\r?\n/).filter(Boolean).map(JSON.parse);
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const write=(n,v)=>fs.writeFileSync(path.join(out,n),typeof v==='string'?v:JSON.stringify(v,null,2)+'\n',{flag:'wx'});
const assert=(v,m)=>{if(!v)throw Error(m);};
const registry=jl(out+'/TARGETED_PROOF_READ_COVERAGE_001.jsonl'),old=jl(out+'/PROOF_READ_COVERAGE.jsonl'),byId=new Map(registry.map(r=>[r.blob_oid,r]));
const contains=(rr,[a,b])=>rr.some(([s,t])=>s<=a&&b<=t);
assert(registry.length===20709&&byId.size===20709,'registry count');
for(const r of registry){const all=[...r.read_ranges,...r.unread_line_ranges].sort((a,b)=>a[0]-b[0]);let next=1;for(const [a,b]of all){assert(a===next&&b>=a,'nonpartition '+r.blob_oid);next=b+1;}assert(next===r.line_count+1,'missing lines '+r.blob_oid);}
for(const r of old)for(const rr of r.read_ranges)assert(contains(byId.get(r.blob_oid).read_ranges,rr),'prior read lost');
const rows=jl(out+'/TARGETED_PROPOSITION_ADJUDICATIONS_001.jsonl');
assert(rows.length===9&&new Set(rows.map(r=>r.claim_id)).size===9,'nine target decisions');
for(const r of rows){for(const k of ['dimension','PDE','exact_incident','topology','geometry','parameters_quantifiers','norm_uniformity','conclusion','dependency_limits','nearest_uncovered_prior_exact_missing','first_unproved_or_unsupported_inference'])assert(r[k],r.claim_id+' missing '+k);if(r.tag==='OLD_COROLLARY')assert(r.complete_old_substitution,'missing old substitution');for(const d of r.dependencies)for(const rr of d.original_line_ranges)assert(contains(byId.get(d.blob_oid).read_ranges,rr),'cited unread range '+r.claim_id+' '+d.key);}
const bindings=parse(out+'/TARGETED_SOURCE_BINDINGS_001.json');
for(const t of bindings.targets)assert(sha(t.path)===t.sha256,'target hash changed');
const oldHash=parse(out+'/N_CURRENT_INPUT_HASHES_v001.json').hashes;
for(const [n,h]of Object.entries(bindings.input_hashes)){assert(sha(base+'/'+n)===h,'input changed '+n);assert(oldHash[n].sha256===h,'initial corpus version changed '+n);}
const graph=parse(base+'/COMMIT_PARENTS.json'),cache=new Map();
function anc(c){if(cache.has(c))return cache.get(c);const s=new Set([c]);for(const p of graph[c]||[])for(const a of anc(p))s.add(a);cache.set(c,s);return s;}
const c106=bindings.comparison_commit;
const relations={};
for(const [key,s]of Object.entries(bindings.sources)){
 assert(sha(s.exact_text_path)===s.sha256,'source hash changed '+key);
 s.partial_order_to_C106=s.minimal_locatable_commits.map(commit=>({commit,relation:commit===c106?'IDENTICAL_COMMIT':anc(c106).has(commit)?'ANCESTOR':anc(commit).has(c106)?'DESCENDANT':'UNORDERED'}));
 s.partial_order_field_definition='The original partial_order field describes minimal introductions of THIS blob; partial_order_to_C106 separately gives its DAG relation to the C106 boundary.';
 relations[key]=s.partial_order_to_C106;
}
assert(['Bhostile','Bseed','Battempt'].every(k=>relations[k].every(r=>r.relation==='UNORDERED')),'B relation unexpected');
bindings.version='TARGETED_002';bindings.updated_utc=utc;bindings.previous_version='TARGETED_SOURCE_BINDINGS_001.json';
write('TARGETED_SOURCE_BINDINGS_002.json',bindings);
const addendum={utc,comparison_commit:c106,relations,clarification:'The B torus source introduction c7699df4c96d5c1101f5832fe42ac9f493e4d1f7 and C106 af9b4e6381283b0eaf5cdd72ce7c33c668d5a909 are incomparable in COMMIT_PARENTS: UNORDERED. They are existing frozen-corpus attempts relevant to the current C107 mechanism, not an ancestor-priority claim against C106. Single-minimum ORDERED within a blob must not be read as ancestor-of-C106.',existing_alias_discrepancies:'The three differences in N_OPEN_GAPS_v001.json remain unresolved; no timestamp tie-break.'};
write('TARGETED_ALIAS_ORDER_ADDENDUM_001.json',addendum);
write('TARGETED_ALIAS_ORDER_ADDENDUM_001.md','# Targeted alias partial-order clarification\n\n'+addendum.clarification+'\n\nAll other selected source minima in this comparison are ancestors of the C106 boundary in the supplied DAG; this is source-copy provenance, not a global theorem-first claim. All exact aliases, introduced commits and relations are in TARGETED_SOURCE_BINDINGS_002.json. The three existing alias/index discrepancies remain unresolved.\n');
const report=read(out+'/TARGETED_PHYSICAL_SCREEN_001.md').replace('# Targeted physical predecessor screen — N 001','# Targeted physical predecessor screen — N 002').replaceAll('TARGETED_SOURCE_BINDINGS_001.json','TARGETED_SOURCE_BINDINGS_002.json');
write('TARGETED_PHYSICAL_SCREEN_002.md',report.replace('## Exact source anchors and proof-read scope','## Alias partial-order clarification\n\n'+addendum.clarification+' Source-copy priority is not theorem priority; no timestamps break ties. This additive version preserves N001 and adds explicit comparison-to-C106 fields.\n\n## Exact source anchors and proof-read scope'));
const status=parse(out+'/CORPUS_GATE_STATUS_v002.json');
status.version='N_TARGETED_002';status.updated_utc=utc;status.supersedes_for_current_scope.push('CORPUS_GATE_STATUS_v002.json');status.targeted_report='TARGETED_PHYSICAL_SCREEN_002.md';status.source_bindings='TARGETED_SOURCE_BINDINGS_002.json';status.alias_order_addendum='TARGETED_ALIAS_ORDER_ADDENDUM_001.json';status.user_author_launch_update='User states bounded P/A will proceed under saved scopes; N does not launch authors or infer novelty clearance.';
write('CORPUS_GATE_STATUS_v003.json',status);
const search=parse(out+'/N_TARGET_SEARCH_loop_geometry.json');
const searchStats={records:search.records.length,unique_blobs:new Set(search.records.map(r=>r.oid)).size,exit_code:search.exit_code,machine_search_only:true};
const preserved=parse(out+'/N_BUILD_REQUEST_OUTPUT_v001.json').outputs.filter(r=>!r.path.endsWith('.jsonl')||!r.path.includes('OUTPUT'));
for(const r of preserved)assert(sha(out+'/'+r.path)===r.sha256,'v001 output modified '+r.path);
const checks={source_hashes_match:true,target_hashes_match:true,current_index_hashes_match_first_gate:true,registry_partition_complete:true,prior_reads_preserved:true,cited_ranges_actually_read:true,all_adjudication_fields_filled:true,initial_gate_outputs_preserved:true,blobs:registry.length,targeted_claims:rows.length,C106_claims:jl(out+'/PROPOSITION_ADJUDICATIONS.jsonl').length,read_levels:status.source_read_levels,searchStats,B_introduction_relative_to_C106:'UNORDERED',pending_requests:0};
write('N_TARGET_READBACK_001.json',{utc,script:'n_check_target_001.mjs',argv:process.argv.slice(1),checks,status_file:'CORPUS_GATE_STATUS_v003.json',report:'TARGETED_PHYSICAL_SCREEN_002.md',hashes:Object.fromEntries(['TARGETED_PHYSICAL_SCREEN_002.md','TARGETED_SOURCE_BINDINGS_002.json','CORPUS_GATE_STATUS_v003.json','TARGETED_PROOF_READ_COVERAGE_001.jsonl','TARGETED_PROPOSITION_ADJUDICATIONS_001.jsonl'].map(n=>[n,sha(out+'/'+n)]))});
// Snapshot seal: older seals remain immutable; append-only logs can grow after this instant.
const files=fs.readdirSync(out,{withFileTypes:true}).filter(e=>e.isFile()&&!e.name.startsWith('CHECKSUMS')).map(e=>e.name).sort();
write('CHECKSUMS_v003.sha256',files.map(n=>sha(out+'/'+n)+'  '+n).join('\n')+'\n');
const expected=read(out+'/CHECKSUMS_v003.sha256').trim().split('\n').map(l=>({hash:l.slice(0,64),name:l.slice(66)}));
assert(expected.every(x=>sha(out+'/'+x.name)===x.hash),'seal readback mismatch');
write('N_TARGET_SEAL_RECEIPT_001.json',{utc,manifest:'CHECKSUMS_v003.sha256',sha256:sha(out+'/CHECKSUMS_v003.sha256'),files:expected.length,readback_verified:true,scope:'Snapshot at sealing; receipt is outside its own seal. No later append-only growth invalidates historical content claims.'});
console.log(JSON.stringify({utc,checks,latest_report:'TARGETED_PHYSICAL_SCREEN_002.md',latest_status:'CORPUS_GATE_STATUS_v003.json',sealed_files:expected.length,manifest_sha256:sha(out+'/CHECKSUMS_v003.sha256')}));
