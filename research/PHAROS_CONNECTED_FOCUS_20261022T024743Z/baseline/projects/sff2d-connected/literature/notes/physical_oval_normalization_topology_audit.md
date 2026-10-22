**完整物理外 oval、反射正规化与全局侧的定向审计**

Main接续索引（2026-10-21 15:14UTC）：原报告231行已全文读；原件及本轮相对来源保留于subagents/sub2/literature/notes/physical_oval_normalization_topology_audit.md和subagents/sub2/对应目录，本文件为非覆盖式项目入口。原文以下不改。额外消费者须保留：若原完整源/有限端点前件与全局min-coordinate界同时成立，已接受0e9e4b0317bb0e20还给原测度指数矩；本报告没有证明该全局界，不能将其升级为实际矩结论。下一定向审读为R002已审焦点机制及一般Schwarz源几何接口，见tasks/helper_schwarz_source_singularities_20261021.md。

2026-10-21 · sub2 · 来源／几何架构报告。以下新增推论是 advisory，不是原生事实、最终源定理或工人分配。固定 PROBLEM、原物理对及原 \(S,\pi,\mu,\sigma\) 均不变。

**结论。** 实际源的交换共轭确实保持外壁芽选定的同一不可约分量，并唯一提升为 \(S\) 的反全纯 involution。完整外壁提升为逐点固定的紧嵌入 oval；其 \(z\)-投影一次绕完整 \(\Gamma_+\)，且沿整个 oval 无投影临界点。这比“任意带共轭的解析曲面”多出实质结构，不能省掉。

但所读 primary double／separating-map 结果没有把这些已付输入升级为：该 oval 分离 \(S\)、有一个只在 z-source 面结束的紧侧、原坐标投影 proper／degree-one，或原共同奇异测度为零。尤其，“实结构的 analytic double”与“一个定向紧 bordered surface 的 Schottky double”不能混称。R005 C008 的紧侧前件仍未付。

本次得到一个比“再证明解析性”更具体的**条件几何出口**：若能证明原 \(S\) 上
\[
                 z^{-1}(\Gamma_+)=O_+,                 \tag{G}
\]
即完整外壁上方没有任何其他正规化根／分支，则该 oval 分离，反射进而给全 \(S\) 的 min-coordinate 界；结合已接受 `e4c1af8963ee1d40`，这会消掉原共同奇异损失。\((G)\) 尚无源方程证明；文献没有替它付费。它是有明确消费者的候选源几何探针，不是本件取得的源结论，更不自动给 C008 的紧侧或 C010 的源符号。

**准确入口及证据等级。**

始终条件使用 M 的原严格嵌套同数据对 \(\overline{D_-}\subset D_+\)。这不是把固定 PROBLEM 缩窄为嵌套问题。\(G=\mathbb C\setminus\overline{D_-}\)、\(G^*=\{\bar z:z\in G\}\)、\(\Omega=G\times G^*\)；源是原 \(\Gamma_-\) 上的实际 \(q\)，不是自由密度。\(C\subset\Omega\) 是物理外壁芽选定的约化不可约 determinant component，\(n=(z,w):S\to C\) 为同一正规化。

R005 C 的两份原审查支持 M004 的完整源／正规化入口、原外壁解析性、原盘到达和正 Mixed 结论；按高可信历史基线接续，不重做整链。R007 的已审 collar 和 R008 的有限基底 canonical-log 界继续有效。C008、C010、C013 保持 AUTHOR_RESEARCH 身份，不借相邻 C 的双审升级。原生 `e4c1af8963ee1d40` 支付的是同一个原盘上的
\(\sigma_z^s=\sigma_w^s=\sigma\)，包括连续奇异部分；不是 \(\sigma=0\)。

**实际反射：源、对数与分量必须一起变换。**

