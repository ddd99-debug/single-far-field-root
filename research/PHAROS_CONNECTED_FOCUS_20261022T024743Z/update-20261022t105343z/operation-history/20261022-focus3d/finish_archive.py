"""Publish the final human-readable archive index and transport receipts."""
from pathlib import Path
import base64, datetime, hashlib, importlib.util, json, subprocess

CONTROL = Path('/mnt/g/AI4Math/Pharos-local/research-steering/20261022-focus3d')
c = json.loads((CONTROL / 'ARCHIVE_CONFIG.json').read_text())
w = Path(c['worktree'])
d = w / c['prefix']
baseline = json.loads((CONTROL / 'BASELINE_PUBLISHED.json').read_text())
handoff = json.loads((CONTROL / 'HANDOFF_PUBLISHED.json').read_text())
stop = json.loads((CONTROL / '2D_STOPPED.json').read_text())
execution = json.loads((CONTROL / 'EXECUTION_OBSERVED.json').read_text())
restore = json.loads((CONTROL / 'BASELINE_RESTORE_CHECK.json').read_text())
latest_restore = json.loads((CONTROL / 'HANDOFF_RESTORE_CHECK.json').read_text())
assert stop['local_stop_confirmed'] and stop['native_goal_status'] == 'paused'
assert restore['returncode'] == 0
assert latest_restore['returncode'] == 0
assert baseline['all_new_paths_blob_ids_and_sizes_equal'] and handoff['all_new_paths_blob_ids_and_sizes_equal']

spec=importlib.util.spec_from_file_location('pharos_archive_ops', CONTROL/'archive_pharos.py')
archive=importlib.util.module_from_spec(spec);spec.loader.exec_module(archive)

def run(args):
    return archive.run(args, cwd=w, timeout=180)

status = {'recorded_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'verdict': 'CHECKPOINT', 'original_targets_open': True,
          'baseline': baseline, 'handoff': handoff, 'two_dimensional_stop': stop,
          'three_dimensional_resource_observation': execution,
          'complete_baseline_reconstruction': restore,
          'complete_latest_reconstruction': latest_restore,
          'scope': 'Both current Pharos projects: public research and audit records. Credentials/private actor runtime remain local.',
          'local_native_research_deleted': False, 'canonical_rethlas_control_changed': False}
