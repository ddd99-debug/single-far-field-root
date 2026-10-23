from pathlib import Path
import json,datetime,hashlib,subprocess,importlib.util,base64,re,urllib.parse,time
CONTROL=Path(__file__).parent
c=json.loads((CONTROL/'ARCHIVE_CONFIG.json').read_text());label=c['label'];w=Path(c['worktree']);d=w/c['prefix']
spec=importlib.util.spec_from_file_location('archive',CONTROL/'archive_pharos.py');a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
published=json.loads((CONTROL/(label.upper()+'_PUBLISHED.json')).read_text());restore=json.loads((CONTROL/'FINAL_RESTORE_CHECK.json').read_text());pause=json.loads((CONTROL/'ALL_PHAROS_PAUSED.json').read_text());stats=json.loads((d/label/'BROWSE_STATS.json').read_text());links=json.loads((CONTROL/'BROWSER_LINK_CHECK.json').read_text())
assert restore['returncode']==0 and pause['all_local_pharos_research_stopped'] and published['all_new_paths_blob_ids_and_sizes_equal']
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
latest={'recorded_at_utc':now,'snapshot':label,'relative_path':c['prefix']+'/'+label,'manifest':c['prefix']+'/'+label+'/MANIFEST.json','previous_archive_commit':c['previous_commit'],'snapshot_data_commit':published['commit'],'snapshot_manifest_at_utc':stats['snapshot_manifest_at_utc'],'logical_files':stats['logical_files'],'logical_bytes':stats['logical_bytes'],'project_stats':stats['projects'],'all_pharos_research_paused':True,'original_targets_open':True}
status={'recorded_at_utc':now,'verdict':'CHECKPOINT','original_targets_open':True,'scope':'All saved public research of both Pharos projects, including accepted/rejected/unverified/partial/interrupted material. Credentials, private actor homes/local memory and reproducible caches remain local.','pause':pause,'latest_snapshot':published,'full_restore':restore,'browser_link_check':links,'previous_archive_commit':c['previous_commit'],'native_research_files_deleted':False,'canonical_rethlas_control_changed':False}
for name,obj in [('LATEST.json',latest),('ARCHIVE_STATUS.json',status),('ARCHIVE_UPDATE_STATUS.json',status),('ALL_PHAROS_PAUSED.json',pause)]:
 (d/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
(d/'THREE_DIMENSIONAL_STATE.json').write_text(json.dumps(next(p for p in pause['projects'] if p['project'].startswith('cb-')),ensure_ascii=False,indent=2)+'\n')
(d/'TWO_DIMENSIONAL_PAUSE.json').write_text(json.dumps(next(p for p in pause['projects'] if p['project']=='sff2d-connected'),ensure_ascii=False,indent=2)+'\n')
(d/'NEXT_REVIEW.md').write_text('# 当前已暂停\n\n用户于2026-10-24要求先暂停全部任务，再更新全部成果。两个项目的主 Goal 均为 paused；main、工人、助手及研究服务已停止。没有自动恢复或下一次研究复盘安排。恢复须新的明确用户指令。\n\n历史路线、复盘及止损合同保存在各不可变快照的完整研究记录中；原题仍为 CHECKPOINT。\n')
(d/'README.md').write_text('''# Pharos 二维、三维全部研究成果

最新完整快照已更新，两个项目已先行暂停。原题仍为 CHECKPOINT；候选、被否决和中断的结果均保持原状态。

- [最新完整成果快照](LABEL/README.md)
- [三维成果入口](LABEL/browse/3d/README.md)
- [二维成果入口](LABEL/browse/2d/README.md)
- [完整逐文件清单](LABEL/MANIFEST.json)
- [暂停执行回执](ALL_PHAROS_PAUSED.json)
- [上传、完整恢复与远端核对记录](ARCHIVE_UPDATE_STATUS.json)
- [最新快照统计与定位](LATEST.json)

PAUSE_TIME 已确认所有本机 Pharos 研究停止，两个主 Goal 为 paused，main、工人、助手、审核、索引和监控服务均已停止。恢复研究需要用户后续明确指令。

全部已保存研究结果均收录：已接受事实和证明、待审候选、被否决审核、部分与中断稿、路线和检查点、main/工人报告、公开日志、计算、文献以及 Rethlas 历史来源。小文本直接浏览，大型记录按内容哈希无损 gzip 保存。当前 MANIFEST.json 给出完整逻辑视图；未变化文件引用同一归档内旧快照的固定内容路径。restore.py 已实际恢复全部文件并核对哈希。

账号凭据、私有 actor homes/local memory、进程锁和可重建缓存保留在本机。公开日志若含凭据形态内容，仅上传副本脱敏并记录原始及脱敏哈希。本机研究成果没有删除，canonical Rethlas 数学控制状态未修改。

此前快照、运行配置及复盘时间属于历史，当前运行状态以本页及暂停回执为准。
'''.replace('LABEL',label).replace('PAUSE_TIME',pause['at_hong_kong']))
names=['README.md','LATEST.json','ARCHIVE_STATUS.json','ARCHIVE_UPDATE_STATUS.json','ALL_PHAROS_PAUSED.json','THREE_DIMENSIONAL_STATE.json','TWO_DIMENSIONAL_PAUSE.json','NEXT_REVIEW.md']
(d/'INDEX_CHECKSUMS.sha256').write_text(''.join(hashlib.sha256((d/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in ['.gitattributes']+names))
names.append('INDEX_CHECKSUMS.sha256')
for f in [d/'README.md']:
 for raw in re.findall(r'\]\(([^\n)]+)\)',f.read_text()):
  u=urllib.parse.urlsplit(raw)
  if u.scheme or raw.startswith('#'):continue
  assert (f.parent/urllib.parse.unquote(u.path)).exists(),raw
assert not a.run(['git','diff','--cached','--name-only'],w).strip()
assert a.run(['git','rev-parse','HEAD'],w).decode().strip()==published['commit']
a.run(['git','add','--force','--',*[(d/n).relative_to(w).as_posix() for n in names]],w)
staged=a.run(['git','diff','--cached','--name-only'],w).decode().splitlines();assert staged and all(p.startswith(c['prefix']+'/') for p in staged)
a.run(['git','commit','-m','Update all Pharos results and pause both projects [skip ci]'],w)
commit=a.run(['git','rev-parse','HEAD'],w).decode().strip()
(CONTROL/'FINAL_INDEX_COMMITTED.json').write_text(json.dumps({'commit':commit,'branch':c['branch'],'at_utc':now},indent=2))
for attempt in range(3):
 try:
  a.run(['git','-c','http.version=HTTP/1.1','push','origin','HEAD:refs/heads/'+c['branch']],w,timeout=240);break
 except Exception:
  remote=json.loads(a.run(['gh','api','repos/ddd99-debug/single-far-field-root/git/ref/heads/'+c['branch']]))
  if remote['object']['sha']==commit:break
  if attempt==2:raise
remote=json.loads(a.run(['gh','api','repos/ddd99-debug/single-far-field-root/git/ref/heads/'+c['branch']]))
assert remote['object']['sha']==commit
print('FINAL_INDEX_PUSHED',commit,flush=True)
tree=a.run(['git','rev-parse',commit+':'+c['prefix']],w).decode().strip();actual=a.github_tree_blobs(tree);expected={}
for row in a.run(['git','ls-tree','-rlz',commit,'--',c['prefix']],w).split(b'\0'):
 if not row:continue
 meta,path=row.split(b'\t',1);mode,typ,obj,size=meta.decode().split()
 if typ=='blob':expected[path.decode()[len(c['prefix'])+1:]]=(obj,int(size))
assert expected==actual
for name in ['README.md','LATEST.json','ALL_PHAROS_PAUSED.json']:
 j=json.loads(a.run(['gh','api','repos/ddd99-debug/single-far-field-root/contents/'+c['prefix']+'/'+name+'?ref='+commit]))
 assert j['encoding']=='base64' and base64.b64decode(j['content'])==(d/name).read_bytes()
changes=a.run(['git','diff','--name-only',c['previous_commit'],commit],w).decode().splitlines();assert changes and all(p.startswith(c['prefix']+'/') for p in changes)
receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'commit':commit,'branch':c['branch'],'archive_path':c['prefix'],'latest_snapshot_path':c['prefix']+'/'+label,'url':'https://github.com/ddd99-debug/single-far-field-root/tree/'+commit+'/'+c['prefix'],'three_dimensional_url':'https://github.com/ddd99-debug/single-far-field-root/tree/'+commit+'/'+c['prefix']+'/'+label+'/browse/3d','two_dimensional_url':'https://github.com/ddd99-debug/single-far-field-root/tree/'+commit+'/'+c['prefix']+'/'+label+'/browse/2d','logical_files':stats['logical_files'],'logical_bytes':stats['logical_bytes'],'accepted_fact_counts':{k:v['accepted_facts'] for k,v in stats['projects'].items()},'all_archive_paths_blob_ids_sizes_equal':True,'remote_index_bytes_equal':True,'full_final_restore_verified':True,'all_generated_browse_links_verified':links['checked_links'],'all_pharos_paused':True,'changes_confined_to_archive_prefix':True,'native_research_files_preserved':True,'local_reconstruction':restore}
(CONTROL/'FINAL_UPLOAD_VERIFIED.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('FINAL_REMOTE_VERIFIED',json.dumps(receipt,ensure_ascii=False),flush=True)