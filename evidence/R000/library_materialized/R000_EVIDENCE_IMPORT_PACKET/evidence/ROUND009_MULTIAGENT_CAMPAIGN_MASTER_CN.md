# ROUND009：三维光滑声软障碍物单远场问题——多代理终局攻关主文档

> **审计日期**：2026-08-18  
> **终局状态**：`EXACT_OPEN_CERTIFICATE`  
> **终局晋升**：`TERMINAL_UNIQUENESS = NOT_PROVED`；`TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED`  
> **对象**：固定 \(k>0\)、固定 \(d\in\mathbb S^2\)、一个真实平面波、全孔径复值远场；障碍物有界、\(C^\infty\)，且外域连通。

---

## 1. EXECUTIVE VERDICT

本轮没有获得一般全局唯一性证明，也没有构造同一真实平面波下的两个不同光滑障碍物反例。因此唯一合规裁决是 **C：`EXACT_OPEN_CERTIFICATE`**。这不是“数值上仍未决定”的状态报告，而是下面三件事的严格合取：

1. 给出并证明本项目当前最强的无条件必要定理——**实心外包络—完整结点腔定理**；
2. 对全部登记路线族分别给出可复查的定理、反例压力测试或首个失败机制；
3. 把所选全局唯一性正向证明链压缩到一个、且仅一个全局红边，并明确
   它是比终局更强的充分命题，绝不伪称等价；反例与局部 Herglotz 路线
   的门只登记为 route-level blockers，不冒充第二条全局首箭头。

最强无条件结论如下。若两个不同障碍物 \(D_1,D_2\) 对同一 \((k,d)\) 有相同远场，令

\[
\Omega_\infty=\operatorname{unb.comp}
\bigl(\mathbb R^3\setminus(\overline D_1\cup\overline D_2)\bigr),
\qquad K=\mathbb R^3\setminus\Omega_\infty .
\]

则对至少一个 \(i\in\{1,2\}\)，集合

\[
A_i=K^\circ\setminus\overline D_i
\]

非空；其每个连通分支 \(G\) 都满足

\[
0\ne u_i|_G\in H_0^1(G),\qquad
(-\Delta_G^D-k^2)u_i|_G=0,
\tag{1.1}
\]

\[
\dim_{\mathbb C}\ker(-\Delta_G^D-k^2)\ge2,
\qquad \lambda_1(G)<k^2,\qquad \lambda_3(G)\le k^2,
\tag{1.2}
\]

\[
G\subset B_R\Longrightarrow kR\ge j_{3/2,1}=4.493409\ldots,
\qquad
|G|>\frac{8\pi^4}{3k^3}.
\tag{1.3}
\]

同一个外包络内这样的连通分支只有有限个；并且

\[
G\subset\{a<x\cdot e<a+w\}\Longrightarrow w>\frac\pi k,
\qquad
\operatorname{diam}G> \frac{2^{4/3}\pi}{k}.
\tag{1.4}
\]

而且每个 \(G\) 必经一块非空、光滑、暴露于公共无界域的第二障碍物边界片；在该片上，其内侧特征函数与公共外场具有相同的法向迹，并且该复法向迹的实、虚部在任意非空开子片上线性无关。真正横截的暴露边界交点只能落在公共场的一阶奇异结点集。

这把一个可能的反例压缩为一个非常特殊的对象：**接到另一障碍物、携带秩二公共 Cauchy 法向迹、且在 \(k^2\) 至少二重的容量完整平面波结点腔**。但二重谱、体积、附着和 Cauchy 秩条件尚不足以排除它；球与球壳多重模态是明确的谱论压力测试。

对球壳基点还得到一个新的、真正开放邻域结论：任意同心严格嵌套球对
\(B_a\Subset B_b\) 都有一个 \(C^{2,\alpha}\) 邻域，其中不存在同一真实
平面波下的严格嵌套同远场对。证明使用固定 Riesz 谱簇的外法向迹空间，
而不是 generic 简谱或形式 Lyapunov--Schmidt。这个局部结论不覆盖远离
球壳、相交或非嵌套的障碍物，因此不晋升为 A。

```mermaid
flowchart TD
    A[同一真实平面波的完整复远场相同] --> B[只在公共无界域中场相同]
    B --> C[实心外包络 K]
    C --> D[容量完整差域分支 G]
    D --> E[H0^1 Dirichlet 特征函数]
    E --> F[Re/Im 独立，重数至少 2]
    F --> G[lambda1 / lambda3 / 包围球 / 体积障碍]
    D --> H[暴露光滑片 + 秩二公共法向迹]
    H --> I{UA-GLOBAL-001: 排除所有物理平面波结点腔?}
    I -. GLOBAL_UNPROVED .-> P[PWNCE]
    P -->|PROVED| J[TERMINAL_UNIQUENESS]
    E --> K[若边界可光滑闭合则可形成竞争障碍物]
    K -. ROUTE_LOCAL: 真平面波匹配未构造 .-> L[TERMINAL_COUNTEREXAMPLE]
```

本轮还严格排除了下列捷径：

- 同心球或偏心球不可能是所求反例；
- Herglotz/Runge 逼近不保持复零超曲面，不能把热核反例闭性传到 \(\delta_d\)；
- “Borel entire”不推出 \(L^2\) Herglotz lift；
- 无真实轮廓 Landau pinch 不推出 Borel entire；
- \(|m|=1,2,3\) 的 \(O(2)\) 对称性只把每块降成一个代表测试，不自动 lift，也不自动 nonlift；
- reciprocity、酉性、固定能量逆源复化都没有把一个散射列补成全散射算子。
- 屏蔽内腔的“空心球壳—实心球”只在允许非连通外域的字面大类中构成
  反例；本文件的 admissible 类已明确要求外域连通，所以它不能晋升为 B。

续跑又把三类此前未覆盖的机制送入“推导—非作者敌审—压力测试”闭环：
界面源同调、解析结点分支/ownership seam、以及应力张量与辐射力。
所得严格增量是：完整 pocket 的零延拓界面源彼此线性无关；严格暴露的
光滑边界片事实上自动实解析；每个 pocket 满足矩阵值平移、旋转和
Pohozaev--virial Ward 恒等式；真实平面波散射还满足严格的 radiation-force
cone。它们分别杀死了朴素 source-homology 消去、仅凭局部解析性消 seam、
以及仅凭 fixed-\(k\) virial 闭合的捷径，但都没有排除第 12 节的全量词结点腔。

基于这些阻断又启动了第二代三个此前未覆盖的机制：相对
Wigner--Smith 频率 crossing、connected-exterior 结点通道手术、以及
closed ownership seam 的全局拓扑/反射群分析。三个机制均经新的非作者
敌审。它们分别给出严格正的 \(k\)-crossing、regular-mouth flat-peel
不可能性、以及横截 seam 的有限阶与有理角量子化；同时，幺正秩一模型、
半球壳 Herglotz 压力例和正交两球模型又精确说明这些局部结论仍不足以
关闭固定单频真实平面波的终局量词。

本次继续运行又覆盖了三个此前未登记的机制族，并逐一交给非作者敌审：
容量口袋的复相位流与远区 backflow、同焦旋转椭球的精确分离谱、以及
固定频率无穷远的角向微局部不变量。相位流给出每个物理结点腔都必须在
一个固定有界区内出现逆入射方向流，却没有符号矛盾；长、扁同焦旋转椭球
族则得到对所有真实平面波方向的严格全局排除；角向
\(\operatorname{WF}/\operatorname{WF}_A\) 被证明只看见自由点质量而
丢弃解析余项的精确值。敌审同时修正了一个重要作用域：物理 scattering
wavefront 能检测非零 outgoing residual，只是不能由这一列识别障碍物。

同时，本轮逐页审计了一个明确声称已经解决 fixed-\(k\)、fixed-angle
问题的 2024 年终局候选。其第一条错误等式是由单入射总场的远源首项
推出有限源点 Green 核相等；横向 outgoing 偶极核给出精确反模型。
因此该论文不能把本文件的状态从 `EXACT_OPEN_CERTIFICATE` 晋升为 A。

又恢复并逐页审计了一个 2016/2017 年的一般单平面波唯一性终局声称。
其 sound-soft 证明在接触边界拼接与差域完整零迹处已有独立缺口；决定性
假推论是“Dirichlet 本征函数必须实值”。正确结论只是本征空间有实基，
而物理 pocket 的实、虚部反由 UCP 与平面波渐近强制线性无关。该证明被
撤销，但预印本命题本身没有因此被证明为假。

---

## 2. TARGET HASH

哈希对象是输入文件中从第一行

```text
==================================================
TERMINAL TARGET CONTRACT
==================================================
```

开始，到句子 `identified first unproved arrow.` 所在行结束的原始
UTF-8 文本；不含其后的空行、下一条分隔线和
`FROZEN CERTIFIED LEDGER`。换行规范化为 LF，并在对象末尾保留一个
LF。对象共 **1501 bytes、58 行**。

```text
SHA-256 = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
```

对应量词不可改写为 Herglotz、phaseless、有限观测、多频或多入射：

\[
\forall k>0\ \forall d\in\mathbb S^2\ \forall D_1,D_2\in\mathcal A:
\quad
u_{D_1}^\infty(\hat x;d,k)=u_{D_2}^\infty(\hat x;d,k)
\ \forall\hat x
\Longrightarrow D_1=D_2,
\tag{2.1}
\]

其中 \(\mathcal A\) 是所有有界 \(C^\infty\) 声软障碍物且
\(\mathbb R^3\setminus\overline D\) 连通的类。

### 2.1 独立材料哈希登记

下表对本次收到的八份原始 UTF-8 文件逐字计算 SHA-256。审计代理只看到
中性标签 `A`--`H` 及中性路径，没有得到作者、窗口类型或本表中的原文件名。

| 中性标签 | 原文件 | 行数 | bytes | SHA-256 |
|---|---|---:|---:|---|
| A | `BLIND_UNIQUENESS_MECHANISM_PACKET(1).md` | 459 | 22012 | `cef35f76767ae56019bf8f88c6940dc89bca22b5b709fd04d091fcda0694d593` |
| B | `BLIND_COUNTEREXAMPLE_MECHANISM_PACKET(1).md` | 503 | 22729 | `6010f48f8d8b007fd117c6d7159e74dbd42373c58d94bf461fe6d37146d03ec8` |
| C | `BLIND_NEUTRAL_MECHANISM_PACKET(1).md` | 579 | 27043 | `b7cb7858479a7115f4ec21a8e888ca23e851c7c77d3118fa1016becc043b6cc6` |
| D | `SEMIBLIND_M0_RANGE_PACKET(1).md` | 769 | 20306 | `bd543f5d518351bca3301c16bb7f784724c01839bf0d19daabe3fa84d1afb56a` |
| E | `PAIR009_FRONT_EDGE_MASTER.md` | 578 | 15971 | `d8450a90ea6254a2220c6f86a845ffbe5b8a4dab24e4df2213d0cb4a9d8ba09e` |
| F | `BIN_DERIVATION.md` | 718 | 18455 | `1b9af1fdbcc0aa21565f5064bc06d2e98caaab09d95affab0ea7b4297c5f67c0` |
| G | `BIN_TAIL_PROOF.md` | 286 | 5889 | `21ad90c4ee418337d58b2ce4392c8995d35ebb3aed8d35fbcbcc80744321f5c8` |
| H | `BIN_FIRST_UNPROVED_ARROW.md` | 137 | 4383 | `f132ca261a87698548200ab61f33f66de914b994592830f66af19d360225743a` |

本次修改前主文档的 SHA-256 为
`b0e063ca60f6cf55bf84c280a1490ba903372c09565fae1715334f28ac0ec4a6`。

### 2.2 逐包机制分类

| 标签 | 主分类 | 经审计可保留的核心 | 被拒绝或阻断的部分 |
|---|---|---|---|
| A | `MERGEABLE` | 非 Lipschitz 零延拓、完整差腔有限性、嵌套迹门、零延拓逆源因子 | universal trace nonmembership 未证 |
| B | `MERGEABLE` | disjoint、球族、平移与固定拓扑 \(C^1\) path 排除 | 主动层源仍停在精确 Cauchy match |
| C | `NEW` | Riesz 谱簇给同心球壳对的开放唯一性邻域；\(\lambda_3\) 与几何强化 | 空心壳反例因外域不连通而 `ALREADY_REFUTED` 于本目标类之外 |
| D | `BLOCKED_AT_EQUIVALENT_LEMMA` | Hartman--Wilcox 精确门及 lift/nonlift 分离 witness | 两个模型 witness 均不决定实际 fixed-\(s\) Kato target |
| E | `MERGEABLE` | standing edge 的正号修复与正确 Landau 方程 | 文称区间证书的脚本/JSON 未随附，故不认证数值框 |
| F | `MERGEABLE` | fixed-domain edge PDE、Jacobian、flux 代数 | Krawczyk/4096 计数仅有打印结果，降为条件数值 |
| G | `MERGEABLE` | explicit standing field 的解析无限尾 majorant | 不得转移到 transverse Kato branch；外部脚本不可复放 |
| H | `BLOCKED_AT_EQUIVALENT_LEMMA` | 精确指出 Kato complex-tube/all-mode-tail 缺桥 | “唯一算法/唯一合法顺序”过强；只能作为一套充分实现 |

没有一包通过 `TERMINAL_CANDIDATE` 门；因此交叉授粉只使用表中已经由至少
两个非作者审计通过的子机制。

---

### 2.3 自主续跑与终局候选审计哈希

下列文件在合并前逐字冻结；其中 G6/G8 是新机制，G7/G9 是未参与原推导
的敌意审计。
本次续跑启动时主文档 SHA-256 为
`82e88731d89bbf77c782a6176dd88d52d85106b2894f3085ef630ee8063b7855`。
运行门再次触发、启动 G11 前的持久化 master SHA-256 为
`c12e5b4cebfa59ab85be285a87de654d3fb717105e2413237854ff5b5be09364`。

| artifact | lines | bytes | SHA-256 |
|---|---:|---:|---|
| g6_interface_homology.md | 703 | 21181 | 6b4a94e6543c203f37d77b4a366e8d1d2d5176caf7f37bc876812d81557e72f0 |
| g6_nodal_branch_rigidity.md | 520 | 17693 | 4fb192cd66ce44ec4536e8baf3a135e1dfafdc00ef080941622d990ce050d1e6 |
| g6_stress_tensor.md | 826 | 21886 | f62eb57c660769d8d2bf9ed41c50ecfdbf8be8e96782581f240861b5b01128ac |
| g7_audit_interface_ramm.md | 632 | 17884 | b7fe7693bd839d52b5f7a0fc6e70bd87da4ce65c4451cc247b90bab5f78c0c77 |
| g7_audit_nodal.md | 414 | 18047 | ad2dfb642dd41ce890dabb00da6e1512686e9a5e2c4e2a59522073e0bc350287 |
| g7_audit_stress.md | 420 | 13414 | 1ccb352f9c8bb2d67c3c6f7327d9d9593747e6d20c0a276b43f9244dcd72a5e2 |
| g8_wigner_smith.md | 886 | 20094 | 765f36ad1e2f8ef2ad863be5736b7b71890d459cc0de4ed9829a33353a01d7c0 |
| g8_nodal_tunnel.md | 661 | 21255 | caa226ac6160d804e5bc8239f54e2e6ad2fc1c67d84ebe225ea5426f5a272c66 |
| g8_global_seam_topology.md | 753 | 24213 | cecb7b286aa0ed68e0879b165cc7b3c123310a33eb63760fbd841f7aa54f0793 |
| g9_audit_wigner.md | 475 | 12128 | 9cdccdbdb9f90260095d7ea2e46b5afae54aed460fbf756f7ccbee192f832ca9 |
| g9_audit_tunnel.md | 313 | 9771 | a2d42091579a59cec84c49c813399e21af34aeaff61d897aab4764e28ed25b61 |
| g9_audit_global_seam.md | 295 | 10773 | caa29a9ef4537a26f30c4b8a31b888b06e3cc861943e744a66ff00e217df45bb |
| g10_master_math_audit.md | 18 | 1394 | dbb37863095787d746598578d5bd6a85b766cdeebde624dd0ddd5f5eb612cb4e |
| g10_master_protocol_audit_initial.md | 114 | 10903 | 5767ebd3f7f51e85d9a3ead59f10cb5b1a61013dc54c5dd2c1d19a434a15d27a |
| g10_master_protocol_audit_final.md | 103 | 7833 | 529662dc18c465b95f065a52aab9a661ae705b65d3e7b33eed061045e63b2695 |
| g11_phase_current.md | 751 | 20152 | 9219a1fcfa20190e6397deb975a64f64821eed27ab383f3acbc1185edec6a487 |
| g12_audit_phase.md | 142 | 3657 | e5fef575fa26c0e31b2c0f97228153e4d1520829bef884dde9854b07363c5a14 |
| g11_separable_ce.md | 734 | 20930 | 672e7a6353ba54d48fa8946b7468495904bb57ecf2094d71ec401e63a4ad66d0 |
| g12_audit_separable.md | 182 | 8663 | d3acf4e40f1c6c3e1dc331a31c4d4460c8f69edc13ec2a16c47cde7e24112a1e |
| g11_microlocal_infinity.md | 634 | 19410 | d355e9f924299cd4fea2c21aa9c1ea4d1d3b287720a1c38b5b3fc99cae080706 |
| g12_audit_microlocal.md | 283 | 12131 | a0cf2119bbd0ffe52d8923209b5aa4c394013ef32388457509df4ee1ea261489 |
| g11_liu2016_audit.md | 104 | 4190 | 435f768e6e4d614059e6b07594f90c2f1f7a698d983e366028f72e417008627f |
| g12_audit_liu.md | 140 | 9870 | 4c7fbbb1cd2fb8d1bb785308730ad1c68d9281978f664cd7a60d883d53b5e04b |

独立终局声称的原始 PDF 与抽取文本也冻结为：

| source artifact | archived path | LF count | bytes | SHA-256 |
|---|---|---:|---:|---|
| Ramm 2024 publisher PDF | `campaign009_artifacts/sources/ramm2024.pdf` | 2088 | 190304 | `3ad2570a410c477a68ea84450310f125244a37bbb2e275adb80b6b580d0237c2` |
| Ramm 2024 extracted text | `campaign009_artifacts/sources/ramm2024.txt` | 151 | 9208 | `aaf48c272986e491900d2635156a8a9dd44ecf954898aecc1124e6c7e2b7b69c` |
| Liu 2016/2017 repaired arXiv PDF | `campaign009_artifacts/sources/liu2017_repaired.pdf` | 1662 | 125355 | `fe8941b3b5724e7d07bd0952a763df24e966176f62c092e8ecf6adef3626424d` |
| Liu 2016/2017 extracted text | `campaign009_artifacts/sources/liu2017.txt` | 428 | 33218 | `9c3f39310b7e0c269027fb8280845391e951de04781e64bde415157282e29b20` |

PDF 的 `LF count` 只是对归档字节流中换行字节的机械计数，不是页数。

为使第三方不依赖临时目录，八个 packet、上述 G6--G12 报告及两组终局
声称 PDF/text 已复制到工作区 `campaign009_artifacts/{sources,reports}/`；每个
副本的 SHA-256 与本节登记值逐字一致。P1--P3 早期匿名审计只保存在会话
transcript，没有伪称为离线可复放 artifact；最终放行依赖已归档的
G7/G9/G12 非作者审计、G10 全文件双审以及后置 G13/G14 全文件复核。
Library 的上一版本保存 pre-run
master，故 checkpoint hash 可由版本历史核对，而不是冒充本地 snapshot。

---

## 3. CERTIFIED LEDGER DELTA

### 3.1 本轮新增并保留

