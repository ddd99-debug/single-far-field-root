# Pharos 三维反例构造线：非线性闭合审查

审查基准：GitHub 固定提交 `f98d9c50b974176790c5e2c12a69e437d8e35ade`。本报告是总控的独立数学审读与新路线推导，不是 Pharos 原生核验，不产生新的 accepted fact，不启动任何任务。

## 1. 核心判断

N48 是一份值得整包独立核验的完整一次强残差下降候选。我已完整读 S、P、RESULT、SELF_AUDIT 和自然报告，没有定位到其目标余核、真实外壁法导差或强观察域拼接的立即致命漏洞。它有实际内容：固定正 h 的完整物理算子、原单位平面波、同一场的源数据、两真实材料与完整远场均保留。不能因猜想仍开放而宣判它错误，也不能因原生前件 accepted 就把 N48 自动提升为已证。

但它没有证明原始好种子的误差真正变小。N48 先把原外体 B 改为平行外偏移 B_t，使残差从原种子的 O(e) 变为约 O(t)，并要求 e≪t。其严格下降按这个 O(t) 残差计价。把 B_t 单独退回 B 本来就能回到 O(e)。所以 N48 的一次物理下降是一个技术接口的完成，不是反例距离已经缩短的证据。

下一长期任务不能是“再做一次下降”“再补一个有限前向估计”，也不能把 fixed outer + 局部 annulus 无条件迭代。真正需要的是：对于当前实际残差，在真实允许的几何路径上，支付不能被简单外壁回退消去的误差，以及整个路径的控制、正则性和几何费用。现有结果尚未提供这个入口。

## 2. 实际阅读范围

下列为本人实际读过的正文，不把“文件已下载”当成读过：

| 对象 | 阅读范围 | 本报告使用的结论 |
|---|---|---|
| 最新 ON_TRACK_PROGRESS_20261022_1838.md | 全文 | 最新 accepted/author 分界、暂停前路线判断 |
| paused ROUTES.md | 顶部至约08:15沿革，含 N48、R18、R35、R36、R37、R19核心段 | 研究状态与既有止损 |
| N48 actual_step_n48/S.md | 全文199行 | 精确量词和 output norm |
| N48 actual_step_n48/P.md | 全文858行 | 目标、伴随、内外域、真实 mixed Taylor 与下降组装 |
| N48 RESULT.md、SELF_AUDIT.md、105705Z自然报告 | 全文 | 自审与未完成项 |
| 0344 fact | 全 statement；P§1–2 | 同体 seed、先 design 后 h、所有成本非统一 |
| 710 fact | 全 A–E statement，尤其 D | 单步下降与近球 exact endpoint 不能混同 |
| N37 91c179... | 全 statement；P§7–9 | native m_N、完整 observer、C^j成本与 normalized lower cost |
| R18 aa9b... | 全 statement；P§10–13 | 规定幅度、误差式、Gevrey增阶与 regraph |
| R35 edd0... | 全 statement | 独立 product 参数、同步调谐 C³ 的范围 |
| R36 C_RETUNED_SIGNED_PHASE | 全 S；P§6–9 | 额外六列漂移、构造成本下界、不能免费纯正负 |
| R37 C_FIXED_KNOBS_FORWARD | 全 S；P§4–5、§8–9 | 正 Gram 控制 varying real Schur、前向预算非目标逆 |
| A42 cb0e... | 自然报告全文；完整对象 S 的 relevant statements；P§7–8 | 真实未动 housing 迹障碍、固定预算正距离 |
| CDN primary book | 原作者 PDF Theorem2.7.1(i), (2.68)，Remark2.6.8及相邻证明 | N48 的局部解析正则性引用确有对应定理 |

未完整重审：R18 的全部局部 PDE/Faà di Bruno/40项 DtN 构造；N37 的全部修订伪微分计算；0344/be009 的全部窄管物理实现；R35 全 P；R36 附录；R37 前三节全部源估计。对这些前件保留仓库 accepted 或 author 的准确证据地位。本报告不声称重新证明全部68 facts。

CDN 主来源：
https://dauge.pages.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
访问到 hal-00453934 v2，2010-02-08，211页；Theorem2.7.1在PDF页103–106，常数连续依赖在Remark2.6.8。作者网站首次 costabel PDF超时，dauge同作者版本可读。没有把其 polygons/polyhedra paper 的另一命题代替本书变系数边界估计。

