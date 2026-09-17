#!/usr/bin/env python3
"""Verify original round7/round6 ZIPs and recover to a NEW directory."""
from pathlib import Path
import argparse,zipfile,hashlib,json
ap=argparse.ArgumentParser();ap.add_argument('--archive',type=Path,required=True);ap.add_argument('--dest',type=Path,required=True);args=ap.parse_args()
if args.dest.exists():raise SystemExit('Destination must not already exist; use a new directory.')
expected7='9f06aed58821778e551874b80b39499a820f2a5cb585affde7b66fe05aa18c7f';expected6='c2334ad8e5778b57d944f5cfff226c4602df14112de77b65acffebb704ee8798'
def extract(p,out,expected):
 assert hashlib.sha256(p.read_bytes()).hexdigest()==expected
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  for line in z.read('ARCHIVE_CHECKSUMS.sha256').decode().splitlines():
   if not line.strip():continue
   hh,fn=line.split(None,1);fn=fn.strip().lstrip('*');assert hashlib.sha256(z.read(fn)).hexdigest()==hh,fn
  for x in z.infolist():
   dest=(out/x.filename).resolve();assert dest.is_relative_to(out.resolve())
   if not x.is_dir():dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(x))
extract(args.archive,args.dest/'round07',expected7)
a6=args.dest/'round07/archives/WEB_B01_GOAL20_ROUND06_CURRENT_SOURCE_JACOBIAN.zip';extract(a6,args.dest/'round06',expected6)
print(json.dumps({'r7':str(args.dest/'round07/WEB_B01_RELAY_20260913/WEB-B01-R026/v020_goal20_material_geometry_jacobian'),'r6':str(args.dest/'round06/WEB_B01_RELAY_20260913/WEB-B01-R026/v019_goal20_current_source_jacobian')},indent=2))
