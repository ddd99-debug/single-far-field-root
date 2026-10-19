from pathlib import Path
import json,datetime,hashlib,sys
ROOT=Path(__file__).resolve().parents[1];tag=sys.argv[1];assert tag in {'PRE_STOP_ARCHIVE','POST_STOP_ARCHIVE'}
tags=['INITIAL_INPUT','FIRST_CHECKPOINT','SECOND_CHECKPOINT','MATH_FINAL']
if tag=='POST_STOP_ARCHIVE':tags.append('STOP_ARCHIVE')
lines=['# R010 固定发布与远端回读','', '独立分支：`root/cb2d-r010-20261019`。以下仅列真实已成功的提交与回读；无merge、force-push或PR/Issue发布。GitHub raw contents API按**固定提交**逐文件取回，比较原始bytes及SHA256。','', '| 阶段 | 固定提交 | 此提交变更文件 | 远端逐字节 |','|---|---|---:|---|']
records=[]
for t in tags:
 pub=json.loads((ROOT/f'delivery/{t}_PUBLICATION.json').read_text(encoding='utf-8'));back=json.loads((ROOT/f'delivery/{t}_REMOTE_READBACK.json').read_text(encoding='utf-8'))
 assert back['all_equal'] and pub['commit']==back['commit']
 lines.append(f"| {t} | [{pub['commit']}](https://github.com/ddd99-debug/single-far-field-root/commit/{pub['commit']}) | {len(pub['files'])} | PASS |")
 records.append({'tag':t,'commit':pub['commit'],'files':len(pub['files']),'readback_sha256':hashlib.sha256((ROOT/f'delivery/{t}_REMOTE_READBACK.json').read_bytes()).hexdigest()})
lines+=['','每次提交先检查仅R010路径、空的既有暂存区、index与原文件字节相等；并对本轮入口的22,345个R001–R009/recovery文件核对无增删改。入口已有recovery/checker/results/review_read.py缺失未被恢复或提交。精确isolation/index/push回执分别保留。其他项目/工作区/服务没有被当作发布或停止目标。','','原任务MANIFEST.json仍是固定输入原件；交付清单是delivery/FINAL_DOCUMENT_BINDING.json及各提交CONTENT_MANIFEST，均说明排除自身。raw本地模型私有推理不在公开导出内；可见提示词、派发、工具/完成输出和完整数学文件单独保存。','','回读发生在提交之后，无法把某提交的最终回读递归写入该提交自身。本表与前次回读将在随后RECEIPT_SEAL增量归档；该末次归档的真实远端回读保存在本地delivery/RECEIPT_SEAL_REMOTE_READBACK.json，并在最终交付中报告，不预造未来成功。','']
path=ROOT/'REMOTE_READBACK.md';before=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None
path.write_text('\n'.join(lines),encoding='utf-8',newline='\n')
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'mode':tag,'previous_document_sha256':before,'document_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'records':records,'no_future_success_claimed':True}
with (ROOT/f'delivery/REMOTE_READBACK_DOCUMENT_{tag}.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'mode':tag,'successful_commit_readbacks':len(tags)}))
