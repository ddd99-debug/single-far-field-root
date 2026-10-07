"""M81 complete author preparation and root-owned one-shot export.
Default mode writes only HERE after explicit root terminal notification.
--check is read-only; --execute-export is for root after full review/freeze.
Never submits a request, replays arithmetic, uses Git or edits frozen sources.
"""
from pathlib import Path
import argparse, ast, difflib, importlib.util, json, sys
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
GEN = RELAY/'.runtime/generation'
PID = 'relay001/continuation_013_graph_trace'
SRC = GEN/'results'/PID
REFS = GEN/'data'/(PID+'.refs')
LOGS = GEN/'logs'/PID
MEM = GEN/'memory'/PID
DEST = RELAY/'continuation_013/graph_trace'
CANDIDATE = 'M81_quadratic_graph_distributions_and_physical_bridge'
CORE_PATH = RELAY/'.runtime/c013_m79_verifier_export_prepare/lossless_export_core.py'
CORE_SHA = 'c31159b9dbb319d10f6acf20f8d48d75f869fb6b81e91bc9056c498a9f6b8377'
import hashlib
assert hashlib.sha256(CORE_PATH.read_bytes()).hexdigest() == CORE_SHA
sp = importlib.util.spec_from_file_location('m81_lossless_core', CORE_PATH)
lc = importlib.util.module_from_spec(sp); sp.loader.exec_module(lc)

def sha(path): return lc.digest(path.read_bytes())
def rel(path): return lc.relative(RELAY, path)
def read(path): return path.read_text(encoding='utf-8-sig')
def jread(path): return lc.strict_json(path.read_bytes())
def record(path):
    raw=path.read_bytes()
    return {'source_relative':rel(path),'sha256':lc.digest(raw),'bytes':len(raw)}
def put(name, value):
    with lc.safe(HERE,name).open('xb') as f:f.write(lc.encoded(value))

def classify():
    files=[];excerpts=[];private=[];jsonl=[]
    def omit(path, reason):
        private.append({**record(path),'reason':reason})
    def add(path, desired, category):
        if path.name=='native.log':
            omit(path,'Complete native conversation stays private, including an empty live log.');return
        if path.is_relative_to(REFS/'public') or path.suffix.lower() in ('.pdf','.html','.htm','.png','.jpg','.jpeg'):
            omit(path,'Complete third-party primary source, extracted full text or render stays private.');return
        if path.name.endswith('_SEARCH_RAW.json'):
            omit(path,'Verbatim raw theorem-search response stays private; separate author applicability records selected.');return
        assert path.suffix!='.pyc' and '__pycache__' not in path.parts
        if path.suffix=='.jsonl':
            selection=lc.select_jsonl(RELAY,path,DEST,desired)
            for key in ['files','excerpts']:
                for row in selection[key]:row['category']=category
            files.extend(selection['files']);excerpts.extend(selection['excerpts'])
            jsonl.append({k:v for k,v in selection.items() if k not in ('files','excerpts','payload')} | {'source_relative':rel(path)})
            if selection['source_whole_private']:omit(path,'Mixed JSONL: only full safe original lines selected as exact byte excerpts.')
            return
        if path.suffix=='.json' and lc.has_raw_payload(jread(path)):
            omit(path,'Complete JSON contains raw result/tool payload. No field redaction is presented as an original copy.');return
        row,_=lc.whole_record(RELAY,path,DEST,desired,allow_cp936_derivative=True)
        row['category']=category;files.append(row)
    for base,prefix,category in [(SRC,'','complete author proof/code/certificate/history'),
        (REFS,'support/','actual staged original graph support'),
        (MEM,'native_records/memory/','complete structured author memory'),
        (LOGS,'native_records/logs/','actual execution logs and live status snapshot')]:
        for path in sorted(base.rglob('*')):
            if path.is_file():add(path,prefix+path.relative_to(base).as_posix(),category)
    add(GEN/'data'/(PID+'.md'),'native_records/author_input.md','exact governing native author input')
    add(RELAY/'continuation_013/inputs/GRAPH_TRACE_BINDING.json','native_records/GRAPH_TRACE_BINDING.json','actual staged input/source binding')
    payload=lc.materialize(RELAY,files,excerpts)
    return {'files':files,'excerpts':excerpts,'excluded_private_files':private,
        'jsonl_complete_line_selection':jsonl,'all_selected_sources_materialized_read_only':True,
        'maximum_current_public_path':max(len(str(DEST/n)) for n in payload)}

