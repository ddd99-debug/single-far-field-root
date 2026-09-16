#!/usr/bin/env python3
"""Package the frozen round20 local checkpoint plus unmodified round19 ZIP."""
from pathlib import Path
import argparse,hashlib,zipfile
VERSION='WEB-B01-R026/v033_goal20_final_continuous_checkpoint'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def run(root,parent,out):
 v=root/VERSION
 assert v.is_dir() and parent.is_file()
 pairs=[]
 for p in sorted(v.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts and p.name!='CHECKSUMS.sha256':
   pairs.append((p,p.relative_to(v).as_posix()))
 (v/'CHECKSUMS.sha256').write_text(''.join(digest(p)+'  '+n+'\n' for p,n in pairs))
 core=['LATEST.json','HANDOFF.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd']
 (root/'CURRENT_CHECKSUMS.sha256').write_text(''.join(digest(root/n)+'  '+n+'\n' for n in core)+digest(v/'CHECKSUMS.sha256')+'  '+VERSION+'/CHECKSUMS.sha256\n')
 entries=[]
 for p in sorted(v.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts:
   entries.append((p,'WEB_B01_RELAY_20260913/'+p.relative_to(root).as_posix()))
 for n in core+['CURRENT_CHECKSUMS.sha256']:
  entries.append((root/n,'WEB_B01_RELAY_20260913/'+n))
 entries.append((parent,'parents/'+parent.name))
 side=parent.with_suffix('.zip.sha256')
 if side.exists():entries.append((side,'parents/'+side.name))
 names=[n for _,n in entries];assert len(names)==len(set(names))
 manifest=''.join(digest(p)+'  '+n+'\n' for p,n in entries)
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
  for p,n in entries:
   z.write(p,n,compress_type=zipfile.ZIP_STORED if p.suffix=='.zip' else zipfile.ZIP_DEFLATED)
  z.writestr('ARCHIVE_CHECKSUMS.sha256',manifest)
 out.with_suffix('.zip.sha256').write_text(digest(out)+'  '+out.name+'\n')
 print('PACKAGED',out.name,'FILES',len(entries)+1,'HASHES',len(entries),'BYTES',out.stat().st_size)
 print(out.with_suffix('.zip.sha256').read_text(),end='')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.root,a.parent,a.out)
