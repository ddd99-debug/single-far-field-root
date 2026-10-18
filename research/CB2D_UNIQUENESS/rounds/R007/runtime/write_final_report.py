"""Write terminal reporting only after actual mathematical decision and control readbacks."""
from publication import *

decision=json.loads((D/'FINAL_MATHEMATICAL_DECISION.json').read_text(encoding='utf-8'))
audit=json.loads((D/'COMPLETED_RUN_AUDIT.json').read_text(encoding='utf-8'))
binding=json.loads((R/'ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
pause=json.loads((R/'DEADLINE_GOAL_PAUSE_READBACK.json').read_text(encoding='utf-8'))
goal=json.loads((R/'FINAL_GOAL_TOOL_RETURN.json').read_text(encoding='utf-8'))
gate=json.loads((R/'DEADLINE_GATE_READBACK.json').read_text(encoding='utf-8'))
finished=json.loads((R/'WATCHDOG_FINISHED.json').read_text(encoding='utf-8'))
assert decision['decision']=='BOUNDED_FREEZE_R007'
assert pause['readback']['goal']['status']==goal['goal']['status']=='paused'
assert pause['readback']['goal']['threadId']==goal['goal']['threadId']==binding['goal_thread_id']
assert pause['identity_preserved'] and gate['status']=='CLOSED' and finished['self_exit']
assert audit['all_native_turns_completed']
assert (ROOT/'PROOF_INVENTORY.json').is_file()
def local(s):
 d=datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
 return d.astimezone(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%d %H:%M:%S +08:00')
last=max(x['completed_at_utc'] for x in audit['dispatches'])
elapsed=(datetime.datetime.fromisoformat(pause['at_utc'])-datetime.datetime.fromisoformat(clock['t0_utc'])).total_seconds()
report=r'''# CB2D-R007 最终交付

本轮在原一般二维问题上取得限定的实际源接触继续定理及新的源迹分解，但尚未排除任何仍可能承载正原 μ 质量的混合到达类。M、一般 N2、X2 和原 CB2D 完整复远场唯一性均未证明。终端为 CHECKPOINT／有数学理由的有限冻结，不是题目完成。

## 真实绑定与时窗

- 原 main / RUN_ID：`{main}`；problem：`{problem}`；原 Goal：`{goal}`。
- R007 ACTIVATION_ID：`{activation}`。固定任务提交 `8ccd9e6453c15edc5b2ea77d1bc20fc185bc2533`；数学与恢复基线 `e4dbeae4ff28f0e7932890a87d65a255498d63f6`。
- T0：`{t0}`，北京时间 `{local_t0}`；原六小时截止：`{end}`，北京时间 `{local_end}`。没有重开 R006/recovery 窗口，没有设置额度消耗目标。
- 四份输入原字节、清单及九项固定来源核验 PASS，见 `runtime/INPUT_VERIFICATION.json`。真实接口绑定见 `runtime/ACTIVATION_BINDING.json`、`runtime/GOAL_ACTIVATION_READBACK.json` 与原绑定副本。

## 本轮实际数学及准确范围

| 对象 | 新增信息 | 限定与剩余问题 |
|---|---|---|
| 双壁完整实际源与外壁解析芽 | 在合法共同域/提升上完成指定坐标整延拓、原双壁转移 K_tr、完整连接路径/周期及单位平面波端点计算 | 两壁各自的实际 q 分别保留；散射余项、周期和所有端点保留。所得整转移不产生自动非零或源排除 |
| 正规非奇异混合领圈 | R007/B002 用完整历史的 Banach ODE 重建 Δ≠0 时壁、图、密度与两相的局部解析继续 | 条件明确、已作非作者限定重建；继续本身不使原 μ 混合质量为零 |
| 正规奇异混合领圈 | R007/A004 在明确好扇区得到冻结交点二/三重型、有限局部对应与限定原 μ 覆盖，另证明指定整段 Δ=0 弧的继续；MAIN004 求出实际 fold/cubic 系数演化 | 正质量可测集不是整弧，冻结有限型不是移动历史的解析提升；全部退化、非正规端与无穷仍保留 |
| 实际源类的进一步攻击 | B003 从完整特征侧源迹与反射约束得到下述 N 因子分解；MAIN005 亲自重建并与临界层演化对接 | 分解成立于实际迹，不是邻近复状态的解析除法；没有排除混合类 |
| 原 μ 与全局继续 | main 检验合法局部 cap 的 Poisson 运输，原 incoming 子测度质量保持 | 此核不是未经构造的全局停止律；不能更换原 S 或条件化 μ 后套用 disk 均值 |
| 独立的直接 N2/X2 方向 | C 的实际紧支撑双壁源差、阈值矩与 off-shell 场；main 的环域商及完整共振谱/迹攻击均已实际展开 | 幸存源/交叉项已写明，未得到正矛盾；隐藏流体与全部共振核未删 |

最强新增源关系在稿中列明的正规领圈、反射图及 q≠0 条件下成立。保持真实到达整数 ν 和完整两相向量 f=(q,bar(q))，写

\[
 F_t=\mathcal X_0-\frac i2 A_t+\frac{i\nu}{2}B,
 \qquad \widehat F_t=F_t-\frac{i\nu}{2}B.
\]

只有修正后的 \(\widehat F\) 在完整特征侧的重合端点处为零；实际共同零条件始终是 F(X)=0，不能替换为 \(\widehat F(X)=0\)。完整源迹给出

\[
 K_{\rm src}=\widehat F_w(\zeta,\bar b)
 =-\frac{i}{2\bar\tau}(q,\bar q),
 \qquad L=-\frac{i}{2\tau}(q,\bar q).
\]

在相应反射标量关联中，

\[
 \delta=jK_{{\rm src},2}-K_{{\rm src},1},\qquad
 N=jL_2-L_1
   =\delta\frac{L_1}{K_{{\rm src},1}},\qquad
 \frac{L_1}{K_{{\rm src},1}}=\frac{\bar\tau}{\tau}.
\]

因此在实际迹上有 \(|N|=|\delta|\)，包括 δ=0；二重和三重情形均保留。这不是自由密度的构造，亦不能把 K_src 与双壁整转移 K_tr 混称。C005 对准确最终稿作限定重建；MAIN005 的合成自身仍是作者研究。

## 第一未证步骤与实际失败

局部首缺口：把已知单侧源导数 K_src,1 构造成真正邻近复历史状态域内受控的解析函数，或给出能替代它的实际源唯一性/差估计。该评价位于源壁边界，不在当前混合历史的内部 bidisk 中。用反射图代换，需要图导数跨到尚未支付的另一侧；将其改成两个坐标速度之商，返回已有的第二个零方程。全局相关反射是已有历史系统的不变量，未给出额外速度方程。添加 K_src 状态，演化又依赖下一单侧源 jet，未得到解析闭合估计。

MAIN004 的二/三重系数切触和实际迹的有界商没有使端点索引历史先成为全纯函数，故不能直接套用可去奇点或 Gronwall。以上尝试都保留原源与完整余项；没有用非物理替身证明原源路线不可能。

MAIN005 还亲自展开源 jet 的闭合检验：令 H_m 为修正源历史在实际物理源坐标的第 m 阶第二坐标导数，点表示沿原壁的 \(\tau^{-1}d/dt\)，则

\[
 H_0=0,\quad H_1=K_{\rm src},\qquad
 \dot H_m=-\kappa H_{m-1}+QH_{m+1}\quad(m\ge1).
\]

m=0 的端点强迫另保留为 \(0=-L+QH_1\)。这说明有限增添状态仍留下下一实际源 jet；形式生成级数未获得收敛或解析半径估计。这一新增诊断属于 MAIN005 作者研究，不由先前 C005 首报独立接受，也不登记为新源排除估计。

独立的全局缺口仍为：在同一原源、同一 S、原 μ 上，保留所有源面、返回、端点、层数、角点、非正规端、无穷和可积性，证明正混合见证与完整源不相容，或给出足够强的合法全局继续/原测度比较。即使全部局部提升补齐，这一步也不能省略。

## 分支状态及审查

| 范围 | 状态 |
|---|---|
| R005 C | 仅继承原 AUDIT_FINDING_ONLY：严格嵌套同数据对强制同源、同 S、原 μ 的正混合质量；不是角点质量全零 |
| 角点尾部 | 原结论与限制保留，无新增全角点排除 |
| 正规混合端 | 有上述限定继续与源迹关系，未证明其原 μ 质量为零 |
| 非正规混合、退化端及无穷 | 保留为未闭合覆盖 |
| M / 一般 N2 / X2 / 原题 | 全部 UNPROVED |

端点勘误首段针对性检查与作者数学并行完成；结论只覆盖固定切点正规单侧图，未回写 recovery 历史。成熟局部对象分别获得 R1/C 的非作者首报，精确映射见 [REVIEW_SCOPE.md](REVIEW_SCOPE.md) 与 [PROOF_INVENTORY.md](PROOF_INVENTORY.md)。早期/最终 A002、B 所读 MAIN004 工作快照和后来最终稿均区分保存。审查者自写的新解释或修补不自获独立验收。

原 main 完成多次带公式的实际合流；最后的 [个人合成](results/frozen/MAIN_005/PERSONAL_DERIVATION_005.md) 与 [CONFLUENCE_004](results/frozen/MAIN_005/CONFLUENCE_004.md) 联合读取 B003 和实际 C005 首报/去留意见。没有完整 M/N2 候选，因此没有假造两份全链重建；整题验证提交数为零。没有 Lean 证书或整题 accepted 声明。

## 单一下一决定与真实停止

决定：冻结本轮已执行的这些机制，保留准确断点，不自动 R008。理由来自实际不同攻击后的原源域缺口及独立全局原 μ 缺口；不是作者返回、审查结束、文件数、额度、没有网页公式或单纯用完时间。若将来有新授权，先检验新增输入能否支付上述源评价的定义域/差估计，或直接给出全局原源不相容；不原样重复因子分解、局部 h 正定化或 Green 改写。

本轮共 `{dispatches}` 次已登记原生派发，实际重叠峰值 `{peak}`，每次可见提示词先保存且传输字节相同；原 main 身份未变，实际模型上下文均记录 gpt-6-astra/ultra，不声称服务端权重证明。所有原生 turn 均自然 completed，runner exit code 为 0；最后模型完成 `{last}`。完整公开派发与回执见 `delivery/COMPLETED_RUN_AUDIT.json`。未发布隐藏模型推理。

已武装的独立控制器收到本轮有限冻结请求后，关闭闸门并读回、检查/停止登记自有任务、通过支持接口暂停同一 Goal 并读回；暂停确认时间 `{paused}`，北京时间 `{local_pause}`，距本轮 T0 约 `{elapsed_minutes:.2f}` 分钟。外层 Goal 工具另一次读回也为 paused。记录为 `runtime/DEADLINE_GATE_READBACK.json`、`runtime/DEADLINE_OWNED_STOP.json`、`runtime/DEADLINE_GOAL_PAUSE_READBACK.json`、`runtime/FINAL_GOAL_TOOL_RETURN.json` 和 `runtime/WATCHDOG_FINISHED.json`。

本次自然完成无需虚构 provider cancellation 回执；控制器对该项的 UNKNOWN 原样保留。旧 Goal 的累计用量和旧 objective 字段不是本轮时钟或额度目标。本次正常暂停不宣称已经实测所有离线故障场景；旧网络中断仍保留用户报告与旧 UNKNOWN 日志各自的地位。

后置只读进程观察的第一版把检查器自身的祖父 PowerShell 计入了路径匹配，原失败记录保留为 `runtime/POST_CLOSE_PROCESS_OBSERVATION.json`；其中所有登记 PID 已连续八次观察为不存在。按实际 CIM 祖先链排除检查器后，`runtime/POST_CLOSE_PROCESS_OBSERVATION_002.json` 确认没有剩余 R007 命令进程或仍存活的登记自有身份。该修正只涉及本轮观察器，没有杀进程、恢复 Goal 或修改共享服务。

原生 main 的 stderr 出现线程历史投影警告，原日志及摘录保存在 `delivery/RUNTIME_WARNING_RECORD.json` 所指对象中。原因为 UNKNOWN；没有修改数据库或共享服务。实际 turn 完成、原件 hash 和 Goal 暂停均依各自回执核对，不据警告推定成功或失败。

所有提交仅在 `root/cb2d-r007-20261018` 的 R007 范围。旧轮/recovery 的实际入口字节与路径集逐次核验不变；入口已有的 recovery helper 缺失和 untracked 文件未被修复或收编，故不声称整个工作树干净。其他项目、Goal 和服务无目标操作。最终固定提交、原字节远端回读及隔离证据以 `delivery/FINAL_DELIVERY_*` 与后续纯回读封存收据为准；这些收据与正文分离，避免自引用提交 hash。

完整推导、失败路径、依赖、读入证据及原生公开记忆增量均按数学对象保存；重复冻结条目由 SHA256 映射到同字节的 canonical 对象，见各 `*_OBJECT_INDEX.json`，不以重复副本增加成果数。
'''
values=dict(main=binding['RUN_ID'],problem=binding['problem_id'],goal=binding['goal_thread_id'],activation=binding['activation_id'],
 t0=clock['t0_utc'],end=clock['hard_end_utc'],local_t0=local(clock['t0_utc']),local_end=local(clock['hard_end_utc']),
 dispatches=audit['dispatch_count'],peak=audit['max_overlapping_registered_runs'],last=last,paused=pause['at_utc'],local_pause=local(pause['at_utc']),elapsed_minutes=elapsed/60)
# Replace only explicit metadata tokens: mathematical LaTeX braces remain literal.
for key,value in values.items():
 marker='{'+key+(':.2f' if key=='elapsed_minutes' else '')+'}'
 report=report.replace(marker,format(value,'.2f') if key=='elapsed_minutes' else str(value))
for name,body in {
 'REPORT.md':report,
 'RESULT.md':'# R007 结果\n\nCHECKPOINT／有限冻结。原 Goal 已真实 paused 并另次读回。限定源接触继续和实际迹 N=δ L1/K_src,1 已获准确范围的复核；没有排除任何原 μ 混合到达类。M、一般 N2、X2、原 CB2D 均 UNPROVED。R005 C 保留历史同源/S/原 μ 范围。完整推导、首缺口、审查和停止证据见 [REPORT.md](REPORT.md)。不自动 R008。\n',
 'RESUME.md':'# R007 唯一下一决定\n\n冻结本轮已执行的机制，保持原二维 Goal paused；不自动续研或 R008，不创建替代 main/problem/Goal。\n\n局部最先待支付的是实际单侧源导数在合法邻近复历史状态域中的定义与解析/差估计。已知非零值和 N 因子分解不足；反射消元和增加源 jet 尚未闭合。局部提升即使修复，仍须保留同一 S 与原 μ 的全局源排除或退出比较。\n\n本轮已实际完成不同源攻击、main 公式合流和独立非主导挑战，冻结有具体数学依据。未来新授权下，只有新增输入能对上述缺口给出可执行检验，才重开相应路线。R005 C 不变，M/N2/X2/原题仍未证明。完整断点与版本见 REPORT、DEPENDENCIES、REVIEW_SCOPE 和 PROOF_INVENTORY。旧轮、recovery 与其他项目保持原状。\n'
}.items():
 p=ROOT/name;assert not p.exists(),p;p.write_text(body,encoding='utf-8')
put(D/'TERMINAL_STATUS.json',{'at_utc':now(),'verdict':'CHECKPOINT','decision':'BOUNDED_FREEZE_R007',
 'M':'UNPROVED','N2':'UNPROVED','X2':'UNPROVED','CB2D':'UNPROVED','mixed_classes_excluded':0,
 'whole_branch_reviews':0,'whole_target_verifier_submissions':0,'goal_status':goal['goal']['status'],
 'elapsed_to_goal_pause_seconds':elapsed,'last_native_completion_at_utc':last,'activation_id':clock['activation_id'],
 'deadline_unchanged':clock['hard_end_utc'],'old_windows_resumed':False,'automatic_next_round':False})
print(json.dumps({'report_bytes':(ROOT/'REPORT.md').stat().st_size,'goal':'paused','verdict':'CHECKPOINT'}))
