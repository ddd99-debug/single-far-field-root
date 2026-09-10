TASK_ID = SPRINT-10D-A01
DEVICE = A
ACCOUNT = ddd99-debug
MODEL = GPT-6 Astra
REASONING_LEVEL = ultra
ROLE = independent author
BASE_COMMIT = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
BRANCH_CLASS = author
RETHLAS_REQUIRED = TRUE
CANONICAL_CONTROL_WRITE = FORBIDDEN
NEW_MATHEMATICS = TRUE

CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
RH_MODE = RETHLAS_ONLY
TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_GOAL = UNRESOLVED
MERGED = FALSE

原始目标仍 **UNRESOLVED**：先固定k>0、d∈S²，使用同一个系数一平面波exp(ikx·d)；障碍为R³有界开集、C∞边界、连通外域，障碍和边界可以不连通；散射场出射，整个障碍边界总场为零，比较完整复远场。尚无完整类别唯一性证明或精确同远场物理障碍对。

**新的物理限制：非空 admissible 声软障碍的远场，对任意展开原点，都不可能只有有限个球谐项。** M103对完整证明返回correct/0 critical errors/0 gaps，根任务于21:20:45.975819UTC全文接受为 **RETHLAS_VERIFIED_SCOPED_M103**。[精确验收](continuation_016/runtime/M103_ROOT_ACCEPTANCE.md)。证明先排除“固定平面波＋有限单中心出射多极子”在紧致光滑完整零曲面上为零：模长约束产生非零代数关系；密集正则片上的指数—代数引理迫使|x|−d·x局部常值；连续性跨越奇异集，再由紧致性排除相位抛物面。独立完整补充处理所有奇异片和递推公式。物理远场推论另用外部展开延拓与中心奇性，并覆盖任意原点。结论排除一个反例构造类别，未排除无限多极子，也不是两障碍唯一性。[完整陈述、原证明与补充](continuation_016/complete_finite_multipole_candidate/STATEMENT.md)、[完整fresh证明和源范围](continuation_016/verification/M103_finite_single_center_multipole_zero_wall_exclusion_v1/native_export/SCOPE.md)

另一条主线是规定forcing决定的完整源及其二阶QTAIL条件。必须区分实际源Ψact、比较源Ψ0=C_b^0−Q C_a^0和一阶辐射部分Ψ1；Q保留导数Legendre展开、全部角壳、两半径、低次数及共轭项，不能换成普通Taylor伸缩。M100–M101已限域接受实际幅度、模型、完整残差恒等式与误差界；尤其Ψ0=Ψ1+E7中的E7单独不足取消模型M1，但当时仍未排除Ψ1=M1+R1中实际R1的相消。模型的符号、单项增长或自由头扰动均不能代替实际全和下界。[M100接受](continuation_016/runtime/M100_ROOT_ACCEPTANCE.md)、[M101接受](continuation_016/runtime/M101_ROOT_ACCEPTANCE.md)

原生explicit_source已实际终结，完整作者K/B/T证明、所有代码版本、失败及222来源映射均保留。其完整B17下界链及E1–E7补充交给M102后，fresh未发现该链未闭合之处；但**整个M102仍是wrong/0 critical errors/1 gap，未接受**。唯一缺口M102-G1是PROOF_BOREL §7所引用历史全阶矩实例的精确定义及两项性质证明没有完整入包。这个判定没有反驳B17，也不能被改写为全包PASS。原始失败保留；这个缺口须按原始定义补齐，后由M104完成，未静默换例。[M102真实判定](continuation_016/verification/M102_complete_explicit_source_borel_and_strong_mellin_countertests_v1/response.raw.json)、[完整作者终态](continuation_016/runtime/native_explicit_source/SCOPE.md)

**完整实际QTAIL失败及全部一阶变化下的二阶障碍已建立，范围是精确定义的辅助仿射入射。** M104和端点修复后的M105R均返回correct/0 critical errors/0 gaps，根任务分别于22:27:35.561401UTC和22:34:33.836333UTC完整接受。根任务再以完整接口证明组成两定理：在初始种子U0=j1(r)χ、j1的前两个正零点a,b及严格入射Iε=(1−ε)U0+εexp(irt)下，对**任何**允许的一阶变化，都不存在满足完整出射方程的实光滑二阶双壁jet；因而所定义的空间C∞、参数C²拉回分支不存在。物理半径为a/k,b/k。[完整组成与精确假设](continuation_016/AFFINE_BRANCH_OBSTRUCTION.md)。这是辅助种子处的局部障碍，未解决原始同一固定平面波问题，没有新的M106运行。

M104完整建立Ψact=Ψ1+M7+H3。H3是无carrier的Taylor阶乘三次衰减整函数，其Borel变换在b附近有界；它不能与carrier-b的E7混淆。完整M7的对数增长O(y^(−1/3))小于完整Ψ1的y^(−1/2)下界，给出实际源型恰为b；实际QTAIL却将迫使型为零，因此所选真实强迫源不满足QTAIL。M102-G1也用同一原始矩定义及完整证明补齐，旧wrong保持原样。[M104完整验收](continuation_016/runtime/M104_ROOT_ACCEPTANCE.md)、[完整陈述和依赖证明](continuation_016/complete_actual_qtail_candidate/STATEMENT.md)

