"""Read-only focus dependency/identity audit; no PDE or exhaustive arithmetic replay."""
from pathlib import Path
from fractions import Fraction as Q
import re, json, hashlib, datetime

OUT = Path(__file__).resolve().parent
PHASE = OUT.parents[2]
A = PHASE / 'tasks/A1/focus_departure'
C = PHASE / 'tasks/C2/focus_departure'
seen = {}

def text(path):
    data = path.read_bytes()
    seen[str(path.relative_to(PHASE)).replace('\\', '/')] = {
        'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
    return data.decode('utf-8-sig').replace('\r\n', '\n')

def obj(path):
    return json.loads(text(path))

def fractions(values):
    return [Q(str(v)) for v in values]

statement = text(A / 'STATEMENT.md').replace('\u2212', '-')
proof = text(A / 'PROOF.md').replace('\u2212', '-')
cproof = text(C / 'PROOF.md').replace('\u2212', '-')
assembly = text(A / 'ASSEMBLED_FOCUS_REVIEW_PROOF.md')

def a_beta(doc, sign):
    raw = re.search(r'beta3' + re.escape(sign) + r'=\[([^\]]+)\]', doc).group(1)
    return fractions([v.strip() for v in raw.split(',')])

def c_beta(sign):
    raw = re.search(r'\\beta_' + re.escape(sign) + r'\^3=\{\}&\[([^\]]+)\]', cproof).group(1)
    raw = raw.replace(r'\;', '')
    return fractions([v.strip() for v in raw.split(',')])

beta = a_beta(statement, '+') + a_beta(statement, '-')
checks = {
    'statement_has_eighteen_beta_coefficients': len(beta) == 18,
    'A1_proof_beta_equals_statement': beta == a_beta(proof, '+') + a_beta(proof, '-'),
    'C2_proof_beta_equals_A1_statement': beta == c_beta('+') + c_beta('-'),
}

old = obj(A.parent / 'CURRENT_RESPONSE.json')
old_wall = obj(A.parent / 'CURRENT_WALL_CERTIFICATE.json')
fixture = obj(A / 'CARRYING_INPUT_FIXTURE.json')
checks['beta3_equals_frozen_first_A1_endpoint'] = beta == fractions(old['rows'][-1]['beta_rational'])
checks['fixture_retains_exact_beta3_wall_records'] = fixture['CURRENT_WALL_CERTIFICATE_beta3_records'] == old_wall['records'][2:]
responses = {}
for name, plus0, plus1 in [('DEPARTURE_RESPONSE.json', Q(1,2), Q(0)), ('REPAIR_RESPONSE.json', Q(7,10), Q(2,5))]:
    d = obj(A / name)
    responses[name] = d
    eta = [plus0,plus1] + [Q(0)]*15 + [Q(-8,5)]
    end = d['rows'][-1]
    checks[name + ':current_beta'] = fractions(d['current_beta_strings']) == beta
    checks[name + ':prescribed_control'] = fractions(d['eta_rational']) == eta
    checks[name + ':last_row_is_t1'] = Q(end['t']) == 1
    checks[name + ':endpoint_exact_addition'] = fractions(end['beta_rational']) == [x+y for x,y in zip(beta,eta)]
    checks[name + ':full_segment_box'] = all(Q(-1,5)<=x<=Q(9,5) for x in beta+fractions(end['beta_rational']))
    checks[name + ':base_trials_identical_to_frozen'] = all(
        fractions(x) == fractions(y)
        for ds,os in zip(d['base'],old['rows'][-1]['shapes'])
        for x,y in zip(ds['coeffs'],os['coeffs']))
    checks[name + ':trial_array_lengths_73'] = all(len(s['coeffs'])==73 for s in d['base']+end['shapes']) and all(len(s)==73 for s in d['selected_derivative_coeffs'])
    fd = fixture[name]
    checks[name + ':fixture_base_coefficients'] = all(s['coeffs']==t['coeffs'] for s,t in zip(fd['base'],d['base']))
    checks[name + ':fixture_derivative_coefficients'] = fd['selected_derivative_coeffs']==d['selected_derivative_coeffs']
    checks[name + ':fixture_endpoint_geometry'] = fd['rows'][-1]['beta_rational']==end['beta_rational']
    checks[name + ':fixture_endpoint_coefficients'] = all(s['coeffs']==t['coeffs'] for s,t in zip(fd['rows'][-1]['shapes'],end['shapes']))

d,r = responses['DEPARTURE_RESPONSE.json'],responses['REPAIR_RESPONSE.json']
checks['first_and_repair_minus_endpoint_geometry_identical'] = d['rows'][-1]['beta_rational'][9:] == r['rows'][-1]['beta_rational'][9:]
checks['first_and_repair_minus_endpoint_trials_identical'] = d['rows'][-1]['shapes'][1]['coeffs'] == r['rows'][-1]['shapes'][1]['coeffs']

for name, source in [('beta3_width_certificate.json', None),('escape_width_certificate.json', d),('repair_width_certificate.json', r)]:
    rec=obj(C/name)
    actual=fractions(rec['exact_beta_plus']+rec['exact_beta_minus'])
    expected=beta if source is None else fractions(source['rows'][-1]['beta_rational'])
    checks[name+':geometry_identical_to_A1']=actual==expected

# Bind proof/source text rather than rerun its costly certificates.
prose_start=assembly.index('# NEW COMPLETE PHYSICAL PROOF\n')+len('# NEW COMPLETE PHYSICAL PROOF\n')
prose_end=assembly.index('# Complete executable source: interval_support.py')
embedded_proof=assembly[prose_start:prose_end].strip()
current_proof=text(A/'PROOF.md').strip()
checks['assembled_new_proof_identical_to_current_PROOF'] = embedded_proof==current_proof
assembly_details={'embedded_proof_bytes':len(embedded_proof.encode()),'current_proof_bytes':len(current_proof.encode())}
if embedded_proof!=current_proof:
    import difflib
    assembly_details['proof_diff']=list(difflib.unified_diff(embedded_proof.splitlines(),current_proof.splitlines(),fromfile='assembled embedded proof',tofile='current PROOF.md',n=2))

for name in ['interval_support.py','norm_support.py','repair_wall_certificate.py','base_wall_certificate_reproducer.py','initial_endpoint_certificate.py','repair_norm_certificate.py','initial_norm_certificate.py','assemble_repair_bounds.py']:
    local=text(A/name).strip()
    embedded=re.search(r'# Complete executable source: '+re.escape(name)+r'\n\n```python\n(.*?)\n```',assembly,re.S).group(1).strip()
    checks['assembled_source_equals_file:'+name]=embedded==local

embedded_fixture=json.loads(re.search(r'# Exact input fixture projection.*?```json\n(.*?)\n```',assembly,re.S).group(1))
checks['assembled_exact_fixture_equals_stored_fixture']=embedded_fixture==fixture

for name in ['GEOMETRY_AUDIT.json','REPAIR_WALL_CERTIFICATE.json','INITIAL_ENDPOINT_PLUS_CERTIFICATE.json','REPAIR_NORM_CERTIFICATE.json','INITIAL_NORM_CERTIFICATE.json','ACTUAL_REPAIR_BOUNDS.json']:
    embedded=json.loads(re.search(r'# Exact output: '+re.escape(name)+r'\n\n```json\n(.*?)\n```',assembly,re.S).group(1))
    checks['assembled_output_equals_file:'+name]=embedded==obj(A/name)

dependencies=obj(A/'DEPENDENCIES.json')
for rec in dependencies:
    p=Path(rec['path'])
    checks['declared_dependency_exists:'+rec['path']]=p.is_file()
    if p.is_file():
        raw=p.read_bytes()
        checks['declared_dependency_hash:'+rec['path']]=hashlib.sha256(raw).hexdigest()==rec['sha256']

for name in ['width_kernel.py','certify_focus_widths.py','certify_repair_width.py','certify_quadrupole_starshape.py','certify_quadrupole_width.py','replay_focus_endpoints.py','audit_focus_inputs.py','quadrupole_starshape_certificate.json','INPUT_AND_COST_AUDIT.json','FOCUS_REPLAY.json']:
    text(C/name)
text(PHASE/'lead/FOCUS_NORMALIZATION.md')
text(A/'ADDENDUM_FOUNDATION_REPAIR.md')
text(A.parent/'CARRYING_FOUNDATIONS.md')
text(C.parent/'PROOF.md')
text(PHASE/'tasks/A2/PROOF.md')

result={'scope':'Read-only exact source/data/prose dependency checks, not a new PDE or exhaustive interval replay','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'failed_checks':[k for k,v in checks.items() if not v],'assembly_details':assembly_details,'source_hashes':seen}
(OUT/'DEPENDENCY_BINDINGS.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'check_count':len(checks),'failed_checks':result['failed_checks'],'assembly_details':assembly_details},indent=2,ensure_ascii=False))
