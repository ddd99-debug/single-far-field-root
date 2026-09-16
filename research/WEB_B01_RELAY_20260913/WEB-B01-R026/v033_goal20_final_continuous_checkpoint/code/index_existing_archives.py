#!/usr/bin/env python3
"""Check existing campaign archive bytes, including renamed nested parent members."""
from pathlib import Path
import argparse,hashlib,zipfile,json,re

def digest(f):
 h=hashlib.sha256()
 for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def run(directory,out):
 archives={}
 for a in directory.glob('WEB_B01_GOAL20_ROUND??_*.zip'):
  r=int(re.search(r'ROUND(\d\d)',a.name).group(1))
  if r>=20:continue
  if r in archives:raise ValueError('ambiguous round '+str(r))
  with a.open('rb') as f:h=digest(f)
  assert h==a.with_suffix('.zip.sha256').read_text().split()[0],a.name
  archives[r]={'round':r,'file':a.name,'size':a.stat().st_size,'sha256':h,'matches_supplied_sidecar':True}
 assert set(archives)==set(range(1,20))
 bysha={v['sha256']:v for v in archives.values()};sizes={v['size'] for v in archives.values()};edges=[]
 for r,d in sorted(archives.items()):
  with zipfile.ZipFile(directory/d['file']) as z:
   found=[]
   for n in z.infolist():
    if n.filename.endswith('.zip') and n.file_size in sizes:
     with z.open(n) as f:h=digest(f)
     if h in bysha:
      par=bysha[h];edges.append({'container':d['file'],'member':n.filename,'parent_round':par['round'],'sha256':h,'byte_identical':True});found.append(par['round'])
   if r>1:assert r-1 in found,('missing parent bytes',r)
 index={'scope':'All19 outer archive hashes match supplied sidecars; every immediate parent ZIP matches original bytes by SHA, including renamed nested members. Integrity only, not mathematical audit.','archives':[archives[r] for r in sorted(archives)],'nested_parent_edges':edges,'all_rounds_01_to_19_present':True,'all_immediate_parent_bytes_retained':True,'historical_pre_campaign_missing_items_not_reconstructed':True}
 out.mkdir(parents=True,exist_ok=True);(out/'CAMPAIGN_ARCHIVE_INDEX.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
 print('EXISTING_ARCHIVES='+str(len(archives))+' VERIFIED_PARENT_EDGES='+str(len(edges)))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--directory',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.directory,a.out)
