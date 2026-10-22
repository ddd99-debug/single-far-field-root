from pathlib import Path
import sys,json,gzip,hashlib,posixpath,urllib.parse
CONTROL=Path(__file__).parent
c=json.loads((CONTROL/'ARCHIVE_CONFIG.json').read_text());label=sys.argv[1]
w=Path(c['worktree']);rel=c['prefix']+'/'+label;dest=w/rel
m=json.loads((dest/'MANIFEST.json').read_text());entries=m['entries']
assert not m['unstable_sources'], 'Do not publish unstable reads.'
def sha(b):return hashlib.sha256(b).hexdigest()
def link(e,out):return urllib.parse.quote(posixpath.relpath(e['repository_path'],str(out.parent.relative_to(w))),safe='/._-')
def read(e):
 b=(w/e['repository_path']).read_bytes();assert sha(b)==e['stored_sha256']
 return gzip.decompress(b) if e['encoding']=='gzip' else b

def pages(folder,key,title,items,prefix):
 items=sorted(items,key=lambda e:e['logical_path']);idx=folder/(key+'.md')
 lines=['# '+title,'',f'共 {len(items)} 个文件，按原路径保留。','']
 for start in range(0,len(items),220):
  group=items[start:start+220];page=folder/key/f'{start//220+1:03d}.md';page.parent.mkdir(parents=True,exist_ok=True)
  lines.append(f'- [第 {start//220+1} 页：文件 {start+1}–{start+len(group)}]({key}/{page.name})')
  rows=['# '+title+f' · {start//220+1}','','[返回目录](../'+key+'.md)','']
  for e in group:
   suffix='（gzip 压缩）' if e['encoding']=='gzip' else ''
   rows.append('- ['+e['logical_path'][len(prefix):]+']('+link(e,page)+')'+suffix)
  page.write_text('\n'.join(rows)+'\n')
 idx.write_text('\n'.join(lines)+'\n');return len(items)

stats={}
for name,tag,title in [('cb-uniqueness-20261010t153933z','3d','三维'),('sff2d-connected','2d','二维')]:
 prefix='projects/'+name+'/';es=[e for e in entries if e['logical_path'].startswith(prefix)]
 f=dest/'browse'/tag;f.mkdir(parents=True,exist_ok=True)
 groups={
 'accepted-facts':('已接受事实及完整证明',[e for e in es if e['logical_path'].startswith(prefix+'fact_graph/facts/') and e['logical_path'].endswith('.md')]),
 'verifications':('原生审核终态',[e for e in es if '/verifier/runs/' in e['logical_path'] and e['logical_path'].endswith('/verification.json')]),
 'main-reports':('main 总结与交接报告',[e for e in es if e['logical_path'].startswith(prefix+'human_report/')]),
 'worker-reports':('工人完整报告',[e for e in es if e['logical_path'].startswith(prefix+'worker_report/')]),
 'proof-drafts':('作者结果包、候选稿与证明附件',[e for e in es if e['logical_path'].startswith(prefix+'workers/') and ('/results/' in e['logical_path'] or '/public/' in e['logical_path'])]),
 'all-public-files':('全部公开研究文件目录',es)}
 counts={key:pages(f,key,heading,items,prefix) for key,(heading,items) in groups.items()}
 reps=sorted([e for e in es if e['logical_path'].startswith(prefix+'human_report/') and e['logical_path'].endswith('.md')],key=lambda e:e.get('source_mtime_ns',0),reverse=True)
 preferred=[e for e in reps if '/ON_TRACK_PROGRESS_' in e['logical_path']] if tag=='3d' else reps
 current=(preferred or reps)[0] if reps else None;out=f/'README.md'
 lines=['# '+title+' Pharos 成果入口','',f'项目：`{name}`。未变化文件的链接指向先前快照的固定内容路径。','',f"已接受事实：**{counts['accepted-facts']}**。原题仍未完成；候选和被拒结果不因归档升级。",'']
 if current:lines+=['- [最近 main 报告]('+link(current,out)+')']
 for n in ['PROBLEM.md','ROUTES.md','expert_guidance/GUIDANCE.md','expert_guidance/INSTRUCTIONS.md']:
  e=next((e for e in es if e['logical_path']==prefix+n),None)
  if e:lines+=['- ['+n+']('+link(e,out)+')']
 lines+=['']+[f'- [{heading}（{counts[key]} 文件）]({key}.md)' for key,(heading,items) in groups.items()]
 lines+=['','[审核终态汇总表](VERDICT_TABLE.md)','','事实文件的旧 AUTHOR 标题属于不可变来源正文；是否接受以原生事实 ID 和审核终态为准。大型文件以无损 gzip 保存，MANIFEST.json 记录完整路径和哈希，restore.py 可恢复完整目录。','']
 out.write_text('\n'.join(lines))
 out=f/'VERDICT_TABLE.md';rows=['# 审核终态表','','| run | verdict | critical | gaps | 文件 |','|---|---|---:|---:|---|']
 for e in groups['verifications'][1]:
  try:
   j=json.loads(read(e));v=j.get('verification_report',{});run=e['logical_path'].split('/runs/',1)[1].split('/')[0]
   rows.append(f"| {run} | {j.get('verdict','UNSPECIFIED')} | {len(v.get('critical_errors',[]))} | {len(v.get('gaps',[]))} | [原文]({link(e,out)}) |")
  except (ValueError,KeyError,TypeError):rows.append('| 未解析 | 保留原文件 | | | [原文]('+link(e,out)+') |')
 out.write_text('\n'.join(rows)+'\n')
 stats[name]={'tag':tag,'files':len(es),'logical_bytes':sum(e['bytes'] for e in es),'accepted_facts':counts['accepted-facts'],'verifier_terminal_files':counts['verifications'],'latest_main_report':current['repository_path'] if current else None}
