from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';B=ROOT/'native/B'
stage='B_SINGULAR_002'
source=ROOT/'results/coordinator/P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md'
target=B/'input/P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md'
assert not target.exists();target.write_bytes(source.read_bytes())
sha=hashlib.sha256(target.read_bytes()).hexdigest()
auth=B/'input/RESUMPTION_AUTHORIZATION_001.md';assert not auth.exists()
auth.write_bytes((ROOT/'input/RESUMPTION_AUTHORIZATION_001.md').read_bytes())
prompt=f'''继续同一二维 R008 原生作者 B，不新建身份，RH_MODE=RETHLAS_ONLY。先读 input/RESUMPTION_AUTHORIZATION_001.md 和原 NEXT_TASK/PROJECT_BINDING/RUN_CLOCK；保持原 problem_id=cb2d/CB2D-R001-20261016。另一三维聊天误停已由用户明确授权纠正，原 Goal 已恢复，但这不是新窗口：activation=CB2D-R008-20261019T012024Z-5719b519，T0=2026-10-19T01:20:24.343136Z，硬截止=2026-10-19T07:20:24.343136Z。不操作控制/Goal/Git/服务，不访问 cwd 外，不新增模型或子 agent，不改账户、收费或权限。gpt-6-astra/ultra 原配置，后端身份 UNKNOWN；不得换模型重试。

你的首轮完整反馈计算、源相位/曲率/原 mu 支配、非物理完整 J 的 fold/cubic 反检验均已读。不要重复这些已完成路线，不再只把 N=delta Q, |Q|=1 当邻近状态解析估计。主控在并行攻坚原 mu 的全局实际源约束。本子回合执行一个具体不同的有限约束攻击，并诚实核查其能否继续走向奇异类覆盖。

新增输入是外层协调者的明确未审候选：input/P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md，SHA256={sha}。它不是已接受定理，也不继承任何审查。请亲自重算，不预设成立。基本想法是在一个真实 OPEN P=0 源弧上，保留完整 J endpoint 演化后得到 F_1,11=-kappa rho L_1 非零；将反射的 C_1(Y)=0 和 C_1,1(Y)=0 作为两约束，用矩阵
[[C_1,1,C_1,2],[C_1,11,C_1,12]]
解 Y'。它在实际 P=0 迹上的行列式候选为 -bar A overline(F_1,11) 非零。候选系统保留非约束邻域的全部矩阵项，而非把 C_1,12 永久删去。

你要完整读取自己已经使用的 R007 A004、B002、完整源参考及对应精确审查范围中本次实际承重正文；已读且 hash 相同可准确沿用阅读账本，不重读无关历史。首先检查每一符号、反射相位交换、P 是 fixed-END 导数、J'0、rho 与共轭 rho、第二反射相位是否被丢。若这个替代矩阵确实可逆，在固定场 bidisk 上证明二阶导数评价有界、同一全历史状态的解析 Picard/真实边界 ODE 唯一性、正确侧 Schwarz 拼接，接着继续原图、两个实际场、原 q 和 bar q，不能用外壁内部零支替代内环域场。若失败，写第一条准确失败公式，不把失败说成原源反例。

OPEN P=0 定理若成立，它仍不是一般奇异消除。随后必须实际检验一个不同输入能否扩大到原 mu 的奇异到达：例如结合完整两相值约束与此可逆的二阶历史矩阵，追踪 P 或 Delta 零集附近的残余强迫，算出缺失项并判断是否存在真正闭合的差估计/唯一性；不从零集平坦、正测度或密度点冒充整弧，不仅改定义空间或再加一个 H_m。若没有可支付的全类估计，就精确停在开弧范围和第一未证差项，不能将标准推论登记为新源估计。

原固定 k,d、系数一平面、原 q、全部壁、完整两相 E/Ec/J/log、源余项、到达整数、共振核与隐藏流体全部保持。UNIQUENESS_ONLY，不做辅助入射/物理匹配/自由密度优化。可以对刚得到的抽象差估计做必要诊断，但不能把既有非物理 fold/cubic 重新算一遍当新研究。ph 的体强迫不删。

保存实际完整推导（成功或失败）、完整前件/覆盖、新旧区别、RESULT_002.md、READ_LEDGER_002.json、STATE_DELTA_002、依赖图与 hash 到 results/R008_B/，使用新编号保留旧字节，追加同一原生 memory 并保存真实返回。成熟新命题才交外层另派非作者审查，自己不给独立接受。M/N2/X2/原题分别报告；没有整题完整 blueprint 不调用验证服务。建议本回合 35–60 分钟按实际推导返回，不凑时长，返回不结束 R008。
'''
p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
record={'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':stage,'role':'B','native_session':json.loads((R/'sessions/B.json').read_text(encoding='utf-8')),'candidate_sha256':sha,'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_bytes':p.stat().st_size,'not_dispatched_by_this_script':True,'candidate_status':'UNREVIEWED_AUTHOR_PROPOSAL'}
(R/'SINGULAR_SECOND_PREPARATION_002.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