| ID | 新增结论 | 状态 |
|---|---|---:|
| `D-ENV` | 完整对象必须用 \(A_i=K^\circ\setminus\overline D_i\)，不能直接用原始 \(D_j\setminus\overline D_i\)；后者会漏掉 union 的隐藏有界补域 | **CERTIFIED** |
| `D-ATTACH` | 每个完整结点腔必通过一块非空暴露光滑片接到另一障碍物 | **CERTIFIED，双审计见第 8 节** |
| `D-CAUCHY2` | 暴露片上的公共 Neumann 迹之实、虚部在任意开片线性无关 | **CERTIFIED** |
| `D-CROSS` | 暴露零面的非平行横截交点若有共同一阶迹，则该梯度为零 | **CERTIFIED，限一侧 \(C^1\) 迹量词** |
| `D-SPHERES` | 不同同心球、不同心球都不能形成真实平面波反例 | **CERTIFIED** |
| `D-HW` | Hartman–Wilcox 常数为 \(8\pi^2/k^2\)，且判据与球心无关 | **CERTIFIED** |
| `D-BF` | Borel entire 与 \(L^2\) lift 是两道独立门；给出球面 ultraanalytic entire-but-nonlift 压力例 | **CERTIFIED** |
| `D-MBLOCK` | 每个 \(\lvert m\rvert=1,2,3\) 块由 \(O(2)\) 不可约性严格二择一；测试一个代表即测试整个块 | **CERTIFIED REDUCTION；lift 未决** |
| `D-FINITE` | 同一完整隐藏域中的结点腔连通分支只有有限个；依据是任意有界开集上 \(H_0^1\hookrightarrow L^2\) 的紧性，不是边界拓扑有限性 | **CERTIFIED，三审计** |
| `D-SPEC3` | 每个连通秩二腔满足 \(\lambda_1<k^2\) 及 \(\lambda_3\le k^2\) | **CERTIFIED** |
| `D-GEOM2` | slab 宽度 \(w>\pi/k\)，且 \(\operatorname{diam}G>2^{4/3}\pi/k\) | **CERTIFIED** |
| `D-DISJOINT` | 若两个闭障碍物不交且公共外域连通，则不可能单远场相同 | **CERTIFIED** |
| `D-PATH` | 固定拓扑、时间 \(C^1\)、空间至少 \(C^3\) 的 isoscattering 嵌入路径只有切向重参数化 | **CERTIFIED，严格限作用域** |
| `D-CLUSTER` | 每个同心严格嵌套球对有一个 \(C^{2,\alpha}\) 邻域不含严格嵌套同远场对 | **CERTIFIED LOCAL UNIQUENESS** |
| `D-SEPARATE` | 小解析双结点 sheet 可有 finite-mode lift，也可有 entire-but-nonlift；“解析结点几何”本身不决定 HW range | **CERTIFIED PRESSURE TEST** |
| `D-EDGE-SIGN` | standing edge 的 \(C/r^2\) 项取正号；Landau 方程为 \(r(1+S^2)+2SC=0\) | **CERTIFIED SYMBOLIC；数值根框未复放** |
| `D-IFACE-PIVOT` | 所有完整 pocket 零延拓源 \((\Delta+k^2)E_G(u_i\rvert_G)\) 复线性无关；实、虚拆分后实线性无关 | **CERTIFIED，非作者敌审；限完整 pocket/有限常系数** |
| `D-NONRADIATING-SURFACE` | 不同同远场对产生非零 \(W\in H_c^1\) 与非零曲面源 \(\mu=(\Delta+k^2)W\)，但 \(\widehat\mu\rvert_{k\mathbb S^2}=0\) | **CERTIFIED；nonradiating 不等于 source cancellation** |
| `D-HOMOLOGY-DEGREE` | scalar cell 系数是 dual graph 的 \(0\)-cochain；零 jump 看 \(H^0\)，不是 cycle space \(\ker B^*\) | **CERTIFIED WITH SCOPE LOCK** |
| `D-NODAL-ANALYTIC` | 单一双侧解析 Helmholtz germ 的 \(C^\infty\) 结点超曲面必解析；两个既存正则解析结点面不能相切 | **CERTIFIED LOCAL，修复 \(L^2\nmid P_m\) 证明后** |
| `D-EXPOSED-ANALYTIC` | 严格暴露且距另一障碍物正距离的光滑边界片自动实解析 | **CERTIFIED LOCAL** |
| `D-POCKET-WARD` | 在 \(\partial^*G\) 上成立 rank-two 平移、旋转、伸缩矩阵 Ward 恒等式，伸缩 Gram 右端严格正定 | **CERTIFIED AFTER REDUCED-BOUNDARY REPAIR** |
| `D-FORCE-CONE` | 对真实平面波，\(\frac12\int_{\partial D}\lvert q\rvert^2\nu=k^2\int_{\mathbb S^2}(\hat x-d)\lvert f\rvert^2\)，故沿 \(d\) 分量严格负 | **CERTIFIED** |
| `D-SHELL-VIRIAL` | 严格嵌套同远场对力/力矩相同，但 Hermitian virial 相差 \(2k^2\int_\Omega\lvert u\rvert^2>0\)；holomorphic 版本测量 \(\partial_k f(-d)\) 差 | **CERTIFIED；需要 \(k\)-jet，不能用于 fixed-\(k\) 闭合** |
| `D-RAMM-DIPOLE-BLOCK` | 单方向远源首项在对称双 outgoing 核上有无限维盲空间；横向偶极在中央射线为零、bounded offsets 上为 \(O(t^{-2})\) | **CERTIFIED PROOF-OBSTRUCTION；不是障碍物反例** |
| `D-NO-FLAT-PEEL` | 嵌套且局部保留旧壁的 regular-mouth \(C^\infty\) 通道手术，因平坦 Cauchy jet 与边界 SUCP 不可能保持同远场 | **CERTIFIED WITH SCOPE LOCK** |
| `D-CORNER-TUNNEL` | 半球壳与实心球对 finite-mode \(j_1P_1\) 入射有相同零远场且前者外域连通 | **CERTIFIED PRESSURE TEST；仅 Lipschitz 棱、非平面波** |
| `D-RELATIVE-WS` | 对严格嵌套 equality channel，relative Wigner--Smith crossing 等于 \(k^2(4\pi^2)^{-1}\) 乘壳层 \(L^2\) 质量，并严格为正 | **CERTIFIED AFTER THIRD-GENERATION AUDIT** |
| `D-PLANEWAVE-CROSSING` | 真实平面波零列的光滑核对角满足 (7.43)，故固定形状/方向的命中波数局部孤立 | **CERTIFIED；不是 fixed-\(k\) 唯一性** |
| `D-SEAM-TRANSVERSE` | 实际横截 outer seam 上场为有限阶临界零；二面角为 \(p\pi/q\)，并沿每条连通 seam circle 恒定 | **CERTIFIED AFTER NOTATIONAL REPAIR；仅横截量词** |
| `D-SEAM-TOPOLOGY-PRESSURE` | 正交两球给闭光滑面、各自及 union 外域连通、可缩 solid hull 但单条闭 seam | **CERTIFIED GEOMETRIC PRESSURE TEST** |
| `D-SEAM-PDE-PRESSURE` | \(J_m(\alpha\rho)e^{im\varphi}\sin(\beta z)\) 给 exact closed-seam Helmholtz germ 与开片 Neumann 秩二 | **CERTIFIED LOCAL PRESSURE TEST；非散射反例** |
| `D-CAPACITY-CURRENT` | 每个容量结点腔的零延拓相位流分布无散，且 \(\int_GJ=0\) | **CERTIFIED AFTER G12 HOSTILE AUDIT** |
| `D-POCKET-BACKFLOW` | 真实平面波远区 \(J\to kd\)，故每个容量结点腔在统一有限球内含 \(d\cdot J<0\) 点 | **CERTIFIED NECESSARY CONDITION；无符号闭合** |
| `D-REGULAR-SHEET-NODEGREE` | 正则解析 Dirichlet 面上 \(J=\rho^2\operatorname{Im}(\bar c\nabla c)\)、\(\partial_\nu\arg c=0\) | **CERTIFIED；phase-degree 路线被压力例否定** |
| `D-SPHEROID-FULLMODE` | 同一长或非退化扁旋转椭球坐标系中，两张不同同焦坐标面不可能对任何真实平面波同远场 | **CERTIFIED LOCAL FAMILY, ALL DIRECTIONS** |
| `D-ANGULAR-MICRO-NOGO` | \(S_D-I\) 为角向解析平滑；球面 \(\operatorname{WF}/\operatorname{WF}_A\) 不测解析列的精确零值 | **CERTIFIED AFTER SCOPE REPAIR；physical sc-WF 除外** |
| `D-LIU-SPECTRAL-BLOCK` | “Dirichlet 本征函数必须实值”为假；实际物理 pocket 的实、虚部必独立 | **CERTIFIED PROOF-OBSTRUCTION；不判定定理真值** |

### 3.2 历史公式修复

定义 Bessel–Fock 空间

\[
\mathscr F_K=
\left\{F\in\mathcal O(\mathbb C):
\|F\|_{\mathscr F_K}^2
=\frac2\pi\int_{\mathbb C}|F(z)|^2K_0(2|z|)\,dA(z)<\infty\right\},
\tag{3.0}
\]

其中 \(K_0\) 是第二类修正 Bessel 函数。ROUND008 的 Bessel–Fock
恒等式在整个 far-gate 域上不能写成未加说明的普通内积

\[
\langle D\mathcal B,\mathcal B\rangle,
\qquad D=2t\partial_t+1.
\]

正确表述是闭二次型

\[
q_D[\mathcal B]
=\|D^{1/2}\mathcal B\|_{\mathscr F_K}^2,
\qquad
\|a\|_{L^2(\mathbb S^2)}^2
=\frac1{4\pi}q_D[\mathcal B].
\tag{3.1}
\]

自然域是

\[
\operatorname{Dom}D^{1/2}
=\left\{\mathcal B(t)=\sum_{n\ge0}\beta_n\frac{t^n}{n!}:
\sum_{n\ge0}(2n+1)|\beta_n|^2<\infty\right\},
\]

不是 \(\operatorname{Dom}D\)。常数与乘子本身不撤销。

### 3.3 明确不晋升

| 声称 | 本轮裁决 |
|---|---:|
| 一般 \(C^\infty\) 全局唯一性 | **NO** |
| 真实平面波严格反例 | **NO** |
| 热核 Herglotz 反例可紧延拓到 \(s=1\) | **FALSE for standing sheet；其他复杂分支未排除** |
| 任一固定 \(m=0,1,2,3\) transverse lift/nonlift | **UNDECIDED** |
| Borel entire \(\Rightarrow L^2\) canonical amplitude | **REFUTED** |
| reciprocity/酉性由一列恢复全算子 | **REFUTED AS ABSTRACT MECHANISM** |

---

## 4. ROOT_LOOP 执行记录

运行环境不能诚实伪造 8 小时墙钟，因此不声称满足未实际发生的墙钟时长；
改以可审计的闭合循环和独立代理树记录工作量。首轮十二个循环之后，本次
独立材料同化与续跑完成十五个循环；运行门再次触发后又新增三个机制推导、
四个非作者敌审与终局声称复核。每一行都包含“合成—负载引理—敌审/压力
测试—杀/并路线—更新 registry”的完整动作，而不是把一次长推理切段计数。

| Loop | 机制族 | 关键动作 | 冻结结果 |
|---:|---|---|---|
| 01 | Target/quantifier | 逐字冻结终局契约并计算哈希 | 量词与归一化锁定 |
| 02 | Ledger/capacity | 重审 ROUND001–002 的容量零延拓 | 非 Lipschitz 完整差域结论保留 |
| 03 | `R-HIST-EDGE` | 独立构造 Morse-cycle 充分引理并用球面密度做反例压力测试 | 无 real pinch 路线被阻断 |
| 04 | `R-HW` | 推导物理空间平均能量与 Bessel–Fock 桥 | 只得等价 compiler；修复 form-domain |
| 05 | `R-PWCE` | mechanism-blind 全局结点刚性攻击 | 二重谱必要定理保留 |
| 06 | `R-COUNTER` | 同心/偏心球、主动层源、Runge 极限、非轴种子 | 球路线杀死；主动设计标等强重述 |
| 07 | `R-GEOMETRY` | 外包络、隐藏补域、暴露片、横截/切触 | 新增 `D-ATTACH/D-CAUCHY2` |
| 08 | `R-MBLOCK` | \(\lvert m\rvert=1,2,3\) 的 \(O(2)\) 与 Gegenbauer 编译 | 块降维保留，symmetry closure 杀死 |
| 09 | Audit-A | 独立审计全局 \(H_0^1\)、重数、谱常数、坏方向量词 | 见第 8.1 节 |
| 10 | Audit-B | 独立审计 path-first-exit、暴露片、法向迹与非光滑边界 | 见第 8.2 节 |
| 11 | Provenance | 机制冻结后只核验已命名一级来源 | 未把查重混入发现阶段 |
| 12 | Dependency/terminal | 删除循环依赖、统一 \(k,4\pi,\nu\)、检查 A/B 全量词 | 只允许 `EXACT_OPEN_CERTIFICATE` |
| 13 | Packet compiler | 逐字哈希八包并以 A--H 中性标签建立盲审副本 | provenance 冻结 |
| 14 | Three-way hostile audit | 三组非作者分别审全局、range 与 front | classifications 冻结；缺脚本数值降级 |
| 15 | Global cross-pollination | 把容量完整域、谱序号和几何不等式合并 | `D-FINITE/D-SPEC3/D-GEOM2` |
| 16 | Local spectral exclusion | 用固定 Riesz cluster 与 conormal gap 攻击同心壳邻域 | `D-CLUSTER` |
| 17 | Range separation | 在同一解析双结点 sheet 上构造 lift 与 nonlift 两类全空间扰动 | 定性几何路线被严格阻断 |
| 18 | Front repair | 独立重算 edge PDE、零图与 Landau 符号；审查数值可复放性 | 手证修复保留；Kato tube 仍阻断 |
| 19 | Interface-source homology | 写出完整 jump distribution 与 cell assembly；用独占 exposed pivot 敌审 | pocket-only cancellation 严格杀死；cross-field 退化为等强门 |
| 20 | Nodal branch rigidity | Malgrange、最低调和齐次项、显式横截 seam 模型 | 暴露片解析性保留；局部解析性不足以消 seam |
| 21 | Stress / momentum | 推导 pocket matrix Ward、plane-wave force/torque、nested virial split | force cone 保留；fixed-\(k\) 缺 frequency jet |
| 22 | Terminal-claim audit | 逐行审计 2024 fixed-angle Green-kernel 证明并构造 transverse dipole kernel | 首错锁定为论文 (2.4)，终局候选撤销 |
| 23 | Relative Wigner--Smith | 把 virial split 转成相对散射 crossing，并单独合法化 \(\delta_d\) 核对角 | 正 crossing 与幺正相容；fixed-\(k\) 缺 \(k\)-jet |
| 24 | Nodal tunnel | 从屏蔽壳出发作 connected-exterior 手术；证明 regular-mouth 无平坦剥离 | 局部开洞路线杀死；非局部方案退回 PWNCE |
| 25 | Global seam topology | Jordan/Alexander/parity、反射群、闭 seam 压力模型 | 纯拓扑杀死；横截角量子化保留 |
| 26 | Third-generation audits | 三个非作者分别敌审 WS、tunnel、global seam | 全部 fail-closed 修复后通过；无 terminal promotion |
| 27 | Final master dual audit | 独立数学审计与协议/可复现性审计；逐项修复参数域、arrow ID、表格、外键与 provenance | `UA-GLOBAL-001` 唯一化；G10 最终复核通过后放行 |
| 28 | Phase-current | 容量零延拓 current、远区 plane-wave flux、商方程与 phase degree | backflow 必要条件保留；degree/quotient 闭合被压力例阻断 |
| 29 | Separable spheroids | 长/扁同焦旋转椭球的径向 determinant 与平面波角谱 | 全方向同焦族唯一性定理；一般异焦/三轴未外推 |
| 30 | Angular microlocal infinity | 分布通道、联合解析核、角向 WF/FBI 与秩一幺正模型 | 角向不变量 no-go；physical scattering-WF 作用域经敌审修复 |
| 31 | Historical terminal audit | 恢复并逐式审计 2016/2017 单平面波终局声称 | 接触/零迹缺口与复本征函数假推论锁定；只撤销证明 |
| 32 | Fourth-generation hostile audits | 四名非作者分别审 current、spheroid、microlocal 与历史终局声称 | surviving 子机制逐项 fail-closed 修复 |

代理树实际达到三代：

```text
/root
├── g1_hist_edge_hw
│   └── hw_besselfock
│       └── hw_hostile_audit
├── g1_blind_positive
├── g2_counter_altseed
├── g2_geometry_pwce
├── g3_mblock_alt
├── g4_global_audit_a
├── g4_geometry_audit_b
├── g6_interface_homology
│   └── g7_audit_interface_ramm
├── g6_nodal_branch_rigidity
│   └── g7_audit_nodal
├── g6_stress_tensor
│   └── g7_audit_stress
├── g8_wigner_smith
│   └── g9_audit_wigner
├── g8_nodal_tunnel
│   └── g9_audit_tunnel
├── g8_global_seam_topology
│   └── g9_audit_global_seam
├── g10_master_math_audit
├── g10_master_protocol_audit
├── g11_phase_current
│   └── g12_audit_phase
├── g11_separable_ce
│   └── g12_audit_separable
├── g11_microlocal_infinity
│   └── g12_audit_microlocal
└── g11_liu2016_audit
    └── g12_audit_liu
```

---

## 5. ROUTE REGISTRY

### 5.1 主表

| ROUTE_ID | FAMILY / MECHANISM | DIR. | LOAD-BEARING LEMMAS | ARTIFACT | STATUS | FIRST_GAP |
|---|---|---:|---|---|---|---|
| `R-HIST-EDGE-009` | complex front / Picard–Lefschetz | DISPROVE lift | 可达 cycle、非零总 jump、不相消 | Morse branch \(\Rightarrow n!t_*^{-n}\) 充分引理 | BLOCKED | exact Kato front 的可达复 cycle 与非零周期 |
| `R-HW-009` | Hartman–Wilcox / Bessel–Fock | NEUTRAL | entire continuation + mean energy | (7.15) 的坐标不变判据 | `BLOCKED_AT_EQUIVALENT_LEMMA` | target-specific entire 性或 HW 上/下界 |
| `R-LIFT-009` | 构造 canonical \(L^2\) completion | DISPROVE/PROVE local | exact moments、\(\ell^2\) 尾 | 唯一 canonical amplitude | `BLOCKED_AT_EQUIVALENT_LEMMA` | fixed-\(s\) 全尾范数 |
| `R-DUAL-009` | finite multipole dual sequence | DISPROVE local lift | Green–Wronskian、有限截断 | \(\sup \lvert\langle p,f\rangle\rvert/\lVert Gf\rVert=k\lVert a\rVert_2\) | `BLOCKED_AT_EQUIVALENT_LEMMA` | 目标截断范数 \(L_N\to\infty\) 的下界 |
| `R-PWCE-009` | 全局平面波结点腔排除 | PROVE | 容量零延拓、UCP、入射渐近 | 定理 7.1–7.3 | ACTIVE | 第 12 节唯一全局红边 |
| `R-GEOMETRY-009` | 实心外包络、附着、Cauchy 秩 | PROVE | path first exit、暴露片边界唯一性 | 定理 7.1 | CERTIFIED | 奇异结点集上的全局拼接仍未排除 |
| `R-COUNTER-009` | 真平面波边界设计 | DISPROVE uniqueness | 双复零面、outgoing、连通外域 | 球族排除、精确粘合判据 | BLOCKED | 构造二重腔且 incoming 恰为 \(\delta_d\) |
| `R-ALT-SEED-009` | 非轴/非同心/计算机辅助 seed | DISPROVE | 合法基点、无限尾、零面嵌入 | sectoral \(m=3\) 候选 compiler | BLOCKED | 无真平面波合法基点；数值尾未闭 |
| `R-MBLOCK-009` | \(O(2)\) 块与 Gegenbauer moments | NEUTRAL | 协变性、不可约性、exact moments | 每块一个代表的 \(\ell^2\) 门 | MERGEABLE | \(\sum_{n\ge m}\lvert I_n^{(m)}(s)\rvert^2<\infty\ ?\) |
| `R-CLUSTER-009` | 同心壳附近固定 Riesz 谱簇 | PROVE local | norm-resolvent、conormal trace gap、球谐全尾 | 定理 7.6 | CERTIFIED | 仅为局部严格嵌套邻域，不接一般 seams |
| `R-SEPARATE-009` | 解析双结点 sheet 的 HW 分离 | NEUTRAL | residue identity、entire Helmholtz witnesses | 同几何兼容 lift/nonlift | MERGEABLE | actual Kato target 的 HW growth 仍未知 |
| `R-FRONT-009` | standing edge / complex Landau front | DISPROVE local lift | edge PDE、零图、Landau、Kato tube | 正号修复与 standing tail | BLOCKED | transverse Kato 的共同复管道与全模 \(C^1\) 尾 |
| `R-AUDIT-009` | 量词、法向、容量、常数 | NEUTRAL | 两个非作者审计 | 第 8、10 节 | CERTIFIED | 无终局候选可晋升 |
| `R-INTERFACE-HOMOLOGY-010` | pocket/cell 界面源同调消去 | PROVE | jump distribution、独占 exposed pivot | `D-IFACE-PIVOT` | `ALREADY_REFUTED` | 每一 pocket 源在自己的 pivot 上不可消去 |
| `R-INTERFACE-CROSSFIELD-010` | 任意跨 cell Helmholtz germs | PROVE | \(\ker(P\circ\mathcal A)=\ker\mathcal A\) | compact-assembly theorem | `BLOCKED_AT_EQUIVALENT_LEMMA` | 非零 compact homogeneous field 不存在；零 assembly 只是冗余表示 |
| `R-NODAL-SEAM-010` | 解析结点 branch / ownership seam | PROVE | Malgrange、\(L^2\nmid P_m\)、横截模型 | local rigidity + exposed analyticity | `BLOCKED_AT_TWO_INDEPENDENT_GATES` | 缺实际 seam 的双侧 germ，且横截 switch 即使有 germ 也可发生 |
| `R-STRESS-010` | stress tensor / force / virial | PROVE | reduced-boundary Ward、far-field momentum | force cone + shell virial | `BLOCKED_AT_K_JET` | Hermitian dilation/time delay 需要 \(k\)-jet；本文无 fixed-column 恢复定理 |
| `R-RAMM-2024-010` | fixed-angle Green-kernel terminal claim | PROVE | far-source asymptotic、reciprocity | explicit transverse dipole audit | `ALREADY_REFUTED` | 论文 (2.4) 需要全入射 Green far field |
| `R-NODAL-TUNNEL-REGULAR-011` | regular-mouth 局部通道 | DISPROVE/COUNTER | flat peel、boundary SUCP | `THM-TUNNEL-001` | ALREADY_REFUTED | 该局部手术不能光滑闭合 |
| `R-NODAL-TUNNEL-NONLOCAL-011` | 无共同旧壁的全局协同通道 | DISPROVE/COUNTER | 尚缺 coincidence-edge 分层 | 定理 7.1 / PWNCE | BLOCKED | 任意 smooth edge 是否必含 regular peel；否则退回全局双结点腔 |
| `R-RELATIVE-WS-011` | relative scattering / Wigner--Smith | PROVE local | Green-frequency identity、kernel diagonal | `THM-WS-001` | CERTIFIED NECESSARY CONDITION | 正 crossing 需要 \(k\)-jet，单频零列无矛盾 |
| `R-WS-TO-PWNCE-011` | 用正 crossing 排除 fixed-\(k\) equality | PROVE | unitary Ward、inside--outside | false arrow (7.45) | BLOCKED_AT_K_JET | 尚无认证的 fixed-column \(k\)-jet 恢复定理 |
| `R-SEAM-PURE-TOPOLOGY-011` | Jordan/Alexander/parity 排除 seam | PROVE | closed-surface topology | 正交两球 (7.46) | ALREADY_REFUTED | topology 不看 incoming/Neumann phase |
| `R-SEAM-ANGLE-011` | Dirichlet odd doubling + reflection group | PROVE local | SUCP、harmonic first term | `THM-SEAM-001` | CERTIFIED LOCAL | 常有理角不等于无 seam |
| `R-SEAM-PLANEWAVE-011` | 用 \(\delta_d\)+Sommerfeld 消 closed seam | PROVE | 尚缺 global phase invariant | (7.50) pressure test | BLOCKED_AT_EQUIVALENT_LEMMA | radiation-aware seam exclusion |
| `R-CURRENT-BACKFLOW-012` | 容量 pocket current 与远区前流 | PROVE | 弱 current Ward、Sommerfeld 一阶渐近 | `THM-CURRENT-001` | MERGEABLE NECESSARY CONDITION | 排除有界 backflow 支撑的全局定理 |
| `R-PHASE-DEGREE-012` | 以余维一相位 degree 排除闭零面 | PROVE | regular-sheet factorization | n=0,3 球壳压力例 | ALREADY_REFUTED | 正则零面 current 二阶消失且 degree 可为零 |
| `R-SPHEROID-012` | 同焦长/扁旋转椭球分离谱 | PROVE local family | 径向能量窗、平面波无限角谱 | `THM-SPHEROID-001` | CERTIFIED | 只覆盖同中心、同轴、同焦坐标面 |
| `R-SEPARABLE-GENERAL-012` | 三轴/异焦/非共享角基分离几何 | PROVE local | 尚缺联合角谱有限窗 | 路线作用域审计 | BLOCKED | 无共同角基或两个耦合分离常数 |
| `R-MICROLOCAL-ANGULAR-012` | 角向 WF/WF_A/FBI 指标排除零列 | PROVE | analytic-smoothing scattering column | rank-one unitary analytic model | ALREADY_REFUTED AS TERMINAL MECHANISM | 指标丢弃解析 residual 的精确值 |
| `R-LIU-2016-012` | 2016/2017 fixed-angle terminal proof | PROVE | difference pocket + spectral reality | G12 non-author line audit | ALREADY_REFUTED AS PROOF | 接触拼接、完整零迹与复本征函数错误 |

