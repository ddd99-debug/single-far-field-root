"""Six serial complete parameter observations for frozen candidate families."""
from pathlib import Path
import runpy,json
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
for k in range(11,17):
    print(json.dumps(dict(event='POINT_FAMILY_START',family=k)),flush=True)
    runpy.run_path(str(ROOT/f'results/c158/scripts/point_013_{k}.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')
