#!/usr/bin/env python3
"""Verify final checkpoint bytes, CRC, unique safe names and full checksum coverage."""
import hashlib,sys,zipfile
from pathlib import PurePosixPath

def digest(stream):
 h=hashlib.sha256()
 for b in iter(lambda:stream.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def main(path):
 with zipfile.ZipFile(path) as z:
  names=z.namelist()
  assert len(names)==len(set(names)), 'duplicate archive paths'
  assert all(not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts for n in names), 'unsafe path'
  assert z.testzip() is None, 'CRC failure'
  lines=z.read('ARCHIVE_CHECKSUMS.sha256').decode().splitlines()
  entries={}
  for line in lines:
   if not line.strip():continue
   h,n=line.split('  ',1); assert n not in entries
   entries[n]=h
  assert set(entries)==set(names)-{'ARCHIVE_CHECKSUMS.sha256'},'incomplete coverage'
  for n,h in entries.items():
   with z.open(n) as f:assert digest(f)==h,n
  print('CRC=PASS UNIQUE_NAMES=PASS FULL_COVERAGE=PASS')
  print('FILES='+str(len(names))+' CHECKSUMS='+str(len(entries)))
 print('Integrity checks are not mathematical or independent audit acceptance.')
if __name__=='__main__':
 if len(sys.argv)!=2:raise SystemExit('usage: verify_archive.py ARCHIVE.zip')
 main(sys.argv[1])
