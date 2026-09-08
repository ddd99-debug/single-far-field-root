"""Compare fresh certificate artifacts with their submitted JSON records."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
data=(ROOT/'prompt.md').read_bytes()
names={
 'exact_coefficient_checks_stdlib.json':'exact_coefficient_checks_stdlib',
 'exact_angular_checks.json':'exact_angular_checks',
 'complex_dipole_certificate.json':'certify_complex_dipole',
 'actual_N_interval_evaluation_v3.json':'actual_N_interval_evaluation_v3'}
records=[]
for name,folder in names.items():
    start=data.index(('# Complete accompanying file: '+name).encode())
    a=data.index(b'\n',data.index(b'```text',start))+1
    end=data.index(b'\n```',a)
    submitted=json.loads(data[a:end])
    fresh=json.loads((ROOT/'replay'/folder/name).read_text(encoding='utf-8'))
    excluded=[]
    if name=='actual_N_interval_evaluation_v3.json':
        for key in ('timestamp_utc','script_sha256'):
            excluded.append({'key':key,'submitted':submitted.pop(key),'fresh':fresh.pop(key)})
    if name=='exact_coefficient_checks_stdlib.json':
        excluded.append({'key':'python_version','submitted':submitted.pop('python_version'),'fresh':fresh.pop('python_version')})
    assert submitted==fresh,name
    records.append({'artifact':name,'all_mathematical_data_equal':True,'excluded_execution_metadata':excluded})
source=ROOT/'replay'/'actual_N_interval_evaluation_v3'/'actual_N_interval_evaluation_v3.py'
raw=source.read_bytes()
bindings={'extracted_sha256':hashlib.sha256(raw).hexdigest(),'lf_normalized_sha256':hashlib.sha256(raw.replace(b'\r\n',b'\n')).hexdigest(),'crlf_normalized_sha256':hashlib.sha256(raw.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')).hexdigest(),'submitted_source_hash':'39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b'}
report={'comparisons':records,'v3_source_newline_binding':bindings}
(ROOT/'replay_comparison.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
