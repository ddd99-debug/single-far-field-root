from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery';REPO=ROOT.parents[3]
first=json.loads((D/'FINAL_MATH_REMOTE_READBACK.json').read_text(encoding='utf-8'));assert first['all_equal']
report=ROOT/'REPORT.md';body=report.read_text(encoding='utf-8')
old='即使额外赠予全环域单值继续，所得也只是原源与校正迹的配对为零，仍不是校正迹点态为零。'
new='即使额外赠予全环域单值继续，也只得到原源与校正量 I 的配对为零；完整迹 g 的配对仍等于原光学量 C，不是零。这仍不推出 g 点态为零。'
assert body.count(old)==1
body=body.replace(old,new).replace('只有在物理零壁上 W=D；','在物理零壁上 W=D；').replace('因此原内壁上虽有 H=0，','因此在所选原内壁子弧上虽有 H=0，')
anchor='本轮收束后不自动 R010，不补时研究。控制的真实暂停/读回与自有进程状态以独立收尾凭据和最终控制文件为准。'
replacement=anchor+'\n\n本报告配对措辞的增量更正见 [REPORT_SCOPE_NOTE_001.md](REPORT_SCOPE_NOTE_001.md)；冻结主控正文和首报均未改。'
assert body.count(anchor)==1;body=body.replace(anchor,replacement)
report.write_text(body,encoding='utf-8',newline='\n')
script=R/'write_final_documents.py';src=script.read_text(encoding='utf-8');assert src.count(old)==1
script.write_text(src.replace(old,new).replace('只有在物理零壁上 W=D；','在物理零壁上 W=D；').replace('因此原内壁上虽有 H=0，','因此在所选原内壁子弧上虽有 H=0，').replace(anchor,replacement),encoding='utf-8',newline='\n')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
note=f'''# R009 汇编配对措辞更正 001

记录时间：{now}。这是外层 REPORT 的汇编更正，不修改任何冻结作者稿或首报，不新增数学结论。

首份数学提交 `{first['commit']}` 的 REPORT 第2节把“原源与校正迹的配对为零”写得不准确：该处的零配对对象是校正量 I，而完整内壁迹 g=p+I 的原源配对仍等于原光学量 C。准确式一直保存在 MAIN005(24)：`int_- f_b g=C`、`int_- f_b I=0`。本次将报告与该原式对齐，未把非零 C 删除。

同次把“只有在物理零壁上 W=D”改为“在物理零壁上 W=D”，避免误写必要且充分的零集分类；并将内壁极限明确限定为已支付的所选子弧。原完整推导的作用域没有改变。

仍为 D / CHECKPOINT；实际新排除类数0，M/N2/X2/原题未证明。旧 FINAL_DOCUMENT_BINDING 保留首份汇编的真实哈希，新绑定另存 FINAL_DOCUMENT_BINDING_002。首份提交及其真实回读不覆盖、不回写。
'''
with (ROOT/'REPORT_SCOPE_NOTE_001.md').open('x',encoding='utf-8',newline='\n') as f:f.write(note)
names=['REPORT.md','PROOF_INVENTORY.md','PROOF_INVENTORY.json','REVIEW_SCOPE.md','DEPENDENCIES.md','TASK_RESULT_MAP.md','CASE_COVERAGE.md','RESUME.md','EXECUTION_ENVIRONMENT.md','REPORT_SCOPE_NOTE_001.md']
rows=[{'path':n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n in names for b in [(ROOT/n).read_bytes()]]
with (R/'FINAL_DOCUMENT_BINDING_002.json').open('x',encoding='utf-8') as f:json.dump({'at_utc':now,'prior_binding_preserved':True,'files':rows,'reason':'Correct report pairing terminology to frozen MAIN005(24); no mathematical expansion or new audit'},f,ensure_ascii=False,indent=2);f.write('\n')
files=[report,script,ROOT/'REPORT_SCOPE_NOTE_001.md',R/'FINAL_DOCUMENT_BINDING_002.json',Path(__file__)]
with (R/'FINAL_MATH_CORRECTION_SELECTION.json').open('x',encoding='utf-8') as f:json.dump({'at_utc':now,'paths':[p.relative_to(REPO).as_posix() for p in files]},f,indent=2);f.write('\n')
print(json.dumps({'report_corrected':True,'prior_math_commit':first['commit'],'new_report_sha256':hashlib.sha256(report.read_bytes()).hexdigest(),'frozen_author_files_changed':False}))
