from pathlib import Path
import subprocess,hashlib,json,datetime
D=Path(__file__).resolve().parent
T=D.parent/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_081/tasks/D2'
source=T/'ball_monotonicity_certificate.py'; original=T/'ball_monotonicity_certificate.json'
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
began=now(); r=subprocess.run([r'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe','-B',str(source)],capture_output=True,timeout=120)
(D/'ROOT_D2_CERTIFICATE_STDOUT.json').write_bytes(r.stdout)
(D/'ROOT_D2_CERTIFICATE_STDERR.txt').write_bytes(r.stderr)
record={'started_utc':began,'finished_utc':now(),'exit_code':r.returncode,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'author_output_sha256':hashlib.sha256(original.read_bytes()).hexdigest(),'rerun_stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'same_json':json.loads(r.stdout)==json.loads(original.read_bytes()) if r.returncode==0 else False,'scope':'Independent execution of exact rational arithmetic certificate only, not PDE proof or original conjecture verification'}
(D/'ROOT_D2_CERTIFICATE_RECEIPT.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record)); assert r.returncode==0 and record['same_json'] and not r.stderr
