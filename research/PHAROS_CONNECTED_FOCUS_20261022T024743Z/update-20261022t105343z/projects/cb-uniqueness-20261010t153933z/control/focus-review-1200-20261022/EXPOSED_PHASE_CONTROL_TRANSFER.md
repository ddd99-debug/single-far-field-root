**暴露壁面的相位控制入口：710 到同一环面种子的来源迁移**

2026-10-22；sub61；execution_backend: PHAROS；**ADVICE_ONLY / SOURCE_TRANSFER_PROBE**。
执行[指定有界任务](../../tasks/focus-review-1200-20261022/HELPER_EXPOSED_PHASE_CONTROL_TRANSFER.md)。本卡不是证明包、已验定理或 gate 请求。

**判断：710 不能原样移给当前冻结的三列种子，但有一个具体、有限参数的 proof probe：重用一个已有端口，把其微小行权重与完整被动归一化一起重调，在同一个最终 D 上制造暴露法导零点。** 不增加腔、模态或端口，不改变固定环面观察体、原单位平面波或完整误差范数。下面明确其独立源条件和必须新补的完整 q 比较；目前没有声称此迁移已完成，也没有获得费用或整壁闭合定理。

已完成的 L² 伴随选择、条件性固定 Gevrey 宽度及 N39/N40 组合费用失败保持原结论，本次不重做。N41 的新费用结论按其作者范围使用；其 whole 审查归 sub63。

**710 中究竟是什么迫使暴露零点出现。**

本次原生取得 accepted 710f3a7e2925744b 的完整 S/P，亲读 P §§1–5。该文用 g 表示原总场法导、q 表示伴随法导；本卡统一把原总场法导记为 q，不能混用。

710 的几何是 R=π/k 的单基态球腔、L=(π+1)/k 的球形外壳、一条正半径管道。V 是填实 B_L 在原 p 下的完整场，q_C=∂νV。原生 2c98210dc59fde04(1) 的实际源非平坦性供给一个外壁点 y，使

\[
 B_y=q_C(y)\ne0,\qquad a=d_\Gamma\arg q_C(y)\ne0.
\]

这两个条件涉及填实外壳的实际原载荷，不是腔本征函数。令 P_y 为完整外 Poisson 核，J=∫|P_y^\infty|²>0，先固定小物理长度 e>0，再设

\[
 a_e=-\frac1{2\pi e^3},\qquad
 z_e=\frac{B_y}{a_e-ikJ},\qquad
 W_e=V+z_eP_y .
 \tag{1}
\]

系数 z_e 是原载荷和辐射共同决定的。P §§2–4 在同一真实调谐根保留
\[
 t_h=h^3e^{-\mu/h},\quad
 Z_h=t_h^2A_e-ikG_h,\quad
 b_h=4\pi f_h(-d),\quad
 \Im Z_h=-k\|f_h\|_2^2,
\]
\[
 t_h^{-1}w_h^{\rm phys}\to mP_y,\quad
 t_h^{-1}b_h\to mB_y,\quad t_h^{-2}G_h\to m^2J,\quad
 A_e=m^2a_e,\quad m(t_h\alpha_h)\to z_e.
 \tag{2}
\]
完整补空间、原平面载荷、lift 的体源以及背景场均在证明中；并未自由指定一个复点源。标量实调谐参数承担的是 (1) 的负实主部，辐射虚部仍在分母。

完整球面核的外侧法导 K_y=∂νP_y 满足
\[
 K_y(x)=\frac1{2\pi|x-y|^3}+O(|x-y|^{-1}),\qquad
 \nabla_\Gamma O(|x-y|^{-1})=O(|x-y|^{-2}).
 \tag{3}
\]
奇性是实的；完整虚部是光滑辐射 Gram 核。球面 Laplace 核支付首项和符号，Helmholtz 与 Laplace 的局部 DtN 差为 −1 阶支付余项，不能丢去辐射后再宣称得到了实际 q。

