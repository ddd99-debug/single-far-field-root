# C149 后继数学关卡：非 T 承载源域与有限输运闭性

状态：**研究设计备忘，未派单**。这不是 C150 的启动提示词，不启动 Rethlas、Horizon、原生核验、Goal 或新时钟。所有新增提议均为 TASK_DESIGN，没有新的数学接受。

## 1. 固定已经取得的起点

保持 C149 两个冻结包、原 kappa/delta、系数一平面波及其 sharp、原 D 的全部 CB 量词、同数据假设与严格嵌套条件。原支持点 A、nu、原 t、b、完整 G/R_g、原 A0/A1/015/叶图和根标签都固定。原 C0 非零的 [b,b+2R_g] 路线与 C0=0 未解输入分开登记；T_QN 与一般 CB 分开登记。[LOCK] [STMT2]

可用起点是实际构造的 Xi_mu、其 I_sigma(Xi_mu)=-U_sigma^G 周期，以及已审正长度的完整同 Q 历史。可使用等效完整 graph 表示，但须保留已证明的帽/graph 边界转换。后续 D003–D006 仅是候选计算，要按具体消费范围重建，不能用归档或引用链接代替证明。[PROOF2] [SCOPE]

## 2. 候选主任务：把“局部可继续”变成“能走完指定整段”

设 R 为原参数 B 中那些已经有有限、完整、保周期同 Q 源史覆盖 [b,B] 的参数。C149 已证明 R 含有一段从 b 出发的正长度区间。任何已经建立的最后一个正半径环境球也允许小范围后继；这类局部可继续性不能证明 sup R 到达 b+2R_g。

后继研究应证明一种能在原固定终点之前阻止源域/根/表示退化的具体机制。它需要从原输入和已经建立的实际场推出，不能把“所有需要的场值存在”“所有余量有统一下界”重新作为假设。

一种足够具体的正向交付形态是：

1. 给出包含完整承载源面和所有侧面的先验已知场域，或构造确实更宽且匹配原 U_D 的全场域。
2. 在该场域内给出连续、分段光滑的完整源链族及实际补偿，核对所有端面、内外壁、侧面与闭切割分量。
3. 在整个目标参数区间证明源域、根和参数化所需的正余量，或给出有限张完整图逐段承担这些余量。
4. 最后才用紧性提取有限环境目标球及同 Q 重叠。

这不是条件定理的完成标准。必须证明该具体原问题满足所列条件。若使用极限 B_n 趋于 B_c，则应先证明场标签和有效源类在极限处仍有可用完整邻域，而不是在 B_c 未到达时先把 U_arr(B_c) 当成新源数据。

## 3. 第一个研究关卡：实际全场域扩张

对选定构造，应明确列出

$$
\mathcal S_{\rm req}
=\left(\bigcup_j {\rm supp}(\Gamma_j)\right)
\cup\left(\bigcup_j {\rm supp}(\Delta_j)\right)
\cup\left(\bigcup_j {\rm supp}(H_j)\right),
$$

其中 H_j 只需在其实际使用的目标重叠窗口满足相应根条件。每个源片须有在使用之前建立的 U_+、U_- 完整全纯场胚、梯度及原标签连接。

“源几何存在”与“实际全场在该源几何附近存在”必须分别登记：

| 项目 | 必须提供的证据 |
|---|---|
| 几何 collar | 实际参数化、复法向与核零几何所需余量 |
| 实际场 collar | 同一个物理 U_D 的三复变量全纯扩张、全导数和原已知开集匹配 |
| 标签连接 | 在完整环境开集上的证明，不是投影相同或 Q 上同为零 |
| 使用次序 | 源值先于待证明到达场成立，依赖图无循环 |

D006 的实帽非特征估计可以作为研究几何 collar 的候选入口，但它本身不提供实际 U_D 的全场扩张。即使一个几何 collar 已经构造成功，也不能给未经证明的源点自动赋予 Cauchy 数据。[D006]

### 多支撑点候选的精确难点

如果选择通过完整支撑接触集 M 取得新源域，至少需要面对以下待证命题：对每个实际 S in M，沿固定原 t 所需的整段 h，建立包含 S+h(nu+i t) 的、与原 T 匹配的完整环境场邻域；还要使这些邻域实际覆盖承载 -U 的负 b_N 面，而不仅覆盖边界 Re b_N=0。

原 009 的支撑构造在不同 S 上可能使用不同的终端 t(S)。它并未提供固定本轮 t 下每个 S 的 Q 接触种子。原 007 的紧叶传播以一个已付三变量种子为前提，并固定相应的 (S,t) 叶；不能凭 M 紧或每个 S 可选一个方向来跨越这个差别。[PROOF2]

因此该候选如被采用，首个交付必须是缺失固定方向种子或实际跨方向场胚连接的证明。不得增加 M={A}、D 凸、支撑点孤立/有限、D 解析、非共振或其他非原假设。若只处理某个明确子类，应单独命名，其结论不覆盖其余输入。

