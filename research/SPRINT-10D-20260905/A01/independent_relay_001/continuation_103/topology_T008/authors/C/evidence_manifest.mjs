// Packaging only: hashes explicitly exposed sources and assigned author files.
import {readFileSync,writeFileSync,readdirSync,statSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve,relative,join,dirname,sep} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=resolve(process.cwd()),out=dirname(fileURLToPath(import.meta.url));
const guard=p=>{const r=resolve(root,p);if(r!==root&&!r.startsWith(root+sep))throw Error('outside workspace');return r;};
if(!out.endsWith(join('results','c018_topology','T008','authors','C')))throw Error('output boundary');
const sha=b=>createHash('sha256').update(b).digest('hex');
const manifest=JSON.parse(readFileSync(guard('INPUT_MANIFEST_C103.json'),'utf8'));
const expected=new Map(manifest.entries.map(e=>[e.staged_path,e]));
const records=[];
function bind(path,exposure,use){const b=readFileSync(guard(path)),e=expected.get(path),s=sha(b);records.push({path,bytes:b.length,sha256:s,exposure,use,expected_sha256:e?.sha256??null,matches_staged_manifest:e?s===e.sha256:null});}
for(const p of ['data/c018_topology/T008.md','data/c018_topology/T008.refs/USER_TASK.md','BOUNDARY_C103.json','INPUT_MANIFEST_C103.json'])bind(p,'full_read','authorization and source map');
bind('inputs/c103/continuation_102/RESULT.md','full_read','navigation only, no verdict premise');
const base='inputs/c103/continuation_102/topology_T007/';
for(const p of ['ACTUAL_INFINITE_STATE.md','TAIL_AND_CORE.md','authors/A/PROOF.md','authors/A/CENTERED_TAIL_TEST.md','authors/A/SOURCE_MULTIPLIER_TEST.md','authors/B/SOURCE_SPECIFIC_LOCAL_ESTIMATE.md','authors/B/SOURCE_LAMBDA_CLOSURE_TEST.md','authors/B/LOCAL_SELECTION_SCOPE_ADDENDUM.md','authors/B/FLUX_AND_CENTER_RECONSTRUCTION.md','authors/B/ACTUAL_SOURCE_CORE_TEST.md','authors/C/TWOWALL_ORDERING_TEST.md'])bind(base+p,'full_read','history and actual full-state boundary; no verdict inherited');
for(const p of ['inputs/c103/continuation_101/STATEMENT.md','inputs/c103/continuation_101/PROOF.md','inputs/c103/continuation_101/topology_T006/authors/B/DEFORMED_ADJOINT_CONTROL.md','inputs/c103/continuation_100/topology_T005/GLOBAL_RETURN_OR_OBSTRUCTION.md','inputs/c103/continuation_100/topology_T005/authors/A/SOURCE_CENTER_COST_CHECK.md'])bind(p,'full_read','deduplication and explicitly scoped physical antecedents');
const c95='inputs/c103/C095_v003/';
for(const p of ['manuscript/sections/central.tex','manuscript/appendices/infinite_inverse.tex','manuscript/appendices/analytic_foundations.tex','manuscript/appendices/certificate.tex','revision/ERRATUM_1364.md','reproducibility/original_certificates/seed_interval_original.py','reproducibility/original_certificates/radial_original.py','reproducibility/reproduction_001/CERT.json','reproducibility/reproduction_001/radial_replay.json'])bind(c95+p,'full_read','complete reused sources; scripts/data not executed; mirror final proof replaces finite spectral certificate premise');
for(const p of ['inputs/c103/dependencies/C069_PROOF_REQ2.md','inputs/c103/dependencies/C088_ROOT_HIGH_MULTIPLICITY_SEED_TEST.md','inputs/c103/dependencies/C088_RADIAL_OPTICAL_COMPATIBILITY.md'])bind(p,'full_read','scope comparison; explicit old physical proofs, no verdict premise');
for(const p of ['results/c018_topology/T002/authors/B/STATEMENT.md','inputs/continuation_077/phase071/SUBMITTED_STATEMENT.md'])bind(p,'full_statement_only','finite-group comparison only; proof not imported');
bind('results/c018_topology/T008/lead/FIXED_WALL_SOURCE_CENTER_TEST_001.md','full_read','live author restricted fixed-wall argument; not premise of moving-wall enclosure');
for(const p of ['inputs/c103/ROOT_SEED_SPECTRAL_ENUMERATION.md','inputs/c103/exact_seed_spectral_polynomials_fraction.py','inputs/c103/exact_seed_spectral_polynomials_fraction.stdout.json'])bind(p,'full_read_after_own_exact_run','root author algebra comparison; not rerun or accepted verdict');
bind('inputs/c103/ROOT_SOURCE_CENTER_ESCAPE_CLOSURE.md','full_read','proposal independently reconstructed in separate all-real-z proof');
for(const p of ['obtain-immediate-conclusions','construct-counterexamples','query-memory','direct-proving','search-math-results'])bind('.agents/skills/'+p+'/SKILL.md','full_read','workflow guidance inside authorized workspace');
for(const p of readdirSync(join(out,'downloads'))){const rel=relative(root,join(out,'downloads',p)).split(sep).join('/');bind(rel,p.endsWith('.txt')?'relevant sections read':'downloaded local bytes',p.includes('Brouwer_')?'LOCAL_ONLY failed anti-bot HTML download; not mathematics':'LOCAL_ONLY topology background; no external theorem proof imported unseen');}
const exposure={role:'history-aware author C',generated_utc:new Date().toISOString(),workspace:root,records,
  read_scope_notes:['Full-read labels reflect cumulative complete source exposure, not merely this hashing pass.','Broad rg navigation exposed snippets in authorized C100/C101/C095 trees; no reviewer verdict used.','Lead mirror drafts/standalone proofs and polynomial code were not read. Lead proposal messages were exposed.','Shared memory exposed one author-A attempt summary and lead mirror abstract; neither used as a proof premise.','Public PDFs/text and raw returns LOCAL_ONLY.'],
  initial_manifest_mismatches:records.filter(e=>e.matches_staged_manifest===false).map(e=>e.path)};
writeFileSync(join(out,'SOURCE_EXPOSURE.json'),JSON.stringify(exposure,null,2)+'\n');
if(exposure.initial_manifest_mismatches.length)throw Error('source hash mismatch');
const summary={command:"node 'results/c018_topology/T008/authors/C/evidence_manifest.mjs'",source_files_bound:records.length,matched_frozen_sources:records.filter(e=>e.matches_staged_manifest===true).length,mismatches:[],output_boundary:relative(root,out).split(sep).join('/'),kind:'packaging hashes only',status:'completed'};
writeFileSync(join(out,'EVIDENCE_GENERATION.json'),JSON.stringify(summary,null,2)+'\n');
function walk(dir){return readdirSync(dir).flatMap(name=>{const p=join(dir,name);return statSync(p).isDirectory()?walk(p):[p];});}
const lines=walk(out).filter(p=>!p.endsWith('CHECKSUMS.sha256')).sort().map(p=>sha(readFileSync(p))+'  '+relative(out,p).split(sep).join('/'));
writeFileSync(join(out,'CHECKSUMS.sha256'),lines.join('\n')+'\n');
process.stdout.write(JSON.stringify({...summary,output_files_hashed:lines.length},null,2)+'\n');
