# 55379cd5 之后的数学审读与研究判断

## 1. 结论及其范围

**维持 CHECKPOINT / NO_MATURE_BRIDGE，保持项目暂停，不重新安排同型 N/X 源桥试验。**

本次完整审读了两份最终关卡及其详细推导，分别复算了 N 的闭面通量和跨壁项、X 的完整入射通道和四个核块；另核对了相关停止记录和归档继承关系。两路没有发现足以推翻停止判断的新几何估计。当前仍缺一般壳层源排除，以及一般相交几何的实际场不相容性。

有一项新的审读推导应保留：完整 CPP 类中的两个角端点都等价于零泛函。这澄清了上一候选的强度，完整证明见 [N_ENDPOINT_DIAGNOSTIC.md](N_ENDPOINT_DIAGNOSTIC.md)。本包未进行 Pharos 提交或验收；这项诊断及本次复核均不增加项目已接受事实数，也没有闭合 N、X、CB 或 SC。

原阶段的正确状态见固定 [RESULT.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/RESULT.md)、[GO_DECISION.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/GO_DECISION.md) 及两份关卡。

## 2. N：跨壁表达式正确，但兼容性尚未产生高阶控制

以下始终保留原严格嵌套 CB 对、两个完整零壁、整个复 Dirichlet 本征空间及全部重数。令 $\Omega=D_+\setminus\overline{D_-}$，$q_\pm=\partial_{\nu_\pm}v$，法向由各自材料指向流体。取正号核

$$
\Phi_k(x)=\frac{e^{ik|x|}}{4\pi|x|},\qquad
(\Delta+k^2)\Phi_k=-\delta,\qquad D=-\frac i k\nabla.
$$

对同一个壳层场，零延拓和完整 Green 表示给出

$$
\widetilde v=S_+q_+-S_-q_-.
$$

因此两层势在整个 $D_-$ 和整个 $G_+$ 相等，远场 $Q_+=Q_-=Q$。这些结论不需要实频率内部求逆。

作者把四个通量项化为

$$
L_v(f)=c_k\int_{\mathbb S^2}f|Q|^2-C_v(f),
\qquad c_k=\frac{k}{16\pi^2},
$$

其中

$$
X_v(f)=
\int_{\Gamma_-}\int_{\Gamma_+}
\overline{q_-(x)}q_+(y)\,
f(D_x)\Phi_k(x-y)\,dS_y\,dS_x,
$$

$$
C_v(f)=\frac{X_v(f)-\overline{X_v(\overline f)}}{2i}.
$$

这一步保留了正确的一侧迹。外壁自势在闭面内部是齐次解，故其自通量为零；内壁自势的出射通量给出光滑密度；两项混合通量由弱 Green 公式得到。不能把这个化简理解为丢弃对角奇性。

复算一阶壁迹可得

$$
L_v(\omega_j)
=\frac1{2k}\int_{\Gamma_+}\nu_{+,j}|q_+|^2
=\frac1{2k}\int_{\Gamma_-}\nu_{-,j}|q_-|^2,
$$

与两个材料法向及跳跃符号一致。

真正同远场时，完整实际外壁源还满足 $S_+q_+=p$ 于整个 $D_+$，$p=e^{ikd\cdot x}$。故

$$
C_v(f)=M f(d),\qquad
L_v(f)=c_k\int f|F|^2-Mf(d),
\qquad
M=c_k\|F\|_2^2>0.
$$

归一球谐块的极限于是为 $M^2/(4\pi)$。问题的全阶原子贡献已被准确定位到 $C_v$，但“定位”没有提供去除它的兼容性定理。

以上复核依据固定 [N_FINITE_FLUX_AND_CROSS_WALL.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max/N_FINITE_FLUX_AND_CROSS_WALL.md) §§2–6 及 [N 关卡](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/SOURCE_BRIDGE_GATE_N.md)。这些原文仍为未验收方法笔记。

### 为什么“核光滑”不能完成最后一步

取球谐的齐次调和多项式代表，有精确公式

$$
Y_{\ell m}(D_z)\Phi_k(z)
=\frac{ik\,i^\ell}{4\pi}
h_\ell^{(1)}(k|z|)Y_{\ell m}(\widehat z).
$$