令
\[
\iota(z,w)=(\bar w,\bar z),\qquad
f^\sharp(z,w)=\overline{f(\bar w,\bar z)}.
\]
以本项目已固定的 \(\lambda=(ik/2)e^{-i\alpha}\)、\(\eta=(ik/2)e^{i\alpha}\) 及
\(p=e^{\lambda z+\eta w}\) 记原入射。完整源的变换是
\[
p^\sharp=p^{-1},\quad t_a^\sharp=t_a,\quad J^\sharp=J,
\quad E^\sharp=E^c=E-\frac i2J,
\quad(l_a(z)+l_a^*(w))^\sharp=l_a(z)+l_a^*(w).
\]
每个原源点 \(a\) 和完整 \(ds_a\) 积分保留，密度由 \(q\) 变为 \(\bar q\)。所以 \(H^\sharp\)、\(V^\sharp\) 正是原 companion，且
\[
U=V-\frac{H\ell}{4\pi},\qquad
U^\sharp=V^\sharp-\frac{H^\sharp\ell}{4\pi},\qquad
e^\ell=(z-a_0)(w-\bar a_0).
\]
\(U^\sharp\) 不另获出射条件；\(p^{-1}\) 只是既有共轭相，不增加照射。不能把 mixed 点的 \(U^\sharp\) 换成同一点的数值共轭。

ambient logarithmic cover 上正确的提升是
\[
\iota_X(z,w,\ell)=(\bar w,\bar z,\bar\ell).
\]
对于 \(T_n:\ell\mapsto\ell+2\pi i n\)，有
\(\iota_XT_n=T_{-n}\iota_X\)。这个整数变号使用相匹配的反射参考对数；不能在两个端点各取 principal log 后漏掉差值。R007 A001 (5.1) 正是
\(U_\ell^\sharp(z,w)=\overline{U_{\bar\ell}(\bar w,\bar z)}\)。这不是曲壁下 Helmholtz 方程的无余项奇反射。

令 \(\mathcal D=VH^\sharp-V^\sharp H\)，则 \(\mathcal D^\sharp=-\mathcal D\)。仅此只能说整个 determinant zero set 被保持。还须使用**所选物理芽**：外壁的复化图芽被 \(\iota\) 保持，故承载这个芽的同一不可约 \(C\) 被保持。正规化在正则点唯一，在奇点分别保留每条 primitive branch disk，遂给唯一
\[
\tau:S\to S,\qquad n\tau=\iota n,\qquad \tau^2=1.
\]
这是 M004／C 附录已有正规化构造的对称性用途；不跨 crossing 换枝。真实 canonical quotient 延拓给
\[
z\tau=\bar w,\quad w\tau=\bar z,\quad R\tau=\bar R.       \tag{1}
\]
最后一式从物理芽的实归一化继续，在 \(H=0\) 处使用已有可去延拓；没有重选 sheet。

**完整 closed oval 究竟提供什么。**

R005 R1 §§3.1–3.4、R2 §§1–2 与 R007 A001 §1 保留：\(\Gamma_+\) 完整地位于内场的真实解析流体域，整个光滑零壁实解析，包括场梯度退化点。每个物理局部图有非零 \(z,w\) 切向。沿这个完整嵌入 Jordan 壁，局部 Schwarz germs 在真实重合上唯一匹配；闭路回到同一个物理图芽。故在同一正规化上得到紧嵌入圆
\[
O_+\subset\operatorname{Fix}(\tau),\qquad
z|_{O_+}:O_+\xrightarrow{\;1:1\;}\Gamma_+,\qquad
w=\bar z,\quad R=\log|z-a_0|^2.                         \tag{2}
\]
\(O_+\) 是固定集的一个完整分量；\(\tau\) 交换其两个局部 collar。这里的 \(dz\ne0\) 是沿 \(O_+\) 的陈述，不排除别处的临界点或分歧。

固定集的准确说明也很重要。若 \(s\in\operatorname{Fix}(\tau)\)，则其基底是物理对角点，\(R(s)\) 为实数，因而为 \(\log|z(s)-a_0|^2\) 的物理值；两相零式给真实 \(U(z(s))=0\)。反向在 \(C\) 的正则对角点可用唯一正规化原像；在奇点必须检查所选局部分支是否被保持，两个共轭分支也可能被交换。不能把所有对角原像都宣布固定。

这不证明 \(\operatorname{Fix}(\tau)=O_+\)。其他实 oval、接近源边界的非紧实分量以及在奇点分开的实枝都须保留。原物理远场 \(U=p+O(|x|^{-1/2})\) 只给一个有用的有限空间限制：真实固定点不在足够远的物理区域；它没有给其源边界附近的全局分类，也不约束非实无穷端。

