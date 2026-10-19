const fs=require('fs');
const crypto=require('crypto');
const p='results/c150/READ_SCOPE.json';
const r=JSON.parse(fs.readFileSync(p,'utf8'));
const paths=[
'data/c150.refs/COORDINATOR_FINITE_TYPE_ATTACK_003.md',
'data/c150.refs/COORDINATOR_RAMIFIED_ENDPOINT_TEST_004.md',
'data/c150.refs/COORDINATOR_BOUNDARY_SYMBOL_TEST_005.md',
'data/c150.refs/COORDINATOR_FINITE_CONTACT_INGRESS_006.md',
'.agents/skills/construct-counterexamples/SKILL.md',
'.agents/skills/direct-proving/SKILL.md',
'results/c150/review_001/NATIVE_CALL_STARTED.json',
'results/c150/review_001/ACTUAL_RESPONSE.json',
'results/c150/review_001/NATIVE_RETURN_BINDING.json',
'results/c150/review_001/ACCEPTANCE.json'
];
for(const path of paths){const b=fs.readFileSync(path); const item={path,bytes:b.length,sha256:crypto.createHash('sha256').update(b).digest('hex'),read:'FULL'};const j=r.additional.findIndex(x=>x.path===path);if(j>=0)r.additional[j]=item;else r.additional.push(item);}
r.updated_utc=new Date().toISOString();
r.literature={theorem_search:'User rejected; not retried',papers:[{source:'Tsuno1976 J.Math.Soc.Japan 28(2)304 primary PDF',read:'All three pages through web display',consumed:'Method comparison only; not imported because the actual support tube is not the required pluriharmonic sublevel and the fixed db symbol is characteristic'},{source:'Igari2004 J.Math.Soc.Japan 56(1)87 primary PDF',read:'Lines 0-256, approximately first four pages only',consumed:'Definitions and candidate hypotheses examined; proof incomplete, no theorem imported'},{source:'Mikhailov1958 mathnet sm4998',read:'Metadata only; PDF failed',consumed:'None'},{source:'Michalik arXiv 2103.15879',read:'Partial first five pages only',consumed:'None'}]};
fs.writeFileSync(p,JSON.stringify(r,null,2)+'\n');
const ledgerPath='results/c150/CYCLE_AND_BRANCH_LEDGER.json';
const l=JSON.parse(fs.readFileSync(ledgerPath,'utf8'));
l.cycles.find(x=>x.id==='new_Goursat_charts').status='RETHLAS_VERIFIED review_001 R/G/L exact frozen scope';
l.new_author_candidate={path:'PA_ZERO_SCALED_GOURSAT_HARTOGS.md',scope:'Pa=0,chi!=0',status:'UNREVIEWED',new_carrying_period:false};
l.accepted_history='C149 original C0!=0 short carrying history; C150 review_001 adds R/G/L source results only';
fs.writeFileSync(ledgerPath,JSON.stringify(l,null,2)+'\n');
const a=JSON.parse(fs.readFileSync('results/c150/review_001/ACCEPTANCE.json','utf8'));
const checks=[['STATEMENT.md',a.frozen_statement_sha256],['PROOF.md',a.frozen_proof_sha256],['REQUEST.json',a.request_sha256],['ACTUAL_RESPONSE.json',a.actual_response_sha256]];
const result=checks.map(([name,want])=>{const got=crypto.createHash('sha256').update(fs.readFileSync('results/c150/review_001/'+name)).digest('hex');return {name,sha256:got,match:got===want};});
if(result.some(x=>!x.match))throw Error('Frozen binding mismatch');
fs.writeFileSync('results/c150/REVIEW001_RETURN_BYTE_CHECK.json',JSON.stringify({at:new Date().toISOString(),scope:'Byte binding only; no C149 re-verification',checks:result},null,2)+'\n');
console.log(JSON.stringify({read_scope_updated:true,frozen_bindings:result}));
