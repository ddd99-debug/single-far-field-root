# N₂ 的两支零迹试函数、共同复零点与实伴随场

**INCOMPLETE — OPEN** · 暂停 · 未作 Lean 形式化

[题面](problem.md) · [原始指令](prompt.txt) · [范围与回执清单](status.json) · [前件与查重](history.md) · [物理比较和未证命题 J](physical-gap.md) · [常数复核](checks.md) · [离线包](CB-N2VC-20261218.zip)

同远场推出 B 同轴且开材料碰轴，壳在零方位角阶至少有一个严格低于 $k^2$ 的谱值。这是[冻结前件](../cb3d-n2-20261217/review-g4/manuscript.md)。本轮没有判定是否必有两个低值。实秩一与实秩二均保留，未构造原平面匹配。下列研究只针对恰有一个低值的反设及每稿列明的适用前提。允许回折。

## 优先阅读

|现行证明和独审|给定候选能检查什么|
|---|---|
|[指定高度与半径](review-fieldv3/manuscript.md) · [回执](review-fieldv3/verification.json)|两种实秩均有共轭共同零点。用内壁压力和真实前向量限制外壁半径。|
|[联合角谱](review-jointv2/manuscript.md) · [回执](review-jointv2/verification.json)|在同一高度配对两支真实零值。用带外积分、传播带奇偶分解和实伴随场得到进一步代价。含修订的完整前置证明。|
|[涡旋与通量](review-trial/manuscript.md) · [回执](review-trial/verification.json)|两支不能同时低能。局部反向电流给严格扣除，可合并多组权并代入联合估计。|
|[共同复接触](review-contact/manuscript.md) · [回执](review-contact/verification.json)|实秩一的真正壁支到达主支管边，更远处整实投影有实重根。指定行组的 Gram 代价严格小于实际角范数。|
|[实伴随层势](review-companion/manuscript.md) · [回执](review-companion/verification.json)|密度定标后，一条全壁零迹加有限个实数可检验匹配。另得极值点压力排除。|
|[延拓载体](review-source/manuscript.md) · [回执](review-source/verification.json)|在整实驻波零壁前提下，零面积紧载体共有一个同轴圆或一个轴区间。排除任意紧全不连通载体。|

### 两种实秩通用的检验

令 $R_D=\max_{\bar D}\rho$，$\Delta=R_B-R_A>0$，$I=\Im f(1)$，远场首项为 $e^{ikr}f/r$。取 $M=(4\pi)^{-1}\int_{\partial A}|q'|\,dS$，其中 $q'$ 为真实内壁压力或有相同远场变换的光滑轴对称密度。对于**每个** $0<T<\Delta$，某个 $\rho>R_B$ 和某个实 $x$ 同时满足

$$
 U_A(\rho,x-iT)=U_A(\rho,x+iT)=0 .
$$

用第一函数的局部零点上第二函数值的乘积延续半径投影，允许换支和重根。下方平面模为 $e^{kT}$。在该点估计出射层势得到

$$
 \Delta < \min\left(M,\left(\frac{3\sqrt3\,M^2}{2e k}\right)^{1/3}\right).
$$

还可用两高度的和与差。记 $\tau=kT$，$\mathsf I_0$ 为零阶修正 Bessel 函数，设

$$
 A_c=\frac{2\cosh^2\tau}{1+\mathsf I_0(2\tau)},\qquad
 A_l=\frac{2\sinh^2\tau}{\mathsf I_0(2\tau)-1},\qquad
 E_0=\frac{2M}{\pi k(\Delta-T)^2}.
$$

两种实秩均须 $I>R_B(A_c+A_l)(1-E_0)_+^2$。实秩一还须

$$
 I>R_B A_c\max(1,2-E_0)^2 .
$$

固定 $T/\Delta$ 后可用标量方程给出半径上限。联合稿 (G1)–(G2) 保留真实倏逝谱，强于把它全部换成 $E_0$ 的版本。以上为指定内壁数据下的严格排除区间。没有证明它们覆盖所有外壁，也不主张与每一条历史半径界都有严格的包含关系。

### 壳谱与真实纯入射的分界