完整 Jordan 绕数给一个不能省略的拓扑限制：按 \(z\) 的逆时针方向，
\[
\frac1{2\pi i}\int_{O_+}\frac{dz}{z-a_0}=1,\qquad
\frac1{2\pi i}\int_{O_+}\frac{dw}{w-\bar a_0}=-1,\qquad
\int_{O_+}dR=0.                                      \tag{3}
\]
因而 \(O_+\) 非可缩，其同调类被第一坐标的整数周期检测。它**不能独自成为一个闭包紧含于 \(S\) 的区域的全部边界**，否则对全纯闭形式 \(dz/(z-a_0)\) 用 Stokes 会得到零。这里不把非零同调误读成“不分离”：在非紧曲面上，一个分离圆可以把两边都分成非紧区域。

还应区分“整个实集 dividing”和“这个 oval separating”。若 \(O_+\) 本身分离连通 \(S\)，两个补分量被 \(\tau\) 交换，故它们内部不可能再有固定点。因此该结论还会迫使 \(\operatorname{Fix}(\tau)=O_+\)。反之，整个固定集分离而包含多个 ovals 时，不能把每个 oval 单独当作分离曲线。此区别直接影响 C008 所说的“同一侧”。

**Primary 文献到底允许哪一箭头。** 下列 compact 结果不直接套到当前非紧 \(S\)；\(S\) 上非恒定、处处有限的全纯坐标本身已经排除 \(S\) 紧。

