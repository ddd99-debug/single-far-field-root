完整 sharp-action 候选的独立批判性审读

sub3；2026-10-21 UTC／2026-10-22 Asia/Shanghai。
这是限定的数学审读意见，**不是事实、原生接受或第二个 verifier**。
审读对象是 GM `9f2d3edc60687df3` 与完整报告
`worker_report/max3/20261021T162238Z.md`，以及它们实际链接的正文、payload
和引用文件。下文 `M:L` 指本次绑定的 756 行正文的行号；圆括号公式号沿用正文。

**主结论。** 我没有发现阻止该版本 (A) sharp-action 实际电流上界及 (B)
同一 459d 序列在所有紧次临界区间上 tightness 的实质数学缺口。两个实部测试确实补上了
此前完整变系数圆柱估计缺少的约束；其论证不需要预设切向频率接近 ±K，
也没有遗漏高法向频率。固定 eta 的余量足以吸收写出的每一个误差。
这与只在冻结 Airy 模型中找到谱隙不同：实际使用的是完整算子的精确测试恒等式，
其中 forcing 始终保留。

此次审读也检查了完整实际 outgoing layer 在更强权重下的四类残差、法向迹、
两条 shadow 路径和切换点、照明侧，以及作者独立的对数条带 consumer。
没有发现需要另补一个 microlocal 分解或重做已接受 W12 的理由。
审读支持候选，仍不代替唯一原生 verifier 的正确性判断。

**接受状态与最小新增接口。** 已成功 `fact_get` 读取：

- `0cd40f0fda527b7d`：已接受的 W11；有限解析正曲率、紧位似类、全入射方向，
  完整实际电流的某个小正 rate 上界。其证明 §§1–3 提供圆柱域、非加权逆、
  H² 正则性和完整实际源 attachment；它本身没有给 sharp rate。
- `4a6b18fc73ef4082`：**W12 现已接受**，前驱为 459d 和 0cd。
  完整 statement 的 D 部分已经给出同一实际序列上的几何及条件
  `W_action => (T) =>` 完整矩阵极限，A 部分给出 trace/chi 接口，
  并且 exact canonical normalization 已在其接受范围内。
- `459d8bd60c5aab79`：同一原始相位、系数一平面波的序列及其几何控制；
  `51d952a7eaff5c6e`：本处只使用完整实际电流的非加权 L² 上界。

因此，新必要数学是候选 (A)。它在 459d 的 rescaled bodies 上直接给 W12-D
所需的 `W_action`，指数可取 7/3；再调用已接受 4a 就得到候选 (B)，并得到
W12 的完整 profile/trace/chi 极限在每个紧子区间
`0 < t < t_c(r_+)` 上成立。这个依赖说明以 (A) 日后被接受为条件。
作者 §§4–7 是额外的独立证明，值得检查，但现在无需靠它重新支付 W12。
W13 仍未接受；其标量全区间符号和整数证书均不是本候选的前提。
当前唯一 native gate 继续留给 max2 的一般 M 应用。本次没有调用任何 gate。

**版本与读取绑定。**

GM 时间为 `2026-10-21T16:22:38.887373+00:00`，作者 max3，
kind=`proof_attempt`，候选状态为 UNVERIFIED。实际 links 为：

| 对象 | SHA256 |
|---|---|
| `workers/max3/drafts/W_action_sharp_actual_current.md`，756 行 | `6642576ce44c73127caab521ff3e4abb4a5373c8a13cf51fb6927277811d554f` |
| `workers/max3/drafts/W_action_submission_candidate.json`，80 行 | `dc4ded4066b58b293552867e52fbc86e2a0b17718edeca50a4ab4d96bbbf7484` |
| `workers/max3/drafts/W_action_external_refs.json`，69 行 | `0eac90d81706dc47c2f22c90ce2dffea91d7676e5d60a08605526d53aa5a2796` |
| `worker_report/max3/20261021T162238Z.md`，1027 行，全读 | `bc8081c0456f0c48930a7ad5f83e1334485d2d1f9af357239b4facc1272eecd0` |
| 先前架构审读 `literature/notes/sharp_action_actual_source_upper_audit.md`，573 行，全读 | `63aee6e4785d80ef38ea880a7db1919f130936b07bb9f15bfc1652e71e5de89e` |
| `PROBLEM.md`，全读 | `c6422f2d2cee4ed6c6667f621736bdfe60fd5ed4e38c9047563cf60440431712` |
| `expert_guidance/GUIDANCE.md`，全读 | `10e52a2e5b847fe61650dfbf3d42c6bb3ea8708b38ec37727ea5242d885b0934` |

文档字符串核对确认：GM evidence 的完整 statement、proof、predecessors、
external_refs、intuition 与 payload 相同；正文包含完整 statement 和 proof；
报告 Appendix A 包含该完整正文，Appendix B 包含该引用文件（末尾换行不计）。
文件实际哈希与作者报告宣告的三项哈希一致，收尾复核未变。
GM 的其余 status/gate/scope/computation/new_actors 字段也已读。

