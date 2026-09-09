"""Final M79 mechanical preparation and root-owned one-shot local export.
Default audit writes only HERE. --check is read-only. --execute-export is
reserved to root after review and freeze. Never submits, replays, or calls Git.
"""
from pathlib import Path
from fractions import Fraction
import argparse, ast, difflib, hashlib, importlib.util, json, re, sys
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
GEN = RELAY/'.runtime/generation'
PID = 'relay001/continuation_013_central_range'
SRC = GEN/'results'/PID
REFS = GEN/'data'/(PID+'.refs')
LOGS = GEN/'logs'/PID
MEM = GEN/'memory'/PID
NORMALIZATION = RELAY/'.runtime/c013_m79_normalization'
DEST = RELAY/'continuation_013/central_range'
CANDIDATE = 'M79_all_tangent_classification_and_invariant_second_order_range'
VALIDATOR = RELAY/'continuation_013/runtime/validate_continuation.py'
SUBMITTER = RELAY/'.runtime/submit_c013_complete.py'
M78_PREPARER = RELAY/'.runtime/c013_m78_prepare/prepare_m78.py'
EXPECTED = {
    'STATEMENT.md':'d9c9c77fd751681b104efd222153c696dbc3db00757e20b4a697d5f275df9a95',
    'PROOF.md':'0b8d9ab0d12713a46851c03c15f761c480cc333b82074449e88a69ac403b274d',
    'CORE_PROOF.md':'e349f884b292384cfaec6e2ec65a7eafe6d576fefc9d69e896a27ff0fa3b464e',
    'ASSEMBLY.json':'c05bc1853813354b29591133d54aaceb30cc7cd3c87d0de953b2238a64ea0afe',
    'CHECKSUMS.sha256':'72f796abc2d3616c4a610c453fd0936521e95f0a704fdd869162a1f21aeafadb',
    'PRESERVATION.json':'e13911434f94e5fa56612adb4faa075b75b48b643564187ebdf05841e94c6428',
    'build_packet.py':'e269ed235ed86a37ae280b98dffd92ef8a1fc01eb35efa743cc30f58d3e94922',
    'preserve_and_freeze.py':'d2626bb83d9b427cefb233eb71f75d77a80b85f32f3286a63e8cc07491a0da68',
}
EXPECTED_STATUS = 'b3600d765dd96d05c3c1567e5da59ce0afd2f26ae5735112a7bfb00f7faf476a'
NORMALIZED_EXPECTED = {
    'build_normalized.py':'abe67e6fab4168fc9286e1a0398d24490d8a2ee90f43c411bca979b598157be6',
    'DERIVATIVE_NOTATION_CLARIFICATION.md':'333042c325522376df8a5823eebe0be857cc5729501b3eaa32415403a6ee28fc',
    'NORMALIZATION_BINDING.json':'0322a8b603595ae2fb78c6a9b8557284a28e10b71409273cce9573e715475271',
    'NORMALIZED_STATEMENT.md':'580127d1fc574e755092f03f07b98b80b7defe86fa3d8ff822f9bbd7b42d1093',
    'STATEMENT_NORMALIZATION.diff':'c01284fc1803e8d60c04a8e7cb101a53e991709537a201e2e70d5f1936ee470b',
}
CONTROLLER_FILES = ['prepare_m79.py','FRESH_SCOPE.txt','README.md',
    'ROOT_FINAL_SOURCE_AUTHORIZATION.md','EXPORT_PLAN.json','ASSEMBLY_AUDIT.json',
    'NATIVE_MANIFEST_AUDIT.json','REPLAY_RECORD_AUDIT.json','m79_spec.json',
    'REQUEST_PREVIEW_BINDING.json','HELPER_V1_TO_V2.diff','HELPER_REPORT_V1_TO_V2.diff',
    'PREPARE_REPORT.md','DRY_RUN_CHECK.json','prepare_m79_before_normalization.py',
    'PREPARER_NORMALIZATION_UPDATE.diff','FINAL_NORMALIZATION_AUDIT.json',
    'AUDIT.log.txt','PREPARATION_CHECKSUMS.sha256']

