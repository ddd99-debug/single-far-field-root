"""Assemble the incomplete original blueprint and freeze artifact integrity.

Uses only the installed Python standard library. This is not proof verification.
Run from the generation workspace root. Does not touch previous continuations.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT=Path.cwd().resolve()
OUT=ROOT/'results/relay001/continuation_009'
INPUT=ROOT/'data/relay001/continuation_009.md'
AREAS=[OUT,ROOT/'memory/relay001/continuation_009',ROOT/'logs/relay001/continuation_009',ROOT/'data/relay001/continuation_009.refs']
for p in [INPUT,*AREAS]:
    p.resolve().relative_to(ROOT)
raw=INPUT.read_text(encoding='utf-8-sig')
statement=raw[raw.index('Fix the already specified real number k > 0'):raw.index('## Independent research protocol')].rstrip()
packet=(OUT/'SCOPED_THEOREM_PACKET.md').read_text(encoding='utf-8')
draft=('# Working blueprint: original problem remains incomplete\n\n'
       'Terminal verdict: CHECKPOINT. No native whole-problem verification has run. '
       'The complete scoped necessity argument below is not an original-target proof. '
       'The final target statement is copied verbatim from the current input.\n\n'
       +packet+'\n\n# theorem thm:original-target\n\n## statement\n\n'+statement
       +'\n\n## proof\n\n'
       'Not completed. The scoped lemmas give compulsory phase winding in a bounded '
       'zero-trace region if an ambiguous pair exists. The first unproved implication '
       'is that the full physical smooth sound-soft plane-wave conditions exclude '
       'such a region. No admissible exact pair for alternative B has been constructed. '
       'Neither alternative A nor alternative B is proved here.\n')
(OUT/'blueprint.md').write_text(draft,encoding='utf-8')
(OUT/'ORIGINAL_STATEMENT.md').write_text(statement+'\n',encoding='utf-8')
actual=draft.split('# theorem thm:original-target\n\n## statement\n\n',1)[1].split('\n\n## proof\n\n',1)[0]
assert actual==statement
assert not (OUT/'blueprint_verified.md').exists()
required=['RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','RESUME.md','INITIAL_JUDGMENT.md',
          'SCOPED_THEOREM_PACKET.md','NODAL_REGION_GEOMETRY.md','PHYSICAL_BRIDGE_ATTACK.md','FAILED_TESTS.md','SOURCE_RECORDS.md']
assert all((OUT/name).is_file() for name in required)
assert json.loads((OUT/'STATE_DELTA.json').read_text(encoding='utf-8'))['terminal_verdict']=='CHECKPOINT'
now=datetime.now(timezone.utc).isoformat()
validation={
    'timestamp_utc':now,'terminal_verdict':'CHECKPOINT','kind':'artifact_integrity_and_truthful_verification_status',
    'original_statement_verbatim':True,'required_round_artifacts_present':True,
    'whole_original_candidate_complete':False,'native_verify_proof_service_called':False,
    'native_verifier_output':None,'reason_no_native_verifier':'Current input prohibits whole-original verifier on partial work.',
    'scoped_verification':'Complete packets prepared for controller separate fresh verification.',
    'author_side_review':'AUTHOR_SIDE_REVIEW.json; actual branch review markdown in current logs',
    'blueprint_verified_exists':False,'formalization_attempted':False,'lean_axiom_audit':None,
    'exact_numerical_certificate':False,'sphere_probe':'exploratory float only',
    'proof_pass_claimed':False
}
(OUT/'VALIDATION.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
freeze={'timestamp_utc':now,'problem_id':'relay001/continuation_009','contract_revision':'A_INDEPENDENT_RELAY_V1_20260908',
        'status':'scoped_candidate_and_researched_impasse','original_verdict':'CHECKPOINT',
        'history_status':'fresh-context post-reveal; no old project proof contents read',
        'initial_judgment_precedes_source_exposure':True,
        'model_request':'gpt-6-astra','reasoning_effort_request':'ultra','runtime_model_independently_attested':False,
        'device':'A','RH_MODE':'RETHLAS_ONLY','whole_problem_verifier_called':False,
        'verifier_output':None,'prior_bytes_intentionally_modified':False,
        'hash_scope':'Original input plus static files in the four current output areas; manifests and controller live logs excluded.',
        'hash_exclusions':['**/CHECKSUMS.sha256','logs/relay001/continuation_009/native.log','logs/relay001/continuation_009/run_status.json'],
        'proof_status':'Scoped proofs await separate fresh verification; original theorem incomplete.'}
(OUT/'FREEZE.json').write_text(json.dumps(freeze,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
excluded={'logs/relay001/continuation_009/native.log','logs/relay001/continuation_009/run_status.json'}
paths={INPUT}
for area in AREAS:
    for p in area.rglob('*'):
        if not p.is_file(): continue
        rel=p.relative_to(ROOT).as_posix()
        if p.name=='CHECKSUMS.sha256' or rel in excluded: continue
        paths.add(p)
entries=[]
for p in sorted(paths,key=lambda p:p.relative_to(ROOT).as_posix()):
    rel=p.relative_to(ROOT).as_posix()
    digest=hashlib.sha256(p.read_bytes()).hexdigest()
    entries.append(f'{digest}  {rel}')
(OUT/'CHECKSUMS.sha256').write_text('\n'.join(entries)+'\n',encoding='utf-8')
for line in entries:
    digest,rel=line.split('  ',1)
    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest,rel
print(json.dumps({'artifact_checks':'passed','hashes_verified':len(entries),
                  'original_statement_characters':len(statement),'proof_verification':'not run',
                  'original_verdict':'CHECKPOINT'},ensure_ascii=False))
