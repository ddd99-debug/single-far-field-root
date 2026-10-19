from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';N=ROOT/'native/generation';stage='MAIN_005'
targets={}
for s,sub in [('R1_FINITE_REVIEW_005','FINITE_BASE_AUDIT_002'),('R2_PZERO_REVIEW_004','PZERO_AUDIT_002')]:
    c=json.loads((R/'dispatches'/s/'COMPLETION.json').read_text(encoding='utf-8'));assert c['exit_code']==0 and c['final_exists']
    folder=N/'input/inbox'/s;assert (folder/'FROZEN_MANIFEST.json').exists()
    p=folder/sub/'FIRST_REPORT_002.md';targets[p.relative_to(N).as_posix()]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
assert json.loads((R/'dispatches/MAIN_004/COMPLETION.json').read_text(encoding='utf-8'))['exit_code']==0
lines='\n'.join(f'- {p}: SHA256={a["sha256"]}, bytes={a["bytes"]}' for p,a in targets.items())
prompt=f'''继续同一 R008 原生 main 的真实后到审查裁决，RH_MODE=RETHLAS_ONLY。原 main=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，problem=cb2d/CB2D-R001-20261016，Goal 和 activation=CB2D-R008-20261019T012024Z-5719b519 不变。原 T0=2026-10-19T01:20:24.343136Z，硬截止=2026-10-19T07:20:24.343136Z，不补时。gpt-6-astra/ultra，后端身份 UNKNOWN。只在本工作区保存新编号正文、元数据及真实 native memory；不操作Goal/Git/控制/服务，不开模型或子 agent，不改权限/收费，不启动下一轮。

你的 MAIN004 已完整推导并给出“真实限定审查后有界冻结”的数学建议，原正文和 PENDING 历史保持不动。现在两项限定检查均已真实正常结束并冻结递到 inbox。请亲自完整读取各 FIRST_REPORT、全部独立重建、scope、binding、实际读取范围及与结论相关的补记，而不是只读首报结论：
{lines}

R1 的整个新对象是 A004+MAIN003+LATE_INPUT 有限基底全链，重点确认球面首退出仍在原 S、原 n，重复因子/整个 Z 离散性，原 arrival 的 B+1 界传递；不能将 R1 的详细展开自动当成另获独立审查的新证明。R1 未覆盖 MAIN003 全部无穷/环域公式，亦未审 R005 C 十九前件。

R2 的新对象是 B 的限定 whole OPEN P=0 全矩阵定理以及一般奇异残余。完整读取 RECONSTRUCTION_002_A/B/C，核对 fixed-END、共轭 rho、完整第二相在实际匹配后恢复，保留 dot bar P、delta/s 及 Dchi[Hcal]=1。它未证明 M、正原 mu 零质量或一般奇异局部唯一性。旧 R007 二阶公式和标准推论不登记为本轮新源估计。

已全读且 hash 未变的作者原件/旧依赖允许按真实账本复用。另请核对 MAIN004 (4.1) 中速度的 u/nu 排版，以及其后 P_hat 的紧凑下标；若是纯记号不一致，在新补记中明确 P_hat=F_hat 的第一分量的一阶第一场变量导数，不覆盖旧正文，也不冒充新数学修补。

请对两份首报作实际逐项裁决：是否发现断裂、是否添加了作者没有的必要修补、准确可采用范围与第一未证箭头。若出现实质问题，保存问题及可执行改证，不因预期冻结忽略它。若无新断裂，按你已有 MAIN004 数学理由形成最终数学 CHECKPOINT 建议；不是因为作者/审查返回就结束，也不是因为额度或用满时长。

新增 FINAL_MATHEMATICAL_ADJUDICATION_005.md、RESULT_005.md、精确 FINAL_CLAIM_LEDGER_005.json、READ_LEDGER_005.json、DEPENDENCIES_005.md 与必要校验/真实memory返回。给外层的清晰交付需包括：
1. 最强新有限范围及准确假设，作者证明与独立审查的绑定；
2. MAIN001 原 mu 条件正下界、A004/MAIN003 有限基底界、B 开弧继续、C 原 N2/X2 物理域尝试各自状态；C 的物理域作者结果没有由其 jet 首报验收；
3. 四类对象及 M/N2/X2/原题状态，R005 C 保持原范围；
4. 完整保留的实际失败式，以及为何有限基底/零加权尾不消除有限层普通正质量；
5. 单一下一决定及准确断点，不自动 R009。

所有承重 q 来自原障碍和原单位平面，k,d 不动，两相、全部壁、E/Ec/J/log/余项、实际层数、全部共振核与隐藏流体不删。UNIQUENESS_ONLY，无辅助入射、物理匹配或自由密度优化。没有完整原题 blueprint，不调用整题服务；有限对象的报告级别只能是其明确 AUDIT_FINDING_ONLY，不能变成 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。

本轮实际控制收尾、固定提交和回读由外层在你返回后执行。本 main 的数学建议不冒充已经暂停Goal或已经发布。建议按实际裁决完成，不凑时长。保留你此前原始 PENDING/中断/失败字节，不补造过去首报。
'''
p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':stage,'role':'main','same_native_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','targets':targets,'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_bytes':p.stat().st_size,'not_dispatched_by_this_script':True,'same_original_clock':True}
(R/'FINAL_MAIN_PREPARATION_005.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