**M105原始提交仍为wrong/1 critical error/0 gaps。** 唯一错误是式(11)把j=m=0纳入严格界而得到0<0；修复不能改写旧判定。[非接受记录](continuation_016/runtime/M105_ROOT_NONACCEPTANCE.md)。M105R只修正该端点：全部j≥m≥0用非严格界，j≥1严格，j=m=0取等号；随后对完整原目标重新fresh审查。它无条件证明所有m的有界逆和完整一阶核，只余Gη=iηh1χ。原算术程序给m=0,…,4共630主元、五个有限头逆界均小于13，以及m=5的123行四项界均小于151/250；解析单调比较和无穷尾证明覆盖任意m，有限数据不替代这部分证明。两份完整源码及七份完整JSON已逐字节恢复，7160个标量值全部核对，独立重算仅两处运行时间不同。[M105R完整验收](continuation_016/runtime/M105R_ROOT_ACCEPTANCE.md)、[完整修订证明](continuation_016/complete_all_m_kernel_endpoint_repair_candidate/PROOF.md)、[端点补证](continuation_016/complete_all_m_kernel_endpoint_repair_candidate/SUPPLEMENT.md)

全核定理还证明gη,r=g_r−2η²y1(r)ρ：只改变次数1，所有高次数及字面QTAIL对η不变，低次数兼容保留。M105R最后分支推论本身明确假设实际QTAIL失败；上述根组成通过完整场的唯一识别证明两个包的所选场、s_l和QTAIL完全相同，再用M104解除该条件，而非把一个旧verdict当数学前提。二阶QTAIL与固定I₃的四阶QTAIL4不是同一条件，未宣称等价；QTAIL4及原始全类别目标仍开放。[原条件接口证明](continuation_016/conditional_affine_composition/PROOF.md)

[相位流反测试](continuation_016/PHASE_CURRENT_ATTACK.md)保留精确非零相位周期，以及辅助球波下c(q)=−q/(q+i)的真实双球变形；这些均不是规定平面波反例。[补充一手文献范围](continuation_016/LITERATURE_POST_SUBMISSION_CHECK.md)保留withdrawn证明及二维介质/裂缝结果的精确限定，未形成原题证明或新颖性优先结论。

早先稳定结论全部保留。M91给出一侧有限消失阶及固定同数据对的有限恒有理角横截约束。M92–M93在真实双球散射场证明临界纬圈存在，并排除其附近全部额外外侧复零点，否定法向导数处处非零的过强假设；没有得到第二完整零边界。M94给出非空连通填充差异域必要界|Q|>8π⁴/(3k³)。M94–M95的辅助球壳种子、改变入射的jet及固定I₃的QTAIL4均按原限定保留。M97R接受三桥、无穷tail、实际源和signed变换；M98接受六组基础及固定δ误差0<κ<δ²/12，M99将相应范围改进为0<κ<δ²/8，并接受good-radii、平移演算和带假设的Mellin端点。路径余项取0<d<3/8；δ固定且独立于N。自由头完整响应的正增长仍不能替代规定ε=0。[全部完整证明、精确范围与验收](continuation_016/VERIFICATION_INDEX.md)

M100–M101以及后续反测试澄清了真实障碍：自由或抽象幅度即使具有相同解析germ、所有小cutoff下的指数余项，也未必有指定负轴行为或相同切向增长常数。这些例子不满足规定forcing及全部二墙方程，均不是物理同远场反例。判断“正指数型”的完整已证Borel判据是：其外部Borel germ不能在C\{0}作单值全纯延拓；不暗示已为实际源构造某个孤立奇点。各独立例子的接受状态只按对应完整提交范围记载。

真实非接受历史不改写：M96 wrong/0 critical errors/1 gap为混合换行字节绑定缺失；M96R修复字节后仍wrong/0 critical errors/3 gaps，三处缺证明后来以新作者完整桥纳入M97R。原M97因usage_limit_exceeded及HTTP500结束，**TRANSPORT_UNCERTAIN / NO_VERDICT**；同内容M97R重试才获限域correct/0/0。M102及M105的本次wrong另行保留，修复不改写原失败。源恢复、过长请求、suffix、长路径及初始计数错误和所有实际修复均有原始记录；进程exit0、局部PASS和导出读回不等于原始Goal完成。

全部作者数学、完整代码、数值报告、失败版本和C015冻结历史保留。最终明确排除244个本地原片：原有2份native.log、Mellin会话50片、explicit平台元数据1份、M99–M103完整记录扩展191片。安全补集逐字节保留允许的完整记录与数学对象；旧原件和旧清单不改，旧native清单在仅公开checkout中不再闭合，由新完整物理校验图及精确补集接管公开范围。原始会话和第三方长原文的具体排除按各SCOPE及分区表记载，公开日志不等于完整原始session。[最终范围修正及完整补集索引](continuation_016/publication_privacy_scope_revision/PUBLICATION_SCOPE_AMENDMENT.md)。M104、原wrong的M105和M105R均有完整正式安全终态出口与独立读回。M105/M105R只对完整数值raw报告使用可逆压缩，数学和两份算术程序直接可读；不能笼统称整个C016未压缩。M94派生引用限定及explicit失败空stdout的.txt别名修复继续保留。[空流原字节修复](continuation_016/runtime/NATIVE_EXPLICIT_SOURCE_EXPORT_ALIAS_REPAIR.json)

