W3 来源摘要与依赖边界；helper1；2026-10-24。**本报告是 UNVERIFIED 阅读建议，不是新证明、独立审查或原生事实。**

结论：W3 已在同一实际 D0 上支付保守安全环境、残差齐次载波、完整有限实现及任意指定有限阶小费用下的正步。它没有证明实际 quarter-target 控制可在全部可用预算内达到权重一，也没有给出实际普通控制方向上足以支付单位权重余项的曲率改进。P5 的残差地板只排除事先缩小的运动预算类；不能把该小帽当作全部安全预算。建议由工人针对完整正演逆的**实际方向作用**做一个有界探针，而不要再证明小正步或延长 P5 调度。

以下行号均为冻结文件的一基物理行号。简写：

| 简写 | 原文 |
|---|---|
| A | [author001 PROOF](/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024/materials/history/W3/files/math/frozen_001/author_001/PROOF.md) |
| W | [PARAMETER_WINDOW](/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024/materials/history/W3/files/math/frozen_001/author_001/PARAMETER_WINDOW.md) |
| S | [STATE_PRICE_TABLE](/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024/materials/history/W3/files/math/frozen_001/author_001/STATE_PRICE_TABLE.md) |
| E | [ENTRY_AND_CUMULATIVE_BUDGET](/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024/materials/history/W3/files/math/frozen_001/author_001/ENTRY_AND_CUMULATIVE_BUDGET.md) |
| B | [author002 PROOF](/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024/materials/history/W3/files/math/frozen_001/author_002/PROOF.md) |

**证据绑定。** 七个固定 SHA-256 全部通过；另直接从 INPUT_INDEX 提取的全部 19 个文件校验也通过。W3 数学提交为 `bc5a47508897c68d64dc753f9e2de093edb02d4e`，终场索引引用该数学提交并保留自身终场提交 `19224315feb51d6b204955bed550b5f1e1ff8461` 的独立身份。这里只核对本项目已取得的字节，没有重新远程取回。冻结声明 L3–25、公开审查 JSON 的 summary 全文、协调 RESULT L25–33 与两个 INDEX 一致：公开 `correct` 仅覆盖相对明示历史前件的 P1–P5 和条件诊断；没有重新认证全部 W1 源/六根，没有有限减半、W3 A–D 或一般 CB 闭合。**历史 native registration 仍为 BLOCKED，未尝试登记或重放。** 冻结作者文件中较早的“unreviewed”是其作者时间点状态；不能据此抹掉后来限定范围的公开审查，也不能把该审查升级为原生接受。

**紧凑依赖图。** 这些历史 ID 是来源标识，不能当作本项目新接受的 fact_id。

| 来源接口 → W3 使用处 | 承重内容 | 必须保留的界限 |
|---|---|---|
| W1 源/六根与 W2 限定有限定理 → A §0、§1、(2.2) | 唯一实际 D0、严格余量、e0>0；旧控制响应进入新的 L0 | n,h,B,k,d、单位入射固定；D0 不是 W1 状态或 P2 极限；源存在性仍继承 |
| 9c 完整弱逆/核/正则性 + ac6 资格/变分 + affc q 图册 → A §1、§5 | 分别构造 outgoing45/incoming56；完整流体、核、图球、法向/面积/流费用 | 不能把两个半径的逆互相替代；C6 安全不提供全阶统一价格 |
| W1/a29 光学与 H4 实对偶测试 → A §§2–3、§10 | 物理零均值、有限走廊、Hölder 可控性、平滑化价格 | 传播指数和微观 q/密度倒数价格保留；“有限”不等于“足够便宜” |
| repaired N37 91c + Grubb/Taylor 限定演算 → A §§4–6 | 正锥、真实齐次化、全 DtN、交叉载波、C8 测试与有限阶泄漏 | 不输入共振单层逆；外部原文依赖不因本摘要得到新验证 |
| 原完整源 + 已实现 W2 选择器 + A → B §§1–3 | 旧增量的四个负幂、Y2 源传递、B2,0 与首次减半前缀界 | 旧 N* 压低旧响应乘旧推进，不支付新的 quarter-target 控制 |
| A 安全轨道 + B 完整前向导数 → B §§5–6 / P5 | 指定小费用类的真实残差地板 | 只排除该类，不排除更大合法预算或更精确的路径安全证明 |

原作者直接阅读范围与本 helper 的直接阅读分开列于 [READING.md](/home/ddd/src/Pharos/runtime/projects/cb-w4-halving-20261024/subagents/sub1/READING.md)。没有以读完依赖清单冒充读完其原文。