在 X_e(z)=exp_y(ez) 上，710 P(5.3) 的完整缩放图为
\[
 \left(\Re\frac{q_C+z_eK_y}{B_y},
       e^{-1}\Im\frac{q_C+z_eK_y}{B_y}\right)\circ X_e
 \longrightarrow (1-|z|^{-3},\,a(z))
 \quad\text{于固定环带的 }C^1 .
 \tag{4}
\]
负实奇性抵消常数背景，非零相位梯度再切出两个简单零点。它不是“有共振便有零点”或“相位不恒定便有环流”的推论。最后用同一根上的实际孔口质量及有界总变差，直接在远离孔口的原球片取完整核的边界法导，得到实际 q_h 的 C¹ 收敛。e 先固定，h 后缩小；两零点距整个孔口／圆角有正余量。P(4.2)、P499–517 是这一步，不能用远处场收敛代替。

**当前三列种子改变了哪些输入。**

保持 [R2B32 S][RS] 的固定 B、C、δ、K、η、Y：
B 是 32/k–8/k 实心环面，C 是其薄内偏移 housing，
W 是实际 U_B 只穿过该完整薄层的延拓，V=U_C，g=W|Γ_C，
\[
 W=V+P_Cg,\quad
 f_1=\Re g,\quad f_2=\Im g,\quad f_3=\cos\varphi,\quad c_0=(1,i,0)^T .
\]
完整薄层非共振供给 f₁、f₂ 实独立；第三列保留原构造的实际旋转模态。它们不是三个自由物理入射。

[R2B32 P][RP] §§2–3、5、8 给出的有限数据是
\[
 H_j^m=\sum_{p=1}^m r_{pj}P_{y_p},\quad
 F^m=(H^m)^\infty,\quad G^m=(F^m)^*F^m,\quad
 b_j^m=4\pi(H_j^m)^\infty(-d),
\]
\[
 \rho_m=-\frac{\Im(c_0^*b^m)}{k\,c_0^*G^mc_0},\quad
 c^m=\rho_mc_0,\quad (A_m-ikG^m)c^m=b^m .
 \tag{5}
\]
每一行 r_p 都由真实内端方向 ξ_p=r_p/|r_p| 和正传输幅度
γℓ_p³exp(μβ_p) 实现；负分量由方向给出，不要求负管径。
六个实腔壁控制解完整 outgoing Schur 根。改变任何一行时，H、b、G、ρ、A 必须一起改变。

在 Γ_C 上避开全部端点，应该比较的完整外侧极限法导是
\[
 q_m^{\rm ext}(x)=q_C(x)+
      \rho_m\sum_p(r_{p1}+ir_{p2})K_{y_p}(x),\qquad
 q_C=\partial_\nu U_C,\quad K_y=\partial_{\nu_x}P_y .
 \tag{6}
\]
它不是 ∂νW：W 的 housing 迹是一般非零的光滑 g，而有限点孔口的迹在其它开片为零。小的 Y 误差位于固定观察 collar，不直接给 (6) 在 Γ_C 的法导误差。

| 710 的承重输入 | 当前来源实际支付的内容 | 不能自动迁移的部分 |
|---|---|---|
 实际非零相位梯度 B_y、a | 2c982 的完整实际单体结论适用于 U_C；R2B32 有全部其它孔口响应 | 选中端口附近的背景是 q_C 加其它所有 K 列，不能只用 q_C 的梯度 |
 独立负实标量 a_e | 三列实插值与完整 optical 重标度 (5) | 固定 H,b,G,c^m 后的剩余 A 自由度不改变 leading field；在 c^m=ρ(1,i,0) 坐标中，加 τe₃e₃ᵀ 仍杀掉 c^m，不能借它独立调 (6) |
 球面精确核 (3) | 固定环面的完整 P_C 已定义，710 P§5 给局部符号／辐射核方法 | 球面 O(r⁻¹) 余项不能原样复制到有曲率项的环面；须支付完整缩放 C¹ 估计 |
 同根实际外壁 q 收敛 | R2B32 P(7.5)、(8.6)–(8.8) 给完整孔口质量／TV、系数、背景 | 新暴露片上的边界 C¹ 核比较和缩放余量；P§9 只给埋藏球帽的 q 结论 |