同时读取实际链接的 GM `7b0131dc23d82bb2`（实部方案）、
`002a081af9834c17`（发展稿）、`ddd54ba37ba49d3f`（raw imaginary form
压力测试）以及报告所列 `9565cd6d8c8b04c8`（microlocal 备用方案）。
它们用于识别证明演变，不作前驱或更强证据。没有重放压力测试或任何数值证书。

**完整圆柱上的精确恒等式：M:103–157、公式 (1)–(4)。**

记 ω=exp(iπ/3)、c=√3/2、m=κ^(2/3)、g=Φ'，
`A=1+ωκt`，`Q=e^Φ P_K e^-Φ`，`f=Qu`。域是 s 周期、t=0,b
两端 Dirichlet 的 H² 域，测度是实 `ds dt`。直接把切向项写成
`-A^-1(∂s-g)A^-1(∂s-g)` 后，对 `A ψ conjugate(u)` 分部积分，
其乘积恰是

    A^-1 (u_s-g u) [ψ conjugate(u_s)+(ψ_s+gψ)conjugate(u)].

展开给出 `ψ(|u_s|²-g²|u|²+2i g Im(u_s conjugate(u)))`
及 `ψ_s(u_s-gu)conjugate(u)`。法向项产生
`ω^-2 A[ψ|u_t|²+ψ_t u_t conjugate(u)]`；质量项是
`-K²Aψ|u|²`。这核对了 (3) 的所有符号和乘积。
两端零迹与 s 周期性消去边界项。没有对 κ 作冻结。

特别是 Φ'' 不是被称为小量后删除：在此弱形式中它精确并入切向分部积分，
因此 (3) 和 (10) 没有独立 Φ'' 项。κ 的导数也没有擅自置零；
它们出现在选择非恒定 ψ 后的 ψ_s 项、以及后面的强算子正则性估计中。

令 x=κt，取统一小 b 使 x<1/2。所用系数事实均成立：

    Re A=1+x/2 ≥1,
    Re A^-1=(1+x/2)/(1+x+x²) ≤1,
    Re A^-1≥1-Cb,    |Im A^-1|≤Ct,
    Re(ω^-2 A)=(-1+x)/2<0,
    -Im(ω^-2 A)=c(1+x),
    -Im A^-1=c κt/|A|².

这些是全区间 0≤t≤b 的系数界，而非小法向频率下的符号展开。

**第一个实部测试：M:159–188、(5)–(7)。**

沿用作者 H,D,Tn,V,S,Rf 的定义，`Rf=||f||₂ sqrt(H)`；
H 与 ||u||₂² 统一等价。ψ=m 使质量项的主部恰为 K²H，
切向主部恰为 D。这是保留 sharp 系数而不引入 κ_max/κ_min 比值的关键。

| (3) 中的项 | ψ=m 时的实际控制 |
|---|---|
| forcing `Re int A f m conjugate(u)` | `C Rf` |
| 法向平方项 | 绝对值 `C Tn` |
| `-A^-1 m g² |u|²` | `C N²H` |
| `2i A^-1 m g j_s` 的实部 | `C bN sqrt(DH)`，用 `Im A^-1=O(t)` |
| `A^-1 m' u_s conjugate(u)` | `C sqrt(DH)` |
| `-A^-1 m'g |u|²` | `C NH`，可并入 `C N²H` |

故 (5) 没有漏项。用固定小 r 吸收切向混合项得到

    D≤[1+C(b+r)]K²H+C_r Tn+C_r N²H+C_r Rf.

取平方根后乘 N sqrt(H)，两个容易产生错误尺度的项是

    N sqrt(Tn H) ≤ q Tn+C_q N²H,
    N sqrt(Rf H) ≤ C(Rf+N²H).

第二项并不要求 `N Rf` 或 `N² Rf`；作者 (7) 的 forcing 阶数正确。
因此漂移的主项是 `2G[1+C(b+r)]K^(4/3)H`，
并且 Tn 的损失可任意小；不是一个不能吸收的固定 `C Tn`。

**第二个实部测试：M:190–214、(8)–(9)。**

ψ=κt 给 ψ_t=κ、ψ_s=κ't。此处符号确实提供了所需下界：
实部方程中的法向平方项和 `-g²` 项均非正；把它们移到切向平方项
的一侧后，它们是非负贡献，才可以舍去。`Re A≥1` 和
`Re A^-1≤1` 随后给 S 的下界。并没有把一个有害负项当成正项删除。

| 剩余项 | 绝对值上界 |
|---|---|
| forcing | `C b Rf` |
| ψ_t 项 | `C sqrt(Tn H)` |
| ψ_s 的导数项 | `C sqrt(SV)` |
| ψ_s 的 g 项 | `C N V` |
| 漂移实部 | `C bN sqrt(SV)` |

这些合起来正是 (8)。为说明 (9) 没有隐藏假设，Young 后可保留中间式

    (1+r)S ≥ [K²-C_r(1+bN)²-CN]V-q Tn-C_q H-Cb Rf.

固定 b,r,q 后，方括号中的误差是 o(K²)。除以 1+r、增大 K，
并在需要时重命名小 q，就得到作者的

    S≥(1-2r)K²V-q Tn-C_(r,q)(H+Rf).