native = Path('/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z')
state_bytes = (native/'control/focus-20261022/STATE.json').read_bytes()
review_bytes = (native/'human_report/NEXT_REVIEW_20261022.md').read_bytes()
(d/'THREE_DIMENSIONAL_STATE.json').write_bytes(state_bytes)
(d/'NEXT_REVIEW.md').write_bytes(review_bytes)
(d/'TWO_DIMENSIONAL_PAUSE.json').write_text(json.dumps(stop,ensure_ascii=False,indent=2)+'\n')
status['native_three_dimensional_state_sha256']=hashlib.sha256(state_bytes).hexdigest()
status['native_next_review_sha256']=hashlib.sha256(review_bytes).hexdigest()
status['latest_native_three_dimensional_state']=json.loads(state_bytes)
(d / 'ARCHIVE_STATUS.json').write_text(json.dumps(status, ensure_ascii=False, indent=2) + '\n')
(d / '.gitattributes').write_text('* -text\n')
(d / 'README.md').write_text('''# Pharos 二维、三维成果归档与资源交接

本归档保存两个现有 Pharos 项目的公开研究原稿、已接受事实、完整审核与失败记录、待审候选、路线和历史来源。原题仍为 CHECKPOINT，未宣称已证明或已证否。

- [初始完整快照](baseline/README.md)：逐文件清单、SHA-256、压缩对象及恢复脚本；全部文件已实际恢复并核对哈希。
- [收尾与资源调整快照](handoff/README.md)：以其 MANIFEST.json 获取最新完整公开研究视图；未变化文件引用初始快照的固定路径。
- [执行状态和远端核对回执](ARCHIVE_STATUS.json)。每个快照均已通过 GitHub 固定提交的完整路径、blob ID、大小及清单原始字节核对。
- [三维下次复盘与止损合同](NEXT_REVIEW.md)、[三维当前配置](THREE_DIMENSIONAL_STATE.json)、[二维暂停回执](TWO_DIMENSIONAL_PAUSE.json)。

三维集中严格原题反例构造，main 加两份研究容量，助手与工人合计计数，按需至多一个验证器。具体任务由原生 main 决定；充分复用 Rethlas 的正面机制和失败记录，在两份容量内自主探索新机制。下次复盘、止损和当前角色见收尾快照中的三维指导、执行回执及 NEXT_REVIEW 文件。

二维已完成在途收尾，原生 Goal paused，所属研究进程及项目服务已停止。已接受、失败和待审内容均保存；待审仍保持待审，不为暂停追加审核。恢复研究需要用户后续明确指令。

小型文本可直接浏览。大型日志、参考文献和二进制来源按内容哈希无损压缩，恢复方法见各快照 README 和 restore.py。原始账号凭据、私有 actor homes/local memory、进程锁及可重建工具缓存留在本机；四处公开网页/日志内的 JWT 形态临时令牌仅在上传副本中移除，原始和脱敏版本哈希记入清单。没有删除本机研究成果。

本目录的 .gitattributes 禁止换行自动转换，以便跨平台检出后保持校验哈希。此次归档未修改原仓库的 canonical control 状态或既有研究历史。
''')
names = ['.gitattributes', 'README.md', 'ARCHIVE_STATUS.json', 'THREE_DIMENSIONAL_STATE.json', 'NEXT_REVIEW.md', 'TWO_DIMENSIONAL_PAUSE.json']
(d / 'INDEX_CHECKSUMS.sha256').write_text(''.join(hashlib.sha256((d/n).read_bytes()).hexdigest()+'  '+n+'\n' for n in names))
names.append('INDEX_CHECKSUMS.sha256')
assert not run(['git', 'diff', '--cached', '--name-only']).strip()
run(['git', 'add', '--force', '--', *[(d/n).relative_to(w).as_posix() for n in names]])
staged = run(['git', 'diff', '--cached', '--name-only']).decode().splitlines()
assert set(staged) == {(d/n).relative_to(w).as_posix() for n in names}
run(['git', 'commit', '-m', 'Record verified Pharos archive and resource handoff [skip ci]'])
commit = run(['git', 'rev-parse', 'HEAD']).decode().strip()
run(['git', '-c', 'http.version=HTTP/1.1', 'push', 'origin', 'HEAD:refs/heads/'+c['branch']])
remote = json.loads(run(['gh','api','repos/ddd99-debug/single-far-field-root/git/ref/heads/'+c['branch']]))
assert remote['object']['sha'] == commit
tree = run(['git','rev-parse',commit+':'+c['prefix']]).decode().strip()
actual=archive.github_tree_blobs(tree)
expected = {}
for row in run(['git','ls-tree','-rlz',commit,'--',c['prefix']]).split(b'\0'):
    if row:
        meta,path=row.split(b'\t',1);mode,typ,obj,size=meta.decode().split()
        if typ=='blob':
            payload=(w/path.decode()).read_bytes()
            source_blob=hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
            assert obj==source_blob and int(size)==len(payload), 'Git attributes altered an archival file.'
            expected[path.decode()[len(c['prefix'])+1:]]=(obj,int(size))
assert expected == actual
for n in names:
    result=json.loads(run(['gh','api','repos/ddd99-debug/single-far-field-root/contents/'+c['prefix']+'/'+n+'?ref='+commit]))
    assert result['encoding']=='base64'
    assert base64.b64decode(result['content'])==(d/n).read_bytes()
receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'commit':commit,'branch':c['branch'],'archive_path':c['prefix'],
         'url':'https://github.com/ddd99-debug/single-far-field-root/tree/'+commit+'/'+c['prefix'],
         'all_archive_paths_blob_ids_and_sizes_equal':True,'archive_file_count':len(actual),
         'index_files_remote_bytes_equal':True,'baseline':baseline,'handoff':handoff,
         'two_dimensional_stop_confirmed':True,'three_dimensional_capacity':2}
(CONTROL/'FINAL_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