def staged_binding():
    binding=jread(RELAY/'continuation_013/inputs/GRAPH_TRACE_BINDING.json')
    assert binding['input_sha256']==sha(GEN/'data'/(PID+'.md'))=='889aafa726d230502e65cb901976114ac2971459962b4814e3a6e70134a81bcd'
    rows=[]
    for r in binding['references']:
        staged=lc.safe(GEN,r['staged_relative']);source=lc.safe(RELAY,r['source_relative'])
        assert staged.read_bytes()==source.read_bytes()
        assert sha(staged)==r['sha256'] and staged.stat().st_size==r['bytes']
        rows.append({'staged':record(staged),'actual_original':record(source),'byte_exact':True})
    return {'input':record(GEN/'data'/(PID+'.md')),'binding':record(RELAY/'continuation_013/inputs/GRAPH_TRACE_BINDING.json'),
        'all_nine_staged_source_copies_match':len(rows)==9,'rows':rows,
        'staged_manifest_scope':'A byte-exact preserved provenance copy, not a manifest rooted at REFS: several original private entries were deliberately not staged. Final checks must retain this distinction.'}

def preterminal_comparison():
    old=RELAY/'.runtime/c013_graph_root_read_preterminal';rows=[]
    for name in ['CORE_PROOF.md','OTHER_PROOFS.md']:
        source=old/name;current=SRC/name
        before=source.read_bytes();after=current.read_bytes()
        bound=jread(old/('READ_SNAPSHOT_BINDING.json' if name=='CORE_PROOF.md' else 'OTHER_READ_SNAPSHOT_BINDING.json'))
        assert bound['snapshot']==name and bound['sha256']==lc.digest(before) and bound['bytes']==len(before)
        diff=''.join(difflib.unified_diff(before.decode('utf-8-sig').splitlines(True),after.decode('utf-8-sig').splitlines(True),fromfile=rel(source),tofile=rel(current)))
        rows.append({'root_read_snapshot':record(source),'observed_author_file':record(current),
            'byte_identical':before==after,'complete_utf8_unified_diff':diff})
    return rows

def observe():
    # One substantive observation. It does not poll for assembly or terminal.
    value={'state':'PROVISIONAL_AUTHOR_LIVE_ROOT_TERMINAL_NOT_YET_REPORTED','candidate_provisional':CANDIDATE,
        'destination_provisional':rel(DEST),'root_terminal_notification_received':False,
        'terminal_freeze_claimed':False,'final_spec_generated':False,'public_writes':0,'native_requests':0,
        'scope':'Mechanical preparation only, not acceptance. Final source state may change.',
        'run_status_observed':jread(LOGS/'run_status.json'),'run_status_binding':record(LOGS/'run_status.json'),
        'reused_lossless_core':record(CORE_PATH),'staged_input_binding':staged_binding(),
        'preterminal_exact_snapshot_comparison':preterminal_comparison(),
        'source_selection':classify(),
        'helper_manifest':lc.verify_manifest(RELAY,SRC/'graph_helper/CHECKSUMS.sha256',SRC/'graph_helper'),
        'final_gate':'Only explicit root actual-terminal notification allows final assembly/seal/base audit and complete spec generation.'}
    put('PROVISIONAL_OBSERVATION.json',value)
    print(json.dumps({'state':value['state'],'wholefiles':len(value['source_selection']['files']),
        'excerpts':len(value['source_selection']['excerpts']),'private_exclusions':len(value['source_selection']['excluded_private_files']),
        'public_writes':0,'native_requests':0,'final_spec_generated':False}))

VALIDATOR=RELAY/'continuation_013/runtime/validate_continuation.py'
SUBMITTER=RELAY/'.runtime/submit_c013_complete.py'
CONTROLLER=['prepare_m81.py','prepare_m81_provisional.py','prepare_m81_manifest_discovery_v1.py','FRESH_SCOPE_DRAFT.txt','FRESH_SCOPE.txt',
    'PROVISIONAL_OBSERVATION.json','ROOT_TERMINAL_AUTHORIZATION.json','README.md','PREPARATION_LOG.txt',
    'EXPORT_PLAN.json','ASSEMBLY_AUDIT.json','MANIFEST_AUDIT.json','CERTIFICATE_RECORD_AUDIT.json',
    'ROOT_READ_COMPARISON.json','OTHER_FINAL_VS_ROOT_SNAPSHOT.diff','GRAPH_SOURCE_V1_TO_V2.diff',
    'm81_spec.json','REQUEST_PREVIEW_BINDING.json','DRY_RUN_CHECK.json','PREPARE_REPORT.md',
    'PREPARATION_CHECKSUMS.sha256']