## 3. N48 真正支付了什么

### 3.1 余核与实际目标

N48 固定实际 D_h，完整外曲面 \(\Sigma_t\) 上：

\[
T=U_D|_{\Sigma_t},\qquad Q=\partial_N U_D,\qquad
q_o=\partial_NU_{B_t},
\]
\[
\lambda_t=i(Q-\Lambda_t^-T),\qquad
\ell_t(z)=\Re\int_{\Sigma_t}z\overline{\lambda_t}\,dS .
\]

完整物理通量给 \(\ell_t(T)=-\Pi\)，其中
\(\Pi=k\|F_{E_t^+T}\|_{L^2}^2/(16\pi^2)\)。
canonical scalar 采用
\[
\Delta=\Im(\overline Q\Lambda_t^-T),\quad
\sigma=\Pi\Delta/\int\Delta^2.
\]
因此 \(Z=R-E_t^+(Q\sigma)\) 的迹恰在实际 inner range 的闭包余核超平面中。

P§5 对 ordinary f 也限在同一 exposed annulus 的版本作了真实推导：伴随 conormal \(a_\lambda\) 满足
\(\Re(a_\lambda/q)=0\) 和 \(\Im(a_\lambda/q)=c\)，从同一片零 Cauchy 数据推出整个连通 shell 的 \(v_\lambda=icU_D\)。没有把“稠密”当作有价逆；它只是先得到一个成本可任意大的有限 smooth profile，再让 native step 极小。

### 3.2 q_o 与 Q 没有混同

真实外壁形导为 \(-E_t^+(q_o\sigma)\)。N48 明确保留
\[
M=E_t^+((Q-q_o)\sigma).
\]
外部参考常数先给 \(M=O(t^2)\)，独立 actual trace 给
\(\|R\|_{\rm out}\ge c_Lt\)。选择外偏移 t 小支付 \(M\le\|R\|/8\)。
它没有错误地说“θ更小便能把同阶相对误差支付掉”。

### 3.3 新实际外壁场的域确实另证

P§3 用完整 fixed-space weak inverse、只在壁附近解析的坐标映射、局部有限解析估计、复参数 holomorphy、Eulerian inverse charts 与重叠唯一性，证明新外体的真实 total field 继续到一个预先声明的正复 collar。它不是拿旧目标的延拓冒充新实际场的延拓。

CDN Theorem2.7.1 的引用内容与稿中有限解析估计相符；N48对小复系数族还自己核了椭圆性/Dirichlet covering、正常主系数、共同局部H²常数及解析 majorants。对一次冻结族，这个使用方式没有我目前定位到的明显不适用点。

### 3.4 真实 mixed terms 与 native step

inner graph 是同一图：
\[
\rho_N=t_NH_N+\tfrac12t_N^2G_N+\theta_N f,\qquad
\theta_N=m_N,\quad t_N=\sqrt{Nm_N}.
\]
全部 carriers 的 total compensator 保留。ordinary/carrier 的额外交叉项用同一完整非线性解算子的 Hessian 有界性支付。最终四项误差分别小于 \(\theta_N\|R\|/8\)。

这些证明只要求固定 D、h、profile 后的常数有限。没有最低可用 θ、没有任意指定 θ、没有跨状态价格。这正是该命题能够成立而远未闭合的原因。

## 4. 必须揭示：外偏移使下降任务变容易，但没有修好种子

令原始 seed 残差
\[
R_0=U_B-U_D=W-U_D,\qquad \|R_0\|_X\le C e.
\]
在兼容的共同 observer 上，外平行形变可展开为
\[
U_{B_t}-U_B=-tE_B^+(q_B)+O_X(t^2).
\]
所以 N48 的起点
\[
R_t=U_{B_t}-U_D=-tE_B^+(q_B)+R_0+O_X(t^2).
\]

其中 \(-E_B^+(q_B)\) 正是外壁常数速度的真实切向方向。N48 刻意保证 \(e\ll t\)，从而 \(\|R_t\|\asymp t\)。

因此：

1. 原 seed 的 O(e) 难误差被 O(t) 的可逆外壁偏移遮住。
2. N48 的 \(\theta\|R_t\|/2=O(\theta t)\) 容差可能比 \(\theta e\) 大得多。
3. \(\theta<1/4\) 时新残差还有 \((1-3\theta/2)c_Lt\) 的正下界。若 e/t 足够小，新 pair 反而比已经拥有的原 seed pair 误差大。
4. 这不否定 N48；它限制其作为长期路线证据的份量。

