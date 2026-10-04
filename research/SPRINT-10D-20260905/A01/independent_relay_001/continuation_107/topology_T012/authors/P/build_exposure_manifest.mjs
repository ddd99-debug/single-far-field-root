import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=process.cwd();
const expected='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation';
if(root.replaceAll('\\','/').toLowerCase()!==expected.toLowerCase())throw Error('Run only from authorized workspace');
const out=path.join(root,'results/c018_topology/T012/authors/P');
const safe=(relative)=>{const p=path.resolve(root,relative);if(!p.toLowerCase().startsWith(root.toLowerCase()+path.sep))throw Error('outside workspace');return p;};
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const full=[
'data/c018_topology/T012.md','data/c018_topology/T012.refs/USER_TASK.md','BOUNDARY_C107.json','INPUT_MANIFEST_C107.json',
'data/c018_topology/T012.refs/ROOT_SCOPE_SUPPLEMENT001.md','data/c018_topology/T012.refs/ROOT_PRIOR_SUBSTITUTION_B001.md',
'results/c018_topology/T012/ACTUAL_GEOMETRY_AND_SOURCE.md','results/c018_topology/T012/lead/PHYSICAL_OBJECT_FOR_SCREEN_001.md',
'results/c018_topology/T012/lead/TARGETED_SCOPE_001.md','results/c018_topology/T012/lead/TRUE_PLANE_QUOTIENT_COUNTERTEST_001.md',
'results/c018_topology/T012/corpus_gate/C106_NOVELTY_MATRIX.md','results/c018_topology/T012/corpus_gate/CORPUS_GATE_STATUS.json',
'results/c018_topology/T012/corpus_gate/N_RELEVANT_ROUTE_SCREEN_v001.json',
'results/c018_topology/T012/corpus_gate/TARGETED_PHYSICAL_SCREEN_001.md','results/c018_topology/T012/corpus_gate/TARGETED_PHYSICAL_SCREEN_002.md',
'.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/query-memory/SKILL.md',
'.agents/skills/construct-counterexamples/SKILL.md','.agents/skills/search-math-results/SKILL.md'
];
const sourceIds=[
'5f6e47367109f450317b7f412056abcd9f21c665',
'c81550f7d2eacffa95bd38a15c73a9ef4ba989ba',
'af09427b0c5d05e6d16cfdc7d7c0c1fbaf3f4977',
'65193456052491e784c691736dfb1d08453a4251',
'44b10807ff5f6416dce4922fb053477d3c82c2bf',
'65d9288b3bc168e004cf5577084035f2cf162f92',
'6087d9999eeb63da885cc7bc75feabc4d4fc7cc0',
'242cedd4d428123cf7c3715adedcad8c1fb814cb'
];
full.push(...sourceIds.map(x=>'inputs/c107/corpus_text/'+x+'.txt'));
const partial=['results/c018_topology/T012/corpus_gate/N_TARGET_SEARCH_loop_geometry.json'];
const entries=[...full.map(p=>({path:p,read_level:'FULL_TEXT_READ'})),...partial.map(p=>({path:p,read_level:'PARTIAL_TRUNCATED_TOOL_OUTPUT_NOT_PROOF_DEPENDENCY'}))].map(e=>{
 const b=fs.readFileSync(safe(e.path));return {...e,bytes:b.length,sha256:sha(b),line_count:b.toString('utf8').split(/\r?\n/).length,read_level_basis:'Author semantic reading in current tool turns; hashing is not proof reading.'};
});
const indexRaw=fs.readFileSync(safe('inputs/c107/BLOB_INDEX.jsonl'));
const ids=new Set(sourceIds);
const sources=indexRaw.toString('utf8').split(/\r?\n/).filter(Boolean).map(JSON.parse).filter(r=>ids.has(r.blob_oid));
for(const src of sources){
const entry=entries.find(e=>e.path==='inputs/c107/corpus_text/'+src.blob_oid+'.txt');
if(entry.sha256!==src.sha256)throw Error('staged source hash mismatch '+src.blob_oid);
}
if(sources.length!==sourceIds.length)throw Error('source alias missing');
const manifest={utc:new Date().toISOString(),role:'P_C107_AUTHOR',whole_corpus_audit:false,external_proof_dependencies:[],public_full_sources_downloaded:0,all_publication_and_upload_actions:0,source_bindings:sources,entries,blob_index_snapshot:{sha256:sha(indexRaw),read_level:'TARGETED_RECORD_EXTRACTION_ONLY'},tool_read_notes:['Initial batched output truncations were repaired by separate complete reads for used dependencies.','Large lexical N target-search report remained partial and is not a premise.','Current lead/N steering is visible; this is an author, not a blind or nonauthor review.'],known_not_read_as_full_proof:['C033','C068','C072','C095 manuscript','C104 main proof']};
fs.writeFileSync(path.join(out,'EXPOSURE_MANIFEST.json'),JSON.stringify(manifest,null,2)+'\n');
const summary={utc:manifest.utc,entries:entries.length,full_text_read:full.length,partial:partial.length,fully_read_corpus_blobs:sourceIds.length,hash_bindings_match:true,scope:'This P author only; no inherited acceptance or global semantic audit'};
console.log(JSON.stringify(summary,null,2));

