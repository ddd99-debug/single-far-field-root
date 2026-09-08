from pathlib import Path
import hashlib, json, shutil, subprocess

base = Path(__file__).resolve().parent / 'primary_sources'
pdf = base / 'KIR93.pdf'
commands = [
    [shutil.which('pdfinfo'), str(pdf)],
    [shutil.which('pdftotext'), '-layout', '-f', '3', '-l', '9', str(pdf), str(base/'kirsch_pages_82_88.txt')],
]
for page in (4,7,8):
    commands.append([shutil.which('pdftoppm'), '-f', str(page), '-singlefile', '-scale-to', '1600', '-png', str(pdf), str(base/f'kirsch_page_{page+79}')])
runs=[]
for i, command in enumerate(commands):
    result = subprocess.run(command, capture_output=True)
    (base/f'poppler_{i}_stdout.log').write_bytes(result.stdout)
    (base/f'poppler_{i}_stderr.log').write_bytes(result.stderr)
    runs.append({'command':command, 'exit_code':result.returncode})
info={'url':'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf',
      'pdf_bytes':pdf.stat().st_size, 'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
      'prior_attempt':'inspect_primary.py retrieved PDF successfully but no PDF Python package was present in the authorized interpreter; it exited 1. Existing Poppler used without installation.',
      'runs':runs}
(base/'access_log.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf-8')
print(json.dumps(info,indent=2))
assert all(run['exit_code']==0 for run in runs)
