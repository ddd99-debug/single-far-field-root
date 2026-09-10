"""Decode a complete supplied source appendix to a new file; never execute it."""
from pathlib import Path
import argparse,base64,hashlib,json

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--base64',type=Path,required=True)
ap.add_argument('--destination',type=Path,required=True)
args=ap.parse_args()
# Only ASCII whitespace is permitted around canonical base64 characters.
text=args.base64.read_bytes().decode('ascii')
compact=''.join(text.split())
raw=base64.b64decode(compact,validate=True)
expected='6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94'
assert len(raw)==8666 and hashlib.sha256(raw).hexdigest()==expected
assert base64.b64encode(raw).decode('ascii')==compact
out=args.destination.resolve()
assert not out.exists(), 'Preserve existing files; destination must be new'
assert out.name=='certify_blocks.py', 'Use the original source filename'
out.parent.mkdir(parents=True,exist_ok=True)
# Exclusive binary creation preserves the lone CRLF and every original byte.
with out.open('xb') as f:
    f.write(raw)
assert out.read_bytes()==raw
print(json.dumps({'decoded_bytes':len(raw),'sha256':expected,'destination':str(out),'source_executed':False},indent=2))
