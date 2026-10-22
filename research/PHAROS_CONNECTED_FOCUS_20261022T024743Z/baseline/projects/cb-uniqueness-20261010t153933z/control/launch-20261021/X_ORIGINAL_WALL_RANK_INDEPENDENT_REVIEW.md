# X 原壁 conormal 秩：完整候选独立阅读

execution_backend: PHAROS  
reader: sub57  
assessment: **ADVICE_ONLY_NO_CARRYING_GAP_FOUND**  
对象：stage11n round22 完整原壁秩候选；GM `592ef5583cc08207`。  
冻结起点：2026-10-21T20:11:43Z；结束绑定：2026-10-21T20:16:37Z。  
本文是阅读意见，不是原生验证结果，也不改变候选的 unverified / fact_id=null 状态。

**来源披露：我此前在 `X_CONORMAL_SHAPE_RANK_SCREEN.md` 提出了实部三阶奇性、正辐射虚部、有限 jet 奇偶比较这一机制。n22 独立写出了本次完整证明，我没有撰写其作者稿。本次“独立阅读”指逐步审查工人的实际论证和实际承重原文，不表示机制来源独立，也不借此前建议或另一助手的阅读作正确性依据。**

我已亲读完整 S/P/RESULT/SOURCE_SCOPE/SELF_AUDIT 和自然报告，并核对其实际使用的 C054、Taylor 及形状导数原文。未发现承重错误或缺口。其准确结论是：每个原合法三维 CB 障碍、原固定单位平面波、每个实际 q 的零点 y0、每个壁邻域 Sigma，实速度空间 C_c^\infty(Sigma\{y0}) 在 h ↦ -Lambda_D(hq)(y0) 下满射到复数平面的二维实空间。作者给出的标量拉回和两类核输入均在同一完整证明内。

## 固定对象与实际本人阅读

快照目录相对项目根为  
`subagents/sub57/review_binding/X_ORIGINAL_WALL_RANK_20261021T2011/`。

其中 `PACKET/` 保存整包原字节；`AUTHOR_REPORT.md` 保存自然报告；`GM_EVIDENCE.md` 保存实际原生返回的完整证据；`EXTERNAL/` 保存本次所读原文版本及文档渲染。没有修改作者文件。

| 对象 | 本次本人实际阅读范围 | SHA256 |
|---|---|---|
| STATEMENT.md | L1–110 全文 | e6a75aa8651b0e465e13a3f68dba1a26e697299329dd0cde65cbd3ba101b57a1 |
| PROOF.md | L1–698 全文，连续三段读取 | 7585d644f6411cda3bc7184c72ba2b429850e0c2164df52b0e2d225ccb5f5b3e |
| RESULT.md | L1–59 全文 | 3bec5e1f3ce248073e5ff09810a65f6ba6f33e581c057436cb2e81763848b8a2 |
| SOURCE_SCOPE.md | L1–166 全文 | 920f89c9b031aa62b3f229d30ea6542d526657dc7667a8445eca06e51d356640 |
| SELF_AUDIT.md | L1–63 全文 | 45d4eb6db556941198fa7ab82630ab9ddb7aed525d754e835c0c2e7fdef78d1a |
| 自然报告 20261021T200730Z.md | L1–164 全文 | 492c5db63f65dd06fe07bed8683789ee1666a7aacafe0b8aace7c934494995ac |
| PUBLICATION.json / SOURCE_HASHES.sha256 | L1–19 / L1–17 全文 | 全文件哈希见 START_SHA256.txt |
| 固定 PROBLEM / 当前 GUIDANCE / 本任务 | PROBLEM 全文；GUIDANCE 起点版本 L1–135 全文；任务全文 | 后两项已另存快照 |

起止 `START_SHA256.txt` 与 `END_SHA256.txt` 对全部十个作者对象逐字相同；随后 sha256sum -c 十项全部通过。所读外部文件与两个实际原生 fact 文件另有 `SOURCE_BINDING_SHA256.txt`，九项检查全部通过。

原生 gm_get 在不传 project 参数时成功取回此项目条目。开始与结束返回均为 unverified、fact_id=null，evidence 长度均为 **55,795 字符**，结束证据与开始证据完全相同。完整证据中的 S、P、RESULT、SOURCE_SCOPE、SELF_AUDIT、SOURCE_HASHES 六个文件，扣除明确的文件标题及分隔符后，分别与快照 **逐字相同**。没有通过摘要、前缀或哈希声称正文相等。逐文件字符数和比较结果见 `GM_BINDING.json`。