谱位、涡旋符号、压力次序来自 [G4](../cb3d-n2-20261217/review-g4/manuscript.md) 和 [边界稿](../cb3d-n2sv-20261217/review-boundary/manuscript.md)。两个符号域不随 $\eta$ 改变。对分别支撑于两侧的非负非零轴对称零迹试函数，选 $c>0$ 消去基态，存在同壳统一的 $m>0$ 使

$$
 Q(w_+)+c^2 Q(w_-)\ge(\lambda_4-k^2)m(\|w_+\|^2+c^2\|w_-\|^2).
$$

这来自每个非零实投影在涡旋邻域内变号。试函数稿的 $R_X+R_Y>0$ 来自各自负向流的小管。两者都不自动产生矛盾。指定平面使两个一阶算子都消去入射，才有 (3) 的纯散射正矩。另一个独立输入是两复高度平面值的精确比及相位。混合入射的修正见试函数稿引理 3。

### 实秩一余下的物理步骤

这里的秩取实双重空间到完整远场变换 $v\mapsto g_v$ 的实秩。先扣除 [R413 与 R430 的旧排除](history.md)，应用[已定标投影的冻结表示](../cb3d-n2of-20261218/review-rank/manuscript.md)。题设 (10) 固定补模态系数后，所有驻波零点使用同一 $H$。不能再用该 $H$ 的自身零点插值推翻它。伴随场另有余弦势，(11) 在本轮相容前提下等价于匹配。任取一材料，完整迹之外只需 $m_D-1$ 个标量，$m_D$ 是该材料内部轴对称重数。无须假设单重。

在外壁最大半径处，若 $k\Delta\ge1$ 且 $|\partial A|\|h\|_{L^2(\partial A)}^2\le24\sqrt3\,\pi^2\Delta^2$，则排除实秩一匹配。这里 $h$ 指实伴随稿引理 3 中剔除内域静默密度的压力，与试函数稿的符号函数不同。对全部零面积紧延拓载体的交集结论只在该族非空时使用，不能预设有某个薄载体。

缺口 [J](physical-gap.md) 要在每个幸存实秩一候选上找到一个允许高度，使整实投影的全部候选零点均不能同时消去余弦伴随场。先用统一尾界，再用准确尾量及正交剩余代价，均未得到这种全面排除。实秩二也没有普遍超支式。按连续两次返回同一缺口的规则已在 [UTC 记录时刻](stop.txt) 停止探索，之后只作审核、有限返修和归档。旧 Goal、旧队列与 X 均保持暂停。

## 版本与复现

- [半径初稿](review-field/manuscript.md)的[驳回记录](review-field/verification.json)指出实秩接口缺失及结尾入射模误述。中间版 [fieldv2](review-fieldv2/manuscript.md) 增加了实秩证明，但文字替换漏掉末句，见[回执](review-fieldv2/verification.json)。[联合初稿](review-joint/manuscript.md)也含旧段落，独审按归一化后的值理解并判为正确，仍以明写原始模的联合修订稿为准，保留[回执](review-joint/verification.json)。请只引用表内现行版本。工作稿放在 drafts，下游合并时以前置全文为准。
- 每个 review 目录保留声明、送审全文、请求、实际核验提示、原始响应、返回值、文件哈希和运行编号。长运行日志留在本机，哈希载于各 binding.json。各自回执先在 receipts 单列，再串行写入 [父事件流](native/vc/events.jsonl)。[局限记录](native/vc/failed_paths.jsonl)与[版本状态](status.json)分列。原生 Rethlas 核验针对各稿，未提交 N₂ 总证明。导航、作者笔记、诊断数值均不算局部独审结论。
- 下载离线包，解压后在包内运行 `python verify-package.py`。脚本只做字节、绑定和 JSONL 完整性检查。历史前件按 [sources.tsv](sources.tsv) 从冻结提交定位。用安装 NumPy 的 Python 执行 [gram-check.py](gram-check.py) 可复算[题给模型](gram-output.txt)。96、168、256 点下单用实点约为 2.14241267313，加入复点约为 2.14285692593，均小于试探值 15/7。浮点结果没有误差认证，该点不代表真实管边。