所以归一核块平方为

$$
\frac1{2\ell+1}\sum_m
|Y_{\ell m}(D_z)\Phi_k(z)|^2
=\frac{k^2}{64\pi^3}|h_\ell^{(1)}(k|z|)|^2.
$$

固定 $t>0$ 时，Hankel 的精确平方和含有正项

$$
|h_\ell^{(1)}(t)|^2
\ge
\left(\frac{(2\ell)!}{2^\ell\ell!}\right)^2t^{-2\ell-2}.
$$

右侧平方根相邻阶的比值为 $(2\ell+1)/t$。因此固定空间间隙不能产生角阶衰减；它保证的是每个固定阶没有跨壁奇点。上式来自 [DLMF 10.49.17–18](https://dlmf.nist.gov/10.49#E18) 的有限正项公式，而不是大参数渐近的误用。

这个结论只拒绝逐点绝对值估计的捷径。积分后的兼容抵消仍可能存在。当前未找到利用同一 $v$ 的两组迹实现它的新关系，因此不能宣称 K_CPP,b 已被证伪，也不能宣称它已变成一项普通技术估计。

这里还有一个尺度上的区别：旧 4438 的完整 CPP 表示已给出 $C^2$ 连续的有限分布阶控制，所以不能说 CPP 完全不约束高阶增长。它容许负原子和一、二阶导数分布，距离当前反原子端点仍很远。本轮缺少的是超过这项旧抽象控制、真正由两壁兼容性产生的新估计。

## 3. 新的端点诊断：旧 N4a、N4b 在完整 CPP 类中都迫使 L 为零

准确前提为：$\mathcal A$ 是球面多项式限制代数，$L:\mathcal A\to\mathbb C$ 复线性、Hermitian，

$$
L(1)=0,\qquad
L(\overline R R)\ge0\quad
\text{对所有 }R(d)=0.
$$

不能省略 $L(1)=0$，因为尾条件看不到常数模。在这些前提下，本包写出的推导给出

$$
\boxed{
L\in H^{-1}(\mathbb S^2)
\iff
\frac{A_\ell}{2\ell+1}\to0
\iff
L\equiv0,\qquad
A_\ell=\sum_m|L(Y_{\ell m})|^2.
}
$$

完整证明没有假定 $L$ 连续，也不依赖把抽象 CPP 测度表示当作外部定理。核心是以下有限运算。

令 $s(\omega)=(1+d\cdot\omega)/2$。有

$$
s^N=\sum_{\ell=0}^N w_{N\ell}P_\ell(d\cdot\omega),
\qquad
w_{N\ell}
=\frac{(2\ell+1)(N!)^2}{(N-\ell)!(N+\ell+1)!}.
$$

权重非负、和为一，每个固定阶的权重趋零。球谐加法公式给出

$$
|L(P_\ell(d\cdot\omega))|
\le
\sqrt{\frac{4\pi A_\ell}{2\ell+1}}.
$$

因此 N4b 使 $L(s^N)\to0$；这里仅对有限展开作线性运算，然后取数值序列的极限。

另一方面，

$$
s=\frac14\sum_j(\omega_j+d_j)^2,\qquad
1-s=\frac14\sum_j(\omega_j-d_j)^2.
$$

每个 $(1-s)s^r$ 都是 $I_d$ 中多项式的有限平方和，于是

$$
-L(s^N)=\sum_{r=0}^{N-1}L((1-s)s^r)
\ge L(1-s)\ge0.
$$

极限为零迫使 $L((\omega_j-d_j)^2)=0$。条件正形式的 Cauchy–Schwarz 随即杀掉整个 $I_d^2$；一阶 Taylor 商和球面关系说明 $L$ 只能是切向漂移 $b\cdot\nabla_{\!S}f(d)$。该漂移满足

$$
\frac{A_\ell}{2\ell+1}
=\frac{|b|^2\ell(\ell+1)}{8\pi},
$$

所以 N4b 进一步迫使 $b=0$。

H^-1 版本使用精确的

$$
\|s^N\|_2^2=\frac{4\pi}{2N+1},\qquad
\|\nabla_{\!S}s^N\|_2^2=\frac{2\pi N}{2N+1}.
$$

由 $H^1$ 有界及弱趋零得到 $L(s^N)\to0$，再沿同一代数步骤排除非零漂移。普通分布的 H^-1 条件并不自动给出逐块衰减；此处的等价性严格依赖完整 CPP 前提。

### 对上一版研究设计的修正

上一版把 N4a 与 N4b 作为两个有待检查的充分矛盾端点，并明确未宣称它们等价。现在可以在完整 CPP 类内证明，它们具有相同的零泛函强度。

因此 K_CPP,b 的准确含义是：

> 对每个原严格嵌套壳层及每个满足 CPP 的完整壳场，全部有限阶通量泛函必须恒等于零。

当前两壁计算没有证明这条强结论。抽象诊断对任意满足条件的泛函都成立，证明中不使用第二张壁，所以它本身不能充当一般 N 的新桥，也没有增加壳层源排除的覆盖。更清楚地理解强候选，是调整研究判断的依据，不是恢复 Goal 的依据。

## 4. 可以降低到一个标量，但其几何符号仍未支付

定义

$$
\mathfrak d(L)=L(1-d\cdot\omega).
$$

在上述 CPP 类中，$\mathfrak d(L)\ge0$。由同一理想论证，$\mathfrak d(L)=0$ 等价于 $L$ 是一个纯切向漂移；它比 $L\equiv0$ 弱。

对真正匹配的物理泛函，

$$
\mathfrak d(L_v)
=c_k\int_{\mathbb S^2}(1-d\cdot\omega)|F(\omega)|^2\,d\omega>0.
$$

严格性来自连续的非零远场不可能只支撑于单个点 $d$。因此，若能从完整两壁兼容性证明 $\mathfrak d(L_v)\le0$，就已足以排除匹配。

但是现有一阶公式仅给

$$
\mathfrak d(L_v)
=-\frac1{2k}\int_{\Gamma_+}(d\cdot\nu_+)|q_+|^2
=-\frac1{2k}\int_{\Gamma_-}(d\cdot\nu_-)|q_-|^2.
$$

两项相等没有决定其符号；一般原 CB 边界也未提供所需的符号前提。当前没有新的 Rellich 乘子、几何不等式或兼容性恒等式完成这一点。这个较弱标量仅说明原端点要求过多，不能被换一个名称再当成成熟桥安排下一轮。

## 5. X：完整通道揭示了共同入射信息被消掉的位置

固定原单位平面波。对各自完整原壁的物理法向源，有

$$
U_j=p-S_jq_j\quad\text{于 }G_j,\qquad
S_jq_j=p\quad\text{于整个 }D_j.
$$

横截相交提供共同材料内的分析中心 $z$。完整 Green 恒等式及球 Hankel Wronskian 得到

$$
ikN_{j,\ell m}(z)=a_{\ell m}^z,\qquad
a_{\ell m}^z
=4\pi i^\ell e^{ikd\cdot z}\overline{Y_{\ell m}(d)},
$$

$$
b_{j,\ell m}^z=-ikJ_{j,\ell m}(z),\qquad
F_{j,\ell m}^z=-4\pi(-i)^\ell J_{j,\ell m}(z).
$$

中心平移的入射相位和出射相位均已保留；FF4 和材料法向的符号复算一致。标准 Wronskian、平面展开及球谐归一分别见 [DLMF 10.50.1](https://dlmf.nist.gov/10.50#E1)、[10.60.7](https://dlmf.nist.gov/10.60#E7)、[14.30.8–9](https://dlmf.nist.gov/14.30#E9)。

其中

$$
\frac{k^2}{2\ell+1}\sum_m|N_{j,\ell m}(z)|^2=4\pi
$$

对每个单独障碍已经成立，不需要同远场。相同远场才额外给出所有 $J_{1,\ell m}=J_{2,\ell m}$。

所以完整入射 Gram 矩阵为

$$
\mathbf C_\ell=4\pi
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}.
$$

归一共同方向 $(1,1)/\sqrt2$ 的特征值为 $8\pi$，差方向 $(1,-1)/\sqrt2$ 的特征值为零。两壁源相减所得到的

$$
C_{11,\ell}+C_{22,\ell}-C_{12,\ell}-C_{21,\ell}=0
$$

只测试差方向，恰好消去了需要约束的共同源。不能通过去掉跨项把这个恒等式变成正量。

原文和完整核展开见 [TWO_WALL_CHANNEL_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/results/max2/TWO_WALL_CHANNEL_AUDIT.md) §§2–5 及 [X 关卡](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/SOURCE_BRIDGE_GATE_X.md)。

### K_X 与该范围唯一性的逻辑关系

K_X 的前件已经包含“不同的原 X 障碍对、相同实际远场”。其结论却要求上面的恒定值 $4\pi$ 趋零。

因此，在这个准确范围内：

- 若 X 唯一性成立，K_X 的前件不会出现，故 K_X 成立。
- 若 K_X 成立，任一匹配对都会与单障碍恒等式矛盾，故 X 唯一性成立。

K_X 与该范围唯一性逻辑等价。它提供了可用于检验新估计的坐标，却没有独立减少数学难度。下一步若只重述 K_X，没有找到作用于共同向量的新机制，就仍是原缺口。

### 完整出射正核也没有补回共同向量

令 $\rho=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}$、$V=W_1-W_2$，其中 $W_j$ 是自身零延拓。保留四个核块后，