一个无除法诊断是
\[
J_B(T)=\Im(\overline{q_B}T).
\]
因 \(T=tq_B+O(e+t^2)\)，该相位量为 \(O(e+t^2)\)；人为首阶 t 被消掉。但此量只是诊断，不能当充分残差，也不能在 q_B 零点除以 q_B。

另可用真实外壁线性算子的有价逼近距离：
\(L_o b=-E_{B_t}^+(q_o b)\)，b为实允许控制。须明确控制范数/预算。对无界实控制取闭包的商范数可能退化，不可不加核对就作为内在距离。

## 5. 固定外壁的二阶通量投影：有用的代数，不是已闭合路线

对原 pair \((D,B)\)，若 \(\|R_0\|_X=e\) 小且强 norm 控制完整两侧 Cauchy 数据，则
\[
T=U_D|_{\partial B}=-R_0|_{\partial B},\quad
Q=q_B+\Lambda_B^+T,\quad
\lambda_D=i(Q-\Lambda_B^-T)=iq_B+O(e).
\]
取解析边界数据 \(\chi=iq_B\) 与完整外场 \(V_\chi=E_B^+\chi\)。只要完整延拓、深层观察面和当前强 norm 真正匹配，
\[
a_D=\ell_D(\chi)=\int|q_B|^2+O(e)>0,\quad
\alpha=\Pi/a_D=O(e^2),
\]
\[
Z=R_0-\alpha V_\chi,\qquad \ell_D(Z|_{\partial B})=0,\quad
\|Z-R_0\|_X=O(e^2).
\]

这是从现有精确通量和余核代数推导的路线观察，未提交原生核验。它说明小实际残差的唯一 scalar defect 是二阶曲率项；不能把一条余核误读为一阶不可达。

但它最多给一次近似径向修正，仍不提供有价目标逆。固定外壁、只动旧 exposed patch 的精确端点已有真实源支撑障碍；把它变成新的长期“fixed outer迭代”会重走已停路线。

如果继续允许外壁动，可直接使用真实敏感度
\[
a_o(x)=\Re\big(q_o(x)\overline{\lambda_D(x)}\big)
\]
构造 \(\sigma=\Pi a_o/\int a_o^2\)（若 \(a_o\not\equiv0\)），使目标用真实 q_o 而不是 Q。其真实非退化和价格 \(\Pi/\|a_o\|\) 都必须支付；不能从人为 t 的情形继承。这个分叉也不是新的已证定理。

## 6. A42 的真实阻碍，以及全壁控制还需面对的鲁棒版本

A42全文的承重部分不只是有限秩意见。它证明：

- \(W=U_B\) 真实解析继续到完整 \(\Gamma_C\) 邻域。
- \(g=W|_{\Gamma_C}\) 为连通解析环面上的非零解析函数。
- 非零性用薄层实际 Dirichlet 不等式
  \[
  \int_{B\setminus\bar C}|\nabla v|^2
  \ge(21/40)\pi^2\delta^{-2}\int|v|^2>k^2\int|v|^2
  \]
  支付。不是任意目标假设。
- 任意未动 housing 开片 J 上 \(g|_J\not\equiv0\)；支持于 P 的普通形导、六腔壁调谐形导及有限共振列在 J 的迹都是0。
- 所以完整场精确线性 matching 不可能；每个固定 C² 预算、允许全部共振列的近似也有严格正距离。
- 该正距离没有跨 design 统一率，不能扩大成任何 inner/outer control 不可能。

固定外 B 的非线性局部版本亦必须纳入反检验（这是本次新推论，尚非原生 fact）：

选 \(x_0\in J\) 使 \(W(x_0)\ne0\)。在 W 的真实延拓域中存在一个无零小球。若一个总的小全壁形变将对应 housing 片仍留在这个球，且其流体侧与外部在 W 的域内保持连通，则同远场会由 Rellich 和唯一继续迫使 \(U_{D'}=W\) 到这片。于是 \(0=U_{D'}=W\ne0\)，矛盾。

因此，允许 ordinary f 作用于完整 inner wall，确实去掉“J完全冻结”的障碍，但不会免费产生任意小总形变内的根。必须实际移动 housing 脱离这个无零区域，或真实改变外场/域。下一计划不得预设全部累计形变留在一个已经被无零球排除的邻域。

