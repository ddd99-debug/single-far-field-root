from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';WORK=ROOT/'native/generation'
stages=['MAIN_004','R1_COVARIANCE_REVIEW_004','R2_TRANSPORT_REVIEW_004']
for stage in stages:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
 assert c['exit_code']==0 and c['final_exists']
 assert (ROOT/'results/frozen'/stage/'FROZEN_MANIFEST.json').is_file()
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
dest=WORK/'input/adjudication5';assert not dest.exists();dest.mkdir()
rows=[]
for stage in stages[1:]:
 source=ROOT/'results/frozen'/stage
 paths=list(source.glob('*.md'))+[source/'FROZEN_MANIFEST.json',source/'READ_LEDGER_004.json']
 for src in paths:
  assert src.is_file();b=src.read_bytes();p=dest/stage/src.name;p.parent.mkdir(exist_ok=True);p.write_bytes(b)
  rows.append({'source':src.relative_to(ROOT).as_posix(),'delivered':p.relative_to(WORK).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(dest/'INPUT_BINDING.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
prompt=f'''这是同一 CB2D-R009 原 native main 的005最终数学裁决子回合，不是新轮或新时窗。activation={clock['activation_id']}，唯一T0={clock['t0_utc']}，绝对截止={clock['hard_end_utc']}。仍为原main UUID 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf、原problem cb2d/CB2D-R001-20261016、原Goal 01a142a2-c65a-7932-8fcb-cc05c5f7674b。只在自身results/R009_MAIN新增005文件，不改001–004或冻结首报，不操作Goal/Git/服务/共享配置；不派模型/子agent/验证器，不重试memory或搜索、不补R008。requested gpt-6-astra/ultra，后端权重UNKNOWN。

你的MAIN004已经真实完成并冻结。现在input/adjudication5是两位新非作者的实际最终稿与首次报告、其后补充及精确hash绑定。R1对象仅为你ACTUAL_OVAL_COVARIANCE002；R2对象仅为B003固定分支运输/源边界命题。不得把两个不同有限范围的检查拼成同一完整分支双重验收，更不能把审查者自己新增的细节/不同根公式记为已经被另一个人独立接受。

请亲自全文读两份FIRST_REPORT_004、PERSONAL_RECONSTRUCTION_004、RESULT_004及任何单列新增证明/范围附记，并用自己的004实际合流核对。准确区分：作者原式受到何种支持；首报新增范围条件；检查者给出的补充证明；未再独立审查的新增；仍未支付的原源不相容。若存在实质承重问题，按新文件写修订并明确降低使用范围，不能覆盖历史或只引用审查标签。若没有问题，原有D等级不自动提升。

你的最终裁决要以已经做过的实际再攻击和004跨稿计算为数学理由，而非“两个检查结束”“没有修补”“模型没有新公式”或行政失败。给出最强实际关系、首次/后续不同攻法的真实失败式、对原固定源使用的具体位置、可执行输入是否仍存在，以及一项继续或CHECKPOINT决定。若需要继续，必须指定并立刻说明可实际计算的全源输入；不要仅重述需要源排除定理。若冻结，精确说明哪一项相容残余仍阻止实际类别排除，并保存下一研究入口，不能用新文件数、耗时或额度说明成功。

明确列T/S/I/D，实际新排除类数、M/N2/X2/原题分别状态；一般M的所有剩余类、奇异端、corner/无穷、原mu与隐藏流体不得因一个局部D证明而省略。R005 C同源/S/原mu及旧审查范围不变；R008有限基底R界、whole-open P_hist和conditional正mu界不提升。

原k,d、单位p、原q、两张完整壁、两相、所有E/Ec/J/log余项、END/层/端点/全部共振核不变。没有完整原题blueprint不调用整题验证。若你实际获得完整M/N2，必须明确标为尚需两位新非作者全链重建，不能把现有R1/R2充作该审查。

输出FINAL_MATHEMATICAL_ADJUDICATION_005.md、RESULT_005.md、READ_LEDGER_005.json、STATE_DELTA_005.json、CHECKSUMS_005.sha256。正文包含足以定位最终数学结论的公式和条件；外层单写者将另整理整轮REPORT/PROOF_INVENTORY/REVIEW_SCOPE/TASK_RESULT_MAP/CASE_COVERAGE/RESUME并发布回读。约10–20分钟完成实际裁决，已完成则不等用满。你的返回不操作停止；外层仅在交付后按独立控制真实暂停并回读原Goal，不自动R010。'''
p=ROOT/'input/prompts/MAIN_005.md'
with p.open('x',encoding='utf-8') as f:f.write(prompt+'\n')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'saved_before_dispatch':True,'not_dispatched_by_preparation':True,'role':'main','stage':'MAIN_005','prompt':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'deliveries':rows}
(R/'MAIN_ADJUDICATION_005_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prepared':True,'prompt_sha256':out['sha256'],'input_files':len(rows),'dispatched':False}))
