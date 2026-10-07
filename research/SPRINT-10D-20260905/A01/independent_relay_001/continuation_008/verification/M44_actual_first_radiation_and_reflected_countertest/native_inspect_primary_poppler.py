from pathlib import Path
import hashlib, json, shutil, subprocess, urllib.request

out=Path(__file__).resolve().parent/'primary_sources'
out.mkdir(exist_ok=True)
url='https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
with urllib.request.urlopen(url, timeout=30) as response:
    data=response.read()
    status=response.status
path=out/'KIR93.pdf'
path.write_bytes(data)
renderer=shutil.which('pdftoppm')
assert renderer
command=[renderer,'-f','4','-l','4','-singlefile','-r','120','-png',str(path),str(out/'KIR93_page83')]
result=subprocess.run(command,capture_output=True)
(out/'render_stdout.log').write_bytes(result.stdout)
(out/'render_stderr.log').write_bytes(result.stderr)
record={'url':url,'http_status':status,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'render_command':command,'render_exit_code':result.returncode}
(out/'SOURCE_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
assert result.returncode==0
v3=out.parent/'v3_replay'
source=(v3/'actual_N_interval_evaluation_v3.py').read_bytes()
normalized=source.rstrip(b'\r\n')+b'\n'
record={'replayed_sha256':hashlib.sha256(source).hexdigest(),'single_terminal_newline_sha256':hashlib.sha256(normalized).hexdigest(),'submitted_artifact_sha256':'39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b','difference':'Extra terminal blank line in replay extraction; code unchanged.'}
assert record['single_terminal_newline_sha256']==record['submitted_artifact_sha256']
(v3/'NEWLINE_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