def digest(raw): return hashlib.sha256(raw).hexdigest()
def sha(p): return digest(p.read_bytes())
def text(p): return p.read_text(encoding='utf-8-sig')
def jread(p): return json.loads(text(p))
def encode(value): return (json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def rel(p): return p.resolve().relative_to(RELAY.resolve()).as_posix()
def safe(base,name):
    assert isinstance(name,str) and name and '\\' not in name
    assert not Path(name).is_absolute() and all(x not in ('','.','..') for x in name.split('/'))
    p=(base/name).resolve(); assert p.is_relative_to(base.resolve()), name
    return p
def put(name,value):
    p=safe(HERE,name)
    with p.open('xb') as f: f.write(encode(value))
def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);sys.modules[name]=module
    spec.loader.exec_module(module)
    return module

def check_manifest(manifest,base,expected=None):
    if expected: assert sha(manifest)==expected,rel(manifest)
    rows=[]
    for line in text(manifest).splitlines():
        if not line or line.startswith('#'): continue
        wanted,name=line.split(None,1);name=name.strip().lstrip('*')
        assert re.fullmatch('[0-9a-fA-F]{64}',wanted)
        p=safe(base,name);assert p!=manifest.resolve(),'Self-referential manifest'
        raw=p.read_bytes();assert digest(raw)==wanted.lower(),rel(p)
        rows.append({'source_relative':rel(p),'sha256':digest(raw),'bytes':len(raw)})
    assert rows and len({r['source_relative'] for r in rows})==len(rows)
    return {'manifest':rel(manifest),'base_relative_to_relay':rel(base),
            'manifest_sha256':sha(manifest),'entries':rows,'count':len(rows),'all_match':True}

def assembly_check():
    for name,wanted in EXPECTED.items(): assert sha(SRC/name)==wanted,name
    build_ast=ast.parse(text(SRC/'build_packet.py'))
    initial=next(ast.literal_eval(n.value) for n in build_ast.body
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='parts' for t in n.targets))
    artifacts=next(ast.literal_eval(n.value) for n in build_ast.body
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='artifacts' for t in n.targets))
    assert len(initial)==1 and len(artifacts)==11
    definitions=[
        ('Support A: complete retained normalized M78 statement',REFS/'m78/STATEMENT.md',None),
        ('Support B: complete retained M78 proof, source and computation',REFS/'m78/PROOF.md',None),
        ('Support C: complete bounded-helper smooth-kernel and quadratic proof',SRC/'kernel_helper/PROOF.md',None)]
    definitions += [('New computational support: '+n,SRC/n,lang) for n,lang in artifacts]
    definitions += [('New lead derivation and final combined scoped theorem',SRC/'CORE_PROOF.md',None)]
    parts=list(initial);records=[];sections=[]
    for title,p,fence in definitions:
        raw=p.read_bytes();s=raw.decode('utf-8-sig').replace('\r\n','\n')
        section='\n\n---\n\n# '+title+'\n\n'
        section+=('```'+fence+'\n'+s.rstrip()+'\n```\n') if fence else s
        parts.append(section)
        entry={'path':p.relative_to(GEN).as_posix(),'bytes':len(raw),'sha256':digest(raw)}
        records.append(entry)
        sections.append({**entry,'title':title,'fence':fence,
            'complete_source_included':True,'normalization':'UTF-8 BOM removed and CRLF to LF; computation text rstrip then LF; assembly joins sections by LF and final rstrip then LF. Not a whole-file byte-copy claim.'})
    assembled='\n'.join(parts).rstrip()+'\n'
    assert assembled.encode('utf-8')==(SRC/'PROOF.md').read_bytes()
    assert len(assembled.encode('utf-8'))==304744
    inp=GEN/'data'/(PID+'.md');records.append({'path':inp.relative_to(GEN).as_posix(),'bytes':inp.stat().st_size,'sha256':sha(inp)})
    meta=jread(SRC/'ASSEMBLY.json');assert meta['inputs']==records
    assert meta['all_selected_inputs_included_complete'] and meta['exact_original_statement_check']
    assert len(meta['outputs'])==2
    for row in meta['outputs']:
        p=safe(GEN,row['path']);assert sha(p)==row['sha256'] and p.stat().st_size==row['bytes']
    original='# A fixed-incidence inverse obstacle problem\n'+text(inp).split('# A fixed-incidence inverse obstacle problem\n',1)[1].split('\n## Independent research protocol',1)[0].rstrip()+'\n'
    bp=text(SRC/'blueprint.md');assert bp.startswith(assembled)
    assert bp.rsplit('## statement\n\n',1)[1].split('\n## proof\n',1)[0].rstrip()+'\n'==original
    assert re.findall(r'^## (\d+)\. ',text(SRC/'CORE_PROOF.md'),re.M)==[str(i) for i in range(1,11)]
    # Read-only reconstruction of the twelve complete earlier sources. No author code runs.
    prior=load_module('m79_prior_preparer',M78_PREPARER).assembly_check()
    assert prior['proof_sha256']==sha(REFS/'m78/PROOF.md')
    assert prior['statement_sha256']==sha(REFS/'m78/STATEMENT.md')
    return {'proof_sha256':EXPECTED['PROOF.md'],'proof_bytes':304744,
        'assembled_byte_match':True,'complete_source_sections':15,'sections':sections,
        'all_16_assembly_inputs_matched':True,'exact_original_statement_in_blueprint':True,
        'complete_ten_section_core':True,'nested_M78_assembly':prior,
        'source_exports_are_byte_exact':True,'assembled_sections_are_normalized_not_byte_copies':True,
        'original_CORE_byte_diff_unavailable':'Root confirms the earlier 28818B source bytes were not independently saved; no exact diff has been fabricated.',
        'scope':'Mechanical completeness and binding only; not mathematical acceptance.'}

