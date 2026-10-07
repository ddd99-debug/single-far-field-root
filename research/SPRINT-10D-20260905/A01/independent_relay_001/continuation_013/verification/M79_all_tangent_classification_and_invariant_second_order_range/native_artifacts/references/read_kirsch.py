"""Fetch and render the identified mathematical primary source; existing tools only."""
from pathlib import Path
import urllib.request, subprocess, hashlib, json, shutil

root = Path(__file__).resolve().parent
url = 'https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf'
dest = root / 'KIR93.pdf'
if dest.exists():
    raise FileExistsError(dest)
with urllib.request.urlopen(url, timeout=30) as response:
    data = response.read()
dest.write_bytes(data)
assert data.startswith(b'%PDF')
command = [shutil.which('pdftoppm'), '-f', '3', '-l', '8', '-r', '105', '-png', str(dest), str(root / 'kirsch')]
cp = subprocess.run(command, capture_output=True)
(root / 'render.stdout.txt').write_bytes(cp.stdout)
(root / 'render.stderr.txt').write_bytes(cp.stderr)
report = {'url':url, 'bytes':len(data), 'sha256':hashlib.sha256(data).hexdigest(), 'command':command, 'exit_code':cp.returncode, 'pages_rendered':'PDF indices 2..7, printed pp.82..87'}
(root / 'SOURCE_BINDING.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
assert cp.returncode == 0
