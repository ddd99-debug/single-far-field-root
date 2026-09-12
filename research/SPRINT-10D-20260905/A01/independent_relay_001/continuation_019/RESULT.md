# C019：实际复交点障碍与耦合修正反测

Terminal verdict: CHECKPOINT.

原始固定 k、固定 d、系数一平面波、三维 C∞ 声软障碍物完整类别的问题仍为 **UNRESOLVED**。本次没有完整唯一性证明或精确物理反例，也没有关闭一个一般物理缺口。此文件汇总明确配置为 Astra/ultra 的原生数学作者与独立 verifier 的结论；外层只负责证据绑定和发布。

## 实际净增量

1. 对已经构造的实际对数径向墙，证明两墙存在无限多个复交点，公共场的成对迹须满足精确整除条件，而实际残差满足该条件。完整陈述与证明见 [S.md](native_phase_004/S.md)、[G.md](native_phase_004/G.md)。这一步说明成对迹的相容性，但没有给出 Helmholtz 逆算子。
2. 对同一构造的所有非零有限活动阶数，证明保持这些墙不变时，不存在非零的全局复全纯公共 Helmholtz 零场。限定条件包括 canonical 第一场、指定二阶修正、高阶内墙半径系数为零、高阶外墙系数为任意实二次式，以及场定义于 C*×Q。完整修订陈述在 [S4.md](native_phase_004/S4.md)，证明在 [A2.md](native_phase_004/A2.md)。实际复交点的法向 Gram 比与零面所需的有理角条件矛盾；不是任意辅助右端的反模型。
3. 实际测试了一种改变几何、具有无限方位支撑的显式平坦修正。它保留全参数射流、实几何可容许性和极点半径，但在所述非特征简单复交点假设下制造两个不同的相切零面，因而也不能承载该类非零公共场。这个条件性反测见 [S3.md](native_phase_004/S3.md)、[proof3.md](native_phase_004/proof3.md)。其他耦合修正没有因此被排除。

计算证书包括完整第一场的 l≥66 尾界及有符号二阶系数。`alln.py` 对 N=1,…,2047 作有向区间检查，另以解析估计覆盖全部 N≥2048；有限段最小虚部绝对值下界大于 6.593020034e−6，无穷段虚部大于 .0009。独立 verifier 实际执行了脚本。完整源代码、逐项区间与原始日志均在 `native_phase_004/`，不是从有限截断推断全模结论。

## 去重修正

以 e08bc68db9459223029c051b941d75ec139c69c1 为比较基线，并保留后续 C018 提交 a4afe4d145dc522ec343deeb6a83ca057eafbf40。M47 已有无限整入射二阶修正与实际三阶远场一致；M48 已有相容的全阶递推、任意有限阶物理实现、端点多项式及完整超几何衰减基球插值。这些不再计为 phase003 的新物理突破。

phase003 的单一光滑平坦族和实际相关残差的对数墙应用另列。当前有效的紧凑比较是 [phase004/RESEARCH_MAP.md](native_phase_004/RESEARCH_MAP.md)，其中保留 ROUND013/C017、ROUND027/联合源片、M46/C016、M70/C017 的四组作用域区别，并说明可选 C015 有限性没有新的紧性估计。旧 PASS 不是证明前提。phase003 中更早的新颖性表述是保留的历史记录，以上修正优先。

## 完整验证与失败历史

phase003 的四次完整提交均收到作用域内 correct。phase004 有三次实际提交：req1 correct；req2 **wrong**（一句错误解释和一项承重依赖缺失）；修订的 req4 correct。req3 只是未发送草稿，其完整条件命题并入 req4，不能计作另一次验证。

req2 的错误是声称去掉一次正则平面波导数会改变 beta；其对 J_b−J_a 的贡献实际上精确抵消。A2 修正该解释，计算不变。C.md 补齐原包遗漏的全阶相容递推与同步截断证明；它属于承重材料，不是新的全阶定理。原 A.md、req2 和 wrong 回执均原样保留。

最终联合提交包含完整 F、G、C、core.py/core.json、alln.py/alln.json、A2 和 proof3，没有用 hash 代替这些证明。精确发送串在 [p4sent.md](native_phase_004/p4sent.md)，请求与回执为 [req4.json](native_phase_004/req4.json)、[resp4.json](native_phase_004/resp4.json)。[绑定记录](execution/phase004/RESPONSE_004_BINDING.json)检查原始字节、返回陈述和双份响应对象一致。原 `proofN.md` 的 Windows 换行重复保留，`exact.json` 说明精确发送串的提取；没有改写实际提交。

## 第一条未证物理箭头

**构造偶极子对在非零参数处的精确耦合延拓，同时具有全局整入射、可容许实墙和实际外域上的非零公共总场，且散射部分出射。**

这是 ultra 作者的当前局部研究箭头，不能替代原始目标。即使完成，仍须到达同一个系数一平面波端点。全局正交化限制方程尚未解决；其讨论见 [REPAIR.md](native_phase_004/REPAIR.md) §1，属于未验证的探索分析。一般物理出射场未必延拓到 C*×Q，因此当前排除结果不能用于原始完整障碍物类别。下一段已续接同一原生会话，由 ultra 数学角色自主选择耦合机制或有根据的场定义域调整。

## 复核、运行与形式化范围

- [完整增量依赖图](DEPENDENCY_GRAPH.mmd)连接两段研究及尚未证明的物理箭头；每段原始依赖图和 STATE_DELTA 原样保存。
- 在新输出目录复制 `native_phase_004/core.py`、`alln.py` 后，以现有 Python 运行 `alln.py`。不需要安装包；不要在冻结目录内重跑并覆盖证书。
- 原生 Rethlas 会话为 `01a09429-b8f7-78d0-977a-047ebcf47f70`，两段均实际 exit 0。主研究、子数学角色和独立 verifier 的 model 与 effort 分别明确设置 Astra/ultra；未暴露的后台实际路由为 UNVERIFIED。[职责配置](execution/roles/ROLE_CONFIGURATION.md)保留原记录；用户补充全文保存在本机。
- 本次 RH_MODE=RETHLAS_ONLY；没有新 Horizon/Lean 数学运行，没有新增形式化定理、公理审计或编译成功声明。此前安装版本信息沿用已发布 C018 实际记录，不声称进行了升级或“最新版”测试。
- 原生作者读取的一手文献包括 Kirsch 的形状导数论文、Leung–Tang 的截断构造和 Cao–Diao–Liu–Zou arXiv:1902.05798 的零线结果；出处文件保留。所需复曲面命题在 G 中直接证明，没有把实直线定理直接移用。完整第三方 PDF/文本、原始检索输出和原生会话记忆仍私有。
- [SOURCE_EXPORT_MANIFEST.json](SOURCE_EXPORT_MANIFEST.json)逐文件记录字节相同的增量物化与私有排除项；公开 CHECKSUMS 只覆盖本公开包。旧冻结文件、B、Goal 和 control 均未修改。