未作新C016 Lean编译或公理审计；health/doctor及mathlib修订读回不等于形式化。配置Astra/ultra，backend身份UNVERIFIED；未启动B，root及本代理未兑换卡，未安装、升级、购买、切换额外收费API或合并。用户自行重置的报告保留，不推断实际执行人。最近实际Goal读取仍paused，未操作状态；原数学目标未解。本轮所报数学验收已完成；同一PR91和Issue89自有集中comment的具体提交、CI及远端读回，由实际runtime记录说明，不在数学报告中预写发布成功。

C015共同外包球、法向图局部唯一、有限严格嵌套链、全指数牵引量充分性及Cayley反测试全部保留。相同远场是否迫使全牵引量相等、球内退化及分离竞争者仍开放；平面/多面体或正辅助函数文献不替代原始光滑完整类别。

<details>
<summary>C015已发布入口原文（完整保持；paused是历史观察）</summary>

TASK_ID = SPRINT-10D-A01
DEVICE = A
ACCOUNT = ddd99-debug
MODEL = GPT-6 Astra
REASONING_LEVEL = ultra
ROLE = independent author
BASE_COMMIT = dfe8aca4e31a26fcec01e2a7ee17e499f373e384
BRANCH_CLASS = author
RETHLAS_REQUIRED = TRUE
CANONICAL_CONTROL_WRITE = FORBIDDEN
NEW_MATHEMATICS = TRUE

CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
RH_MODE = RETHLAS_ONLY
TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_GOAL = UNRESOLVED
MERGED = FALSE

本 PR 继续 A 原作者分支至 C015，保持同一固定 k>0、d、系数一平面波、完整复远场及原始三维光滑声软完整类别。数学目标 UNRESOLVED；最后实际 Goal UI 状态 paused，未更改。

本轮给出由完整远场系数定义的有限外包半径，对所有同数据竞争者有效，没有竞争者尺寸先验。粗糙填充差异域的真实 H¹₀ 构造与谱估计给出体积下界 3π²/(2√2 k³)，从而限制差异分支数及严格嵌套链长度。局部法向图唯一性的 endpoint 已是经典结果；数据外包球、局部离散和有限嵌套链仍不足以证明全纤维有限或唯一。非嵌套差异须保留公共外域空腔，缩小零球壁的穿孔域构造不是物理反例。[完整几何证明](continuation_015/geometric_boundary_assembly/PROOF.md)

物理应力推导保留完整加权恒等式，并证明全部指数牵引量 B_D(τ,ω) 确定障碍。第一条缺失桥仍是“同远场 ⇒ 全部 B 相等”；有符号体积能量差不能被丢弃。M89 的解析互易 F_j=(2π/k)A_j 各自在全部分布上注入，相应 S_j=I+ikF_j/(2π) 酉，却有包含 δ_d 的四维差核及精确真实球公共列；第二算子没有构造成障碍。这是对抽象推理的反测试，不是原题物理对。[完整分布与 Cayley 证明](continuation_015/distributional_and_cayley/PROOF.md)

M87 的对称及有限刚体轨道结论限定 Rd=d；M88 精确展示复频率趋近实频时的一阶边界缺陷。M87–M90 均已完成 fresh 核验及 root 全文 scoped 接受，M90 实际 exit 0、correct/0/0。[M90 完整接受记录](continuation_015/runtime/M90_COMPLETE_READ_ACCEPTANCE.md)承载实际证据与导出回执。[研究报告](continuation_015/RESULT.md) · [验证索引](continuation_015/VERIFICATION_INDEX.md)

[C014 冻结结果](continuation_014/RESULT.md)及其[验证记录](continuation_014/VERIFICATION_INDEX.md)完整保留：具体半径 1/k 球对任意原始 admissible 竞争者的刚性不能提升为全类唯一；严格位于 H 以下的紧支撑源零球冠不是物理反例，一般源 CLOSED 仍开。HNS 2008 每点非解析条件与未读 2013 终版、Liu–Sun–Zhang v1 与未读期刊终版继续分开。相位/单极子重推和经典局部 endpoint 不计新突破。

无新 Lean theorem build；可见 Astra/ultra，backend UNVERIFIED。B 暂停且未操作；controller reset 兑换零次，无安装、升级、购买或合并。上一滚动 PR 说明见[原字节备份](continuation_015/baseline_controller/PR_BODY.md)。精确发布 HEAD、未改动的原 policy 检查、CI 和远端回读状态，由实际发布回执及同一 Issue 的集中评论承载；本冻结正文不预写未来提交或成功结果。


</details>