def module(name,path):
    sp=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(sp)
    sys.modules[name]=m;sp.loader.exec_module(m);return m

def assignment(tree,name):
    return next(n.value for n in ast.walk(tree) if isinstance(n,ast.Assign)
        and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))

def assembly_check():
    builder=SRC/'prepare_packet.py';tree=ast.parse(read(builder))
    original=read(GEN/'data'/(PID+'.md')).split('# A fixed-incidence inverse obstacle problem\n',1)[1].split('\n## Independent research protocol',1)[0]
    target='# A fixed-incidence inverse obstacle problem\n'+original
    sections=assignment(tree,'sections');assert isinstance(sections,ast.List)
    reads=[]
    def value(node):
        if isinstance(node,ast.Constant) and isinstance(node.value,str):return node.value
        if isinstance(node,ast.Name) and node.id=='target':return target
        assert isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=='read_text'
        assert not node.args and [(k.arg,ast.literal_eval(k.value)) for k in node.keywords]==[('encoding','utf-8')]
        path=node.func.value
        assert isinstance(path,ast.BinOp) and isinstance(path.op,ast.Div) and isinstance(path.left,ast.Name) and path.left.id=='OUT'
        p=lc.safe(SRC,ast.literal_eval(path.right));raw=p.read_bytes()
        reads.append({**record(p),'complete_source_included':True,
            'normalization':'Path.read_text UTF-8 universal newline translation, followed by exact literal separators; source export remains byte exact.'})
        return p.read_text(encoding='utf-8')
    assembled=''.join(value(n) for n in sections.elts).encode('utf-8')
    assert assembled==(SRC/'PROOF.md').read_bytes()==(SRC/'blueprint.md').read_bytes()
    assert len(assembled)==71950 and lc.digest(assembled)=='4b604b565ffbb58c068a37db9931d6b3300c890f8769a87f9971df16a329dffd'
    expected=['STATEMENT.md','CORE_PROOF.md','OTHER_PROOFS.md','graph_helper/STATEMENT.md','graph_helper/PROOF.md','SOURCES.md']
    assert [r['source_relative'] for r in reads]==[rel(SRC/n) for n in expected]
    assert assembled.count(target.encode())==1
    return {'builder':record(builder),'seal':record(SRC/'seal_packet.py'),'proof':record(SRC/'PROOF.md'),
        'blueprint':record(SRC/'blueprint.md'),'complete_sections':reads,'complete_section_count':6,
        'exact_assembly_reconstructed_without_executing_author_code':True,
        'exact_original_target_utf8_sha256':lc.digest(target.encode()),'exact_original_target_utf8_bytes':len(target.encode()),
        'original_target_copied_exactly_once':True,'author_did_not_issue_ASSEMBLY_json':True,
        'staged_complete_proof_is_not_embedded':'Its entire original bytes are exported and its complete text is explicitly appended to the fresh request.',
        'no_mathematical_acceptance_claimed':True}

