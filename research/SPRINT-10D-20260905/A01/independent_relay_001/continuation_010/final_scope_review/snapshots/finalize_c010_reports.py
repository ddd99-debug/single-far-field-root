from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
r=Path(__file__).resolve().parent.parent;c=r/'continuation_010'
read=lambda p:p.read_text(encoding='utf-8-sig')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
desc={
 'M58_analytic_realization_of_all_canonical_annular_jets':('M58','同一个解析环域族实现全部既定 canonical 场与图面 jets','双边界精确零迹；不独自给全空间入射或原平面'),
 'M59_analytic_Cauchy_range_and_parameter_dichotomy':('M59','全局 Cauchy 值域 iff、自动出射与远场收敛、整延拓参数的正测度二分','所有有限初始系数范数必须有限；实际 canonical 增长分支尚未确定'),
 'M60_highest_azimuthal_reduction_and_outgoing_countertest':('M60','实际最高方位模的完整递归、全部高阶五维控制消失、真实解析对角极限及出射反检验','未得到实际正规化 Cramer 分子的非消去下界；总场奇性不能代替入射奇性'),
 'M61_visible_contact_rigidity_for_physical_equal_data':('M61','原始物理同数据对的可达相切重合、对应整边界分量重合及横截有理角限制','仅必要条件；隐藏接触未分类，分离的不等边界及允许的可达有理角相交亦未排除'),
 'M62_exact_analytic_two_boundaries_zero_global_radius':('M62','显式解析双零边界族：全部有限 jets 整，但共同全局半径为零，足够小正参数无另类 entire+outgoing 分解','首阶已不匹配 canonical 数据；不是原固定平面物理反例')}
bindings={}
for name in desc:
 d=c/'verification'/name;b=json.loads(read(d/'NATIVE_RUN_BINDING.json'))
 assert b['verdict']=='correct' and b['critical_errors']==b['gaps']==0,name
 assert json.loads(read(d/'TRANSPORT.json'))['state']=='FINISHED'
 bindings[name]=b