def rational_ball_upper(s):
    m=re.fullmatch(r'\[([^\[\]]+?) \+/- ([^\[\]]+?)\]',s)
    if m:
        mid,rad=map(Fraction,m.groups());assert rad>=0
        return mid+rad
    return Fraction(s)

def replay_check():
    rr=jread(SRC/'REPLAY_REPORT.json');assert rr['passed'] and len(rr['runs'])==3
    assert all(r['exit_code']==0 for r in rr['runs'])
    assert rr['all_math_fields_equal'] and rr['first_order_replay_full_json_equal']
    aa=jread(SRC/'HOMOGENEOUS_FAMILY.json');bb=jread(SRC/'HOMOGENEOUS_FAMILY_REPLAY.json')
    aa.pop('elapsed_seconds');bb.pop('elapsed_seconds');assert aa==bb
    assert jread(SRC/'ALGEBRA_AND_AUDIT.json')==jread(SRC/'ALGEBRA_AND_AUDIT_REPLAY.json')
    assert jread(SRC/'FIRST_ORDER_REPLAY.json')==jread(REFS/'c006/complex_dipole_certificate.json')
    compact=jread(SRC/'COMPACT_INVERSE_CERTIFICATE.json')
    assert compact['full_certificate_sha256']==sha(SRC/'HOMOGENEOUS_FAMILY_REPLAY.json')
    assert compact['inverse_rows']==bb['finite_inverse_rows']==rr['all_inverse_rows_read_and_bounded']==8253
    assert compact['blocks']==bb['finite_blocks']==252
    assert len(bb['records'])==len(compact['records'])==126
    total=0;max_integer=0
    for p,(a,b) in enumerate(zip(bb['records'],compact['records'])):
        assert a['p']==b['p']==p and a['azimuth_pair']==[-p,p+2]
        assert len(a['blocks'])==len(b['blocks'])==2
        for offset,(af,bf) in enumerate(zip(a['blocks'],b['blocks'])):
            indices=list(range(p+2+offset,130,2))
            assert af['first']==bf['first']==indices[0] and af['last']==bf['last']==indices[-1]
            vals=af['all_inverse_row_sum_bounds'];ints=bf['strict_integer_upper_bounds']
            assert len(vals)==len(ints)==af['dimension']==len(indices)
            for ball,n in zip(vals,ints):
                assert type(n) is int and 1<=n<=1000
                assert rational_ball_upper(ball)<n,'Serialized full ball not below compact integer'
                total+=1;max_integer=max(max_integer,n)
    assert total==8253
    old=jread(SRC/'kernel_helper/EXACT_ALGEBRA.json');new=jread(SRC/'kernel_helper/EXACT_ALGEBRA_V2.json')
    assert old['passed'] and new['passed'] and old['total_assertions']==2044 and new['total_assertions']==2144
    assert sum(old['checks'].values())==2044 and sum(new['checks'].values())==2144
    before=text(SRC/'kernel_helper/check_algebra_v1.py');after=text(SRC/'kernel_helper/check_algebra.py')
    assert before.replace('        count += 4\n','        count += 5\n')==after
    assert jread(SRC/'GLOBAL_FAMILY.json')['passed']
    logs=[]
    for stem in ['family','algebra_audit','first_order_roots','global_family']:
        for stream in ['stdout','stderr']:
            p=LOGS/(stem+'.'+stream+'.txt');logs.append({'source_relative':rel(p),'sha256':sha(p),'bytes':p.stat().st_size})
    return {'all_three_author_replays_exit_zero':True,'all_family_math_fields_equal_except_elapsed_seconds':True,
        'first_order_complete_json_equal':True,'all_algebra_audit_json_equal':True,
        'every_serialized_full_ball_strictly_below_corresponding_compact_integer':True,
        'exact_rational_serialized_ball_checks':total,'maximum_compact_integer':max_integer,
        'helper_source_difference_exactly_count_increment_4_to_5':True,
        'helper_report_counts':[2044,2144],'raw_logs':logs,'certificate_programs_rerun_here':False,
        'fresh_verifier_requirement':'Recompute each actual inverse row from exact roots/source and compare all 8253 compact integer bounds. This serialized-ball comparison is not an independent matrix inversion.'}

