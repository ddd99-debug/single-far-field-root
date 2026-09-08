# 当前独立接力入口：continuation_002

本续轮新增七份完整限定 fresh 检查，均 correct / 0 critical errors / 0 gaps；原始完整目标仍 UNRESOLVED。当前结果、继续状态与运行总账见 [continuation_002/RESULT.md](continuation_002/RESULT.md)、[RESUME.md](continuation_002/RESUME.md)、[验证索引](continuation_002/VERIFICATION_INDEX.md)、[RUN_MANIFEST.json](continuation_002/RUN_MANIFEST.json)。

以下是提交 fc83f5ba0c3761456ffbdbb879a0d53011a98fe0 的历史正文，保留其当时范围；父级旧 RUN_MANIFEST、STATE_DELTA 与图表同属该历史快照，不覆盖本续轮的新状态。冻结证明和输入不变。

---

# A 独立接力 001

TERMINAL_VERDICT = CHECKPOINT
ORIGINAL_A_OR_B = UNRESOLVED
CONTRACT_REVISION = A_INDEPENDENT_RELAY_V1_20260908
CONTEXT_CLASS = FRESH_CONTEXT_POST_REVEAL_REASSESSMENT
MERGED = FALSE

本轮实际推进了新的推导、构造攻击、公共一手文献检索和原生独立验证，
尚未得到原始完整类别的唯一性证明或精确同远场障碍对。下面的限定定理
均不替代原始 Goal；没有添加障碍连通、凸性、嵌套或尺寸条件来宣称终端成功。

## 输入次序与独立初判

读取本机实际 RH 技能、Issue 89 最新正文和有效 dispatch 补充后，校验原题
SHA256 为 a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3。
控制端看到了 Issue 的旧 A 摘要及 A 限定陈述；新原生数学 lead 起初只读原题
与当前流程限制。其初判于 12:04:35Z 保存，哈希为
a5cccbb79d3ccaa1f7e2599d8499d8ff3b33fced858ff81800f795fff52f4196。
选定 A/B 完整材料在 12:05:37Z 才加入其工作区，正文比较发生在随后同一
native session 的受支持 resume 中。初判和实际接触记录均保留，不称完全盲审。

初判从平面波相位非退化得到特征空间重数限制，再以球内复特征函数攻击
“Dirichlet 特征函数必有常相位”。揭示后确认这与 A 既有成果重合，未计作新贡献。
B 的 N16–N19 完整限定证明、原裁决及三份指定僵局文件被用于比较，而非路线指令。
没有预设 B 正确，也没有以必须推翻 B 为目标。

## 实际数学结果

**M1：有限多极的精确排除及其推广失败。** 对指定系数一平面波，任意单一
实中心、任意有限阶出射球面多极之和都不能形成非空 C1 二维零曲面片。
因此任意非空原题 admissible 障碍的物理远场，关于每个实中心平移后，均含
无限多个球谐次数。证明通过模长的半代数约束、Nash 曲面片、相位刚性及
完整抛物面的出射衰减完成。原生 fresh verifier 为 correct，0 errors / 0 gaps。

该结论不能通过光滑逼近推广到无限展开：同一个系数一平面波下，球的有限
散射展开均没有上述零曲面，却在去心空间紧集上 C∞ 收敛到真正声软球总场。
完整无限尾界、独立辐射条件证明和精确边界抵消均已给出。它直接否定了
本轮尝试的截断到无限场的推理，而非提供两个同远场障碍。

**M2：统一定位及限定的有限歧义界。** 由任一参考物理场可给所有同远场
admissible 障碍一个共同包围球；这一定位不要求共同外域连通。若一族障碍
进一步满足两两共同外域连通，则

\[
|\mathcal F|\leq 2^{\lfloor N_{B_R}(k^2)/2\rfloor}.
\]

N_C(k²) 计入所有不超过 k² 的实 Dirichlet 特征值及其重数。整个法向图 collar 可用 collar 自身的谱
计数替代球，且无需图的导数界。证明使用零延拓的联合能量恒等式、物理
相位给出的实虚维数加倍及二元点值编码；未误称零延拓差是全域特征函数。
原生 fresh verifier 为 correct，0 errors / 0 gaps。此界可能大于一，并不排除
孤立的两个候选；两两共同外域连通仍是该计数结论的显式额外条件。

薄 collar／小法向图下的局部唯一性已有 Stefanov–Uhlmann（2004）Theorem 1，
本轮不主张它是新结果。有限检索未找到直接包含上述明确指数界或 M1 的
先例；这不是新颖性认证。详见 literature/ 下的限定一手核查。

**M3：原始类别中的隐藏边界修正。** 不加共同外域连通条件，对零延拓 W_i
和差 v_i=W_i-W_0，本轮推导了以下恒等式。ν_i 从障碍指向外域，
W_i 属于 H¹_loc，q_R 在 B_R 上计算：

