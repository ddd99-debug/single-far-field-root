'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=process.cwd(),out=path.join(root,'results','R015_C');
if(path.resolve(__dirname)!==out)throw Error('Run from this C workspace root');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const specs=[
 ['AGENTS.md','complete','Current local contract; direct current user contract overrides generic memory/search/stop instructions'],
 ['data/cb2d/CB2D-R001-20261016.md','complete','Authoritative original hypotheses, unit plane, full complex data; direction-only override preserved'],
 ['input/USER_REQUEST.md','complete','Authorization, not mathematical evidence'],
 ['input/TASK.md','complete','Stage scope, errors, geometry and review gates'],
 ['input/MATH_AND_ASSESSMENT.md','complete','Proposed probes and historical scopes; not imported as accepted mathematics'],
 ['input/SOURCE_MAP.json','complete','Source index; local files read through data refs mapping'],
 ['input/PROJECT_BINDING.json','complete','Supplied project/main/clock identity; no live Goal/Git access'],
 ['input/RUN_CLOCK.json','complete','Original hard end, not reset'],
 ['input/MANIFEST.json','complete','Input file hashes checked below'],
 ['input/INPUT_BINDING.json','complete','Supplied binding receipt; not this lane issuing Git commands'],
 ['input/EXACT_INPUTS.json','complete','Staging receipt distinguished from mathematical reading'],
 ['input/ENVIRONMENT_READONLY.json','complete','Supplied environment/verifier-health record; no service repair'],
 ['input/HEALTH_COMPLETION_001.json','complete','Supplied unavailable health record; no fresh health/model requests'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_REPORT.md','complete','Accurate scoped old 2/6 linear exclusion and nonterminal verdict only'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_REVIEW_SCOPE.md','complete','Nonauthor and MAIN005 boundaries; no inherited new acceptance'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_PROOF_INVENTORY.md','complete including final lines reread','Source index, not rerun old certificate'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_C001.md','complete','Physical maps, core representation, all-mode/source distinctions; section 3 complete CFIE forward argument'],
 ['data/cb2d/CB2D-R001-20261016.refs/R014_C002.md','complete with truncated section 5 reread in full','Corrected source derivative and distinction b versus q_Sigma=b-Lambda T; no restarting its small-radius seed'],
 ['data/cb2d/CB2D-R001-20261016.refs/R013_MAIN002.md','section 9 complete; other sections read as context with a truncated passage in section 6','Only conditional complete-zero-wall physical identification used/reconstructed; finite-fiber proof not carried or reproved'],
 ['data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','complete','Original 2D radiation normalization cross-check; new error estimate derived independently; no strict-Gram theorem imported'],
 ['data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md','complete','Historical scope corrections; no new theorem carried'],
 ['.agents/skills/obtain-immediate-conclusions/SKILL.md','complete','Applied to initial identities; banned MCP persistence replaced by authorized results files']
];
const files=specs.map(([p,scope,use])=>{const b=fs.readFileSync(path.join(root,p));return {path:p,bytes:b.length,sha256:hash(b),actual_read_scope:scope,use};});
const expected={
 'input/TASK.md':'258efff992596c5914be0784841b3108d8394ce4a6c7879efd764758ca468d1a',
 'input/MATH_AND_ASSESSMENT.md':'8a068ea0f7dcb81df79f15ac3e9a7c1a615a29c0d268ff8c56eed6f276dd0d8e',
 'input/SOURCE_MAP.json':'fb515f1e24c798e96bcc3edee04807defd1707989e2497cf70cb90dde753e9f4',
 'data/cb2d/CB2D-R001-20261016.md':'6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876',
 'data/cb2d/CB2D-R001-20261016.refs/R014_C001.md':'d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09',
 'data/cb2d/CB2D-R001-20261016.refs/R014_C002.md':'425cd4e4a54098f64aff52da59db3857d2b72849adc38df5be36b16b3f050f97'
};
const checks=Object.entries(expected).map(([p,h])=>({path:p,expected:h,actual:files.find(f=>f.path===p).sha256,match:files.find(f=>f.path===p).sha256===h}));
if(checks.some(z=>!z.match))throw Error('Input binding mismatch');
const ledger={stage:'C_001',RH_MODE:'RETHLAS_ONLY',at_utc:new Date().toISOString(),requested_model:'gpt-6-astra',requested_reasoning_effort:'ultra',backend_weights:'UNKNOWN',visibility:'Supplied C task/history only; no current P/R draft received; not total blindness',files,input_binding_checks:checks,primary_web:[
 {url:'https://dlmf.nist.gov/10.2',read_scope:'ODE and J_n defining series 10.2.1--10.2.2; visible response through line 125, not the entire page',use:'Only explicitly stated formulas; no external inverse theorem'},
 {url:'https://dlmf.nist.gov/10.8',read_scope:'Complete returned section, integer Y_n formulas 10.8.1--10.8.2',use:'Direct defining series with tails proved in stage'},
 {url:'https://dlmf.nist.gov/10.5',read_scope:'Complete returned section',use:'Wronskian denominator check; formula 10.5.2'}
 ],not_read_not_carried:['R014 CONTROL_STOP not staged in this C reference packet','R014 MAIN005 body','R014 C003/C004 certificate bodies or code','current-round P/R work','outside-workspace or 3D original source modules'],prohibited_operations_invoked:false,service_verification:'NOT_SUBMITTED_PARTIAL_RESULT',round_stop_claim:false};