这是对每一个 u 及其真实 f=Qu 的不等式。它没有说 `u_s≈iKu`，
也没有假设 S≈K²V 为无误差恒等式。高法向频率对应大的 Tn，
但其负损失系数 q 可以先取小，由下一步的正 Tn 吸收。

**负虚部、sharp factor 2 和所有频率：M:216–287、(10)–(15)。**

(10) 的精确负虚部保留
`c[Tn+int κt/|A|² |u_s|²+K²V]`，以及负 g² 项和切向漂移。
前者负项只有 `C N²V`，可用 K²V 的任意固定小份额吸收。
漂移由点态 `|g|≤GN m`、`Re A^-1≤1` 和 Cauchy–Schwarz
精确控制为 `2GN sqrt(DH)`，没有额外几何主系数。

插入第二实部下界后，S 提供第二份 K²V；插入第一实部上界后，
漂移主项仍是 `2G K^(4/3)H`，只带可任意小的固定相对损失。
例如，Tn 的损失至多来自 `c(1-Cb)q` 与 (7) 的另一个 q；
2K²V 的相对损失为 O(b+r)，漂移主系数损失亦为 O(b+r)。
可先使它们分别小于指定 θ 的预算，再增大 K。因此 (12) 成立。

Dirichlet Airy 不等式 (13) 的证明也适用：
`e(t)=Ai(a^(1/3)t-a_1)` 在 t>0 为正，
`-e''+at e=a_1 a^(2/3)e`。对紧支撑函数分解平方，再以 H¹₀ 稠密性
延拓即可；不要求 e 在 t=b 也为零。复值 v 同样成立。
所需 Ai 方程、零点位置与正轴渐近已核对
[DLMF 9.2.1](https://dlmf.nist.gov/9.2#E1)、
[9.9(i)](https://dlmf.nist.gov/9.9#i)、
[9.7.5](https://dlmf.nist.gov/9.7#E5)。

逐 s 取 a=2κ(s)K²，给出

    Tn+2K²V ≥ a_1 2^(2/3)K^(4/3)H,
    c a_1 2^(2/3)=2λ.

取 θ≤η/8，G=(1-η)λ，则主系数差至少

    2λ[(1-θ)-(1-η)(1+θ)] ≥ (3/2)λη.

余项 `C_θ N²H` 比 K^(4/3)H 低两个 N 次幂；吸收后得到
`||u||₂≤C_η K^(-4/3)||Qu||₂`。这里 f 的 H 配对是实际 RHS，
因此高切向频率不会被不当地当作小 forcing。高法向频率也未被排除。
整个论证没有频率投影、局部分片、只对某一传播符号成立的步骤。
旧 frozen-gap 架构所要求另付的频率拼接工作，在这个新证明中由精确实部测试取代。

GM ddd54 所描述的 |ξ|=√3 K raw-imaginary-form 失败与此一致：
它只否定无实部约束的正性捷径；其真实 forcing 的主阶为 K²，
不能用来反驳本证明的 `||u||≤C K^(-4/3)||Qu||`。
本次没有另造或数值验证任何反例。

**参数次序、存在性与迹：M:289–324、(16)–(18)。**

合法次序是：固定几何类和 η；固定 θ 的余量；选择小 b=b_η、r、q；
然后选择 K 的阈值。b 始终是与 K 无关的正数。
小 b 会恶化椭圆、trace、固定深度残差的常数，这允许并入 C_η；
它不改变任何 K 次幂。没有令 η 随 K 收缩，也没有断言 η=0 的估计。
若把开头的“每个 η>0”按字面包含 η≥1，则 Γ≥0 和 51d 的非加权上界
已覆盖这一部分；新证明所需的非平凡范围确为 0<η<1。

由 (5)、(11) 和 (15)，作者 (16) 的两项分别为
`||u_t||₂≤C_η K^(-2/3)F`、`||u_s||₂≤C_η K^(-1/3)F`。
代回强共轭公式 (17)，一阶附加项大小是 `O(N)||u_s||=O(F)`；
零阶项大小是 `O(N²)||u||=O(K^(-2/3)F)`。
非加权固定圆柱 H² 估计中的质量项为
`K²||u||=O(K^(2/3)F)`，故 (18) 的 2/3 次幂正确。

有一个可补足的常数记号：若抽象 (2) 的 C₀ 被视为独立参数，(18) 的
常数或频率阈值应允许依赖 C₀。更显式的直接估计含
`C_(η,b)[K^(2/3)+1+C₀ K^(-2/3)]F`。
对于实际 (19)–(20) 指定的固定平滑核，C₀ 已由固定几何与该核控制，
所以这不是 (A) 的量词缺口，也不需要改变 7/3 指数。

存在性来自已接受 0cd §1 的非加权 P_K 逆。该证明在任意充分小的固定 b
上成立：旋转后的弱形式给每个足够大 K 的 coercive Dirichlet 解，
差商及方程给 H² 正则性。对每个固定 K，乘 e^Φ 是该 Dirichlet H² 域的
有界同构，故 Q 有逆。这个相似变换只支付存在性；一致多项式范数来自刚才
的实部/虚部估计，并未拿可能指数大的乘子范数冒充一致估计。

**保斜率的 action 平滑：M:326–352、(19)–(20)。**

在 action 坐标 `dx/ds=m` 中，d_I 是周期圆上到照明弧的距离，
在 shadow 恰为两条 action 路径的较小者。在该坐标作非负单位质量核卷积：
`|d_(I,N)-d_I|≤C/N`，`|∂x d_(I,N)|≤1`，
`|∂x² d_(I,N)|≤CN`。链式法则给

    |Φ'|≤(1-η)λNκ^(2/3),
    Φ''=(1-η)λN[(∂x²d_(I,N))m²+(∂x d_(I,N))m'] = O(N²).

因此不额外花掉 η，指数范数只相差固定乘子。
两个 glancing 端点及两 action 相等处的第三个角点都被处理。
照明侧靠近端点的平滑权重只为 e^O(1)；其余照明区域没有指数成本。
chi_N 使用普通 arclength 的切换点可以与 action 的切换点不同，
因为它在两个中心切换点附近都恒等于一，并无导数残差。

**完整实际源在新权重下：M:354–441、(21)–(25)。**

本处沿用的是 0cd §3 中真正的
`s_out=-int G_K q ds`，`q=∂νU`，以及它在
`X(s)+ωtν(s)` 的 sectorial H² membership 和真实外侧迹。
它不是任意 density，更不是单独一条 creeping mode。
0cd 已支付的 attachment 不能单独推出 sharp 上界；新证明需要、也已经提供
上面的 sharp 圆柱估计。本次只检查改变权重和固定 b 后的实际接口。

支持平面不等式使复距离平方的虚部为
`sqrt(3)[t(X(s)-y)·ν+t²/2]>0`。对每个已固定的正深度，整个 layer
及所需有限导数仍为多项式乘 e^(-c_b K)。这包含所有 y、原始物理相位、
两方向贡献及其干涉。较窄但固定的 b_η 只改变正 c_b。

完整 cut-off field 在 t=0 的迹是零，法向 t 导数是 ωq，t=b 的迹是零。
共轭后的法向迹恰是 `e^Φωq`，因为 Φ 与 t 无关。
(24) 的 commutator 只有纯 t、纯 s 二阶项；逐个分配 cut-off 的一、二阶
导数，恰好得到以下四类，没有遗漏混合导数或系数导数。
并且 `Q(e^Φ U_c)=e^Φ f_K` 是精确等式；Φ 的导数已计入 Q 的估计，
无需把它们再当作未计的 cut-off residual。

| 残差 | 更强权重后的估计及理由 |
|---|---|
| `[P_K,zeta]s_c` | 固定深度 `poly(K)e^(-c_bK+CN)`，比任何负幂小 |
| `(1-chi_N)eta_0(Kt)` 的法向导数 | t-support 长度 O(K^-1)，点态 O(K²)；照明或 ell≤2/N 上权重有界，故 L² 为 O(K^(3/2)) |
| `chi_N'`、`chi_N''` 的切向项 | 两个 shadow 条带总长度 O(N^-1)，点态 O(NK+N²)，法向区间长度固定，故 L² 为 O(K^(7/6)) |
| `chi_N eta_1` 的法向导数 | t 为固定正深度、ell≥1/N；`alpha·ν≥c ell`、`Γ≤C ell`，故 `poly(K)exp[-(c_bK-CN)ell]`，为 O(poly(K)e^(-c'_b K^(2/3))) |

illumination 上复 incident plane 可能增长，但 eta_0 将它截在 t=O(K^-1)，
所以该增长有统一界；没有把照明侧漏掉。shadow 上 incident plane 不增长。
source 的系数始终严格为一。

由此 `||e^Φ f_K||₂≤C_η K^(3/2)`；再用 (18) 与固定圆柱 normal trace：

    ||e^Φ q||_(L²(boundary)) ≤ C_η K^(2/3+3/2)=C_η K^(13/6).

除以 K 后平方给 7/3。边界 t=0 时 A=1，测度即 ds，
没有额外度量或频率因子。所得是完整 |w|² 上界，允许任意两路抵消或增强。

**独立 consumer 的实际外部输入：M:443–508、(26)–(30)。**

在不依赖新接受 4a 的读法下，作者使用的 ER/DGS 输入也按实际版本核对了。
ER09 (2.5) 的 η 是材料向外法向的完整 total-field current，(2.6)
明确避免了把未组合积分方程在内部共振处的非唯一性当成物理解非唯一性。
其 Theorem 2.1 适用正曲率凸边界；ER06 Theorem 2.1 显式保留 α。
给定有限 reference list，紧位似精确化为 reference frequency sK、
incidence R^-1α 和一个模为一的平移相位，因此所需固定有限阶常数统一。

这里使用的是归一化 current 的固定阶绝对余项，published ER09 的较弱指数
`-1-min(2P/3,Q)` 已足够让 M 任意大且固定；不是假设随 K 增长的展开阶数，
也没有引用未读的 deep-shadow 相对余项。DGS07 的 Theorem 5.1、
Remark 5.2 和 Corollary 5.3 完整证明提供相同的局部展开与固定阶解释。

DGS07 printed pp.494–495 已直接看图核对：a₀≠0、c₀≠0；
文本提取把两个“不等于”误显示为“等于”，不应照抄文本错误。
第一极点为 `α₁=a₁ exp(iπ/3)`，负实 τ 上的模为 e^(βτ)，
各固定阶导数至多多出 (1+|τ|)^(2p)。
公式 (30) 的 matching 来自照明处固定点的领先 GO 系数 `2i alpha·ν`；
从照明侧微分到 tangency，正曲率与 Zeta 的简单零点给 b₀₀≠0。
这只使用非零性，并不偷偷调用 exact canonical normalization。

**(31)–(34) 的对数条带论证：M:510–577。**

假设某固定 body/incidence/tangency 上
`β d_g<(1-η)λκ_g^(2/3)`，差记 Δ>0。
在固定 D 的 `D log K/N≤ell≤D log K/N+1/N` 上，领先项的模为
`N^-1 K^(-βd_gD)`，上下常数允许依赖 D。
每个非领先项相对它为
`O(K^(-2p/3-q)(log K)^(2p))=o(1)`。
再在 D 之后选固定 `M>1/3+βd_gD+1`，绝对余项也成为相对小量。
`N ell²=O(log²K/N)` 趋零，两个实相位的模为一。
所以 (32) 的真实 current 下界有效，并非把形式领先项当作完整 current。

该条带在 (A) 左端给 `c K^(-1+2ΔD)`。
取固定 D 使 `-1+2ΔD>7/3` 后与 (A) 矛盾。
于是对每个参数值都有 `βd_g≥λκ_g^(2/3)`。
这个推理不循环：(A) 的证明完全不使用 (26)、d_g、consumer 或 W12。
“先固定每个参数值证明点态不等式，再用光滑紧参数族给统一 Taylor 界”
也不要求对 D 或展开阶数的一致无限阶控制。

随后固定 `a_*<λr_+^(-2/3)`，保留严格余量，才可把 459d 的 O(E)
曲率变化与 Taylor 误差吸收进 (33)。在任意固定 D 的对数条带上，
有限高阶项的 `K^(-2p/3-q)(1+C D log K)^(2p)` 有统一界，
故 (34) 真正给 `C_D N^-1 exp(-a_*Nell)`，不残留额外 log 多项式。
我没有发现该独立替代证明的实质缺口。4a 既已接受，现在也可直接使用
其 exact normalization 与 conditional consumer，无需为 (31) 另开 gate。

**同一 459d 的全部几何：M:579–664、(35)–(37)。**

缩放完全正确：`u_j(x)=U_j(Lx)` 的频率是 K=kL，
`K^-1∂νu_j=k^-1∂νU_j=w_j`。body、roots 和物理 phases 都未重选。
两 bodies 的实际 rescaled family 在固定尺度区间 [1/2,2] 内，
所以 (A) 的统一范围恰好适用。

对每条从 tangency 出发穿过 shadow 的路径，都有
`(d·X)'_v=ρ cos v`、`S'_v=ρ^(1/3)`。
外壁 ρ 的多项式确由 h+h'' 得出。令 x=sin²v，
`ρ_+/R_+≤1+q x`，`q<3/4`，
而 `(1-x)^(-3/4)≥1+3x/4`，故
`ρ_+^(2/3)cos v≤R_+^(2/3)` 在 0≤v≤π/2 成立。

内壁导数界 500δ 同时适用于两个方向；从 ρ(0)=1 可用
`log ρ(v)≤500δ v`，不用假设 ρ'≥0。
与 `log cos v≤-v²/2` 合并给 (35)。其中
`500000δ²/9 < 500000ε²/1024=1/2048 < 2/3003`
及 `log(1+ε)≥ε/(1+ε)` 的方向和常数均正确。
在 v≥π/2，cos v≤0 自动给同一上界。

459d 的固定阶 jets 为 O(E) 扰动；实际 tangency 的 d 坐标为
外壁 O(E³)、内壁 O(E²)，故二者统一用 O(E²) 合法。
对每条完整路径积分后保留它自己的起点坐标，再取较小 action，确实给

    d·Y_j≤Γ_j/t_(c,K)+C E²,
    Γ_j≥c ell_j,
    t_(c,K)=λ/(R_+^(2/3)+CE) -> t_c(r_+).

这一推理不要求两个 tangency 坐标完全相等；也不把路径切换点排除。
固定 T₀<t_c 后取 `1-η>T₀/t_c`，得到正 c_* 的 (37)。
即使 d·Y_j 略负也成立，因为先用非负 Γ 上界 t d·Y_j，再用 t≤T₀，
而非对一个可能负数直接替换 t。
锥方向的横向项为 `z e·Y_j=O_Z(1)`，纵向根号修正为 O(N^-1)，
且 NE²→0；原点误差不会破坏指数余量。

**完整 tails 与 trace/chi：M:666–713、(38)–(40)。**

顺序是：先固定同一序列；固定 I₀,Z；选 η,c_*；再选固定 D 使
`11/3-2c_*D<0`；选 `T₀<a_*<t_c`；最后选固定高展开阶 M，
然后 K=K_m→∞，最后 R→∞。没有隐藏子序列或 K 依赖截断。

远尾 `ell>D log K/N` 的次数是
`7/3+4/3-2c_*D=11/3-2c_*D`，正确。
近尾 `R/N<ell≤D log K/N` 的实际几何给
`d·Y≤ell+CE²` 和 `|a·ν|≤C(ell+N^-1)`。
设 u=Nell，则 N⁴、|V_app|² 的 N^-2、法向 signed-factor 的
N^-1 和 ds 的 N^-1 恰好抵消，得到 (39) 的

    C int_R^infinity (u+1) exp[-2(a_*-T₀)u] du.

绝对余项平方的粗界为 `C K^(4/3-2M+2T₀D)`，
作者 `M>T₀D+2` 充分。`|V|²≤2|V_app|²+2|R_M|²`
包含 cross error，不需额外相位平均或可微余项。

对实二维 encoding，`tr(Q(w)Q(w)^T)=|w|²`，
`chi(Q(w)Q(w)^T)=w²`，而 `|w²|=|w|²`。
所以绝对 tail 同时控制 trace 和 chi，包括可能不振荡的两路径交叉项。
这不声称仅凭 absolute tail 得到了 compact-chart 的相位平均；后者在
已接受 W12 的 exact profile 结论内。照明部分也仍由 W12-A 已接受的
complete-source 分解处理，没有在本 consumer 中换成局部照明密度。

**本次实际 primary-source 读取账本。**

| 来源 | 本次读取范围与用途 |
|---|---|
| 0cd native readback | 全 statement；proof §§1–3 全部，§4 开头的实际 current/版本/固定阶界；只检查实际调用，不重审其余压力结论 |
| 4a native readback | 全 statement，包括 A–D；没有重做 accepted W12 proof/gate |
| 459d、51d native readback | 各自全 statement；使用上述准确几何、相位和非加权 norm 范围 |
| ER06，MPI preprint 137/2006 | saved text 265–318，Theorem 2.1、(2.12)–(2.13)，显式 α 与余项；MPI 原页核对 preprint/publication 对应关系 |
| ER09，Numer. Math. 114 (2009), 271–354 | saved text 358–408、530–681；actual current (2.5)–(2.6)，Theorem 2.1、Corollary 2.1、Remark 2.1 与较弱余项版本 |
| DGS07，Numer. Math. 106 (2007), 471–510 | saved text 1320–1610；§5 起至 Corollary 5.3 的完整证明 (5.15) 及结尾；printed pp.494–495 另看图核对 contour、两个非零常数和第一 pole |
| DLMF | 本次直接打开 9.2、9.9、9.7 的对应公式，见上面的精确链接 |
| HL1994 | 本次重读先前 573 行审读中的准确范围和 Lemma 6 机制，不声称本次重读整篇或重新查看 scan；新候选未调用其 complex spectral curve theorem |
| 上一次 W13 审读 | 只读开头 70 行以保持版本与证据边界；本次不复核其证书，旧 pending W12 标签已由本注的 native 4a readback 更正 |

ER/DGS saved 文件绑定如下；PDF 哈希绑定版本，不表示每个 PDF 的全篇已读。

```text
7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad  ecevit-reitich-2006.pdf
1993442a8c0b446ee0288d7a11e9a164364e59a198796cd49dfde0bde713e4f6  ecevit-reitich-2006.txt
a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85  ecevit-reitich-2009.pdf
47c580938a2bf41f4c9200aa4e24f3ed7cd61a9551ae02735ecfef7b4a6198aa  ecevit-reitich-2009.txt
f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599  dominguez-graham-smyshlyaev-2007.pdf
4edb60d64a6c234ce4086a62a022929371223716e37b95521ace1fb00b28c387  dominguez-graham-smyshlyaev-2007.txt
```

MPI 的 [原始版本页](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137)
本次可读，并列出正式版 DOI。DGS 的数学使用 saved published PDF/text；
所给 Bath 老作者链接本次重定向到大学首页，因此不把这次打开算成成功读取
作者文献页，也不以它作为数学证据。没有重复不可得 Appendix A.2 的访问搜索。
最初带显式 project 参数的两次 MCP 请求失败；去掉该参数后 project-pinned
`gm_get`/`fact_get` 成功，上述状态依据后者。

**精确剩余事项与范围。**

该候选没有需要本审读补造的数值反例，也没有发现错误的 K 阶数需要改写。
抽象 H² 常数依赖的补记见上；报告及 GM 中“pending W12 normalization”
和“independently gated W12”的现在时标签应在下一次版本说明中改为已接受 4a，
无需为了这个状态更新改动旧证明数学。

仍须唯一 native verifier 对冻结的全候选作正确性判定；本审读给出的审查重点
是精确实部测试、参数与常数、全源残差及实际 consumer 接口，均不再只是未实现
的路线建议。既有 M gate 优先级未改变，没有新 actor、fact_submit、worker
assignment、Goal 操作或共享 GM/fact store 写入。新增共享项目文档仅为本请求的审读文件；
两张 DGS 页图保存在本 helper 的 source-tools 下，属于文档查看，不是数学计算。

原始任意光滑连通障碍唯一性、全权重/全方向 pressure 符号、supercritical
比较和远 shadow 的 lower-phase/CAP_N 都在本次范围外。
R017 与 459d 的完整物理 phases/currents、C093–C095 的联合源反馈教训保留；
没有 corpus 重证，也没有把这些历史机制换成冻结的局部照明。

---

**v2 changed-proof 补记 — 2026-10-21 16:51 UTC／2026-10-22 00:51 Asia/Shanghai。**

sub3；本补记仅审读新增的粗估计到 sharp 估计的次序，以及改用 native4a
后的实际缩放接口。上面原始 438 行及其 v1/source/reference 绑定保持原样。
**没有发现本次改动中的实质数学缺口；v2 仍是 UNVERIFIED 作者候选，
本结论只是审读意见。** v2 把中间常数与 forcing 的处理写得更直接；
这不撤回原报告对 v1 的判断，也不表示 v1 存在已被发现的循环论证。

**本次读取与版本绑定。** P2:L 表示 JSON 解码后的 `.proof` 字符串行号。
完整读取 v2 statement/proof；本次数学复核限定为 §1 的设置及 §§1.1–1.3
（P2:L1–274）和 §4（P2:L420–489）。对照 v1 的对应 §1 和原报告相关段落；
未重复 §§2–3 的全源 attachment 审查、独立 consumer 的文献审查或 W13 证书。
固定 PROBLEM/current GUIDANCE 已重读，哈希与原报告所列完全相同。

GM `7d16dcb69786a56e` 的原生读取成功：时间
`2026-10-21T16:34:40.506296+00:00`，作者 max3，kind=`proof_attempt`，
revision_of=`9f2d3edc60687df3`。其 evidence 解码后，statement、proof、
predecessors、external_refs 四项与本次 JSON **逐字符串／结构完全相同**，
没有做换行归一化。GM evidence 未包含 payload 的 intuition 和
glossary_introduces，不把这些字段也记为已匹配。

| 本次绑定对象 | SHA256 |
|---|---|
| 补记前原报告全部 438 行 | `4bd253dffecb6dc7b853f7ef9e3db20f4475f0f1bda0a0a3497cf2ced25048ee` |
| `workers/max3/drafts/W_action_submission_candidate_v2.json` 原始文件 | `387fb7fce55f16b112ac1a1af7e2884c734846fad8f9dcafaf85952d7549930b` |
| v2 `.proof` 解码字符串，原样 UTF-8，不额外加末尾 LF | `268623ddadc80ea56b79453a662759a9acf41fb1dbcd9855bf9c4a44f14da9b9` |
| v2 `.statement` 同一取字节规则 | `87e9e5fb4685c5d0b04f147f891c45b461f350c90d9ac540bda5d2b4d3073b44` |
| native `4a6b18fc73ef4082` 本次返回的完整 statement，同一取字节规则 | `4d3e7c1096d3d33f92aeb0356d3697ec68c412346ce29e1dc646411a8e7e4844` |
| `tasks/helper_sharp_action_v2_delta_20261021.md` | `f5bb76d45603b9b41707f5fbbe0887594dafa42f825b2b7cf3bbeebc0a19dc8d` |

v1 payload 本次复核仍为原报告的 `dc4ded4066b58b293552867e52fbc86e2a0b17718edeca50a4ab4d96bbbf7484`。
4a 使用 project-pinned `fact_get(with_proof=false)` 的真实返回，完整 statement
已读；其前驱仍为 459d、0cd。本次未请求或重审其完整接受证明。
v2 manuscript 的链接已识别，但本补记的数学版本直接绑定上述 payload，
不声称另外读取或核对了 manuscript。

**任意 forcing 的 bootstrap：v2 (5)–(9)。**

这里 `R=F sqrt(H)` 始终保留，不假设 R 相对 H 很小。
先从 (5) 用一个固定的 Young 系数吸收 D，得到
`D<=C(K²H+T+R)`。从精确虚部 (7) 得到
`E<=CN sqrt(DH)+CR`：负项至多 `CN²V`，因 `N²/K²=K^(-4/3)`，
可先用与 b、eta 无关的频率阈值吸收进 K²V；`G<=lambda`。
将前式代入后，实际需要吸收的只有

    CN sqrt(TH) <= T/2+CN²H,
    CN sqrt(RH) <= CR+CN²H.

由于 T<=E，左侧 `E-T/2>=E/2`。于是

    E<=C(K^(4/3)H+R),
    D<=C(K²H+R).

这一闭合只用了非负能量、Cauchy–Schwarz 和固定 Young 系数；
没有使用 (18)、Q 的逆、Poincare 常数或切向／法向频率假设。
小 b 仅通过有界系数及 `1-Cb` 的统一正下界进入，故 C 可在
`0<b<=b_0` 上统一选择。这里也没有用 g' 的界。

**精化的阶数和 leading coefficient：v2 (10)–(15)。**

将 (9) 返回 (5)，T 的代价是 `CK^(4/3)H+CR`；混合项的 forcing 部分为
`C(1+bN)sqrt(RH)<=CR+C(1+bN)²H`。因此除以 `1-Cb` 后，
K²H 的系数保持 `1+Cb`，其余项确实仅为 `CK^(4/3)H+CR`。
再取平方根并乘 `N sqrt(H)` 时，新增的 H 误差是

    N K^(2/3)H=KH,
    N sqrt(RH)<=CR+CN²H<=CR+CKH.

这验证 (11) 的 `CKH+CR`，没有漏掉 `K^a R`（a>0）。
由于 G<=lambda，常数也不因 eta 趋近 0 或 1 而恶化。

对 ψ=κt 的实部测试，原 v1 已核对的符号和各项分解未变；
本次改变的是如何估计这些余项。由 (9)，逐项可取

    sqrt(TH)<=CK^(2/3)H+CR,
    (1+bN)sqrt(SV)<=(1+bN)E/(2K)
                         <=CK^(2/3)H+CK^(-2/3)R,
    NV<=CK^(-1/3)H+CK^(-5/3)R.

故 (13) 的 `S>=K²V-CK^(2/3)H-CR` 成立，且没有对 S 或 T
再花费一个固定的 leading Young 份额。另有
`N²V<=CH+CK^(-4/3)R`。代入 (14) 后左侧含
`c[T+(2-Cb)K²V]`，可统一下界为
`c(1-C_*b)[T+2K²V]`；所有 H 余项均可合并到 CKH。
因此 (15) 所声称的 `CKH+CR` 和 b 一致常数均有依据。

沿用已在 v1 核对的 Dirichlet Airy 不等式，leading gap 是

    2lambda[eta-C_*b(2-eta)] >=lambda eta
              当 C_*b<=eta/4。

先固定 eta，再固定正宽度 b_eta，最后使
`CK<=lambda eta K^(4/3)/2`，得到 (18)。此处所需 C_*、C
在选择 b_eta 前已经统一，故没有缩小 collar 后反过来破坏余量的问题。
(19) 再由 (9)、(18) 得到；H²/trace 常数允许依赖固定 b_eta，
只在 sharp gap 完成后才出现。原报告关于抽象 g' 常数 C_0 的小记仍适用：
若把 C_0 当成另一个自由参数，H² 常数可写为 C_(eta,C_0)；实际固定平滑核
已控制 C_0。这是既有记号澄清，不是本次新增的数学缺口。

**native4a 接口与缩放：v2 §4。**

4a 的完整 statement 中 D 确实接受了
`W_action => (T)`，A 接受了 `(T) =>` 完整 matrix/trace/chi 极限；
不是只接受 action 几何。它的 W_action 正好要求每个固定 eta 的某个有限
多项式指数，所以 (A) 的统一 7/3 足够，且无需更强的点态 current 估计。

令 `u_j(y)=U_j(Ly)`，K=kL，则完整外域的入射仍是系数一的
`exp(iK d.y)`，材料到外域的法向不变，并且

    partial_nu_y u_j=L partial_nu_x U_j,
    K^(-1)partial_nu_y u_j=(L/K)q_j=q_j/k=w_j,
    ds_x=L ds_Y,       kappa_Y=rho_(K,j)^(-1),
    kappa_x=L^(-1)kappa_Y.

所以 (A) 的作用量正是 4a 的
`Gamma_(K,j)=lambda min_paths integral rho_(K,j)^(-2/3)ds_Y`，
没有多一个 L 或 k 因子。等价地，物理作用量满足
`k^(1/3) integral kappa_x^(2/3)ds_x
 =K^(1/3) integral kappa_Y^(2/3)ds_Y`。
`ell_j` 及 tightness cutoff `R/N` 也都是 rescaled arclength。

由原生定义还可直接核对矩阵归一化：

    P_j(sigma/L,a)/(k²L)
      =integral exp(2sigma a.Y_j)(a.n)
                    Q(w_j)Q(w_j)^T ds_Y.

这恰好是 4a 的 Pi_j，没有独立更换 Fock 常数、入射相位或源。
两条作用量路径、两壁及完整 current 均保持。
临界值也一致：`t_c(r_+)=lambda r_+^(-2/3)`。
`s_K R_(phi_K)B_+` 与 `R_(psi_K)B_-` 最终同属固定
`[1/2,2]` scale family，故常数对选定的整条 459d 序列一致。
序列先固定，之后才选择 compact I_0、eta 和尾参数；没有重新选序列。
§4 最后一段的 logarithmic-strip 解释不承担新的独立证明义务：
本次应用直接由上述原生陈述的 D/A 推出，不重审其已接受的条带证明。

**最小优选提交版本。** 推荐保留本次精确哈希的 **完整 v2 payload**：
以 §§1–3 证明新的实际上界 (A)，用 §4 的精确缩放和 accepted4a-D/A
得到 (B) 及其已有 consumer。前驱保留
`0cd40f0fda527b7d`、`51d952a7eaff5c6e`、`459d8bd60c5aab79`、
`4a6b18fc73ef4082`；外部输入保留其结构化 DLMF 条目。
无需带回 v1 的独立 consumer 全证明，也无需为本补记再造一个数学 v3。
没有发现必须先修复的新实质问题；上述 C_0 记号可作可选文字澄清。

本次只向此文件追加补记，未调用 native gate、数学 computation、
新 actor、物理构造或 GM/fact 写入。max2 的 M 验证优先级不变；
何时提交候选仍由 main 的实际单槽安排决定。本审读不授予或占用该槽。