def manifest_audit():
    # Bases come from the fully read actual prepare_packet/seal_packet writers.
    main=lc.verify_manifest(RELAY,SRC/'CHECKSUMS.sha256',GEN)
    helper=lc.verify_manifest(RELAY,SRC/'graph_helper/CHECKSUMS.sha256',SRC/'graph_helper')
    tree=ast.parse(read(SRC/'prepare_packet.py'));olddefs=ast.literal_eval(assignment(tree,'OLD'))
    old=[]
    for name,wanted,count in olddefs:
        m=lc.verify_manifest(RELAY,GEN/'results/relay001'/name/'CHECKSUMS.sha256',GEN)
        assert m['native_manifest_sha256']==wanted and m['count']==count;old.append(m)
    assert len(old)==4 and sum(m['count'] for m in old)==354
    assert helper['native_manifest_sha256']==ast.literal_eval(assignment(tree,'HELPER_SHA')) and helper['count']==13
    # Earlier nested bases were also explicitly read in the preserved M78/M79 preparers.
    nested=[]
    for p in [GEN/'results/relay001/continuation_013/phase_countertest',
              GEN/'results/relay001/continuation_013_postcomparison/shape_compatibility',
              GEN/'results/relay001/continuation_013_second_order/resonance',
              GEN/'results/relay001/continuation_013_central_range/kernel_helper',
              GEN/'data/relay001/continuation_013_central_range.refs/audit']:
        nested.append(lc.verify_manifest(RELAY,p/'CHECKSUMS.sha256',p))
    phase=GEN/'results/relay001/continuation_013/phase_countertest'
    nested.append(lc.verify_manifest(RELAY,phase/'CHECKSUMS_v2.sha256',phase))
    original=RELAY/'.runtime/c013_oneway_nodal_attack'
    full_staged_original=lc.verify_manifest(RELAY,original/'CHECKSUMS.sha256',original)
    assert (original/'CHECKSUMS.sha256').read_bytes()==(REFS/'CHECKSUMS.sha256').read_bytes()
    present=[];absent=[]
    for r in full_staged_original['rows']:
        p=lc.safe(REFS,r['path'])
        if p.is_file():
            assert sha(p)==r['actual'];present.append(record(p))
        else:absent.append(r['path'])
    integrity=jread(SRC/'INTEGRITY_REPORT.json')
    assert integrity['passed'] and integrity['old_listed_total']==354
    for m,r in zip(old,integrity['old_manifests']):
        assert m['native_manifest_sha256']==r['manifest_sha256'] and m['count']==r['listed_count']==r['checked_count']
        assert r['passed'] and not r['missing'] and not r['mismatches']
    assert integrity['helper']['manifest_sha256']==helper['native_manifest_sha256']
    staged=integrity['staged_provenance']
    assert staged['listed_count']==22 and staged['checked_count']==len(present)==8
    assert staged['missing']==absent and len(absent)==14 and not staged['mismatches']
    # Reconstruct the exact final seal inventory, excluding only main self and two live runtime records.
    live={LOGS/'native.log',LOGS/'run_status.json'}
    inventory={p.resolve() for base in [SRC,MEM,LOGS,REFS] for p in base.rglob('*') if p.is_file()
               and p not in live and p!=SRC/'CHECKSUMS.sha256'}
    extras=[GEN/'AGENTS.md',GEN/'data'/(PID+'.md')]
    extras += [GEN/'.agents/skills'/s/'SKILL.md' for s in ['construct-counterexamples','obtain-immediate-conclusions','search-math-results']]
    extras += [RELAY/m['manifest_relative'] for m in old]
    inventory.update(p.resolve() for p in extras)
    listed={(RELAY/r['source_relative']).resolve() for r in main['rows']}
    actual_extra=inventory-listed;actual_absent=listed-inventory
    assert actual_extra=={(LOGS/'final.md').resolve()} and not actual_absent
    assert sha(LOGS/'final.md')=='22b8db6592d816db50769b37db3c106f01d007493a04348dbb2f7d7aec2c7bbf' and (LOGS/'final.md').stat().st_size==981
    manifests=[main,helper]+old+nested+[full_staged_original]
    # The staged copy has an explicitly partial manifest base, represented separately.
    staged_graph={'manifest_relative':rel(REFS/'CHECKSUMS.sha256'),
        'rows':[{'source_relative':r['source_relative']} for r in present]}
    graph=lc.check_manifest_graph(manifests+[staged_graph])
    discovered={rel(p) for base in [SRC,REFS] for p in base.rglob('CHECKSUMS.sha256')}
    assert discovered=={rel(SRC/'CHECKSUMS.sha256'),rel(SRC/'graph_helper/CHECKSUMS.sha256'),rel(REFS/'CHECKSUMS.sha256')}
    all_named={m['manifest_relative'] for m in manifests}|{rel(REFS/'CHECKSUMS.sha256')}
    referenced={r['source_relative'] for m in manifests for r in m['rows'] if Path(r['source_relative']).name.startswith('CHECKSUMS') and r['source_relative'].endswith('.sha256')}
    assert referenced<=all_named,referenced-all_named
    return {'main':main,'helper':helper,'old_full_manifests':old,'earlier_nested_manifests':nested,
        'staged_original_full_manifest':full_staged_original,
        'staged_copy_partial':{'manifest':record(REFS/'CHECKSUMS.sha256'),'present':present,'missing_unstaged':absent,
            'original_manifest_base':rel(original),'staged_base':rel(REFS),'not_a_complete_staged_inventory':True},
        'actual_writer_bases':{'current_root':'generation cwd','helper':'graph_helper directory','old_four':'generation cwd',
            'staged_original':'original private packet root, confirmed from its freeze_packet.py',
            'earlier_nested':'each helper/audit/resonance directory, from retained fully read M78/M79 preparers'},
        'all_listed_hashes_match':True,'inventory_exact':False,'all_referenced_manifests_accounted_for':True,'graph':graph,
        'postseal_extra_files':[record(p) for p in sorted(actual_extra)],'listed_but_absent_files':[],
        'actual_native_seal_check':'FAILED with inner exit 1: runner added final.md after author seal; no source manifest was repaired or exempted.',
        'additional_full_original_staged_check_scope':'Controller mechanical preservation only; does not claim the native author read missing private files.'}