def forbidden_record(value):
    if isinstance(value,dict):
        return any(k in ('raw_result','raw_response','tool_output') or forbidden_record(v) for k,v in value.items())
    if isinstance(value,list):return any(forbidden_record(x) for x in value)
    return False

def normalization_check():
    for name,wanted in NORMALIZED_EXPECTED.items():assert sha(NORMALIZATION/name)==wanted,name
    tree=ast.parse(text(NORMALIZATION/'build_normalized.py'))
    strings={t.id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
        for t in n.targets if isinstance(t,ast.Name) and t.id in ('old','new')}
    raw=(SRC/'STATEMENT.md').read_bytes();normalized=(NORMALIZATION/'NORMALIZED_STATEMENT.md').read_bytes()
    assert raw.count(strings['old'])==1
    assert raw.replace(strings['old'],strings['new'],1)==normalized
    diff=''.join(difflib.unified_diff(raw.decode('utf-8').splitlines(True),normalized.decode('utf-8').splitlines(True),
        fromfile='author/STATEMENT.md',tofile='controller/NORMALIZED_STATEMENT.md'))
    assert diff.encode('utf-8')==(NORMALIZATION/'STATEMENT_NORMALIZATION.diff').read_bytes()
    binding=jread(NORMALIZATION/'NORMALIZATION_BINDING.json')
    assert binding['source_relative']==rel(SRC/'STATEMENT.md') and binding['source_sha256']==digest(raw)
    assert binding['source_bytes']==len(raw)==6629
    assert binding['normalized_sha256']==digest(normalized) and binding['normalized_bytes']==len(normalized)==6797
    assert binding['replacement_count']==1 and binding['all_other_original_bytes_preserved']
    assert binding['original_statement_and_complete_proof_modified'] is False
    assert sha(SRC/'PROOF.md')==EXPECTED['PROOF.md']
    return {'source_statement_sha256':digest(raw),'normalized_statement_sha256':digest(normalized),
        'normalized_statement_bytes':len(normalized),'single_exact_byte_replacement_verified':True,
        'exact_diff_reconstructed':True,'unchanged_complete_proof_sha256':EXPECTED['PROOF.md'],
        'clarification_sha256':NORMALIZED_EXPECTED['DERIVATIVE_NOTATION_CLARIFICATION.md'],
        'all_five_controller_sources_hash_bound':True,
        'scope':'Explicit root preflight amendment of Conclusion 1; fresh acceptance target is the complete normalized statement plus unchanged full proof and complete clarification. Literal original statement retained as history, not submitted as an accepted assertion.'}

