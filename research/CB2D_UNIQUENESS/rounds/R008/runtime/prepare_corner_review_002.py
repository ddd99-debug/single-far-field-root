from pathlib import Path
import datetime, hashlib, json, shutil

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'runtime'
stage='C_CORNER_REVIEW_002'
author_stage='A_RESUME_003'
source=ROOT/'results/frozen'/author_stage
completion=json.loads((R/'dispatches'/author_stage/'COMPLETION.json').read_text(encoding='utf-8'))
assert completion['exit_code']==0 and completion['final_exists']
assert source.is_dir()
target=source/'A004_FULL_DERIVATION.md'
digest=hashlib.sha256(target.read_bytes()).hexdigest()
C=ROOT/'native/C'
dest=C/'input/frozen_A004_R008'
assert not dest.exists()
shutil.copytree(source,dest)
auth=C/'input/RESUMPTION_AUTHORIZATION_001.md'
assert not auth.exists()
auth.write_bytes((ROOT/'input/RESUMPTION_AUTHORIZATION_001.md').read_bytes())

prompt=f'''继续同一 R008 原生角色 C，切换为本次新对象的非作者限定审查，RH_MODE=AUDIT_RH。你未参与 A 的新正规角点证明，也未参与 main 的角点新证明。你原 C001 对旧 jet 的首报及自己的直接 N2/X2 笔记全部保留，不把你的作者结果当作本次前件。

先读 input/RESUMPTION_AUTHORIZATION_001.md，并核对原 NEXT_TASK、PROJECT_BINDING、RUN_CLOCK。另一三维聊天曾误停二维，用户已明确授权纠正并继续原剩余时窗；原停止凭据保留，同一 Goal 已由外层受支持接口恢复。不得操作 Goal、其他聊天或控制文件。activation=CB2D-R008-20261019T012024Z-5719b519，T0=2026-10-19T01:20:24.343136Z，硬截止=2026-10-19T07:20:24.343136Z，没有重置或补时。problem_id=cb2d/CB2D-R001-20261016，原 problem 和 refs 仍在本工作区 data/cb2d 下。请求 gpt-6-astra/ultra；后端身份 UNKNOWN。不另开模型、子 agent、验证器、服务、付费、权限或 Git 操作；只读写当前工作区。

精确对象：input/frozen_A004_R008/A004_FULL_DERIVATION.md，SHA256={digest}。这份 R008 A004 不等于旧 R007 A004。连同 RESULT_003、SELF_CHECK_003、READ_LEDGER_003、DEPENDENCY_GRAPH_003，先核对整个冻结清单。A003 原草稿只用于核对修订及保留失败，不追认其未完成历史。新稿为作者候选，不带已有独立验收。

完整独立重建 Theorem A004-R 的全部承重链：同一个实际 S 中，无 |R| 无界而坐标趋于有限正规角点、H_z H_w 非零的序列。另核对正文实际声称的源相位锁定和失败 PDE 计算，不能只检查结论或局部代数。完整读取实际承重的旧原件：M004、原二维全源/跳跃、源单侧正则性和 B003 分解、R007 B002 及其精确 R1 首报、R007 A004 的 OPEN Delta-zero / P!=0 部分及其 C004 首报。旧审查标签不替代证明；已在你同一上下文全文读过且 hash 未变者可沿用准确阅读账本，未读依赖必须读到末尾。原 C 和十九前件不是这项局部结论前件时，明确不用，不重复全面建库。

重点反攻击：
1. 真正高层图能否一直留在同一不可约分量、正规化及原整数；光滑延拓只用于实 IFT 时不能凭空创造物理继续。
2. 连接物理锚点的路径为何不能从被忽略的图边缘、分支或截面逃走；为何真的得到每个大 j 在同一固定开区间的整段实际 collar；不能以正测集替代开弧。
3. 一个解析源点的固定半径是否真能接到原序列的尾部。核查 Section 5.3 的顺序、每个实际开重叠 O_j、共同 w 域的连通性、固定源参考和实际整数；不得把逐点半径改成统一半径。
4. 全源一坐标继续的精确域和全项保留。第二壁仅光滑时的单侧一致界；正则余项、完整 E/Ec/J、移动端点、全壁周期、两个相位是否都在。D_ext 必须在真实 Omega 的开集与原 D 相合。
5. Delta 分叉、原固定单位平面波的开弧相位非恒定、P/A/v/h' 非零、固定端点导数与环境导数的区别。逐一核对旧 OPEN Delta-zero 定理的前提，不能借其未覆盖的 P=0 或可测例外扇区。
6. 新密度继续 addendum 是否真的给同一原 q、bar q 的解析延拓。若需要新增证明或修补，另列为审查者新增而未独立审查，不回写作者稿。

不预设通过或拒绝。第一断裂给准确公式/位置、理由及受影响范围；若未发现断裂，给完整独立论证和准确条件。可做纯抽象反检验，但不做物理反例/自由密度匹配或辅助入射。保持原固定 k,d、单位系数平面、两相、所有实际原壁、源余项、层数、共振核、隐藏流体。ph 的完整体强迫不删。不得把主控尚未发给你的更强结论或其他新审查意见当成输入。

本次只审成熟的正规有限角点候选。临界角点、无穷、有限层正质量到达、完整 M、一般 N2、X2、原题一律按实际覆盖区分；没有完整原题 blueprint，不调用整题 verify_proof_service。不得因本审查返回就停止 R008。

先冻结不可覆盖 FIRST_REPORT_002.md、REVIEW_SCOPE_002.md 和 BINDING_002.json 到 results/R008_C/CORNER_AUDIT_002/，附完整重建、第一断裂或未发现断裂、逐项覆盖/未覆盖。新修补用另编号补充。保存真实 native memory 返回、读取表、依赖图、RESULT_002、hash；证据等级至多 AUDIT_FINDING_ONLY，不能声称外部 correct 或 Lean。请按实际推导完成一个有实质内容的审查，建议 35–65 分钟，既不凑时长，也不省掉实际承重证明。将精确结论交原主控裁决。
'''
p=ROOT/'input/prompts'/f'{stage}.md'
assert not p.exists()
p.write_text(prompt,encoding='utf-8')
record={'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'C','stage':stage,'thread_id_basis':'actual runtime session file','actual_session':json.loads((R/'sessions/C.json').read_text(encoding='utf-8')),'author_stage':author_stage,'target_sha256':digest,'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_bytes':p.stat().st_size,'not_dispatched_by_this_script':True,'input_manifest_sha256':hashlib.sha256((dest/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()}
(R/'CORNER_REVIEW_PREPARATION_002.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