def certificate_check():
    graph=jread(SRC/'GRAPH_CHECKS.json');integrals=jread(SRC/'PARABOLOID_INTEGRALS.json')
    helper=jread(SRC/'graph_helper/EXACT_POLYNOMIAL_CHECKS.json')
    assert graph==jread(LOGS/'graph_checks_v2.stdout.txt') and integrals==jread(LOGS/'paraboloid_integrals.stdout.txt')
    assert graph['passed'] and graph['exact_check_count']==len(graph['checks'])==155
    assert graph['eigenfunction']['N']==80 and graph['three_ring']['exact_trace_zero'] is False
    assert integrals['passed'] and len(integrals['records'])==5
    assert [r['contains_zero'] for r in integrals['records']]==[True,True,True,False,False]
    assert helper==jread(SRC/'graph_helper/EXACT_POLYNOMIAL_CHECKS.stdout.txt')
    assert helper['identity_assertions']==200 and len(helper['divisor_counterattacks'])==4
    assert [r['real_rows'] for r in helper['divisor_counterattacks']]==[232,210,236,310]
    assert all(r['quotient_total_degree_max']==6 and r['real_columns']==r['exact_rank']==168 and r['kernel_dimension']==0 for r in helper['divisor_counterattacks'])
    staged=jread(REFS/'EXACT_ALGEBRA.json')
    assert staged['all_equal'] and staged['check_count']==16 and staged['script_sha256']==sha(REFS/'check_exact_algebra.py')
    for name in ['graph_checks_v2.stderr.txt','paraboloid_integrals.stderr.txt','graph_checks.stdout.txt']:
        assert (LOGS/name).read_bytes()==b''
    assert b"AttributeError: 'float' object has no attribute 'numerator'" in (LOGS/'graph_checks.stderr.txt').read_bytes()
    before=read(SRC/'check_graph_mechanisms_v1.py');after=read(SRC/'check_graph_mechanisms.py')
    diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='check_graph_mechanisms_v1.py',tofile='check_graph_mechanisms.py'))
    return {'exact_source_and_certificate_bindings':[record(SRC/n) for n in ['check_graph_mechanisms_v1.py','check_graph_mechanisms.py',
            'GRAPH_CHECKS.json','check_paraboloid_integrals.py','PARABOLOID_INTEGRALS.json','graph_helper/check_polynomial.py','graph_helper/EXACT_POLYNOMIAL_CHECKS.json']],
        'graph_assertions':155,'helper_identities':200,'helper_complete_finite_rank_records':4,'whole_integral_records':5,
        'retained_staged_algebra_assertions':16,'full_JSON_stdout_equal':True,'actual_v1_failure_preserved':record(LOGS/'graph_checks.stderr.txt'),
        'complete_v1_to_v2_source_diff':diff,'mathematical_arithmetic_replayed_by_preparer':False,
        'scope':'Structural equality, full JSON parsing and byte binding only. Fresh verifier must reconstruct all exact/interval mathematics and tails.'}

