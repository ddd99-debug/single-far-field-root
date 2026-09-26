"""Additional read-only family/protocol/hash checks; no mathematics verifier."""
from pathlib import Path
from fractions import Fraction as Q
import re,json,hashlib,datetime
OUT=Path(__file__).resolve().parent
P=OUT.parents[2]
A=P/'tasks/A1/focus_departure';C=P/'tasks/C2/focus_departure'
sources={}
def read(path):
    raw=path.read_bytes()
    sources[str(path.relative_to(P)).replace('\\','/')]={'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
    return raw.decode('utf-8-sig')
def obj(path):return json.loads(read(path))
checks={}
q=obj(C/'quadrupole_width_certificate.json')
shape=obj(C/'quadrupole_starshape_certificate.json')
a2=read(P/'tasks/A2/PROOF.md').replace('\u2212','-')
for sign,key in [('+','frozen_base_plus'),('-','frozen_base_minus')]:
    v=re.search(r'beta'+re.escape(sign)+r'=\[([^\]]+)\]',a2).group(1)
    checks['A2_frozen_base_'+sign]=list(map(Q,q[key]))==[Q(s.strip()) for s in v.split(',')]
for side,key in enumerate(['H_plus_degree8_Bernstein','H_minus_degree8_Bernstein']):
    checks['envelope_H_equals_starshape_H_'+str(side)]=q[key]==shape['records'][side]['H_degree8_Bernstein_exact']
checks['B_Q_exact_statement']=Q(q['global_positive_width_upper'])==Q(36730560315517,17179869184000)
checks['envelope_Lipschitz_sum_bound']=q['envelope_radial_Lipschitz_sum']==sum(x['origin_radial_eta_Lipschitz_integer'] for x in shape['records'])==276
manifest=[]
for directory in [A,C]:
    for line in read(directory/'CHECKSUMS.sha256').splitlines():
        if not line.strip():continue
        expected,name=line.split(None,1);name=name.strip().lstrip('*')
        file=directory/name
        actual=hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None
        manifest.append({'path':str(file.relative_to(P)).replace('\\','/'),'exists':file.is_file(),'expected':expected,'actual':actual,'matches':actual==expected})
status=obj(P/'REQUEST_STATUS.json')
response=obj(P/'resp1_structured.json')
submitted=read(P/'SUBMITTED_STATEMENT_REQ1.md')
checks['req1_scope_explicitly_excludes_later_focus']='All later focus-departure computations' in submitted and 'outside this selected theorem' in submitted
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Protocol status is evidence only of the actual recorded request return, never a theorem premise. No service request was made.','checks':checks,'failed_checks':[k for k,v in checks.items() if not v],'manifest_entries':manifest,'manifest_mismatches':[r for r in manifest if not r['matches']],'recorded_req1_protocol':{'request_status':status,'verdict':response.get('verdict'),'critical_errors':response.get('verification_report',{}).get('critical_errors'),'gaps':response.get('verification_report',{}).get('gaps'),'focus_acceptance_inherited':False},'source_hashes':sources}
(OUT/'PROTOCOL_AND_FAMILY_BINDINGS.json').write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'checks':len(checks),'failed_checks':result['failed_checks'],'manifest_count':len(manifest),'manifest_mismatches':result['manifest_mismatches'],'req1_protocol':result['recorded_req1_protocol']},indent=2,ensure_ascii=False))