**已付安全预算及其未付比较。** A §1.1 L21–38 分别支付 M45、M56，选 b_safe 使

```text
||Db|| ≤ 1/16,
M45 c45 b_safe ≤ 1/4,  M56 c56 b_safe ≤ 1/4.
```

还须按实际 gap、reach、通道、保护集、q 零/支撑余量和传播走廊收缩；两逆在该环境中 ≤4M_a/3。A §1.2 L48–66 给 Cq 控制与

```text
||q_b∘Phi − q0||C1 ≤ Cq ||b||C6,
reach(Phi Gamma0) ≥ r0(1−d1)^2/(1+d1+r0 d2),
d1=||Db||, d2=||D²b||, d1≤1/16, r0 d2≤1/16.
```

费用不是无关图范数的和。A §1.3 L70–87 定义固定物理 R³ 中

```text
c_(i,m)=∫||v_(i,u)||Cm du,
D^m Phi' = Dv(Phi)D^m Phi
           + Σ_(|pi|≥2) D^|pi|v(Phi)[D^|Q1|Phi,...].
```

有限阶六次流/逆递推给出正的 b_flow，使足够小且小于其严格阈值的累计 C6 费用保持 `||Phi−I||C6<b_safe`。这是由前向数据定义的保守安全输入，未数值求值，也未证明最大。图阈值 eta_m 还需经过当前延拓、逆、复合常数 D_m 换算；`eta6 ≠ b_flow`。更高核/图册阶数要另外支付（A L56、80、87；W L28；S L37）。

P2 选择 `b_n=b_flow 2^(−n−3)`，总额仅 `b_flow/4`（E L15–24）。P5 又在新路径前选

```text
M_amb=2 Cobs,X Pload K_safe² L_A,
e_low=q*(47/64)(1−eta/16)s²ell ≤ e0,
b=min{b_flow, e_low/max(1,M_amb)},  b_n=b 2^(−n−3).
```

于是实际总 C1 费用 ≤b/4，整个路径及极限 `e≥3e0/4`（B (22)–(24), L211–243）。它没有回改 P2 的旧前缀。另有真正必要条件

```text
||R_end−R_start||X ≤ M_amb d1,
任何该环境内的减半路径：d1 ≥ e_start/(2 M_amb).
```

该必要旅行量和全部可用 b_flow/更精确安全证书之间尚无决定性比较（A (9.2), L355–360；E L58–62）。

**标量法向与物理面积运输。** A (1.4), L50–56 和 S L14–18 的精确公式为

```text
F=D Phi, j=det F, a=|F^(−T)nu0|,
nu_b∘Phi=F^(−T)nu0/a,
q_b∘Phi=a ∂nu0 u_b,     u_b=U_(Phi D0)∘Phi,
J_surf=j a,             Phi* dS_b=J_surf dS0.
```

这里是新场 u_b 的导数，不能替成 `a q0`，也不能把 `J_surf` 填进 scalar conormal 公式。A (7.3)–(7.4), L299–310 已付

```text
phi_Phi∘Phi=phi,  r_Phi∘Phi=r/J_surf,
||K_(Phi D)(phi_Phi,r_Phi)−K_D(phi,r)||Y
    ≤ C_K ||Phi−I||C6 ||(phi,r)||H4.
```

该 r 的运输严格保持物理零均值。对从 D0 复用控制的第 i 个状态，Phi_i 和 J_surf,i 必须是**累计映射**及其相对 dS0 的面积因子，q_i、E_i、DtN_i 都是当前真实对象。S L39 明确可取

```text
C_K=Cobs(C_E L_f+L_E B_f),  C_E=C_lift(1+K Aext),
L_E≤C_lift[K² c_A Aext+K c_Aext]
```

（含固定范数换算）；B_f,L_f 来自 H4→H1/2 的完整 datum `q_new phi+i r/(4J conj(q_new))`。这付的是比较常数，未付“运输缺陷足够小”。B (19)–(21), L190–205 的固定 quarter-target 条件仍是

```text
Σ a_i=1,
||Σ a_i(K_i−K0)||Y ≤ e0/128,
Σ||E_i||Y ≤ e0/128,
以及全部实际路径和费用。
```

粗充分运输式是 `C_K H0 sup_i||Phi_i−I||C6≤e0/128`，H0=||(phi0,r0)||H4。加初始控制误差 ≤3e0/128 后给 `e_M≤37e0/128`；W4 固定任务同时记下下界 `27e0/128`。这些是条件合成，尚无实际单位权重前缀。运输控制不自动成为当前新目标的 W1 准确控制。

**价格与方向曲率究竟支付到哪。** A (3.3), L146–167 付一个实光滑对及