| 来源、精确输入 | 原文结论／机制 | 与实际源的第一缺口 |
|---|---|---|
| Costa–Hall–Singerman, *Doubles of Klein surfaces*, Glasgow Math. J. 54 (2012), §§4–5、Thm 5；文中 compact Klein surface／surface crystallographic group | complex double 是一个无边界定向 Riemann surface，双覆盖原 Klein surface；Schottky double 要求固定曲线分离，并保持商的可定向性。Thm 5 的群判据是 boundary-loop 与 handle／crosscap 类取平凡 monodromy、reflection 类取非平凡值。证明明确用“能否绕开全部固定曲线连接两份”的路径测试。 | 存在固定圈不提供该 monodromy。§4 的 Möbius-band complex double 就有固定圈而商非定向；这只反驳“oval＋involution 自动 dividing”，不是实际源／canonical-log 的反例。 [原刊](https://doi.org/10.1017/S0017089512000109) |
| Costa–Cristofori–Porto, *The double of the doubles of Klein surfaces*, Rev. Mat. Iberoam. 33 (2017), §§4–5、Thm 3／Cor. 4；compact 非定向、非空边界 Klein surface | complex、orienting、Schottky 三种 doubles 不同；另作四重覆盖后某个反射的固定集才 separating。证明以不同 \(C_2\times C_2\) 商区分它们。 | 不能给当前 \(S\) 再加一个 double 然后继承其分离性，更不能替换原 \(\pi,\mu\)。 [原刊](https://doi.org/10.4171/RMI/932) |
| Gabard, *Sur la représentation conforme…*, CMH 81 (2006), Def. 3.1／Prop. 3.3；\(C\) 光滑、射影、几何不可约实曲线，非恒定实 morphism \(f:C\to\mathbb P^1\)，且 \(f^{-1}(\mathbb RP^1)=C(\mathbb R)\) | 这个 **saturated／totally-real fiber** 条件给 dividing；Rem. 3.2 排除实点分歧。反向存在性由已 dividing 的两半、Abel/Jacobian 和度数论构造 \(f\)。 | 缺的是整个逆像等式，绝不只是“某个 oval 被映到实圆”。源坐标 \(z\) 甚至不是与通常共轭等变的实 morphism。 [原刊](https://doi.org/10.4171/CMH/82) |
| 同文 Thm 7.1／7.2；compact bordered Riemann surface，genus \(p\)、\(r\ge1\) 个完整边界 | 存在到闭盘的有限分歧全纯覆盖，度数 \(\le r+p\)；对应 compact dividing double 的度数 \(\le(g+r+1)/2\)。这是构造某个映射的存在性。 | 当前未有该 compact bordered side；即使有，定理也不识别新 \(f\) 为原 \(z,w\)，不保证 degree-one。内部 handles／critical points 没有被删除。 |
| Gustafsson–Putinar, *Line bundles defined by the Schwarz function*, arXiv:1711.03281v1，§§5.1–5.2；给定有解析边界的有限连通平面域及其 compact double | Schwarz 函数先是 double 两套坐标在 collar 上的 transition；坐标延成整个 double 的亚纯函数需要额外的全域 Schwarz／quadrature 性质。 | 从 \(\Gamma_+\) 可以造一个**抽象**平面域的 double；其 collar 与实际源图相同，不等于两个全局曲面相同。原完整 Helmholtz 源式没有交付该亚纯延拓或 quadrature 假设。 [作者论文](https://arxiv.org/abs/1711.03281v1) |

Schaffhauser 的作者讲义 arXiv:1509.01733v1，Prop. 1.2、Thm 1.15 和 Lemma 2.11，另用于核对一般 Klein quotient 与基点提升；它是背景性重述，不伪称本件读到了 Alling–Greenleaf 原书。局部实坐标给 \(Q=S/\tau\) 一个可能非定向、非紧的 dianalytic surface，边界对应整个 \(\operatorname{Fix}(\tau)\)。在去掉固定集后，\(S\to Q\) 是 interior 的 orientation double；所以定向性与全固定集 dividing 的对应可由这一覆盖结构理解，并不需要假设有限 genus。**当前没有付 \(Q\) 可定向，更没有付 \(Q\) 紧或 planar。** [讲义](https://arxiv.org/abs/1509.01733v1)

不把 Harnack／Weichold 的 compact genus／oval-count 分类用于实际 \(S\)。文献中的非分离例子只检查所述拓扑推论的假设，未保留完整实际源、选定 normalization 和 canonical \(R\)，因此不声称它们否定“实际源也许另有更强拓扑定理”。

**可检验的 separating-map 候选为什么仍欠条件。**

旧共同因子报告已有原 \(S\) 上的函数
\[
E=e^{R/2},\qquad D=(z-a_0)e^{-R/2},\qquad
D\tau=\frac1{\overline D}.
\]
由 (2)，\(D|_{O_+}=(z-a_0)/|z-a_0|\) 映到单位圆，拓扑 degree 为一。但要借 Gabard 的分离机制，至少还须付
\[
                    D^{-1}(\mathbb T)=\operatorname{Fix}(\tau),       \tag{4}
\]
而不能把 \(|z-a_0|=|w-\bar a_0|\) 与 \(w=\bar z\) 等同。

这项缺口甚至有局部的具体检查。沿物理外壁参数 \(t\)，
\[
\frac d{dt}\log D=i\,\operatorname{Im}\frac{z'(t)}{z(t)-a_0}.
\]
若出现关于 \(a_0\) 的径向切点，此导数为零；\(z\) 是合法局部坐标，所以这是 \(D\) 的真实临界点。非恒定实映射在这样的点具有高于一次的局部幂，不能满足全实纤维条件 (4)。完整 Jordan 绕数一并不排除径向切点；固定 PROBLEM 不给 star-shaped／角度单调性。没有证明实际同数据假想对必有这些切点，也没有证明其源式排除它们。故“degree-one on oval”本身不是 saturated-map 定理的入口。

**原盘上真正保留的测度／势论限制。**

原 \(\pi:\Delta\to S\) 以物理点 \(s_0\in O_+\) 为基点。\(\tau\) 唯一提升为固定 0 的反全纯 disk involution \(j\)，满足
\(\pi j=\tau\pi\)。它是 \(j(\zeta)=e^{i\vartheta}\bar\zeta\)；此式没有换盘或重定义角测度。按接受事实的原对数归一化，
\[
 L_z\circ j=\overline{L_w},\qquad
 L_w\circ j=\overline{L_z},\qquad
 \sigma_z=j_*\sigma_w.                                \tag{5}
\]
最后一式用 \(j\) 保持原 \(m=d\theta/(2\pi)\) 和 Poisson kernel；不是一般 deck 变换的无权 pushforward 公式。结合 e4 的同盘平衡，
\[
                         j_*\sigma=\sigma.            \tag{6}
\]
它是正测度的**不变性**，没有负号，不能相消。

同样，原到达三元组的反射
\(T(z_b,w_b,R_b)=(\bar w_b,\bar z_b,\bar R_b)\)
满足 \(T_*\mu=\mu\)。两 source faces 被交换，故
\(\mu(\mathrm{Mixed}_z)=\mu(\mathrm{Mixed}_w)\)；若沿用历史正 Mixed 结论，两者各为其一半，绝非各自为零。corners 仍在自己的反射对应类中。

令 \(h=P\sigma\) 是原盘的共同奇异正调和势。按旧共同因子报告的 deck 分解，它下降为 \(S\) 上的正调和函数，且 \(h\tau=h\)。在 oval 的局部实坐标上，这是偶反射，给 \(\partial_n h=0\)，不给 \(h=0\)。若 \(\sigma\ne0\)，\(h\) 在 oval 上也严格为正。旧报告的 \(\tau_{\mathrm{physical}}=0\) 因而保留；它只检查该物理闭路，既不令所有 handle／end 周期消失，也不删除共同尺度的奇异分母。

紧 oval 还有一个准确但很小的理想边界限制。通过 0 的 \(\pi^{-1}(O_+)\) 分量是 \(j\) 的固定直径；其他提升是其 deck 像。它们全部投到紧 \(O_+\)，沿其上 \(\Re L_z,\Re L_w\) 有界，故 \(0\le h\le\Re L_z\) 有界。一个正 Poisson 测度在该提升端点若有原子，势沿此非切向曲线必发散。因此 \(\sigma\) 不在任何 oval 提升的两个端点有原子。这些提升至多可数；它们的端点集合即使稠密，也不穷尽连续奇异支撑，不能推出 \(\sigma=0\)。这里只核对 compact oval 的消费者，没有重做共同损失源证明。

将 \(S\) 切成一侧、再取该侧的 harmonic measure，不会自动给原 \(m,\mu,\sigma\)。物理 oval 是原曲面的内部曲线，原基点就在其上；cut-side 的吸收边界或 quotient 上的反射边界是不同的问题。要从一侧的势论消掉原损失，仍须一个实际边界对应／原盘支配或全端退出估计。一个具体充分条件是 \(P\sigma\) 被原盘上某个非负 \(L^1(m)\) 数据的 Poisson 积分支配；这会按正测度唯一分解排除奇异部分，但 oval 对称性没有给这种支配。普通最大值原理不能抹去 exhaustion 的其他边界和无限端贡献。

**与 C008 紧侧、C010 消费者的逐项对照。**

C008 §2 另给一个紧 bordered completion \(\Sigma\)：内部在原 \(S\)，边界恰由 \(O_+\) 和 z-source cycle \(B\) 构成，后者有限覆盖完整 \(\Gamma_-\)，闭包坐标有所需 \(C^1\) 迹，并选择 \(z\) 指向物理 annulus 的局部侧。准确说，\(z(B)\subset\Gamma_-\) 时 \(B\) 是附着的源边界，不是原 \(z:S\to G\) 中的一个内部圆；“同 S”要求它是原分支的真实边界 completion，不能人工封口造一个新曲面。

在这些前件下，C008 的 argument principle 用 (3) 与 \(B\) 的绕数平衡，再对 \(z-c\) 计数，确实给到物理 annulus 的 degree-one conformal 图，不必先假定 genus zero。当前反射只给前件中的 oval、局部两侧和实归一化，未给下面任何一项：

| 还须控制的实际对象 | 为什么 closed oval／involution 不支付 |
|---|---|
| 一个全球一致的所选侧及全部实分量 | 局部 sides 可以经 handles 或其他固定圈相连；甚至全固定集 dividing 也不等于 \(O_+\) 单独 separating。 |
| z-source cycle 的存在、闭合及有限覆盖 | collar 的逐路径继续没有闭合返程或全局 degree；原 \(dz\) 可在别处临界。 |
| w-source exits、corners、其他边界与非实无穷端 | 反射交换两源面和相应端，不把其中一面删除。R008 只在两个坐标同有界时约束 \(R\)，不控制单坐标无穷或全局回返。 |
| 原坐标投影的 properness | \(n:S\to C\) 对 \(\Omega\) 内紧集 proper，不等于 \(z:S\to G\) proper；\(z\) 有界时 \(w\) 仍可能逃逸或到另一源面。 |
| 无额外外壁纤维 | \(z\in\Gamma_+\) 不自动给 \(w=\bar z\) 或所选物理分支。若有这些原根，路径可跨越投影的外壁而不穿过 \(O_+\)。 |

若 \(O_+\) 本身 separating，(3) 反而说明不能把任一侧悄悄视为在 \(S\) 内已紧：还必须交代源边界／其他端怎样平衡周期。有限 handles 可在 C008 完整计数后被排除；不能在得到该计数之前先删掉它们。无限端和可能的无限 genus 更不能用 compact double 的公式预先封口。

C010 的准确消费者沿用上一份 216 行审计，不重跑取消：即使 C008 全部几何前件成功，原完整源周期仍是
\(I=-iF_{\mathrm{old}}(d)\)、\(\Re I=\|F_{\mathrm{old}}\|_2^2/(8\pi)>0\)。完整跳跃只得到
\(I=-\oint2p^{-1}U_w^{ee}\,dw\)。反射交换源面，不把一个 mixed 环变成绝对平方，也不消掉原曲壁 Green 体项／crosscuts。故 compact-side bridge 与完整源符号 bridge 仍是两项义务；sigma 为零也不直接支付后者。

**条件 (G) 的准确消费者和首缺箭头。**

\((G)\) 要排除的是**同一原 \(S\)** 在整条 \(\Gamma_+\) 上方的所有额外点，包括同一奇异基底上与物理枝不同的正规化点；只证明 \(w\) 的某个局部根唯一不够。它比 \(w=\bar z\) 在已知 oval 上成立强得多。

设 \((G)\) 真的由原完整源得到。Jordan 分离使 \(S\setminus O_+\) 分成 \(z\) 落在
\(A=D_+\setminus\overline{D_-}\) 与落在 \(G_+\) 的非空开部；去掉一个嵌入圆至多有两个分量，故这就是两个 sides。\(\tau\) 交换它们。令
\(B_+=\max_{x\in\overline{D_+}}|x-a_0|\)，则在 inward side 上 \(|z-a_0|\le B_+\)，在 reflected side 上 \(|w-\bar a_0|\le B_+\)。因此
\[
 \min\{|z(s)-a_0|,|w(s)-\bar a_0|\}\le B_+
                     \quad\text{对每个原 }s\in S.       \tag{7}
\]
这是全球坐标限制，仍允许另一坐标无限、投影临界及非紧 sides；没有得出 compactness 或 properness。

在**原盘**上，e4 的共同奇异部分若非零，正奇异 Poisson 势在 \(\sigma\)-几乎处处非切向发散，且同时被 \(\Re L_z\)、\(\Re L_w\) 支配；故两坐标模都会趋于无穷，与 (7) 矛盾。这里仅说明已验平衡如何消费一个新的几何假设；不证明实际源给 \((G)\) 或 (7)，也不推导 max3 所负责的两行共同损失定理。零共同奇异部分仍不同于原半阶矩、零 Mixed 或 C010 符号。

这条候选链的第一缺箭头现在可以准确写成
\[
\boxed{\ \text{原完整两相源式＋所选完整物理 oval}
       \ \Longrightarrow\ z^{-1}(\Gamma_+)=O_+\ }.       \tag{8}
\]
反射、局部 Weierstrass 唯一根、有限基底 \(R\) 界和抽象 double 存在性均没有证明 (8)。Gabard 的 saturated-map 方法提示应查“整个逆像”，却不替源方程生成它。若实际源能给比 (G) 弱的直接 (7)，其消费者同样有效；不能把 (G) 当作主目标的必要条件。

**是否有可信 worker probe。** 有一个值得保留的、消费者明确的**源几何可行性探针**：在完整外壁参数上，审查原 \(S\) 的 \(z\)-fibers，判断完整独立两相及实际 \(R\) 是否排除一切非物理 normalized roots；成功目标必须是 (G) 或另一项足以给 (7) 的全局约束。若要否定 (G)，也必须给同一分量的真实继续／根，不能用别的 determinant component、product-only 根或自由密度。这个问题与 max3 的联合无穷两行损失证明不同，其有限第一坐标入口也没有重做旧 generic exponential-end 审计。

但是本次没有发现能执行 (8) 的新源单调性、纤维符号或先验分支控制；因此这仍是**有真实出口的候选 feasibility question，不是已具备可证明机制的自动 worker 接班任务**。只验证 (1)–(3)、再证明 oval 解析、或任意新盘上的局部 covering，均不足以单独开一个有终端消费者的 proof gate。当前不建议因“Schottky double”名称而启动此任务；main 若以后获得具体源纤维机制，再用 (8) 作有界验收标准。C008 路线即使回访，还须另付紧 completion 及 C010 全源相关性。

C093–C095 的正面机制保持原范围：一般局部解析输入的双壁逆、原单位平面下有限共同材料反馈和联合自洽度数给**存在性**；并不使根唯一，也不使当前二维源坐标投影 proper。这里既不把三维分离实现搬成二维反例，也不以“源固定／完整 oval”忽略原非局部反馈。连通完整源已支付共同 \(a_0\) 的比值对数；若要再用它证明 (8)，必须说明完整实际 \(q\) 的哪项额外全局约束排除其他原根。

**实际阅读、版本与保存账本。**

历史固定树为本项目镜像 `materials/rethlas-history-20261021/repository.git` 的 `a3331d9111f12cbdccee1ec8171929016b26866d`。下列已有 reading_inputs 均沿用上一份报告的精确 Git blob 绑定；本次不声称重审整链。

| 输入 | 本轮实际读段／用途 |
|---|---|
| 固定 PROBLEM／当前 GUIDANCE；OPERATOR 当前授权、语言段 | 固定量词、历史可信度、human-closed 与本次 bounded 范围。没有采用旧阶段时钟／角色数。 |
| `source_curve_end_geometry_audit.md` 1–125；`common_factor_downstream_audit.md` 1–205；`local_continuation_global_consumer_audit.md` 1–216 | 三份全文。本轮把 common-factor 旧“平衡尚未证明”按 e4 接受更新；不重跑 exponential-end 或 C010 全取消。 |
| `reading_inputs/physical_oval/r2_m004.md`，143 行全文 | 新从固定镜像抽取 `R002/results/math/M_GLOBAL_LOG_LIFT_004.md`，blob `0355b07c29d7201d04760a243a0c7b0b7ea97df1`。读完整源、选定分量、规范 log、真实域与未付 end。其 AUTHOR 旧末行按 R005 原审查的实际覆盖接续。 |
| `r5_oval.md` 1–128；`r5_reflection.md` 1–130 | C008、C013 全文，均 AUTHOR；分别核对紧侧假设、ambient involution 与曲壁 PDE 余项的区别。 |
| `r5_review1.md` 55–105；`r5_review2.md` 58–113；`r5_corner.md` 245–270 | 精确原 source／outer-wall／normalization review 与附录。检索命中的其他段不列作全文阅读。 |
| `r7_contact.md` 1–75、200–244；`r7_breview.md` 相关定位段 | 完整源反射关系 (5.1)、所选 wall、实际 sheet 与两个 source faces；不重审 continuation proof。 |
| `r8_finite_review.md` 1–70；旧 216 行报告的 R008 ledger | 核对正式有限双坐标基底范围；无 global properness 升级。 |
| `C093_C095_MECHANISM_REUSE.md` 1–41 全文 | 正面 existence／feedback 机制及维数边界，未重读其全部历史证明。 |
| pinned `fact_get(e4c1af8963ee1d40)` | 不带 project，读完整接受陈述及返回 proof 的文献范围；另保存原陈述快照于 `reading_inputs/physical_oval/e4c1af8963ee1d40.json`。没有重证或另提交。 |

| 公开来源与本地文件 | 版本、实际读段、使用边界 |
|---|---|
| Costa–Hall–Singerman, 2012；`literature/papers/costa-hall-singerman-2012-doubles.pdf/.txt` | Cambridge 原刊，DOI `10.1017/S0017089512000109`。读引言、§4 Möbius-band 构造、§5 全部三种 doubles 与 Thm 5 完整证明；txt 1–70、230–385。未调用其全部分类计数定理。 |
| Costa–Cristofori–Porto, 2017；`costa-cristofori-porto-2017-double-doubles.pdf/.txt` | EMS 原刊，DOI `10.4171/RMI/932`，2017-02-22。读 §§1–5 至 Thm 5 及其证明，txt 1–278；§6 开头只作定位。使用 primary §§4–5 的 double 区别；Thm 5 compact intersection formula 不直接应用于实际无限型 \(S\)。 |
| Gabard, 2006；`gabard-2006-border-separating.pdf/.txt` | EMS 原刊，DOI `10.4171/CMH/82`，pp.945–964。读 §§1–7 的相关定义、Prop.3.3、Rem.3.2／6.4、Thms.6.2／7.1／7.2，及 §§5–6 的 Abel/Jacobian 机制；读 §10 的 degree 收尾（其 §9 引理仅按文内依赖辨认，不称独立复核）。没有把存在定理调用到 \(S\)。 |
| Schaffhauser, *Lectures on Klein surfaces and their fundamental group*；`1509.01733v1.pdf/.txt` | arXiv 唯一列示 v1，2015-09-05。读 txt 145–430、525–581、约1320–1425：一般 quotient、compact 分类假设、analytic-double gluing、based universal lift。分类只作假设检查；不把讲义替称原始 Weichold／Alling–Greenleaf。 |
| Gustafsson–Putinar, *Line bundles defined by the Schwarz function*；`1711.03281v1.pdf/.txt` | arXiv 唯一列示 v1，2017-11-09；读 §§5.1–5.2 的 transition／meromorphic-coordinate 段，txt 402–542。未调用 line-bundle 主定理、quadrature 分类或 rational resultant 到实际源。 |

检索范围：先用 pinned `gm_search` 去重；`search_arxiv_theorems` 查 anti-involution／dividing／orientable quotient，返回多数不相干 compact algebraic 结果，未据空弱命中断言不存在定理。随后只追 real/Klein doubles、Ahlfors–Gabard saturated maps 及 Schwarz-function/double 接口。公开检索没有上传私有稿件。定向标题＋erratum/corrigendum 查询未定位到所用结果的相关更正公告，这不是没有勘误的保证。

访问边界：Alling–Greenleaf 1969 AMS PDF 返回 403，未作已读 primary；Costa–Hall–Singerman 的 Southampton 作者仓库先返回 401，之后取得并阅读 Cambridge 原刊。Gustafsson 1983 作者 PDF 返回 404／替代主机 502，未假装读到该原文；改读可取得的 Gustafsson–Putinar §5，仅以其实际内容核对 transition 与额外延拓的区别。未采用搜索片段作为上述缺失原文的替代证明。

已保存 PDF SHA256：

```text
38058ddd44178eb7a37b3a886e439e5122d501abf86400328b0297b9e04fa487  costa-hall-singerman-2012-doubles.pdf
14595b3e0947241216fb4a970d12037c54f049bd92b1f27460d65d3985d3f7b6  costa-cristofori-porto-2017-double-doubles.pdf
ffb13e90074191541402e8fe8ba5b63979c82b538d41753fc178d2795b9b4ce9  gabard-2006-border-separating.pdf
2fa8bd8404c204de1acf10163d83197d16ad0e35a35c33ac7711d53c510f7b81  1509.01733v1.pdf
977c761ee55e32829c642524d6525e66c5c6e58e48bd8bc0f5ce69f73d43f909  1711.03281v1.pdf
```

工作边界：无额外 actor、数学计算、proof submission、物理构造、工人重分配、Goal 修改或向外发布。只做本项目来源阅读、primary 文献下载／文本提取／字节核对及这份架构记录；max3 两行共同损失、max2 sole verifier turn、max W/sub3 logarithmic transition、sub1 distributional reversal 均未接管。