def collect():
    statusp=LOGS/'run_status.json';assert sha(statusp)==EXPECTED_STATUS
    status=jread(statusp);assert status['state']=='terminal' and status['exit_code']==0
    assert status['finished_at_utc']=='2026-09-09T10:00:05.3607415Z'
    assert status['model']=='gpt-6-astra' and status['effort']=='ultra'
    assert (HERE/'ROOT_FINAL_SOURCE_AUTHORIZATION.md').is_file()
    main=check_manifest(SRC/'CHECKSUMS.sha256',GEN,EXPECTED['CHECKSUMS.sha256'])
    nested=[check_manifest(SRC/'kernel_helper/CHECKSUMS.sha256',SRC/'kernel_helper'),
            check_manifest(REFS/'audit/CHECKSUMS.sha256',REFS/'audit')]
    old=[check_manifest(GEN/'results/relay001'/name/'CHECKSUMS.sha256',GEN,wanted)
        for name,wanted in [
        ('continuation_013','d5be55076364786b6822fbaf67c4a9eb5fc217669df2eb1d9ff9637b210cdd61'),
        ('continuation_013_postcomparison','ed435bd79906dee8b01ec069a6d5ecbc7030fb19be5fb01593e4589c1315d44d'),
        ('continuation_013_second_order','c92505f07aa62b4cfdb89919dfce6f6aab6a234077890f7641e1417e590634e6')]]
    preservation=jread(SRC/'PRESERVATION.json');assert preservation['all_passed'] and not preservation['old_files_written']
    for actual,record in zip(old+nested,preservation['reports']):
        assert record['manifest_sha256']==actual['manifest_sha256'] and record['entries']==actual['count']
        assert record['checked']==[{'path':(RELAY/r['source_relative']).relative_to(GEN).as_posix(),'sha256':r['sha256']} for r in actual['entries']]
    assert len(preservation['reports'])==5
    assembly=assembly_check();replay=replay_check();normalization=normalization_check()
    frozen={r['source_relative'] for r in main['entries']}
    files=[];excerpts=[];excluded=[];seen_sources=set()
    def target_name(desired):
        if len(str(DEST/desired))<250:return desired
        p=Path(desired)
        return 's/'+digest(desired.encode())[:16]+'_'+p.stem[:28]+p.suffix
    def omit(p,reason):
        excluded.append({'source_relative':rel(p),'source_file_sha256':sha(p),'source_file_bytes':p.stat().st_size,'reason':reason})
    def add(p,desired,category):
        if rel(p) in seen_sources:return
        seen_sources.add(rel(p));raw=p.read_bytes()
        if p.name=='native.log':omit(p,'Complete long native conversation stays private; no full raw log exported.');return
        assert '__pycache__' not in p.parts and p.suffix!='.pyc'
        assert p.suffix.lower() not in ('.pdf','.png','.jpg','.html'), 'Review new full source before selecting it: '+rel(p)
        raw.decode('utf-8-sig')
        if p.suffix=='.jsonl':
            lines=raw.splitlines(keepends=True)
            bad=[i for i,line in enumerate(lines) if line.strip() and forbidden_record(json.loads(line.decode('utf-8-sig')))]
            if bad:
                omit(p,'Mixed native JSONL contains raw_result/tool output. Safe full authored lines only are selected as exact byte excerpts; complete source is hash-bound privately.')
                start=0
                for i,line in enumerate(lines):
                    if i not in bad and line.strip():
                        target=target_name(desired+'.line_'+str(i+1)+'.jsonl')
                        excerpts.append({'source_relative':rel(p),'export_relative':target,'original_relative_path':desired,
                            'source_file_sha256':digest(raw),'source_file_bytes':len(raw),
                            'source_start_byte':start,'source_end_byte_exclusive':start+len(line),
                            'export_sha256':digest(line),'bytes':len(line),'byte_exact_contiguous_excerpt':True})
                    start+=len(line)
                return
        elif p.suffix=='.json':assert not forbidden_record(json.loads(raw.decode('utf-8-sig'))),'Review mixed search JSON: '+rel(p)
        if p.suffix=='.log':desired+='.txt'
        target=target_name(desired)
        files.append({'source_relative':rel(p),'export_relative':target,'original_relative_path':desired,
            'source_sha256':digest(raw),'export_sha256':digest(raw),'bytes':len(raw),'byte_exact':True,
            'category':category,'native_frozen_manifest_member':rel(p) in frozen,'path_shortened':target!=desired})
    for base,prefix,category in [(SRC,'','complete author mathematics/code/certificate/state/history'),
            (REFS,'support/','complete staged authored dependency or opposing evidence'),
            (LOGS,'native_records/logs/','actual author stdout/stderr and terminal snapshot'),
            (MEM,'native_records/memory/','structured original author decisions/failures/progress')]:
        for p in sorted(base.rglob('*')):
            if p.is_file():add(p,prefix+p.relative_to(base).as_posix(),category)
    add(GEN/'AGENTS.md','native_records/AGENTS.md','actual native contract')
    add(GEN/'data'/(PID+'.md'),'native_records/author_input.md','complete authoritative author input')
    for n in ['obtain-immediate-conclusions','direct-proving','construct-counterexamples','search-math-results']:
        add(GEN/'.agents/skills'/n/'SKILL.md','native_records/skills/'+n+'/SKILL.md','actual locally applied native workflow instruction')
    for m in old:add(RELAY/m['manifest'],'native_records/earlier_manifests/'+Path(m['manifest']).parent.name+'.sha256','complete retained original freeze')
    for name in sorted(NORMALIZED_EXPECTED):
        add(NORMALIZATION/name,'controller_normalization/'+name,'complete explicit root statement amendment, clarification and exact byte provenance')
    assert frozen<={r['source_relative'] for r in files}|{r['source_relative'] for r in excluded}
    assert len({r['export_relative'].casefold() for r in files+excerpts})==len(files)+len(excerpts)
    manifests_found={rel(p) for b in [SRC,REFS] for p in b.rglob('CHECKSUMS.sha256')}
    assert manifests_found=={m['manifest'] for m in [main]+nested},manifests_found
    return {'candidate':CANDIDATE,'destination_relative_to_relay':rel(DEST),'terminal_status':status,
        'terminal_status_sha256':EXPECTED_STATUS,'main_manifest':main,'nested_manifests':nested,
        'old_manifests':old,'all_discovered_current_manifests_checked':True,'all_frozen_entries_accounted_for':True,
        'assembly':assembly,'replay':replay,'normalization':normalization,
        'files':files,'excerpts':excerpts,'excluded_private_files':excluded,
        'governing_tools':[{'source_relative':rel(p),'sha256':sha(p),'bytes':p.stat().st_size} for p in [VALIDATOR,SUBMITTER,M78_PREPARER]],
        'public_export_executed':False,'native_verifier_submitted':False,'mathematical_acceptance_claimed':False,
        'authorization':'Root explicitly authorized final preparation after actual terminal exit0. Existing user authorization covers this same continuation_013 public directory; root alone reviews and executes local export/submission. No new user permission needed.',
        'noncyclic':'Original generation-cwd and helper/audit-relative source manifests are copied unchanged. Canonical source/export mappings are in EXPORT_BINDING; EXPORT_CHECKSUMS excludes itself and is never hashed by that binding.'}