summary={'snapshot_label':label,'snapshot_manifest_at_utc':m['created_at'],'source_consistency':m['source_consistency'],'projects':stats,'logical_files':m['logical_files'],'logical_bytes':m['logical_bytes'],'redacted_files':sum(bool(e.get('credential_redactions')) for e in entries),'unchanged_files_referenced':sum(bool(e.get('unchanged_from_previous_snapshot')) for e in entries),'original_targets_open':True}
(dest/'BROWSE_STATS.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
(dest/'README.md').write_text('''# Pharos 全部公开研究成果快照

保存二维、三维两项目的已接受证明、完整审核、候选与失败记录、工人结果、路线、历史来源、公开日志及计算附件。原题仍为 CHECKPOINT，归档不改变任何数学结论或审核身份。

- [三维成果入口](browse/3d/README.md)
- [二维成果入口](browse/2d/README.md)
- [完整逐文件清单 MANIFEST.json](MANIFEST.json)
- [快照统计](BROWSE_STATS.json)
- [全部上传文件 SHA-256](CHECKSUMS.sha256)

各项目入口包含已接受事实、审核终态表、main 报告、工人报告、候选证明包及全部公开文件的分页目录。未变化文件引用同一归档内先前快照的固定路径；当前 MANIFEST.json 已给出完整逻辑视图，无需自行合并列表。

小型文本直接浏览；大型日志、参考来源与二进制文件按内容哈希无损 gzip 保存。恢复并逐文件核对哈希：

    python restore.py <repository-root> <this-MANIFEST.json> <new-destination>

原始凭据、私有 actor homes/local memory、进程锁和可重建缓存保留在本机。公开缓存或日志中若有凭据形态内容，仅上传副本脱敏，清单记录原始和脱敏哈希。没有删除本机研究资料。在线源按单文件稳定读取，不是全项目原子事务；最终暂停快照及执行回执另行标明。
''')
files=sorted(x for x in dest.rglob('*') if x.is_file() and x!=dest/'CHECKSUMS.sha256')
(dest/'CHECKSUMS.sha256').write_text(''.join(sha(x.read_bytes())+'  '+x.relative_to(dest).as_posix()+'\n' for x in files))
receipt=json.loads((CONTROL/(label.upper()+'_SNAPSHOT.json')).read_text());receipt.update({'new_stored_files':len(files)+1,'new_stored_bytes':sum(x.stat().st_size for x in files),'browse_stats':summary})
(CONTROL/(label.upper()+'_SNAPSHOT.json')).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'label':label,'logical_files':m['logical_files'],'logical_bytes':m['logical_bytes'],'stored_files':len(files)+1,'new_bytes':receipt['new_stored_bytes'],'projects':stats,'redacted_files':summary['redacted_files']},ensure_ascii=False),flush=True)
