import json
from pathlib import Path
from current_response import calibrate
out=Path(__file__).resolve().parent
rec=calibrate()
rec['repair']='Corrected geometric ratio for analytic sphere far-tail sequence from r²/((2n+1)(2n+3)) to r²/(2n+1)². Original binary64 diagnostic preserved in CALIBRATION.json. No endpoint continuous certificate uses that scalar.'
(out/'CALIBRATION_REPAIRED.json').write_text(json.dumps(rec,indent=2))
print(json.dumps(rec,indent=2))