这里需要正面对照“所需至少多少几何移动”与“固定 h 的合法 reach/Taylor 球及全壁控制成本”，而不是只要求成本有限。固定设计的 reach 很小但正并不自动足够；它是允许球的充分半径，不能又错误宣称为所有可行大形变的绝对上界。可另建一个有支付的有限长几何走廊，但那是新增研究任务。

## 7. R18/R35/R36/R37 的准确消费者边界

### R18

实际新增是独立移动 Gevrey base/profile 球、every prescribed small ε、原双符号、整个强 observer 和实际 regraph。其误差：
\[
C_1\sqrt\lambda\,\epsilon^{-1/2}N^{1/2}e^{-cN^{1/s}}
+C_2\lambda/N+C_3\lambda^{3/2}\epsilon^{1/2}N^{13/2}.
\]
输出为 \(G^{s_+}\)，\(s_+>s\)，并有 \(\|\rho\|_{s_+,\rho_+}\lesssim\lambda\epsilon^\alpha\), \(\alpha<1/2\)。输出不在原 \(G^s\) 球。

正确的实际目标消费者应把 phase profile 写为 \(r=B(e)\widehat r\)，其中 \(\widehat r\) 在已付单位球，physical scale 取 \(\epsilon=\theta B(e)\)。为了残差误差 \(\le c\theta e\)，R18 的 normalized tolerance 必须取 \(\eta\le ce/B(e)\)。不能自由把 ε取得任意小后仍把修正幅度当 θe。

其 \(1/N\) 项强制 \(N\gtrsim B(e)/e\)。C^j 几何量典型为
\[
\sqrt{\theta B(e)}\,N^{j+1/2}
+\theta B(e)N^{j+4}.
\]
若能证明真实 residual family 的 \(B(e)/e\) 仅 polylog 增长，几何残差下降配合 polylog频率才出现一条可求和的希望。若只有一般 dense range 或很差的控制价，没有这种结论。这里不要求对所有外场有界逆，只要求当前实际 residual 的有价选择。

其显式阈值还含
\[
L_G\gtrsim (2B_0/(1/2-\alpha))^{s_+/(s_+-s)}.
\]
反复把 \(s_n\) 增大到有限上界、让 gap趋零，并不会自动构成 iteration；参数、宽度及此价格必须联立。若选择的真实门槛使 \(\sum\theta_n<\infty\)，即使每步正确，残差仍可能停在正值。不能仅写“缩小 ε 总能做”。

若改为完整 inner wall ordinary f，R18当前局部base球不直接覆盖这个族。可以尝试在固定正 h 上建立全壁有限半范数预算，或选择整套初始 routes/rounding/cutoffs 为明确 Gevrey 并重证全族 PDE 输入。必须先检查种子允许的几何选择与所有定量常数，不能复制 R18 标题当成全壁自映射。

### R35

R35 给一冻结 design、exposed支撑与真实六参数同步调谐的前向 C³。两个局部传输小因子抵消共振放大是实际进展。它不是目标逆，也不是任意完整壁 forcing 的统一完整逆。

### R36

真实 retuned phase 为
\[
\mathcal R_h(K)=\frac i4 E_h\!\left[\frac{\operatorname{div}(KJ_h)}{\bar q_h}\right]
-\frac14 V_hL_h^{-1}H_h(K).
\]
\(K^\pm=\lambda K_0\pm L_r\) 给共同漂移±响应。纯N37正负要额外 \(H_h(K^\pm)=0\)，现未证。其 lower cost 只否定该特定序列是 O(ε)几何逆，不否定所有控制。

### R37

fixed-original-knobs 作者稿利用完整正 Gram，
\(M(f)=A(f)-ik\widehat G(f)\)，允许 A(f)真实变化，得其3×3逆有统一界；全 source cancellation与负载/receiver/Gram导数保留。这条 fixed-knobs map 与 N37 更相容。它仍是 author、前向预算、原Y；没有高频全族费用、目标逆或反例端点。

对于固定正 h 的真正全壁控制路线，R35/R37的h一致性不是必须先追求的目标；完整fixedbody weak inverse已经给有限Taylor球。最昂贵和最决定性的不是再做一个前向估计，而是实际目标价与所需几何位移能否同付。

## 8. 一个最小而能决定路线生死的主命题

