'use strict';
const fs=require('fs'),crypto=require('crypto'),path=require('path');
const root='results/c148',dest=root+'/review_001';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
if(fs.existsSync(dest))throw Error('Immutable review_001 already exists; use a new version.');
fs.mkdirSync(dest+'/deps',{recursive:true});
const proofPath=root+'/notes/AXIS_LOCAL_BARRIER_001.md';
const proof=fs.readFileSync(proofPath,'utf8');
const statement=`# C148 review_001: exact scoped signature\n\nAUTHOR_RESEARCH. Native acceptance: none.\n\n`+proof.slice(proof.indexOf('## Statement and hypotheses'),proof.indexOf('## 1. Actual trajectories'))+`\n## Additional claims included in this review\n\n1. The opposite-leaf antipodal X(m) and same-leaf nonantipodal T_same(m) Hessians and mixed jets in proof sections 1–3, with the original W shear retained.\n2. Both exact angular negative bounds in section 4; only X(m) plus the fixed T(0) is used for the explicit radius in section 5.\n3. The explicit ODE/Cauchy/Rouche neighborhood and actual real-source relabeling in sections 4–5.\n\n## Excluded\n\nGeneral non-axis t, the globally earliest all-source failure, arbitrary finite Z bypasses, a whole-wall path beyond this neighborhood, original 017 target reachability or novelty, physical qK operator or Cauchy-germ transport, T_QN and general CB. C147 frozen acceptance is not a dependency of this proposition.\n\n## First open arrow\n\nConstruct a finite useful same-Q target path with common whole-wall flow and strict pair/diagonal/normal/root margins.\n`;
fs.writeFileSync(dest+'/STATEMENT.md',statement);
fs.writeFileSync(dest+'/PROOF.md',proof);
const deps=[
 ['data/c148.md','TARGET_INPUT.md'],
 ['data/c148.refs/helper_001_v001/STATEMENT.md','HELPER_STATEMENT.md'],
 ['data/c148.refs/helper_001_v001/PROOF.md','HELPER_PROOF.md'],
 ['data/c148.refs/helper_001_v001/AXIS_SECOND_PAIR.md','HELPER_AXIS_SECOND_PAIR.md'],
 ['data/c148.refs/helper_001_v001/ALGEBRA_CHECK.cjs','HELPER_ALGEBRA_CHECK.cjs'],
 ['data/c148.refs/helper_001_v001/ALGEBRA_RAW_OUTPUT.json','HELPER_ALGEBRA_RAW_OUTPUT.json'],
 ['data/c148.refs/COORDINATOR_001_SAME_LEAF_JET_CHECK.md','COORDINATOR_SAME_LEAF.md'],
 [root+'/code/geometry_checks_v002.cjs','AUTHOR_GEOMETRY_CHECKS.cjs'],
 [root+'/logs/geometry_checks_002.json','AUTHOR_GEOMETRY_OUTPUT.json'],
 [root+'/logs/helper_algebra_rerun_001.json','HELPER_ALGEBRA_RERUN.json']
];
const manifest=[];
for(const [source,name]of deps){const b=fs.readFileSync(source);fs.writeFileSync(dest+'/deps/'+name,b);manifest.push({source,frozen:'deps/'+name,sha256:sha(b),bytes:b.length});}
fs.writeFileSync(dest+'/DEPENDENCIES.json',JSON.stringify({evidence:'AUTHOR_RESEARCH',proof_is_self_contained:true,imported_math:'Elementary holomorphic ODE uniqueness/continuation, Gronwall, Cauchy estimates, Rouche, holomorphic implicit function theorem; statements and applications expanded in proof.',historical_acceptance_consumed:false,author_comparison_only:manifest},null,2)+'\n');
const s=fs.readFileSync(dest+'/STATEMENT.md'),p=fs.readFileSync(dest+'/PROOF.md');
const ready={activation:'C148_20261019T021944Z',created_at:new Date().toISOString(),status:'READY_FOR_COORDINATOR_SCOPED_NATIVE_REVIEW',evidence_class:'AUTHOR_RESEARCH',native_acceptance:null,statement:{path:'STATEMENT.md',sha256:sha(s),bytes:s.length},proof:{path:'PROOF.md',sha256:sha(p),bytes:p.length},requested_model:'gpt-6-astra',requested_effort:'ultra',requested_tier:'priority',actual_backend:'UNKNOWN',dispatch_authority:'external coordinator only',whole_problem_verify_requested:false,scope:'Axis-direction local all-small-complex-Z source-pair barrier and distinct transverse jets; no global bypass or physical result',T_QN_closed:false,general_CB_closed:false,new_middle_arrival:false};
fs.writeFileSync(dest+'/REVIEW_READY.json',JSON.stringify(ready,null,2)+'\n');
const files=[];function walk(d){for(const e of fs.readdirSync(d,{withFileTypes:true})){const p=path.join(d,e.name);if(e.isDirectory())walk(p);else files.push(p);}}walk(dest);
fs.writeFileSync(dest+'/CHECKSUMS.sha256',files.sort().map(p=>sha(fs.readFileSync(p))+'  '+path.relative(dest,p).replaceAll('\\','/')).join('\n')+'\n');
console.log(JSON.stringify(ready,null,2));