```text
Bhat=(C_Q LZ)^(1/beta)128^(1/beta−1),
sigma=min{sigma0,1/(128 Csm Bhat)},
||(phi,r)||H4/e ≤ Cmol4 Bhat,
P_m=(||phi||Cm+||r||Cm)/e ≤ Cmol,m Bhat sigma^(−m−1),
||K(phi,r)||Y/e ≤ F4 Cmol4 Bhat.
```

物理平滑化是 `r_sigma=m^−1[rho_sigma*(m r)]`。H4 已可供 C1/C2 的较便宜价格及完整强响应使用；不能免费升级为 C6。A (5.1), L210–215 使用完整解析图球上的**全局**曲率常数

```text
K0=2M45,
M2=Cobs Pload(2K0³L1²+K0²L2),
M3=Cobs Pload(6K0⁴L1³+6K0³L1L2+K0²L3).
```

此处 K0 是逆上界，别与上文 K0=控制响应混淆。没有对实际 phi0 方向证明更小的 Hessian 作用，也没有证明有利符号。A (7.2), L291–297 保留 `(R/e,K/e)_Y` 的精确相关恒等式，但 X 精度不控制其符号；FAILED_PATHS L18–33 已明确这一点。

直接阅读 W2 PROOF §1 L104–115 可定位尚未被实际方向估计充分利用的接口：`S=A^−1` 满足

```text
D²S[h,g]=S DA[h] S DA[g] S
        +S DA[g] S DA[h] S−S D²A[h,g] S.
```

W3 的 M2 将这些完整乘积拆成范数乘积。其方向上的消抵/加载相关性仍是候选，不是已付新估计；冻结载波的相位二阶消抵本身则已经在 A (5.2) 使用，不能再算新机制。

B (8), L80–84 与 (15a), L160–164 已付 `||R0||Y2/e0≤B2,0`，以及首次减半前 `L2(D)≤2[B2,0+M_amb,2 d/e0]`。第一有限块因此不必先解决无限观察空间层级；该式仍不支付高阶图册/核价格。quarter-target 的具体证书是 B (15)–(16), L152–171：

```text
Bhat_q=[C_Q2(B2,0+||V||Y2/(4v)+3gamma e0 C_W2/m_B)]^(1/beta2)
          ·128^(1/beta2−1),
P_m^cert=Cmol,m Bhat_q max{sigma0^(−m−1),(128 Csm Bhat_q)^(m+1)},
未付：e0 P6^cert≤eta6/3,
      (M2,0/2)e0(P1^cert)²≤1/1024.
```

最后两行是单图单位权重方案的保守充分测试；实际 phi 可便宜得多。没有证明其反向不等式。旧 N* 的抑制不能移乘到这些新价格上（B L179–186）。

**完整有限实现及联合窗口。** A §§4–5 的已付机制为：先在 r/e 上造带正余量的锥，再整体乘 e，得到 `h_N=sqrt(e) hbar_N, g_N=e gbar_N`。`gbar_N=H hbar_N²+2hbar_N Re[Lambda_D(q hbar_N)/q]` 保留全部交叉载波和同一个完整 DtN；r=0 则只走普通分支。

A (5.2), L217–224 的带符号完整响应是

```text
||Wbar_N||Y≤C_leak,L N^(−L),
||N Zbar_N+(i/2)Obs E_D(rbar/conj(q))||Y≤Cosc/N,
Zbar_N=DO(0)gbar_N+D²O(0)[hbar_N,hbar_N].
```

对 r≠0，A (5.3)–(5.4), L226–252 给

```text
tau=delta²/(eN),
rho=delta hbar_N+(delta²/2)gbar_N+(delta²/N)phibar,
G_m=A_h,m delta N^m+(A_g,m/2)delta²N^(m+3)+(delta²/N)P_m,
O(rho)=−tau K(phi,r)+E,
||E||Y/(tau e) ≤ C_leak,L N^(1−L)/delta+Cosc/(2N)+Cnl delta N^6
 +M2 P1[A_h,1 delta N+(A_g,1/2)delta²N^4+delta²P1/(2N)],
Cnl=M2(A_h,1 A_g,1/2+A_g,1²/8)+(M3/6)(A_h,1+A_g,1/2)^3.
```

需 `delta N³≤1`、所有直线/混合段在完整解析球、所有实际有限阶常数先付。路径 `rho(u)=u delta hbar+u²delta²gbar/2+u²tau e phibar` 的误差是**绝对统一界**，不能除以 u²；路径导数积分 ≤2G_m。

