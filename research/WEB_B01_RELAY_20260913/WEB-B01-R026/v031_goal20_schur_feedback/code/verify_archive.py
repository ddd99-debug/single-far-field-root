#!/usr/bin/env python3
from pathlib import Path
import hashlib,zipfile,sys,json
p=Path(sys.argv[1])
with zipfile.ZipFile(p) as z:
    if z.testzip() is not None: raise RuntimeError('CRC failure')
    lines=z.read('ARCHIVE_CHECKSUMS.sha256').decode().splitlines()
    for line in lines:
        expected,name=line.split('  ',1)
        if hashlib.sha256(z.read(name)).hexdigest()!=expected: raise RuntimeError(name)
print(json.dumps({'archive':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'CRC':'PASS','manifest_entries':len(lines),'all_hashes':'PASS'}))
