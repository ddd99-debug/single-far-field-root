from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

here=Path(__file__).resolve().parent
base=here.parent
pairs=[
 ('complex_second_order_asymptotic_attack/ACTUAL_PRODUCT_REDUCTION.md','AUTHOR_ACTUAL_PRODUCT_REDUCTION.md','ede7e573595460f18fc09f473674c2b3002508893148f194d318497b39731204'),
 ('shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md','AUTHOR_HIGHER_ORDER_ASYMPTOTIC_NOTE.md','ed4ba69fbf8310c9e72f148ab9d30196550d3129d6bf2283bbc4a6b2a863a2b3'),
 ('shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md','DEPENDENCY_COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md','7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11'),
]
records=[]
for source,snapshot,expected in pairs:
 data=(base/source).read_bytes()
 actual=sha256(data).hexdigest()
 assert actual==expected,(source,actual,expected)
 destination=here/snapshot
 assert not destination.exists(),str(destination)
 destination.write_bytes(data)
 records.append({'source':str(base/source),'snapshot':snapshot,'sha256':actual,'bytes':len(data)})
(here/'INPUT_SNAPSHOTS.json').write_text(json.dumps({'recorded_utc':datetime.now(timezone.utc).isoformat(),'inputs':records},indent=2)+'\n',encoding='utf-8')
print(json.dumps(records,indent=2))