## 承重原生前件与历史原文

只采用作者指定的两个原生直接前件：

- `2c98210dc59fde04`：实际 fact_get 取回完整陈述；本人读取其几何、固定 p、FF4、光滑实际 q 的前提及第1项。第1项确实包含每壁点有限非零复切向 Taylor jet，比本证明实际使用的非平坦性更强。没有把原 q 的相位结论直接移给 qK。
- `edce6d1507222d53`：实际 fact_get 取回完整陈述；本人读取前提、法向、FF4 定义及第1项完整光滑出射配对；另亲读固定 fact 文件 L300–400 的解析输入、外域求解、壁正则性与 Rellich 论证。其 beta=k/(8pi²)，除以 2i 后恰得本稿 k/(16pi²)。未把其它项的两壁特殊几何带入本命题。

两个完整返回陈述已保存为 NATIVE_2c982_STATEMENT.json 与 NATIVE_edce6_STATEMENT.json；“取回全文”和上述“本人承重阅读范围”分别记录，不冒称重审两个事实的全部证明。

C054 使用同项目历史镜像的固定 commit  
`5afeef3da02a27edf671e3b35f90083fd504ec03`，路径前缀为  
`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/`。

| 历史对象 | 本人阅读 | 本次独立字节绑定 |
|---|---|---|
| native_phase_044/P.md | L1–38，即 §§1–3；L152–193，即完整 Appendix F | git blob 841748361248108ca52c443463c74d85fed5f050；SHA256 42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc |
| verification_001/RESULT.md | L1–58、L126–139 | git blob aed535766fe81c907f0774c57ac3b67d22ddbe5e；SHA256 1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d |

我实际对上述 commit:path 执行 rev-parse 和 git show，取出的两份正文分别与作者 SOURCES 中对应文件 cmp 相同。真实历史审查为 run `20260917T234708Z_4fd6c40cb31f`，原文 terminal PROVED；所读范围明确审了逐壁点 Poisson 非零及固定完整外逆。此记录保留其高可信历史身份，不替代新合成命题的本项目验证。没有要求重证 C054 全命题，也不将未读的 P39–151 / review59–125、140–157 记成本次全文阅读。

## 实际外部来源及访问情况

**Taylor，作者实际采用的直接局部层势路线。** 我亲读 [The Dirichlet-to-Neumann Map and Fractal Variants](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf) 固定本地文本 L291–585，覆盖 Chapter 2 设置、§2.1、完整 §2.2；另将本地 PDF 印刷 pp.12–13 渲染并目视核对 (2.2.1)–(2.2.14)。PDF 共112页；SHA256 为 `925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144`，文本为 `59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72`。作者网址本次可访问。

原文确实给光滑壁单、双层的阶数、单层椭圆主符号、Green 层势关系及由参数子得到 DtN 符号的推导。其基本解取 Delta-V 的逆，单层符号为负；其 DtN 是有界调和问题。n22 没有直接移植这些符号、正性或自伴性到出射 Helmholtz，而在 P§4 展开自由基本解、重新核对跳跃号，并完成真实外域和点态余项的传递。这是合法的来源范围应用；不要求改用另一助手的组合场方案。

