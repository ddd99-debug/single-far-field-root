"""Bind complete mathematical dependencies; no native/Git/model execution."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

OUT=Path(__file__).resolve().parent
RELAY=OUT.parent.parent
expected={
 'continuation_009/borel_actual_instance/observed_native_BOREL_FLAT_FAMILY.md':'fd13ec7d99ef07e2259cd8350f58e655be9d49ef2f474acfbab1b2017bbd47fe',
 'continuation_008/third_order_attack/PROOF.md':'c0d6043285cafe9310278588a39539326a84e924e116fb82f3273104a773847e',
 'continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md':'d970b94fd797fc595a023d5809c8b273c5ab77813f99938eb6d24081237d00b0',
 'continuation_008/third_order_attack/STATEMENT.md':'fd2c44ae46e2ab1e112eb191d5c2ec7f9e9f1d2f084ff4c46e891a9091f93f50',
 'continuation_008/verification/M47_entire_curved_incident_actual_agreement/proof.md':'f33d046790045becb776266121b188d0b01cb7fc04a96a73ac52d8f8582eb2b4',
 'continuation_008/curved_incident_test/PROOF.md':'47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab',
 'continuation_008/curved_incident_test/STATEMENT.md':'982211459ab41295e284ff4eecdf28aab3ba2c0407937e895aeb8fcb268ae581',
 'continuation_007/physical_two_jet_hostile_review/COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md':'fe16ed3e2eda77a4462e5f1c31672f69e8be07a0cdf0bef579bbf39bd3811165',
 '.runtime/generation/data/relay001/continuation_009_third_pass.refs/borel/2110.05393v2.pdf':'f13763dad51aaf9b68cc5349ff0448f9d9ea2e6ce8a1d343994f4a661cec97e4',
 '.runtime/generation/data/relay001/continuation_009_third_pass.refs/borel/2110.05393v2.txt':'ec14c38e616f13f710092a3f4a7c4bb0c874d625824b473db9b033edf987cc24',
}
sources={}
checks=[]
def read(p):
 target=(RELAY/p).resolve();assert target.is_relative_to(RELAY.resolve())
 b=target.read_bytes();sources[p]={'bytes':len(b),'sha256':sha256(b).hexdigest()}
 return b
def txt(p):return read(p).decode('utf-8-sig').replace('\r\n','\n').replace('\r','\n')
def check(label,test):checks.append({'check':label,'passed':bool(test)})
for p,h in expected.items():
 check('expected exact source '+p,sha256(read(p)).hexdigest()==h)
 sources[p]['expected_sha256']=h

source_map='continuation_008/third_order_attack/SOURCE_BINDING.json'
mapping=json.loads(txt(source_map))
for s in mapping['sources']:
 check('M48 original carrying source '+s['path'],sha256(read(s['path'])).hexdigest()==s['sha256'])
 sources[s['path']]['expected_sha256']=s['sha256']
 sources[s['path']]['original_role']=s['role']

p47='continuation_008/verification/M47_entire_curved_incident_actual_agreement/proof.md'
p48='continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md'
full47=txt(p47);full48=txt(p48)
statement47='continuation_008/verification/M47_entire_curved_incident_actual_agreement/statement.md'
full47statement=txt(statement47)
for p in ['continuation_008/third_order_attack/PROOF.md','continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md']:
 check('complete selected source is in actual M48 carrying packet '+p,txt(p).strip() in full48)
for s in mapping['sources']:
 p=s['path']
 if p.endswith('.md') or (p.endswith('.py')) or p.endswith('certificate.json'):
  destination=full47statement if p.endswith('/STATEMENT.md') else full47
  check('complete M47 proof/statement packet contains required seed source '+p,txt(p).strip() in destination)
check('complete collar supplement in M47 smaller packet',txt('continuation_007/physical_two_jet_hostile_review/COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md').strip() in full47)

native='.runtime/generation/results/relay001/continuation_009_third_pass/BOREL_FLAT_FAMILY.md'
snapshot='continuation_009/borel_actual_instance/observed_native_BOREL_FLAT_FAMILY.md'
native_current_equals_snapshot=read(native)==read(snapshot)
result={
 'created_at_utc':datetime.now(timezone.utc).isoformat(),
 'contract':'A_INDEPENDENT_RELAY_V1_20260908','device':'A',
 'requested_model':'GPT-6 Astra / ultra','effective_backend':'UNVERIFIED',
 'mathematical_status':'Complete canonical applicability candidate prepared from the bound full observed Borel theorem and complete fixed M48 recursion; no fresh submission by this author.',
 'native_input_observation':json.loads((OUT/'NATIVE_OBSERVATION.json').read_text(encoding='utf-8')),
 'native_current_equals_snapshot_at_binding_time':native_current_equals_snapshot,
 'native_terminal_status_claimed':False,
 'coherence_basis':'Explicit natural-number recursion uses only fixed prefix and n, never terminal N. Not an inference from arbitrary separate finite-N existence.',
 'common_outgoing_domain':'All constructed s_n are actual on r>0; use the single r_*=a/2 for X.',
 'retained_seed':'Canonical v1=p-U0, s1=Vp, exact M47 v2/Zs/f/g and direct M48 third coefficients.',
 'minimal_complete_appendices':[
  snapshot,
  'continuation_008/third_order_attack/PROOF.md',
  'continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md',
  p47,
  statement47,
  'continuation_009/borel_actual_instance/PRIMARY_SOURCE_APPLICABILITY.md',
 ],
 'primary_source':{'url':'https://arxiv.org/pdf/2110.05393v2','theorem':'Theorem 4.1',
                   'read_scope':'Geometry (1), boundary-map definition, Theorem 2.3 positive-real-k argument, complete Propositions 3.1--3.4, Theorem 4.1 proof and Remark 4.2.',
                   'full_PDF_or_extracted_text_copied_publicly':False},
 'sources':dict(sorted(sources.items())),
 'checks':checks,'all_binding_checks_pass':all(x['passed'] for x in checks),
 'new_numerical_replay':'NOT_RUN','new_native_request':'NOT_RUN','new_literature_retrieval':'NOT_RUN',
 'git_operations':'NOT_RUN','old_source_writes':False,'original_goal_completed':False,
 'M50_or_M53_or_non_tempered_v2_used_as_premise':False,
}
for p in result['minimal_complete_appendices']:
 if p not in result['sources']:
  b=read(p);result['sources'][p]=sources[p]
(OUT/'SOURCE_BINDING.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'all_binding_checks_pass':result['all_binding_checks_pass'],
                  'checks':len(checks),'sources':len(result['sources']),
                  'native_current_equals_observed_snapshot':native_current_equals_snapshot,
                  'failures':[x for x in checks if not x['passed']]},indent=2))
raise SystemExit(0 if result['all_binding_checks_pass'] else 1)
