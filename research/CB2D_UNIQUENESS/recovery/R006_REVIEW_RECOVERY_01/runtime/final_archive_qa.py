from pathlib import Path
import json,re,hashlib,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];D=ROOT/'delivery'
prefix=ROOT.relative_to(REPO).as_posix()+'/'
changed=subprocess.check_output(['git','diff','--name-only','f2dca3b52dd6849c7c80390443edceaec896e717','HEAD'],cwd=REPO).decode().splitlines()
assert changed and all(p.startswith(prefix) for p in changed)
links=[]
for rel in ['delivery/REPORT.md','delivery/READING_ORDER.md']:
 p=ROOT/rel
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  if target.startswith(('https:','http:','#')):continue
  q=(p.parent/target).resolve();assert q.is_file(),(rel,target)
  links.append({'file':rel,'target':target,'exists':True})
frozen=[]
for folder,name in [('frozen_author','AUTHOR_PACKET_MANIFEST.json'),('frozen_checker','CHECKER_PACKET_MANIFEST.json'),('final_author_response','RESPONSE_PACKET_MANIFEST.json')]:
 base=ROOT/'reviews'/folder;m=json.loads((base/name).read_text(encoding='utf-8'))
 for e in m['files']:
  h=hashlib.sha256((base/e['file']).read_bytes()).hexdigest();assert h==e['sha256']
  frozen.append({'file':(base/e['file']).relative_to(ROOT).as_posix(),'sha256':h,'equal':True})
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO).decode().strip(),'changed_paths_since_fixed_baseline':len(changed),'all_changes_inside_recovery':True,'report_links':links,'frozen_files':frozen,'scope':'Artifact provenance, path isolation and links only. This is not a new independent mathematical review.'}
(D/'FINAL_ARCHIVE_QA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'changed_paths':len(changed),'links':len(links),'frozen_files':len(frozen),'all_passed':True}))