fs.writeFileSync(path.join(out,'READ_LEDGER_001.json'),JSON.stringify(ledger,null,2));
const parsed=[];for(const name of fs.readdirSync(out)){if(name.endsWith('.json')&&!name.startsWith('CHECKSUMS')){JSON.parse(fs.readFileSync(path.join(out,name)));parsed.push(name);}}
const cert=JSON.parse(fs.readFileSync(path.join(out,'endpoint_certificate_output_001.json')));
const initial=JSON.parse(fs.readFileSync(path.join(out,'INITIAL_FREEZE_001.json')));
const checks2={at_utc:new Date().toISOString(),json_syntax_checked:parsed,source_syntax_checks:'node --check completed for nonlinear_probe_001.js, endpoint_certificate_001.js, next_reflection_step_001.js',original_input_hashes_match:checks.every(z=>z.match),initial_draft_unchanged:hash(fs.readFileSync(path.join(out,'INITIAL_DRAFT_001.md')))===initial.sha256,carrying_run_cells:cert.N,strict_actual_norm_decrease:cert.original_norm_strict_decrease,positive_endpoint_actual_norm_lower:cert.records[1].actual_reflection_residual_L2_interval[0]>0,exact_next_step_executed:fs.existsSync(path.join(out,'next_step_output_001.json')),independent_math_review:false};
if(!checks2.initial_draft_unchanged||!checks2.strict_actual_norm_decrease||checks2.exact_next_step_executed)throw Error('Freeze invariant failed');
fs.writeFileSync(path.join(out,'FREEZE_VALIDATION_001.json'),JSON.stringify(checks2,null,2));
const excluded=['CHECKSUMS_001.json','CHECKSUMS.sha256'];
const manifest=fs.readdirSync(out).filter(n=>!excluded.includes(n)&&fs.statSync(path.join(out,n)).isFile()).sort().map(name=>{const b=fs.readFileSync(path.join(out,name));return {path:name,bytes:b.length,sha256:hash(b)};});
fs.writeFileSync(path.join(out,'CHECKSUMS_001.json'),JSON.stringify({stage:'C_001',frozen_at_utc:new Date().toISOString(),algorithm:'SHA256',excluded_self_manifests:excluded,files:manifest},null,2));
fs.writeFileSync(path.join(out,'CHECKSUMS.sha256'),manifest.map(z=>z.sha256+'  '+z.path).join('\n')+'\n');
console.log(JSON.stringify({files:manifest.length,input_bindings:checks,freeze_checks:checks2},null,2));