### 5.2 失败线、修复和重开条件

| ROUTE | FIRST_FALSE_LINE / TEST | MINIMAL_REPAIR | REOPEN_CONDITION | NEXT_ACTION |
|---|---|---|---|---|
| HIST-EDGE | `no real pinch => entire/lift`；球面 ultraanalytic 反例 | 给 reachable complex cycle 与总周期 | 共同最大复化域 + 唯一最近 cycle 证书 | interval continuation of complex front |
| HW | `entire => L²`；\(\lvert\beta_n\rvert=1\) 反例 | target-specific HW mean | 壳层谱结构产生全局增长估计 | 估计 \(R^{-1}\int_{B_R}\lvert U_s\rvert^2\) |
| LIFT | coefficientwise analytic membership 稳定 | 统一 \(\ell^2\) 尾 | 上界或显式 completion | fixed-\(s\) tail certification |
| DUAL | 稠密 range 有连续 separator | 构造无界 dual 序列 | \(L_N\) 无穷子序列下界 | finite multipole interval bounds |
| PWCE | 闭结点面凭 UCP 自动消失 | 新的全局辐射/结点不变量 | 排除任意容量平面波腔 | 攻击第 12 节 |
| GEOMETRY | 外包络自动光滑严格嵌套 | 处理奇异 ownership seams | 奇异结点集结构定理 | stratify critical nodal set |
| COUNTER | Herglotz/Runge 极限保持复零面 | exact factor or compact noncollapse | 两零面统一 \(C^{2,\alpha}\) 控制 | 非轴 exact seed / validated tail |
| ALT-SEED | 有限截断等于无限解 | radii-polynomial + analytic tail | 真平面波基点和 Fredholm scale | sectoral \(m=3\) kernel |
| MBLOCK | \(\pm m\) 重数自动 lift | 一个代表的全尾判定 | Gegenbauer front 奇点或 BF bound | 先做 \(m=3\) |
| CLUSTER | exact-\(k\) eigenspace 本身连续 | 只连续固定 Riesz cluster；exact 空间是其子空间 | 推广到非嵌套/奇异 envelope 的 trace bundle | 量化 cluster--trace gap |
| SEPARATE | analytic/entire nodal geometry 决定 lift | 加 Hartman--Wilcox growth | actual Kato target 有全空间增长证书 | fixed-target HW estimate |
| FRONT | 打印的负号 profile/Landau 式；缺脚本的 root 证书 | 使用 \(V_+\)、\(F_+\)，机器声称降级 | 共同 complex tube + 可复放全尾/根计数 | Kato fixed-domain radii proof |
| AUDIT | 跨障碍 UCP、法向换号、\(4\pi\) 遗漏 | fail-closed | 新终局候选出现 | 双盲复审 |
| INTERFACE-HOMOLOGY | “暴露 Cauchy 秩二 + graph cycle 自动消 source” | 每个 pocket 有独占 pivot；cell 变量次数是 \(C^0\) 而非 cycle space | 允许新 germs 后只剩 compact-assembly 等强门 | 不再用 pocket-only 常系数组合 |
| NODAL-SEAM | “双侧解析 germ 自动使 envelope 光滑” | \(\sin(ax)\sin(by)e^{icz}\) 给正交横截临界 seam | 同时加入真实 incoming/outgoing 的全局 seam 定理 | global seam topology / radiation obstruction |
| STRESS | “同一 fixed-\(k\) far field 决定 Hermitian virial” | nested shell 的正 virial split 与 backscatter \(k\)-jet 差 | 需要单频可恢复的替代量或真正 \(k\)-邻域数据 | relative Wigner--Smith 审计 |
| RAMM-2024 | 由一个入射方向的远源首项推出有限源点 Green 核 | transverse outgoing dipole 被 \(O(t^{-2})\) remainder 吞没 | 全入射数据，或新的物理 range theorem | 该论文路线关闭 |
| NODAL-TUNNEL | “任意 connected-exterior 通道都可在共同旧壁上 \(C^\infty\) 剥离” | regular-mouth flat peel 强迫全部 Cauchy jet 为零 | 无共同旧壁的非局部双面改造，或证明所有 smooth edge 都含 regular peel | 分层 coincidence-edge 定理 |
| RELATIVE-WS | \(U(k_0)\delta_d=\delta_d\Rightarrow U'(k_0)\delta_d=0\) | 幺正 Ward 允许非零纯虚 crossing | 单频零列可恢复 \(k\)-jet 的新定理，或纯零阶符号量 | 搜索 fixed-frequency 替代不变量 |
| SEAM-TOPOLOGY | “闭光滑面 + 连通外域 + 可缩 hull 排除 closed seam” | 正交两球给单条闭 seam | 加入真实场的全局 phase/current 信息 | radiation-aware seam invariant |
| SEAM-ANGLE | “有限阶常有理角迫使 seam 为空” | Bessel 圆柱--平面 exact Helmholtz 模型 | 将 \(\delta_d\) incoming 与 Sommerfeld completion 纳入 | 排除真实平面波 closed seam |
| CURRENT-BACKFLOW | “\(\int_GJ=0\) 与远区 \(J\to kd\) 自动矛盾” | pocket 可在有限区含 \(d\cdot J<0\) | 新的 radiation-aware 符号或非局部单调量 | 排除所有有限区 backflow 支撑 |
| PHASE-DEGREE | “闭复零面必有非零相位绕数” | \(n=0,3\) 球壳有限 Herglotz 双零面 | 必须使用非局部真实 incoming 信息 | 路线关闭，不以商最大值重开 |
| SPHEROID | “分离谱定理覆盖所有椭球/一般障碍” | 证明依赖同一角基与同焦径向 determinant | 三轴联合谱窗或异焦 transfer theorem | 只保留同焦旋转族定理 |
| MICROLOCAL-ANGULAR | “点质量奇性 + analytic smoothing 迫使 residual 非零” | 秩一幺正解析平滑算子固定 \(\delta_d\) | 障碍物可实现性的非线性 range theorem | 不再只读角向 WF 集合 |
| LIU-2016 | “Dirichlet 本征函数必须实值” | 多重球谐本征空间；物理 pocket 的 Re/Im 反而独立 | 原假设不给简单谱，且更早缺完整零迹 | 该证明路线关闭；命题仍开放 |

---

## 6. BLOCK REGISTRY

| BLOCK_ID | 精确阻断 | 反例/证书 | 影响路线 | 重开条件 |
|---|---|---|---|---|
| `B-DOMAIN` | Rellich 后只能在公共无界分支相等 | 两场在另一障碍物内部无共同 PDE | 所有路线 | 不得越域；改用 \(K\) |
| `B-ENVELOPE` | \(\partial K\) 可为两光滑面的非光滑拼接 | 横截、切触、cusp、ownership seam | GEOMETRY/PWCE | 奇异结点 stratification |
| `B-MULT` | 二重 Dirichlet 谱并非矛盾 | 球 \(l\ge1\) 模态 | PWCE/COUNTER | 找到 plane-wave-specific invariant |
| `B-INCOMING` | 壳层特征迹必须匹配恰好一个平面波列 | 粘合条件是无限维指定向量 | COUNTER/LIFT | exact incoming completion |
| `B-RANGE` | \(\operatorname{Ran}G^*\) 稠密而不闭 | diagonal compact model | LIFT/DUAL/MBLOCK | target-specific tail |
| `B-ENTIRE` | entire 不等于 Bessel–Fock 可积 | \(\lvert\beta_n\rvert=1\) | HIST-EDGE/HW | HW mean bound |
| `B-ENDPOINT` | exact standing sheet 在 \(s\uparrow1\) 爆破 | outgoing multipole 非分布 | COUNTER | 非 standing complex branch |
| `B-ZEROS` | 复零超曲面不对 \(C^m\) 逼近闭合 | \(x_3+i\varepsilon\to x_3\) | COUNTER | exact common factor + noncollapse |
| `B-LIMITS` | fixed \(s\)、\(n\to\infty\)、\(s\uparrow1\) 不可交换 | intrinsic \(P_2\) 给 \((1+cs^2)^n\) | ALT-SEED/HW | fixed-\(s\) infinite-tail theorem |
| `B-SYMM` | \(O(2)\) 只降块，不选 range membership | 所有 \(m\) 在 \(s=0\) 均 lift | MBLOCK | 一个代表的精确 tail |
| `B-QUALITATIVE` | smooth/analytic/entire 双结点几何均不决定 HW membership | 同一驻波 sheet 上 finite-mode lift 与 exponential nonlift witnesses | SEPARATE/HW | 使用 actual Kato target 的定量全空间增长 |
| `B-KATO-TUBE` | standing edge 的复尾不能转移给 transverse Kato 特征支 | 尚无共同复管道及 edge-weighted all-mode \(C^1\) 界 | FRONT/HIST-EDGE | 一套可复放的 complex-domain radii/majorant 证书 |
| `B-REPLAY` | 打印区间与输出不等于可复现认证 | E/F/G 附件未包含所引用 Arb/Acb/Lean/JSON 脚本 | FRONT | 补齐精确输入、程序、版本、原始输出并重跑 |
| `B-OUTER-PIVOT` | 完整 pocket 界面源有独占暴露支撑，不能彼此消去 | `D-IFACE-PIVOT` | INTERFACE-HOMOLOGY | 引入非 pocket germs，但须通过 compact-assembly 门 |
| `B-WRONG-HOMOLOGY-DEGREE` | cell 系数的 jump 是 \(C^0\to C^1\) coboundary；cycle space 属于错误次数 | scalar incidence matrix | INTERFACE-HOMOLOGY | 非 scalar germs 的完整 Cauchy matrix |
| `B-RADIATIVE-VS-DISTRIBUTIONAL` | on-shell Fourier cancellation 不蕴含曲面源为零 | 非零 \(\mu=PW\) 且 \(\widehat\mu\rvert_{kS^2}=0\) | INTERFACE / INVERSE-SOURCE | 新的 plane-wave-specific off-shell invariant |
| `B-SEAM-TWO-GATES` | 暴露面解析性既不提供 seam 双侧 germ，也不排除横截 branch switch | entire 局部横截模型 | GEOMETRY/PWCE | global radiation-aware seam theorem |
| `B-K-JET` | 平移/旋转守恒量由 fixed column 决定，伸缩/停留时间需要 \(\partial_k\) | nested virial/backscatter derivative identity | STRESS | fixed-frequency 可观测的新正量 |
| `B-GREEN-COLUMN-SWAP` | reciprocity 只交换 fixed-incidence row 与 fixed-observation column，不生成全 Green 数据 | mixed reciprocity 量词审计 | RAMM / OPERATOR | 增强为全入射数据 |
| `B-FAR-SOURCE-REMAINDER` | bounded transverse offsets 的未知通道可藏在远源 \(O(t^{-2})\) remainder 中 | 横向偶极与更高 sectoral multipoles | RAMM / GREEN | 控制所有远源阶或全方向 far field |
| `B-FLAT-PEEL` | 保留旧壁的 \(C^\infty\) 局部开孔使两零面平坦相接，强迫全部 Cauchy jet 为零 | `THM-TUNNEL-001` | `R-NODAL-TUNNEL-REGULAR-011` | 无共同开片的全局协同改造，或证明所有 edge 都非 regular |
| `B-UNITARY-CROSSING` | 幺正族在 \(1\) 处允许非零纯虚切向 crossing；fixed vector 不蕴含 derivative zero | (7.43)--(7.45)、秩一幺正模型 | STRESS / WS | 新的零阶 fixed-frequency 符号不变量 |
| `B-SEAM-TOPOLOGY-FLEX` | 闭光滑面、连通外域、可缩 solid hull 仍允许单条 transverse seam | 正交两球 | GEOMETRY/PWCE | 加真实场的 global phase/current invariant |
| `B-SEAM-RATIONAL-ANGLE` | 有限阶、常有理二面角、闭 seam 与局部 Helmholtz/秩二迹相容 | Bessel 圆柱--平面模型 | NODAL-SEAM | 利用 point-mass incoming 与 radiation |
| `B-SEAM-NONTRANSVERSE` | 角量子化不处理切触、flat switch 或 seam vertices | 量词审计 | GEOMETRY | 分层 theorem 或独立 regular-mouth 门 |
| `B-BACKFLOW-NO-SIGN` | current 守恒只迫使有限区出现逆流，不给全局非负性 | (7.53)--(7.55) 与球壳压力测试 | CURRENT / PWCE | 真平面波特有的 backflow 禁止定理 |
| `B-CODIM1-NO-DEGREE` | 正则 Dirichlet 超曲面不是相位涡旋，current 二阶消失 | (7.57) 与 \(n=0,3\) 双球零面 | PHASE-DEGREE | 新的高余维或非局部相位不变量 |
| `B-SEPARABLE-COMMON-BASIS` | 椭球排除依赖两边界共享同一角基与径向方程 | 同焦/异焦量词对比 | SPHEROID / SEPARABLE | 联合谱或 two-center transfer |
| `B-ANGULAR-WF-TOO-COARSE` | 角向 WF/WF_A 不记录解析 residual 的精确零值 | analytic rank-one unitary pressure model | MICROLOCAL / SEAM | 障碍物实现 range 或直接内部不变量 |
| `B-LIU-COMPLEX-EIGENFUNCTION` | 实自伴谱只有实基，不使任意复本征函数实值 | \(\phi+i\psi\) 与物理 Re/Im 独立性 | LIU-2016 / PWCE | 现有假设无法保证简单谱 |

### 6.1 续跑稳定外键

下表是 certified/route/block/audit 四账本的可机读 join；未列的历史路线仍按
第 5 节自然语言登记，不把本表冒充全 registry 的形式化数据库。

| CERTIFIED_ID | ROUTE_ID | BLOCK_ID | AUDIT_ID |
|---|---|---|---|
| `D-IFACE-PIVOT` | `R-INTERFACE-HOMOLOGY-010` | `B-OUTER-PIVOT` | `AUD-G7-IFACE` |
| `D-NODAL-ANALYTIC` | `R-NODAL-SEAM-010` | `B-SEAM-TWO-GATES` | `AUD-G7-NODAL` |
| `D-POCKET-WARD` / `D-FORCE-CONE` / `D-SHELL-VIRIAL` | `R-STRESS-010` | `B-K-JET` | `AUD-G7-STRESS` |
| `D-RAMM-DIPOLE-BLOCK` | `R-RAMM-2024-010` | `B-GREEN-COLUMN-SWAP` / `B-FAR-SOURCE-REMAINDER` | `AUD-G7-RAMM` |
| `D-NO-FLAT-PEEL` | `R-NODAL-TUNNEL-REGULAR-011` | `B-FLAT-PEEL` | `AUD-G9-TUNNEL` |
| `D-RELATIVE-WS` / `D-PLANEWAVE-CROSSING` | `R-RELATIVE-WS-011` / `R-WS-TO-PWNCE-011` | `B-UNITARY-CROSSING` / `B-K-JET` | `AUD-G9-WS` |
| `D-SEAM-TRANSVERSE` | `R-SEAM-ANGLE-011` / `R-SEAM-PLANEWAVE-011` | `B-SEAM-RATIONAL-ANGLE` / `B-SEAM-NONTRANSVERSE` | `AUD-G9-SEAM` |
| `D-CAPACITY-CURRENT` / `D-POCKET-BACKFLOW` | `R-CURRENT-BACKFLOW-012` | `B-BACKFLOW-NO-SIGN` | `AUD-G12-CURRENT` |
| `D-REGULAR-SHEET-NODEGREE` | `R-PHASE-DEGREE-012` | `B-CODIM1-NO-DEGREE` | `AUD-G12-CURRENT` |
| `D-SPHEROID-FULLMODE` | `R-SPHEROID-012` | `B-SEPARABLE-COMMON-BASIS` | `AUD-G12-SPHEROID` |
| `D-ANGULAR-MICRO-NOGO` | `R-MICROLOCAL-ANGULAR-012` | `B-ANGULAR-WF-TOO-COARSE` | `AUD-G12-MICRO` |
| `D-LIU-SPECTRAL-BLOCK` | `R-LIU-2016-012` | `B-LIU-COMPLEX-EIGENFUNCTION` | `AUD-G12-LIU` |

## 7. SURVIVING MECHANISM PACKETS

### 7.1 实心外包络—完整结点腔定理

令

\[
X_i=\mathbb R^3\setminus\overline D_i,\qquad
\Omega_\infty=\operatorname{unb.comp}(X_1\cap X_2),
\qquad K=\mathbb R^3\setminus\Omega_\infty .
\tag{7.1}
\]

#### 定理 7.1

设 \(D_i\in\mathcal A\)，且

\[
u_{D_1}^\infty(\cdot;d,k)=u_{D_2}^\infty(\cdot;d,k).
\]

则：

1. \(u_1=u_2=:u\) 仅在 \(\Omega_\infty\) 中成立；
2. 对 \(A_i=K^\circ\setminus\overline D_i\) 的每个非空连通分支 \(G\)，式 (1.1)–(1.4) 成立；
3. 若 \(D_1\ne D_2\)，则至少一个这样的 \(G\) 存在；
4. 每个 \(G\) 有一块非空相对开光滑片

   \[
   \Gamma_G\subset
   \partial G\cap\partial K\cap
   (\partial D_j\setminus\overline D_i),\qquad j\ne i,
   \tag{7.2}
   \]

   且 \(G\) 侧的一个领圈包含于 \(D_j\setminus\overline D_i\)；
5. 取 \(\nu_K\) 从 \(K\) 指向 \(\Omega_\infty\)，并把

   \[
   q=\partial_{\nu_K}u
   \tag{7.3}
   \]

   解释为公共无界域侧的光滑迹，则在 \(\Gamma_G\) 上，沿同一几何方向取导数时

   \[
   u_i|_G=0,\qquad
   \partial_{\nu_K}(u_i|_G)=q.
   \tag{7.4}
   \]

   \(\Re q,\Im q\) 在 \(\Gamma_G\) 的任何非空开子片上实线性无关；
6. 每个固定 \(A_i\) 只有有限个连通分支；若其数目 \(N_i\ge1\)，则
   \[
   N_i\frac{8\pi^4}{3k^3}<|A_i|\le |K|.
   \tag{7.4a}
   \]

#### 证明

**步骤 1：公共 PDE 区域。** Rellich 引理先给散射场在 \(\Omega_\infty\) 的一个外部邻域相同，再由该连通开集内的唯一延拓得到

\[
u_1=u_2\quad\text{in }\Omega_\infty.
\tag{7.5}
\]

没有任何一步跨越 \(D_1\) 或 \(D_2\)。拓扑上

\[
\partial K\subset\partial D_1\cup\partial D_2.
\tag{7.6}
\]

若 \(p\in\partial K\cap\partial D_i\)，则 \(u_i(p)=0\)。若
\(p\in\partial K\setminus\overline D_i\)，则 \(p\) 位于另一障碍物边界，\(u_i\) 在 \(p\) 的完整小邻域内解 Helmholtz 方程；由 (7.5) 和另一障碍物的外侧零迹，仍得 \(u_i(p)=0\)。因此 \(u_i\) 在 \(\partial K\) 上有零连续迹。

另外 \(D_i\subset K^\circ\)，而光滑域是正则开的：
\(D_i=\operatorname{int}\overline D_i\)。若两个
\(A_i=K^\circ\setminus\overline D_i\) 都为空，则
\(K^\circ\subset\overline D_i\) 进而 \(K^\circ=D_i\)（\(i=1,2\)），
故 \(D_1=D_2\)。这证明了结论 3 的逆否形式。

**步骤 2：不使用穿越障碍物的线段。** 使用下列独立零延拓引理。

> 若 \(O\subset\mathbb R^3\) 任意开，\(v\) 在每个紧集附近的
> \(\overline O\) 上有欧氏 Lipschitz 代表，且 \(v=0\) 于 \(\partial O\)，则
> \(E_0v=v\mathbf 1_O\in W^{1,\infty}_{\rm loc}(\mathbb R^3)\)。

局部证明只比较 \(x\in O\) 与最近边界点 \(p\)：

\[
|v(x)|=|v(x)-v(p)|\le L|x-p|=L\operatorname{dist}(x,O^c).
\]

故对 \(y\notin O\)，

\[
|E_0v(x)-E_0v(y)|\le L\operatorname{dist}(x,O^c)
\le L|x-y|.
\]

这里完全没有沿线段传播 PDE。对当前 \(u_i\)，在 \(\partial D_i\) 的有限光滑坐标覆盖中先作局部 \(C^1\) 扩张；在
\(\partial K\setminus\partial D_i\) 附近 \(u_i\) 本来就是光滑解。由有限覆盖和 (7.6)，对每个分支 \(G\) 的零延拓属于 \(H^1(\mathbb R^3)\)。它在 \(G^c\) 上 q.e. 为零；\(H_0^1\) 的容量刻画于是给出

\[
u_i|_G\in H_0^1(G).
\tag{7.7}
\]

这一步不要求 \(\partial G\) 为 Lipschitz。

**步骤 3：非零与谱重数。** 方程由限制继承。若 \(u_i|_G=0\)，因
\(G\subset X_i\) 且 \(X_i\) 连通，UCP 给 \(u_i\equiv0\) 于 \(X_i\)，与
\(u_i=e^{ikd\cdot x}+O(|x|^{-1})\) 矛盾。

令 \(v=\Re u_i|_G,w=\Im u_i|_G\)。若存在实 \(a,b\) 不全为零使
\(av+bw=0\)，UCP 使该关系在整个 \(X_i\) 成立。沿 \(x=td\) 有

\[
a\cos(kt)+b\sin(kt)+O(t^{-1})=0.
\tag{7.8}
\]

分别取无穷序列使 \((\cos kt,\sin kt)=(1,0)\) 与 \((0,1)\)，得
\(a=b=0\)，矛盾。因此 \(v,w\) 是两个独立的实 Dirichlet 特征函数，也在复特征空间中独立。

**步骤 4：定量谱障碍。** 连通开集上的 Dirichlet 热半群保持正性且
不可约，故基态简单。由于 \(k^2\) 的特征空间至少二维，它不可能是
\(\lambda_1\)，并且按重数排列时至少占据两个序号。因此

\[
\lambda_1(G)<k^2,\qquad \lambda_3(G)\le k^2.
\tag{7.9}
\]

特别地仍有 \(\lambda_2(G)\le k^2\)。

若 \(G\subset B_R\)，min–max 单调性及三维球谱给

\[
\frac{j_{3/2,1}^2}{R^2}=\lambda_2(B_R)\le\lambda_2(G)\le k^2.
\]

这里 \(j_{3/2,1}\) 是 \(J_{3/2}\) 的第一正零点。

Hong–Krahn–Szegő 不等式给

\[
\lambda_2(G)\ge\lambda_1(B_{|G|/2})
=\pi^2\left(\frac{8\pi}{3|G|}\right)^{2/3},
\]

其等号域（拟开集意义）是两个等大不交球之并；当前 \(G\) 是连通开集，
故等号不能发生，从而得到 (1.3) 的严格体积式。

若 \(G\) 包含在两平行平面间宽度为 \(w\) 的 slab 中，把
\(H_0^1(G)\) 函数零延拓后沿法向作一维 Poincaré 不等式，得到

\[
\lambda_1(G)\ge \pi^2/w^2.
\]

结合 \(\lambda_1(G)<k^2\) 即得 \(w>\pi/k\)。另一方面，三维
isodiametric 不等式

\[
|G|\le \frac\pi6(\operatorname{diam}G)^3
\]

与 (1.3) 给出 \(\operatorname{diam}G>2^{4/3}\pi/k\)。严格性来自
Krahn--Szegő 等号域是两个等大不交球，而当前 \(G\) 连通；因此体积
等号不可能。

**步骤 5：暴露片。** 取 \(x\in G\)，再取充分远的
\(y\in\Omega_\infty\)。由于 \(X_i\) 为开连通集，它路径连通；可取一条像为紧集的路径
\(\gamma\subset X_i\) 连接 \(x\) 与 \(y\)。于是
\(\operatorname{dist}(\gamma,\overline D_i)>0\)。路径首次离开分支
\(G\) 的位置 \(p\) 因而不在 \(\overline D_i\)；而
\(\partial G\subset\partial K\cup\partial D_i\)，故

\[
p\in\partial K\setminus\overline D_i
\subset\partial D_j\setminus\overline D_i.
\]

因 \(p\) 与 \(\overline D_i\) 有正距离，附近只有 \(D_j\) 的一条光滑边界，并且它是 \(\Omega_\infty\) 的暴露面；这给出 (7.2)。在此邻域 \(u_i\) 跨该面本来就是同一个光滑解，故 (7.4) 没有 Jacobian 或法向跳跃。

若某开子片上 \(a\Re q+b\Im q=0\)，则
\(a\Re u_i+b\Im u_i\) 同时具有零 Dirichlet 与零 Neumann 数据。边界 Cauchy 唯一性、再接 \(X_i\) 中的 UCP 与 (7.8)，推出 \(a=b=0\)。

**步骤 6：分支有限性。** 反设固定 \(A_i\) 有无穷多个分支
\(G_j\)。在每个 \(G_j\) 上把 \(u_i\) 归一化为 \(L^2\)-范数为一的
\(k^2\) Dirichlet 特征函数，再零延拓到 \(A_i\)。步骤 2 说明这些
延拓属于 \(H_0^1(A_i)\)，并满足

\[
\|\nabla\phi_j\|_{L^2(A_i)}^2=k^2,\qquad
\langle\phi_j,\phi_\ell\rangle_{L^2(A_i)}=\delta_{j\ell}.
\]

由于 \(A_i\) 是有界开集，零延拓把 \(H_0^1(A_i)\) 的有界集放进
一个固定球的 \(H_0^1\) 有界集，Rellich 紧性给
\(H_0^1(A_i)\hookrightarrow L^2(A_i)\) 紧嵌入。这与上述无穷
正交列矛盾，故分支有限。该结论来自 PDE 紧性，不要求
\(\partial A_i\) 有有限个光滑拼片。再把每个分支的严格体积下界求和，
即得 (7.4a)。定理得证。

#### 横截相交推论

若两条暴露 \(C^1\) 边界芽在 \(p\) 横截，且公共无界域侧梯度
\(g=\nabla u(p)\) 存在，则因 \(u\) 在每条面上为零，

\[
g=c_1\nu_1=c_2\nu_2.
\]

非平行法向强迫 \(g=0\)。反之若 \(g\ne0\)，隐函数定理说明局部零面芽唯一；两障碍物只能沿同一芽交换“所有权”。这不是一般全局唯一性，因为 \(g=0\) 的临界结点集仍可承载交叉和拼接。

### 7.2 严格条件唯一性与路径刚性推论

#### 推论 7.2（共同包围球）

若 \(D_1\cup D_2\subset B_R\) 且

\[
kR<j_{3/2,1},
\]

则相同固定平面波远场推出 \(D_1=D_2\)。因为 \(K\subset\overline B_R\)，非唯一会与 (1.3) 矛盾。该阈值机制与 Gintides 的 Faber–Krahn/重数论证一致，不能宣称本轮首创。

#### 推论 7.3（完整外包络层体积）

若对 \(i=1,2\)

\[
|K^\circ\setminus\overline D_i|\le\frac{8\pi^4}{3k^3},
\]

则相同远场推出 \(D_1=D_2\)。这里必须使用填充隐藏补域后的 \(K\)，不能把条件擅自换成
\(|D_1\triangle D_2|\)；后者在一般拓扑下未必控制完整分支。

#### 推论 7.4（闭障碍物分离）

若 \(\overline D_1\cap\overline D_2=\varnothing\)，且
\(\mathbb R^3\setminus\overline{D_1\cup D_2}\) 连通，则两障碍物不可能
有相同的单平面波远场。事实上公共外域中的 Rellich 等式使
\(u_1^s=u_2^s\)。在 \(D_1\) 内取 \(u_2^s\)，在外取 \(u_1^s\)；
两者在 \(\partial D_1\) 的完整领圈已经相同，故拼成 entire outgoing
Helmholtz 解，只能为零。这会使 \(u_1^s=0\)，与
\(e^{ikd\cdot x}+u_1^s=0\) 于 \(\partial D_1\) 矛盾。此证明不覆盖
闭包接触情形；接触集的可去性与通量仍是独立问题。

#### 推论 7.5（无非平凡 \(C^1\) isoscattering 路径）

设 \(D(t)\) 由共同紧致 \(C^3\) 参考边界的一族空间至少 \(C^3\)、
时间 \(C^1\) 的固定拓扑嵌入给出，且固定 \((k,d)\) 的单列远场不随
\(t\) 变化。若 \(h_t\) 是法向速度，场的 Eulerian shape derivative
\(v_t\) 满足

\[
(\Delta+k^2)v_t=0,\qquad
v_t=-h_t\partial_\nu u_t\quad\text{on }\partial D(t),\qquad
v_t^\infty=0.
\]

Rellich 给 \(v_t=0\)，故 \(h_t\partial_\nu u_t=0\)。若连续的
\(h_t\) 在一点非零，它在一块开片同号，从而该片上
\(u_t=\partial_\nu u_t=0\)，与边界 Cauchy 唯一性及平面波渐近矛盾。
所以 \(h_t=0\)；像集不变，只可能有切向重参数化。该结论不涉及拓扑
变化，也不把“没有路径”偷换成邻域或全局单射。

### 7.3 固定障碍物对的坏方向数

固定 \(D_1\ne D_2\) 与 \(k\)，定义

\[
\mathscr B_k(D_1,D_2)
=\{d\in\mathbb S^2:u_{D_1}^\infty(\cdot;d,k)
=u_{D_2}^\infty(\cdot;d,k)\}.
\tag{7.10}
\]

固定定理 7.1 的一个分支 \(G\)。不同坏方向 \(d_1,\ldots,d_M\) 给出的
\(u_i(\cdot;d_l)|_G\) 线性无关：否则 UCP 把线性关系延到 \(X_i\)。但

\[
\left\|\sum_lc_le^{ikd_l\cdot x}\right\|_{L^2(B_R\setminus B_{R_0})}^2
=|B_R|\sum_l|c_l|^2+O(R^2),
\]

其中 \(B_{R_0}\) 固定并包含两障碍物。有限个 outgoing 场的组合在
\(B_R\setminus B_{R_0}\) 中只有 \(O(R^{1/2})\) 的 \(L^2\) 范数，
不能消去 \(R^{3/2}\) 的主项。因此

\[
\#\mathscr B_k(D_1,D_2)
\le \dim\ker(-\Delta_G^D-k^2)<\infty.
\tag{7.11}
\]

若紧群 \(H\le O(3)\) 同时保持两障碍物，散射协变性给
\(H\cdot d\subset\mathscr B_k\)。因此连通分量 \(H^0\) 必固定每个坏方向；特别地，不同同心球不可能是单真实平面波反例，轴对称反例的入射方向必须平行或反平行于对称轴。

### 7.4 严格嵌套的精确 Cauchy 粘合

设 \(D_-\Subset D_+\)，
\(\Omega=D_+\setminus\overline D_-\)，
\(E_k(\Omega)=\ker(-\Delta_\Omega^D-k^2)\)。取 \(\nu_+\) 为外障碍物外法向，并定义

\[
\mathcal N_k(D_-,D_+)
=\{\partial_{\nu_+}\phi|_{\partial D_+}:\phi\in E_k(\Omega)\},
\]

\[
g_+(d)=\partial_{\nu_+}u_{D_+}(\cdot;d,k).
\]

则

\[
\boxed{
u_{D_-}^\infty=u_{D_+}^\infty
\iff u_{D_-}|_{\partial D_+}=0
\iff g_+(d)\in\mathcal N_k(D_-,D_+).}
\tag{7.12}
\]

最后一个反向箭头取 \(\phi\in E_k(\Omega)\)，把它与 \(u_{D_+}\) 沿
\(\partial D_+\) 拼接。两侧 Dirichlet 迹和沿同一 \(\nu_+\) 的导数相同，故界面分布源为零；直接问题唯一性识别为 \(D_-\) 的总场。这个等价式是反例设计的精确基准，但把
\(g_+(d)\notin\mathcal N_k\) 对所有嵌套对作为“新引理”仍几乎就是嵌套子问题本身，不能当作终局证明。

#### 定理 7.6（每个同心球壳对都有开放排除邻域）

固定 \(0<a<b\)、\(k>0\)、\(d\in\mathbb S^2\) 与
\(0<\alpha<1\)。存在 \(B_a,B_b\) 的一个严格嵌套
\(C^{2,\alpha}\) normal-graph 邻域 \(\mathcal U\)，使任意
\((D_-,D_+)\in\mathcal U\) 都不满足 (7.12)。

**证明。** 令 \(\Omega_0=B_b\setminus\overline B_a\)。用统一
\(C^{2,\alpha}\) 微分同胚 \(F_h\) 作 composition 拉回；固定域闭型的
系数为 \(G_h=J_hDF_h^{-1}DF_h^{-T}\)，质量为 \(J_h\)。它们在
\(L^\infty\) 收敛且一致椭圆，故相似的 Dirichlet 算子
\(A_h\to A_0\) 为 norm-resolvent 连续。取只包住 \(A_0\) 的谱点
\(k^2\) 而不包住其他
谱的轮廓 \(\mathscr C\)，并定义固定谱簇

\[
P_h=\frac1{2\pi i}\int_{\mathscr C}(z-A_h)^{-1}\,dz.
\tag{7.12a}
\]

若 \(k^2\notin\sigma(A_0)\)，则 \(P_0=0\)，邻域缩小后 \(P_h=0\)，
结论立即成立。否则 \(P_h\) 的秩固定且 \(P_h\to P_0\) 为算子范数
收敛。用 Kato 的连续同构 \(U_h:\operatorname{Ran}P_0\to
\operatorname{Ran}P_h\) 识别这些有限维空间。壳层迹和外散射迹始终
用同一表面密度拉回：若 \(\phi_h=F_h|_{\partial B_b}\)，则

\[
\langle\mathscr P_hq,\psi\rangle_{\partial B_b}
=\langle q,\psi\circ\phi_h^{-1}\rangle_{\partial D_+(h)}.
\]

把外边界弱 conormal 通量按此拉回 \(\partial B_b\)，记

\[
T_h=\gamma_{\nu,h}U_h:\operatorname{Ran}P_0
\longrightarrow H^{-1/2}(\partial B_b).
\]

椭圆 Green 公式、统一 \(H^2\) 正则性以及
\(A_hP_h\to A_0P_0\) 的谱簇图范数控制，给
\(T_h\to T_0\) 为算子范数收敛。这里不能只用
\(H^1\to H^{-1/2}\) 的假法向迹连续性；必须同时控制方程右端。
\(T_0\) 在 \(k^2\) 特征空间上单射：Dirichlet 与 Neumann 迹
同时为零会由边界 UCP 杀死特征函数。因此它的最小奇异值为正，缩小
邻域后 \(T_h\) 仍单射，有限维迹空间
\(M_h=\operatorname{Ran}T_h\) 在 \(H^{-1/2}\) 的 gap topology 中连续。

球壳分离变量说明 \(M_0\) 只含有限多个角阶；Rayleigh 商已给
\(n(n+1)\le k^2b^2\)。另一方面，外球 \(B_b\) 的真实平面波总场
Neumann 迹 \(g_0(d)\) 在每个角阶 \(n\) 都有非零向量分量，因为

\[
j_n'(z)-\frac{j_n(z)(h_n^{(1)})'(z)}{h_n^{(1)}(z)}
=-\frac{i}{z^2h_n^{(1)}(z)}\ne0,
\qquad
\sum_m|Y_n^m(d)|^2=\frac{2n+1}{4\pi}.
\]

