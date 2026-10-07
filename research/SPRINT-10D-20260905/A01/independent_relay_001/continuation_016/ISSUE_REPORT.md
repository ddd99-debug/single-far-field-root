# C016 集中研究报告

原始目标仍 **UNRESOLVED**：先固定k>0、d∈S²，使用同一个系数一平面波exp(ikx·d)；障碍为R³有界开集、C∞边界、连通外域，障碍和边界可以不连通；散射场出射，整个障碍边界总场为零，比较完整复远场。尚无完整类别唯一性证明或精确同远场物理障碍对。

**新的物理限制：非空 admissible 声软障碍的远场，对任意展开原点，都不可能只有有限个球谐项。** M103对完整证明返回correct/0 critical errors/0 gaps，根任务于21:20:45.975819UTC全文接受为 **RETHLAS_VERIFIED_SCOPED_M103**。[精确验收](runtime/M103_ROOT_ACCEPTANCE.md)。证明先排除“固定平面波＋有限单中心出射多极子”在紧致光滑完整零曲面上为零：模长约束产生非零代数关系；密集正则片上的指数—代数引理迫使|x|−d·x局部常值；连续性跨越奇异集，再由紧致性排除相位抛物面。独立完整补充处理所有奇异片和递推公式。物理远场推论另用外部展开延拓与中心奇性，并覆盖任意原点。结论排除一个反例构造类别，未排除无限多极子，也不是两障碍唯一性。[完整陈述、原证明与补充](complete_finite_multipole_candidate/STATEMENT.md)、[完整fresh证明和源范围](verification/M103_finite_single_center_multipole_zero_wall_exclusion_v1/native_export/SCOPE.md)

另一条主线是规定forcing决定的完整源及其二阶QTAIL条件。必须区分实际源Ψact、比较源Ψ0=C_b^0−Q C_a^0和一阶辐射部分Ψ1；Q保留导数Legendre展开、全部角壳、两半径、低次数及共轭项，不能换成普通Taylor伸缩。M100–M101已限域接受实际幅度、模型、完整残差恒等式与误差界；尤其Ψ0=Ψ1+E7中的E7单独不足取消模型M1，但当时仍未排除Ψ1=M1+R1中实际R1的相消。模型的符号、单项增长或自由头扰动均不能代替实际全和下界。[M100接受](runtime/M100_ROOT_ACCEPTANCE.md)、[M101接受](runtime/M101_ROOT_ACCEPTANCE.md)

原生explicit_source已实际终结，完整作者K/B/T证明、所有代码版本、失败及222来源映射均保留。其完整B17下界链及E1–E7补充交给M102后，fresh未发现该链未闭合之处；但**整个M102仍是wrong/0 critical errors/1 gap，未接受**。唯一缺口M102-G1是PROOF_BOREL §7所引用历史全阶矩实例的精确定义及两项性质证明没有完整入包。这个判定没有反驳B17，也不能被改写为全包PASS。原始失败保留；这个缺口须按原始定义补齐，后由M104完成，未静默换例。[M102真实判定](verification/M102_complete_explicit_source_borel_and_strong_mellin_countertests_v1/response.raw.json)、[完整作者终态](runtime/native_explicit_source/SCOPE.md)

**完整实际QTAIL失败及全部一阶变化下的二阶障碍已建立，范围是精确定义的辅助仿射入射。** M104和端点修复后的M105R均返回correct/0 critical errors/0 gaps，根任务分别于22:27:35.561401UTC和22:34:33.836333UTC完整接受。根任务再以完整接口证明组成两定理：在初始种子U0=j1(r)χ、j1的前两个正零点a,b及严格入射Iε=(1−ε)U0+εexp(irt)下，对**任何**允许的一阶变化，都不存在满足完整出射方程的实光滑二阶双壁jet；因而所定义的空间C∞、参数C²拉回分支不存在。物理半径为a/k,b/k。[完整组成与精确假设](AFFINE_BRANCH_OBSTRUCTION.md)。这是辅助种子处的局部障碍，未解决原始同一固定平面波问题，没有新的M106运行。

M104完整建立Ψact=Ψ1+M7+H3。H3是无carrier的Taylor阶乘三次衰减整函数，其Borel变换在b附近有界；它不能与carrier-b的E7混淆。完整M7的对数增长O(y^(−1/3))小于完整Ψ1的y^(−1/2)下界，给出实际源型恰为b；实际QTAIL却将迫使型为零，因此所选真实强迫源不满足QTAIL。M102-G1也用同一原始矩定义及完整证明补齐，旧wrong保持原样。[M104完整验收](runtime/M104_ROOT_ACCEPTANCE.md)、[完整陈述和依赖证明](complete_actual_qtail_candidate/STATEMENT.md)

**M105原始提交仍为wrong/1 critical error/0 gaps。** 唯一错误是式(11)把j=m=0纳入严格界而得到0<0；修复不能改写旧判定。[非接受记录](runtime/M105_ROOT_NONACCEPTANCE.md)。M105R只修正该端点：全部j≥m≥0用非严格界，j≥1严格，j=m=0取等号；随后对完整原目标重新fresh审查。它无条件证明所有m的有界逆和完整一阶核，只余Gη=iηh1χ。原算术程序给m=0,…,4共630主元、五个有限头逆界均小于13，以及m=5的123行四项界均小于151/250；解析单调比较和无穷尾证明覆盖任意m，有限数据不替代这部分证明。两份完整源码及七份完整JSON已逐字节恢复，7160个标量值全部核对，独立重算仅两处运行时间不同。[M105R完整验收](runtime/M105R_ROOT_ACCEPTANCE.md)、[完整修订证明](complete_all_m_kernel_endpoint_repair_candidate/PROOF.md)、[端点补证](complete_all_m_kernel_endpoint_repair_candidate/SUPPLEMENT.md)

