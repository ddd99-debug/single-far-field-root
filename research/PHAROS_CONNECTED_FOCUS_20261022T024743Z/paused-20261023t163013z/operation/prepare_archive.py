from pathlib import Path
import json,subprocess,hashlib,gzip,posixpath,urllib.parse,re,datetime,time,shutil,sys
CONTROL=Path(__file__).parent
c=json.loads((CONTROL/'ARCHIVE_CONFIG.json').read_text());label=c['label'];w=Path(c['worktree']);dest=w/c['prefix']/label
pause=json.loads((CONTROL/'ALL_PHAROS_PAUSED.json').read_text());assert pause['all_local_pharos_research_stopped']
m=json.loads((dest/'MANIFEST.json').read_text());assert not m['unstable_sources']
py='/home/ddd/src/Pharos/runtime/venv/bin/python'
subprocess.run([py,'-B',str(CONTROL/'build_snapshot_view.py'),label],check=True)
entries=m['entries']

def rel_link(e,out):return urllib.parse.quote(posixpath.relpath(e['repository_path'],out.parent.relative_to(w).as_posix()),safe='/._-')
for project,tag in [('cb-uniqueness-20261010t153933z','3d'),('sff2d-connected','2d')]:
 pref='projects/'+project+'/'
 es=[e for e in entries if e['logical_path'].startswith(pref)]
 out=dest/'browse'/tag/'README.md'
 text=out.read_text().replace('最近 main 报告','此前 main 报告（历史记录）')
 extra=['','## 本次暂停时的最新记录','']
 latest=[]
 for stem,title in [('checkpoints/','最新完整研究检查点'),('activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PROGRESS_','当前长期任务进度'),('activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/CONTROL_','最新主控记录')]:
  group=[e for e in es if e['logical_path'].startswith(pref+stem) and e['logical_path'].endswith('.md')]
  if group:latest.append((title,max(group,key=lambda e:e.get('source_mtime_ns',0))))
 for name,title in [('materials/pause-upload-20261024/ALL_PHAROS_PAUSED.json','本次暂停回执'),('C001_C151_READ_COVERAGE.md','Rethlas C001–C151 阅读范围账本')]:
  e=next((e for e in es if e['logical_path']==pref+name),None)
  if e:latest.append((title,e))
 extra.extend('- ['+title+']('+rel_link(e,out)+')' for title,e in latest)
 out.write_text(text+'\n'.join(extra)+'\n')
(dest/'ALL_PHAROS_PAUSED.json').write_text(json.dumps(pause,ensure_ascii=False,indent=2)+'\n')
shutil.copy2(CONTROL/'build_snapshot_view.py',dest/'build_snapshot_view.py')
shutil.copy2(Path(__file__),dest/'prepare_archive.py')
readme=(dest/'README.md').read_text();readme=readme.replace('# Pharos 全部公开研究成果快照','# Pharos 全部公开研究成果快照\n\n本次按用户指令先暂停全部研究，再生成快照。暂停确认：'+pause['at_hong_kong']+'。\n\n- [全部任务暂停执行回执](ALL_PHAROS_PAUSED.json)')
(dest/'README.md').write_text(readme)
# Check every generated browser link, including reused fixed paths in older snapshots.
checked=0
for f in [dest/'README.md',*(dest/'browse').rglob('*.md')]:
 for raw in re.findall(r'\]\(([^\n)]+)\)',f.read_text()):
  ref=raw.strip('<>');u=urllib.parse.urlsplit(ref)
  if u.scheme or ref.startswith('#'):continue
  q=(f.parent/urllib.parse.unquote(u.path)).resolve()
  assert q.is_relative_to(w.resolve()) and q.exists(),(str(f),ref)
  checked+=1
(CONTROL/'BROWSER_LINK_CHECK.json').write_text(json.dumps({'all_generated_links_resolve':True,'checked_links':checked},indent=2))
files=sorted(f for f in dest.rglob('*') if f.is_file() and f!=dest/'CHECKSUMS.sha256')
(dest/'CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(dest).as_posix()+'\n' for f in files))
print('ARCHIVE_BROWSER_READY',checked,'links',flush=True)
restore=Path(c['ops'])/('restored-'+label)
started=time.monotonic();z=subprocess.run([py,'-B',str(dest/'restore.py'),str(w),str(dest/'MANIFEST.json'),str(restore)],capture_output=True,text=True)
rec={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'returncode':z.returncode,'stdout':z.stdout,'stderr':z.stderr[-2500:],'restored_directory':str(restore),'manifest':str(dest/'MANIFEST.json'),'elapsed_seconds':round(time.monotonic()-started,2),'all_generated_links_checked':checked}
(CONTROL/'FINAL_RESTORE_CHECK.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print('FULL_RESTORE_CHECK',json.dumps(rec,ensure_ascii=False),flush=True)
assert z.returncode==0
print('READY_TO_PUBLISH',label,flush=True)