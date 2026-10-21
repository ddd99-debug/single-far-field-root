"""Serial surface production for already frozen and audited C158 families."""
from pathlib import Path
import runpy,json,time
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013'
for k in [11, 13, 15]:
    print(json.dumps(dict(event='SURFACE_FAMILY_START',family=k)),flush=True)
    # This is a new complete evaluation; benchmark nodes are deliberately not reused.
    assert (O/f'IEEE_{k}.json').exists() and (O/f'ANALYTIC_{k}.json').exists()
    runpy.run_path(str(ROOT/f'results/c158/scripts/surface_013_{k}.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')
    print(json.dumps(dict(event='SURFACE_FAMILY_DONE',family=k)),flush=True)