leads=json.loads(read(c/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json'))['runs']
assert len(leads)==2 and all(x['actual_status']['state']=='terminal' for x in leads)
for name in ['RESULT.md','VERIFICATION_INDEX.md','ISSUE_REPORT.md','STATE_DELTA.json']:
 assert not (c/name).exists(),'Do not overwrite a frozen final report'
matrix='| 完整提交 | 已检验内容 | 范围边界 |\n|---|---|---|\n'
for name,(label,claim,limit) in desc.items():
 matrix+=f'| [{label}](verification/{name}/statement.md) | {claim} | {limit} |\n'
result='''# Continuation 010 — 解析实现、全局延拓与物理接触限制

**原始 Goal 仍为 ACTIVE / UNRESOLVED。** 尚无原始完整三维 C∞ 声软障碍类别的唯一性证明，也无固定同一 k>0、d∈S² 和系数一入射 exp(ikx·d) 的精确同复远场反例。个体外域连通，障碍物及边界可不连通；未以附加几何条件替换目标。

本轮把此前的全有限阶构造推进为**同一个真实解析环域族**，保留全部既定场和边界 Taylor 系数。其出射部分在固定共同球形外域上收敛，完整远场及出射部分的正规波补偿项也具有共同参数半径；剩余的整个空间入射问题已归结为明确的系数增长判据。另一路直接在原物理类别中证明了可达接触点的必要限制。两条路线都没有达到完整原题结论。

## 完整验证与组合

五个完整 native fresh 请求返回 correct，报告零关键错误、零缺口。下表只说明各自完整陈述的接受范围；既不以标签代替证明，也不把子定理或进程退出当作 Goal 完成。

'''+matrix+'''
M58 固定中间球面上的 Cauchy 规范避免在未满足 Helmholtz 方程的谱框架上误用曲面积分不变性。精确五维 Hadamard 导数给解析隐函数，逐个首差阶的唯一性从 n=1 开始，保留完整三阶种子和所有后续系数，而非只保留一阶切向。

独立的 [组合论证](composition_scope/COMPOSITION.md) 逐项连接 M58 与 M59：同一个复参数盘、恒等中间带、实际 Eulerian jets、全部 n=0、1、2、3 及后续递归的有限系数范数均得到证明。该组合审读没有增加一个独立 native PASS 数量。

对实际 canonical 系数，设 E_l=(2l+1)!!，alpha 为总场 j/y 分解的 j 系数，d 为出射 h=j+iy 系数。真实入射系数是 z=alpha-d。令

    C_n(T)=sup_l T^l ||alpha_(n,l,.)/E_l||_2,
    R(T)=1/limsup_n C_n(T)^(1/n).

每个 C_n(T) 都有限，但尚无对 n 的充分统一估计。M59 给出 exact entire-incidence iff，并证明实际可整延拓的实参数集要么覆盖整个局部区间，要么测度为零；共同整个空间半径要么为零，要么至少为既有局部解析半径。出射收敛已经闭合，不能再笼统地把入射和出射都写成未证。

## 实际增长攻击与严格反检验

M60 证明最高方位模 m=n+1 的整个递归完全不含任何 n>=4 的五维内图面控制，包括经由低阶场传入的间接项。完整三次边界 profiles、四阶九项负载、所有 l>=m 的投影与 Cramer 公式均保留。解析材料场的完整 Laurent 级数在 z=w/epsilon 下有真实极限，未以有限项或未经控制的复径向代入替代。

一旦实际入射具有共同整个空间半径，该通道的正规波对角生成函数必须是 w 的整函数。出射正则补偿项也在 w 上整，但总出射对角函数只保证在指定圆盘解析。显式复零向量平移偶极子的总场具有有限分支奇性，而入射严格为零，排除了“发现总场奇性便证明入射失败”的捷径。

第二轮 native 实际执行了最高通道有限阶计算和三次边界复碰撞搜索，保存源代码、各次失败/修订及原始输出。这些计算是探索，不是区间证书或无穷阶非消去证明。384 位运算的两组较大截断在 n=24 的正规化最小次数系数 n 次根上均给约 19.0685；逐步 midpoint 重置使它不是区间证书，截断末项比也不是全尾界。其精确新论证、数值稳定性限制和仍缺少的共同延拓域见 [第二轮完整研究](research/native/second_pass/)。一些早期失败 wrapper 从实际补丁与日志重建，已明确标记 reconstructed，不伪称原始逐字节存档。未将有限阶拟合、截断尾比或候选复碰撞冒认为实际全局半径的判定。

第二轮还给出正规化 Cramer 公式的径向渐近、最高通道出射项的 O(n^-2) 根衰减、复度量反射论证，以及反驳“远处碰撞在共同解析域内便自动延续原零面芽”的精确解析例子。它们是已完整阅读的作者侧论证，没有另计 fresh 接受；五个已验证陈述的范围不自动扩张到这些后续附录。现存具体未证输入是：实际两张小参数零面芽，能否在同一经证明的解析域内延续到同一个经认证的非共振复碰撞。仅认证一个远处碰撞点不足以闭合此步。

M62 进一步构造 U_epsilon=U0+sum epsilon^n V_n，其中

    V_n=(x+iy) I_1(n sqrt(x²+y²))/sqrt(x²+y²)
                       · cos(sqrt(1+n²) z).

所有商均有整个幂级数解释。每个 V_n 在 C³ 整并解 Helmholtz；统一解析隐函数构造两张完整的球面径向图零边界，包含两极。其 C^m(B_R) 系数范数的 n 次根精确趋于 e^R，共同全空间参数半径为零。足够小的正 epsilon（0<epsilon<epsilon0）的实际局部场在距离 L=-log epsilon 处有严格 h^(-1/2) 发散下界；全部出射提取系数为零，因此任何另类 entire+outgoing 分解也被排除。

这个例子补上了“精确双零边界”条件，说明它和解析性、每个有限 jet 整一起，仍不足以完成全局入射步骤。它的首阶已不同，因而不匹配全部 canonical 数据，绝不是原题物理反例，也没有判定实际 canonical C_n(T)。控制器另保存了指数载波增长与阶乘幅度的探索反检验；该小稿未计入五个 native 陈述。

## 直接作用于原物理问题的论证

M61 只取无界公共外域可达的共同边界点，不假定全部公共外域连通。相切时，先用单侧边界有限消失阶排除有限阶图面分离，再在可达的开投影集上逐阶微分排除无限平坦分离。结果是同向局部重合并传播至整个对应边界分量；反向可达相切不可能。横截情形由共同首项调和多项式给出法向夹角为 pi 的有理倍数，其分母不超过消失阶；连通的可达横截集合上角度恒定。

证明没有假设障碍边界解析。外部承重输入是 [Kenig–Zhao 的边界频率结果](https://arxiv.org/abs/2102.07281)，其精确假设、四维调和提升和边界法坐标代入已在完整 fresh 检查中核对。[Helmholtz 两超曲面文献](https://arxiv.org/abs/1711.05520) 的完整邻域假设没有被挪用于任意单侧物理边界。

M61 的 exact fresh 输入绑定 physical_mechanism.md 原版。作者后续 physical_mechanism_v2.md 只澄清未证剩余箭头：分类只覆盖可达接触，隐藏接触仍未分类。全部七个引理、证明和最终必要条件定理逐字不变。原版、修订版、实际差异与各自哈希均保留；没有声称修订版获得另一次 fresh 接受。原版及其原生审读末尾的剩余箭头举例不应误读为所有几何可能已穷尽。

严格分离的两张闭合零面以及允许的有理角相交仍然存在于辅助 Helmholtz 几何中；不可从无界公共外域到达的隐藏接触没有被 M61 分类。当前没有用系数一平面入射与出射条件排除原物理同数据对的全部剩余可能。第一轮相位绕数路线与保留的完整 M8/M11 结果比较后，没有重算为新进展。

## 实际运行、保存与接力边界

继续同一 A 作者分支和 PR91。上轮实际提交 1c39ec80bc180dbb1e9bc6250a68c1f6d9ca1ebb 的4168个relay文件已逐字节比对；六个滚动入口有原样备份，其余4162份旧科学材料冻结。新科学材料仅写 continuation_010。Issue89 正文及全部有效补充重新读取，原始先读与初判记录保留；本轮独立 native 初判保存于01:58:35Z，早于其选读旧证明，并有精确字节摘录绑定。控制器的整个接力本身不伪装成未见历史的新实验。

可见数学角色为 GPT-6 Astra / ultra；有效后端映射 UNVERIFIED。使用现有 Rethlas/Horizon 环境，版本及 health/doctor 记录沿用已实际核验的同一运行环境。没有本轮 Lean 定理 build 或公理审计，也没有形式化完成声明。

M59 原生历史清单的一条 live-log 哈希是运行中快照；其余14条匹配，完整终止日志另行绑定，原清单未覆盖。M60 有非终止 after-agent hook 警告，实际请求仍正常退出并返回原生结果；警告原样记录。实际数值脚本失败与修订同样保留，未抹去或改写为成功证书。没有安装升级、购买、控制器兑换重置、额外收费 API、模型降级、B 操作或合并。

原问题继续未决。实际 canonical 非消去/增长，以及允许的物理边界布局如何与原固定平面条件矛盾，仍是不同的未证步骤。后续可沿完整新输入继续检验或换方法，无需先有已验证的新想法；不能只重复已有局部 PASS 或把本轮集中交付算作原题完成。

本文件生成后，才执行实际 Git index/提交树、两级清单、未改动仓库规则及同一 PR91/Issue89 发布与远端读回。最终实际回执保存在 .runtime/publication/continuation010/；这里不在自引用提交内预称这些步骤已完成。
'''
result+='\n本轮两次 native 研究调用的实际终止状态：'+', '.join(x['problem_id']+' exit='+str(x['actual_status'].get('exit_code')) for x in leads)+'。数学结论以各完整证明及 fresh 输入输出为准。\n'
(c/'RESULT.md').write_text(result,encoding='utf-8')
index='# Continuation 010 — complete native verification index\n\nOriginal Goal ACTIVE / UNRESOLVED. Five distinct complete scoped native requests; no Goal or Lean completion.\n\n'
index+='| Submission | Native run / session | Request SHA256 | Native JSON SHA256 | Actual result |\n|---|---|---|---|---|\n'
for name,b in bindings.items():
 index+=f"| [{desc[name][0]}](verification/{name}/NATIVE_RUN_BINDING.json) | {b['run_id']} / {b['native_session_id']} | {b['request_sha256']} | {b['native_verdict_sha256']} | correct, 0/0; actual HTTP completion |\n"
index+='\nEach directory includes exact statement.md/proof.md/request.json, NATIVE_PROMPT.md, actual response.raw.json, native verification.json, complete native_RESULT.md and exact session/source bindings. Conditional hypotheses remain explicit. M59 historical live-log checksum exception is preserved in runtime/M59_COMPLETION.json; terminal bytes are separately bound.\n\n'+matrix
(c/'VERIFICATION_INDEX.md').write_text(index,encoding='utf-8')
issue='''A01 continuation_010 集中报告 — A_INDEPENDENT_RELAY_V1_20260908

**原始 Goal 仍 UNRESOLVED / ACTIVE。** 尚无原始完整三维 C∞ 声软障碍类别、固定同一 k,d 和系数一平面波的完整唯一性证明或精确同复远场反例。Device A，GPT-6 Astra / ultra；B 仍暂停。

本次提交 CURRENT_COMMIT_SHA 继续同一作者分支与 PR91。完整成果：[continuation_010/RESULT.md](https://github.com/ddd99-debug/single-far-field-root/blob/CURRENT_COMMIT_SHA/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/RESULT.md)。

- M58 将全部既定 canonical jets 实现为**同一个真实解析双零边界环域族**。
- M59 完成固定共同球形外域上的自动出射收敛与远场收敛、精确 entire-incidence 系数判据和参数正测度二分。组合论证确认实际族满足全部输入条件；仍未判定其全空间入射增长分支。
- M60 给出实际最高方位模的完整封闭递归及真实解析对角极限，并以精确出射偶极子排除“总场奇性即入射失败”的捷径。第二轮实际有限阶与复碰撞计算已保存，均非无穷阶证书。
- M61 在原物理类别中证明：可达相切迫使同向局部及整个对应边界分量重合；可达横截角是有理 pi 倍数。包含无限阶平坦 C∞ 接触；隐藏接触未分类，分离边界及允许的可达有理角相交尚未排除。
- M62 构造**解析双完整零边界、所有有限 jets 整、但共同全局半径为零**的显式族，并严格排除足够小正参数下任何另类 entire+outgoing 分解。其数据不同于 canonical 首阶，不是原平面物理反例。

五个完整 native fresh 请求实际返回 correct/0关键错误/0缺口，完整陈述、证明、原始响应及接受边界见验证索引。M61 后续修订只澄清隐藏接触的未证范围，引理及定理不变；第二轮新增渐近、复反射及零面芽反检验属于作者侧论证，没有追加 fresh 接受。该数量和本次报告均不等于原 Goal 完成。局部 canonical 族也没有到达系数一平面；已保存的局部 no-plane 论证未被忽略。

同一旧提交4168份relay文件逐字节保留（六个滚动入口原样备份）；M59一条历史 live-log 哈希例外、M60非终止hook警告和数值失败/修订均明示保留。没有 Lean 定理 build/公理审计、安装升级、购买、控制器兑换重置、付费fallback、模型降级、B修改或合并；有效后端映射 UNVERIFIED。

本次 HEAD 的 CI 最终状态待检查回填。
'''
(c/'ISSUE_REPORT.md').write_text(issue,encoding='utf-8')
header=read(c/'baseline_controller/PR_BODY.md').split('本 PR',1)[0]
pr=header+'''本 PR 继续 A 独立接力至 continuation_010。原始完整固定系数一平面波 Goal 仍 UNRESOLVED / ACTIVE。

全部既定 canonical 场与图面 jets 现由同一解析环域族实现。该族的出射场在固定共同球形外域上收敛，远场和正规波补偿项也具有共同参数半径；整个空间入射的存在由精确系数判据及正测度二分刻画，其实际增长分支尚未判定。最高方位模递归剔除了全部高阶五维图面控制，但仍缺实际正规化 Cramer 分子的非消去估计。

直接物理路线证明了无界公共外域可达接触点的相切重合和横截有理角限制，包含任意 C∞ 平坦接触；隐藏接触未分类，分离边界及允许的可达有理角相交尚未排除，未得到完整唯一性。另有显式解析双零边界族，全部有限 jets 整而共同全局半径零，足够小正参数下不能另选 entire+outgoing 分解。这个辅助反检验具有不同首阶，不是原平面反例。

五个完整 native fresh 请求及完整输出见 continuation_010/VERIFICATION_INDEX.md。实际计算、失败/修订、M59历史 live-log 哈希例外及非终止hook记录保留。没有 Lean 定理构建或公理审计；可见配置 Astra/ultra，有效后端 UNVERIFIED。

保持同一作者分支；4168个旧relay Git文件中六个滚动入口备份，其余4162份冻结。新材料只在 continuation_010。实际index/HEAD、两级清单和未修改仓库规则检查在文稿生成后执行，最终回执另存。没有安装升级、购买、控制器重置兑换、付费fallback、模型降级、B修改或合并。

完整入口：research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_010/RESULT.md。
'''
(r/'PR_BODY.md').write_text(pr,encoding='utf-8')
(r/'RESULT.md').write_text('# A01 independent relay\n\n原始 Goal ACTIVE / UNRESOLVED。当前完整研究、接受边界及未证物理条件见 [continuation_010/RESULT.md](continuation_010/RESULT.md)。原固定平面唯一性或精确反例尚未得到。旧科学材料冻结，滚动入口有原样备份。\n',encoding='utf-8')
(r/'VERIFICATION_INDEX.md').write_text('# A01 verification index\n\n当前完整 fresh 输入与实际输出见 [continuation_010/VERIFICATION_INDEX.md](continuation_010/VERIFICATION_INDEX.md)。此前冻结结果见 [continuation_009/VERIFICATION_INDEX.md](continuation_009/VERIFICATION_INDEX.md) 及其历史入口。局部数学与发布完整性检查均不等于原 Goal 完成。\n',encoding='utf-8')
resume='''# A01 continuation 010 — research checkpoint

Original Goal ACTIVE / UNRESOLVED. Contract A_INDEPENDENT_RELAY_V1_20260908;
Device A; visible GPT-6 Astra / ultra, effective backend UNVERIFIED.
Read continuation_010/RESULT.md and VERIFICATION_INDEX.md. All five complete
scoped native requests M58–M62 are terminal. Both native research calls are
terminal; exact actual exits and source/probe records are exported. Never
infer original Goal completion from those exits or local verdicts.

The actual all-jet analytic canonical family now has uniform outgoing convergence on a fixed common spherical exterior and
far-field convergence. Its entire-incidence radius remains unclassified.
The highest channel has an exact control-independent recursion, but no
decisive canonical lower bound. The separate explicit analytic two-zero
family with zero common global radius is NOT the canonical family.
Visible-contact rigidity is proved in the original physical class, but
does not classify hidden contacts and does not exclude separated unequal
components or permitted visible rational-angle crossings. The M61 native
input is v1; v2 only clarifies this residual scope, with all supporting
proofs and the theorem unchanged. Later native appendices are author-side
arguments, not additional fresh verdicts. Local no-plane exclusion is
retained; no unsupported endpoint t=1 continuation is asserted.

Continue from the complete second native research and its precise next
inputs, or change mathematical method. New hypotheses may be tested; no
preverified-idea gate. No B work, installation, upgrade, purchase, paid
fallback, model downgrade or merge. Controller redeemed zero resets.
No Lean theorem build or axiom audit. Historical log/hash exceptions and
failed computations are preserved. C009 and earlier science are frozen.

Previous published HEAD:1c39ec80bc180dbb1e9bc6250a68c1f6d9ca1ebb.
Same author/sprint10d-a01-independent-control branch and PR91.
Final publication/CI/readback receipts are under
.runtime/publication/continuation010/. Inspect actual receipts before
claiming publication completion; the original mathematical Goal is open.
'''
(r/'RESUME.md').write_text(resume,encoding='utf-8')
with (c/'RESUME.md').open('a',encoding='utf-8') as f:f.write('\n\n'+resume)
(c/'STATE_DELTA.json').write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'original_goal':'ACTIVE_UNRESOLVED','complete_native_requests':list(bindings),'accepted_scoped_groups':len(bindings),'original_uniqueness_proof':False,'exact_original_physical_counterpair':False,'formal_theorem_build':'NOT_RUN','axiom_audit':'NOT_RUN','B_actions':False,'merged':False,'native_lead_terminal_statuses':[x['actual_status'] for x in leads]},indent=2)+'\n')
(c/'runtime/FINAL_REPORT_INPUT_BINDING.json').write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),'native_bindings':[{'path':(c/'verification'/n/'NATIVE_RUN_BINDING.json').relative_to(r).as_posix(),'sha256':sha(c/'verification'/n/'NATIVE_RUN_BINDING.json')} for n in bindings],'report_files':[{'path':p.relative_to(r).as_posix(),'sha256':sha(p)} for p in [c/'RESULT.md',c/'VERIFICATION_INDEX.md',c/'ISSUE_REPORT.md',r/'PR_BODY.md']],'publication_checks_claimed_complete':False,'original_goal_completed':False},indent=2)+'\n')
print(json.dumps({'native_completed':len(bindings),'accepted_scopes':len(bindings),'original_goal':'ACTIVE_UNRESOLVED','publication_performed':False}))