因此只固定旧 m 然后 h→0，不会凭现有 S 得到新暴露零点；也不能把 710 的另一球壳体直接接在本 torus seed 后面。

**唯一建议的 proof probe：在现有行中做一次小的有符号重调。**

这是一项供 main 评估的 worker 问题，未指派、未启动。采用 R2B32 原量词：精度先给定，有限设计随后固定，h 最后选择。端口总数不增加，腔仍只有原 degree-one 球腔及其三维全核。具体检查顺序如下。

1. 在所选有限 quadrature 中选一个已有行 p₀，使其删除／替换造成的 Y 误差小于预留误差，并使余下三列的 Gram、两实相和 optical 正性仍有明确余量。原 P(3.1)–(3.2) 允许小总量行扰动；细网格中的一个小面积单元是具体候选，但须在这一次设计给出不等式。为写参考数据，把这一行暂置零，余下列记 H⁻。这只是有限设计中的参考系数，不声称零半径是一件合法障碍。

2. 用 H⁻ 的完整 b⁻、G⁻ 算出 ρ₀>0，保留
   \[
   \mathcal U_0=V+\rho_0H^-c_0,\qquad
   \beta_0(x)=\partial_\nu\mathcal U_0(x)
       =q_C(x)+\rho_0\sum_{p\ne p_0}(r_{p1}+ir_{p2})K_{y_p}(x).
   \tag{7}
   \]
   把同一个已有端口的外端点放在一个避开其它端点的 y；所需且唯一决定性的独立源条件是
   \[
   \boxed{\quad \beta_0(y)\ne0,\qquad
       \Im\!\left(\frac{d_\Gamma\beta_0(y)}{\beta_0(y)}\right)\ne0 .\quad}
   \tag{SC}
   \]
   同时固定其小圆盘、其它端点距离及有限 C² 背景界。这里的 β₀是全部其余端口加原单位 p 的完整响应，不能用孤立 housing、腔模或一个自由 Helmholtz 场替换。

3. 在同一位置 y，用两个实数行坐标 ζ=ζ₁+iζ₂ 替换该行的前两分量，可同时把第三分量设为零；原行的三个分量都计入改动预算。记
   \[
   H(\zeta)=H^-+P_y(\Re\zeta,\Im\zeta,0),\quad
   b(\zeta)=4\pi H(\zeta)^\infty(-d),\quad
   G(\zeta)=H(\zeta)^{\infty *}H(\zeta)^\infty,
   \]
   \[
   \rho(\zeta)=-\frac{\Im(c_0^*b(\zeta))}
                         {k\,c_0^*G(\zeta)c_0},\qquad
   \beta_\zeta(x)=q_C(x)+\rho(\zeta)
          \sum_{p\ne p_0}(r_{p1}+ir_{p2})K_{y_p}(x).
   \tag{8}
   \]
   要检查的有限反馈方程是
   \[
       \rho(\zeta)\zeta=-2\pi e^3\beta_\zeta(y),\qquad e>0 .
       \tag{9}
   \]
   e 在设计阶段固定且小于其它端点／patch 距离。正 Gram 和 ρ₀>0 使 (8) 在零附近光滑；(9) 有一个明确的二实变量小参数固定点候选，须给出其真实余量。不是假设完整控制 inverse。求得非零 ζ 后，用原 P(8.3) **重算** A(ζ)，再用原六实控制求同一 outgoing 根。不可固定旧 b、G 或 ρ 来解 (9)。

4. 接着在环面本身核对 710 的局部机制：对
   \[
       q_\zeta^{\rm ext}(x)=\beta_\zeta(x)+\rho(\zeta)\zeta K_y(x)
   \]
   证明以 βζ(y) 归一的 (4) 型缩放图，在两个小盘上 C¹ 接近
   \((1-|z|^{-3},\,d\arg\beta_\zeta(y)(z))\)。这一步须保留完整曲率低阶核及光滑辐射虚部。一个待核的充分 kernel 输入是实奇性首项 \(1/(2\pi\,{\rm dist}_\Gamma(x,y)^3)\)，实余项及其一阶导分别 \(O(r^{-2}),O(r^{-3})\)，虚部连同导数光滑；也可直接证明所需缩放界。**这是环面上的新证明义务，不是本卡引用到的既成估计。** (9) 使奇性系数相对 βζ(y) 为负实数，因此允许比球面更大的实曲率修正；应实际检查其缩放误差，不能只画相消图。

