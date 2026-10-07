"""Replay the low-residual float candidate using its exact binary input values."""
import json
from pathlib import Path
from highfreq import enclosure

out=Path(__file__).resolve().parent
d=json.loads((out/'highfreq_diagnostic.json').read_text())
trace=next(x for x in d['newton_traces'] if x['start'][0]==1200)['trace']
a,mu,re,im=trace[-1]
ar=a.as_integer_ratio(); mr=mu.as_integer_ratio()
answer={'float_diagnostic':{'a':a,'mu':mu,'real':re,'imag':im,'magnitude':abs(complex(re,im))},
        'exact_binary_input_enclosure':enclosure(f'{ar[0]}/{ar[1]}',mu_text=f'{mr[0]}/{mr[1]}'),
        'exact_display_decimal_input_enclosure':enclosure(str(a),mu_text=str(mu))}
print(json.dumps(answer,indent=2))
(out/'false_root_enclosure.json').write_text(json.dumps(answer,indent=2))
