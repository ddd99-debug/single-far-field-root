#!/usr/bin/env python3
"""Verify all ZIP bytes/manifest members. This is not mathematical validation."""
from pathlib import Path
import sys,zipfile,hashlib,json
p=Path(sys.argv[1])
with zipfile.ZipFile(p) as z:
 names=z.namelist()
 if len(names)!=len(set(names)):raise ValueError('duplicate names')
 if z.testzip() is not None:raise ValueError('CRC failure')
 checks=z.read('ARCHIVE_CHECKSUMS.sha256').decode().splitlines(); seen=set()
 for line in checks:
  if not line.strip():continue
  h,n=line.split(None,1);n=n.lstrip('*')
  if n in seen:raise ValueError('duplicate manifest entry')
  if hashlib.sha256(z.read(n)).hexdigest()!=h:raise ValueError('hash mismatch: '+n)
  seen.add(n)
 if seen!=set(names)-{'ARCHIVE_CHECKSUMS.sha256'}:raise ValueError('manifest not exhaustive')
print(json.dumps({'archive':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                  'members':len(names),'verified_hashes':len(seen),'CRC':'PASS','scope':'byte integrity only'},indent=2))