故

\[
\delta:=\operatorname{dist}_{H^{-1/2}}(g_0(d),M_0)>0.
\]

直接散射解的形状连续性给拉回迹 \(g_h(d)\to g_0(d)\)。与
\(M_h\to M_0\) 合并，邻域再缩小后

\[
\operatorname{dist}(g_h(d),M_h)\ge\delta/2.
\tag{7.12b}
\]

若邻近对同远场，则 (7.12) 给
\(g_h(d)\in\mathcal N_k(D_-,D_+)\)。但 exact-\(k\) 特征空间是
\(\operatorname{Ran}P_h\) 的子空间，所以
\(\mathcal N_k(D_-,D_+)\subset M_h\)，与 (7.12b) 矛盾。注意连续的
是固定 Riesz 谱簇，不是分裂后的 exact-\(k\) 特征空间。证毕。

### 7.5 HIST-EDGE / HW / LIFT / DUAL 机制包

这一组路线只处理 ROUND005–008 的局部 Herglotz transverse gate；即使全部闭合，后面仍有 near-zone shape lift、非线性 \(Q\)-方程、\(s\uparrow1\) 和一般几何四道门。因此本节结论不直接指向真实平面波终局。

#### 7.5.1 可达 Morse cycle 是 nonlift 的充分条件

把 exact outer-front Borel germ 写为参数积分

\[
\mathcal B_s(t)=\int_{\mathcal C_s}
Q_s(\zeta,t)^{-1/2}e^{-i\sqrt{Q_s(\zeta,t)}}\,
\omega_s(\zeta).
\tag{7.13}
\]

若 \(t=t_*\) 有一个对 \(\mathcal C_s\) 可达的孤立 Morse 临界点，

\[
Q_s(\zeta_*,t_*)=0,\quad
d_\zeta Q_s(\zeta_*,t_*)=0,\quad
\det d_\zeta^2Q_s(\zeta_*,t_*)\ne0,
\]

且对应 vanishing period 非零、同模长贡献不相消，则局部 Morse 化给

\[
\operatorname{Var}_{t_*}\mathcal B_s(t)
=C_*(t-t_*)^{1/2}+O(t-t_*),\qquad C_*\ne0.
\]

非零变分说明从 \(t=0\) 出发的解析 germ 不是 entire；否则 entire
函数的解析延拓单值，不可能出现上述 monodromy。因此其 Taylor 半径
\(R_*<\infty\)。Cauchy–Hadamard 公式给

\[
\limsup_{n\to\infty}
\left|\frac{\beta_n}{n!}\right|^{1/n}=R_*^{-1}>0.
\]

于是对每个 \(0<\delta<R_*^{-1}\)，无穷多个 \(n\) 满足

\[
|\beta_n|\ge n!(R_*^{-1}-\delta)^n,
\]

canonical amplitude 不在 \(L^2\)。这是严格充分引理；只解判别方程、只找到 pointwise kernel branch、或只看真实轮廓均不够。

#### 7.5.2 Hartman–Wilcox 精确 compiler

采用

\[
(Ha)(x)=\int_{\mathbb S^2}e^{ikx\cdot\theta}a(\theta)\,dS_\theta.
\]

对任意球心 \(O\)，

\[
\boxed{
\lim_{R\to\infty}\frac1R\int_{B_R(O)}|Ha(x)|^2dx
=\frac{8\pi^2}{k^2}\|a\|_{L^2(\mathbb S^2)}^2.}
\tag{7.14}
\]

Funk–Hecke 展开给出因子 \(4\pi\)，而

\[
\frac1R\int_0^Rr^2j_n(kr)^2dr\longrightarrow\frac1{2k^2};
\]

两者校准为 \(8\pi^2/k^2\)。中心改变对应
\(a_O(\theta)=e^{ikO\cdot\theta}a(\theta)\)，故范数不变。对任意 entire Helmholtz 解 \(U\)，

\[
U=Ha,\ a\in L^2(\mathbb S^2)
\iff
\sup_{R\ge1}\frac1R\int_{B_R(O)}|U|^2dx<\infty.
\tag{7.15}
\]

对实际 transverse target，这与 canonical coefficients 属于 \(\ell^2\) 完全等价，因而只是坐标不变 compiler，不是新的 range theorem。

#### 7.5.3 entire-but-nonlift 压力反例

在球面 \(\Gamma=S_R(O)\) 上写

\[
p(R\omega)=\sum_{n\ge0}p_nY_n^0(\omega),\qquad
N_n=\sqrt{\frac{2n+1}{4\pi}}.
\]

exact front moments 为

\[
a_{n0}^{\rm can}
=i^{-n-1}R^2h_n^{(2)}(kR)p_n,\qquad
\beta_n=\frac{a_{n0}^{\rm can}}{N_n}.
\tag{7.16}
\]

取实值 ultraanalytic 密度

\[
p_n=\frac{N_n}{R^2|h_n^{(2)}(kR)|}.
\]

则 \(|\beta_n|=1\)，所以
\(\mathcal B(t)=\sum\beta_nt^n/n!\) 是 entire；但

\[
\sum_n|a_{n0}^{\rm can}|^2
=\frac1{4\pi}\sum_n(2n+1)=\infty.
\]

这严格否定

\[
\text{analytic front + Borel entire}\Longrightarrow L^2\text{ lift}.
\]

该密度不是实际 Kato 壳层迹，故它只杀一般推理，不决定目标的 YES/NO。

#### 7.5.4 dual 等距式

若 \(A_n=(a_s^{\rm can})_{n0}\)，有限 outgoing multipole 测试给

\[
\boxed{
\sup_{f\ne0}
\frac{|\langle p_s,f\rangle|}{\|G_sf\|_{L^2(\mathbb S^2)}}
=k\left(\sum_{n\ge0}|A_n|^2\right)^{1/2},}
\tag{7.17}
\]

允许右端为 \(+\infty\)。有限截断达到该比值，不需要未知 singular vectors；但没有 \(L_N^2=\sum_{n\le N}|A_n|^2\) 的 target-specific 下界时，(7.17) 仍只是同一 \(\ell^2\) 问题的等距重写。

#### 7.5.5 同一解析双结点几何兼容 lift 与 nonlift

取 \(0<\tau<\pi\) 并令

