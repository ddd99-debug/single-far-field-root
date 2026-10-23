from pathlib import Path
import json,datetime,hashlib,base64,importlib.util,posixpath,re,urllib.parse,time
CONTROL=Path(__file__).parent;c=json.loads((CONTROL/'ARCHIVE_CONFIG.json').read_text())
spec=importlib.util.spec_from_file_location('a',CONTROL/'archive_pharos.py');a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
w=Path(c['worktree']);d=w/c['prefix'];label=json.loads((CONTROL/'FINAL_LABEL.json').read_text())['label']
initial=json.loads((CONTROL/(c['label'].upper()+'_PUBLISHED.json')).read_text())
last=json.loads((CONTROL/(label.upper()+'_PUBLISHED.json')).read_text())
paused=json.loads((CONTROL/'ALL_PHAROS_PAUSED.json').read_text());assert paused['all_local_pharos_research_stopped'] and paused['both_native_goals_paused']
restored=json.loads((CONTROL/'FINAL_RESTORE_CHECK.json').read_text());assert restored['returncode']==0
m=json.loads((w/last['relative_path']/'MANIFEST.json').read_text());stats=json.loads((w/last['relative_path']/'BROWSE_STATS.json').read_text())
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def run(args,timeout=180):return a.run(args,cwd=w,timeout=timeout)
def dump(path,j):path.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
latest={'recorded_at_utc':now(),'snapshot':label,'relative_path':last['relative_path'],'manifest':last['relative_path']+'/MANIFEST.json','previous_archive_commit':c['previous_commit'],'snapshot_manifest_at_utc':m['created_at'],'logical_files':m['logical_files'],'logical_bytes':m['logical_bytes'],'project_stats':stats['projects'],'all_pharos_research_paused':True,'original_targets_open':True}
dump(d/'LATEST.json',latest);dump(d/'ALL_PHAROS_PAUSED.json',paused)
dump(d/'ARCHIVE_UPDATE_STATUS.json',{'recorded_at_utc':now(),'verdict':'CHECKPOINT','initial_live_upload_verified':initial,'final_paused_snapshot_verified':last,'full_final_reconstruction':restored,'pause':paused,'scope':'All public research from both current Pharos projects; credentials and private actor data remain local.','native_research_deleted':False,'pause_recheck':json.loads((CONTROL/'PAUSE_RECHECK.json').read_text()),'snapshot_scope_audit':json.loads((CONTROL/'SCOPE_AUDIT.json').read_text())})
dump(d/'THREE_DIMENSIONAL_STATE.json',next(x for x in paused['projects'] if x['project'].startswith('cb-')))
dump(d/'TWO_DIMENSIONAL_PAUSE.json',next(x for x in paused['projects'] if x['project']=='sff2d-connected'))
(d/'NEXT_REVIEW.md').write_text('# 研究已由用户暂停\n\n当前没有继续执行的研究复盘或新派工。二维、三维原生 Goal 均为 paused，研究角色、main、审核/索引/监控服务和 keeper 已停止。恢复须用户新的明确指令。历史复盘和数学止损合同完整保存在最新快照的原生文件中。\n')
(d/'README.md').write_text('''# Pharos 二维、三维全部研究成果

最新完整成果与最终暂停状态已保存。原题仍未完成，归档为 CHECKPOINT，不提升任何候选或被拒稿的证明状态。

- [最新完整快照]('''+label+'''/README.md)
- [三维成果入口]('''+label+'''/browse/3d/README.md)：已接受事实、完整证明、候选、审核和失败记录
- [二维成果入口]('''+label+'''/browse/2d/README.md)：全部保留成果及暂停交接
- [最新完整逐文件清单]('''+label+'''/MANIFEST.json)
- [暂停执行回执](ALL_PHAROS_PAUSED.json)
- [上传、完整恢复及远端核对记录](ARCHIVE_UPDATE_STATUS.json)
- [最新快照定位与统计](LATEST.json)

二维、三维已按用户指令全部暂停。原生 Goal 为 paused，main、工人、助手、审核/索引/监控服务以及后台 keeper 均已停止；完整本机研究与私有运行资料保留。恢复研究须用户后续明确指令。

完整逻辑视图包含所有已接受证明、候选和中断稿、被拒审核、路线、main/工人报告、公开日志、计算、文献和 Rethlas 来源。小文本可直接浏览；大文件无损 gzip 保存，restore.py 可按当前 MANIFEST.json 恢复所有公开文件并核对 SHA-256。未变化文件引用先前快照的固定内容路径。

历史快照保留：[baseline](baseline/README.md)、[handoff](handoff/README.md)、[本次在线增量]('''+c['label']+'''/README.md)。旧记录中的 main+2、高强度运行及旧复盘时间均是当时历史状态，当前以本页暂停回执为准。

账号凭据、私有 actor homes/local memory 和可重建缓存保留在本机；公开缓存/日志若含凭据形态内容，仅上传副本脱敏，并保留原始及脱敏哈希。没有删除本机研究成果，也没有改动 canonical Rethlas 数学控制状态。
''')
names=['README.md','LATEST.json','ALL_PHAROS_PAUSED.json','ARCHIVE_UPDATE_STATUS.json','THREE_DIMENSIONAL_STATE.json','TWO_DIMENSIONAL_PAUSE.json','NEXT_REVIEW.md']
rootfiles=sorted(x for x in d.iterdir() if x.is_file() and x.name!='INDEX_CHECKSUMS.sha256')
(d/'INDEX_CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.name+'\n' for x in rootfiles));names.append('INDEX_CHECKSUMS.sha256')
assert not run(['git','diff','--cached','--name-only']).strip()
run(['git','add','--force','--',*[(d/n).relative_to(w).as_posix() for n in names]])
staged=[x.decode() for x in run(['git','diff','--cached','--name-only','-z']).split(b'\0') if x];assert set(staged)=={(d/n).relative_to(w).as_posix() for n in names}
run(['git','commit','-m','Update complete Pharos results and verified pause index [skip ci]'])
commit=run(['git','rev-parse','HEAD']).decode().strip()
for attempt in range(3):
 try:run(['git','-c','http.version=HTTP/1.1','push','origin','HEAD:refs/heads/'+c['branch']],timeout=240);break
 except Exception:
  ref=json.loads(run(['gh','api','repos/'+a.REPOSITORY+'/git/ref/heads/'+c['branch']]))
  if ref['object']['sha']==commit:break
  if attempt==2:raise
  time.sleep(2)
remote=json.loads(run(['gh','api','repos/'+a.REPOSITORY+'/git/ref/heads/'+c['branch']]))
assert remote['object']['sha']==commit
actual=a.github_tree_blobs(run(['git','rev-parse',commit+':'+c['prefix']]).decode().strip())
expected={}
for row in run(['git','ls-tree','-rlz',commit,'--',c['prefix']]).split(b'\0'):
 if row:
  meta,path=row.split(b'\t',1);mode,typ,obj,size=meta.decode().split()
  if typ=='blob':expected[path.decode()[len(c['prefix'])+1:]]=(obj,int(size))
assert expected==actual
changes=run(['git','-c','core.quotepath=false','diff','--name-status',c['previous_commit'],commit]).decode().splitlines()
assert all(row.split('\t')[0] in {'A','M'} and row.split('\t')[-1].startswith(c['prefix']+'/') for row in changes)
for n in names:
 p=(d/n).relative_to(w).as_posix();blob=run(['git','rev-parse',commit+':'+p]).decode().strip()
 b=(d/n).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==blob
 j=json.loads(run(['gh','api','repos/'+a.REPOSITORY+'/git/blobs/'+blob]))
 assert base64.b64decode(j['content'])==b
links_checked=0
for file in (w/last['relative_path']/'browse').rglob('*.md'):
 for href in re.findall(r'\]\(([^)]+)\)',file.read_text()):
  if '://' in href or href.startswith('#'):continue
  target=posixpath.normpath(posixpath.join(file.parent.relative_to(w).as_posix(),urllib.parse.unquote(href)))
  assert target.startswith(c['prefix']+'/') and target[len(c['prefix'])+1:] in actual,(str(file),href)
  links_checked+=1
receipt={'completed_at_utc':now(),'commit':commit,'branch':c['branch'],'archive_path':c['prefix'],'url':'https://github.com/'+a.REPOSITORY+'/tree/'+commit+'/'+c['prefix'],'latest_snapshot_path':last['relative_path'],'three_dimensional_url':'https://github.com/'+a.REPOSITORY+'/tree/'+commit+'/'+last['relative_path']+'/browse/3d','two_dimensional_url':'https://github.com/'+a.REPOSITORY+'/tree/'+commit+'/'+last['relative_path']+'/browse/2d','logical_files':m['logical_files'],'logical_bytes':m['logical_bytes'],'accepted_fact_counts':{k:v['accepted_facts'] for k,v in stats['projects'].items()},'all_archive_paths_blob_ids_sizes_equal':True,'remote_index_bytes_equal':True,'full_final_restore_verified':True,'all_generated_browse_links_verified':links_checked,'all_pharos_paused':True,'changes_confined_to_archive_prefix':True,'native_research_files_preserved':True,'local_reconstruction':restored}
dump(CONTROL/'FINAL_UPLOAD_VERIFIED.json',receipt)
print(json.dumps(receipt,ensure_ascii=False,indent=2),flush=True)
