#!/usr/bin/env python3
from pathlib import Path
import argparse,hashlib,zipfile,json
ap=argparse.ArgumentParser();ap.add_argument('--archive',type=Path,required=True);ap.add_argument('--dest',type=Path,required=True);args=ap.parse_args()
if args.dest.exists():raise SystemExit('Use a new destination; existing files will not be overwritten.')
EXPECTED='a7a535bc4db2f2f7242b0bbc95b0d2e71649b9006f9b430b20eee3702b192fe8'
def extract(p,out,expected=None):
 if expected and hashlib.sha256(p.read_bytes()).hexdigest()!=expected:raise RuntimeError('Archive SHA mismatch')
 with zipfile.ZipFile(p) as z:
  if z.testzip() is not None:raise RuntimeError('ZIP CRC failed')
  manifest=z.read('ARCHIVE_CHECKSUMS.sha256').decode()
  for line in manifest.splitlines():
   if not line.strip():continue
   hh,fn=line.split(None,1);fn=fn.strip().lstrip('*')
   if hashlib.sha256(z.read(fn)).hexdigest()!=hh:raise RuntimeError('Manifest mismatch: '+fn)
  for member in z.infolist():
   q=(out/member.filename).resolve()
   if not q.is_relative_to(out.resolve()):raise RuntimeError('Unsafe ZIP path')
   if not member.is_dir():q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(z.read(member))
extract(args.archive,args.dest/'r8',EXPECTED)
extract(args.dest/'r8/archives/WEB_B01_GOAL20_ROUND07_MATERIAL_GEOMETRY_JACOBIAN.zip',args.dest/'r7')
extract(args.dest/'r7/archives/WEB_B01_GOAL20_ROUND06_CURRENT_SOURCE_JACOBIAN.zip',args.dest/'r6')
b='WEB_B01_RELAY_20260913/WEB-B01-R026/'
paths={'r8':str((args.dest/'r8'/b/'v021_goal20_joint_material_step').resolve()),'r7':str((args.dest/'r7'/b/'v020_goal20_material_geometry_jacobian').resolve()),'r6':str((args.dest/'r6'/b/'v019_goal20_current_source_jacobian').resolve())}
(args.dest/'paths.json').write_text(json.dumps(paths,indent=2));print(json.dumps(paths,indent=2))
