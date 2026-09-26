from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

BASE = Path('results/c018_original/C018_NATIVE_LEAD_001')
OUT = BASE/'phase_075/reviews/R_DEPENDENCY/global_followthrough'
AUTHOR = BASE/'phase_075/tasks/B2/global_followthrough'
FLOW = BASE/'phase_075/reviews/R_PHYSICS/global_followthrough/AUTHOR_RESEARCH_COMPLETE_FLOW.md'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def emit(name, data): (OUT/name).write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')

repair = json.loads((AUTHOR/'REPAIR_BINDINGS.json').read_text(encoding='utf-8'))
checks = []
for group in ['old_bytes_preserved', 'new_bytes']:
    for name, sha in repair[group].items():
        good = digest(AUTHOR/name) == sha
        checks.append({'check':'repair '+group+' '+name, 'pass':good})
        assert good, (group,name)
before = (AUTHOR/'PROOF.md').read_text(encoding='utf-8').split('## 6.')[0]
after = (AUTHOR/'PROOF_REPAIRED.md').read_text(encoding='utf-8').split('## 6.')[0]
checks.append({'check':'pre-Section-6 decoded proof text retained', 'pass':before==after})
assert before == after
flow_sha = '3f0af4e2cadef547bb20344753250dec673be83cc26bca0b536562a70f2be8db'
checks.append({'check':'exact independently reviewed flow author object', 'pass':digest(FLOW)==flow_sha})
assert digest(FLOW) == flow_sha

prior = json.loads((OUT/'DEPENDENCY_BINDINGS.json').read_text(encoding='utf-8'))
paths = [Path(x['path']) for x in prior['sources']]
paths += [AUTHOR/n for n in ['PROOF_REPAIRED.md','RESULT_REPAIRED.md','REPAIR.md','REPAIR_BINDINGS.json']]
paths += [FLOW]
now = datetime.now(timezone.utc).isoformat()
sources = [{'path':str(p).replace('\\','/'), 'sha256':digest(p)} for p in paths]
emit('FINAL_SOURCE_BINDINGS.json', {'created_utc':now, 'sources':sources, 'repair_and_flow_binding_checks':checks,
      'all_checks_pass':all(x['pass'] for x in checks), 'initial_snapshot_retained':'DEPENDENCY_BINDINGS.json',
      'scope':'Actual current source hashes; identity is not mathematical acceptance'})
status = {'review_id':'C081_R_DEPENDENCY_GLOBAL_FOLLOWTHROUGH', 'completed_utc':now,
          'verdict':'CHECKPOINT', 'RH_MODE':'RETHLAS_ONLY', 'backend_identity':'UNVERIFIED',
          'role':'nonauthor independent reviewer',
          'reviewed_objects':['B2 PROOF_REPAIRED.md complete','R_PHYSICS AUTHOR_RESEARCH_COMPLETE_FLOW.md complete'],
          'original_target':'UNRESOLVED', 'native_verifier_called':False, 'native_acceptance_inherited':False,
          'native_req1_accounting_from_root':{'submitted':1,'completed':1,'pending':0},
          'initial_findings':[{'id':'B2_S6_INCOMPLETE_BOUNDARY','kind':'scope error',
             'description':'Sigma wholly in G did not justify omitting enclosed physical-wall layers',
             'status':'CLOSED in complete PROOF_REPAIRED.md',
             'repair':'Entire boundary and compact containment for Sigma-only formula; signed physical-wall layer otherwise'}],
          'remaining_scoped_mathematical_errors_or_gaps_found':[],
          'historical_N128_certificate_replayed':False,
          'exact_stored_bound_and_binding_checks':len(prior['checks']),
          'repair_and_flow_binding_checks':len(checks),
          'all_executed_checks_pass':prior['all_checks_pass'] and all(x['pass'] for x in checks),
          'first_original_open_arrow':'Exclude, or physically realize with a second admissible wall, a bounded GLOBAL nonzero component of an actual coefficient-one-plane sound-soft field.',
          'reports':['REPORT.md','COMPLETE_FLOW_REPORT.md']}
emit('REVIEW_STATUS.json',status)
emit('STATE_DELTA.json',{'scope':'review-local only; no control files edited','verdict':'CHECKPOINT',
      'original_target':'UNRESOLVED','closed_review_finding':'B2_S6_INCOMPLETE_BOUNDARY',
      'native_claim_promotions':[], 'new_scoped_review_conclusions':[
       'Repaired rough stress/source follow-through has no remaining scoped gap found',
       'Complete exterior field-preserving flow proof has no scoped gap found'],
      'first_open_arrow':status['first_original_open_arrow']})
(OUT/'RESULT.md').write_text('''# Independent global follow-through review result

Terminal verdict: CHECKPOINT.

B2's original Section 6 omitted a necessary complete-boundary hypothesis. The complete repaired proof now retains the physical-wall layer when V abuts or surrounds the old obstacle; this finding is closed. The rough distributional split, infinity interference signs and toroidal phase-cut tests check out.

The separately authored complete-flow extension was independently reviewed in full. Its cross-gradient vector field has a globally Lipschitz zero extension and a complete analytic exterior flow preserving U and volume. The actual boundary-phase construction supplies a nonzero example. No scoped gap was found; this gives no second obstacle or original counterpair.

REPORT.md and COMPLETE_FLOW_REPORT.md contain the independent derivations, exact dependency boundaries and limitations. FINAL_SOURCE_BINDINGS.json binds all reviewed sources. Eleven stored-bound/binding checks and seven repair/flow binding checks pass. No full N=128 replay or new native verification was performed. Native req1 accounting remains root-reported 1/1/0, without extending its acceptance to either new object. The original target is unresolved.
''', encoding='utf-8')
(OUT/'DEPENDENCY_GRAPH.mmd').write_text('''flowchart TD
  B4[B4 rough GLOBAL component H1_0 and energy] --> R[Rough compact stress and source localization]
  S51[phase051 complete smooth stress and infinity derivation] --> R
  R --> C[Equal opposite interface terms; no contradiction]
  T[Exact auxiliary toroidal eigenfield] --> K[Phase cut energy and zero multiplier work]
  PV[phase013 SV/PV complete physical vortex proof] --> J[Local current reversal corollary only]
  Q[Complete-boundary repair including old physical wall] --> C
  F[B4 physical regularity and outgoing kernel] --> X[Cross-gradient bounded Lipschitz zero extension]
  P[phase013 S/P all-mode boundary phase coefficient] --> N[Actual nonzero collar Jacobian]
  X --> FL[Complete analytic exterior flow preserving U and volume]
  N --> FL
  C --> O[Original physical wall implication still open]
  K --> O
  J --> O
  FL --> O
''',encoding='utf-8')
files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != 'CHECKSUMS.sha256')
(OUT/'CHECKSUMS.sha256').write_text(''.join(f'{digest(p)}  {p.name}\n' for p in files),encoding='utf-8')
print(json.dumps({'completed_utc':now, 'review_status':status,
 'report_sha256':digest(OUT/'REPORT.md'), 'flow_report_sha256':digest(OUT/'COMPLETE_FLOW_REPORT.md'),
 'checksums_sha256':digest(OUT/'CHECKSUMS.sha256')},indent=2))