$$
\operatorname{Im}\langle\overline\rho,S\rho\rangle
=\frac{k}{16\pi^2}\|Q_1-Q_2\|_2^2.
$$

相同远场使这个式子为零。剩余实部为

$$
\langle\overline\rho,S\rho\rangle
=\int_{\mathbb R^3}(|\nabla V|^2-k^2|V|^2)
=\int_{\Gamma_1}\overline q_1\,\gamma W_2
+\int_{\Gamma_2}\overline q_2\,\gamma W_1.
$$

这个实频率能量不是正定范数。隐藏共同流体中的 $U_1-U_2$ 以及对应跨壁迹仍然存在。当前没有合法的核删除、有限分支假设或全空间 H² 结论把它变成所需强制性。

## 6. 六项旧事实仍有价值，适用范围未变

| 既有事实 | 可继续使用的内容 | 仍不能推出的结论 |
|---|---|---|
| 4438cebb4584682f | CPP 泛函的漂移、扩散和补偿测度表示 | 两壁自动消除真实负原子 |
| b94bf5a4f5a56f58 | 共同对称性与入射轨道产生的壳层排除 | 任意几何下固定入射源排除 |
| 2abf707933a28273 | 保留全部核的双障碍因子分解及指定源投影障碍 | 删除实际零模后仍代表原问题 |
| e134fee5ad2d6fa8 | 正交闭圈的全部首阶运输约束 | 零扭转相容类普遍只有一个实相位 |
| 9f9202935386ed39 | 指定平面三分角及符号条件下的全部首阶排除 | 任意相交几何都满足这些条件 |
| f240adcc527d81d1 | 更一般二阶壁 jet 下的精确方程与指定谱条件 | 一般 X 的实际场不相容性 |