def collect():
    ack=lc.require_terminal_authorization(HERE);status=jread(LOGS/'run_status.json')
    assert status['state']=='terminal' and status['exit_code']==0
    assert status['finished_at_utc']==ack['finished_at_utc']=='2026-09-09T11:08:30.5863551Z'
    assert status['started_at_utc']=='2026-09-09T10:18:47.2442800Z'
    assert status['resumed_session']=='01a084f9-9987-7f42-abac-23b8cddea596'
    assert status['model']=='gpt-6-astra' and status['effort']=='ultra'
    manifests=manifest_audit();selection=classify()
    seen={r['source_relative'] for r in selection['files']+selection['excerpts']+selection['excluded_private_files']}
    # Complete main-manifest extras and retained controller snapshots have real copy provenance.
    extras=[(GEN/'AGENTS.md','native_records/AGENTS.md'),(CORE_PATH,'controller_dependencies/lossless_export_core.py')]
    extras += [(GEN/'.agents/skills'/s/'SKILL.md','native_records/skills/'+s+'/SKILL.md')
        for s in ['construct-counterexamples','obtain-immediate-conclusions','search-math-results']]
    extras += [(RELAY/m['manifest_relative'],'native_records/earlier_manifests/'+Path(m['manifest_relative']).parent.name+'.sha256') for m in manifests['old_full_manifests']]
    snapshot=RELAY/'.runtime/c013_graph_root_read_preterminal'
    extras += [(p,'root_read_snapshots/'+p.name) for p in sorted(snapshot.iterdir()) if p.is_file()]
    seal_check=RELAY/'.runtime/c013_m81_root_seal_check'
    assert {p.name for p in seal_check.iterdir() if p.is_file()}=={'capture_check.py','stdout.txt','stderr.txt','runner_final.md','OBSERVATION.json'}
    observed=jread(seal_check/'OBSERVATION.json')
    assert observed['actual_subprocess_exit_code']==1 and observed['all_listed_source_hashes_matched']
    assert observed['extra_file_sha256']==sha(LOGS/'final.md') and observed['extra_file_bytes']==981
    assert b"AssertionError: ([], ['logs/relay001/continuation_013_graph_trace/final.md'], [])" in (seal_check/'stderr.txt').read_bytes()
    assert (seal_check/'stdout.txt').read_bytes()==b''
    extras += [(p,'root_seal_check/'+p.name) for p in sorted(seal_check.iterdir()) if p.is_file()]
    assert (seal_check/'runner_final.md').read_bytes()==(LOGS/'final.md').read_bytes()
    for p,desired in extras:
        if rel(p) in seen:continue
        row,_=lc.whole_record(RELAY,p,DEST,desired)
        row['category']='complete actual contract, retained freeze, snapshot or reusable export code';selection['files'].append(row);seen.add(rel(p))
    assert {r['source_relative'] for r in manifests['main']['rows']}<=seen
    payload=lc.materialize(RELAY,selection['files'],selection['excerpts'])
    selection['maximum_current_public_path']=max(len(str(DEST/n)) for n in payload)
    return {'candidate':CANDIDATE,'destination_relative_to_relay':rel(DEST),'native_terminal':status,
        'native_terminal_binding':record(LOGS/'run_status.json'),'root_authorization':record(HERE/'ROOT_TERMINAL_AUTHORIZATION.json'),
        'assembly':assembly_check(),'manifests':manifests,'certificate_record_audit':certificate_check(),
        'preterminal_exact_snapshot_comparison':preterminal_comparison(),'staged_input_binding':staged_binding(),**selection,
        'governing_tools':[record(p) for p in [VALIDATOR,SUBMITTER,CORE_PATH]],
        'all_final_frozen_entries_accounted_for':True,'public_export_executed':False,'native_verifier_submitted':False,
        'mathematical_acceptance_claimed':False,'original_goal_complete':False,
        'authorization':'Same-session user authorization already covers this continuation_013 directory. Root alone reviews and executes this prepared local export and later native request; no new permission is needed.',
        'noncyclic':'Source manifests preserved unchanged with explicit bases; preparation checksum excludes itself; public export checksum excludes itself and hashes preparation checksum, copies and binding. No binding self hash.'}

APPEND=['check_graph_mechanisms.py','GRAPH_CHECKS.json','check_paraboloid_integrals.py','PARABOLOID_INTEGRALS.json',
    'check_graph_mechanisms_v1.py','FAILURES.md','COMPARISON.md','REPRODUCE.md','RESULT.md','RESUME.md','STATE_DELTA.json',
    'DEPENDENCY_GRAPH.mmd','READ_MANIFEST.json','SOURCE_MANIFEST.json',
    'graph_helper/check_polynomial.py','graph_helper/EXACT_POLYNOMIAL_CHECKS.json','graph_helper/FAILURES.md',
    'graph_helper/REPRODUCE.md','graph_helper/SOURCE_APPLICABILITY.md','graph_helper/STATE_DELTA.json',
    'graph_helper/ENVIRONMENT_PROBE.stdout.txt','graph_helper/EXACT_POLYNOMIAL_CHECKS.stdout.txt',
    'support/STATEMENT.md','support/PROOF.md','support/NEXT_NATIVE_INPUT.md','support/SOURCES_AND_PROVENANCE.md',
    'support/check_exact_algebra.py','support/EXACT_ALGEBRA.json','support/READ_MANIFEST.json','support/SOURCE_MANIFEST.json',
    'native_records/logs/graph_checks.stdout.txt','native_records/logs/graph_checks.stderr.txt',
    'native_records/logs/graph_checks_v2.stdout.txt','native_records/logs/graph_checks_v2.stderr.txt',
    'native_records/logs/paraboloid_integrals.stdout.txt','native_records/logs/paraboloid_integrals.stderr.txt',
    'native_records/memory/proof_steps.jsonl','native_records/memory/failed_paths.jsonl',
    'native_records/memory/big_decisions.jsonl','native_records/memory/branch_states.jsonl',
    'native_records/logs/final.md','root_seal_check/capture_check.py','root_seal_check/OBSERVATION.json',
    'root_seal_check/stdout.txt','root_seal_check/stderr.txt']

