from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';G=ROOT/'native/generation'
def ext(p):return Path('\\\\?\\'+str(p.resolve()))
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def prompt(stage,text):
 p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(text,encoding='utf-8')
 return {'stage':stage,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
base=(ROOT/'input/prompts/MAIN_001.md').read_text(encoding='utf-8').split('你是延续原UUID')[0]
base=base.replace('RESULT_001.md','RESULT_002.md').replace('READ_LEDGER_001.json','READ_LEDGER_002.json').replace('STATE_DELTA_001.json','STATE_DELTA_002.json')
rows=[]
rows.append(prompt('MAIN_002',base+'''你仍是同一原生二维main。本回合继续R008，绝不结束于第一个局部检查点。先读自己PERSONAL_DERIVATION_001_v2及修订，完整读取input/inbox/B_001和C_001的数学正文、scope/addendum；查看input/R008_INBOX_STATUS.json，A_001完成后外层会送入其全部原件。A001全局缺陷首稿已有作者自拒：旧实际角点高层数结论不覆盖混合端向角点聚集；后者必须保留，按A002修订读，不能继承旧首稿高度推论。请以完整正文亲自合流而非摘要投票；旧jet首报的限定身份与C自己的作者结果分开。

主攻你已选出的完整源历史非闭合返回关系，实际跟踪真实终点根及完整两壁连接。先检验自己的(4.3)参考/切口/整数约定；随后必须得到非自动限制或准确反检验，而不是再写一次周期公式。区分点返回、germ返回、不同参考整数和原S的同一实际分支；不假设轨道能一周走完、不假设根或层返回。把可能停止处Delta退化、另一源壁、坐标无穷、历史/解析半径失控全部列为实际欠项，争取用同一真实源与旧局部定理支付其中一项。B001的实际反馈和局部反检验应限制你的推断，不提供全局物理排除。C的普通谱面积/应力工具需辨明经典前件，不作为新一般机制。

A的原盘正下界与你的证明同时是作者候选；两份新非作者完整审查由外层安排，只审冻结MAIN001及其实际依赖，不覆盖你的新回合。若返回路线受阻，请亲自选择一个实质不同且确有新输入的完整源攻击，优先一般M/N2；不要要求用户补下一式，也不要只深化已失败的全角共项、任意源解析逆或H_m链。可以检查混合端趋近角点这项真实余项，但不把几何上可能的窄带排除当既成事实。标准公式和条件重述不计推进。

保存完整PERSONAL_DERIVATION_002.md、CONFLUENCE_002.md（逐项新/复用/拒绝/未审）、准确新陈述和完整依赖、RESULT_002及同一memory。若缺某一完整前件先记录精确路径交外层，不越出cwd。保持实质数学推导及连续保存，建议本子回合40–70分钟按真实进展返回；未用完不机械等待。统一截止不变，原题四层状态如实，不自动R009。
'''))
frozen=ROOT/'results/frozen/MAIN_001';assert frozen.is_dir()
memory_base=ROOT.parent/'R007/native/generation/memory'
for role in ['R1','R2']:
 C=ROOT/'native'/role;assert not C.exists();C.mkdir(parents=True)
 (C/'AGENTS.md').write_bytes((G/'AGENTS.md').read_bytes())
 for name in ['.agents','mcp','data']:shutil.copytree(ext(G/name),ext(C/name),ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 shutil.copytree(ext(memory_base),ext(C/'memory'))
 (C/'input').mkdir();(C/'runtime').mkdir()
 for name in ['NEXT_TASK.md','PROJECT_BINDING.json','RUN_CLOCK.json','INPUT_VERIFICATION.json','R007_EXACT_INPUTS.json','ENVIRONMENT_READONLY.json']:
  (C/'input'/name).write_bytes((G/'input'/name).read_bytes())
 shutil.copytree(frozen,C/'input/frozen_MAIN001')
 text='''这是CB2D-R008的全新非作者原生独立审查，不是研究作者或整题验证。RH_MODE=AUDIT_RH。完整读取input/NEXT_TASK.md、PROJECT_BINDING.json和RUN_CLOCK.json，原problem=data/cb2d/CB2D-R001-20261016.md，refs同路径.refs。先memory_init；只读cwd内提供的完整来源。requested gpt-6-astra/ultra；后端身份UNKNOWN。你没有参与R008作者推导；只继承R007结束的历史memory，不继承新作者memory或另一审查者意见。

精确冻结对象：input/frozen_MAIN001/PERSONAL_DERIVATION_001_v2.md，SHA256=65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe。连同其RESULT、修订说明、读取账本、状态和manifest。完整重建该稿的全部已声称数学，重点是实际Delta非零领圈到同一原S/原mu的正质量下界(3.1)，与完整两壁全角配对的准确残余、实际层数和反射。§4最后的下一步返回路线只作未证研究接口核查，不能验收为轨道存在或完整M。

这是一条成熟的限定分支，不是原CB2D完整blueprint。不得调用整题verify_proof_service、generate_proof、任何新增模型、子agent、Goal、Git或服务；8092既有连接拒绝不是数学拒绝，不重试绕过。实际有能力的本审查即两个新上下文全链重建之一，不能伪称外部服务correct或Lean。统一T0=2026-10-19T01:20:24.343136Z，HARD_END=2026-10-19T07:20:24.343136Z；保留安全收尾，不能改时钟。

必须完整读所有实际承重原件（路径在作者READ_LEDGER与refs中）：原源表示、S的正规化/原log R、原disk及到达定理、R003实际混合领圈、R007 B002完整源历史继续及原R1首报。旧标签不替代证明；不重新枚举无关历史。R005 C只保持原scope；若该正下界无需C的正混合质量结论，不把19前件伪称本稿必要并重审，明确不用。逐项核查实际图存在假设、原disk lift、人工边界、H2复合/DCT条件、角极限与任意趋近的区分、三个有界坐标恢复R本身、实际层数、完整源核常数/符号、是否误换外壁积分或删体强迫。不得把正质量下界当M或原题反例。

不预设正确或错误。第一条断裂须给原行/公式、准确失败理由与受影响范围；若未找到断裂，写明确条件和覆盖的完整证明链，不仅给结论。审查者自己的修补应另列未接受，不回写作者稿。未经证实的新颖性不宣称世界首次。可以用标准数学推导反攻击，不能搞物理反例优化或辅助散射入射。完整读到的依赖列hash及实际读取范围。

先冻结不可覆盖FIRST_REPORT_001.md、REVIEW_SCOPE_001.md和BINDING_001.json，明确AUDIT_FINDING_ONLY/不足/拒绝等实际等级，M/N2/X2/原题分开；报告后续修补不继承原首报。保存READ_LEDGER_001.json、DEPENDENCY_GRAPH、RESULT_001、SHA256及实际native memory返回。所有输出在results/R008_ROLE/（将ROLE替换为你的R1或R2）。不与另一审查者通信或读其结果，独立重建。建议40–70分钟按真实工作完成返回，不机械等待，不结束整轮。
'''.replace('R008_ROLE','R008_'+role)
 rows.append(prompt(role+'_MU_REVIEW_001',text))
put(R/'CONFLUENCE_AND_REVIEW_PREPARATION_001.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'new_review_roles':['R1','R2'],'review_historical_memory_source':str(memory_base),'new_author_memory_imported':False,'same_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','capacity_max':4,'review_object_sha256':'65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe','prompts':rows})
put(R/'QUOTA_OBSERVATION_002.json',{'observed_at_utc':'2026-10-19T01:52:03Z','ordinaryUsageAllowed':True,'weekly_used_percent':69,'weekly_remaining_percent':31,'window_minutes':10080,'resetsAt':1792923665,'target_spend':None,'no_reset_or_credit_operation':True,'account_and_reset_credit_ids_excluded':True})
print(json.dumps({'prepared':rows,'review_freshness':'new native threads on first dispatch; not yet dispatched'}))
