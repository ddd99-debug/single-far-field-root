from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
assert (R/'dispatches/R1_MU_REVIEW_001/COMPLETION.json').exists()
failure=json.loads((R/'dispatches/R1_MU_REVIEW_001/COMPLETION.json').read_text());assert failure['exit_code']==1 and not failure['final_exists']
source=R/'R1_CAPACITY_INTERRUPTION_001.json';dest=ROOT/'native/R1/input/R1_CAPACITY_INTERRUPTION_001.json';assert not dest.exists();dest.write_bytes(source.read_bytes())
text='''继续你自己的同一R008非作者审查R1，从容量中断处完成，不重置时钟，也不新建审查身份。你的上一原生回合R1_MU_REVIEW_001于2026-10-19T02:01:34.301674Z以 Selected model is at capacity 结束，无FIRST_REPORT和最终返回。这是服务容量中断，不是数学拒绝；实际记录在input/R1_CAPACITY_INTERRUPTION_001.json，原局部文件与失败返回已在外层冻结，绝不改写成完成。

本次是在另一份独立审查自然结束、并经过等待后，使用完全相同gpt-6-astra/ultra配置与同一原生线程的唯一续接尝试；没有换模型/账号/平台/付费层/权限。若仍容量拒绝，保存可保存的已有字节并返回真实未完成，不自行重试。HARD_END仍2026-10-19T07:20:24.343136Z。

读取你自己的READ_EVENTS_001与已有记录，从实际已读断点继续。完整原请求如下，保持同一冻结稿、全部已声明数学、独立性、全链与输出要求。尚未读完的依赖必须读完；不要重新遍读已完成的无变化材料。不读R2意见或新作者稿，不修改作者冻结原文。首报可用FIRST_REPORT_001等原指定名（此前未生成）；中途新增笔记用新编号，保留已有字节。不得将前一回合公开中间评论当作审查结论。

'''+(ROOT/'input/prompts/R1_MU_REVIEW_001.md').read_text(encoding='utf-8')
p=ROOT/'input/prompts/R1_MU_REVIEW_RESUME_002.md';assert not p.exists();p.write_text(text,encoding='utf-8')
o={'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':'R1_MU_REVIEW_RESUME_002','prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'earliest_dispatch_utc':'2026-10-19T02:11:34.301674Z','requires_R2_MU_REVIEW_001_completed':True,'same_native_thread':'01a151df-42b4-7e50-b7f6-a96ddcc74aaf','max_continuation_attempts':1,'not_dispatched_by_this_script':True}
(R/'R1_RESUME_PREPARATION.json').write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8');print(json.dumps(o))