这六项来自固定 [c8e79d4](https://github.com/ddd99-debug/single-far-field-root/commit/c8e79d4e46d93c814fbce8b37550f164173d2707)。本次核对其归档身份未变，未再次宣称重建全部六份证明。前一详细范围分析保存在 [168ac104 的 REVIEW.md](https://github.com/ddd99-debug/single-far-field-root/blob/168ac1043f4b2ebe0fd2c32c7167ac395fb351a1/prompts/PHAROS_CB_SOURCE_BRIDGE_20261011/REVIEW.md)。

未运行的周期漂移谱引理仍是一个局部扩展候选。它的可核验性没有填补一般实际源机制的缺口，因此保持原来未执行的状态。

## 7. 本轮 Pharos 的提前停止是正确的执行结果

归档显示，T0 为 2026-10-10 19:34:51.210 UTC；main 在 20:05:45 完成两份实际报告的比较后决定不授 GO。关卡预算是上限，没有必须跑满 90 分钟的要求。无成熟候选时不启动新两审，符合已执行 TASK §8；未验收方法笔记不因被多次读取而升级。

原生接口暂停与本地停止的先后记录为：

| UTC 时间 | 归档支持的动作 |
|---|---|
| 20:05:45 | main 作出 NO_MATURE_BRIDGE 决定 |
| 20:06:51 | 原生 get → set paused → get |
| 20:07:11 | 项目本地进程清空，停后再读 Goal |
| 20:07:28 | 对 Goal、端口、tmux、watchdog 等只读复核 |
| 20:16:15 | payload 回读后的再次停止复核 |

控制代码的 pause 分支已不依赖 FINAL_READY；停止流程即使暂停操作失败，也会继续停止本项目 actor 和服务，再记录结果。本轮实际在项目模型停止后整理最终交付，未因排版未完成而延长研究。

来源为固定 [OPS_REPORT.md](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/OPS_REPORT.md)、[停止复核](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/stopped-project-audit.json) 及对应原生响应。

这些是本次从 GitHub 读取的历史实测凭据。我没有连接用户当前设备；用户另外报告的北京时间 04:18:43 复核属于其最新回报，不能改称我在本次独立现场观察。云端取消继续记为不可独立观测。

### 一处应保留的 X 版本绑定限定

早期 ROOT_GATE_ASSESSMENT 在 20:04:39 登记的 X 哈希为 c726ce91…；最终 X 的 SHA-256 为 6d744082…。两者不同。

后续 [DELIVERY_ASSEMBLY.json](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/DELIVERY_ASSEMBLY.json) 正确绑定当前最终 X、N 和两个 GO_DECISION 文件。main 原生输出也支持先读 X 后写最终决定，但没有给那次读取的全文哈希。

当前证据不支持推定差异只涉及排版，也没有证明最终文本在早期就已按同一字节被读取。本次直接以当前固定最终文本进行数学复核，并保留这项版本限定。两版相关终态记录都支持 NO_MATURE_BRIDGE；没有新增接受结论，不需要为它恢复 Goal 或补开数学终审。

## 8. 对 354 文件回读能独立支持到哪一层

当前固定阶段树有 354 个 blob。仓内逐文件收据覆盖的是父提交 67bbf9e 的 341 个 payload 文件。逐项比较得到：

- 339 个文件的 Git blob 身份不变。
- CHECKSUMS.sha256 和 STATE_DELTA.json 两个文件改写。
- 13 个文件新增。
- 无删除。

本次补取并核验了全部 15 个增改文件；其原始字节、Git blob、长度与适用的 SHA-256 清单全部吻合。339 个不变对象的旧收据身份、长度和清单哈希可继承到当前树，形成最终 354 对象的内容继承核查。

这不同于在本次重新下载全部 354 文件。用户 G: 上的最终 354 文件完整收据没有取得，不能用仓内 341 项收据冒充它。准确来源和摘要保存于 SOURCE_MAP.json 与 STATE_DELTA.json，仓内原始收据为 [remote-payload-readback.json](https://github.com/ddd99-debug/single-far-field-root/blob/55379cd5eb470ddb617ee7ea6990067026218251/research/PHAROS_CB_SOURCE_BRIDGE_02/20261010T193451Z/evidence/ops/remote-payload-readback.json)。

## 9. 接下来保留什么，等待什么

当前保留三类有用内容：六项限定事实、最新两个准确的失败机制诊断，以及本包对 N 端点强度的完整抽象推导。

值得重新讨论的输入应是一条具体的新关系，并已经展示一个非平凡推导步骤。N 需要完整兼容源在整体配对后的新抵消、符号或分离机制；X 需要作用于共同入射本身、并保留全部源与核的新约束。任何额外几何假设都应明写并计算其覆盖范围。

本次没有发现这样的新几何关系，所以不发第二份同型 90 分钟启动任务，不启动可选局部谱引理，也不把新的标量记号包装成下一阶段。相应 [HANDOFF_PROMPT.md](HANDOFF_PROMPT.md) 的用途是正确接管和保持暂停。以后用户针对具体新工作的明确指令可以设定新范围；这份交接材料本身不触发执行。

本包是仓库文档审读交付，未运行本地 Pharos，未增加接受事实，未做 Lean 或人类专家终审。数学推导的正确性、项目验收状态、归档字节和运行状态分别记录。

