"""Prepare only the fifth-pass namespace; audit every prior manifest read-only."""
from pathlib import Path
from hashlib import sha256
import json, re
OUT=Path(__file__).resolve().parent
W=OUT.parents[2]
PID='relay001/continuation_013_graph_trace'
REF=W/'data'/Path(PID+'.refs')
LOG=W/'logs'/PID
OLD=[
('continuation_013','d5be55076364786b6822fbaf67c4a9eb5fc217669df2eb1d9ff9637b210cdd61',71),
('continuation_013_postcomparison','ed435bd79906dee8b01ec069a6d5ecbc7030fb19be5fb01593e4589c1315d44d',54),
('continuation_013_second_order','c92505f07aa62b4cfdb89919dfce6f6aab6a234077890f7641e1417e590634e6',106),
('continuation_013_central_range','72f796abc2d3616c4a610c453fd0936521e95f0a704fdd869162a1f21aeafadb',123)]
HELPER_SHA='f761de4571ff5f1c0a1fade110960936a33f36ce111ac676ae7e1cf38121d21b'
def inside(p):
    p=p.resolve()
    if not p.is_relative_to(W):raise ValueError('Outside workspace')
    return p
def digest(p):return sha256(inside(p).read_bytes()).hexdigest()
def rel(p):return inside(p).relative_to(W).as_posix()
def entries(p):
    for line in inside(p).read_text(encoding='utf-8-sig').splitlines():
        if not line.strip():continue
        match=re.fullmatch(r'([a-fA-F0-9]{64})  (.+)',line)
        if not match:raise ValueError('Malformed manifest entry')
        yield match[1].lower(),match[2]
def audit_manifest(p,base,expected_hash=None,expected_count=None,allow_missing=False):
    found=[];missing=[];mismatches=[]
    actual_hash=digest(p)
    if expected_hash and actual_hash!=expected_hash:
        mismatches.append({'path':rel(p),'expected':expected_hash,'actual':actual_hash})
    count=0
    for expected,name in entries(p):
        count+=1
        q=inside(base/name)
        if not q.is_file():
            missing.append(name);continue
        actual=digest(q)
        found.append({'path':rel(q),'sha256':actual})
        if actual!=expected:mismatches.append({'path':rel(q),'expected':expected,'actual':actual})
    result={'manifest':rel(p),'manifest_sha256':actual_hash,'listed_count':count,
            'checked_count':len(found),'missing':missing,'mismatches':mismatches,
            'passed':not mismatches and (allow_missing or not missing)
                     and (expected_count is None or expected_count==count)}
    return result
def preservation():
    old=[audit_manifest(W/'results/relay001'/n/'CHECKSUMS.sha256',W,h,c) for n,h,c in OLD]
    helper=audit_manifest(OUT/'graph_helper/CHECKSUMS.sha256',OUT/'graph_helper',HELPER_SHA,13)
    staged=audit_manifest(REF/'CHECKSUMS.sha256',REF,allow_missing=True)
    assert all(r['passed'] for r in old) and helper['passed'] and staged['passed']
    return {'scope':'Read-only byte preservation; no mathematical verdict or private source reads.',
            'old_manifests':old,'old_listed_total':sum(r['listed_count'] for r in old),
            'helper':helper,'staged_provenance':staged,
            'staging_note':'The original staged manifest describes a larger private packet. Missing entries are not read or supplied; present entries must hash correctly.',
            'passed':True}
def new_write(name,text):
    p=inside(OUT/name)
    if not p.is_relative_to(OUT):raise ValueError('New writes only current output root')
    if p.exists():raise FileExistsError(p)
    p.write_text(text,encoding='utf-8',newline='')
