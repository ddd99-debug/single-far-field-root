# R019既有entire辅助族对C135强秩候选的精确接口

## 当前项目与这次交接

固定目标仍是PROBLEM.md的一般三维CB单位单平面波唯一性及SC推论；k,d预先固定，完整复FF4，材料/完整边界/自身外域连通，允许任意柄。原目标不改。本任务只检验一个比原目标更强的中间候选，不能换目标或新开物理反例。

你已完成POSITIVE_PATH_RETURN，原生bac853bef83a2581证明严格正光滑化路径（甚至相对固定K一致可比）仍可有精确delta返回；不继续这个已否定推论。main已读最新自然报告worker_report/stage11r2b/20261021T114652Z.md和准确终态。e069ec44db95bf21给完整原CB的N/X入口，97a3c2ad3e87809a给全q首行，但N/X源排除仍未支付。现有唯一验证槽已终态返回，不重送旧对象。

用户11:18补充要求把完整且有原审查的Rethlas成果当高可信研究基线，特别要求用C093—C095正面机制反检验新普适断言。完整R019和原审查链已由sub56读过；sub55随后发现其早期entire辅助族可能已与C135秩一候选冲突。main已全文读两份报告、C135原STATEMENT及R019 K/ModuleII相关原段。这是实际使用既有历史成果，不是质疑或重证整库。

## 唯一问题与完整交付

C135对每一合法严格嵌套CB原几何D_-、D_+定义：Omega=D_+\closure(D_-)，E为全部复Dirichlet k²壳核；同一e的r_e=partial_nu+ e；g_e=(S_+r_e)|D_+。E_ent只含g_e有tempered entire Helmholtz延拓Halpha_e的成员。K={alpha_e:e∈E_ent}，K_d=K∩(span_C{delta_d,delta_-d}+C∞)，A_d(a delta_d+b delta_-d+h)=(a,b)。其T_rank是对全部这样的几何要求dim_C A_d K_d≤1；不是先假设纯p匹配才定义K_d。原目标只是不存在S_+r_e=p，二者不可混淆。

R019 ModuleI K §§1—5及其scoped theorem已完成一个全局entire的旧辅助族：对足够小的非零实t，存在严格嵌套、正距、解析球状的中央原两体A_t、B_t及同一个真实出射s_t，使
  f_t=(1−t)q0(u_t,chi_t)+t p,
  U_t=f_t+s_t
在两整壁精确为零。q0是j0与j3P3的有限复线性组合（原k,d经已给缩放旋转恢复）；K10已精确消去两个实控制。即使只调用此前保留Q1,Q2的增广族，也只增加有限正则球模。不要把这个全局entire前段与最后远环面闭合的局部g混为一谈。

请以原高可信历史结果为起点，做这一个实际承重接口的必要原生gate：核验旧族的一件固定几何是否给
  alpha_t=t delta_d+h_t∈K_d,
  alpha_t^sharp=bar(t) delta_-d+htilde_t∈K_d,
  h_t,htilde_t∈C∞(S²),
从而dim_C A_dK_d=2。清楚支付：有限正则球模的准确smooth-angular密度；真实U_t限制到全壳E；真实r_e与内侧S_+r_e=f_t的符号/域/完整源再现；同一几何的e与conjugate(e)及时间反演的完整平滑散射修正；固定k,d/FF4归一化。不能用外侧出射势代内germ，不删共振或误加别处材料，不仅给形式零壁。

若接口成立，完整结论是C135的普适T_rank及相应普适Gram小o候选不能成立；不是纯p下的CB反例。保留精确较弱出口：alpha_t/t=delta_d+h_t/t，只有h_t/t在**同一变形后几何**的K0=K∩C∞里才能消掉。基球的q0兼容不能搬到变形后pair；不沿t假定同一个几何，不延到t=1。可以直接保留全K_d目标像C²的上界，勿制造有限模式例子表。

若任何源接口失败，给精确原文定位和数学原因，区分实际缺口/范围不匹配/非承重措辞；不得为了保住旧强候选默认否定R019，亦不得为了跟从建议掩盖前提。主问题一般N/X仍open。

## 材料与正确性gate范围

先读expert_guidance/GUIDANCE.md、HISTORY_REUSE_ACK_20261021.md、PROBLEM.md；先查GM/fact防重复。助手输出是建议，不作前件：
- control/launch-20261021/PORTFOLIO_NEXT_INPUT_AUDIT.md（唯一推荐接口与独立进展判断）。
- literature/notes/N_C135_affine_source_interface_20261021.md（量词、源精确定位）。
- control/launch-20261021/C093_C095_POSITIVE_REUSE.md（完整R019/原审查实际阅读覆盖）。

历史原件：
- materials/history-preservation-20261021/by-id/R019.md（最小修订全文，SHA256 cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff）。实际调用为ModuleI K7/K10/scoped theorem及其必要C/N/R/J依赖；source卡列1459—1616等段。先精确读旧输出和必要前件，不重新推导远环面ModuleIII/IV。
- 同包R014、R016、R017、R018、R020及counterexample-evidence/原fresh绑定、两份C093非作者审查、C095修订审查/diff。原完整证明有实际fresh correct/0/0，修订另有准确审查；不是当前新fresh。明确保留1364的Leibniz修正与下游r=0,4空间。
- C135固定镜像materials/rethlas-history-20261021/repository.git，提交3de7b9a1c6c6122a311a12768fd0a25bb47a7029，原路径research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135/publication/archives/final_002/files/math/STATEMENT.md与PROOF.md。精读§§1—4、6；通过git show读取，不看其它项目。它的T_rank本来就未证，原packet001只是一阶delta诊断，不代本次order-zero接口。

原存在定理作为准确external_refs引用并明确版本/假设/原审查范围，按本项目verifier要求完成这次实际调用的gate；不将“无当前fact_id”变成全库重证任务。必要时把所用完整原模块附入证据，复用其原字节而非另开构造。不得靠助手意见或原verdict代替具体数学引用/证明。最终陈述不能隐去未支付依赖；如果只形成条件消费者，应醒目标注条件，并说明该条件的原来源与gate状态，不冒称无条件新事实。

## 历史失败与选择理由

C135的临界H^-1字典、Gram首项和光学/投影式没有上界；只看最终局部g曾漏掉旧全局entire辅助子族。此次是由用户强调的历史正面机制引出的具体量词检验，能决定强候选是否值得继续。它不是紧域近核、数值误差、导数delta或新双壁构造；旧全模迭代已给精确辅助族。当前无需重复Gram计算或穷举别的t。

## 产物、授权与边界

产物写workers/stage11r2b/results/launch-20261021/C135_AFFINE_INTERFACE/：完整STATEMENT/PROOF、精确SOURCE_SCOPE与AUDIT，明确通向较弱pure-p出口的边界。形成完整对象后允许唯一一次原生fact_submit，授权只限这一个新承重接口；没有旧B11/其它对象的提交授权。终态后准确回读绑定，写自然timestamp报告，交main决定下一任务。

保持当前模型/桌面账户。不得新actor、外部写入、改PROBLEM、读其他worker-local memory、接管C158或重开physical-counterpair构造。只调用旧已交付族，不组织新求根、半径/模态/供体/材料管搜索；数学测试场不构成新增物理测量。预计无需计算；若确需数学计算只能pharos compute默认层、脚本和输出在computation/，不得裸脚本。你可用自己合法工作记录，不读其他worker私有记忆。