## 4. 第二个研究关卡：保留同一个非零周期

新增源域必须用于原承载类的实际传输。设有效循环

$$
\widehat\Gamma_j=\Gamma_j-\Delta_j,\qquad
\partial H_j=\widehat\Gamma_{j+1}-\widehat\Gamma_j.
$$

所有关系都要在实际根盖空间上成立，使用原完整双相源场与两项 Green 形式。保持

$$
U_{\sigma,j}=p_\sigma-I_\sigma(\widehat\Gamma_j)
$$

在完整环境球开集重叠上的同一性，再沿同一 Q 的实际重叠延续原零标签。

若改变 Xi 代表，须显式列出累计变化及其源面、侧面、根和 Green 周期。要求“携带同一 Xi”指保留经过上述实际链关系识别的完整有效类，允许合法换代表；不要求某一片几何永远冻结，也不允许靠名称不变掩盖周期变化。

D006 的 hard/boundary-of-T 闭合比较给出一个明确警戒：仅支付 K_M 后闭合进已知零周期类别，仍可能留下 Delta=-Xi 完全待输运。这样的结果没有完成本关卡；这里的比较仍是后续作者研究，消费时须重建其证明。[D006]

## 5. 第三个关卡：全段、完整环境场与新中部

即使源面或一个中心 patch 能服务整个 tail，也必须证明剩余整壁、所有侧面及累计补偿拥有相同完整历史。只沿轴的显式根、只在目标中心的无零估计、只在一面壁的逆坐标，都不足以组成到达场。[D006]

完整历史应覆盖原 [b,b+2R_g]，或明确定义并证明一个同样有用的更宽完整源表示。若提出改变原路径，应先证明新路径从原零分支出发、保持原全部物理数据并有原终端消费者，不能通过改短目标或缩小旧图册制造到达。

全段完成后，还要显式证明某个有用同 Q 中部片不属于完整旧零图册。距离原 G 中心大于 R_g 只排除 G，不能排除原 A0/A1/015/叶图中已经取得零标签的全部分支。

## 6. 第四个关卡：后续物理修正与终端

只有上一关完成，才可比较实际到达分支与原物理表示，定义并计算原共同修正，再继续原远端预算。不能将 Q 外的物理返回、核根符号、外帽周期 p、单个小 Cauchy 球或归一化系数一当成修正为零的证明。

本备忘没有提出一条新的已证物理密度约束。若后继采用 D 壁的真实零迹、双相关系或更宽完整 Green 表示，必须写出这些原条件到底支付了哪一项此前缺失的全场信息。

## 7. 进展如何记账

| 新结果 | 可登记的进展 |
|---|---|
| 一个新的局部接缝或核接触公式 | 指定机制引理，须说明它解除哪项实际依赖 |
| 原来未付的完整承载源片获得实际全场邻域 | 正向源信息进展；不自动等于新中部 |
| 带保周期完整源史覆盖整段 | 有限输运主箭头完成；随后核验完整旧零图册新颖性 |
| 明确的新有用同 Q 中部 | 新中部到达；仍不是 T_QN 或一般 CB |
| 实际原障碍物对矛盾或全原量词定理 | 仅在准确原签名和全部依赖闭合后登记 |
| 指定表示的实际不可继续证明 | 机制障碍；不得外推为所有源史失败或原问题反例 |

一个尚未证明的覆盖条件写成精确公式，有诊断价值；它本身不构成条件已满足。一个未能推出的比较，也不是其否定已经证明。

## 8. 总控下一决定

下一次正式派单应锁定一个有明确全场种子与完整承载源面联系的候选，并以第 3、4 节的前两个关卡——实际全场域扩张、保留同一非零周期——为首要研究目标。当前评审尚未得到这样的新定理，不将本备忘表述为已有突破。

维持 C149 的 CHECKPOINT 和准确原生接受范围。C150 未派单、未启动；没有本地执行时钟、Goal 恢复、原生核验或 Horizon 调用。


## 固定来源

上述引用均固定到原提交。完整路径、哈希与阅读范围见 [SOURCES.md](SOURCES.md) 及 [SOURCE_BINDINGS.json](SOURCE_BINDINGS.json)。

[SCOPE]: https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/ACCEPTED_SCOPE_MAP.md
[STMT2]: https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_002/STATEMENT.md
[PROOF2]: https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/review_002/PROOF.md
[D006]: https://github.com/ddd99-debug/single-far-field-root/blob/0cd64e16c39e89f2e6ceeb094ad83e276bd4a6b9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/final_002/files/math/DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE.md
[LOCK]: https://github.com/ddd99-debug/single-far-field-root/blob/3d6df1ec053520df90b248aa65e5b9e8d3429dc9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_149/activations/20261019T054305Z/publication/archives/candidate_003/files/math/TARGET_AND_SOURCE_LOCK.md
