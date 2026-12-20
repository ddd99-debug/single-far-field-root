"""Match the archived inputs to a local checkout of the specified frozen Git commit.
    python -I checks/frozen.py /path/to/single-far-field-root
This is optional. No credentials or network are needed in a complete checkout.
The script never fetches or writes to Git. Run without -O.
"""
from pathlib import Path
import csv
import os
import hashlib
import subprocess
import sys
root=Path(__file__).resolve().parents[1]
commit="f63a293f472ad1c4963507a25e6a9eba965708c6"
if not __debug__ or len(sys.argv)!=2:
    sys.exit("Use python -I checks/frozen.py REPOSITORY")
repo=Path(sys.argv[1]).resolve(strict=True)
def git(*args):
    return subprocess.run(["git","--no-replace-objects","-C",str(repo),*args],
             stdout=subprocess.PIPE,check=True,
             env={**os.environ,"GIT_NO_LAZY_FETCH":"1","GIT_TERMINAL_PROMPT":"0"}).stdout
assert git("rev-parse","--verify",commit+"^{commit}").decode().strip()==commit
with (root/"sources.tsv").open(encoding="utf8",newline="") as handle:
    sources=list(csv.DictReader(handle,delimiter="\t",quoting=csv.QUOTE_NONE))
supplement="research/cb3d-ht-20261220/author/pressure-ball.md"
paths=sorted({r["git_path"] for r in sources}|{supplement,"map.md","map-index.tsv"})
# Read blobs directly, bypassing working-tree filters and CRLF conversions.
blobs={path:git("cat-file","blob",commit+":"+path) for path in paths}
manifest={}
for row in sources:
    source=blobs[row["git_path"]]
    if row["line"]:
        line=int(row["line"])
        assert line>0
        source=source.splitlines()[line-1]+b"\n"
    assert source==(root/"baseline"/row["alias"]).read_bytes(),row["alias"]
    assert hashlib.sha256(source).hexdigest()==row["sha256"],row["alias"]
    assert len(source)==int(row["bytes"])
    key=row["git_path"],row["line"]
    manifest.setdefault(key,set()).add(row["alias"])
assert blobs[supplement]==(root/"supplement/hm-mirror/pressure-ball.md").read_bytes()
index=blobs["map-index.tsv"].splitlines()
rows=(root/"baseline-index.tsv").read_bytes().splitlines()
assert rows[0]==index[0]
index_set=set(index)
for row in rows[1:]:assert row in index_set,row[:100]
for name in ("map.md","map-index.tsv"):
    print("parent",name,hashlib.sha256(blobs[name]).hexdigest())
print("frozen",commit,"blobs",len(blobs),"source records",len(sources),
      "ledger lines",sum(bool(r["line"]) for r in sources),"supplement",1,"index rows",len(rows)-1)
