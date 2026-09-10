from pathlib import Path
import subprocess, sys, time, json, hashlib
base=Path(__file__).resolve().parent
repro=base/'reproduction'
records=[]
for filename in ['phase_certificate.py','check_phase_exact.py','root_certificate_library.py','check_exported_assertions.py']:
    started=time.time()
    logfile=repro/(filename+'.fresh.log')
    with logfile.open('wb') as out:
        result=subprocess.run([sys.executable,'-B',filename],cwd=repro,stdout=out,stderr=subprocess.STDOUT)
    record={'script':filename,'returncode':result.returncode,'elapsed_seconds':time.time()-started,'log':str(logfile)}
    records.append(record)
    print(json.dumps(record),flush=True)
    print(logfile.read_text(encoding='utf-8'),flush=True)
    (base/'execution_records.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
    if result.returncode:
        raise SystemExit(result.returncode)
comparison={}
for name in ['phase_certificate_exact.json','certificate_core_exact.json','certificate_tail_exact.json']:
    original=json.loads((base/'submitted_artifacts'/name).read_text())
    fresh=json.loads((repro/name).read_text())
    comparison[name]={'parsed_json_identical':original==fresh,'fresh_sha256':hashlib.sha256((repro/name).read_bytes()).hexdigest()}
(base/'reproduction_comparison.json').write_text(json.dumps(comparison,indent=2),encoding='utf-8')
print(json.dumps(comparison,indent=2),flush=True)