APPEND=['STATEMENT.md','controller_normalization/DERIVATIVE_NOTATION_CLARIFICATION.md',
    'controller_normalization/STATEMENT_NORMALIZATION.diff','controller_normalization/NORMALIZATION_BINDING.json',
    'SOURCES.md','FAILURES.md','COMPARISON.md','REPRODUCE.md','STATE_DELTA.json',
    'kernel_helper/REPRODUCE.md','kernel_helper/STATE_DELTA.json','kernel_helper/check_algebra_v1.py',
    'kernel_helper/EXACT_ALGEBRA.json','kernel_helper/EXACT_ALGEBRA.stdout.txt','kernel_helper/EXACT_ALGEBRA_V2.stdout.txt',
    'support/m78/SOURCES.md','support/m78/FAILURES.md','support/m78/REPRODUCE.md',
    'support/c006/SOURCE_AUDIT.md','support/c006/SOURCE_ACCESS_SUPPLEMENT.md',
    'support/audit/ANALYTIC_REPORT.md','support/audit/NEXT_NATIVE_INPUT.md','support/audit/SCAN_ANALYSIS.json',
    'support/audit/SCOPE.json','support/audit/scan_rescaled_defect.py','support/audit/DERIVED_FINITE_ENGINE.py','support/audit/analyze_scan.py',
    'native_records/logs/family.stdout.txt','native_records/logs/family.stderr.txt',
    'native_records/logs/algebra_audit.stdout.txt','native_records/logs/algebra_audit.stderr.txt',
    'native_records/logs/first_order_roots.stdout.txt','native_records/logs/first_order_roots.stderr.txt',
    'native_records/logs/global_family.stdout.txt','native_records/logs/global_family.stderr.txt']

def make_spec(plan):
    lookup={r['original_relative_path']:r for r in plan['files']}
    return {'candidate':CANDIDATE,'author_source':rel(DEST/'PROOF.md'),'author_source_sha256':EXPECTED['PROOF.md'],
        'statement_source':rel(DEST/'controller_normalization/NORMALIZED_STATEMENT.md'),
        'statement_source_sha256':NORMALIZED_EXPECTED['NORMALIZED_STATEMENT.md'],
        'append_complete_files':[{'path':rel(DEST/lookup[n]['export_relative']),'sha256':lookup[n]['export_sha256']} for n in APPEND],
        'fresh_scope':text(HERE/'FRESH_SCOPE.txt')}