建议主命题不是“存在更小的一步”，而是以下具体非线性消费者：

> 在一个明确选定的原单位平面波、同一有限正 h seed和明确允许的完整几何路径族中，以原 seed的实际残差为起点，不借重新外偏移灌大误差，给一个可复用的真实残差净减半过程，并给其实际几何代价函数。证明这些代价能覆盖必需的 housing移动、又能在后续迭代中可求和；同时保持全部CB条件、完整物理场和一个可比较的正强域。若不可能，给这一实际族的成本或域障碍，不上升为一般CB不可能。

可审核的充分预算模板：

\[
e_{n+1}\le \tfrac12 e_n,\qquad
\|\Delta\Phi_n\|_{C^6}\le A e_n^\gamma,\quad \gamma>0,
\]
并对每个固定 j 给 \(\sum_n\|\Delta\Phi_n\|_{C^j}<\infty\)，且
\[
\sum_n(\text{真实域宽度损失})<\tau_0-\tau_\infty,\quad \tau_\infty>0.
\]
若 fixed outer支撑障碍已要求最小累计位移 \(d_{\rm min}>0\)，还必须证明所选可行路径的预算不是被放进 \(d_{\rm min}\) 以内的无根球。总预算“很小”本身不是成功标准。

若用非固定减半的微步，则至少需
\[
e_{n+1}\le (1-c\theta_n)e_n,\qquad \sum_n\theta_n=\infty
\]
以及独立的全几何可求和、宽度和source/topology控制。N48并未给第一条所需的 θ 下界；R18也未给下一实际输入的再入。

若用代价函数 \(\mathfrak c(e)\) 表示一次减半真实总费用，必须证明
\[
\sum_{n\ge0}\mathfrak c(2^{-n}e_0)<\infty
\]
且实际初始 seed自身满足可达性范围。抽象把 \(\mathfrak c\) 列作假设不能验收。

初始量词尤其禁止：
\[
\forall\varepsilon\ \exists(m,h):e_{m,h}<\varepsilon
\quad\not\Rightarrow\quad
\exists(m,h):e_{m,h}<r_{m,h}/C_{m,h}.
\]
后者才是某一实际种子进入自身可闭合预算的条件。0344/N48没有支付它。

## 9. 必须保留的反检验

1. **710 / c9b870 近球反检验。** 同样的 phase controls与局部下降可以存在于已有强解析近球全fiber唯一性的 observer周围。任何只用“dense+smallstep+smoothness”就得exactpair的抽象定理会错误覆盖它。
2. **A42 frozen housing反检验。** 只动局部P和腔壁而固定B的预算若声称收敛，必须解释未动J的非零实际迹；解释不了就是明确错用。
3. **鲁棒无零collar反检验。** fullwall可动也不能在足够小的fixedB邻域里变出根；应在计算预算前查该实际源几何障碍。
4. **退化Gevrey再入。** 输出 \(G^{s_+}\) 不能回填输入 \(G^s\)；无限次取更小幅度不能代替 \(\sum\theta=\infty\)。
5. **retuned map反检验。** R35的便宜预算不能与N37的未调谐纯phase直接组合；R36的六列漂移必须保留。
6. **新 design反检验。** 更细求积产生的更小 residual，不能同时继承旧设计控制常数、零点margin、reach或逆价。

## 10. 建议给总控的最终取舍

保留反例构造作为一个真正有物理输入的研究方向，但停止把模块新增和一次任意微小下降当作接近端点。优先做：

- N48一次整包核验，准确归档技术接口；不再围绕它制造更多单步变体。
- 先把原seed的实际误差、可由外壁回退消除的分量、真实非零housing迹与最低必要几何移动一起量化。
- 选定一种可接受的完整控制族：完整inner普通形变+局部phase，或真正joint outer/inner；固定正h、固定拓扑、固定原源，避免 retuned/unretuned混用。
- 直接攻击该族的实际 residual控制价、净减半与再入；成功或成本/域障碍都可作为决定性研究产出。
- 不再默认一个局部小形变球内存在精确根。这个假设正是现有证据没有给、且在若干明确类中已被反检验排除的内容。

当前最诚实的判断是：正面物理工具相当丰富，但“可以把原始难误差真正消掉并得到合法极限”的证据仍然缺失。真正的长期任务必须把这个单一承重问题置于中心，而不是再扩展外围工具库。

