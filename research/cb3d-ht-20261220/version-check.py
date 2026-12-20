"""Bind draft digests quoted inside author checks to actual sources.
Only reproduce a version after exact comparison with the historical digest.
This script does not interpret or execute any of the reconstructed text.
"""
from pathlib import Path
import hashlib
import json
import re
import sys

if not __debug__:
    sys.exit("Run without -O")
root=Path(__file__).resolve().parent
author=root/"author"

def content(k):
    return (author/k).read_bytes()

def h(b):
    return hashlib.sha256(b).hexdigest()

def lines(k):
    return content(k).splitlines(keepends=True)

references={
    "pressure-evidence":["tilted-integrated.md"],
    "stress-aperture-kernel":["aperture.md","polar.md"],
    "stress-caps-pressure":["directed-caps.md"],
    "stress-caps-sector":["directed-caps.md"],
    "stress-cost":["cost.md"],
    "stress-edge":["superseded/edge.md","superseded/edge-identity.py","edge.md","edge-identity.py","edge-identity.py"],
    "stress-holonomic-formal":["holonomic.md","holonomic.md"],
    "stress-jet":["jet-controls.md","spectrum.md"],
    "stress-limit-annuli":["directed-limit.md"],
    "stress-tail-kernel":["directed-tail.md"],
    "stress-tail-pressure":["directed-tail.md"],
    "stress-waist-spectrum":["waist.md"],
}
x=lines("edge.md")
y=lines("superseded/edge.md")
a=lines("edge-identity.py")
b=lines("superseded/edge-identity.py")
z=lines("cost.md")
rebuild={
    "edge.md": b"".join(x[:2]+[y[2]]+x[3:]),
    "edge-identity.py": b"".join(a[:9]+b[9:11]+a[12:]),
    "cost.md": b"".join(z[:2]+z[4:]),
    "directed-limit.md":b"\n".join(content("directed-limit.md").splitlines()[92:131])+b"\n",
}
matches=[]
for p in sorted(author.glob("*.md")):
    stated=re.findall(r"[0-9a-f]{64}",p.read_text("utf8"))
    keys=references.get(p.stem,[])
    assert len(stated)==len(keys),p
    for ref,name in zip(stated,keys):
        final=h(content(name))
        if final==ref:
            kind="file"
        elif name in rebuild:
            assert h(rebuild[name])==ref
            kind="excerpt" if name=="directed-limit.md" else "prior_reproducible"
        else:
            assert name in ("holonomic.md","directed-tail.md","directed-caps.md")
            kind="prior_digest_only"
        matches.append(dict(quoted_by=p.name,subject=name,kind=kind,quoted_sha256=ref,package_sha256=final))
assert {k for k in rebuild if any(r["quoted_sha256"]==h(rebuild[k]) for r in matches)}==set(rebuild)
record=root/"versions.json"
if __name__=="__main__":
    if record.is_file():
        assert json.loads(record.read_bytes())==matches
    if "--recover" in sys.argv:
        where=Path(sys.argv[sys.argv.index("--recover")+1]).resolve()
        assert root!=where and root not in where.parents
        where.mkdir(parents=True,exist_ok=False)
        for k,data in rebuild.items():
            dst=where/(k if k!="directed-limit.md" else "directed-limit-93-131.txt")
            with dst.open("xb") as f:
                f.write(data)
    print(json.dumps(matches,indent=2))
