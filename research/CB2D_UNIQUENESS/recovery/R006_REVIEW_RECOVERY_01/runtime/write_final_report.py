from pathlib import Path
import json,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery'
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8-sig'))
close=read('runtime/WATCHDOG_FINISHED.json');goal=read('runtime/DEADLINE_GOAL_PAUSE_READBACK.json')
process=read('delivery/FINAL_PROCESS_OBSERVATION.json');old=read('delivery/OLD_ROUNDS_ISOLATION.json')
packet=read('reviews/final_author_response/RESPONSE_PACKET_MANIFEST.json');protocol=read('delivery/PROTOCOL_AUDIT.json')
assert close['goal_status']=='paused' and close['gate_status']=='CLOSED'
assert goal['readback']['goal']['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['identity_preserved']
assert process['no_recovery_models_or_services'] and old['all_unchanged']
assert set(protocol['roles_completed'])=={'main','checker','adjudication'}
assert packet['status']=='AUTHOR_RESPONSE_NOT_RECHECKED'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
text=f'''# CB2D-R006-REVIEW-RECOVERY-01 交付报告

日期：2026-10-18。报告生成：{now}。本次有限事后复核已完成并停止；数学状态为 CHECKPOINT。没有恢复 R006 已结束的时窗，没有启动 R007，也没有新建替代 main 或 Goal。

## 真实绑定与时钟

固定封存基线为 `f2dca3b52dd6849c7c80390443edceaec896e717`。独立分支为 `root/cb2d-r006-review-recovery-01-20261018`，新增内容只在本 recovery 目录。

同一原生 main：`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`；同一 problem：`cb2d/CB2D-R001-20261016`；同一 Goal：`01a142a2-c65a-7932-8fcb-cc05c5f7674b`。本次实际外层 ACTIVATION_ID 为 `01a14f2a-efef-7ac0-be01-d48fecbc8943`。原文与真实用户消息逐字节相等，SHA256 为 `1b69152e3bc73432f081a79ff0a0fb88848eaa074519b9b1f69e67a35384ee80`。

唯一 T0 为 2026-10-18 13:22:59.159091 UTC；90 分钟硬截止为 14:52:59.159091 UTC，即北京时间 22:52:59。实际提前关闭时间为 `{close['at_utc']}`，原 Goal 全程保持 paused。RUN_CLOCK 内初始未启动字段是初始快照；当前实际执行绑定见 [EXECUTION_BINDINGS.json](EXECUTION_BINDINGS.json)。没有额度消耗目标。

原 main 完成七稿整合；一名全新非主导检查者独立重算并冻结首报；随后同一原 main 作版本化回应。三个原生执行都有真实 turn.completed 与 exit code 0，模型上下文均为 gpt-6-astra / ultra；这不是服务端权重证明。每次实质派发前已保存完整可见提示词，实际接收回读逐字节一致。

## 截止控制事件

R006 的本机自有树停止回执时间为 2026-10-17 10:07:39.552060 UTC，约在原截止后 0.55 秒。旧包装器包含本机进程停止，但没有 Goal 暂停调用路径。覆盖的公开调用轨迹中，截止时没有观察到暂停请求，也没有观察到失败的暂停接口返回；外层活动或日志间隔的原因是 **UNKNOWN**，不补造隐藏请求或故障原因。

后来同一 Goal 的真实暂停时间是 2026-10-18 10:21:18 UTC，比原截止晚 24 小时 13 分 39 秒。迟来的成功暂停不能补回准时暂停。完整依据和分类见 [CONTROL_EVENT_REVIEW.md](../control/CONTROL_EVENT_REVIEW.md)。

本次先在 paused 状态验证独立截止测试：关闭派发并读回、停止自有非模型 canary、通过已安装受支持 app-server Goal 接口暂停并读回。之后才派数学角色。该验证针对本次 paused-Goal 有限复核，不冒称测试了 active→paused 转换，也不把 Windows 进程停止当成服务端取消回执。

实际收尾由独立于数学 main 最后回复的进程执行，三条凭据分别是 [派发关闭](../runtime/DEADLINE_GATE_READBACK.json)、[自有任务停止/已退出观察](../runtime/DEADLINE_OWNED_STOP.json)、[同一 Goal 暂停及读回](../runtime/DEADLINE_GOAL_PAUSE_READBACK.json)。随后独立控制客户端退出，最终本机检查无本次残留模型或服务进程，见 [最终进程观察](FINAL_PROCESS_OBSERVATION.json)。没有直接修改数据库、共享配置或其他项目服务。

## 七稿事后整合与新检查

这是 2026-10-18 新授权后的审计，不是补写 R006 历史合流或首报。[原 main 完整整合](../reviews/frozen_author/POSTHOC_INTEGRATION.md)与[全文读取记录](../reviews/frozen_author/READ_LEDGER.json)绑定七稿和实际依赖。新的[非主导首报](../reviews/frozen_checker/FIRST_REPORT.md)在作者回应前独立冻结，必须连同[审查范围](../reviews/frozen_checker/REVIEW_SCOPE.md)使用。

|稿件|本次核查的准确结果|未获得的结论|
|---|---|---|
|M_SAME_MEASURE_ENTRANCE_001|同一 q、S、原 mu 的可数局部化是已有入口组合|不是正质量整段源弧或新的条件均值身份|
|A RATIO_TRANSFER_AND_FORCED_JET_001|V_h 的非零 h' 强迫保留；混合与物理喷流有各自条件|不能使用齐次 Cauchy 唯一性消去实际分支|
|A GLOBAL_SOURCE_GREEN_CORRELATION_002|完整源、cutoff、体项与双壁相同光学量均保留|没有有符号源排除或正体积分矛盾|
|B001 ACTUAL_CONTINUATION_AND_OVAL_SCREEN|实际物理 oval 的绕数限制其独自围住紧填充|不证明 proper、全局有限层或混合循环存在|
|B002 SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS|齐次测试周期与有限固定层原函数迹有准确范围|旧 A004 点态核配对已可用受控 C0 标签；未新增全局覆盖|
|C001 PLANE_RADIATION_MATRIX|完整 Hermitian 矩阵、交叉项和二维常数核算成立；同数据两壁矩阵相同|相同正矩阵相减为零；非物理混合拉回不是模平方|
|C002 PHASE_ENERGY_AND_ZERO_SET|严格正相位能量及全部等模轮廓 Stokes 平衡保留|不能删除零集轮廓、端点、绕数或共振模式|

关键跨稿核算是 `(Delta+k^2)(p h)=4 eta p h'` 和 `d alpha(U,p h)=2 eta p h' U dz wedge dw`。它们阻止把 B002 的齐次环境周期直接用于 ph；拉回 S 后二形式为零并不消除环境链上的强迫体项。这是准确的整合核算，不是新的原源排除估计。

## 实际挑战及版本化勘误

检查者指出新整合稿 §6.2 (6.5) 无依据地把固定源上限 T 换成 T(t)，却没有同步定义参考场变化。若真取移动上限 sigma(t)，两相各自都有 `-sigma'(t) J_sigma f(sigma(t))` 端点贡献，且值层面的源弧也已改变。此问题属于本次新整合稿，未归咎或改写旧 B002。

原 main 接受问题，新增[固定切点勘误](../reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md)。它恢复固定 T0，分别保留 f=q 与 f=bar(q) 的完整 V_f^ie 及同一实际整数 n；展开时保留 `n tau partial_z B_f`。重叠固定切点图通过完整部分源弧和整数转换表示同一个到达提升。没有自由选择 n、删去正则余项或增加解析内壁假设。

[作者裁决](../reviews/final_author_response/ADJUDICATION.md)及[最终声明表](../reviews/final_author_response/FINAL_CLAIM_TABLE.md)必须与原整合稿合读。冻结首报的局部核查只覆盖其明确指出的原稿计算。检查者新增修补代数、作者勘误及新的重叠图写法均为 **AUTHOR_RESPONSE_NOT_RECHECKED** 或相应的审查者新增工作，没有第二次独立接受。

## 结论和单一下一决定

R005 C 仅保留既有 AUDIT_FINDING_ONLY 限定：假设原严格嵌套对时，同一原 mu 有正质量混合到达；它不等于全部角点质量为零。M 未证，一般 N2 未证，一般 X2 本次未覆盖且没有完整排除，原 CB2D 未证。没有完整分支或整题 blueprint，没有提交整题验证或 Lean。

第一未证步骤仍是：完整原固定单位平面波源，排除同一 q、归一化 S、原 mu 上 C 强制的正质量混合见证，并保留全部强迫、源余项、端点/割线/层数和零集/绕数项。

**单一下一决定：将本次作为附有未再复查勘误的 CHECKPOINT 冻结归档，维持同一 Goal paused 并停止；不自动 R007，不开启新的 M 研究。** 具体数学边界见 [NEXT_DECISION_FINAL.md](../reviews/final_author_response/NEXT_DECISION_FINAL.md)。

## 隔离与发布证据

R001–R006 的 {old['old_file_count']} 个文件逐字节和路径集合核对未变，见 [隔离回执](OLD_ROUNDS_ISOLATION.json)。本次未恢复或修改三维/Pharos、C064、分叉、canonical/control、PR91 及他项服务。原历史缺失仍保持缺失。

第一增量提交 `4a9536b447b77c8067f84fad4568591031cbcd48` 的 167 文件已全部回读相等；初次 18 个本地调用失败的原回执与成功重试均保留。第二增量提交 `26ba5d4c499cdf9429ffe561750657693c152b45` 的 74 个变更文件亦全部回读相等。最终固定提交、推送和逐文件回读分别保存为本目录 FINAL_ARCHIVE / CLOSURE 的独立真实回执；不从本报告文字推定其成功。

完整入口与版本阅读顺序见 [READING_ORDER.md](READING_ORDER.md)。本报告不宣称独立验收一般分支，也不以过程材料替代数学证明。
'''
(D/'REPORT.md').write_text(text,encoding='utf-8')
print(json.dumps({'report':str(D/'REPORT.md'),'at_utc':now,'closed':True,'old_files_unchanged':old['old_file_count']}))