\[
q_\tau(r)=\frac{\sin(kr-\tau)}{kr},\qquad
R_-^0=\frac\tau k,\qquad R_+^0=\frac{\tau+\pi}{k}.
\]

对任意实值、轴对称、entire Helmholtz 解 \(W\)，当实 \(|s|\) 足够
小时，实解析隐函数定理把
\(Q_s=q_\tau+sW\) 的这两个简单球面零集延成两张严格嵌套实解析零图
\(\Gamma_{\pm,s}\)。设 \(p_{+,s}\) 是 \(Q_s\) 在外图上的外法向迹。
记
\(\Phi_k^-(x,y)=e^{-ik|x-y|}/(4\pi|x-y|)\) 且
\(S^-_\Gamma p(x)=\int_\Gamma\Phi_k^-(x,y)p(y)\,dS_y\)。Green residue
计算使用

\[
(\Delta+k^2)q_\tau=\frac{4\pi\sin\tau}{k}\delta_0,\qquad
(\Delta+k^2)\Phi_k^-=-\delta_0
\]

给出（允许一个非零实归一化 \(N_s\)）

\[
S^-_{\Gamma_{+,s}}p_{+,s}
=N_s\bigl(e^{-i\tau}j_0(kr)+sW(x)\bigr)
\quad\text{在内域 germ 上}.
\tag{7.17a}
\]

因而所有 \(n\ge1\) 的 canonical incoming 系数，除固定相位与因子
\(N_ss/k\) 外，恰是 \(W\) 的 regular 球谐系数。现在比较

\[
W_F=j_2(kr)Y_2^0,\qquad
W_A=I_0(kB\rho)\cos(kAz),\quad A=\cosh\eta,\quad B=\sinh\eta.
\]

前者只有有限个模式，故通过 far/HW gate。后者也是实值 entire
Helmholtz 解，但其偶数轴对称系数满足

\[
b_{2q,0}=(-1)^q\sqrt{4\pi(4q+1)}P_{2q}(A),
\]

而 \(P_n(\cosh\eta)\asymp n^{-1/2}e^{\eta n}\)，故任意固定
\(s\ne0\) 时 canonical amplitude 不在 \(\ell^2\)。这两个精确 witness
共享“小、实解析、星形、双简单结点面、entire continuation”全部定性
性质，却给出相反 range 结果。因此实际 Kato target 的判定必须使用其
定量系数或 Hartman--Wilcox 增长，不能只用解析结点几何。

#### 7.5.6 front-edge 两个符号修复及真正缺桥

令 \(S=\sin(r-x)\)、\(C=\cos(r-x)\)。explicit standing heat field 的
正确 edge profile 是

\[
V_+(r,w)=\frac Sr-\frac{3w}{2}
\left(\frac Sr+\frac C{r^2}\right),
\qquad
L_{\rm edge}V_+=0.
\tag{7.17b}
\]

打印包中 \(C/r^2\) 前的负号会留下残差 \(6wS/r^3\)。正确零图为

\[
W(r)=\frac{2rS}{3(rS+C)},\qquad
W'(r)=\frac{2(r+SC)}{3(rS+C)^2}.
\tag{7.17c}
\]

所以 ramification 条件是 \(r+SC=0\)，而 scaled Landau 条件是不同的

\[
\boxed{F_+(r)=r(1+S^2)+2SC=0.}
\tag{7.17d}
\]

旧的减号式为假。沿 \(w=W(r)\)，主符号的 conormal quadratic form
在 (7.17d) 上退化；对显式 standing profile 有精确因子

\[
\left(V_r^2-r^{-2}(wV_w)^2\right)_{w=W(r)}
=\frac{C^2F_+(r)}{r^3(rS+C)^2}.
\tag{7.17e}
\]

这些是手算恒等式。附件没有包含它所引用的 Arb/Acb/Lean/JSON 原始
程序，故根框、Morse、4096 区域计数和 path 声称均不记为可复放区间
认证。更重要的是，standing field 的无限尾证书不能转移到 transverse
Kato 特征支。当前路线尚缺**一套**共同复管道与 edge-weighted all-mode
\(C^1\) 尾证书；这是一套充分实现，不是逻辑上唯一算法。若研究
finite-\(s\) thimble，次序必须先建立 finite-\(s\) 临界点及局部 thimble，
再认证相对同调可达性，不能反过来。

### 7.6 真平面波反例路线的精确排除与剩余门

#### 7.6.1 同心球

球 \(B_R(0)\) 的总场为

\[
u_R(r,\hat x)=4\pi\sum_{\ell,m}
i^\ell\overline{Y_\ell^m(d)}
\left[j_\ell(kr)
-\frac{j_\ell(kR)}{h_\ell^{(1)}(kR)}h_\ell^{(1)}(kr)\right]
Y_\ell^m(\hat x).
\tag{7.18}
\]