5. 固定所有上述数据后，由同一新设计、同一 Schur 根的全部 aperture measures，直接比较原 Γ_C 暴露片的完整 q_h 与 \(q_\zeta^{\rm ext}\)。所需检验是缩放图中的完整 C¹ 误差小于其简单零点余量，同时整个孔口／圆角远小于 e。R2B32 P(7.5) 和背景 P(5.4) 提供源材料，710 P(4.1)–(4.2) 提供比较方法；此处必须重新落在环面完整核及同一 D_h 上。不能从腔内的 t_h q_h 渐近取代这项检查。

这五步是同一个来源迁移探针的组成部分，不是五条并行路线。最终只在全部同设计条件成立时，才可声称同一个新 D_h 同时具有小完整残差和暴露横截零点。若坚持完全不动某个已冻结的 m、行或端点，(SC) 与 (9) 没有被现有结论自动满足。

**为何 (SC) 是可以实查的独立输入。**

它完全由已选 housing、原 p 和剩余有限完整 Poisson 列决定，在 e 和 h 之前提出；不是把待求零点、目标残差或最优控制费用重新命名。建议 worker 定向复用 2c982 P§1 的“单一原平面在无穷远不能常相”及开片 Cauchy 唯一延拓机制：\(\mathcal U_0=p+\text{outgoing}\) 在连接的 G_C 内齐次，在任何避开有限端点的壁片上迹为零。若该片的非零 β₀具有常相，则相应实分量具有零 Cauchy 数据，和原 p 的远处行为冲突。

这给出了查证 (SC) 的具体来源路径。**2c982 的原陈述要求合法完整场的壁面正则性；(7) 含边界点源，不能把它直接当该定理的实例。** 所需推广只在避开点源的开片使用 Cauchy 唯一延拓和连接的实际 G_C，不要求穿越任何源点；这项精确适用性仍交 worker 证明。本 helper 没有把它登记为新物理结论。选择 y 的开条件还应与有限个内端方向冲突、原保护片和实际路径 clearance 同时核对。

相较原 710，(9) 也不是删去了其辐射分母：新的多端口 optical 重标度 (8) 和随后实插值一起承担全局能量约束。所有辐射交叉项、完整 load 和第三列仍在。任意自行加入复源而不同时重算这些量，就不是这个 probe。

**同一精度、间隙和费用账。**

给定所需 ε_res，先在原 Y 中给原 quadrature、已有行替换、optical 改动各留严格余量。有限数据的连续性仅可在正 Gram 与 ρ 余量下使用。建议 worker 实际输出
\[
 Q_{\rm new}=\|H(\zeta)\rho(\zeta)c_0-P_Cg\|_Y
       <\varepsilon_{\rm res}/2 ,
 \tag{10}
\]
其中旧行搬动／删除和新行的全部三列变化均已包含。原 K_{Y,0} 与 (8.1)–(8.4) 是可用的正向预算来源；不能以“零点局部所以全场不变”代替 (10)。若已有行无法在该误差余量内调整，本探针就在该有限设计失败，不能以增加 phase port 作为本卡的修补。

随后冻结 m、y、ζ、e、全部路线、β_p、A、控制支撑和零点余量，最后选同一个正 h，要求
\[
 E_{\rm new}(h)<\varepsilon_{\rm res}/2,\qquad
 \|\mathcal F_h-\mathcal F_{\rm lim}\|_{C^1}
             <\text{已固定的横截余量},
 \quad h<h_{\rm geo,new},
 \tag{11}
\]
并保留孔口大小、各实际零点盘及环带避零条件。这里 \(\mathcal F\) 是 (4) 型、包括第二行 e⁻¹ 的完整缩放图。固定几何下的收敛只有在这些相同参数的阈值都满足时才有用。

