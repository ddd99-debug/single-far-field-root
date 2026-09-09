"""Audit frozen M78 and prepare a reviewed, one-shot LOCAL export. Never submit.

Default/--audit writes only beside this file. --check writes nothing.
--execute-export must be invoked separately by root after review; it refuses
an existing destination, changed inputs, and changed prepared intent.
No certificate execution, network, Git, verifier, or installation is present.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse, ast, difflib, hashlib, json, re, sys

HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
GEN = RELAY / '.runtime/generation'
PID = 'relay001/continuation_013_second_order'
SRC = GEN / 'results' / PID
REFS = GEN / 'data' / (PID + '.refs')
LOGS = GEN / 'logs' / PID
DEST = RELAY / 'continuation_013/second_order_realization'
CANDIDATE = 'M78_complete_second_order_range_and_full_load_bound'
EXPECTED_STATEMENT = 'c41ea51076f1ea6470ec06004bb1b3f92e2a29ff11ca18dfc7c9af94e3b5f0df'
EXPECTED_PROOF = '079b4d9600ceecd37291ed67631e89a3841a35849906833a345925f4f5e840d1'
EXPECTED_ASSEMBLY = 'f8e6ccd4478c0b9031ef0b9c710bda5ca447834220d741598e69be3c0a91b5ff'

def digest(data): return hashlib.sha256(data).hexdigest()
def sha(p): return digest(p.read_bytes())
def read(p): return p.read_text(encoding='utf-8-sig')
def put(p, value): p.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def rel(p): return p.resolve().relative_to(RELAY.resolve()).as_posix()
def safe(base, relative):
    p = (base / relative).resolve()
    if not p.is_relative_to(base.resolve()): raise ValueError('Escaping path: '+relative)
    return p

def verify_manifest(manifest, base):
    entries = []
    for line in read(manifest).splitlines():
        if not line.strip() or line.startswith('#'): continue
        wanted, name = line.split(None, 1)
        name = name.lstrip('* ')
        assert re.fullmatch('[0-9a-fA-F]{64}', wanted)
        p = safe(base, name)
        actual = sha(p)
        assert actual == wanted.lower(), str(p)
        entries.append({'path':rel(p), 'sha256':actual, 'bytes':p.stat().st_size})
    assert entries and len({x['path'] for x in entries}) == len(entries)
    return {'manifest':rel(manifest), 'base':rel(base), 'manifest_sha256':sha(manifest),
            'count':len(entries), 'all_match':True, 'entries':entries}

def assembly_check():
    assert sha(SRC/'STATEMENT.md') == EXPECTED_STATEMENT
    assert sha(SRC/'PROOF.md') == EXPECTED_PROOF
    assert sha(SRC/'PACKET_ASSEMBLY.json') == EXPECTED_ASSEMBLY
    meta = json.loads(read(SRC/'PACKET_ASSEMBLY.json'))
    definitions = [
        (REFS/'c006/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md', 'Support A: complete retained first-order construction', None),
        (REFS/'c006/FAR_FIELD_TOPOLOGY_ADDENDUM.md', 'Support B: complete retained first-order topology argument', None),
        (SRC/'resonance/PROOF.md', 'Support C: complete fresh bounded resonance derivation', None),
        (REFS/'c006/certify_complex_dipole.py', 'Support D1: exact retained finite-certificate source', 'python'),
        (SRC/'fresh_first_order_certificate_replay.json', 'Support D2: actual new complete first-order replay output', 'json'),
        (SRC/'certify_side_operator.py', 'Support E1: new side-operator finite certificate source', 'python'),
        (SRC/'SIDE_OPERATOR_REPLAY.json', 'Support E2: complete new side inverse row enclosures', 'json'),
        (SRC/'probe_second_order.py', 'Support F1: finite full-polynomial load source', 'python'),
        (SRC/'certify_second_order_load.py', 'Support F2: final entire-load certificate source', 'python'),
        (SRC/'FULL_LOAD_FINAL.json', 'Support F3: entire-load coefficient and tail certificate data', 'json'),
        (SRC/'FINAL_ARITHMETIC_REVIEW.json', 'Support F4: actual final arithmetic replay and source binding', 'json'),
        (SRC/'CORE_PROOF.md', 'New complete proof: all-mode reduction, entire-load bounds and opposing evidence', None),
    ]
    prefix = ('# Complete second-order author proof and support\n\n'
              'problem_id=relay001/continuation_013_second_order; RH_MODE=RETHLAS_ONLY.\n'
              'Requested gpt-6-astra / ultra; effective backend UNVERIFIED.\n'
              'Controller/root owns fresh verification. No native verifier was run here.\n'
              'Read the ENTIRE STATEMENT.md with this entire support and proof.\n'
              'The final combined scoped theorem is at the end; original A/B remains open.\n'
              'Retained support is reproduced verbatim with normalized line endings;\n'
              'support-stage open-arrow descriptions are superseded by the final new scope.\n')
    assembled = prefix
    bound = []
    assert len(meta['proof_sources']) == len(definitions) == 12
    for (p, label, fence), entry in zip(definitions, meta['proof_sources']):
        raw = p.read_bytes()
        assert entry == {'path':p.relative_to(GEN).as_posix(), 'sha256':digest(raw), 'bytes':len(raw)}
        text = raw.decode('utf-8-sig').replace('\r\n','\n')
        section = '\n\n---\n\n# '+label+'\n\n'
        section += ('```'+fence+'\n'+text.rstrip()+'\n```\n') if fence else text.rstrip()+'\n'
        start = len(assembled.encode('utf-8'))
        assembled += section
        bound.append({**entry, 'label':label, 'assembly_byte_start':start,
                      'assembly_byte_end_exclusive':len(assembled.encode('utf-8')),
                      'complete_source_reproduced':True, 'normalization':'UTF-8 BOM removed, CRLF to LF, rstrip then LF as original assembler'})
    assert assembled.encode('utf-8') == (SRC/'PROOF.md').read_bytes()
    assert len(assembled.encode('utf-8')) == meta['proof_bytes'] == 153216
    inp = GEN/'data'/(PID+'.md')
    assert sha(inp) == meta['input_sha256']
    original = '# A fixed-incidence inverse obstacle problem'+read(inp).split('# A fixed-incidence inverse obstacle problem',1)[1].split('## Independent research protocol',1)[0].rstrip()
    blueprint = read(SRC/'blueprint.md')
    assert blueprint.startswith(assembled)
    retained_original = blueprint.split('# theorem original_fixed_plane_target (unresolved)\n\n## statement\n\n',1)[1].split('\n\n## proof',1)[0]
    assert retained_original == original and meta['exact_original_statement_text_match']
    assert re.findall(r'^## ([1-9])\. ', read(SRC/'CORE_PROOF.md'), re.M) == list('123456789')
    assert re.findall(r'^([1-6])\. ', read(SRC/'STATEMENT.md'), re.M) == list('123456')
    return {'statement_sha256':EXPECTED_STATEMENT, 'proof_sha256':EXPECTED_PROOF,
            'packet_assembly_sha256':EXPECTED_ASSEMBLY, 'proof_bytes':153216,
            'complete_assembly_byte_match':True, 'source_count':12, 'sources':bound,
            'complete_nine_section_core':True, 'complete_six_item_statement':True,
            'exact_original_statement_in_blueprint':True,
            'scope':'Mechanical completeness and source-byte binding only; not a mathematical acceptance or a claim that this preparer read every mathematical dependency.'}

def inspect_replay():
    rr = json.loads(read(SRC/'REPLAY_REPORT.json'))
    ar = json.loads(read(SRC/'FINAL_ARITHMETIC_REVIEW.json'))
    assert rr['passed'] and ar['passed'] and ar['exit_code'] == 0
    assert len(rr['runs']) == 3 and all(x['exit_code'] == 0 for x in rr['runs'])
    assert all(rr['comparisons'].values()) and ar['all_original_and_strengthened_certificate_math_fields_equal']
    assert ar['final_source_sha256'] == sha(SRC/'certify_second_order_load.py')
    assert 'all(abs(v)<10**6 for v in S)' in read(SRC/'certify_second_order_load.py')
    retained = SRC/'retained_versions/certify_second_order_load_v1.py'
    assert retained.is_file() and sha(retained) != sha(SRC/'certify_second_order_load.py')
    comparisons = {}
    for a,b in [('fresh_first_order_certificate.json','fresh_first_order_certificate_replay.json'),
                ('SIDE_OPERATOR.json','SIDE_OPERATOR_REPLAY.json')]:
        comparisons[a+' == '+b] = (SRC/a).read_bytes() == (SRC/b).read_bytes()
    names = ['FULL_LOAD_001','FULL_LOAD_REPLAY','FULL_LOAD_FINAL','FULL_LOAD_FINAL_REPLAY']
    math_values = []
    for name in names:
        d = json.loads(read(SRC/(name+'.json')))
        d.pop('elapsed_seconds',None)
        math_values.append(d)
    comparisons['all_four_full_load_math_records_equal_excluding_elapsed_seconds'] = all(d == math_values[0] for d in math_values)
    comparisons['all_four_finite_records_byte_equal'] = len({sha(SRC/(n+'.finite.json')) for n in names}) == 1
    assert all(comparisons.values())
    assert math_values[0]['assertions_passed'] and math_values[0]['N'] == 448 and math_values[0]['precision_bits'] == 4096
    logs = []
    for job in rr['runs']:
        for stream in ('stdout','stderr'):
            p = safe(GEN,job[stream])
            logs.append({'path':rel(p),'sha256':sha(p),'bytes':p.stat().st_size})
    for stream in ('stdout','stderr'):
        p = LOGS/('full_load_final_replay.'+stream+'.txt')
        logs.append({'path':rel(p),'sha256':sha(p),'bytes':p.stat().st_size})
    return {'author_replays_report_exit_zero':True, 'independent_read_only_comparisons':comparisons,
            'final_source_sha256':sha(SRC/'certify_second_order_load.py'),
            'retained_v1_sha256':sha(retained), 'raw_log_bindings':logs,
            'certificate_programs_rerun_by_preparer':False,
            'scope':'Report and mathematical-data equality audited, not independent interval recomputation; every log is kept byte-exact.'}

def collect():
    status = json.loads(read(LOGS/'run_status.json'))
    assert status['state'] == 'terminal' and status['exit_code'] == 0
    assert status['model'] == 'gpt-6-astra' and status['effort'] == 'ultra'
    main = verify_manifest(SRC/'CHECKSUMS.sha256',GEN)
    old = [verify_manifest(GEN/'results/relay001'/n/'CHECKSUMS.sha256',GEN)
           for n in ('continuation_013','continuation_013_postcomparison')]
    helper = verify_manifest(SRC/'resonance/CHECKSUMS.sha256',SRC/'resonance')
    assembly = assembly_check()
    replay = inspect_replay()
    frozen_paths = {x['path'] for x in main['entries']}
    exclusions = {}
    for p in (REFS/'public/Hagemann_Hettlich_2020.pdf',REFS/'public/Hagemann_Hettlich_2020.txt',
              SRC/'resonance/KIR93.pdf',SRC/'resonance/KIR93.txt',
              SRC/'resonance/2501.03719.pdf',SRC/'resonance/2501.03719.txt'):
        exclusions[rel(p)] = 'Complete third-party PDF or extracted full text; retain private. URL, SHA and exact use/read scope are exported in SOURCES and this binding.'
    exclusions[rel(SRC/'resonance/NATIVE_SEARCH_RESPONSE.json')] = 'Raw third-party theorem-search excerpts, all nondependencies; retain private response and SHA; authored source/failure accounts are exported.'
    exclusions[rel(LOGS/'native.log')] = 'Complete long runtime conversation; private original retained. Only one bounded byte-exact TypeError excerpt is selected.'
    rows = []
    def add(p, target, category):
        if rel(p) in exclusions: return
        assert p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'
        raw = p.read_bytes(); raw.decode('utf-8-sig')
        if p.suffix == '.log': target += '.txt'
        q = safe(DEST,target)
        assert len(str(q)) < 260, str(q)
        rows.append({'source_relative':rel(p), 'export_relative':target,
                     'sha256':digest(raw), 'bytes':len(raw), 'category':category,
                     'native_frozen_manifest_member':rel(p) in frozen_paths,
                     'byte_exact':True})
    for base, target, category in [(SRC,'','complete original result/support/certificate/history'),
                                   (REFS,'support/','complete staged authored dependency or comparison'),
                                   (LOGS,'native_records/logs/','author execution log or terminal runtime record'),
                                   (GEN/'memory'/PID,'native_records/memory/','structured author decisions/failures, not a raw conversation')]:
        for p in sorted(base.rglob('*')):
            if p.is_file(): add(p,target+p.relative_to(base).as_posix(),category)
    add(GEN/'AGENTS.md','native_records/AGENTS.md','actual native contract provenance')
    add(GEN/'data'/(PID+'.md'),'native_records/author_input.md','authoritative full input including exact original problem')
    for name in ('continuation_013','continuation_013_postcomparison'):
        add(GEN/'results/relay001'/name/'CHECKSUMS.sha256','native_records/earlier_manifests/'+name+'.sha256','read-only earlier freeze binding')
    assert len({r['export_relative'].casefold() for r in rows}) == len(rows)
    # Retain the actual early failed operation without exporting the long conversation.
    native = (LOGS/'native.log').read_bytes()
    needle = b"TypeError: unsupported operand type(s) for /: 'flint.types.acb_poly.acb_poly' and 'int'"
    pos = native.index(needle)
    begin = native.rfind(b'Traceback (most recent call last):',0,pos)
    assert begin >= 0
    end = native.find(b'\n',pos)+1
    assert end > pos and end-begin < 4000
    excerpt = {'source_relative':rel(LOGS/'native.log'),
               'export_relative':'native_records/failures/probe_scalar_division_TypeError.log.txt',
               'source_full_sha256':digest(native), 'source_byte_start':begin,
               'source_byte_end_exclusive':end, 'source_first_line':native[:begin].count(b'\n')+1,
               'source_last_line':native[:end].count(b'\n'),
               'sha256':digest(native[begin:end]), 'bytes':end-begin, 'byte_exact_contiguous_excerpt':True}
    omitted = [{'source_relative':name,'sha256':sha(RELAY/name), 'bytes':(RELAY/name).stat().st_size,'reason':why}
               for name,why in sorted(exclusions.items())]
    assert main['count'] == 106 and [r['count'] for r in old] == [71,54]
    source_coverage = frozen_paths - {r['source_relative'] for r in rows} - set(exclusions)
    assert not source_coverage, source_coverage
    return {'candidate':CANDIDATE, 'destination_relative':rel(DEST), 'native_terminal':status,
            'all_main_frozen_entries_accounted_for':True, 'native_manifest':main,
            'earlier_manifests':old, 'resonance_manifest':helper, 'assembly':assembly, 'replay':replay,
            'files':rows, 'excluded_private_records':omitted, 'bounded_failure_excerpt':excerpt,
            'original_goal_complete':False, 'native_verifier_submitted':False,
            'authorization_scope':'Root states the user already authorized public output in this same continuation_013 directory. The proposed second_order_realization child uses that existing scope; this preparer only stages the plan. Root reviews and separately executes the local export. No Git operation, remote upload, publication command, or verifier submission is authorized/executed by this script.'}

FRESH_SCOPE = '''Verify the ENTIRE six-item normalized STATEMENT and ENTIRE assembled PROOF: all 12 complete supporting sources including all eleven sections of retained c006, the topology addendum, complete fresh resonance derivation, both exact inverse certificate sources and every certified row, final full-load source and interval certificate, and all nine sections of the new CORE_PROOF. Reproduce or completely read relevant primary proofs for every load-bearing foundation; titles, retrieved snippets, historic verifier verdicts, author/helper agreement, finite diagnostics and reported exit codes are not proof premises. Respect that old radial V1 is preserved history, explicitly superseded by V2, and not used as a premise.

Check in detail: exact root uniqueness and rational boxes; normalization and unique bounded all-mode first-order inverse, row-difference recovery and all-tail constants; entire angular extensions with Schwarz reflection and outgoing spherical Poisson construction; BOTH second-order products and the physical incident radial residual, factors of two for the interpolation (1-epsilon)U0+epsilon plane and the 2f acceleration shift; real azimuth projection and globally smooth polar divisibility without division by Psi; conserved all-mode annular flux, sign and normalization of the dipole condition, the free Im c1 and the distinction between optical flux and a zero flux assumption; the all-degree side angular identity and NEW side tridiagonal inverse with separately certified 64+64 finite blocks and complete analytic tail, omitted couplings and recovery of low rows; exact central two-radius determinant signs, finite low nonresonance and all l>=8 radial energy argument; necessity AND sufficiency of rapid decrease for smooth inner trace and outgoing solution including all angular/radial derivative estimates and reconstruction of real smooth acceleration.

Audit the complete quantitative bridge from the ACTUAL infinite first-order solution to mode 200: principal finite solve versus infinite residual, full inverse bound, eta and every weighted omitted-tail estimate M_p, positive real-radius Hankel-square formula, all K/L/P bounds including the plane derivative and omitted outgoing correction, BOTH quadratic product error bounds, derivative-Legendre triangular elimination with exact removal of canceled leading coefficient, interval coefficient projection at both radii, determinant and solution enclosures, and the asserted strict |z_200|>10^320, |c_200|>10^18 and normalized L2 acceleration >10^319. In particular independently inspect the final entrywise Acb magnitude guard: v1 used Python max on interval magnitudes and is retained; the controlling final source checks EVERY entry against 10^6. Finite output agreement alone does not certify the analytic tail or a global obstruction. The full finite intermediate tables and earlier probes are exported but are diagnostics, not replacements for this final complete interval-and-tail proof.

Verify the exact auxiliary entire flux-compatible nonrealizable central load, its asymptotic/sign estimates, every finite truncation's smooth realization and topology of convergence, and the distinct construction of arbitrarily huge but finite realizable coefficients. Neither example is asserted to be the actual quadratic load. Determine correctness only at the stated complete scope: the actual central rapid-decrease criterion AND its negation remain UNRESOLVED; no smooth second-order jet is established for that actual load. A formal jet would still require nonlinear persistence and continuation to epsilon=1. General fixed k,d scaling, far-field normalization and coefficient-one endpoint must be checked. No claim of unrestricted uniqueness or exact fixed-plane equal-data obstacle pair, nor dependence on c011/M61/M77/root hemisphere results, is allowed.

Use complete relevant primary-source proofs only at their exact imported hypotheses: Kirsch 1993 Theorem 2.1 is first-order interpretation with the stated extension to varying smooth incidence; Bao-Ma-Lai-Li and electromagnetic Hagemann-Hettlich are contextual only, not nonlinear existence theorems. Preserve failed checks and source-scope records. The final source and complete certificate are embedded; any independent execution must reconstruct needed sources/root certificate into a NEW verifier-private replay workspace with the expected data/relay001/continuation_013_second_order.refs/c006 layout and direct outputs there, never into frozen author/public directories. Existing installed tools only. Native requested Astra/ultra for every role, effective backend UNVERIFIED absent actual attestation; no model downgrade, installs/upgrades/purchases/redemptions/extra paid API/B/Goal/Git/publication/merge/Lean claim. Root owns this one fresh request. Noncyclic manifests must exclude runtime-owned live logs. This export/preparation audit itself is not native verification.'''

APPEND = [
    'SOURCES.md','FAILURES.md','COMPARISON.md','REPRODUCE.md',
    'resonance/SOURCES.md','resonance/exact_algebra_checks.py','resonance/EXACT_ALGEBRA_OUTPUT.json',
    'exact_side_algebra.py','EXACT_SIDE_ALGEBRA.json','REPLAY_REPORT.json',
    'support/c006/SOURCE_AUDIT.md','support/c006/SOURCE_ACCESS_SUPPLEMENT.md',
    'retained_versions/certify_second_order_load_v1.py',
    'native_records/logs/first_order_replay.stdout.txt','native_records/logs/first_order_replay.stderr.txt',
    'native_records/logs/side_operator_replay.stdout.txt','native_records/logs/side_operator_replay.stderr.txt',
    'native_records/logs/full_load_final_replay.stdout.txt','native_records/logs/full_load_final_replay.stderr.txt',
    'native_records/failures/probe_scalar_division_TypeError.log.txt',
]

def make_spec(plan):
    lookup = {r['export_relative']:r['sha256'] for r in plan['files']}
    x = plan['bounded_failure_excerpt']; lookup[x['export_relative']] = x['sha256']
    return {'candidate':CANDIDATE, 'author_source':rel(DEST/'PROOF.md'),
            'author_source_sha256':EXPECTED_PROOF, 'statement_source':rel(DEST/'STATEMENT.md'),
            'statement_source_sha256':EXPECTED_STATEMENT,
            'append_complete_files':[{'path':rel(DEST/n),'sha256':lookup[n]} for n in APPEND],
            'fresh_scope':FRESH_SCOPE}

def assert_prepared(plan):
    expected = json.loads(read(HERE/'EXPORT_PLAN.json'))
    assert expected == plan, 'Source state or selected bytes changed since audit; do not export.'
    spec = json.loads(read(HERE/'m78_spec.json'))
    assert spec == make_spec(plan), 'Reviewed verifier spec changed.'
    manifest = HERE/'PREPARATION_CHECKSUMS.sha256'
    assert manifest.exists(), 'Root requires the completed preparation freeze.'
    verify_manifest(manifest,HERE)
    return spec

def execute_export(plan):
    spec = assert_prepared(plan)
    assert not DEST.exists(), 'One-shot export: preserve an existing or partial packet.'
    assert DEST.parent.resolve() == (RELAY/'continuation_013').resolve()
    # Load and verify every payload before creating any public path.
    payload = {}
    for row in plan['files']:
        raw = safe(RELAY,row['source_relative']).read_bytes()
        assert digest(raw) == row['sha256']; payload[row['export_relative']] = raw
    x = plan['bounded_failure_excerpt']
    raw = safe(RELAY,x['source_relative']).read_bytes()
    assert digest(raw) == x['source_full_sha256']
    excerpt = raw[x['source_byte_start']:x['source_byte_end_exclusive']]
    assert digest(excerpt) == x['sha256']; payload[x['export_relative']] = excerpt
    controller = [line.split(None,1)[1].strip() for line in read(HERE/'PREPARATION_CHECKSUMS.sha256').splitlines()
                  if line.strip() and not line.startswith('#')]
    controller.append('PREPARATION_CHECKSUMS.sha256')
    for name in controller: payload['controller_records/'+name] = safe(HERE,name).read_bytes()
    assert len(payload) == len(plan['files'])+1+len(controller)
    for name,raw in payload.items():
        raw.decode('utf-8-sig'); assert len(str(safe(DEST,name))) < 260
    DEST.mkdir()
    exported = []
    for name,raw in payload.items():
        q = safe(DEST,name); q.parent.mkdir(parents=True,exist_ok=True)
        with q.open('xb') as f: f.write(raw)
        assert sha(q) == digest(raw)
        exported.append({'export_relative':name,'sha256':digest(raw),'bytes':len(raw),'byte_exact':True})
    binding = {'exported_at_utc':datetime.now(timezone.utc).isoformat(), 'candidate':CANDIDATE,
               'source_manifest_sha256':plan['native_manifest']['manifest_sha256'],
               'source_plan_sha256':sha(HERE/'EXPORT_PLAN.json'), 'files':exported,
               'excluded_private_records':plan['excluded_private_records'],
               'bounded_failure_excerpt':x,'all_match':True,'submitted_native_verifier':False,
               'authorization_scope':plan['authorization_scope'],
               'noncyclic':'EXPORT_CHECKSUMS.sha256 excludes itself. This binding does not hash that enclosing manifest. The original CHECKSUMS is copied unchanged and uses the original generation cwd, not this public directory.'}
    put(DEST/'EXPORT_BINDING.json',binding)
    checks = [p for p in DEST.rglob('*') if p.is_file()]
    with (DEST/'EXPORT_CHECKSUMS.sha256').open('x',encoding='utf-8',newline='\n') as f:
        for p in sorted(checks): f.write(sha(p)+'  '+p.relative_to(DEST).as_posix()+'\n')
    verify_manifest(DEST/'EXPORT_CHECKSUMS.sha256',DEST)
    print(json.dumps({'exported':True,'candidate':CANDIDATE,'payload_files':len(exported),
                      'destination':str(DEST),'spec':str(HERE/'m78_spec.json'),
                      'export_checksums_sha256':sha(DEST/'EXPORT_CHECKSUMS.sha256'),
                      'native_request_submitted':False},ensure_ascii=False))

def audit(plan):
    assert not DEST.exists(), 'The requested public destination must remain absent during preparation.'
    put(HERE/'EXPORT_PLAN.json',plan)
    put(HERE/'ASSEMBLY_AUDIT.json',plan['assembly'])
    put(HERE/'REPLAY_RECORD_AUDIT.json',plan['replay'])
    put(HERE/'NATIVE_MANIFEST_AUDIT.json',{k:plan[k] for k in ['native_terminal','native_manifest','earlier_manifests','resonance_manifest']})
    put(HERE/'m78_spec.json',make_spec(plan))
    before = read(SRC/'retained_versions/certify_second_order_load_v1.py')
    after = read(SRC/'certify_second_order_load.py')
    diff = ''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),
                  fromfile='retained_versions/certify_second_order_load_v1.py',tofile='certify_second_order_load.py'))
    (HERE/'FINAL_GUARD_V1_TO_FINAL.diff').write_text(diff,encoding='utf-8')
    x=plan['bounded_failure_excerpt']; raw=(RELAY/x['source_relative']).read_bytes()
    (HERE/'probe_scalar_division_TypeError.log.txt').write_bytes(raw[x['source_byte_start']:x['source_byte_end_exclusive']])
    report = f'''# M78 local preparation — not exported or submitted

Candidate: `{CANDIDATE}`.
Observed terminal: `{plan['native_terminal']['finished_at_utc']}`, exit 0.
Main frozen manifest: {plan['native_manifest']['count']}/{plan['native_manifest']['count']} exact matches.
Earlier manifests: 71/71 and 54/54. Resonance helper: {plan['resonance_manifest']['count']}/{plan['resonance_manifest']['count']}.

The manifest and PACKET_ASSEMBLY paths are resolved from `.runtime/generation`,
as their actual freeze/build scripts require. The preparer independently
reconstructed all 12 complete assembly sections and obtained an exact
153216-byte match with PROOF.md, including the full first-order construction,
topology proof, fresh resonance proof, executable certificate sources/data,
and complete nine-section CORE_PROOF. All six statement items are present.
The exact original input statement is also retained in blueprint.md.
This is mechanical completeness, not a mathematical acceptance; root is
reading the full mathematical proof in parallel.

Planned public destination: `{rel(DEST)}` (currently absent).
Selected byte-exact whole files: {len(plan['files'])}; plus one bounded raw
TypeError excerpt, with original byte offsets and full native.log SHA.
All 106 source-frozen entries are either selected or explicitly excluded.
The 6 complete third-party PDF/extracted-text files, raw nondependency theorem
search excerpts, and complete long native.log remain private. Public SOURCES
and bindings preserve URLs, source hashes, reading locations and exact uses.
Original `.log` files are copied as `.log.txt`, byte-exact, to avoid hidden
Git ignore behavior. No Git operation is performed. run_status.json and
final.md are terminal runtime snapshots, not falsely labeled source-frozen.

History is preserved: complete c006 radial V1, revised V2 and their diff;
the early polynomial/scalar TypeError excerpt; the full pre-strengthening
`retained_versions/certify_second_order_load_v1.py`; initial and final load
certificates; and final entrywise-guard code plus an exact generated diff.
The author completed three initial replays and a final strengthened replay.
Their exit-zero records and raw stdout/stderr are bound. This preparer
independently compared complete first-order/side JSON, all four full-load
mathematical records (only elapsed_seconds ignored), and all four finite
intermediates (byte-exact). All matched. No certificate was rerun here.

Any later replay must use a fresh private namespace, copying source and the
staged c006 root certificate into the expected generation-style relative
layout. The source writes outputs beside itself or under its cwd; never run
it in either frozen source or public export. No replay is necessary for this
preparation, and no installed software is changed.

The ready `m78_spec.json` is compatible with the existing
`.runtime/submit_c013_complete.py`. It points to future public bytes with
their current source hashes. It requests the full six-item/nine-section
candidate plus every complete embedded dependency, and appends complete
supporting source-scope/failure/exact-algebra and actual replay records.
Large intermediate polynomial tables and exploratory probes are all selected
for the export, but not redundantly injected into the verifier request;
the complete controlling source and all-load interval certificate are already
embedded in PROOF.md. The source bytes and exact normalization are bound.

Authorization: root states that the user already authorized public output
in this same continuation_013 directory. The new second_order_realization
child uses that existing authorization. Root review is this delegated task's
requested final gate before the local copy, not a new user-permission demand.
This preparer has written only `.runtime/c013_m78_prepare/`. No public copy,
remote publication, Git, Goal, B, native verifier, or paid API was performed.

Root execution, only after review and preparation freeze:

    python.exe -B .runtime/c013_m78_prepare/prepare_m78.py --check
    python.exe -B .runtime/c013_m78_prepare/prepare_m78.py --execute-export

Use either existing authorized interpreter. The one-shot script revalidates
the frozen source, exact assembled proof, reviewed plan/spec and preparation
checksums before any export, refuses an existing/partial destination and
never submits a verifier request. Failed partial exports are preserved.
The new export manifest excludes itself, and EXPORT_BINDING never hashes it.
Original source manifests are copied unchanged and keep their original path
base; EXPORT_BINDING plus the new export manifest provide public path mapping.

Original alternatives remain unresolved. This scoped candidate is pending
root's complete read and one separate fresh verification.

Statement SHA256: `{EXPECTED_STATEMENT}`.
Proof SHA256: `{EXPECTED_PROOF}`.
Source CHECKSUMS SHA256: `{plan['native_manifest']['manifest_sha256']}`.
'''
    (HERE/'PREPARE_REPORT.md').write_text(report,encoding='utf-8')
    ast.parse(Path(__file__).read_text(encoding='utf-8'))
    print(json.dumps({'prepared':True,'exported':False,'submitted':False,'candidate':CANDIDATE,
                      'main_manifest_count':106,'old_counts':[71,54],
                      'helper_count':plan['resonance_manifest']['count'],
                      'assembly_sources':12,'proof_bytes':153216,
                      'selected_whole_files':len(plan['files']),
                      'excluded_private_files':len(plan['excluded_private_records']),
                      'statement_sha256':EXPECTED_STATEMENT,'proof_sha256':EXPECTED_PROOF},ensure_ascii=False))

def main():
    parser=argparse.ArgumentParser()
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument('--audit',action='store_true')
    modes.add_argument('--check',action='store_true')
    modes.add_argument('--execute-export',action='store_true')
    args=parser.parse_args()
    plan=collect()
    if args.execute_export: execute_export(plan)
    elif args.check:
        assert_prepared(plan)
        print(json.dumps({'all_prepared_and_source_bytes_match':True,'writes':0,'submitted':False}))
    else: audit(plan)

if __name__ == '__main__': main()