若它还在 \(r=R'\) 为零，则对所有 \(\ell\)

\[
\frac{j_\ell(kR')}{h_\ell^{(1)}(kR')}
=\frac{j_\ell(kR)}{h_\ell^{(1)}(kR)}.
\]

固定正参数的大阶渐近

\[
\frac{j_\ell(z)}{h_\ell^{(1)}(z)}
\sim
\frac{i\,z^{2\ell+1}}
{(2\ell+1)!!(2\ell-1)!!}
\]

强迫 \(R'=R\)。

#### 7.6.2 偏心球

球 \(B_R(c)\) 的散射多极场解析延拓到
\(\mathbb R^3\setminus\{c\}\)，且 \(c\) 是不可去奇点。若两不同心球远场相同，UCP 使两场在
\(\mathbb R^3\setminus\{c_1,c_2\}\) 相同。一个场在另一中心附近解析，从而迫使对应奇点可去；其散射场成为 entire outgoing 解，只能为零，与球面 Dirichlet 条件矛盾。因此中心相同，再由上一段得半径相同。

#### 7.6.3 主动边界设计等价于粘合门

把源藏在公共内部曲面 \(\Sigma\)：

\[
u=e^{ikd\cdot x}+\int_\Sigma\Phi_k(x,y)\mu(y)\,dS_y.
\]

要求 \(u=0\) 于两条闭曲面，形式上自由度很多；实质上第一条曲面已经固定直接散射解，第二条曲面要求同一个复函数再次精确为零。在嵌套情形它恰好退化为 (7.12)。所以“主动源可调”没有降低问题强度。

#### 7.6.4 Runge/Herglotz 极限不闭

\[
w_\varepsilon(x)=x_3+i\varepsilon\longrightarrow x_3
\quad\text{in }C^\infty_{\rm loc},
\]

但 \(w_\varepsilon\) 没有零点，而极限有二维零面。一般复 Helmholtz 场的共同零集
\(\{\Re u=0\}\cap\{\Im u=0\}\) 泛型只有一维。因此 Herglotz 入射趋于
\(\delta_d\) 不会自动保留两条闭合复零面。只有同时证明障碍物的统一
\(C^{2,\alpha}\) 预紧、正间距、拓扑和包围半径控制，才能传极限；exact standing sheet 已被证明不具有这种紧性。

### 7.7 \(|m|=1,2,3\) 块

令 \(K_d=O(2)\) 为保持入射轴 \(d\) 的群。在 standing sheet 上，散射、边界迹、Kato 谱投影和 radiation map 均与 \(K_d\) 作用交换。实迹空间分解为

\[
L^2(\Gamma)
=\mathcal X_0\otimes V_0
\oplus\bigoplus_{m\ge1}\mathcal X_m\otimes V_m,
\]

其中 \(V_0=\mathbb R\)，
\(V_m=\operatorname{span}_{\mathbb R}\{\cos m\varphi,\sin m\varphi\}\) 是二维实不可约模。反射排除 commutant 中的复结构项，故每个实 intertwiner 为
\(A_m\otimes I_{V_m}\)。于是 extra eigenspace 与 shape-lift range 的交不是 \(0\) 就是整个 \(V_m\)：一个代表决定整个 \(\pm m\) 块。

取轴上中心 \(O\)，对复权 \(+m\) 的 Kato 特征函数有

\[
(a_{O,s,m}^{\rm can})_{nm}
=(-i)^{n+1}I_n^{(m)}(s),\qquad n\ge m,
\tag{7.19}
\]

\[
I_n^{(m)}
=2\pi N_{nm}\int_{-1}^1
h_n^{(2)}(kR(\mu))P_n^m(\mu)
q_m(\mu)\mathcal J(\mu)\,d\mu.
\tag{7.20}
\]

因此 first far gate 为

\[
\sum_{n=m}^\infty|I_n^{(m)}(s)|^2<\infty.
\tag{7.21}
\]

固定 \(m\) 只把 Legendre 核换成 Gegenbauer 核，改变多项式权；Hankel 双阶乘门不消失。球种子 \(s=0\) 时所有 \(m=0,1,2,3\) 都显式 lift，故“非零 \(m\) 被对称性禁止”是假的。递推

\[
\mu Y_\ell^m
=a_{\ell+1,m}Y_{\ell+1}^m+a_{\ell,m}Y_{\ell-1}^m
\]

从 \(\ell=3\) 向上系数全非零，也不存在有限角动量屏障。sectoral \(m=3\) 只是在机器计算上回流最少，并非理论闭合。

### 7.8 scattering-matrix 与 inverse-source 路线

在
\(S=I+ikF/(2\pi)\) 规范下，\(S\) 酉且远场满足 reciprocity；一个已知列只经 reciprocity 产生一行，酉性再给光学定理，不能恢复其余列。抽象对称酉算子可在已知一维入射态的正交补上任意改变，说明“reciprocity + unitarity”本身信息不足。

边界源表示给

\[
u_D^\infty(\hat x,d)
=-\frac1{4\pi}\int_{\partial D}
\partial_\nu u_D(y;d)e^{-ik\hat x\cdot y}\,dS_y.
\]

两远场相同只说明差面源在复特征簇上消失。一般核恰含

\[
\mu=(\Delta+k^2)W,\qquad W\in\mathcal E'(\mathbb R^3),
\]

而完整差域特征函数的零延拓正产生这种不可见源。FBI/复方向只有在额外利用“同一平面波所诱导的物理 Neumann 密度”时才可能前进；把该物理单交性直接当作引理就是原问题的重述。

### 7.9 界面源 pivot 与错误同调次数

令 \(E_i u_i\) 为把总场从 \(X_i\) 向 \(D_i\) 作零延拓，
\(\nu_i\) 从 \(D_i\) 指向 \(X_i\)。分布 Green 公式给

\[
(\Delta+k^2)E_i u_i=q_i\delta_{\partial D_i},
\qquad q_i=\partial_{\nu_i}u_i.
\tag{7.22}
\]

若远场相同且 \(D_1\ne D_2\)，则

\[
W=E_1u_1-E_2u_2\in H_c^1(\mathbb R^3),
\qquad \mu=(\Delta+k^2)W\ne0,
\tag{7.23}
\]

而

\[
\widehat\mu(\xi)=(k^2-|\xi|^2)\widehat W(\xi),
\qquad \widehat\mu(k\hat x)=0.
\tag{7.24}
\]

因此它是非零 nonradiating surface source，不是被消去的分布源。

对每个完整 pocket \(G\subset A_i\)，置
\(\mu_{i,G}=(\Delta+k^2)E_G(u_i|_G)\)。定理 7.1 的 path-first-exit
构造可把暴露片 \(\Gamma_{i,G}\) 取得距 \(\overline D_i\) 正距离；在其领圈中

\[
\mu_{i,G}=-q\delta_{\Gamma_{i,G}},
\qquad \mu_{i',G'}=0\quad ((i',G')\ne(i,G)).
\tag{7.25}
\]

公共法向迹 \(q\) 在开片上不恒零，且其实、虚部函数线性无关。因此
\(\{\mu_{i,G}\}\) 复线性无关；拆成实、虚列后实线性无关。这严格杀死
“给 pockets 赋常系数并沿图环消去 source”的方案。

更一般地，若 \(\mathcal A z\) 是紧支撑分片 Helmholtz assembly，则

\[
\ker((\Delta+k^2)\circ\mathcal A)=\ker\mathcal A.
\tag{7.26}
\]

因为非零紧支撑齐次 Helmholtz 分布不存在。scalar cell 系数属于 dual
graph 的 \(C^0\)，面 jump 是 coboundary \(C^0\to C^1\)；其核是
\(H^0\)，钉住无界 cell 后为零。cycle space \(\ker B^*\) 属于错误次数。

### 7.10 解析结点分支与 ownership seam

设 \(u\) 是完整欧氏邻域中的非零实解析复 Helmholtz germ。若嵌入
\(C^\infty\) 二维流形 \(M\subset\{u=0\}\)，则同维实解析子簇的
Malgrange 定理给 \(M\) 实解析。若两条既存的正则解析结点面
\(\Sigma_j=\{f_j=0\}\) 不同而相切，则解析除法给 \(u=f_1f_2a\)；最低
非零齐次项会被同一个实线性形式 \(L^2\) 整除。

这里需要一个修复后的代数引理。写调和多项式

\[
P(x)=\sum_{j=0}^N x_3^j p_j(x_1,x_2).
\]

若 \(x_3^2\mid P\)，则 \(p_0=p_1=0\)，而 \(\Delta P=0\) 的系数递推

\[
\Delta_{12}p_j+(j+2)(j+1)p_{j+2}=0
\tag{7.27}
\]

依次迫使全部 \(p_j=0\)。故非零调和多项式不含实线性因子的平方，
两条不同正则解析结点面绝不相切；一个 \(C^1\) 面也不能在这两条既存
germs 间换枝。

但局部解析性不消除横截 seam。精确模型

\[
U(x,y,z)=\sin(ax)\sin(by)e^{icz},
\qquad a,b,c>0,\qquad a^2+b^2+c^2=k^2,
\tag{7.28}
\]

在小邻域中的零集是 \(\{x=0\}\cup\{y=0\}\)，沿 \(z\)-轴为临界缝；
两面法向迹的实、虚部在任意开面片作为函数线性无关，但在 seam 点的
点值都为零。这个模型甚至有共同 entire 双侧 germ，外包络仍可成直角棱。
实际散射问题还缺两道独立门：一般 ownership seam 没有单一双侧 germ；
即使有，仍须用真实平面波 incoming/outgoing 排除横截 switch。

另一方面，若
\(p\in\partial K\cap(\partial D_1\setminus\overline D_2)\)，则 \(u_2\) 在 \(p\)
的完整邻域解析，并在 \(\partial D_1\) 的外侧开片与 \(u_1\) 相同。故 \(u_2=0\)
于该面片；Malgrange 定理说明**严格暴露片自动实解析**。这不延伸到 seam。

### 7.11 Pocket Ward、真实平面波力与 virial 缺口

对实 Helmholtz 解 \(v,w\) 定义标准极化后的实双线性应力张量
\(\mathbb T(v,w)\)。在 Dirichlet 面上
\(\mathbb T(v,w)n=\frac12(\partial_nv)(\partial_nw)n\)。对完整 pocket 的约化边界
\(\partial^*G\)，Gauss--Green 与平移、旋转、伸缩生成元给

\[
\int_{\partial^*G}q_vq_w\nu_G=0,
\qquad
\int_{\partial^*G}q_vq_w(x-x_0)\times\nu_G=0,
\tag{7.29}
\]

\[
\int_{\partial^*G}q_vq_w((x-x_0)\cdot\nu_G)
=2k^2\int_Gvw.
\tag{7.30}
\]

取 \(v,w\in\operatorname{span}_{\mathbb R}\{\Re u,\Im u\}\)，右端 Gram
矩阵严格正定。这里不能声称一般 \(C^\infty\) ownership 接触集自动
\(\mathcal H^2\)-零；合法表述始终使用 \(\partial^*G\)、测度法向与近似迹，重合 active
face 只计一次。

对真实入射平面波与 \(f=u_D^\infty\)，障碍物外法向 \(\nu_D\) 下有

\[
P_D:=\frac12\int_{\partial D}|\partial_{\nu_D}u|^2\nu_D\,dS
=k^2\int_{\mathbb S^2}(\hat x-d)|f(\hat x)|^2\,dS,
\tag{7.31}
\]

所以非零散射时

\[
d\cdot P_D=-k^2\int_{\mathbb S^2}(1-d\cdot\hat x)|f|^2\,dS<0.
\tag{7.32}
\]

这是严格的 plane-wave-specific 力锥，但同远场两障碍自动给同一个
\(P_D\)。若严格嵌套且同远场，平移力与力矩相同，而 Hermitian virial
满足

\[
\mathcal V_+^H-\mathcal V_-^H
=2k^2\int_{D_+\setminus\overline D_-}|u|^2\,dx>0.
\tag{7.33}
\]

对应的 holomorphic 伸缩恒等式只给

\[
\partial_k f_+(-d,d;k)-\partial_k f_-(-d,d;k)
=-\frac{k}{2\pi}\int_{D_+\setminus\overline D_-}u^2\,dx.
\tag{7.34}
\]

因此正 virial 需要 frequency jet / time-delay；固定 \(k\) 的一列测量并不
直接提供该导数，且本文没有认证从该列恢复 \(k\)-jet 的定理。它是新约束，
不是终局矛盾。

### 7.12 对 2024 fixed-angle 终局声称的逐式审计

Ramm 2024 声称 fixed-\(k\)、fixed incident direction 的观察远场决定
障碍物。其远源公式本身只给

\[
G_1(x,-td+\nu)-G_2(x,-td+\nu)=O(t^{-2})
\quad(t\to\infty,\ |\nu|\le M),
\tag{7.35}
\]

而论文的第一条错误等式 (2.4) 把它升级成有限 \(y_0\) 的
\(G_1(x,y_0)=G_2(x,y_0)\)。取 \(p\perp d\)，

\[
\phi_p(z)=p\cdot\nabla_z\frac{e^{ik|z|}}{4\pi|z|},
\qquad H_p(x,y)=\phi_p(x)\phi_p(y).
\tag{7.36}
\]

\(H_p\) 对称、非零，并在避开原点的两变量外域中 homogeneous/outgoing；
比较实际共同外域时可先把该极点平移到被排除的紧集内。它不是满足未知
障碍物边界条件的 Green-kernel 差；但
\(H_p(x,-td)=0\)，且对 bounded transverse offsets 一致为
\(O(t^{-2})\)。所以论文远源 remainder 精确容纳一个无限维盲空间。
Mixed reciprocity 只把 fixed-incidence row 变成 fixed-observation
column，并不给全入射 Green far field。该论文因此不能晋升为终局证明；
\(H_p\) 只反驳推理，不被冒充为第二个物理障碍物。

### 7.13 Regular-mouth 结点隧道障碍（`THM-TUNNEL-001`）

被目标类排除的空心壳屏蔽反例不能靠“在壳材料上局部开一条光滑通道”
直接修复。精确地，设嵌套 \(D_1\subset D_2\) 在口缘法坐标中满足

\[
\partial D_2=\{r=0\},\qquad
\partial D_1=\{r=-\delta(t,z)\},
\tag{7.37}
\]

其中 \(\delta=0\) 于 \(t\le0\)，\(\delta>0\) 于 \(t>0\)。若两边界
\(C^\infty\)，则 \(\delta\) 在 \(t=0\) 对所有阶平坦。远场相同使旧面
\(r=0\) 的开孔部分成为 \(u_1\) 的内部零面，而新面也是 Dirichlet 零面：

\[
u_1(t,z,0)=u_1(t,z,-\delta(t,z))=0.
\tag{7.38}
\]

沿 \(r\) 作 Taylor 展开并准确换成新面法向，得到

\[
|\partial_{\nu_1}u_1(t,z)|\le C\delta(t,z).
\tag{7.39}
\]

故 Neumann 迹在口缘的全部切向 jet 消失；Dirichlet 条件与方程递推又
消去全部边界 jet。边界法坐标中的奇延拓产生 Lipschitz 主系数、\(L^\infty\)
势的强椭圆弱解，SUCP 迫使 \(u_1\) 在邻域为零，再由外域连通性与入射
渐近矛盾。这证明：

> 若局部通道保留一侧旧外壁，并经 (7.37) 的 regular flat-peel 口缘
> 光滑剥离，则这种同远场手术不可能。

量词不能扩大为“任意光滑通道”：尚未证明任意病态 coincidence set 的
边缘必含 regular flat-peel 点；若两障碍物把整个外壁非局部协同改造，屏蔽
理由消失，问题退回一般双结点面/PWNCE。

拓扑与 PDE 压力测试说明该限制是真实的。取 \(j_1(ka)=j_1(kb)=0\)，

\[
v(x)=j_1(k|x|)\frac{x_3}{|x|},\quad
D_2=B_b,\quad
D_1=\{a<|x|<b,\ x_3>0\}.
\tag{7.40}
\]

\(X_{D_1}\) 连通，且同一个 finite-mode Herglotz 场 \(v\) 在两障碍边界
都为零，所以二者散射场和远场都为零。但 \(D_1\) 在球面与平面交圈有
Lipschitz 棱，不是 \(C^\infty\)，入射也不是单平面波；局部零集的两支
横截，不能在同一零集中作 \(C^1\) 圆角。因此它只认证“通道拓扑可行，
光滑 exact nodal closure 才是门”，不是终局反例。

---

### 7.14 相对 Wigner--Smith crossing：正斜率而非矛盾（`THM-WS-001`）

对固定严格嵌套对 \(D_-\Subset D_+\)，采用

\[
S_D(k)=I+\frac{ik}{2\pi}F_D(k),\qquad
U(k)=S_+(k)^*S_-(k),\qquad
\mathcal Q_{\rm rel}=-iU^*U'.
\tag{7.41}
\]

若非零 Herglotz channel \(g\in L^2(\mathbb S^2)\) 在 \(k_0\) 满足
\(F_-g=F_+g\)，则 \(U(k_0)g=g\)。在壳层
\(\Omega=D_+\setminus\overline D_-\) 中共同总场记为 \(u\)。对各自
固定形状的 \(k\)-导数使用 Green 恒等式，并在公共外域相消，得到

\[
\boxed{
\langle\mathcal Q_{\rm rel}(k_0)g,g\rangle
=\frac{k_0^2}{4\pi^2}\int_\Omega|u|^2\,dx>0.}
\tag{7.42}
\]

对一般 \(L^2\) channel，合法极限是截断**实际 radiation traces**再用
通道 Parseval，而不是用不保持 equality 的密度 \(g_N\) 替换 \(g\)。

真实平面波不能作为 \(L^2\) 密度代入。令 \(K(k)=U(k)-I\)；它有光滑核，
所以

\[
r_d(k):=K(k)\delta_d=K(k;\cdot,d)\in C^\infty(\mathbb S^2)
\]

合法。若在 \(k_0\) 同列，则 \(r_d(k_0)=0\)，而同一 Green--Wronskian
计算的核对角版本给

\[
\boxed{
-i\,\partial_kr_d(k_0;d)
=\frac{k_0^2}{4\pi^2}\int_\Omega|u|^2\,dx>0.}
\tag{7.43}
\]

幺正性 \(U=I+K\) 只给光滑核 Ward 恒等式

\[
2\Re r_d(k;d)+\|r_d(k)\|_{L^2(\mathbb S^2)}^2=0,
\tag{7.44}
\]

故在零列处仅有
\(\Re\partial_kr_d(k_0;d)=0\)；(7.43) 的纯虚正向 crossing 完全相容。
于是对**固定这两个形状与方向**，同远场波数 \(k_0\) 局部孤立。

这不解决 fixed-\(k\) 问题。错误箭头是

\[
U(k_0)\delta_d=\delta_d
\Longrightarrow U'(k_0)\delta_d=0.
\tag{7.45}
\]

当前严格状态只能写成：**尚无认证定理从一个 fixed-\(k_0\) 远场列恢复
其 \(k\)-jet**；不能把“尚无恢复”升级成信息论不可能性。另因
\(U-I\) 紧且 \(1\) 是阈值，不能在 \(1\) 周围未经证明使用孤立 Riesz
簇；本节所有结论来自直接 Green 恒等式，不依赖该谱捷径。

---

### 7.15 横截 ownership seam：拓扑柔性与角量子化（`THM-SEAM-001`）

纯拓扑不能排除闭 seam。取半径 \(1\)、圆心

\[
c_1=(-2^{-1/2},0,0),\qquad c_2=(2^{-1/2},0,0).
\tag{7.46}
\]

两球及其并的外域都连通；两闭球之并关于原点星形、可缩，但两球面沿

\[
x_1=0,\qquad x_2^2+x_3^2=\frac12
\tag{7.47}
\]

正交相交，\(\partial(\overline D_1\cup\overline D_2)\) 是两解析球冠沿
单条闭圆的非 \(C^1\) 拼接。因此 Jordan--Brouwer、reduced Čech
Alexander duality、mod-\(2\) parity 与 oriented-current cancellation
都不能迫使 seam 为空。该球对由平移协变性可知并不同远场，所以只是全局
几何压力模型。

实际同远场候选在横截 outer seam 上仍有一个严格局部结构。对其中一个
场，自己的完整 \(C^\infty\) Dirichlet 面允许在法坐标中作奇反射；反射后
是 Lipschitz 主系数、bounded potential 的一致椭圆 divergence 方程。
SUCP 排除无穷阶零。最低非零齐次项 \(P_m\) 为调和多项式，并同时在两
切平面上为零。若两平面反射为 \(R_1,R_2\)，则

\[
P_m\circ R_i=-P_m,\qquad P_m\circ(R_1R_2)=P_m.
\tag{7.48}
\]

沿交线的有限角 Fourier 权遂给较小二面角

\[
\theta=\frac{p\pi}{q},\qquad 0<\theta\le\frac\pi2,
\qquad (p,q)=1,\qquad 1\le q\le m.
\tag{7.49}
\]

消失阶在每点附近有局部统一上界，而 \(\theta\) 连续，故它在每条连通
且完全位于 regular transverse stratum 的 seam 分支（特别是闭圆）上恒定。
该定理不跨越切触、平坦 switch、端点或 seam graph 顶点。

常有理角仍不矛盾。取 \(m\in\mathbb N\)、\(m\ge1\)、\(\alpha,\beta>0\)，
且 \(\alpha^2+\beta^2=k^2\)，

\[
U(\rho,\varphi,z)
=J_m(\alpha\rho)e^{im\varphi}\sin(\beta z)
\tag{7.50}
\]

是 entire Helmholtz 解。若 \(R>0\) 且 \(\alpha R\) 是 \(J_m\) 的正零点，圆柱 \(\rho=R\)
与平面 \(z=0\) 是正交结点面，沿闭圆相交；两面 Neumann 迹的实、虚部
在任意开面片函数空间中线性无关。它没有两个有界闭障碍物，也没有
\(\delta_d\) incoming 与 Sommerfeld completion。因此全局剩余门仍是：
真实单平面波与辐射条件能否排除这种 closed transverse ownership seam。

---

### 7.16 容量口袋相位流、远区前流与商退化（THM-CURRENT-001）

令真实平面波总场 $u=u_D$，并定义相位流

\[
J[u]=\operatorname{Im}(\overline u\,\nabla u).
\tag{7.51}
\]

若 $G\in\mathcal C_{k,d}(D)$，则 $u|_G\in H_0^1(G)$，而物理场在
有界 $G$ 上局部有界。把 $J|_G$ 在 $G^c$ 上置零。对任意实值
\(\phi\in C^\infty(\mathbb R^3)\)，在弱 Helmholtz 方程中取
\(\phi u\in H_0^1(G)\)，取虚部得到

\[
\int_GJ\cdot\nabla\phi\,dx=0.
\tag{7.52}
\]

所以零延拓的 $J\in L_c^2(\mathbb R^3;\mathbb R^3)$ 满足
\(\operatorname{div}J=0\) 于分布意义。再取在 \(\overline G\) 邻域
等于 $x_j$ 的截断测试函数，逐分量得到

\[
\boxed{\int_GJ\,dx=0.}
\tag{7.53}
\]

另一方面，Sommerfeld 渐近及其一阶导数给

\[
u=e^{ikd\cdot x}+O(|x|^{-1}),\qquad
J=kd+O(|x|^{-1}).
\tag{7.54}
\]

故存在只依赖该物理散射场的 $R_0<\infty$，使
\(d\cdot J>k/2\) 于 $X_D\setminus B_{R_0}$。若反设
\(d\cdot J\geq0\) 于连通开集 $G$，则连续性与 (7.53) 给
\(d\cdot J\equiv0\) 于 $G$。物理场在连通外域 $X_D$ 内实解析，故
实标量 $d\cdot J$ 亦实解析；恒等定理将此零等式传播到整个 $X_D$，
与 (7.54) 的 $d\cdot J\to k$ 矛盾。因此 $G$ 中存在严格负点，而远区
正性又把这个点限制在 $B_{R_0}$ 内：

\[
\boxed{\forall G\in\mathcal C_{k,d}(D)\ \exists x_G\in G\cap B_{R_0}:
d\cdot J(x_G)<0.}
\tag{7.55}
\]

这是真平面波特有的 **pocket backflow** 必要条件，却不是矛盾。若

\[
A_\vartheta=\operatorname{Re}(e^{-i\vartheta}u),
\qquad B_\vartheta=\operatorname{Im}(e^{-i\vartheta}u),
\tag{7.56}
\]

则第 7.1 节的实线性无关性与第一 Dirichlet 本征值简单性表明：对每个
常相位 $\vartheta$，$A_\vartheta$ 都在连通 $G$ 中变号。因而任何
用 $B_\vartheta/A_\vartheta$ 作全局最大值原理的方案必穿过分母零集。

在正则解析零面 \(\Sigma\) 附近写 $u=\rho c$，其中 \(\rho\) 是
实 signed-distance 定义函数、$c\ne0$。则

\[
J=\rho^2\operatorname{Im}(\overline c\nabla c),\qquad
2\partial_\nu c+Hc=0\quad\text{on }\Sigma,
\tag{7.57}
\]

故 \(\partial_\nu\arg c=0\)。相位流在普通零面二阶消失；一张余维一
Dirichlet 面没有被迫携带非零相位 degree。$n=0,3$ 的同心球壳有限
Herglotz 双结点场提供精确压力测试。因此 phase-degree closure 被
否定，而 (7.55) 只能作为 UA-GLOBAL-001 的新必要条件。

### 7.17 同焦长、扁旋转椭球的全方向排除（THM-SPHEROID-001）

固定 $f>0$ 与同一轴，令 $D_t^{\mathrm{p}}$（$t>1$）和
$D_t^{\mathrm{o}}$（$t>0$）分别为同一长、扁旋转椭球坐标系的坐标面
所围成的有界障碍物。对任意 $k>0$、任意 $d\in\mathbb S^2$，有

\[
\boxed{
a\ne b\Longrightarrow
u_{D_a^{\mathrm{p}}}^\infty(\cdot;d,k)
\ne u_{D_b^{\mathrm{p}}}^\infty(\cdot;d,k),}
\tag{7.58}
\]

以及

\[
\boxed{
0<a<b\Longrightarrow
u_{D_a^{\mathrm{o}}}^\infty(\cdot;d,k)
\ne u_{D_b^{\mathrm{o}}}^\infty(\cdot;d,k).}
\tag{7.59}
\]

证明不是“generic coefficient”论证。置 \(\gamma=kf\)。长椭球固定
方位数 $m$ 的角算子与径向方程为

\[
\mathcal A^{\mathrm{p}}_{m,\gamma}
=-\partial_\eta((1-\eta^2)\partial_\eta)
+\frac{m^2}{1-\eta^2}+\gamma^2\eta^2,
\tag{7.60}
\]

\[
\partial_\xi((\xi^2-1)R')+
\left(\gamma^2\xi^2-\frac{m^2}{\xi^2-1}
-\Lambda^{\mathrm{p}}_{mn}\right)R=0.
\tag{7.61}
\]

若 $R(a)=R(b)=0$，能量恒等式给

\[
0=\int_a^b\left((\xi^2-1)|R'|^2+
\left[\Lambda^{\mathrm{p}}_{mn}+\frac{m^2}{\xi^2-1}
-\gamma^2\xi^2\right]|R|^2\right)d\xi.
\tag{7.62}
\]

故壳层双 Dirichlet determinant 只能在有限集合
\(\Lambda^{\mathrm{p}}_{mn}\le\gamma^2b^2\) 中消失。扁椭球对应恒等式为

\[
0=\int_a^b\left((1+\xi^2)|R'|^2+
\left[\Lambda^{\mathrm{o}}_{mn}-\gamma^2\xi^2
-\frac{m^2}{1+\xi^2}\right]|R|^2\right)d\xi,
\tag{7.63}
\]

连同 \(\Lambda^{\mathrm{o}}_{mn}\ge m^2-\gamma^2\) 也只留下有限角模。

任意偏轴平面波的边界迹由 Jacobi--Anger 展开在无穷多个 $m$ 上非零；
轴向迹 $e^{it\eta}$ 若是有限角谱，则某个非零多项式
\(P(\mathcal A_{0,\gamma})\) 会湮灭它。但反复作用角算子产生首项
\((\gamma^2-t^2)^N\eta^{2N}e^{it\eta}\)（长椭球，$t=\pm\gamma a$、
$a>1$）或 \((-1)^N(\gamma^2+t^2)^N\eta^{2N}e^{it\eta}\)
（扁椭球），均非零。于是平面波必激发一个落在有限 determinant 窗口
之外的模态，和同远场所要求的逐模双零矛盾。

作用域必须锁死：定理只涵盖同中心、同轴、同焦参数的一族坐标面，不涵盖
不同焦距、三轴椭球或一般形变。固定单个分离角模时径向 Sturm 方程反而
有无穷外零点，可构造两个同焦椭球对同一非平面波分离入射的精确零远场
压力例；所以结论真正使用了平面波的无限角谱。

### 7.18 角向微局部不变量的精确 no-go（THM-ANGULAR-MICRO-001）

把自由反足映射吸收入射通道编号后，在归一化
\(u^s=e^{ikr}u^\infty/r+O(r^{-2})\) 下

\[
S_D=I+\frac{ik}{2\pi}F_D.
\tag{7.64}
\]

远场核对两方向变量联合实解析，即使 \(\partial D\) 仅
\(C^\infty\)。因此

\[
F_D:\mathcal D'(\mathbb S^2)\longrightarrow C^\infty(\mathbb S^2),
\qquad \operatorname{Ran}F_D\subset C^\omega(\mathbb S^2),
\tag{7.65}
\]

连续成立，并且 \(S_D\delta_d=\delta_d+C^\omega\)。所以球面角变量的
\(\operatorname{WF}\)、\(\operatorname{WF}_A\) 及只保留其指数衰减锥的
FBI 指标，在解析余项为零或非零时相同。联合解析性也不能把一列零值扩大
为全核零值，因为 \(\mathbb S^2\times\{d\}\) 不是开集。

这个 no-go 不能扩张成“物理 scattering wavefront 看不见 residual”。若
\(0\ne f\in C^\omega\)，则
\(\rho e^{ik/\rho}f(\omega)\) 有非空 outgoing scattering wavefront；
它能重新检出远场列非零，却只重述已给的测量，不能由一列识别障碍物。

更抽象地，取实解析奇函数 \(\phi\) 满足 \(\phi(\pm d)=0\)，令
\(P_\phi\) 为其秩一正交投影，则

\[
V_\alpha=I+(e^{i\alpha}-1)P_\phi,
\qquad V_\alpha\delta_d=\delta_d,
\tag{7.66}
\]

同时满足幺正、互易型核对称与 time reversal。它不是障碍物实现，故不
是反例；它严格阻断了只用角向微局部主符号和散射代数约束的终局证明。

### 7.19 对 2016/2017 单平面波终局声称的谱论审计

该预印本的 sound-soft Case 2 试图从“\(u|_\Omega\) 是 Dirichlet
本征函数”推出“\(u|_\Omega\) 必为实值”，再得到
\(\operatorname{Im}u^s=-\sin(kd\cdot x)\)。决定性推论为假：实自伴
Dirichlet Laplacian 的本征空间有实基，不表示每个复本征函数实值。
若 \(\phi,\psi\) 是同一本征值的实本征函数，
\(\phi+i\psi\) 仍是复本征函数。

对本问题还可得到相反的必要结论。若在任何非空开集有
\(a\operatorname{Re}u+b\operatorname{Im}u=0\)，UCP 把它传播至连通
外域；沿 \(x=td\) 的平面波渐近再强迫 \(a=b=0\)。所以任何物理
counterexample pocket 上 \(\operatorname{Re}u,\operatorname{Im}u\)
必独立，特征值至少二重。预印本更早还有接触边界拼接、差域有限性及完整
零迹没有建立的独立缺口。该审计只使
R-LIU-2016-012 = ALREADY_REFUTED_AS_PROOF；没有构造反例，也没有证明
其终局命题为假。

---

## 8. HOSTILE AUDITS

### 8.1 Audit-A：容量、谱常数与坏方向

| 字段 | 结论 |
|---|---|
| AUDITOR | g4_global_audit_a（非作者） |
| AUDIT_VERDICT | PASS WITH REQUIRED PROOF REPLACEMENT |
| FIRST_FALSE_LINE | “边界由两张光滑片组成，所以标准截断/沿线段即可得 \(H_0^1\)” |
| FAILURE_TYPE | non-Lipschitz capacity / illegal geometric shortcut |
| MINIMAL_REPAIR_REQUIRED | 环境 Lipschitz 扩张 + 距离估计 + q.e. 容量刻画 |
| CLAIMS_TO_REVOKE | 旧 ROUND001 线段式零延拓证明 |
| CLAIMS_THAT_SURVIVE | (7.7)、重数二、\(\lambda_2\)、球阈值、体积常数、坏方向有限 |

该审计逐项重算：

\[
\lambda_2(B_R)=j_{3/2,1}^2/R^2,\qquad
|G|\ge 8\pi^4/(3k^3),
\]

并核验 (7.11) 的量词必须是“固定同一个不同障碍物对、固定 \(k\)、固定几何分支 \(G\)”；障碍物随 \(d\) 变化时不能使用该基数界。

### 8.2 Audit-B：暴露片、路径首出口与法向

| 字段 | 结论 |
|---|---|
| AUDITOR | g4_geometry_audit_b（非作者） |
| AUDIT_VERDICT | PASS WITH SCOPE LOCK |
| FIRST_FALSE_LINE | 核心定理中无；最早非法外推是把公共迹推广到 buried 片 |
| FAILURE_TYPE | possible accessible/buried quantifier leakage |
| COUNTEREXAMPLE_OR_TEST | union 的隐藏有界补域与横截结点 |
| MINIMAL_REPAIR_REQUIRED | 只在 \(\Gamma_G\) 的非空开子片、只在 exposed 公共侧 |
| CLAIMS_TO_REVOKE | buried 交点上的共同 germ；粗糙全边界的经典 Neumann 迹 |
| CLAIMS_THAT_SURVIVE | D-ATTACH、D-CAUCHY2、D-CROSS（锁定量词后） |

审计特别检查了路径像是紧集且完全位于 \(X_i\)，故与
\(\overline D_i\) 有正距离；首次离开点确实位于
\(\partial D_j\setminus\overline D_i\)，并且局部法向满足

\[
n_G=\nu_{D_j},
\]

不存在遗漏的负号。

### 8.3 第三代 HW/Bessel–Fock 审计

| 字段 | 结论 |
|---|---|
| AUDITOR | hw_hostile_audit（作者的孙代理，未参与原推导） |
| AUDIT_VERDICT | PASS AFTER FORM-DOMAIN REPAIR |
| FIRST_FALSE_LINE | 若把 ROUND008 (9.11) 解释成全 far-gate 域上的普通内积 |
| FAILURE_TYPE | operator-domain mismatch |
| COUNTEREXAMPLE_OR_TEST | \(\beta_n=(n+1)^{-5/4}\in\operatorname{Dom}D^{1/2}\setminus\operatorname{Dom}D\) |
| MINIMAL_REPAIR_REQUIRED | 使用闭型 \(q_D\) 或有限截断极限 |
| CLAIMS_TO_REVOKE | 未声明 domain 的普通积分写法 |
| CLAIMS_THAT_SURVIVE | HW 常数、中心不变性、Bessel–Fock multiplier |

独立球面测试还给出三种同时存在的行为：finite-Borel-singularity nonlift、entire-but-nonlift、entire-and-lift。因此 front 的实解析几何不能单独选边。

### 8.4 反例路线敌意审计

反例代理在不知道 front-edge 偏好的情况下分别测试了四类 seed：同心/偏心球、隐藏层源、Runge/Herglotz 极限、非轴多重谱。其 fail-closed 结论为：

- 球族被精确大阶或奇点可去性排除；
- 隐藏层源的第二复零面约束等价于 (7.12)，标记
  BLOCKED_AT_EQUIVALENT_LEMMA；
- Runge 只给场逼近，不给零面、间距、拓扑或曲率的闭性；
- 非轴多重谱只给必要自由度，没有真平面波合法基点或无限尾证书。

因此没有任何数值候选、Herglotz 候选或有限模候选进入 terminal promotion gate。

### 8.5 终局候选审计门

本轮没有 A 或 B 型终局候选，所以不存在可被“两个审计通过”后晋升的命题。C 型证书的承重定理已由 Audit-A 与 Audit-B 两个非作者独立审计；HW 局部机制另有第三代独立审计。没有把“无候选”偷换成“候选通过”。

### 8.6 八包匿名交叉审计

三个未参与材料写作的代理分别只收到 A--H 中性文件。其交集裁决如下。

| 审计组 | 作用域 | 通过的承重子机制 | 撤销/降级 |
|---|---|---|---|
| P1 | A--D 全局与 range | 非 Lipschitz \(H_0^1\)、有限分支、disjoint、Riesz cluster、HW separation | 屏蔽壳反例出目标类；actual fixed-\(s\) 未决 |
| P2 | A--H 跨包共轭/常数/逻辑 | \(\lambda_3\)、Cauchy 法向、Green residue、standing tail | “Kato tube 是唯一必要算法”撤销 |
| P3 | E--H front/PDE/数值 | \(V_+\)、\(W,W'\)、\(F_+\)、fixed-domain PDE 与 analytic tail | 缺原脚本的 interval/Krawczyk/Lean/路径全部降级 |

三组都独立找到同一条打印错误：若使用负号 profile，则
\(L_{\rm edge}V=6wS/r^3\ne0\)；并独立确认 Landau 中必须是
\(+2SC\)。三组也一致认为 Riesz-cluster 排除成立，但必须连续化固定谱簇
及其拉回 conormal 范围，不能声称 exact-\(k\) eigenspace 连续。

交叉授粉后又作两次非材料作者的独立定理化：一次重证
`D-FINITE/D-SPEC3/D-GEOM2/D-DISJOINT/D-PATH`，一次把
`D-CLUSTER` 写成定理 7.6。两次终审均通过；后者还明确要求图范数
conormal 控制和统一 density pullback。它们不参与 PWNCE 充分箭头的
既有证明，因此没有形成循环认证。完成全部编辑后，第四个未参与材料写作
的代理又逐式审查定理 7.1、7.6、range separation、front 修复及五类
registry；修正 (7.4a) 的空集量词和两处交叉引用后，最终裁决为 `PASS`。

---

### 8.7 Interface/source 与 2024 终局候选敌审

非作者审计逐式重算了外域零延拓、pocket 零延拓和两侧 jump 的法向号，
并独立重建每个 pocket 的独占 exposed pivot。裁决为：

| 对象 | 裁决 | 第一错误/失败箭头 | 保留 |
|---|---|---|---|
| pocket/cell homology | PASS WITH SCOPE LOCK | “暴露秩二 Cauchy 数据自动给非零 source-cancellation 系数” | D-IFACE-PIVOT、D-NONRADIATING-SURFACE、受限 D-HOMOLOGY-DEGREE |
| Ramm 2024 terminal claim | FAIL | 论文 (2.4)：由一个入射方向的远源首项推出有限 \(y_0\) Green 核相等 | 横向偶极只作为 proof-obstruction |

审计还验证：高 sectoral outgoing multipole 可在固定远源射线上消失任意
预先给定的有限阶，却仍为非零解。因此给 bounded transverse offsets
不能把 fixed-angle 数据补成全入射数据。

### 8.8 Nodal branch 敌审

审计发现原稿在 \(\Delta(x_3^rQ)=0\) 后直接令 \(x_3=0\) 的一步对
\(r>2\) 只得到 \(0=0\)。第 7.10 节已改用系数递推 (7.27)，故
“非零调和多项式不含实 \(L^2\) 因子”与 no-tangency 结论保留。审计同时锁定：

- Malgrange 命题必须有完整双侧解析子簇；
- \(C^1\) no-switch 只适用于两条预先存在的正则解析 germs；
- (7.28) 的 rank two 是开面片函数空间秩，不是 seam 点值秩；
- 即使有共同 entire germ，横截 ownership envelope 仍可非 \(C^1\)。

所以该路线不是“缺一个等价引理”，而是同时缺**双侧延拓门**与
**radiation-aware 横截 switch 排除门**。

### 8.9 Stress tensor 敌审

独立审计通过了 pocket matrix Ward、plane-wave force/torque、
nested Hermitian virial split 及 backscatter \(k\)-导数式，并用
soft-sphere 回归检查了归一化。第一条错误是原稿声称任意
\(C^\infty\) ownership 接触/切触集合自动为 \(\mathcal H^2\)-零；
两张光滑图可以在正测度、无内点集合上接触。第 7.11 节已经改为
\(\partial^*G\)、测度法向和近似迹；承重等式不受影响。路线仍严格阻于
B-K-JET，且 \(\int_\Omega u^2\) 没有固定符号。

---

### 8.10 Relative Wigner--Smith 敌审

第三代审计重算 stationary phase、\(4\pi\)、第一槽线性共轭、壳层法向、
kernel-diagonal Ward 与双球校准，裁决为 **PASS WITH REPAIRS**。核心
(7.42)--(7.44) 与 fixed-shape/fixed-direction 的局部频率隔离通过。
两项修复已写入 7.14：

1. \(L^2\) 极限必须作用于实际 radiation traces，不能用不保持 equality
   的密度截断；
2. \(U-I\) 紧本身不足以声称非零谱必聚到 \(1\)；本证书不需要这一步，
   也不在阈值处调用 Riesz circle。

“fixed column 不决定 \(k\)-jet”只登记为当前**没有认证恢复定理**，不是
信息论不可能性命题。

### 8.11 Nodal-tunnel 敌审

审计裁决为 **PASS WITH SCOPE LOCK**。在嵌套、保留一侧旧壁、Definition
(7.37) regular-mouth 的类中，平坦间距、两零面、\(q=O(\delta)\)、全
Cauchy jet、奇反射和 SUCP 的每一箭头都成立；反射后没有通量 jump 的
\(\delta\)-源。半球壳 \(j_1P_1\) 模型也通过，但严格保留
“Lipschitz 棱 + Herglotz、非平面波”的标签。首个未证推广是：任意
光滑 coincidence-set edge 是否必含 regular flat-peel 点。

### 8.12 Global seam-topology 敌审

审计裁决为 **PASS AFTER NOTATIONAL REPAIR**。修复项只有 Alexander
duality 右端应为 reduced Čech \(\check H^2\)；正交两球模型、曲边奇反射
与 SUCP、角量子化、沿连通 seam 常角、Bessel closed-seam 压力模型及
Neumann 开片函数秩全部通过。特别地：

- 纯 topology 路线被全局几何模型严格杀死；
- “角连续且离散”只推出沿分支常角，不推出 seam 为空；
- 最终缺口仍必须识别单点 incoming \(\delta_d\) 与 Sommerfeld completion。

这完成了本次所有 surviving 新候选的非作者敌意审计。

### 8.13 G10 全文件数学/协议双审

最终数学审计先在 SHA
`fe6fb65393d5d64187bdcf559780febe246d6ede37937d8a72cb6aa74539fda5`
上给出五项非承重参数域/措辞修复；逐项改正后，又在 SHA
`b228cc76dd47a7198b1c9b6302219c1e2bbcc110d68ec35af320651a81bc3712`
增量复核，裁决 `PASS`、`FIRST_SUBSTANTIVE_ERROR = NONE`。

独立协议审计最初 fail-closed，准确找出：PWNCE 只是未证节点而非明写的
arrow、三组 theorem/equation 编号碰撞、11 个表格内数学竖线、两处漏斜线、
route 状态非单值以及 provenance 的离线边界。修复为 `UA-GLOBAL-001`、
`THM-*` IDs、拆分 tunnel 子路线、稳定外键和内容寻址归档后，审计员在
SHA `ad21a91d2fafdcb3695959b9942bb1e2e2baa42b9495eb78325300097eac16fd`
完成全量复核并裁决 `PASS`。其初审与终审报告分别以第 2.3 节的两个不同
哈希归档；没有覆盖失败记录，也没有把后置 audit bookkeeping 伪称为
重新证明数学定理。

### 8.14 G12 current/phase 非作者敌审

审计逐式复算 (7.51)--(7.57) 对应的弱测试、远区符号、backflow 体积
不等式以及 (n=0,3) 球壳 Wronskian，结论为 `PASS`。修复历史中保留了
三项可追踪记录：把未定义的 `Log` 命令改成
\(\operatorname{Log}\)；明确 \(\mathcal C_{k,d}(D)\) 的连通量词；
并把 \(\rho\) 加强为整个管状邻域内的 signed-distance 定义函数，避免
仅由 \(|\nabla\rho|=1\) 在面上错误识别 \(\Delta\rho\)。修后没有
FIRST FALSE EQUATION。审计没有把 (7.55) 晋升为无 backflow 定理。

### 8.15 G12 spheroid 非作者敌审

审计独立核对长、扁坐标的径向符号、能量恒等式、异常模有限性、轴向
湮灭多项式、偏轴 Jacobi--Anger 系数、trace-to-global coefficient 以及
Liouville--Sturm 外零点。三处初始错误均只是可定位排版：两个
`quad` 漏反斜线和 (5.3) 的乘积误写成逗号；修复后裁决 `PASS`，无承重
false equation。作用域被锁定为同中心、同轴、同焦坐标面。

### 8.16 G12 angular-microlocal 非作者敌审

第一版被 fail-closed：它把球面 analytic-WF/FBI 衰减指标的 no-go
错误扩张到 physical scattering wavefront。非零解析振幅
\(\rho e^{ik/\rho}f\) 的 outgoing scattering wavefront 非空，零振幅
则为空。候选全文随后改为只认证角向 \(\operatorname{WF}/
\operatorname{WF}_A\) 与相应 FBI 衰减集合，并明确 physical sc-WF
只能重测 residual、不能识别障碍物；完整 FBI 变换也不再被说成丢失解析
函数值。增量敌审最终裁决 `PASS`。这段失败记录保留，避免把局部修复后的
结论伪装成初版即正确。

### 8.17 G12 Liu terminal-claim 非作者敌审

审计员只收到恢复文本、PDF 与中性审计包。逐行得到四级区分：字面最早
错误是可修复的 \(D_2\ne D_2\) 下标；最早 sound-soft 实质缺口是接触
边界时跨界拼接未证；Case 2 还有差域有限性、邻接公共外域与全边界零迹
未证；决定性的精确假推论是“每个 Dirichlet 本征函数实值”。简单谱若
额外成立便会由 UCP 与平面波渐近直接排除 pocket，但原假设不给简单谱，
且任何实际 pocket 的实、虚部必独立。最终分类严格为
`ALREADY_REFUTED_AS_PROOF`，不是论文命题的反例。

### 8.18 AUDIT REGISTRY

下表是第 6.1 节 `AUDIT_ID` 的显式父表。每个审计文件都按字节冻结；
`audited object` 是 root assignment 与内容匹配所确定的对象，不一概伪称
审计报告自身嵌入了对象哈希。`binding evidence` 严格区分两种证据等级：
`AUDITOR_EMBEDDED_SHA256` 表示报告字节流内明写对象哈希；
`ROOT_ASSIGNMENT_PLUS_CONTENT_MATCH` 表示任务树/语义内容与现存对象匹配，
但历史报告没有自带密码学对象指纹。`independence` 中的“非作者”表示该
代理没有参与对应候选的推导。

| AUDIT_ID | audit artifact（lines / bytes / SHA-256） | audited object（SHA-256） | binding evidence | independence | verdict |
|---|---|---|---|---|---|
| `AUD-G7-IFACE` | `campaign009_artifacts/reports/g7_audit_interface_ramm.md`（632 / 17884 / `b7fe7693bd839d52b5f7a0fc6e70bd87da4ce65c4451cc247b90bab5f78c0c77`） | `campaign009_artifacts/reports/g6_interface_homology.md`（`6b4a94e6543c203f37d77b4a366e8d1d2d5176caf7f37bc876812d81557e72f0`） | `ROOT_ASSIGNMENT_PLUS_CONTENT_MATCH` | 匿名非作者 | `PASS_WITH_SCOPE_LOCK` |
| `AUD-G7-NODAL` | `campaign009_artifacts/reports/g7_audit_nodal.md`（414 / 18047 / `ad2dfb642dd41ce890dabb00da6e1512686e9a5e2c4e2a59522073e0bc350287`） | `campaign009_artifacts/reports/g6_nodal_branch_rigidity.md`（`4fb192cd66ce44ec4536e8baf3a135e1dfafdc00ef080941622d990ce050d1e6`） | `ROOT_ASSIGNMENT_PLUS_CONTENT_MATCH` | 匿名非作者 | `PASS_AFTER_LOCAL_REPAIR` |
| `AUD-G7-STRESS` | `campaign009_artifacts/reports/g7_audit_stress.md`（420 / 13414 / `1ccb352f9c8bb2d67c3c6f7327d9d9593747e6d20c0a276b43f9244dcd72a5e2`） | `campaign009_artifacts/reports/g6_stress_tensor.md`（`f62eb57c660769d8d2bf9ed41c50ecfdbf8be8e96782581f240861b5b01128ac`） | `ROOT_ASSIGNMENT_PLUS_CONTENT_MATCH` | 匿名非作者 | `PASS_AFTER_LOCAL_REPAIR` |
| `AUD-G7-RAMM` | `campaign009_artifacts/reports/g7_audit_interface_ramm.md`（632 / 17884 / `b7fe7693bd839d52b5f7a0fc6e70bd87da4ce65c4451cc247b90bab5f78c0c77`） | `campaign009_artifacts/sources/ramm2024.pdf`（`3ad2570a410c477a68ea84450310f125244a37bbb2e275adb80b6b580d0237c2`） | `ROOT_ASSIGNMENT_PLUS_CONTENT_MATCH` | 匿名非作者 | `FAIL_TERMINAL_PROOF`; proof-obstruction 通过 |
| `AUD-G9-TUNNEL` | `campaign009_artifacts/reports/g9_audit_tunnel.md`（313 / 9771 / `a2d42091579a59cec84c49c813399e21af34aeaff61d897aab4764e28ed25b61`） | `campaign009_artifacts/reports/g8_nodal_tunnel.md`（`caa226ac6160d804e5bc8239f54e2e6ad2fc1c67d84ebe225ea5426f5a272c66`） | `ROOT_ASSIGNMENT_PLUS_CONTENT_MATCH` | 匿名非作者 | `PASS_WITH_SCOPE_LOCK` |
| `AUD-G9-WS` | `campaign009_artifacts/reports/g9_audit_wigner.md`（475 / 12128 / `9cdccdbdb9f90260095d7ea2e46b5afae54aed460fbf756f7ccbee192f832ca9`） | `campaign009_artifacts/reports/g8_wigner_smith.md`（`765f36ad1e2f8ef2ad863be5736b7b71890d459cc0de4ed9829a33353a01d7c0`） | `AUDITOR_EMBEDDED_SHA256` | 匿名非作者 | `PASS_WITH_REPAIRS` |
| `AUD-G9-SEAM` | `campaign009_artifacts/reports/g9_audit_global_seam.md`（295 / 10773 / `caa29a9ef4537a26f30c4b8a31b888b06e3cc861943e744a66ff00e217df45bb`） | `campaign009_artifacts/reports/g8_global_seam_topology.md`（`cecb7b286aa0ed68e0879b165cc7b3c123310a33eb63760fbd841f7aa54f0793`） | `AUDITOR_EMBEDDED_SHA256` | 匿名非作者 | `PASS_AFTER_NOTATIONAL_REPAIR` |
| `AUD-G12-CURRENT` | `campaign009_artifacts/reports/g12_audit_phase.md`（142 / 3657 / `e5fef575fa26c0e31b2c0f97228153e4d1520829bef884dde9854b07363c5a14`） | `campaign009_artifacts/reports/g11_phase_current.md`（`9219a1fcfa20190e6397deb975a64f64821eed27ab383f3acbc1185edec6a487`） | `AUDITOR_EMBEDDED_SHA256` | 非作者 | `PASS` |
| `AUD-G12-SPHEROID` | `campaign009_artifacts/reports/g12_audit_separable.md`（182 / 8663 / `d3acf4e40f1c6c3e1dc331a31c4d4460c8f69edc13ec2a16c47cde7e24112a1e`） | `campaign009_artifacts/reports/g11_separable_ce.md`（`672e7a6353ba54d48fa8946b7468495904bb57ecf2094d71ec401e63a4ad66d0`） | `AUDITOR_EMBEDDED_SHA256` | 非作者 | `PASS` |
| `AUD-G12-MICRO` | `campaign009_artifacts/reports/g12_audit_microlocal.md`（283 / 12131 / `a0cf2119bbd0ffe52d8923209b5aa4c394013ef32388457509df4ee1ea261489`） | `campaign009_artifacts/reports/g11_microlocal_infinity.md`（`d355e9f924299cd4fea2c21aa9c1ea4d1d3b287720a1c38b5b3fc99cae080706`） | `AUDITOR_EMBEDDED_SHA256` | 非作者 | `PASS_AFTER_FAIL_CLOSED_REPAIR` |
| `AUD-G12-LIU` | `campaign009_artifacts/reports/g12_audit_liu.md`（140 / 9870 / `4c7fbbb1cd2fb8d1bb785308730ad1c68d9281978f664cd7a60d883d53b5e04b`） | `campaign009_artifacts/reports/g11_liu2016_audit.md`（`435f768e6e4d614059e6b07594f90c2f1f7a698d983e366028f72e417008627f`） | `AUDITOR_EMBEDDED_SHA256` | 非作者增量复核 | `PASS`; 终局证明仍为 `ALREADY_REFUTED_AS_PROOF` |

同一审计文件承载 `AUD-G7-IFACE` 与 `AUD-G7-RAMM` 两个不同 scope，故
父表按 `AUDIT_ID` 分行，而不错误地要求“一个文件只能有一个审计 ID”。

---

## 9. DEPENDENCY GRAPH

~~~mermaid
flowchart TD
    T0["Target: fixed k,d, true plane wave"] --> R["Rellich in common unbounded component"]
    R --> K["solid hull K and complete layers A_i"]
    K --> Z["capacity zero-extension"]
    Z --> EV["Dirichlet eigenfunction in every component"]
    EV --> FIN["only finitely many pocket components"]
    EV --> RI["Re/Im independence from plane-wave asymptotics"]
    RI --> M2["multiplicity >= 2"]
    M2 --> SP["lambda1 < k2; lambda3 <= k2; slab/radius/volume"]
    K --> AT["exposed attachment patch"]
    AT --> CQ["rank-two common Neumann trace"]
    T0 --> ADM["ADM-PHYS: physical plane-wave total fields"]
    ADM -. "UA-GLOBAL-001 / GLOBAL_UNPROVED" .-> PWNCE["plane-wave nodal-cavity exclusion"]
    PWNCE -->|"PROVED"| UNI["terminal uniqueness"]

    EV --> NEST["if a smooth closed outer sheet exists"]
    NEST --> GLUE["exact Cauchy gluing"]
    GLUE --> CL["near concentric shells: Riesz-cluster gap"]
    GLUE -. "ROUTE_LOCAL/BLOCKED: incoming must equal delta_d" .-> CE["terminal counterexample"]

    GLUE --> HEAT["exact heat-Herglotz standing sheet"]
    HEAT --> BLOW["s -> 1 standing endpoint blowup"]
    HEAT --> MB["m=0,1,2,3 transverse blocks"]
    MB --> MOM["canonical moments"]
    MOM --> ENT["entire continuation?"]
    ENT --> HW["Hartman-Wilcox mean?"]
    ENT --> SEP["analytic sheets allow both lift/nonlift witnesses"]
    HW --> LIFT["local L2 lift"]
    HEAT --> FE["corrected standing edge and Landau algebra"]
    FE -. "ROUTE_LOCAL/BLOCKED: Kato tube/all-mode tail" .-> MOM
    LIFT -. "ROUTE_LOCAL/BLOCKED: near gate + nonlinear Q + endpoint" .-> CE

    Z --> NS["nonzero compact nonradiating surface source"]
    NS --> PIV["exclusive exposed pivot: pocket sources independent"]
    PIV -. "BLOCKS" .-> HOM["interface cancellation blocked"]

    CQ --> SEAM["transverse ownership seam"]
    SEAM --> ANG["finite order + constant rational angle"]
    ANG -. "BLOCKS: topology/local PDE insufficient" .-> RAD["needs delta_d + radiation seam invariant"]
    RAD -. "ROUTE_LOCAL/BLOCKED" .-> PWNCE

    NEST --> WS["positive relative Wigner-Smith crossing"]
    WS -. "ROUTE_LOCAL/BLOCKED: requires k-jet" .-> PWNCE
    NEST --> TUN["local cavity-opening tunnel"]
    TUN --> FP["regular flat peel impossible"]
    TUN -. "ROUTE_LOCAL/BLOCKED: nonlocal redesign" .-> PWNCE

    EV --> CUR["capacity current: integral J = 0"]
    ADM --> FARJ["far zone J tends to k d"]
    CUR --> BACK["every pocket has finite-zone backflow"]
    FARJ --> BACK
    BACK -. "ROUTE_LOCAL/BLOCKED: no backflow prohibition" .-> PWNCE

    T0 --> SPH["confocal prolate/oblate separation"]
    SPH --> SPHU["all-direction uniqueness inside that family"]

    T0 --> AMIC["S-I angular analytic-smoothing"]
    AMIC --> AWF["angular WF indicators cannot test exact analytic value"]
    AWF -. "BLOCKS pure angular microlocal closure" .-> PWNCE

    EV --> LIU["complex Dirichlet eigenfunction"]
    LIU -. "BLOCKS Liu spectral-reality inference" .-> PWNCE
~~~

上图这个 **certified-core 子图** 无环：局部 heat/HW 分支不参与定理 7.1
的证明；全局证书也不依赖任一数值球壳系数。这里不声称第 5--6 节全部
自然语言 registry 已被形式化为同一个图；`DEPENDENCY_GRAPH = ACYCLIC`
在末尾快照中也只指这个已画并经 topological-sort 检查的子图。

---

## 10. QUANTIFIER AND CONVENTION AUDIT

### 10.1 PDE 与远场

\[
(\Delta+k^2)u=0,\qquad
u=e^{ikd\cdot x}+u^s,\qquad
u|_{\partial D}=0,
\]

\[
u^s(x)=\frac{e^{ik|x|}}{|x|}u^\infty(\hat x)+O(|x|^{-2}).
\]

所有终局陈述固定同一个 \(k>0\)、同一个 \(d\)、同一个 incident amplitude \(1\)，并对所有 \(\hat x\in\mathbb S^2\) 比较完整复值远场。

### 10.2 法向

| 记号 | 方向 | 使用处 |
|---|---|---|
| \(\nu_D\) | 从障碍物 \(D\) 指向其外域 | 直接散射数据 |
| \(\nu_K\) | 从实心外包络 \(K\) 指向 \(\Omega_\infty\) | (7.3)–(7.4) |
| \(n_G\) | 从结点腔 \(G\) 指向其补集 | 在暴露片等于 \(\nu_{D_j}\) |
| \(n_\Omega\) | 壳层外法向 | 外边界为 \(\nu_+\)，内边界为 \(-\nu_-\) |

粘合式始终沿同一几何法向比较，不把壳层内边界法向误作障碍物外法向。

### 10.3 内积、球谐与 \(4\pi\)

采用第一槽线性的

\[
\langle f,g\rangle=\int_{\mathbb S^2}f\,\overline g\,dS.
\]

球谐 \(Y_n^m\) 在 \(L^2(\mathbb S^2)\) 正交归一；
\(Y_n^0=N_nP_n\)，
\(N_n=\sqrt{(2n+1)/(4\pi)}\)。Herglotz 算子为

\[
(Hg)(x)=\int_{\mathbb S^2}e^{ik\theta\cdot x}g(\theta)\,dS_\theta.
\]

因此 Funk–Hecke 展开含 \(4\pi i^n\)。这正是 (7.14) 的常数来源。

### 10.4 空间

- 非光滑 \(G\)：使用 \(H_0^1(G)\) 上的 Friedrichs Laplacian，不假装有全局经典迹；
- 只在暴露光滑片 \(\Gamma_G\) 使用经典 Neumann 迹；
- \(\operatorname{Ran}G^*\) 与 \(\operatorname{Ran}(G^*G)\) 不互换；
- Hilbert 边界控制原像不自动是 \(C^\infty\) 或解析 shape speed；
- Bessel–Fock far gate 使用 \(\operatorname{Dom}D^{1/2}\)，不是
  \(\operatorname{Dom}D\)。

### 10.5 极限次序

| 次序 | 本文允许的结论 |
|---|---|
| 固定 \(s>0\)，\(n\to\infty\) | 可决定 canonical \(\ell^2\) gate；目前目标未决 |
| 固定 \(n\)，\(s\to0\) | 只给 formal jet；不能决定 fixed-\(s\) 尾 |
| \(s\uparrow1\) | standing sheet 爆破；不排除所有 complex branches |
| 有限截断 \(N\to\infty\) | 只有带 interval/radii tail 证书才可传结论 |

### 10.6 障碍物类

“障碍物”始终要求外域连通。若删除此条件，球壳

\[
D_1=\{a<|x|<b\},\qquad D_2=B_b
\]

具有相同无穷远外边界，从而对任意入射波同远场；这正是题目明确排除隐藏内部腔的原因。

---

### 10.7 续跑量词防火墙

| 机制 | 严格作用域 | 禁止外推 |
|---|---|---|
| interface pivot | 所有完整 pockets 的有限常系数组合 | arbitrary cell germs 或 distributional cancellation |
| nodal analyticity | 单一完整双侧解析 germ；暴露片距另一障碍正距离 | ownership seam 自动有共同 germ |
| Neumann rank two | 任意非空二维开面片上的实函数线性无关 | seam 点的两个数值非零 |
| pocket Ward | reduced boundary \(\partial^*G\)、测度法向、近似迹 | 一般 smooth contact set 自动面积零 |
| Wigner--Smith | 固定严格嵌套形状；形状正向解族的 \(k\)-导数 | 测量数据已经含 \(k\)-jet |
| no-flat-peel | 嵌套、保留旧壁、regular-mouth 单侧平坦剥离 | 任意病态 coincidence set 或非局部双面改造 |
| seam angle | transverse outer seam | tangency、flat switch、seam vertices |
| Ramm audit | 反驳从单方向远源首项到 Green 核的推理 | 横向偶极核是第二个物理障碍物 |
| phase current | 每个有界、连通容量 pocket；零延拓只在分布意义 | \(J\) 的经典粗糙边界法向或全局非负性 |
| regular sheet phase | 正则解析片，\(\rho\) 是管状邻域 signed distance | critical seam、相切或顶点处的 phase degree |
| spheroid theorem | 同一中心、轴、焦参数的长或非退化扁坐标面 | 三轴、异焦、异轴与一般形变 |
| angular microlocal | 固定 \(k\) 的球面角向 WF/WF_A 与 FBI 衰减指标 | physical scattering-WF 无法检测非零 residual |
| Liu audit | 只撤销该预印本证明，且 sound-soft 结论单独审计 | 论文命题为假或存在物理反例 |

NO_CERTIFIED_K_JET_RECOVERY 只表示本轮没有证明恢复定理，不表示已证明
fixed-column 到 \(k\)-jet 在信息论上不可能。几何/Herglotz/entire 压力模型
均明确不满足终局的真实单平面波量词。

---

## 11. EXACT OPEN CERTIFICATE

### 11.1 已严格证明的最强命题

对任意固定 \(k>0,d\in\mathbb S^2\)，若两个不同
\(D_1,D_2\in\mathcal A\) 产生相同完整复远场，则定理 7.1 的完整结点腔必存在；每个该腔：

1. 在容量意义属于 \(H_0^1\)，无需 Lipschitz 边界；
2. 同一完整隐藏域中这种连通分支只有有限个；
3. 使 \(k^2\) 成为至少二重的 Dirichlet 特征值，且
   \(\lambda_1<k^2,\lambda_3\le k^2\)；
4. 满足 (1.3)--(1.4) 的包围球、体积、slab 与直径障碍；
5. 必接另一障碍物的暴露光滑片；
6. 在该片继承实、虚秩二的公共 Cauchy 法向迹；
7. 若暴露面横截，交点只能位于一阶临界结点集。
8. 各完整 pocket 的零延拓曲面源有独占 exposed pivot，彼此不能作
   非零常系数消去；
9. 在约化边界上满足 rank-two 平移、旋转、伸缩 Ward 矩阵条件；
10. 严格暴露面片自动实解析；若 outer seam 横截，则消失阶有限、二面角
    为既约有理 \(\pi\) 倍数，并沿完全位于 regular transverse stratum 的
    每条连通 seam 分支恒定。
11. 零延拓相位流分布无散且积分为零；真实平面波远区前流迫使该腔在统一
    有界球内含严格的逆向 current 点。

此外，对固定障碍物对，坏入射方向有限并满足 (7.11)；闭包分离对和
非平凡 \(C^1\) 固定拓扑 isoscattering 路径被排除；任一同心严格嵌套
球对有定理 7.6 的开放排除邻域。局部保留旧壁的 regular-mouth 通道手术
由 `THM-TUNNEL-001` 排除；严格嵌套 equality channel 还必须以 (7.42)--(7.43)
的正 Wigner--Smith 斜率穿过。它们是一组真正的必要条件、局部及条件
唯一性定理，不是终局命题的换名。

此外，定理 7.17 对每个同焦长/扁旋转椭球一参数族给出所有真实平面波
方向下的严格唯一性。这一族结果依赖共同角基，不计入一般形状的终局箭头。

### 11.2 为什么证书不是 A

一般 \(C^\infty\) 域完全可以在 \(k^2\) 有多重 Dirichlet 谱；球的角向模态直接否定“二重谱不可能”。Pohozaev、flux Ward、局部结点角度和 Cauchy 秩目前均无全局符号矛盾。尤其在临界结点集上，光滑面可以交叉或交换 ownership。
正交两球证明纯拓扑允许闭 seam；Bessel 圆柱--平面模型证明有限阶、常
有理角及 Neumann 开片秩二仍与 Helmholtz 相容。相对 Wigner--Smith
只给非零 \(k\)-斜率，幺正性允许这种 crossing；原测量不直接包含该
\(k\)-导数，且本文没有认证的 fixed-column \(k\)-jet 恢复定理。
新的 current 定理只把所需反例限制为“有限区含 backflow”的结点腔，
没有证明这种 backflow 不可能；同焦椭球定理只覆盖一个可分离子类。角向
microlocal 指标又被解析平滑秩一模型证明过粗，不能替代障碍物可实现性的
非线性约束。

### 11.3 为什么证书不是 B

已有 exact 双结点面只对应 ultraanalytic heat-kernel Herglotz 入射。其 fixed-phase standing completion 在 \(s\uparrow1\) 时 outgoing multipoles 连分布都不定义，并且任一统一有界、正间距、\(C^{2,\alpha}\) 预紧子序列都会产生不可能的固定相位实平面波外场。其他 transverse complex branches 既未构造也未排除；它们的 first far gate 仍是 (7.21) 或其 \(m=0\) 版本。
空心壳屏蔽反例虽可在 Lipschitz/Herglotz 类用半球壳通道接通外域，但
regular-mouth \(C^\infty\) 平滑被边界 SUCP 排除；非局部重做全部外壁则
失去屏蔽机制并返回真实平面波双结点面门。

---

## 12. FIRST UNPROVED ARROW

定义单障碍物的容量平面波结点腔族

\[
\mathcal C_{k,d}(D)=
\left\{
G\subset X_D:
\begin{array}{l}
G\text{ 有界、连通、开},\\
0\ne u_D|_G\in H_0^1(G),\\
(-\Delta_G^D-k^2)u_D|_G=0
\end{array}
\right\}.
\tag{12.1}
\]

记 \(\mathrm{SFU}(k,d)\) 为以下全量词命题：对任意
\(D_1,D_2\in\mathcal A\)，若它们在同一固定 \((k,d)\) 下的全孔径
复远场相同，则 \(D_1=D_2\)。为避免把“未证命题”误叫作箭头，定义
\(\mathfrak P_{k,d}(D,G)\) 为下列已知前件的合取：\(D\in\mathcal A\)，
\(u_D=e^{ikd\cdot x}+u_D^s\) 是该真实平面波的唯一 outgoing 总场，
\(G\subset X_D\) 有界、连通、开，并且
\(u_D\rvert_G\in H_0^1(G)\)、
\((-\Delta_G^D-k^2)u_D\rvert_G=0\)。本证明链中唯一的全局未证箭头是

\[
\boxed{
\mathrm{UA\!\!\!-GLOBAL\!\!\!-001}:\qquad
\mathfrak P_{k,d}(D,G)
\ \underset{\text{UNPROVED}}{\Longrightarrow}\
u_D\rvert_G\equiv0
\quad\text{for all }D,G.}
\tag{12.2}
\]

其结论节点正是

\[
\boxed{
\mathrm{PWNCE}(k,d):\qquad
\mathcal C_{k,d}(D)=\varnothing
\quad\text{for every }D\in\mathcal A.}
\tag{12.3}
\]

从该节点到终局的箭头已经证明：

\[
\boxed{\mathrm{PWNCE}(k,d)\Longrightarrow\mathrm{SFU}(k,d).}
\tag{12.4}
\]

等价地，定理 7.1 已证明其逆否形式

\[
\neg\mathrm{SFU}(k,d)\Longrightarrow\neg\mathrm{PWNCE}(k,d).
\tag{12.5}
\]

这里必须同时写清两项限制：

1. (12.3) 比终局唯一性更强；任意抽象结点腔未必能提升为第二个
   \(C^\infty\) 障碍物，所以没有证明反向；
2. `UA-GLOBAL-001` 是所选正向证明链中的唯一全局未证箭头；第 5、9 节
   的其他虚线均为 `ROUTE_LOCAL/BLOCKED`，不与它竞争全局 first-arrow
   身份。PWNCE 不是终局的换名，也不构成 A 型解决。

要关闭 `UA-GLOBAL-001`，新论证必须利用“入射部分恰为一个平面波”这一
全局信息；纯局部谱论、一般逆源、reciprocity、generic 简谱或 Herglotz
稠密性都已被本轮压力测试排除。

本次新增的 current 定理把前件进一步强化为 (7.53)--(7.55)，但“存在
有限区 backflow”仍未被排除；同焦椭球定理只关闭一个严格子类；角向
microlocal 审计和两份终局声称审计都只杀死证明路线。因此它们没有创造
第二个全局红边，也没有把 UA-GLOBAL-001 改名为别的等价命题。

---

## 13. NEXT MACHINE-CERTIFICATION TASKS

本次只保留两个 load-bearing BIN/DONGYUE 候选；没有把辅助回归测试冒充
第三候选。

1. **`BD-CLUSTER-GAP`：Riesz-cluster 邻域的定量化。** 以给定有理
   \(ka,kb\) 区间为输入，严格枚举参考球壳轮廓内的所有角阶，给出
   \(g_0(d)\) 到 \(M_0\) 的 \(H^{-1/2}\) 下界、resolvent contour gap、
   conormal 最小奇异值及允许的 \(C^{2,\alpha}\) 扰动半径。该候选已有
   定理 7.6 的非定量证明，机器任务只量化邻域，不承担未证终局箭头。
2. **`BD-KATO-TUBE`：修复后的 transverse complex-front bridge。** 必须
   补齐可复放 Arb/Acb 程序、精确版本/输入/JSON，并在同一个复管道内
   同时认证 Kato 特征支、outer front、edge-weighted 全模 \(C^1\) 尾及
   finite-\(s\) Landau 临界点。只有这些通过后，才按“局部 thimble 
   \(\to\) finite-\(s\) relative homotopy \(\to\) 总 period”顺序继续。
   单独重放 standing root/Morse/count 或 tail 数值不构成此候选通过。

`BD-KATO-TUBE` 即使成功也只推进 Herglotz transverse gate；
`BD-CLUSTER-GAP` 只给局部严格嵌套唯一性。二者都不能单独晋升 A/B。

---

## 14. PROVENANCE / REFERENCES

初始 packet 发现阶段没有用文献检索替代机制推导；本次续跑在机制冻结后
专门检索、恢复并下载了两个明确声称终结该 fixed-angle 命题的一级来源，
逐式敌审其证明。其他引用只用于核验已命名定理的题名、量词和 DOI。

1. P. Stefanov and G. Uhlmann, “Local uniqueness for the fixed energy fixed angle inverse problem in obstacle scattering,” *Proc. Amer. Math. Soc.* 132 (2004), 1351–1354. [AMS/DOI](https://doi.org/10.1090/S0002-9939-03-07363-5). 该文是局部唯一性，不是本文件的全局 A。
2. D. Colton and B. D. Sleeman, “Uniqueness theorems for the inverse problem of acoustic scattering,” *IMA J. Appl. Math.* 31 (1983), 253–259. [Oxford/DOI](https://doi.org/10.1093/imamat/31.3.253). 其结论带尺寸/数据条件。
3. D. Gintides, “Local uniqueness for the inverse scattering problem in acoustics via the Faber–Krahn inequality,” *Inverse Problems* 21 (2005), 1195–1205. [DOI](https://doi.org/10.1088/0266-5611/21/4/001). 本文的包围球阈值机制与其先例一致。
4. N. Honda, G. Nakamura and M. Sini, “Analytic extension and reconstruction of obstacles from few measurements for elliptic second order operators,” *Math. Ann.* 355 (2013), 401–427. [DOI](https://doi.org/10.1007/s00208-012-0786-0). 其非解析边界量词不能替代一般 \(C^\infty\) 结论。
5. J. A. Barceló, M. Folch-Gabayet, T. Luque, S. Pérez-Esteva and M. C. Vilela, “The Fourier extension operator of distributions in Sobolev spaces of the sphere and the Helmholtz equation,” *Proc. Roy. Soc. Edinburgh A* 151 (2021). [Cambridge/DOI](https://doi.org/10.1017/prm.2020.80). 支持 Hartman–Wilcox 型 Herglotz 类刻画；本文件仍独立校准了 (7.14) 的常数。
6. D. Colton and R. Kress, *Inverse Acoustic and Electromagnetic Scattering Theory*, 4th ed., Springer, 2019. [DOI](https://doi.org/10.1007/978-3-030-30351-8). 用于直接问题、Rellich、远场与球谐规范的标准背景。
7. NIST Digital Library of Mathematical Functions, §§10.47, 10.50, 10.60. [DLMF](https://dlmf.nist.gov/10). 用于 spherical Bessel/Hankel 定义、Wronskian 与加法公式。
8. T. Kato, *Perturbation Theory for Linear Operators*, 2nd ed., Springer,
   1995. [Springer/DOI](https://doi.org/10.1007/978-3-642-66282-9).
   定理 7.6 只使用 norm-resolvent 连续、Riesz 投影与有限维谱簇识别，
   不引用多参数联合解析 eigenbranch。
9. A. G. Ramm, “Inverse Obstacle Scattering With Non-overdetermined
   Data,” *Annals of Communications in Mathematics* 7 (2024), 264--266.
   [Publisher/DOI](https://doi.org/10.62072/acm.2024.070305).
   该文明确声称 fixed-\(k\)、fixed incident direction 的唯一性；第 7.12
   与 8.7 节逐式指出其 (2.4) 不由前式推出，并给独立反模型。这里只否定
   该证明，不声称反驳论文命题本身。
10. F. T. Smith, “Lifetime Matrix in Collision Theory,” *Phys. Rev.*
    118 (1960), 349--356.
    [APS/DOI](https://doi.org/10.1103/PhysRev.118.349).
    用作 Wigner--Smith 机制的一手历史来源；本文的相对嵌套恒等式仍由
    Green 公式独立推导并由双球校准。
11. N. Garofalo and F.-H. Lin, “Monotonicity Properties of Variational
    Integrals, \(A_p\) Weights and Unique Continuation,” *Indiana Univ.
    Math. J.* 35 (1986), 245--268.
    [DOI](https://doi.org/10.1512/iumj.1986.35.35015).
    支持奇反射后 Lipschitz 主系数椭圆方程的 SUCP 门。
12. B. Malgrange, *Ideals of Differentiable Functions*, Oxford
    University Press, 1966, Chapter VI, Proposition 3.11.
    本文只在“完整双侧实解析子簇包含同维嵌入 \(C^\infty\) 流形”的精确
    量词下使用该定理。
13. G. Liu, “Uniqueness of scatterer in inverse acoustic obstacle
    scattering with a single incident plane wave,” arXiv:1610.03237v7.
    [arXiv record](https://arxiv.org/abs/1610.03237). 第 7.19 与 8.17 节
    只撤销该版本的证明，不宣称其 Theorem 1.1 为假。
14. R. Griesmaier, N. Hyvönen and O. Seiskari, “A note on analyticity
    properties of far field patterns,” *Inverse Problems and Imaging* 7
    (2013), 491--498. [DOI](https://doi.org/10.3934/ipi.2013.7.491).
    用于核验远场核对两个方向变量的联合实解析性；角向 no-go 的作用域
    与 physical scattering-WF 的修复由本文独立审计。
15. NIST Digital Library of Mathematical Functions, Chapter 30,
    “Spheroidal Wave Functions.” [DLMF](https://dlmf.nist.gov/30).
    用于核验分离方程规范；定理 7.17 的有限异常窗与无限平面波角谱在本文
    逐式证明。

### 14.1 PROVENANCE AUDIT

| 项目 | 审计结果 |
|---|---|
| 原始性 | 八个原文件的哈希、行数、bytes 全部在第 2.1 节冻结；主文档修改前哈希也冻结 |
| 盲性 | 三个审计代理只接收 A--H 中性 hard-link；任务文本不含作者或窗口信息 |
| 独立性 | 全局/range、跨包常数、front/数值三组作用域分离；承重增量至少有两组交集确认 |
| 证据等级 | 手算恒等式、解析无限尾、打印数值、可复放区间证书四级分开；本轮没有把后两级混同 |
| 交叉授粉 | 只把 A/C 的容量--谱簇、D 的 range separation、E--G 的符号/解析尾中已通过部分并入 |
| 续跑代际 | G6/G8/G11 三批新机制分别由独立 G7/G9/G12 敌审；最终主文另交 G10 及本次后置全文件复核 |
| 终局候选 | Ramm 2024 与 Liu 2016/2017 的 PDF/抽取文本均冻结哈希；两份证明分别在 Green-column swap 与 complex-eigenfunction/topology-trace 处失败，但两命题均未被宣称为假 |
| 作用域修复 | 结点 repeated-factor 证明、stress reduced-boundary、Wigner--Smith 的 \(L^2\) passage、Alexander--Čech 记号均按非作者审计修复 |
| 离线可复放边界 | A--H、G6--G12 与两组终局声称源均复制到 `campaign009_artifacts/` 并可重算哈希；P1--P3 旧输出仅属 transcript 证据，不计入最终离线放行门 |
| 机器候选 | 仍只保留 `BD-CLUSTER-GAP` 与 `BD-KATO-TUBE` 两项；新局部恒等式未冒充第三项 |
| 终局门 | 无包被标 `TERMINAL_CANDIDATE`；故没有进行伪造的 A/B promotion |

---

## 15. FINAL STATUS SNAPSHOT

> TERMINAL_UNIQUENESS = NOT_PROVED  
> TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED  
> EXACT_OPEN_CERTIFICATE = CERTIFIED  
> STRONGEST_GLOBAL_THEOREM = FINITE SOLID-HULL ATTACHED RANK-TWO NODAL-CAVITY THEOREM WITH \(\lambda_1<k^2,\lambda_3\le k^2\)  
> LOCAL_NESTED_THEOREM = EVERY CONCENTRIC BALL PAIR HAS A \(C^{2,\alpha}\) EXCLUSION NEIGHBORHOOD  
> FIRST_UNPROVED_ARROW = UA-GLOBAL-001: ADM-PHYS \(\Longrightarrow\) NO NONZERO CAPACITY NODAL CAVITY  
> PROVED_SUFFICIENT_ARROW = PWNCE(k,d) \(\Rightarrow\) SFU(k,d)  
> REVERSE_ARROW = UNPROVED AND NOT ASSUMED  
> HIST_EDGE = BLOCKED  
> HW = BLOCKED_AT_EQUIVALENT_LEMMA  
> LIFT / DUAL = BLOCKED_AT_EQUIVALENT_LEMMA  
> COUNTER / ALT-SEED = BLOCKED  
> MBLOCK = REDUCTION CERTIFIED, RANGE UNDECIDED  
> PACKETS = 8 HASHED; 3 ANONYMOUS CROSS-PACKET AUDITS COMPLETED  
> CONTINUATION_GENERATIONS = G6/G7, G8/G9, AND G11/G12; 9 NEW MECHANISM FAMILIES, 10 NON-AUTHOR AUDITS  
> INTERFACE_HOMOLOGY = POCKET-ONLY CANCELLATION REFUTED; CROSS-FIELD BLOCKED  
> NODAL_TUNNEL = REGULAR-MOUTH FLAT PEEL REFUTED; NONLOCAL REDESIGN OPEN  
> GLOBAL_SEAM = TOPOLOGY REFUTED; TRANSVERSE ANGLE QUANTIZATION CERTIFIED  
> RELATIVE_WIGNER_SMITH = POSITIVE K-CROSSING CERTIFIED; FIXED-K CLOSURE BLOCKED  
> RAMM_2024_TERMINAL_CLAIM = PROOF FAILS AT (2.4); PROPOSITION REMAINS OPEN  
> PHASE_CURRENT = CAPACITY CONSERVATION AND FINITE-ZONE BACKFLOW CERTIFIED; NO SIGN CLOSURE  
> SPHEROID_FAMILY = CONFOCAL PROLATE/OBLATE ALL-DIRECTION UNIQUENESS CERTIFIED  
> ANGULAR_MICROLOCAL = PURE ANGULAR WF CLOSURE REFUTED; PHYSICAL SC-WF SCOPE REPAIRED  
> LIU_2016_TERMINAL_CLAIM = PROOF FAILS AT TOPOLOGY/TRACE AND COMPLEX-EIGENFUNCTION STEPS; THEOREM REMAINS OPEN  
> FRONT_EDGE = SYMBOLIC SIGN REPAIR CERTIFIED; CLAIMED INTERVAL ARTIFACTS NOT REPLAYABLE  
> BIN_DONGYUE_CANDIDATES = BD-CLUSTER-GAP, BD-KATO-TUBE ONLY  
> DEPENDENCY_GRAPH = DRAWN CERTIFIED-CORE SUBGRAPH ACYCLIC; FULL REGISTRY NOT CLAIMED  
> TERMINAL PROMOTION = NONE
