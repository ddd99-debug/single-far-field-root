"""Execute the already authorized same-stage early stop; no model/research call."""
import os,sys,time
from pathlib import Path
ops=Path('/home/ddd/src/Pharos/runtime/ops/20261012T143736Z')
os.chdir('/home/ddd/src/Pharos')
time.sleep(45)
os.execv(sys.executable,[sys.executable,str(ops/'stage_control.py'),'finish','authorized stage06 early content freeze: sole whole review terminal, no unused executable input'])