def request_preview(plan,spec):
    lookup={rel(DEST/r['export_relative']):RELAY/r['source_relative'] for r in plan['files']}
    statement=text(NORMALIZATION/'NORMALIZED_STATEMENT.md');proof=text(SRC/'PROOF.md')
    for item in spec['append_complete_files']:
        p=lookup[item['path']]
        assert sha(p)==item['sha256']
        target=Path(item['path'])
        proof+='\n\n# Complete accompanying file: '+target.name+'\n\n```'+('python' if target.suffix=='.py' else 'text')+'\n'+text(p)+'\n```\n'
    proof+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
    req={'statement':statement,'proof':proof}
    # Existing submitter uses Path.write_text without newline override on Windows.
    native_disk=(json.dumps(req,ensure_ascii=False,indent=2)+'\n').replace('\n','\r\n').encode('utf-8')
    http=json.dumps(req,ensure_ascii=False).encode('utf-8')
    return {'candidate':CANDIDATE,'statement_text_sha256':digest(statement.encode()),'statement_text_bytes':len(statement.encode()),
        'proof_text_sha256':digest(proof.encode()),'proof_text_bytes':len(proof.encode()),
        'expected_windows_request_file_sha256':digest(native_disk),'expected_windows_request_file_bytes':len(native_disk),
        'expected_http_json_sha256':digest(http),'expected_http_json_bytes':len(http),
        'append_complete_file_count':len(APPEND),'submitter_sha256':sha(SUBMITTER),
        'direct_full_family_json_count':0,'full_family_export_count':2,
        'direct_inverse_bound_rows':8253,'every_inverse_row_requires_fresh_recomputation':True,
        'statement_acceptance_target':'Complete explicitly normalized statement; original author statement appended only as disclosed history.',
        'complete_original_proof_unchanged':True,'complete_clarification_diff_binding_appended':True,
        'request_written_or_sent':False,'scope':'Exact read/append/JSON emulation of the existing submitter, with Windows text newline translation explicitly accounted for. No request directory created.'}

def payload_base(plan):
    payload={}
    for row in plan['files']:
        raw=safe(RELAY,row['source_relative']).read_bytes()
        assert digest(raw)==row['source_sha256'] and len(raw)==row['bytes'];payload[row['export_relative']]=raw
    for row in plan['excerpts']:
        raw=safe(RELAY,row['source_relative']).read_bytes();assert digest(raw)==row['source_file_sha256']
        value=raw[row['source_start_byte']:row['source_end_byte_exclusive']]
        assert digest(value)==row['export_sha256'];payload[row['export_relative']]=value
    return payload

def final_payload(plan,with_controller):
    payload=payload_base(plan);rows=list(plan['files'])
    if with_controller:
        for name in CONTROLLER_FILES:
            p=HERE/name;raw=p.read_bytes();target='controller_records/'+name
            assert target not in payload;payload[target]=raw
            rows.append({'source_relative':rel(p),'export_relative':target,'source_sha256':digest(raw),
                'export_sha256':digest(raw),'bytes':len(raw),'byte_exact':True})
    binding={'destination_relative_to_relay':rel(DEST),'candidate':CANDIDATE,'files':rows,'excerpts':plan['excerpts'],
        'excluded_private_files':plan['excluded_private_files'],'native_terminal_status_sha256':EXPECTED_STATUS,
        'native_manifest_sha256':EXPECTED['CHECKSUMS.sha256'],'noncyclic':plan['noncyclic'],
        'source_assembly_is_normalized':True,'whole_source_exports_are_byte_exact':True,
        'explicit_statement_amendment':plan['normalization'],
        'mathematical_acceptance_claimed':False,'native_verifier_submitted':False}
    payload['EXPORT_BINDING.json']=encode(binding)
    validator=load_module('m79_public_validator',VALIDATOR)
    check=validator.check_exports({rel(DEST)+'/'+n:b for n,b in payload.items()},require_current=False)
    assert check['complete_selected_binding_rows_checked']==len(rows)
    assert check['selected_excerpt_rows_checked']==len(plan['excerpts'])
    payload['EXPORT_CHECKSUMS.sha256']=''.join(digest(b)+'  '+n+'\n' for n,b in sorted(payload.items())).encode()
    for n,b in payload.items():b.decode('utf-8-sig');assert len(str(safe(DEST,n)))<260,n
    return payload,check