**形状导数来源。** 我亲读 [Escapil-Inchauspé–Jerez-Hanckes, arXiv:2011.10344v1](https://arxiv.org/pdf/2011.10344v1) 固定文本 L550–608，并目视本地 PDF 印刷 pp.9–10，核对 Theorem 13、(20)、(26) 及显示证明。PDF SHA256 为 `963dcaafe020d618927460f3a395b8cd250ebb99bb9240a293c20695ed1b0aa9`，文本为 `fbf62f6525dae79d9dde3c397fd76af53688fb5d276196cdcc79f80a573bd7a8`。网页工具的 abs/v1 入口返回 cache miss，随后 exact-v1 PDF 成功访问；本地完整原文一直可用。以版本和字节绑定，不推定其标题页日期与 arXiv 时间的关系。

这里该文只是光滑纯法向标量公式的佐证。P§1 自己从拉回梯度和单位法向推导公式，并从固定弱逆证明所需可微性；未靠一般 material/density 记号的含糊之处或未核更强算子范数结论补缺口。

**交叉检查卡。** 我亲读 `literature/notes/X_boundary_dtn_kernel_sources_20261021.md` L1–126 全文。它说明 CWGLS/Grubb/Taylor Short Course 的另一条 K1 路线，且明确不支付 K2。这不构成 n22 的缺口：n22 的 K2 由本稿 §§2–3 单独落实。此卡只是交叉检查，本次没有冒领其中三部其它作品的原文阅读信用，也没有将它们添为新的承重前件。

所有实际承重来源均有可用完整本地版本。没有因一个网页入口失败而留下未读承重段。

## 按实际证明检查的关键接口

### 1. 固定完整外逆和标量形变，P1–175

P24–90 保留每一个球谐、低模态及真实频率；Hankel Wronskian 的正虚部、固定频率高阶渐近、强制参考形式、紧扰动及唯一性合起来给完整外域逆。这里没有在有界材料内求逆，也没有将几何统一 resolvent 常数当作前提。C054 Appendix F 与本稿的重述在实际所需范围一致。

P100–129 使用全壁管状邻域的实向量场和紧支撑环境微分同胚，因此材料、边界、外域连通性和嵌入拓扑均保留。外球载荷始终是原物理 p 的 partial_r p-T_R p。A_t=J_t F_t^{-1}F_t^{-T} 的弱形式在固定 H1 空间可微；H1 逆与局部差分商方程的有限阶椭圆估计足够提升到每个固定光滑半范数。这里需要的是每条光滑形变的局部结论，无任意形状族统一性。

P131–167 的 Eulerian 导数是实际出射场 v_h=-P_D(hq)，乘法次序为先 hq 后 Lambda_D。单位法向和梯度拉回给
dot(qtilde)=partial_nu v_h+h partial_nunu U-grad_Gamma h·grad_Gamma U；
原壁零迹和 PDE 给 partial_nunu U=-Hq。故 scalar 公式的 -Hhq 不能漏掉；它恰在 q(y0)=0 时消失。作者另列密度拉回的面积项，没有把两种约定混淆。

### 2. 完整核、转置、虚部和每点严格性，P177–336

Green 构造保留整个外域修正。流体域内边界的外法向是 -nu；这与 L G=-delta 配合，给正号 Poisson 表示及外域 Df-S Lambda_D f。P197–220 的双线性 Green 关系是转置对称，不是 Hermitian 自伴。

P222–247 先在完整固定逆中作远极点展开，再在固定壁取法向导数，得到 Q(omega,y) 及其 S²×Gamma 联合光滑性。这里其它平面方向只用于数学核表示，没有增加实际入射数据。

P255–280 从任意光滑 f,g 的配对得到 (Lambda-Lambda*)/(2i)=k A*A/(16pi²)。再用转置对称，伴随核才等于逐项共轭核。因 Q 联合光滑，整个分布虚部等于光滑 Gram 核；张量测试足够确定分布。Gram 表达本身只先给 Hermitian 核，作者另外从逐项虚部和转置推出其实对称性，顺序正确。没有直接对 delta 数据套有限能量公式。

P282–334 不是以“正算子”冒充每点正对角。其有限 normal-jet 递推构造 w，令 w|Gamma=0、partial_nu w(y)=1，同时源 f 在壁消失到足够高阶；切离壁的 f_delta 在 H^N 收敛，固定源逆使 w_delta 在壁 collar 的 H^(N+2)、进而 C1 收敛。若对应 P_y 恒零，分离源表示将强制所有 normal traces 为零，与极限矛盾。随后 Rellich 与连接性给 Q(.,y) 非零。因此每个 y 的 B(y,y)>0，包括原 q(y)=0 的点。该论证与实际亲读 C054 §2 相同，未删除临界点。

### 3. 左参数子、共振和平滑复合，P338–477

局部图中单层的度 -1 主核及正符号 1/(2|xi|_g) 与采用的 Phi_k 符号一致。双层的 normal·chord=O(r²) 降阶，Helmholtz 的 ik/(4pi) 项光滑，其余修正更低阶。完整双层迹保留半跳跃，未把整个迹误当作阶 -1。

P417–442 只构造 E S=I+R_infty，不要求 S 可逆。P444–462 对真实完整出射场使用 S Lambda_D=-I/2+C，得到
Lambda_D=-E/2+EC-R_infty Lambda_D。
这保留所有真实内共振和全球外域修正。

最需防止循环的是最后一项：仅说 R_infty 光滑并不足以任意后乘未经控制的算子。作者实际用先前证明的转置对称，将 Lambda_D 放到 R_infty 的第二变量；固定逆已给 C^\infty→C^\infty 连续性，所以其平滑参数族仍联合光滑。这个步骤在得出 Lambda_D 属于 Psi^1 之前已有依据，不循环。E 的主阶与 EC 的零阶余项由此给 -|xi|_g 主符号和完整 S^0 余项。

### 4. 从符号到方向统一的实际核，P479–540

本稿没有停在抽象主符号。固定正交切平面图的输出点后，乘子 -|xi| 的离对角核由半空间 Poisson 核的 t 导数给出，常数确为 **+1/(2pi)**。低频截断只给光滑有界项。

对 S^0 余符号，P504–515 给频率环估计 2^(2j)(1+2^j r)^(-N)。分别求和 2^j r<=1 与 >1，在 N>2 时均为 O(r^-2)，不依赖方向。这支付从符号到点态核的额外一环。

坐标核是物理面积核乘 J_Gamma(z)，不是同一个密度约定；本图 J=1+O(r²)，除回以后仍保留同一首项与误差阶。故 A>=c r^-3 在全部小方向成立。虚部光滑与 B(0)>0 来自 §§2–3，不从实主符号推出。曲率、Jacobian、完整低阶作用均留在估计中。

### 5. 穿孔支撑、有限 Taylor 和两个实方向，P542–698

P544–559 的全空间秩判据按双线性转置定义 distribution row；实际证明 P561 起只在支持离开 y0 的子空间使用普通核积分。不将 q(y0)=0 当作消去 delta 导数的理由。

不满射到二维实目标，确实给一个对整个实测试空间共同有效的常相位 beta。基本引理使 Im(e^(-i beta)qK)=0 在完整穿孔片逐点成立，不能随点重新选相位。

接受前件只用于得到 q 的最小有限阶 m。由 A b+B a=0 和 A>=c r^-3 推得 b=O(r^(m+3))；只除以 A，没有除以 q 或 a_m。光滑函数的这个估计足以逐阶排除 b 的低 Taylor 系数，故 a_m 非零；b_(m+3) 可以为零。误差 O(r^-2)b 在除以 r^m 后是 O(r)，B 的变化与其余 Taylor 余项也消失。于是所有方向上有
(1/(2pi)) b_(m+3)(theta)+B(0)a_m(theta)=0。
在 theta 与 -theta 比较，次数相差三，得 2B(0)a_m=0，矛盾。这不要求解析墙、Taylor 级数收敛或 a_m 各向非零。

最后两点的非共线核乘积由真实实值面积归一 bump 逼近，行列式连续性保留非零。两支撑紧含穿孔片，故可取在 y0 的空间邻域恒零的 ambient extensions。没有隐含两速度范数、缩小片或障碍族的统一定量控制。

## 错误、修订类型与完整对象就绪性

- **critical_errors：未发现。**
- **carrying_gaps：未发现。**
- **必须的数学改动：未发现。**
- **必须的来源范围修复：未发现。** 当前 SOURCE_SCOPE 已正确限定 Taylor 的 bounded harmonic/local layer 输入、C054 的实际旧范围，以及 shape 文献的佐证身份。将来若整理引用，应保留这些精确角色和原字节；无需为了采用另一条来源卡而改写一个已闭合的论证。
- **完整对象阅读就绪：是。** S/P 和辅助说明已全文读完；直接原生前件范围吻合；实际承重历史、外部文本均已访问并亲读；六文件 GM 逐字绑定、十对象前后哈希绑定均完成。本意见针对整个现有命题，没有要求拆成若干小事实。
- **原生接受：否。** 结束回读仍为 unverified / fact_id=null。本次没有 gate、提交权限分配或接受宣告。

这份结果只支付原壁零点的形变评价秩。证明末尾对范围的限制与正文相符：没有同远场形变、当前 q 的空间横截性、一般泛型结论、第二壁保持、X 圈排除或 N/CB/SC 唯一性。本文不新增这些消费者，也不将三维的奇数三阶比较转用到二维。

本次只完成指定阅读卡与助手快照。没有 fact_submit、actor/worker/Goal 启动、数学计算、作者字节修改、私有 worker memory 读取、路线/事实图/全局记忆手改、模型账户变更或对外发布。PDF 提取文本复用与渲染仅用于原文阅读。本有限任务在完整冻结对象已评估后自然结束。
