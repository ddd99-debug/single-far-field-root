'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const out=__dirname,root=path.resolve(out,'../../..');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
function inside(rel){let p=path.resolve(root,rel);if(!p.startsWith(root+path.sep))throw Error('workspace path guard');return p;}
const reads=[
 ['data/cb2d/CB2D-R001-20261016.md','Complete original statement reread in this stage; original direction restriction superseded by explicit TERMINAL_DUAL_TRACK only.'],
 ['input/RUN_CLOCK.json','Complete current clock reread; no reset.'],
 ['input/inbox/C_SECOND_INPUT/MAIN_001/PERSONAL_DERIVATION_001.md','Sections 5--8 carrying read; initial portions also displayed; targeted follow-up repaired truncation.'],
 ['input/inbox/C_SECOND_INPUT/R_001/TARGETED_CHALLENGE_001.md','Actual-source and graph-angle sections 4--7 carrying read, with targeted full display; no independent acceptance inherited.'],
 ['input/inbox/C_SECOND_INPUT/COORDINATOR_FULL_SOURCE_VARIATION_001.md','Complete contents; author variation identity, not accepted finite nonlinear result.'],
 ['input/inbox/C_SECOND_INPUT/COORDINATOR_PHYSICAL_GRADIENT_PROBE_003.json','Complete discovery output; negative inner cos3 physical derivative not promoted to an event.'],
 ['input/inbox/C_SECOND_INPUT/coordinator_physical_gradient_probe_003.py','Complete code read, not run or modified.'],
 ['results/cb2d/CB2D-R001-20261016/PERSONAL_CONSTRUCTION_001.md','Carried frozen C001 author proof from the same context; whole proof not reread this stage.'],
 ['results/cb2d/CB2D-R001-20261016/interval_screen_output_final_001.json','Carried frozen exact/interval evidence boundary from C001; full file hash checked, no new acceptance.'],
 ['results/cb2d/CB2D-R001-20261016/source_probe_001.js','Previously read C001 module; imported read-only for its disclosed floating Bessel arithmetic.'],
 ['results/cb2d/CB2D-R001-20261016/nonlinear_probe_001.js','Complete code read to reconstruct forward and finite-shell diagnostics; new files only.'],
 ['results/cb2d/CB2D-R001-20261016/READ_LEDGER_001.json','Initial entries inspected; earlier carried input reads remain in the frozen ledger.'],
 ['results/cb2d/CB2D-R001-20261016/CHECKSUMS.sha256','Complete original manifest checked programmatically against original artifact bytes.']
];
let entries=reads.map(([rel,scope])=>{let p=inside(rel);return {path:rel,bytes:fs.statSync(p).size,sha256:sha(p),read_scope:scope,status:'Input or carried author evidence; no promotion by reading'};});
let ledger={at_utc:new Date().toISOString(),problem_id:'cb2d/CB2D-R001-20261016',stage:'002',role:'SAME C',RH_MODE:'RETHLAS_ONLY',history:'Only specified second input plus carried frozen C001 and relevant original files; no P draft, unrelated history, external lookup or service read.',entries};
fs.writeFileSync(path.join(out,'READ_LEDGER_002.json'),JSON.stringify(ledger,null,2));
let frozen=[];for(let line of fs.readFileSync(path.join(out,'CHECKSUMS.sha256'),'utf8').trim().split(/\r?\n/)){let m=line.match(/^([a-f0-9]{64})\s+(.+)$/);if(!m)throw Error('bad frozen manifest line');let p=path.resolve(out,m[2]);if(!p.startsWith(out+path.sep))throw Error('frozen path guard');let actual=sha(p);frozen.push({file:m[2],expected:m[1],actual,pass:actual===m[1]});}
if(frozen.some(x=>!x.pass))throw Error('C001 frozen artifact changed');
const state=JSON.parse(fs.readFileSync(path.join(out,'STATE_DELTA_002.json'),'utf8'));
const budget=JSON.parse(fs.readFileSync(path.join(out,'rational_budget_output_002.json'),'utf8'));
let parse=[];for(let f of fs.readdirSync(out).filter(x=>/_002\.json$/.test(x))){JSON.parse(fs.readFileSync(path.join(out,f),'utf8'));parse.push(f);}
let validation={at_utc:new Date().toISOString(),verdict:'CHECKPOINT',frozen_c001_count:frozen.length,frozen_c001_all_match:true,frozen_manifest_sha256:sha(path.join(out,'CHECKSUMS.sha256')),frozen_c001:frozen,rational_rows_all_pass:budget.rows.every(x=>x.pass),json_parse_pass:parse,original_clock_preserved:state.t0_utc==='2026-10-21T01:27:25Z'&&state.hard_end_utc==='2026-10-21T07:27:25Z',exact_event_claimed:state.verification.interval_source_event,terminal_claimed:false,operational_exception_preserved:'TOOL_FAILURE_002.md',limitations:'Packaging and arithmetic checks only; no independent mathematical acceptance or actual-source enclosure.'};
fs.writeFileSync(path.join(out,'PACKAGE_VALIDATION_002.json'),JSON.stringify(validation,null,2));
const report={at_utc:validation.at_utc,frozen_c001_artifacts:frozen.length,all_original_hashes_match:true,rational_checks_pass:validation.rational_rows_all_pass,verdict:'CHECKPOINT',first_open_arrow:state.first_open_arrow.id,operational_exception_record:'TOOL_FAILURE_002.md'};
fs.writeFileSync(path.join(out,'package_build_raw_002.log'),JSON.stringify(report,null,2)+'\n');
const files=fs.readdirSync(out).filter(f=>/_002\.(md|json|js|log|mmd)$/.test(f)).sort();
fs.writeFileSync(path.join(out,'CHECKSUMS_002.sha256'),files.map(f=>sha(path.join(out,f))+'  '+f).join('\n')+'\n');
console.log(JSON.stringify({...report,new_artifacts_hashed:files.length},null,2));