上式 O 是 U_D 的增量，因此残差递推中的误差取 −E，范数账本不变。r=0 时 A L276 用 `rho=tau phi`，另付 `tau≤tau_cap`、`tau e P_s≤图预算` 和 `(M2/2)tau e P1²≤1/128`，无需 N 或 delta。

A (6.1)–(6.3), L256–278 / W I 支付任意预定 s≥6 小费用下的正步：取 p=s+1、L=p+2、a=1/2，`delta=a N^(−p)`，

```text
C_err=C_leak,L/a+Cosc/2+Cnl a
       +M2 P1(A_h,1 a+A_g,1 a²/2+a²P1/2),
C_geo,m=A_h,m a+(A_g,m/2)a²+a²P_m,
N=1+ceil max{N0,1,128C_err,max_(m≤s)C_geo,m/eta_m,
             [a²/(e tau_cap)]^(1/(2p+1))},
tau=a²/(e N^(2p+1)),
(1−49tau/32)e≤e_new≤(1−15tau/32)e, 0<tau≤1/4.
```

这证明有限正步而非有用推进下界。固定推进 t>0 时，x=t e、delta=sqrt(xN)，W II L32–58 的完整充分测试（epsilon=1/1024）是

```text
N_min=max{N0,1,Cosc/(2epsilon),
          [C_leak,L/(epsilon sqrt(x))]^(1/(L−1/2))},
N_max=min{
 [epsilon/(Cnl sqrt(x))]^(2/13),
 [epsilon/(M2 P1 A_h,1 sqrt(x))]^(2/3),
 [2epsilon/(M2 P1 A_g,1 x)]^(1/5), x^(−1/7),
 [eta_m/(3A_h,m sqrt(x))]^(1/(m+1/2)) (0≤m≤s),
 [2eta_m/(3A_g,m x)]^(1/(m+4)) (0≤m≤s)},
(M2/2)xP1²≤epsilon, xP_m≤eta_m/3,
ceil(N_min)≤floor(N_max).
```

零项不产生限制；保留原主路径资格时另须 t≤tau_cap。t=1 quarter-target 的合法几何/端点估计不自动支付全部沿途 ac6 辅助资格（W III L62–66）。这些须按真实消费的引理分别检查。单图窗口若支付给 `[7e/32,9e/32]`，而非多步运输的 `[27e0/128,37e0/128]`。

W IV L70–83 的每单位推进图费用证书为

```text
G_m/tau=e A_h,m N^(m+1)/delta+(e A_g,m/2)N^(m+4)+eP_m,
```

之后还要乘实际 ambient 转换。固定 e0 运输时用 a_i、e0 归一化（B (21)）；不能套用每步 e_i 半目标的 tau_i 递推。细分可降低普通二次余项，却不自动降低累计普通费用，振荡项的此上界反而随 delta 缩小而增加；上界不能当必要下界。主规则的有限减半充分累计量仍为 `(32/15)log2`，必要量为 `(79/196)log2`（E L34–54），均未与实际允许费用同时实现。

**一个具体工人探针（建议，未执行、未证明）。** 固定实际 D0 的 quarter-target 控制见证，分别记录 `||phi0||C6`、H4→C1 价格和 r0 的载波价格。利用完整拉回弱算子及不变单位入射 load，在实际合法图段上估计

```text
T S_t [2 A'_t[phi0] S_t A'_t[phi0]−A''_t[phi0,phi0]] S_t load
```

的 Y 范数；T 是完整观察算子，不先拆成 `Cobs Pload K^3 L1²`。若普通单位段合法，目标是建设性支付

```text
(1/e0)∫_0^1(1−t)||D²O(t phi0)[phi0,phi0]||Y dt ≤1/1024,
```

或给能进入完整混合余项账本的更好有限区间证书。要先列出该区间的实际图球/ambient 合法性；r0≠0 时还必须保留相应普通—振荡混合段，不能凭普通方向一项宣称全实现完成。只允许同一 D0、完整所有模式/隐藏流体和当前真实载荷；不得通过重选 n,h、换控制实例或“最便宜成功控制”循环定义价格。返回新的可代入方向估计及其实际费用比较，或准确指出第一条缺失的来源关系。仅再次给旧 M2 上界不算新承重估计。

该探针利用冻结文本已提供、尚未给出实际小价格的方向乘积接口。H4 低阶节省、完整相位消抵、第一块 B2 前缀界及密度正确运输是可复用的已知机制，应带入探针，不应另作“新成果”。全部指定 W3 阅读完成；W1/W2 余部、五份历史原证明和原始外部 PDF 仍按 READING 游标保留。未开展数学计算、派发、事实提交或独立审查；至此本有界 helper 任务结束。
