from pathlib import Path
import json,hashlib
base=Path(__file__).resolve().parent
old=(base/'sphere_exact.py').read_text(encoding='utf-8')
old_comment='# b2=-y2(3)=2cos(3)/9+sin(3)/3; b3=-y3(3)=cos(3)/27+4sin(3)/9.'
assert old_comment in old
new=old.replace(old_comment,'# b2=-y2(3)=-2cos(3)/9+sin(3)/3; b3=-y3(3)=-13cos(3)/27+2sin(3)/9.').replace("sphere_exact_raw.json","sphere_exact_v2_raw.json")
target=base/'sphere_exact_v2.py'
assert not target.exists()
target.write_text(new,encoding='utf-8')
print(json.dumps({'preserved_v1':True,'change':'Corrected explanatory b2,b3 comment only; arithmetic unchanged; distinct output filename','v2_sha256':hashlib.sha256(target.read_bytes()).hexdigest()}))