def new_json(name,data):new_write(name,json.dumps(data,indent=2,ensure_ascii=False)+'\n')
def metadata(p):return {'path':rel(p),'bytes':inside(p).stat().st_size,'sha256':digest(p)}
def main():
    assert OUT==W/'results'/PID
    assert not (OUT/'CHECKSUMS.sha256').exists(),'Already frozen'
    report=preservation()
    src=(W/'data'/Path(PID+'.md')).read_bytes().decode('utf-8-sig')
    target=src.split('# A fixed-incidence inverse obstacle problem\n',1)[1].split('\n## Independent research protocol',1)[0]
    target='# A fixed-incidence inverse obstacle problem\n'+target
    sections=[
        '# Complete fifth-pass graph-trace research packet\n\n'
        'Terminal original verdict: CHECKPOINT.\n'
        'RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; effective backend UNVERIFIED.\n'
        'Complete author arguments for controller-owned fresh verification. No native verifier was called.\n'
        'All supporting definitions and scoped results precede the unchanged original target at the end.\n\n',
        (OUT/'STATEMENT.md').read_text(encoding='utf-8'),
        '\n\n---\n\n# Complete core derivation\n\n',
        (OUT/'CORE_PROOF.md').read_text(encoding='utf-8'),
        '\n\n---\n\n# Complete additional derivations and opposing tests\n\n',
        (OUT/'OTHER_PROOFS.md').read_text(encoding='utf-8'),
        '\n\n---\n\n# Complete bounded-helper supporting proof (unchanged contents)\n\n',
        (OUT/'graph_helper/STATEMENT.md').read_text(encoding='utf-8'),
        '\n\n',
        (OUT/'graph_helper/PROOF.md').read_text(encoding='utf-8'),
        '\n\n---\n\n# Source assumptions and applicability\n\n',
        (OUT/'SOURCES.md').read_text(encoding='utf-8'),
        '\n\n---\n\n# theorem-target original_fixed_plane_problem\n\n## statement\n\n',
        target,
        '\n\n## proof status\n\n'
        'CHECKPOINT. The original alternatives above remain unresolved. The complete earlier sections '
        'prove scoped graph and physical-bridge candidates and give exact opposing constructions. '
        'They provide neither a general strict-cap bounded-wall theorem nor two physical admissible '
        'obstacles with equal full complex far fields for the coefficient-one incident plane.\n\n'
        'The one first open implication of the selected route is general LG outside the proved classes: '
        'arbitrary finite-order positive-branch spectrum with an exact real analytic critical zero trace '
        'implies zero spectrum, or an explicit counterexample satisfying all those hypotheses. '
        'Even that auxiliary implication would require a separate indirect physical argument. '
        'The direct entire identification is impossible by PB. No accepted original proof or '
        'blueprint_verified.md is claimed.\n'
    ]
    proof=''.join(sections)
    new_write('PROOF.md',proof)
    new_write('blueprint.md',proof)
    assert target in (OUT/'PROOF.md').read_bytes().decode('utf-8')
    staged_names=['STATEMENT.md','PROOF.md','NEXT_NATIVE_INPUT.md','SOURCES_AND_PROVENANCE.md',
                  'check_exact_algebra.py','EXACT_ALGEBRA.json','CHECKSUMS.sha256',
                  'SOURCE_MANIFEST.json','READ_MANIFEST.json']
    public=[]
    for arxiv in ['2304.02318','1507.02624']:
        public.append({'arxiv_id':arxiv,'url':'https://arxiv.org/pdf/'+arxiv,
                       'retrieval':'Fresh public download in this pass; existing pdftotext extraction',
                       'pdf':metadata(REF/'public'/Path(arxiv+'.pdf')),
                       'text':metadata(REF/'public'/Path(arxiv+'.txt'))})
    new_json('SOURCE_MANIFEST.json',{'problem_id':PID,'public_sources':public,
              'imported_paper_result':'2304.02318v1 Theorem2.1 Paley-Wiener converse only; full statement and sign convention in CORE_PROOF.md',
              'applicability_record':metadata(OUT/'SOURCES.md'),
              'larger_staged_provenance':metadata(REF/'CHECKSUMS.sha256')})
    new_json('READ_MANIFEST.json',{'problem_id':PID,'current_input':metadata(W/'data'/Path(PID+'.md')),
              'native_contract':metadata(W/'AGENTS.md'),'preliminary_memory_utc':'2026-09-09T10:19:17Z',
              'preliminary_before_staged_candidate':True,
              'complete_staged_files':[metadata(REF/n) for n in staged_names],
              'complete_fresh_helper_proofs':[metadata(OUT/'graph_helper'/n) for n in ['STATEMENT.md','PROOF.md']],
              'primary_read_scopes':'Exact limited read scopes in SOURCES.md; no claim to read whole PDFs',
              'old_history_visibility':'Four frozen manifests and their byte hashes only; no old mathematical import',
              'private_paths_followed':False})
    new_json('INTEGRITY_REPORT.json',report)
    checks=json.loads((OUT/'GRAPH_CHECKS.json').read_text())
    integrals=json.loads((OUT/'PARABOLOID_INTEGRALS.json').read_text())
    assert checks['passed'] and checks['exact_check_count']==155 and integrals['passed']
    assert len(integrals['records'])==5
    new_json('STATE_DELTA.json',{
      'problem_id':PID,'terminal_verdict':'CHECKPOINT','RH_MODE':'RETHLAS_ONLY','device':'A',
      'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','effective_backend':'UNVERIFIED',
      'history_visibility':'Current full input; complete staged candidate; public primary sources; fresh bounded support',
      'original_endpoint_solved':False,'general_LG_solved':False,'general_strict_cap_bounded_wall_solved':False,
      'native_verifier_invoked':False,'verification_owner':'External controller/root',
      'new_claims':[
        {'id':'QG','status':'complete_scoped_author_candidate','all_distribution_orders':True,'graph':'definite real quadratic'},
        {'id':'PC','status':'complete_scoped_author_construction','surface':'whole unbounded paraboloid','angular_support':'entire sphere; fails strict cap'},
        {'id':'VF','status':'complete_scoped_author_candidate','scope':'two-root vertical annihilator; full bounded-wall exclusion in that class'},
        {'id':'SJ','status':'exact_failed_sphere_realization','first_failed_term':'degree four trace'},
        {'id':'SW','status':'complete_scoped_author_candidate','scope':'all spherical radii, arbitrary proper distributional support'},
        {'id':'PB','status':'complete_scoped_author_candidate','scope':'nonempty original admissible obstacles; direct entire equality impossible'},
        {'id':'SA','status':'complete_scoped_author_support','scope':'helper polynomial classes and separately bounded exact ranks'}],
      'first_open_arrow':'General exact real analytic critical graph outside proved classes with arbitrary finite-order positive-branch spectrum -> injectivity or an LG counterexample',
      'proof_dependencies':'DEPENDENCY_GRAPH.mmd',
      'root_exact_interval_assertions':155,'helper_exact_identities':200,'helper_finite_rank_tests':4,
      'full_measure_interval_integrals':5,'infinite_eigenfunction_tail_certified':True,
      'prior_manifest_entries_checked':report['old_listed_total'],
      'prior_bytes_preserved':True,'helper_bytes_preserved':True,
      'staged_missing_entry_count':len(report['staged_provenance']['missing']),
      'writes_only':[str(Path('results')/PID),str(Path('memory')/PID),str(Path('logs')/PID),str(Path('data')/Path(PID+'.refs'))],
      'failed_source_retained':'check_graph_mechanisms_v1.py','proof_verified_file_created':False})
    print(json.dumps({'prepared':True,'proof_utf8_bytes':len(proof.encode('utf-8')),
      'identical_blueprint':digest(OUT/'PROOF.md')==digest(OUT/'blueprint.md'),
      'old_total_checked':report['old_listed_total'],'old_hashes_match':True,
      'helper_checked':report['helper']['checked_count'],
      'staged_present_checked':report['staged_provenance']['checked_count'],
      'staged_missing':len(report['staged_provenance']['missing']),
      'original_target_copied_exactly':True},indent=2))
if __name__=='__main__':main()
