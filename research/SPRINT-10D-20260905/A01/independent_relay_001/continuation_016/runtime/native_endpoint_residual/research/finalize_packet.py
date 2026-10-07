"""Build and seal this exact lane only; no verification service or state promotion."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PID = 'relay001/continuation_016_endpoint_residual'
REFS = ROOT / 'data' / (PID + '.refs')
LOGS = ROOT / 'logs' / PID
MEMORY = ROOT / 'memory' / PID

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p): return p.relative_to(ROOT).as_posix()
def write_json(p, x): p.write_text(json.dumps(x, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')

sources = {
 'LANE_OBJECTIVE.md':'Complete task-specific mathematical objective; read after original-first gate.',
 'REFERENCE_SCOPE.md':'Complete visibility and immutable-source scope.',
 'native/PROOF_NEW.md':'Complete forced W, model, exact R1/R2, and actual-Q exponential countertest.',
 'native/certify_blocks.py':'Complete computation source read, archived, adapted once, and rerun.',
 'M02_COMPLETE_PROOF.md':'Complete source read; load-bearing Lemmas1-4 for M02 only.',
 'TAIL_PROOF.md':'Complete source read; real-degree expansions, forced remainder, commutator and QTAIL boundary.',
 'ACTUAL_SOURCE_PROOF.md':'Complete source read; load-bearing Lemmas0,2,3; signed counterattacks retained.',
 'SIGNED_TRANSFORM_PROOF.md':'Complete angular/radial and full-source identities; no unsigned-to-signed inference.',
 'NEW_AUTHOR_CLARIFICATIONS.md':'Complete clarification; actual D lower and angular relative bounds.',
 'NEW_AUTHOR_BRIDGE_REPAIR.md':'Complete source; inner y nonzero and physical-source normalization.',
 'AUTHOR_NATIVE_BRIDGE_CLARIFICATIONS.md':'Complete source; high y sign and radial derivative justification. Complex-order claims not used.',
 'amplitude/STATEMENT.md':'Complete independent amplitude statement.',
 'amplitude/PROOF.md':'Complete independent amplitude proof.',
 'amplitude/comparison/NEGATIVE_AXIS_COUNTERTEST.md':'Complete adverse example and exact D1/D2 nonapplicability.',
 'spectral/STATEMENT.md':'Complete spectral and one-F endpoint hypotheses.',
 'spectral/PROOF.md':'Complete proof independently reconstructed; no actual common carrier inferred.',
 'spectral/SOURCE_BINDING.json':'Staged source binding, not a status premise.',
 'interface/STATEMENT.md':'Complete operator and common-carrier obstruction statements.',
 'interface/PROOF.md':'Complete proof, including all index exchanges and scope limits.',
 'interface/SOURCE_BINDING.json':'Staged source binding, not a status premise.',
 'good_radii/STATEMENT.md':'Complete fixed-function/fixed-family hypotheses.',
 'good_radii/PROOF.md':'Complete Jensen/product/annulus proof.',
 'local_mellin/STATEMENT.md':'Complete source read; abstract class definitions used.',
 'local_mellin/PROOF.md':'Complete source read; abstract closure proof used, complex-order Bessel application not imported.'
}
duplicates = [
 ('good_radii/PROOF.md','spectral/sources/good_radii_PROOF.md'),
 ('good_radii/STATEMENT.md','spectral/sources/good_radii_STATEMENT.md'),
 ('interface/PROOF.md','spectral/sources/interface_PROOF.md'),
 ('interface/STATEMENT.md','spectral/sources/interface_STATEMENT.md'),
 ('local_mellin/PROOF.md','interface/sources/kernel_PROOF.md'),
 ('SIGNED_TRANSFORM_PROOF.md','interface/sources/SIGNED_TRANSFORM_PROOF.md'),
 ('ACTUAL_SOURCE_PROOF.md','amplitude/sources/ACTUAL_SOURCE_PROOF.md'),
 ('M02_COMPLETE_PROOF.md','amplitude/sources/M02_COMPLETE_PROOF.md')
]

def build():
    original = ROOT / 'data' / (PID+'.md')
    target = HERE / 'ORIGINAL_TASK.md'
    assert not target.exists(), 'Preserve an existing original snapshot'
    target.write_bytes(original.read_bytes())
    text = original.read_text(encoding='utf-8')
    statement = text.split('\n\n',1)[1].split('\n## Independent research protocol',1)[0].rstrip()
    audit = (HERE/'SOURCE_AUDIT.md').read_text(encoding='utf-8')
    proof = (HERE/'PROOF_NEW.md').read_text(encoding='utf-8')
    blueprint = ('# Working blueprint: complete source audit and new residual reduction\n\n'
                 'Terminal verdict: CHECKPOINT. Author-side only; no verifier was called.\n\n'
                 'The whole original task is preserved byte-for-byte in ORIGINAL_TASK.md. '
                 'Its original mathematical statement is reproduced verbatim in the final target section.\n\n'
                 +audit+'\n\n'+proof+'\n\n'
                 '# target original:fixed-incidence-inverse-obstacle\n\n## statement\n\n'
                 +statement+'\n\n## proof\n\n'
                 'Not established. The complete preceding derivations are scoped results for the '
                 'actual forced auxiliary source. Neither whole-class uniqueness nor an exact '
                 'admissible coefficient-one physical pair has been obtained.\n\n'
                 'The one first open arrow is a signed lower for the complete explicit '
                 'Psi1=M1+R1 that survives the retained E7 error, or an exact determination '
                 'of its cancellation with that error. A local success would still require '
                 'further arrows to either original alternative. No assumption or source status '
                 'has replaced those obligations.\n')
    assert not (HERE/'blueprint.md').exists()
    (HERE/'blueprint.md').write_text(blueprint, encoding='utf-8')
    entries=[{'path':rel(REFS/name),'bytes':(REFS/name).stat().st_size,
              'sha256':sha(REFS/name),'scope':scope} for name,scope in sources.items()]
    eq=[]
    for left,right in duplicates:
        lh,rh=sha(REFS/left),sha(REFS/right)
        assert lh==rh, (left,right,'Source copies differ; inspect before using')
        eq.append({'read_source':rel(REFS/left),'bound_copy':rel(REFS/right),'sha256':lh,'byte_identical':True})
    for p in (ROOT/'AGENTS.md',original):
        entries.append({'path':rel(p),'bytes':p.stat().st_size,'sha256':sha(p),
                        'scope':'Authoritative local input read before references.'})
    write_json(HERE/'SOURCE_BINDINGS.json',{'created_utc':datetime.now(timezone.utc).isoformat(),
              'sources':entries,'checked_duplicate_bindings':eq,
              'status_is_not_a_premise':True,
              'complex_order_blueprint_imported':False,
              'real_degree_reconstruction':'SOURCE_AUDIT.md and PROOF_NEW.md'})
    checks=json.loads((LOGS/'exact_checks.stdout.json').read_text(encoding='utf-8-sig'))
    assert checks['spectral_all_index_beta_finite_checks']==126
    assert len(checks['forcing_first_radiation_cases'])==12
    cert=json.loads((LOGS/'block_02_certificate.json').read_text(encoding='utf-8'))
    assert cert['source_sha256']==sha(HERE/'certify_blocks.py')
    assert int(cert['computed_inverse_bound_numerator']) < 13*int(cert['arithmetic_scale'])
    assert cert['all_d_0_through_131_certified_nonzero'] is True
    assert (LOGS/'m02.stderr.txt').stat().st_size==0
    assert (LOGS/'exact_checks.stderr.txt').stat().st_size==0
    assert sha(HERE/'INITIAL_ASSESSMENT.md')=='a1fdc85310c2731fec4ba1ef7aa380661846dde36aa6914df33b4535f54d061e'
    assert not (HERE/'blueprint_verified.md').exists()
    final_statement=blueprint.rsplit('## statement\n\n',1)[1].split('\n\n## proof\n',1)[0]
    assert final_statement==statement
    report={'at_utc':datetime.now(timezone.utc).isoformat(),
            'original_task_copy_byte_identical':sha(target)==sha(original),
            'final_original_statement_exact':True,
            'assessment_unchanged':True,
            'bound_source_count':len(entries),'duplicate_source_pairs_identical':len(eq),
            'fresh_M02_inverse_bound_less_than_13':True,
            'finite_beta_checks':126,'finite_radiation_checks':12,
            'blueprint_verified_absent':True,
            'proof_verifier_called':False,
            'scope':'Artifact integrity and exact finite reports only, not proof verification.'}
    write_json(HERE/'PACKAGE_CHECK.json',report)
    write_json(LOGS/'exact_checks_execution.json',{
       'command':[sys.executable,'-Xutf8','-B',str(HERE/'exact_checks.py')],
       'returncode':0,'returncode_evidence':'Actual shell tool output: Exit code: 0',
       'start_time_recorded':False,
       'stdout_last_write_utc':datetime.fromtimestamp((LOGS/'exact_checks.stdout.json').stat().st_mtime,timezone.utc).isoformat(),
       'source_sha256':sha(HERE/'exact_checks.py'),
       'stdout_sha256':sha(LOGS/'exact_checks.stdout.json'),
       'stderr_sha256':sha(LOGS/'exact_checks.stderr.txt'),
       'python':sys.version,'scope':checks['scope']})
    print(json.dumps(report,indent=2))

def seal():
    # Runtime-owned launch.lock/native.log/run_status.json were not inspected or modified.
    log_names=['m02.stdout.txt','m02.stderr.txt','m02_execution.json','block_02_certificate.json',
               'exact_checks.stdout.json','exact_checks.stderr.txt','exact_checks_execution.json',
               'packet_build.stdout.json','packet_build.stderr.txt']
    files=[p for p in HERE.rglob('*') if p.is_file() and p.name not in ('CHECKSUMS.sha256','SEAL.json')]
    files += [LOGS/n for n in log_names]
    files += [p for p in MEMORY.glob('*') if p.is_file()]
    files += [REFS/'retrieval/native_pl_search.json']
    files=sorted(set(files),key=rel)
    for p in files:
        assert p.is_relative_to(ROOT) and p.exists()
    lines=[sha(p)+'  '+rel(p) for p in files]
    binding=json.loads((HERE/'SOURCE_BINDINGS.json').read_text(encoding='utf-8'))
    for row in binding['sources']:
        assert sha(ROOT/row['path'])==row['sha256'], row['path']
    seal={'at_utc':datetime.now(timezone.utc).isoformat(),'terminal_verdict':'CHECKPOINT',
          'checksum_entries_without_seal':len(lines),
          'bound_sources_rechecked':len(binding['sources']),
          'memory_snapshot_included':True,
          'runtime_owned_logs_excluded':['launch.lock','native.log','run_status.json'],
          'verified_blueprint_created':False,'verifier_called':False,
          'root_review_required':True}
    write_json(HERE/'SEAL.json',seal)
    lines.append(sha(HERE/'SEAL.json')+'  '+rel(HERE/'SEAL.json'))
    (HERE/'CHECKSUMS.sha256').write_text('\n'.join(sorted(lines))+'\n',encoding='utf-8')
    for line in lines:
        h,p=line.split('  ',1)
        assert sha(ROOT/p)==h,p
    print(json.dumps(seal,indent=2))

if __name__=='__main__':
    assert len(sys.argv)==2 and sys.argv[1] in ('build','seal')
    {'build':build,'seal':seal}[sys.argv[1]]()