def audit(plan):
    assert not DEST.exists(),'Preserve existing destination.'
    put('EXPORT_PLAN.json',plan)
    put('ASSEMBLY_AUDIT.json',plan['assembly'])
    put('NATIVE_MANIFEST_AUDIT.json',{k:plan[k] for k in ['terminal_status','terminal_status_sha256','main_manifest','nested_manifests','old_manifests']})
    put('REPLAY_RECORD_AUDIT.json',plan['replay'])
    put('FINAL_NORMALIZATION_AUDIT.json',plan['normalization'])
    spec=make_spec(plan);put('m79_spec.json',spec);put('REQUEST_PREVIEW_BINDING.json',request_preview(plan,spec))
    for a,b,n in [('check_algebra_v1.py','check_algebra.py','HELPER_V1_TO_V2.diff'),
                  ('EXACT_ALGEBRA.json','EXACT_ALGEBRA_V2.json','HELPER_REPORT_V1_TO_V2.diff')]:
        d=''.join(difflib.unified_diff(text(SRC/'kernel_helper'/a).splitlines(True),text(SRC/'kernel_helper'/b).splitlines(True),fromfile=a,tofile=b))
        with (HERE/n).open('x',encoding='utf-8',newline='\n') as f:f.write(d)
    payload,check=final_payload(plan,False)
    put('DRY_RUN_CHECK.json',{'private_preparation_only':True,'public_writes':0,'native_requests':0,
        'selected_whole_native_files':len(plan['files']),'selected_native_excerpts':len(plan['excerpts']),
        'excluded_private_files':len(plan['excluded_private_files']),'main_manifest_rows':plan['main_manifest']['count'],
        'old_manifest_rows':[m['count'] for m in plan['old_manifests']],
        'nested_manifest_rows':[m['count'] for m in plan['nested_manifests']],
        'planned_native_payload_plus_binding_and_checksum':len(payload),
        'later_controller_whole_files':len(CONTROLLER_FILES),'isolated_unmodified_validator_result':check,
        'complete_normalized_statement_bound':True,'original_statement_and_proof_unchanged':True})
    print(json.dumps({'prepared':True,'exported':False,'submitted':False,'main_rows':plan['main_manifest']['count'],
        'whole_files':len(plan['files']),'excerpts':len(plan['excerpts']),'proof_bytes':304744,'assembly_sources':15,
        'compact_rows_checked':8253,'candidate':CANDIDATE}))

def assert_prepared(plan):
    assert plan==jread(HERE/'EXPORT_PLAN.json'),'Source state or prepared intent drifted.'
    assert make_spec(plan)==jread(HERE/'m79_spec.json'),'Spec drifted.'
    assert request_preview(plan,make_spec(plan))==jread(HERE/'REQUEST_PREVIEW_BINDING.json')
    check_manifest(HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
    payload,check=final_payload(plan,True)
    return payload,check

def main():
    parser=argparse.ArgumentParser();m=parser.add_mutually_exclusive_group()
    m.add_argument('--check',action='store_true');m.add_argument('--execute-export',action='store_true')
    args=parser.parse_args();plan=collect()
    if not args.check and not args.execute_export:audit(plan);return
    payload,check=assert_prepared(plan)
    if args.check:
        print(json.dumps({'all_prepared_sources_match':True,'public_writes':0,'native_requests':0,
            'planned_total_export_files':len(payload),'validator':check}));return
    assert not DEST.exists(),'One-shot export refuses existing/partial destination.'
    assert DEST.parent.resolve()==(RELAY/'continuation_013').resolve()
    DEST.mkdir()
    for name,raw in payload.items():
        p=safe(DEST,name);p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(raw)
        assert sha(p)==digest(raw)
    assert collect()==plan,'Source drift during export; preserve partial result for review.'
    check_manifest(DEST/'EXPORT_CHECKSUMS.sha256',DEST)
    print(json.dumps({'exported':True,'native_requests':0,'destination':str(DEST),'total_files':len(payload),
        'export_checksum_sha256':digest(payload['EXPORT_CHECKSUMS.sha256']),'spec':str(HERE/'m79_spec.json')}))

if __name__=='__main__':main()
