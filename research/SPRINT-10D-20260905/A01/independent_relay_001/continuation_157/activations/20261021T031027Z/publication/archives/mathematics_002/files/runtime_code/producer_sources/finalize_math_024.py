"""Freeze root adjudication and complete public native evidence; no models."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,base64,importlib.util
A=Path(__file__).resolve().parents[2];P=A/'coordinator';V=A/'native/verification'
RID='20261021T061334Z_982b7f567516';S=V/'results'/RID
D=P/'accepted_math_001';assert not D.exists()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
actual=json.loads((A/'runtime/native_review001/ACTUAL_RETURN.json').read_bytes())
ver=json.loads((S/'verification.json').read_bytes())
assert actual['response']==ver and ver['verdict']=='correct'
assert not ver['verification_report']['critical_errors'] and not ver['verification_report']['gaps']
assert sha((S/'verification.json').read_bytes())=='4e5b8d326af350ef96c7ce55c122ff22e76b96987984da5e240ca4ed1f14fb19'
req=json.loads((P/'review_packet_001/REQUEST.json').read_bytes())
for key,fn in [('statement','SUBMITTED_STATEMENT.md'),('proof','SUBMITTED_PROOF.md')]:
 assert req[key].encode()==(P/'review_packet_001'/fn).read_bytes()
for row in json.loads((P/'review_packet_001/FILE_MANIFEST.json').read_bytes())['files']:
 assert sha(Path(row['frozen_path']).read_bytes())==row['sha256']
reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0
assert all(r['state'] in ('stopped','completed','not_started') for r in reg['roles'])
spec=importlib.util.spec_from_file_location('owned_guard',A/'runtime/goal_resource_guard_003.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
checked=[]
for role in reg['roles']:
 for p in role.get('owned_processes',[]):
  observed=guard.process_time(p['pid']);assert observed!=p['creation_time_100ns']
  checked.append({**p,'observed_creation_time_100ns':observed,'original_identity_live':False})
D.mkdir();N=D/'native_actual';N.mkdir();records=[]
def cp(p,rel):
 b=p.read_bytes();out=N/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
 records.append({'original_path':str(p),'archived_relative_path':rel,'bytes':len(b),'sha256':sha(b)})
for p in sorted(S.iterdir()):
 if not p.is_file() or p.name in ('log.md','prompt.md'):continue
 if p.suffix in ('.md','.json','.jsonl','.mmd','.sha256'):cp(p,'results/'+p.name)
 elif p.suffix=='.log':cp(p,'stdout/'+p.name+'.md')
 elif p.name=='reproduced_point_nodes.npy':
  b=p.read_bytes();v={'original_path':str(p),'bytes':len(b),'sha256':sha(b),'encoding':'base64','data':base64.b64encode(b).decode()}
  save(N/'REPRODUCED_POINT_NODES_BASE64.json',v)
  records.append({k:v[k] for k in ('original_path','bytes','sha256')}|{'archived_relative_path':'REPRODUCED_POINT_NODES_BASE64.json','transport':'base64 exact decode'})
for n in ('review_c157.py','replay_c157.py','record_checks_c157.py','point_and_stripe_c157.py','independent_constants_c157.py','finalize_c157.py'):
 cp(V/n,'review_code/'+n)
for p in sorted((V/'memory'/RID).glob('*.json*')):cp(p,'mathematical_memory/'+p.name)
for n in ('STARTED.json','ACTUAL_REQUEST.json','ACTUAL_RETURN.json','EXITING.json'):
 cp(A/'runtime/native_review001'/n,'runner/'+n)
cp(V/'api/server.py','native_implementation/api_server.py')
cp(V/'mcp/server.py','native_implementation/mcp_server.py')
save(D/'NATIVE_EVIDENCE_MAP.json',{'at':datetime.now(timezone.utc).isoformat(),'run_id':RID,'files':records,'private_cli_transcript_exported':False,'excluded':'Full private CLI log; its identity/hash is bound in NATIVE_RUNTIME_IDENTITY.json. Unchanged scratch copies reuse frozen mathematical input.'})
pub=json.loads((A/'publication/LAST_PUBLICATION.json').read_bytes())
sources={}
for name in ('math/STATEMENT.md','math/PROOF.md','math/DEPENDENCIES.md','math/FULL_BOX_CERTIFICATE_001.json','math/GEOMETRY_PARAMETER_ERROR_LEDGER.md'):
 row=pub['files'][name]
 sources[name]={k:row[k] for k in ('bytes','sha256','remote_commit','remote_path')}
 sources[name]['url']='https://github.com/ddd99-debug/single-far-field-root/blob/'+row['remote_commit']+'/'+row['remote_path']
save(D/'FIXED_MATHEMATICS_LINKS.json',sources)
acc={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','goal_id':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c',
 'evidence_grade':'CERTIFIED_NUMERIC','root_mathematical_adjudication':'ACCEPTED_EXACT_SUBMITTED_SCOPE',
 'native_run_id':RID,'native_verdict':'correct','verdict_sha256':sha((S/'verification.json').read_bytes()),
 'statement_sha256':sha(req['statement'].encode()),'submitted_proof_sha256':sha(req['proof'].encode()),
 'author_statement_sha256':'982b7f5675163636e1abca9cf2c90477ef0f0cdee65fc336375c6b77b2c156e9',
 'author_proof_sha256':'dac993d007b837aea6a7050703dbc6cdb6fed3a8120fb14d2720986b2fbc4028',
 'original_box':{'rho':[['19','25'],['77','100']],'k':[['16','1'],['65','4']],'direction':'e1','incident_coefficient':1},
 'accepted_conclusion':'For every parameter in the original closed box, Re U_(rho K)(r_*e2;k,e1)>701/1000. Therefore the complete outer-wall residual is nonzero and complete complex far fields differ.',
 'uniform_margin':['701','1000'],'all_resonances_and_multiplicities_retained':True,
 'arithmetic_premises':['IEEE binary64 round-to-nearest basic arithmetic and correctly rounded sqrt','gradual underflow','no overflow','classical real dot products with arbitrary association; FMA covered'],
 'reproduction_scope':{'point_nodes':8192,'frequency_surface_nodes':18432,'full_frequency_surface_rerun':False,'full_anchor_surface_rerun':False,'all_logs_and_continuous_error_chain_reviewed':True},
 'connector_exception':'Native CLI audit actually returned. MCP memory_init and arXiv retrieval were refused by never-approval policy. Reviewer used activation-local upstream memory/output implementations for persistence and the supplied primary source for reference comparison. Connector success is NOT claimed; failure records and actual alternate persistence source are preserved. Root did not repeat a denied call or modify permissions.',
 'Horizon_Lean':'NOT_RUN_NOT_FORMALIZED','binary_hardware_formal_proof':False,
 'first_unproved_arrow_within_A157_under_declared_arithmetic_premises':None,
 'general_homothetic_family':'UNRESOLVED','T_QN':'UNRESOLVED','general_CB':'UNRESOLVED',
 'old_evidence_changed':False,'canonical_changed':False,'old_goal_changed':False,
 'native_inflight':0,'owned_research_processes':checked,'goal_completion':'PENDING_MATHEMATICS_AND_SEPARATE_RECEIPT_PUBLICATION_READBACK'}
save(D/'ACCEPTANCE.json',acc)
lines=['# C157 — complete original-box exclusion','',
'Root adjudication: **CERTIFIED_NUMERIC**, with actual independent native verdict **correct**.',
'',
'For K={sum_j(x_j^4+x_j^2)<1}, d=e1, p=exp(i k x1), r_*^2=(sqrt(5)-1)/2, the accepted result is',
'',
'    Re U_(rho K)(r_*e2;k,e1) > 701/1000',
'',
'for every rho in [19/25,77/100] and k in [16,65/4], including all closed endpoints and all resonance multiplicities.',
'Thus the complete residual U_(rho K)|partial K is nonzero, and K and rho K do not have the same full complex far field for that unit plane wave.',
'',
'The new carrying step is an actual uniform continuous-field certificate: the same exact PDE approximant is bounded on the whole physical wall, with full spatial/frequency tails, actual arithmetic allowances and complete exterior PDE error. The exact inequalities are G<2967/1000000, T<582/15625, Re u_h>4/5 and |u_h-U_K|<(35/2)G+(5/4)T. They give a strict margin above 701/1000. The auxiliary finite field is never substituted for the physical solution.',
'',
'The computation covers every required surface stripe. Independent review rederived the full chain, reran exact audits and assembly, all 8192 point nodes, and one complete 18432-node frequency stripe. It did not reevaluate all other surface nodes. The accepted numerical premises are explicit in ACCEPTANCE.json and the complete native report; no Lean or formal hardware/binary proof is claimed.',
'',
'The first unproved arrow for this precise A157 claim is **none under those declared arithmetic premises**. The entire homothetic family, T_QN and general CB remain UNRESOLVED. No transfer from this one fixed direction and parameter box to arbitrary obstacle pairs is proved. No new exact counterexample was constructed.',
'',
'**Unique recommended next decision:** retain this box as excluded and stop refining its margin; any separately authorized next phase should address actual physical nonzero source data in an explicitly identified remaining range. Do not launch C158.',
'',
'The Goal remains active until the mathematics commit, separate receipt and all raw-byte readbacks, followed by an actual completion-state readback. This mathematical acceptance does not pre-announce operational completion.',
'',
'The MCP approval failures and the reviewer\'s local upstream persistence path are preserved explicitly. They are not reported as successful connector calls or mathematical rejections.',
'',
'## Fixed proof and dependency locations','']
for key,row in sources.items():lines.append('- ['+key+']('+row['url']+') — SHA256 '+row['sha256'])
(D/'RESULT.md').write_bytes(('\n'.join(lines)+'\n').encode())
save(D/'OBJECT_INDEX.json',{'at':datetime.now(timezone.utc).isoformat(),'math':sources,'acceptance':'ACCEPTANCE.json','native_evidence_map':'NATIVE_EVIDENCE_MAP.json','native_verdict':'native_actual/results/verification.json','sequential_review':'native_actual/results/SEQUENTIAL_REVIEW.md','operational_completion':'separate later receipt; not yet asserted'})
(D/'REPRODUCTION.md').write_text('''# Reproduction and evidence boundaries

Use the immutable FILE_MANIFEST.json, SOURCE_BINDINGS and the final all-object index to recover the exact author files. Exact coefficient inputs are JSON float.hex dyadics. All public author source, errors, failed attempts and complete stripe logs are preserved. No optimizer output is a proof premise.

The whole physical proof is the fixed PROOF.md, with DEPENDENCIES.md and the primary source identity. The full-field certificate, rather than a finite matrix residual, gives the conclusion. The arithmetical trust model is explicitly recorded in ACCEPTANCE.json.

The native actual report supplies its executable reconstruction recipe. The six reviewer scripts are preserved in native_actual/review_code. Their relative paths originally referred to the activation-local verification workspace, frozen packet and review results. Restore that layout from the source map before replay; do not infer a mathematical failure from a missing historical absolute path.

All original author surface evaluations completed. Independent review repeated exact audits/assembly, every point-observation node and one complete surface stripe, not every surface evaluation. The reproduced point-node .npy is archived losslessly as base64 JSON with its original byte count/hash.

The entire private CLI transcript is excluded. The exact submitted mathematical prompt, actual command, runtime identity, numerical scripts, mathematical checks, tool failures and returned verdict are retained. No formal Lean build or hardware proof occurred.
''',encoding='utf8')
print(json.dumps({'accepted_scope':'A157_ORIGINAL_CLOSED_BOX','grade':'CERTIFIED_NUMERIC','native_verdict':'correct','new_evidence_files':len(records),'owned_research_live':False,'native_inflight':0,'goal_complete':False}))