B、C、δ、整个观察 K 和 η 保持原数据；gap 至少 δ。原通道半径 ≥c_new h/k、完整 reach ≥c_new h²/k 的量词须重新随所选有限路线记录。ζ 很小会使管道参数 β_p 含很大的负对数；它是有限设计常数，必须收紧 h 阈值，不能称其统一有界。y 的源相位梯度、e、环带大小、完整核范数和安全半径也没有跨 m 或 ε_res 的统一下界／上界。

若探针成功，新的 annular q_h 在固定暴露片的尺度来自 (6)–(11)，不含埋藏帽的必然 t_h⁻¹ 大法导。控制支持位于 housing 外的真实完整流体层，所产生的外场有直接的 housing Poisson 通道。N41 的“仅埋藏帽 r、扣除三 actual lift columns 后剩余 O(t_h²)”论证不能自动套给这个新支持。这是其潜在价值，**不是已证暴露控制便宜**：完整响应、实际目标在新列像之外的余量、标量修正及非线性余项仍要另行估计。尤其没有得到 residual/reach、可累计费用或同尺度迭代证书。

本次没有用 \(\|\rho_N\|/\varepsilon_N\) 的旧发散结论去否定新支持，也没有把改变支持当成消灭 N37 的归一化成本。accepted N37 仍只给每固定真实体、固定 profile 的双符号完整响应；A36 仍只给其指定扩大控制像的 closure／flux。n42 的全部外观察实速度、r2b33 的 scalar 价格、r2a16 的 moving Gevrey 输入均不在本 probe 内。

**既有来源支付了什么，新增的是什么。**

| 来源及现有状态 | 本卡保留／实际使用 | 本卡未升级的部分 |
|---|---|---|
 accepted 710f3a7e2925744b，B/E；P§§1–5 | 原单位 p 下单端口完整响应、真实负实调谐、球面核、相位梯度与实际暴露零点、同根 q 比较方法 | 固定 torus／三列的暴露零点未由其陈述覆盖；有限残差下降不等于终点 |
 accepted 2c98210dc59fde04(1)；P§1 | 实际源非平坦性；局部 Cauchy／原 p 远处矛盾的来源 | (7) 的边界点源对象需准确局部推广；不直接继承原整壁常数 |
 R2B32 a57548fcb044f7fd，作者源，既有 a41 whole gate 范围 | 实际 target／housing；三实 profile、完整 b/G、六控制实根；物理行实现、质量与 TV、同体 buried q 和原误差量词 | 新行反馈 (9)、曲环面 scaled kernel、暴露完整 q 余量，以及同一新设计的 (10)–(11) 均须新付；本卡不代替其整包 gate |
 accepted A36 3079f11ab880c409 | 任意全内壁实 h、局部零均值 r 的指定扩大像及完整 flux 约束 | 不给 r 的真实控制来源、定量逆或成本 |
 accepted N37 91c17995419db195 | 任一满足其前件的固定实际横截 q 零点周围环带；双符号完整归一响应 | 不限定只准用 buried cap；但不供应新 q 零点、移动体统一界或廉价响应 |
 [C127 原来源卡][C127] | 固定体／固定 profile 的完整补偿、原 load、整 collar 与 FF4、成本限制；原 candidate002 两份初审和两份增补各自范围保持 | 不重审历史；其单相位机制不直接证明 (SC)、多端口同设计零点或全壁 inverse |
 [R019 实际远壁来源卡][R019card] | C093—C095 同一原 p 的完整有限远照射、全部共同源反馈与 joint degree；准确原审信用保持 | 原轴对称远壁没有二维横截零点入口，子午实际相位仍未知。不是本 probe 的正相位证书，也不从 handle 拓扑推出周期 |
 N41 063449 自然报告，AUTHOR_UNVERIFIED | 固定 m、埋藏帽 r 的完整三列之外实际尾和 t_h² 必要费用；保持其假设与投影对象 | 未审其全 proof，不宣布成本定理已验，不推广至 exposed r／全 h／外 σ |

没有找到已付的“暴露 handle 非零相位周期”替代证书。相位局部非平坦和有柄均不保证所需周期或正平衡环流，本卡不以 R019 的 UNKNOWN 充当正面输入。唯一推荐仍是上述已有行重调的暴露简单零点 probe。

