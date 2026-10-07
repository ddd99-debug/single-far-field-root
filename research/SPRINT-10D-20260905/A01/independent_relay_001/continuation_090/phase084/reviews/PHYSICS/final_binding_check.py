"""Independent final input binding check. All paths stay inside C090."""
from pathlib import Path
import hashlib
import json
base=Path(__file__).resolve().parents[2]
owner=Path(__file__).resolve().parent
assert base.name=="continuation_090" and owner.name=="PHYSICS"
def read(rel):
    p=(base/rel).resolve()
    assert p.is_relative_to(base)
    return p.read_bytes()
expected={
 "SUBMITTED_STATEMENT_REQ1.md":"61e903e4884af125597a85ac680e3df560e716b2a5f7891143625d236032447b",
 "SUBMITTED_PROOF_REQ1.md":"558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db",
 "req1.json":"fa23d4c8391c5f0e27354c393d9ca242912d43adb08f7d577ed7735bba889924"
}
actual={name:hashlib.sha256(read(name)).hexdigest() for name in expected}
assert actual==expected
old=read("prepared_versions/v1/SUBMITTED_PROOF_REQ1.md")
new=read("SUBMITTED_PROOF_REQ1.md")
assert hashlib.sha256(old).hexdigest()=="370820706f64120db57fd75afd6ae13ad6edd7b76d45b66e8b87fce8c9abe3e1"
needle="∇_Γv=Wτ".encode()
replacement="∇_Γv=(D_Γν)τ".encode()
assert old.count(needle)==1
assert new==old.replace(needle,replacement)
req=json.loads(read("req1.json").decode("utf-8-sig"))
print(json.dumps({
 "status":"EXACT_FINAL_INPUT_BINDING_PASS",
 "hashes":actual,
 "final_proof_bytes":len(new),
 "predecessor_bytes":len(old),
 "only_proof_change":"one exact Weingarten notation replacement",
 "request_keys":sorted(req.keys()),
 "limits":"Request hash checked; field text comparison follows if expected fields are exposed."
},indent=2))
for name in ("statement","proof"):
    if name in req:
        expected_text=read("SUBMITTED_"+name.upper()+"_REQ1.md").decode("utf-8-sig")
        assert req[name]==expected_text, name+" request text mismatch"
        print(name+"_request_text_equal=True")

