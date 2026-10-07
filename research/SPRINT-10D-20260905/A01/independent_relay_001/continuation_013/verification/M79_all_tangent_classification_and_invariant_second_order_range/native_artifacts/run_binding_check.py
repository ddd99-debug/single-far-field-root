from pathlib import Path
import subprocess
import json
import sys

root=Path(__file__).resolve().parent
records=[]
for name,expected in [('check_statement_binding_v1.py',1),('check_statement_binding.py',0)]:
    command=[sys.executable,'-B',str(root/name)]
    result=subprocess.run(command,capture_output=True)
    (root/(name+'.stdout.txt')).write_bytes(result.stdout)
    (root/(name+'.stderr.txt')).write_bytes(result.stderr)
    records.append({'command':command,'exit_code':result.returncode,'purpose':'Preserve initial delimiter-parser failure' if expected else 'Final exact statement amendment check'})
    assert result.returncode==expected
(root/'BINDING_CHECK_RUNS.json').write_text(json.dumps(records,indent=2)+'\n')
print((root/'STATEMENT_BINDING_CHECK.json').read_text())