全核定理还证明gη,r=g_r−2η²y1(r)ρ：只改变次数1，所有高次数及字面QTAIL对η不变，低次数兼容保留。M105R最后分支推论本身明确假设实际QTAIL失败；上述根组成通过完整场的唯一识别证明两个包的所选场、s_l和QTAIL完全相同，再用M104解除该条件，而非把一个旧verdict当数学前提。二阶QTAIL与固定I₃的四阶QTAIL4不是同一条件，未宣称等价；QTAIL4及原始全类别目标仍开放。[原条件接口证明](conditional_affine_composition/PROOF.md)

[相位流反测试](PHASE_CURRENT_ATTACK.md)保留精确非零相位周期，以及辅助球波下c(q)=−q/(q+i)的真实双球变形；这些均不是规定平面波反例。[补充一手文献范围](LITERATURE_POST_SUBMISSION_CHECK.md)保留withdrawn证明及二维介质/裂缝结果的精确限定，未形成原题证明或新颖性优先结论。

早先稳定结论全部保留。M91给出一侧有限消失阶及固定同数据对的有限恒有理角横截约束。M92–M93在真实双球散射场证明临界纬圈存在，并排除其附近全部额外外侧复零点，否定法向导数处处非零的过强假设；没有得到第二完整零边界。M94给出非空连通填充差异域必要界|Q|>8π⁴/(3k³)。M94–M95的辅助球壳种子、改变入射的jet及固定I₃的QTAIL4均按原限定保留。M97R接受三桥、无穷tail、实际源和signed变换；M98接受六组基础及固定δ误差0<κ<δ²/12，M99将相应范围改进为0<κ<δ²/8，并接受good-radii、平移演算和带假设的Mellin端点。路径余项取0<d<3/8；δ固定且独立于N。自由头完整响应的正增长仍不能替代规定ε=0。[全部完整证明、精确范围与验收](VERIFICATION_INDEX.md)

M100–M101以及后续反测试澄清了真实障碍：自由或抽象幅度即使具有相同解析germ、所有小cutoff下的指数余项，也未必有指定负轴行为或相同切向增长常数。这些例子不满足规定forcing及全部二墙方程，均不是物理同远场反例。判断“正指数型”的完整已证Borel判据是：其外部Borel germ不能在C\{0}作单值全纯延拓；不暗示已为实际源构造某个孤立奇点。各独立例子的接受状态只按对应完整提交范围记载。

真实非接受历史不改写：M96 wrong/0 critical errors/1 gap为混合换行字节绑定缺失；M96R修复字节后仍wrong/0 critical errors/3 gaps，三处缺证明后来以新作者完整桥纳入M97R。原M97因usage_limit_exceeded及HTTP500结束，**TRANSPORT_UNCERTAIN / NO_VERDICT**；同内容M97R重试才获限域correct/0/0。M102及M105的本次wrong另行保留，修复不改写原失败。源恢复、过长请求、suffix、长路径及初始计数错误和所有实际修复均有原始记录；进程exit0、局部PASS和导出读回不等于原始Goal完成。

全部作者数学、完整代码、数值报告、失败版本和C015冻结历史保留。最终明确排除244个本地原片：原有2份native.log、Mellin会话50片、explicit平台元数据1份、M99–M103完整记录扩展191片。安全补集逐字节保留允许的完整记录与数学对象；旧原件和旧清单不改，旧native清单在仅公开checkout中不再闭合，由新完整物理校验图及精确补集接管公开范围。原始会话和第三方长原文的具体排除按各SCOPE及分区表记载，公开日志不等于完整原始session。[最终范围修正及完整补集索引](publication_privacy_scope_revision/PUBLICATION_SCOPE_AMENDMENT.md)。M104、原wrong的M105和M105R均有完整正式安全终态出口与独立读回。M105/M105R只对完整数值raw报告使用可逆压缩，数学和两份算术程序直接可读；不能笼统称整个C016未压缩。M94派生引用限定及explicit失败空stdout的.txt别名修复继续保留。[空流原字节修复](runtime/NATIVE_EXPLICIT_SOURCE_EXPORT_ALIAS_REPAIR.json)

未作新C016 Lean编译或公理审计；health/doctor及mathlib修订读回不等于形式化。配置Astra/ultra，backend身份UNVERIFIED；未启动B，root及本代理未兑换卡，未安装、升级、购买、切换额外收费API或合并。用户自行重置的报告保留，不推断实际执行人。最近实际Goal读取仍paused，未操作状态；原数学目标未解。本轮所报数学验收已完成；同一PR91和Issue89自有集中comment的具体提交、CI及远端读回，由实际runtime记录说明，不在数学报告中预写发布成功。

C015共同外包球、法向图局部唯一、有限严格嵌套链、全指数牵引量充分性及Cayley反测试全部保留。相同远场是否迫使全牵引量相等、球内退化及分离竞争者仍开放；平面/多面体或正辅助函数文献不替代原始光滑完整类别。