def make_spec(plan):
    lookup={r['original_relative_path']:r for r in plan['files']}
    assert all(n in lookup and lookup[n]['byte_exact'] for n in APPEND)
    return {'candidate':CANDIDATE,'author_source':rel(DEST/'PROOF.md'),'author_source_sha256':sha(SRC/'PROOF.md'),
        'statement_source':rel(DEST/'STATEMENT.md'),'statement_source_sha256':sha(SRC/'STATEMENT.md'),
        'append_complete_files':[{'path':rel(DEST/lookup[n]['export_relative']),'sha256':lookup[n]['export_sha256']} for n in APPEND],
        'fresh_scope':read(HERE/'FRESH_SCOPE.txt')}

def request_preview(plan,spec):
    lookup={rel(DEST/r['export_relative']):RELAY/r['source_relative'] for r in plan['files']}
    statement=read(SRC/'STATEMENT.md');proof=read(SRC/'PROOF.md')
    for r in spec['append_complete_files']:
        p=lookup[r['path']];assert sha(p)==r['sha256'];target=Path(r['path'])
        proof+='\n\n# Complete accompanying file: '+target.name+'\n\n```'+('python' if target.suffix=='.py' else 'text')+'\n'+read(p)+'\n```\n'
    proof+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
    req={'statement':statement,'proof':proof}
    disk=(json.dumps(req,ensure_ascii=False,indent=2)+'\n').replace('\n','\r\n').encode()
    http=json.dumps(req,ensure_ascii=False).encode()
    return {'statement_text_sha256':lc.digest(statement.encode()),'statement_text_bytes':len(statement.encode()),
        'proof_text_sha256':lc.digest(proof.encode()),'proof_text_bytes':len(proof.encode()),
        'expected_windows_request_file_sha256':lc.digest(disk),'expected_windows_request_file_bytes':len(disk),
        'expected_http_json_sha256':lc.digest(http),'expected_http_json_bytes':len(http),
        'actual_complete_append_file_count':len(APPEND),'actual_complete_files':spec['append_complete_files'],
        'submitter':record(SUBMITTER),'native_request_created_or_sent':False,
        'full_primary_source_files_directly_appended':False,'complete_staged_statement_and_proof_directly_appended':True,
        'main_core_other_helper_statement_proof_sources_and_exact_original_embedded_complete':True,
        'arithmetic_replay_required':'All 155 root assertions, complete rational tails and root bracket, five complex integrals, 200 helper identities, four entire rank matrices and 16 staged exact checks.',
        'scope':'Matches the existing submitter text reads, appendix formatting and Windows write_text newline translation exactly; no public request path written.'}

def final_payload(plan,with_controller):
    rows=list(plan['files']);payload=lc.materialize(RELAY,rows,plan['excerpts'])
    if with_controller:
        for name in CONTROLLER:
            p=HERE/name;row,raw=lc.whole_record(RELAY,p,DEST,'controller_records/'+name)
            assert row['export_relative'] not in payload;payload[row['export_relative']]=raw;rows.append(row)
    binding={'destination_relative_to_relay':rel(DEST),'candidate':CANDIDATE,'files':rows,'excerpts':plan['excerpts'],
        'excluded_private_files':plan['excluded_private_files'],'native_terminal':plan['native_terminal_binding'],
        'source_manifest_sha256':plan['manifests']['main']['native_manifest_sha256'],'noncyclic':plan['noncyclic'],
        'mathematical_acceptance_claimed':False,'native_verifier_submitted':False}
    payload['EXPORT_BINDING.json']=lc.encoded(binding)
    validator=module('m81_validator',VALIDATOR)
    result=validator.check_exports({rel(DEST)+'/'+n:b for n,b in payload.items()},require_current=False)
    assert result['complete_selected_binding_rows_checked']==len(rows) and result['selected_excerpt_rows_checked']==len(plan['excerpts'])
    payload['EXPORT_CHECKSUMS.sha256']=lc.checksum_bytes(payload)
    for n,b in payload.items():b.decode('utf-8-sig');assert len(str(lc.safe(DEST,n)))<260
    return payload,result