**本人实际阅读账；不转授他人的全文信用。**

所有路径相对本项目根。原生 S/P 行号按本次 fact_get 返回字符串分行；本地行号按所列文件。

| 来源 | 本次亲读范围／边界 |
|---|---|
 本 TASK；PROBLEM.md | 全11／74行。TASK SHA256：d8b9e147aa52cf1847a044f5bad1e748683c754012b8e67d39e13f3b768b8814。PROBLEM 再次全文补读。 |
 GUIDANCE.md；OPERATOR.md | GUIDANCE 分段读齐当前267行版本，包含06:50接续与 Do not cite；初次大显示截断后按1–65、66–109、110–158、159–175、176–220、221–267补读。OPERATOR 只登记已显示的当前方向／语言偏好，不认全部339行长历史逐段读齐。 |
 native 710 | 完整 S 284行；P **1–518**，即完整§§1–5：全补、原load、同根全模传输、完整外壁 q、两 scaled zeros。P519–839 的下降消费者未重读、未用作新推理。初次大返回截断，后从已取原生正文分段读取所列 proof 范围。 |
 native 2c982 | 完整返回 S；P **1–170**，本卡实际使用§1之1–74。没有声称读齐全部658行证明或新核其有限阶边界论证。 |
 native N37；A36 | 91c179 的完整 S141行；3079 的 S1–150，覆盖实际空间、全h、transpose、annihilator和closure。未重读二者 proof。原生返回的冻结 AUTHOR 页眉不撤销 fact_id 的 accepted 状态。 |
 R2B32 S／P | S全168行；P **1–527、780–1096**，包括完整外 housing、三profile、有限geometry／Schur、原load、质量传输结尾、完整§8–9。未读P528–779 的整 receiver/cell 证明，不记 whole-proof 独立审查。 |
 R2B32 SOURCE_READINGS／自然报告 | SOURCE_READINGS全164行；worker_report/stage11r2b/20261022T055648Z.md 全文。其 n35/n36/Morrey 原件阅读不转授本人；没有新读 RESULT／SELF_AUDIT。 |
 N41自然报告 | worker_report/stage11n/20261022T063449Z.md 全文，完整受限消费者／实际tail／费用与量词。没有读其 S/P/SELF_AUDIT，未重复 sub63 whole 任务。 |
 前卡 ADJOINT_RANGE_GEVREY_SELECTION.md | 全298行重取，保留其正面 L²、条件性 Gevrey 和费用失败；本轮未重做其中谱论／传播推导。 |
 C127_COST_SOURCE_CARD.md | 全163行；初次显示被截的原路径／版本段另补1–45。原 P／四份原审本轮未重读，既有 sub61 原卡记录保持，不增加本轮原件阅读信用。 |
 RETHLAS_REMOTE_PHASE_CONTROL_TRANSFER.md | 全139行。R019原P／两原审本轮未重读，原卡作者的具体范围不转授。C093_C095_POSITIVE_REUSE.md 另作定位／部分显示，合并输出截断，**不记全卡新增阅读**。 |

R2B32 本次 S SHA256：
9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a；
P SHA256：
dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838。
这是版本核对，不是新的正确性证明。开始的一次带 project 的 fact_search 返回工具错误；随后按确切 fact_id 的 fact_get 成功，未据失败搜索推断资料不存在。没有所需缺失文献引起的额外 primary search；本卡把尚未证明的曲面迁移清楚留给 probe。

唯一研究写入为本文件。无新 actor、proof packet／gate、数学计算、worker 私有记忆读取、GM／fact graph／根策略／Goal／模型账户／二维变更、发布／外发消息或自主后继。原始小残差、费用及整零壁问题仍开放。

[RS]: ../../workers/stage11r2b/results/launch-20261022/C_SAME_BODY_TOROIDAL_SEED/S.md
[RP]: ../../workers/stage11r2b/results/launch-20261022/C_SAME_BODY_TOROIDAL_SEED/P.md
[C127]: C127_COST_SOURCE_CARD.md
[R019card]: RETHLAS_REMOTE_PHASE_CONTROL_TRANSFER.md