\[
B_{ij}=\int_{\partial D_i}\partial_{\nu_i}U_i\,\overline{W_j},
\qquad B_{ii}=0,\quad B_{ij}=\overline{B_{ji}},
\]
\[
q_R(v_i,v_j)=-B_{ij}+B_{i0}+B_{0j}.
\]

非零修正只能来自隐藏的共同外域边界。任意维数的正定压缩矩阵例子及精确局部
双模 Helmholtz 盒子例子说明，已提取的对称性／局部 Dirichlet 条件不强制
有利符号。它们不满足完整障碍散射条件，不能冒充物理反例。该完整限定
命题已获原生 fresh verifier correct，0 errors / 0 gaps。

M3 还证明：若全部物理零延拓场位于有限个族成员零延拓的复线性包络，
每个候选边界均包含于这些基底成员边界之并。有限维前提尚未由原始
物理条件推出。

**计算与来源攻击。** 球面法向导数使用精确全级数、显式尾界及现有 Arb。
扫描只是诊断；一个约 10^-12 的浮点 Newton 残差在精确二进制坐标、10,176 位计算
和无限尾界下得到 |g| = [1.35158665804143058518842114125e-9 +/- 2.11e-39]，
严格不含零。控制端重放与原始输出逐字节一致。该证书只排除那个点，
没有排除附近或全部参数。
另外，显式出射偶极子严格否定“单方向平移射线 O(r^-2) 衰减即可调用
Rellich 判零”的一般推理；该辅助命题已获 fresh correct。对 Ramm 2016／2024
原证明的核查不被表述为原始唯一性定理为假。

有限物理包络到边界之并后的计数又进行了实际尝试。有限胞腔条件下的
2^(M−1) 计数、无共享开边界片子族的线性独立性及球面法向导数的小半径
下界均保存了完整推导，但未包含在四份原生 verifier 提交中，归为
AUDIT_FINDING_ONLY / NOT_COVERED。光滑曲面并可有无限胞腔、改变入射的
代数路径、以及违反完整 Helmholtz 方程的二维包络模型，仅用于攻击推理。
见 [进一步尝试](research/geometric_route/FINITE_SPAN_COUNT_ATTEMPT.md)。

## 第一个未闭合箭头及覆盖

本轮选定的无连通性限制能量推广有一个明确的第一个未闭合箭头：对任意
有限个原始物理同数据障碍，其隐藏边界压缩矩阵
M_ij = −B_ij + B_i0 + B_0j 是否必为负半定。该物理命题尚未证明或反驳，
它是本次所选路线的充分中间步骤，不是原题的新假设，也不是未来研究的
必经路线。即使证成，计数与排除孤立候选仍在其后。

本轮仍未把原始完整物理假设转化成对第二个 admissible 障碍的排除，亦未
构造第二个障碍。有限项到无限项的简单逼近推理已被精确例子否定；有限歧义
到单一解还缺额外论证；在隐藏分支中，联合能量的有利符号及二元点值编码
均未建立。这些是实际推导和攻击后留下的缺口，不是 B 的僵局判断或检索失败
所提供的结论，也不是“不存在新思路”的证明。

RETHLAS_VERIFIED 仅指各完整限定提交。原始目标仍为 UNRESOLVED；最终跨设备
非作者审计／专家认证未运行。Horizon doctor 已实际完成，但没有本轮 Lean
定理构建或公理审计；本轮没有用无关形式化或隐藏物理假设填补上述箭头。

实际 native lead 完成首轮与同会话 continuation；四次 fresh verifier 均已返回。
本次集中交付依据实际推导、精确失败例与上述剩余缺口；不是额度耗尽、
没有预先验证的新想法、B 的旧判断、报告完成或子进程退出。Goal 仍为 active，
原始数学目标为 UNRESOLVED，未调用 complete 或 blocked 更新。

证据入口：

- [M1 完整证明](verification/M1_finite_multipole_v1/proof.md)、
  [M2 完整证明](verification/M2_finite_fiber_v2/proof.md)、
  [M3 完整证明](verification/M3_hidden_interface_v1/proof.md)。
- [四项验证与覆盖](VERIFICATION_INDEX.md)、[计算重放](runtime/SPHERE_REPLAY.json)、
  [运行清单](RUN_MANIFEST.json)、[复核办法](REPRODUCE.md)。
- [失败推导综合](research/FAILURE_SYNTHESIS.md)、[先例核查](literature/FINITE_AMBIGUITY_PRIOR_ART_NOTE.md)、
  [当前续接入口](RESUME.md)。

既有 21 项 policy 回归测试通过；具体输入、JSON、哈希及文件边界复核结果见
VALIDATION.json。B 未恢复或修改，旧 A/B 冻结材料与 main/control 均未写入。
仅继续原 A 分支，更新同一 PR 91 并向 Issue 89 集中报告；未合并或作 canonical promotion。
