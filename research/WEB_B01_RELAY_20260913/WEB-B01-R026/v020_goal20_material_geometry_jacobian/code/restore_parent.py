#!/usr/bin/env python3
"""Verify and safely extract the exact retained round-6 archive."""
from pathlib import Path
import argparse,zipfile,hashlib,stat
ap=argparse.ArgumentParser();ap.add_argument('--archive',type=Path,required=True);ap.add_argument('--dest',type=Path,required=True);a=ap.parse_args()
expected='c2334ad8e5778b57d944f5cfff226c4602df14112de77b65acffebb704ee8798'
assert hashlib.sha256(a.archive.read_bytes()).hexdigest()==expected,'wrong parent bytes'
z=zipfile.ZipFile(a.archive);assert z.testzip() is None
cnt=0
for line in z.read('ARCHIVE_CHECKSUMS.sha256').decode().splitlines():
 if not line.strip():continue
 h,name=line.split(None,1);name=name.strip();assert hashlib.sha256(z.read(name)).hexdigest()==h;cnt+=1
assert cnt==164
for i in z.infolist():
 p=Path(i.filename);assert not p.is_absolute() and '..' not in p.parts
 assert not stat.S_ISLNK(i.external_attr>>16)
a.dest.mkdir(parents=True,exist_ok=False);z.extractall(a.dest)
print(a.dest/'WEB_B01_RELAY_20260913/WEB-B01-R026/v019_goal20_current_source_jacobian')
