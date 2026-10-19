// Creates a new immutable author packet. It performs no submission or model call.
const fs=require('fs'),crypto=require('crypto');
const dir='results/c150/review_001';
if(fs.existsSync(dir))throw Error('Refuse to overwrite frozen review_001');
const read=p=>fs.readFileSync(p), str=p=>read(p).toString('utf8');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const request=JSON.parse(str('data/c150.refs/math_review_002_REQUEST.json'));
const proof2=read('data/c150.refs/proof2');
if(sha(proof2)!=='1087225c5822841937956ae63727845133899775b2c2b9868f519f988bedc676')throw Error('proof2 binding');
const lines=proof2.toString('utf8').match(/[^\n]*(?:\n|$)/g).filter(x=>x.length);
const slice=(a,b)=>lines.slice(a-1,b).join('');
const original=suffix=>{const d=request.dependencies.find(x=>x.path.endsWith(suffix));if(!d)throw Error(suffix);if(sha(Buffer.from(d.proof_inline))!==d.sha256)throw Error('inline hash');return d;};
const root=str('results/c150/PHYSICAL_ROOT_LIFT.md').split('## Endpoint contact and finite-order smoothness')[0];
const goursat=str('results/c150/GOURSAT_SEED_DRAFT.md');
const atlas=str('results/c150/SEED_ATLAS.md');
const d007=original('COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md'),d009=original('DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md');
const dependencies=[
 {id:'PHYSICAL_FOUNDATION',source:'data/c150.refs/proof2',source_sha256:sha(proof2),lines:[718,761],scope:'Only fixed-obstacle physical foundation, smooth traces and outgoing uniqueness needed for the original same-data exterior identity.',text:slice(718,761)},
 {id:'TWO_PHASE_IDENTITY',source:'data/c150.refs/proof2',source_sha256:sha(proof2),lines:[923,993],scope:'Complete section1: original two-layer field, sharp and same-data identity. No other C143 result imported.',text:slice(923,993)},
 {id:'ORIGINAL_009',source:'data/c150.refs/proof2',source_sha256:sha(proof2),original_path:d009.path,original_sha256:d009.sha256,scope:'Original r,A,t,b and physical support-tube conventions. Complete antecedent reproduced; later consequences not inherited beyond their exact scope.',text:d009.proof_inline},
 {id:'ORIGINAL_007',source:'data/c150.refs/proof2',source_sha256:sha(proof2),original_path:d007.path,original_sha256:d007.sha256,scope:'Complete elementary physical-tube and compact-leaf proof, actual finite widths and open-overlap matching.',text:d007.proof_inline}
].map(d=>({...d,bytes:Buffer.byteLength(d.text),sha256:sha(Buffer.from(d.text))}));
const statement=str('results/c150/review_statement_draft.md');
const intro='# Complete proof of the narrowly scoped C150 source theorem\n\nThis is new author mathematics submitted for a single independent review by the coordinator, not an inherited correct verdict. Review R, G and L exactly as stated. Do not promote whole-M coverage, Xi transport or a middle arrival. The old C149 verdict is not being reverified. All load-bearing antecedent text actually used is included below. No external paper result is a new premise.\n\n';
let proof=intro+'# Part R: all-support physical root and Q-open zero germ\n\n'+root+'\n# Part G: convergent full-field construction and exact endpoint matching\n\n'+goursat+'\n# Part L: finite compact source cover, including cross-foot gluing\n\n'+atlas+'\n# Complete used antecedents\n\n';
for(const d of dependencies)proof+='\n## '+d.id+'\n\nScope: '+d.scope+'\n\nSource SHA-256: '+d.source_sha256+'\nConsumed text SHA-256: '+d.sha256+'\n\n'+d.text+'\n';
const bindings={problem_id:'c150',review:'review_001',created_utc:new Date().toISOString(),binding_policy:'Exact frozen UTF-8 bytes; no claimed review before actual response',statement:{bytes:Buffer.byteLength(statement),sha256:sha(Buffer.from(statement))},proof:{bytes:Buffer.byteLength(proof),sha256:sha(Buffer.from(proof))},dependencies:dependencies.map(({text,...d})=>d),author_inputs:['results/c150/PHYSICAL_ROOT_LIFT.md','results/c150/GOURSAT_SEED_DRAFT.md','results/c150/SEED_ATLAS.md','results/c150/review_statement_draft.md'].map(p=>({path:p,bytes:read(p).length,sha256:sha(read(p))}))};
const deps={problem_id:'c150',review:'review_001',new_claims:['R','G','L'],dependencies,external_papers_used:[],not_imported:['C149 correct beyond exact scoped antecedents','011 analytic regularity','finite-order smoothness implies analytic extension','coordinator symmetric sextic as same-data evidence']};
const req={problem_id:'c150',review_id:'review_001',status:'FROZEN_NOT_SUBMITTED',submission_owner:'coordinator only',requested_model:'existing authenticated Astra/ultra/priority',backend_attestation:'UNKNOWN',statement,proof,dependencies,statement_sha256:bindings.statement.sha256,proof_sha256:bindings.proof.sha256,claimed_scope:['R: whole-M physical root lift and Q-open zero labels before the endpoint','G: actual full ambient seeds when P_a!=0, including chi=0','L: compact same-leaf continuation and compact E subset M_simple source cover'],excluded_scope:['P_a=0','M_simple=M','whole K_M','new Xi connection or transport','new middle','T_QN','general CB'],review_focus:['Goursat coefficient recurrence and all factorial/convolution estimates','actual complete initial slice and epsilon-independent graph coefficient bounds','Q-open zero propagation, connected graph/tube epigraph and final open-overlap field identity','physical source/root labels and full compact-leaf antecedent','no assumed second trace, nondegeneracy, numerical root tracking, or genericity'],author_permission_to_submit:false};
fs.mkdirSync(dir);
const contents={'STATEMENT.md':statement,'PROOF.md':proof,'DEPENDENCIES.json':JSON.stringify(deps,null,2)+'\n','DEPENDENCY_BINDINGS.json':JSON.stringify(bindings,null,2)+'\n','REQUEST.json':JSON.stringify(req,null,2)+'\n'};
for(const [n,c]of Object.entries(contents))fs.writeFileSync(dir+'/'+n,c,{flag:'wx'});
const hashes=Object.keys(contents).map(n=>sha(read(dir+'/'+n))+'  '+n).join('\n')+'\n';
fs.writeFileSync(dir+'/CHECKSUMS.sha256',hashes,{flag:'wx'});
fs.writeFileSync(dir+'/REVIEW_READY','REVIEW_READY\nFrozen UTC: '+bindings.created_utc+'\nSubmission owner: coordinator only. Author did not submit.\n'+hashes,{flag:'wx'});
fs.appendFileSync('memory/c150/events.jsonl',JSON.stringify({id:'REVIEW001-FROZEN',utc:bindings.created_utc,status:'FROZEN_NOT_SUBMITTED',path:dir,statement_sha256:req.statement_sha256,proof_sha256:req.proof_sha256,scope:req.claimed_scope,not_claimed:req.excluded_scope})+'\n');
console.log(JSON.stringify({status:'REVIEW_READY',path:dir,statement_sha256:req.statement_sha256,proof_sha256:req.proof_sha256,proof_bytes:Buffer.byteLength(proof),submitted:false}));