def audit(plan):
    assert not DEST.exists(),'Preserve any existing public destination.'
    put('EXPORT_PLAN.json',plan);put('ASSEMBLY_AUDIT.json',plan['assembly']);put('MANIFEST_AUDIT.json',plan['manifests'])
    put('CERTIFICATE_RECORD_AUDIT.json',plan['certificate_record_audit']);put('ROOT_READ_COMPARISON.json',plan['preterminal_exact_snapshot_comparison'])
    for name,data in [('OTHER_FINAL_VS_ROOT_SNAPSHOT.diff',plan['preterminal_exact_snapshot_comparison'][1]['complete_utf8_unified_diff']),
                      ('GRAPH_SOURCE_V1_TO_V2.diff',plan['certificate_record_audit']['complete_v1_to_v2_source_diff'])]:
        with (HERE/name).open('xb') as f:f.write(data.encode())
    spec=make_spec(plan);put('m81_spec.json',spec);put('REQUEST_PREVIEW_BINDING.json',request_preview(plan,spec))
    payload,check=final_payload(plan,False)
    put('DRY_RUN_CHECK.json',{'source_hashes_verified':True,'complete_assembly_rebuilt':True,
        'native_wholefiles':len(plan['files']),'native_excerpts':len(plan['excerpts']),
        'private_exclusions':len(plan['excluded_private_files']),'main_manifest_count':plan['manifests']['main']['count'],
        'whole_source_payload_plus_binding_checksum':len(payload),'later_preparation_files':len(CONTROLLER),
        'maximum_source_path':plan['maximum_current_public_path'],'unmodified_pure_validator_result':check,
        'public_writes':0,'native_requests':0,'arithmetic_replays':0})
    print(json.dumps({'prepared':True,'native_wholefiles':len(plan['files']),'excerpts':len(plan['excerpts']),
        'private_exclusions':len(plan['excluded_private_files']),'assembly_bytes':71950,'append_files':len(APPEND),
        'public_writes':0,'native_requests':0,'arithmetic_replays':0}))

def assert_prepared(plan):
    assert plan==jread(HERE/'EXPORT_PLAN.json'),'Frozen final source or intent changed'
    assert make_spec(plan)==jread(HERE/'m81_spec.json')
    assert request_preview(plan,make_spec(plan))==jread(HERE/'REQUEST_PREVIEW_BINDING.json')
    frozen=lc.verify_manifest(RELAY,HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
    assert {r['path'] for r in frozen['rows']}==set(CONTROLLER)-{'PREPARATION_CHECKSUMS.sha256'}
    return final_payload(plan,True)

def main():
    parser=argparse.ArgumentParser();m=parser.add_mutually_exclusive_group()
    m.add_argument('--observe',action='store_true');m.add_argument('--check',action='store_true');m.add_argument('--execute-export',action='store_true')
    args=parser.parse_args()
    if args.observe:observe();return
    plan=collect()
    if not args.check and not args.execute_export:audit(plan);return
    payload,check=assert_prepared(plan)
    if args.check:
        print(json.dumps({'all_sources_and_preparation_match':True,'planned_export_files':len(payload),
            'maximum_public_path':max(len(str(DEST/n)) for n in payload),'validator':check,'public_writes':0,'native_requests':0}));return
    assert not DEST.exists(),'One-shot export refuses existing or partial destination'
    assert DEST.parent.resolve()==(RELAY/'continuation_013').resolve()
    DEST.mkdir()
    for name,raw in payload.items():
        p=lc.safe(DEST,name);p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(raw)
        assert sha(p)==lc.digest(raw)
    assert collect()==plan,'Source drift during export; preserve partial result for review'
    lc.verify_manifest(RELAY,DEST/'EXPORT_CHECKSUMS.sha256',DEST)
    print(json.dumps({'exported':True,'destination':str(DEST),'files':len(payload),
        'export_checksum_sha256':lc.digest(payload['EXPORT_CHECKSUMS.sha256']),'native_requests':0,'spec':str(HERE/'m81_spec.json')}))

if __name__=='__main__':main()
