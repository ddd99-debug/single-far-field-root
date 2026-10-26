# W7：同一冻结实例上的实际 +Q 领圈修正、完整响应与第二减半

建议阶段：PHAROS_CB_W7_ACTUAL_PLUS_Q_COLLAR_001
建议独立项目：cb-w7-plus-q-20261026
后端决定：Pharos；一个聚焦的持续研究阶段。
日期：2026-10-26（Asia/Shanghai）。
文档性质：下一阶段任务合同，不是数学事实或启动回执。

本提示词只有在用户交给本地协调器并要求执行后才启动本阶段。保存、阅读或评估本文件不构成执行。此前 W5、W6 和其他三维/二维 Goal 保持暂停；不恢复旧 Goal，不开启全局 watch，不自动启动 W8。

## 0. 唯一承重目标与阶段边界

从同一实际 D_in=D_src(3/5)、当前固定 B=B_a 出发，研究下述具体真实领圈流（必要时加入有证据、完整计费的同根补偿），完成一个有限块：

    0 < e_out <= e_in/2,
    e_in = ||Obs(U_B-U_D_in)||_X.

成功还必须包括：
- 独立于残差目标成立的完整实际路径安全；
- 相对于原 D_in 的全局映射、物理密度和全部新增 Eulerian 费用；
- 有证明的有限停止规则；
- 真正 D_out 上可供下一消费者使用的定量再入资格。

优先目标是支付实际 +Q 响应误差，而不是继续筛查 eta、单独延长小步下降或重新组织旧恒等式。一般 CB、无限迭代与最终 C∞ 极限不作为本阶段唯一允许停止条件。

本阶段可以得到新承重部分估计、严格限定的机制障碍或无新增承重信息的 CHECKPOINT。每一种必须准确标识。有限常数、局部可延续性、未落到冻结参数的渐近界、形式 Schur 方程，本身不算第二减半。

## 1. 固定输入与证据等级

仓库：ddd99-debug/single-far-field-root

### W6：本轮主要新输入

数学提交：
81d3c9c36de74393433f7a38a6e82b904b886ffa

根：
research/RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026/activations/20261026T054855Z/publication/archives/mathematics_001

根下必须读取：
- INDEX.md
- files/math/frozen/packet001/MATHEMATICAL_STATEMENT.md
- files/math/frozen/packet001/PROOF.md
- files/math/frozen/packet001/DEPENDENCIES.md
- files/math/frozen/packet001/SOURCE_BINDINGS.json
- files/math/frozen/packet001/REVIEW_SCOPE.md
- files/review/frozen/review001/REPORT.md
- files/review/frozen/review001/PUBLIC_REVIEW.json
- files/review/NATIVE_REGISTRATION_STATUS.json
- files/coordinator/FROZEN_INPUT_AUDIT.md
- files/coordinator/ACTUAL_COMPARISON_TABLE.md
- files/coordinator/RESOURCE_DELTA.md
- files/coordinator/FIRST_UNPROVED_ARROW.md
- files/coordinator/NEXT_BACKEND_RECOMMENDATION.md
- files/coordinator/RESULT.md

核对值：
statement：4219 bytes；
SHA256 009e4e3c591b954f1a5430c035c5c173d9f18f27c96812309504fe07e1f62e95。
proof：65744 bytes；
SHA256 01d5f180cb2f9dbf00927bf6c1a36a2850e82f4f545d4ed3ef58a7070ed0ae43。
公开审查 REPORT：
SHA256 06c02d19203d8d85d6d5ff0dfc7d6afeba934c7d7e3e1c1686ec383b85ea9b62。
公开审查 JSON：
SHA256 797adc9e01300bddaa4c5b32ab8196d62961cd2c0bd32f30062a4b8caf7556c3。

W6 终场提交：
c99ef21fdab230d635b05ddf7fc6e34e00525da5
同一 activation 下：
publication/archives/terminal_001/INDEX.md
及 files/terminal/FINAL_RECEIPT.md、OWNED_TERMINATION_READBACK.json。

W6 准确状态：
- CHECKPOINT / W6_NO_NEW_CARRYING_ESTIMATE；
- 一次非作者公开数学审查 correct，仅覆盖 R1–R4 和声明内支持推导；
- native_registration=BLOCKED_INHERITED_NOT_RETRIED；
- native_accepted=false，fact_id=null，新增登记事实为零；
- 未建立第二半块、任何新端点、再入、数值证书或物理不可能定理；
- 未改变实际身体。

W6 R3 重新证明了本轮要消费的误差包与入口下界。因此可按其真实公开审查范围引用该新证明；不能将其伪装为原生 fact，也不能用它追认 W5 整包。

### W4：已接受的有限路径与第一减半

固定提交：
3e77d171098b4f098f90bd7386f086e54215e331

根：
research/PHAROS_W4_ACTUAL_HALVING_BUDGET_001_20261024

读取 project/archives/mathematics_001/ 下的 submitted proof/statement、实际 review/return、accepted/bd62f7fad5a34b2f.md 与依赖范围。

W4 的 scoped fact bd62f7fad5a34b2f 保持有效于其准确历史接口范围：同一冻结实例的源族统一性、安全、有限费用、第一次减半与当时端点的有限再入。没有全历史初始源/六根的重新认证。

### W5：具体 +Q 提案及已知缺口，尚未接受

固定提交：
b9a22affc1286eabe6e6f2a1b794db2c0faea6bd

根：
research/PHAROS_W5_SECOND_HALVING_RENEWAL_001_20261024

读取：
- project/archives/mathematics_001/submission/SUBMITTED_PROOF.md，尤其 §7；
- project/archives/mathematics_001/review/verification.json；
- project/results/main/HOUSING_RESPONSE_ARCHITECTURE.md；
- project/results/main/NORMALIZED_TRANSFER_METHOD_REPORT.md；
- project/results/max2/CONSUMER_INTERFACE.md，若实际消费其后继蓝图。

W5 仍 wrong、accepted=false。其宏观流、完整响应和端点消费者要在新稿中承担自己的证明责任，不能因 W6 correct 而自动升级。
W6 已自足修复对数引理；历史 W5/W3 原件与原拒绝保留，不修改旧字节或状态。

### 阅读继承

复用已核到相同字节的阅读账本，重点读新增和本轮受影响的接口。完整阅读、局部阅读、别人摘要、下载/哈希、独立审查分开记录。历史未读游标保留。不要把重读全部历史文件作为阶段启动目标。

宏观 AC6、源族 AFFC 及其基础原件按 W6 SOURCE_BINDINGS 精确解析；本轮消耗到哪条引理，就读取其实际证明与适用范围。引用名称、哈希或旧 correct 标签不替代数学依据。

## 2. 固定物理实例及可消费的入口事实

原 k>0、d、系数为一的 p(x)=exp(ik d·x) 固定。
保持原 B0、C_delta、theta_*、f=f_N、delta、有限偶数 n、s=2pi/n、正 h、源路线/方向/反馈/参数选择与初始根分支。
不重新选择初始实例，不换入射波、幅度、频率、观测范数或参考残差。

每个 U_E 是实际材料 E 的完整自身外域总场；所有嘴口、隐藏流体、通道、三列、补空间、共振与角模保留。法向指向流体，使用物理 dS 与完整复 FF4。

    X=H²({50/k<|x|<52/k}) ⊕ H²(S²),
    Y=H²({46/k<|x|<54/k}) ⊕ H²(S²),
    Y2=H²({45.5/k<|x|<54.5/k}) ⊕ H²(S²).

    t0=3/5, D_in=D_src(t0), B=B_a,
    R_in=Obs(U_B-U_D_in), e_in=||R_in||_X,
    S=s²||L||_X, l=L/||L||_X,
    v0=||V0||_X, w=V0/v0, eta=(l,w)_real>0.

B_old=B0。原已执行外路径记 B_lambda=B_(lambda f)，0≤lambda≤a，
其真实响应
    V_lambda=Obs E^+_(B_lambda)(q_(B_lambda) f_(B_lambda))。

定义
    Q_lambda=Obs(U_B0-U_Blambda)=integral_0^lambda V_u du,
    Q=Q_a=aV0+H_out,
    b=av0/S=(eta+(epsilon_0,w)_real/S)/4,
    alpha=min(eta/16,1/32).

W6 R3 在准确继承范围内重证：
    R(t)=S[(1-t)l-bw]+epsilon_t-H_out,
    sup_(0≤t≤1)||epsilon_t||_Y≤alpha S,
    (eta-alpha)/4≤b≤(eta+alpha)/4,
    ||H_out||_Y/S≤b²/15≤eta²/192,
    e_in≥203S/1920.

从实际 D_in 沿原安全源段到 E1=D_src(1)，有
    R(E1)=epsilon_1-Q,
    ||epsilon_1||_Y≤S/32.

若使用 eta S/6≤||R(E1)||_X≤eta S/3，应从上述实际 b/误差界完整重证，不能直接以 W5 的旧标签为依据。
e_W2 仅能用于它实际支持的固定 B 光学储备，不能重置为本阶段减半分母。

## 3. 本轮指定的真实路径与完整几何

第一段仍是同一原源族 t∈[3/5,1]，正确重基为
    Theta_t=Phi_src(t) [Phi_src(3/5)]^(-1).
Eulerian 速度保持 v_src(t)，新增费用≤(2/5)C_src,m。
这是进入 E1 的真实前缀，不能免费跳到 E1 开始。

第二段以 W5 指定领圈运动为主候选：
在原 torus 法向坐标 x=y+r nu0(y) 上，原壳体壁（housing）为 r=-delta。
选择固定光滑 chi，满足
    supp chi⊂(-3delta/2,-delta/2),
    chi=1 在 |r+delta|≤delta/8，
并核对平台覆盖实际被扫过的完整宏观壁。
令
    W_mac(y+r nu0(y))=chi(r)f(y)nu0(y),
在外部延拓为零。

原 a||f||_C0<delta/256，使整段壳体壁留在平台内；该条件和支撑不碰当前 B 的事实必须核对原出处。
令 Xi_lambda 为自治流，0≤lambda≤a，
    E_lambda=Xi_lambda(E1).

这是同一材料的实际全域变形。嘴口、通道末端、完整流体与壁随流运输，不删除或重新拼装。当前实际外体 B_a 固定。原 cavity/moment 支撑是否被此流固定，须按真实几何核验，不能仅从名称推定。

在新证明中给出独立几何证书：
- 紧支撑流的全局存在、双射、逆与各固定阶导数；
- 完整材料/壁/自身外域连通，严格嵌套、间隙、通道与 reach；
- 物理法向和面积的实际运输；
- 有限重图/分段规则以及所用高阶输入。

未补偿时的实际 Eulerian 费用：
    c_corr,m[0,lambda]=lambda||W_mac||_Cm,
    c_total,m≤(2/5)C_src,m+a||W_mac||_Cm.
保留 chi 的 delta 依赖导数、固定 f 的全部实际导数及物理 k 缩放。

完整累计映射是 Xi_lambda Theta_1；面积因子按真实复合相乘。不得重置旧 W1/W2/W4 前缀。若新增回退、连接或补偿，全部另计。

可使用 W5 的 reach/流导数配方作为待重证蓝图，但 W5 未接受的几何陈述不自行成为前件。
路径特定的安全与有限费用，不等于任意全壁方向都能消耗一个自动安全的大球。
无需强迫整个宏观流落入原微小图册球。

## 4. 第一承重估计：实际内外场的配对差值

### 4.1 必须统一的符号

本轮修正量定义为残差增量：
    C_corr(lambda)=Obs(U_E1-U_Elambda).

于是当前固定 B 下的实际残差为
    R_phys(lambda)=Obs(U_Ba-U_Elambda)
                 =epsilon_1-Q+C_corr(lambda).

W6 源路径使用的场增量为
    DeltaU_t=Obs(U_Dsrc(t)-U_Din),
    R(t)=R_in-DeltaU_t.
这与 C_corr 的符号不同，禁止混用。

### 4.2 优先保留联合抵消

引入辅助配对差值
    F_lambda=Obs(U_Blambda-U_Elambda),
其中 B_lambda 仅为已执行旧外路径的数学比较族。
当前物理外体始终固定 B_a，不新增外体运动或外体费用。

精确有
    F_0=epsilon_1,
    F_lambda-F_0=C_corr(lambda)-Q_lambda,
    F_a=R_phys(a),
    F_a-F_0=C_corr(a)-Q.

应优先估计这个完整联合增量，保留内外背景、真实加载、Gram、物理 lift 和补空间中的相关抵消；再判断如何逐项定量。
不要一开始分别用两个巨大场范数把可能的抵消全部丢掉。

对一般 lambda<a：
    Q_tail(lambda)=Obs(U_Blambda-U_Ba)
                  =integral_lambda^a V_u du,
    R_phys(lambda)=F_lambda-Q_tail(lambda).

因此 F_lambda 小不等于中途实际残差小。F_0 已小，而实际 R_phys(0)=epsilon_1-Q。有限停点必须使用 R_phys，不能用 F_lambda 定义。

### 4.3 足以关闭残差箭头的精度

具体优先目标：
    ||C_corr(a)-Q||_Y = ||F_a-F_0||_Y ≤ S/48.

结合第 2 节得
    ||R_phys(a)||_X≤S/32+S/48=5S/96<e_in/2,
    e_in/2-5S/96≥S/1280.

这给出已与当前冻结入口相容的固定目标。S/48 是充分条件，不是所有合法半块的必要门槛。
允许以更锐的直接式完成：
    exists lambda∈[0,a]:
    ||epsilon_1-Q+C_corr(lambda)||_X≤e_in/2,
只要把相关实际误差、全路径和端点资格一起证明。

真实形状响应可写成
    C_corr(lambda)=integral_0^lambda
       Obs E^+_(E_u)(q_(E_u) v_u·nu_(E_u)) du,
其中未补偿时 v_u=W_mac；有补偿时必须使用完整总速度。

也可用完整固定负载 secant，禁止对仅 C0 的源传递余项求导。
若使用整个 [0,a] 上的统一导数界，充分精度是
    sup ||inner_response_u-V_u||_Y≤v0/(48b),
因为 a=bS/v0。
不额外强迫导数误差为 O(S)；积分长度已经提供 S 因子。积分中有利抵消或直接有限差分均可使用。

若在更短的真实区间已证明相对 e_in 的半块，只需支付到实际停止点的完整条件；不强制证明后面未消费的流。
仅有很小局部区间上的光滑依赖，且尚未达到目标，不算成功。

## 5. 完整算子、真实加载与共振：不得把形式分解当成估计

在实际流上重新建立所消费的完整算子条件。旧 fixed-housing 参数盒的 C0 传递不能自动覆盖这条新路径。
原 t_h=h³exp(-mu_ch/h) 是同一冻结尺度，不重新选择 h。
任何新小性半径都必须证明覆盖本轮实际 delta、h 与所需运动幅度；“可以另取足够小参数”不满足冻结实例目标。允许完整的解析前向常数与有限选择证明，不要求先得到并不存在的数值 witness。

如使用三 lift/补空间/Schur 分解，保留
    U_E=w_phys alpha_phys+v_phys,
    Z=Re Z-ik F_h^*F_h,
    b_h=4pi F_h(-d),
    Z alpha_phys=b_h.

每个量属于当前实际 E_lambda，包含完整物理第三分量、所有补空间、mouth/receiver 与原平面加载。

用
    Hhat=w_phys/t_h, Zhat=Z/t_h²,
    bhat=b_h/t_h, gamma=t_h alpha_phys
这里 gamma 是三维加载系数向量，不是 W6 的奇部夹角余弦。
归一化时，精确有限差分是
    Delta gamma=Zhat_lambda^(-1)
       [Delta bhat-Delta Zhat gamma_0].

完整内场差为
    U_Elambda-U_E1
      =Delta v_phys + Delta Hhat gamma_0
       +Hhat_lambda Zhat_lambda^(-1)
          [Delta bhat-Delta Zhat gamma_0].

本轮要支付的是该加载组合与旧外体变化的实际比较。所有背景项、矩坐标和密度变化均在内。
先保留关联，再取适当范数；不把 load、Gram 与 lift 当独立可指定控制。

若使用导数，在矩/补空间确实保持所需结构时可推导
    Z'_ij=B'_lambda(w_i,w_j),
    gamma'=Zhat^(-1)(bhat'-Zhat'gamma).
须证明 lift 导数项为何消失以及身份在哪段有效。

以下推断均不成立：
- 宏观位移很小，所以归一化失谐/加载误差小；
- 固定 h 时导数有限，所以能支付本轮 S/48；
- 观察场已接近，所以近壁 conormal、Poisson 响应也自动接近；
- 方程出现 t_h^(-2)，所以真实控制不可能；
- 辐射 Gram 正，所以完整 X 中的目标方向增益为正。

W6 的原源族归一化逆已有 2/(kg_K) 型控制；不要把原源族一概说成不可避免损失 t_h^(-2)。新宏观路径仍须证明实际使用的 Gram/逆/完整加载范围。
可只证明本次实际受迫组合所需的估计；不强制先建立所有独立方向的通用 C1 传递定理。

## 6. 先研究真实未调根响应；补偿必须有依据且完整付费

第一优先是指定 collar-only 流的实际配对响应。它本来离开旧 fixed-housing 源族，不应无条件要求 Re Z/t_h² 永远属于旧 K_A。
若后续消费旧盒定理，必须验证其实际假设；若独立证明新路径的完整场与响应，则按新证明的准确范围使用。

允许在精确分析指出一个具体可修正的失谐/加载项时，加入已有六个 cavity 控制作为同一机制的补偿。无需先证明所有未调根路径不可能，但必须说明补偿为何值得做、要支付什么量。

补偿时：
1. 从真实 E1 的原根出发，定义新的实际几何与同根延续问题；
2. 允许显式目标矩阵或反馈构造，但必须证明真实加载相容性、控制存在性、允许范围与价格；不得把尚未证明可实现的期望响应直接当作已存在的控制；
3. 证明完整补空间与六控制导数的实际可逆性、允许范围和覆盖所需运动的延续；
4. 原盒只对原几何已付；需要新范围时完整证明，不能静默复制/扩大；
5. 同时计算补偿对 load、Gram、lift、background 与控制响应的变化；
6. 把补偿后的完整速度加入第 4 节积分。

例如总映射 Psi_lambda=Xi_lambda composed Y_lambda 时，
    v_total=W_mac+(Xi_lambda)_*v_Y.
其 C^m 价格必须包含推前与复合导数，不能仍把 a||W_mac||_Cm 写作全部费用。

六根已用于实现原对称矩阵，不是免费多出的六个响应控制。
若实质需要另选初始 n,h、换根分支、换种子或另起无关机制，按阶段事件冻结并交回评估，不静默换题。

## 7. 只要求真正被消费的沿途条件，并完成新端点资格

环境流的几何安全不自动保持实际 q 零点、非零支持或其逆图。
W5 (7.10) 是保持旧图册的一种充分方法，不是所有成功宏观修正的必要条件。

作者应明确列出：
- 哪些沿途逆、正则性、矩/补空间或 q 条件被某条引理消费；
- 哪些只需在停止端点重建；
- 若不用旧 q 图，采用什么实际消费者及其已证条件。

若中途没有使用旧 q 支持进行控制，可以不强求它全程保持；但不能省略下一消费者真正需要的端点资格。
当前实际 q 必须从新完整场产生；法向标量转换和物理面积因子分别计入。

W6 新 incoming-DtN 恒等式是在原宏观 C_delta 上，不能当作新端点 incoming56 的逆或价格。
W6 辅助小间隙的 t_rad 尚未覆盖 frozen delta，也不能改名为 lambda 流的有效半径。
其非零迹法向简化用到了平行壁；一般 lambda f 图形须保留真实法向及必要的切向项。
若使用改变后外体的解析延拓，证明实际所需领圈和场范围，不能复制原 W0 的延拓范围。

## 8. 有限停止、正残差与再入的完整交付

将原源前缀与实际 correction 前缀组成一条有限连续实际路径。
一旦证明该路径某端点的实际残差≤e_in/2，取全路径首次半残差水平集：
    e_out=e_in/2≥203S/3840>0.

这样即使测试端点残差为零，也能取得当前有限半块所需的正端点。
若真正建立精确零残差及原题全部资格，另外保留并独立核查该更强结论；不要把数值近零或有限模零当精确根。

停止规则必须基于固定 B_a 的实际 R，且路径、参数范围、费用和连续性已证明。
如果在源段已达半水平，则在该实际点停止；不能虚报后续未使用流的费用已发生。
如果进入宏观段，完整源前缀的真实费用必须保留。
没有全程单调残差要求；净减半与完整安全是本阶段条件。

在真正 D_out 上重建下一消费者所需：
- 完整 outgoing45 与单独 incoming56，或经过完整证明的替代算子体系；
- 实际场、conormal、零/非零支持及对应图册；
- 物理密度、倒数、坐标与法向转换；
- 正 gap/reach/channel/corridor 与完整拓扑；
- 强观察 Y2 numerator 和归一化；
- 光学分母、真实响应方向或替代条件；
- 控制、核、传播、平滑和有限实现参数；
- 一次明确有限正步的完整可执行资格，包括必要混合项和余项。

可消费
    ||R_out||_Y2/e_out≤3840 A_obs,out/(203S),
但 A_obs,out 必须从真实端点得到。
W5 的无旧角度消费者只是蓝图，须在新稿完整证明其端点适用；不机械复制 E1 或其他条件端点的常数。
不要求本轮支付第三次减半或整个无限不变类。

若仅支付残差减半而端点再入仍有缺口，准确作为部分成果，不写完整阶段成功。

## 9. 本阶段的研究组织与停止事件

本提示词被明确要求执行后：
- 使用一个新的本阶段专属 Pharos 项目/Goal；旧 Goal 保持暂停；
- 读取真实接口、当前用户模型/努力级配置及权限；不静默降级或切换后端；
- 开局优先一个承重作者，必要时配独立的完整算子/几何/反检验帮助；
- 沿用原最多 8 个模型角色的总容量上限，main/作者/助手/递归/审核均计入；上限不是目标；
- 审核最多一个在途并计入总容量；
- 不按“花满额度”或文件数量派发，不设十小时数学截止；
- 并发/作业数不冒充可执行金额上限；若后端有用户指定的真实预算限制则执行；
- 先建立本项目独享的进程/任务登记、真实可执行停止路径和终场归档责任；
- 正常研究持续到明确阶段事件，不以首个局部渐近引理主动冒认任务完成。

启动回执记录真实项目/Goal/thread/session/PID、实际角色任务、版本、研究与审核在途数、停止方式及保护的旧对象。未启动角色不算运行角色。

阶段事件：
A. 实际第二减半、完整费用与端点再入形成成熟完整候选；
B. 形成新的实际承重部分估计，明确它在哪个冻结参数和必要幅度上可被主证明消费；
C. 得到严格限定的机制障碍或充分证书局限；
D. 完成针对本实际流的实质推导后，仍无新增承重估计，需改变机制或输入；
E. 用户暂停、实际接口阻塞、需要超出本合同的任务扩展；
F. 本阶段一次完整独立审核返回。

B–D 必须保存具体加载分解、估计尝试、实际范围与首个未付量。重复已有 W5/W6 方程或开局就说“尚未证明”不算实质探查。
局部延续与有限价格若仍没有达到目标幅度，继续在同一有依据主线上推进；若已出现明确阻塞，则按准确部分状态收束，不无限重复。

一次完整独立非作者审核覆盖准确声明及其完整依赖。使用本阶段真实授权的审核接口：
- 若 Pharos 支持合法原生审核/登记，保留原始返回与真实 fact_id；
- 若不可用，原样报告 BLOCKED，不能写库模拟接受；
- 历史 Rethlas 登记拒绝不得重放或绕过；
- 任何公开数学审查必须明确标为 public，不能冒充 native；
- 不编造 predecessor、fact_graph、全局真值、Goal 数据库或审批状态。

审核返回后，无论接受/拒绝，先冻结原文与返回并收束；不自动无限修复重审。
不把已知 W5 wrong 隐藏在附录中，也不重复引入“任务文本作为数学依据”的问题。

## 10. 必须保存的数学与终场交付

数学包至少包括：

1. INPUT_BINDING / READING_LEDGER：
   三个固定提交与实际消费的 proof/statement/review/source 哈希；精确继承边界。

2. ACTUAL_FLOW：
   原 D_in→E1 前缀、指定领圈流、若有补偿的同根方程、真正总映射/速度、所有实际对象。

3. PAIRED_RESPONSE_PROOF：
   F_lambda、R_phys、Q_lambda、Q_tail、C_corr 的统一符号；
   完整 load/Gram/lift/background/moment/complement 计算；
   实际积分或 secant 估计，误差是否达到 S/48 或直接半残差目标。

4. GEOMETRY_AND_COST：
   独立全路径安全、finite subdivision、所有必要 C^m 成本、物理面积与逆、补偿的推前费用。
   旧账不清零，有限价与统一迭代价分开。

5. ENDPOINT：
   实际停止规则、正 e_out、完整新端点资格；尚缺则给具体缺口，不虚构端点。

6. MATHEMATICAL_STATEMENT / PROOF / DEPENDENCIES：
   自足准确声明；历史来源范围；候选/公开审查/原生接受分别标注。
   W5 建议稿不能只以引用标签升级。

7. ACTUAL_REVIEW_RAW / STATUS：
   唯一独立审核原文、真实 verdict/accepted/fact_id 或 BLOCKED、全部拒绝与修订历史。
   数学正确性、研究新颖性、阶段完成、原生登记四个维度分开。

8. FIRST_UNPROVED_ARROW / RESOURCE_DELTA / NEXT_DECISION：
   若未完成，给一个具体未付公式、幅度或消费者条件。
   若完成，说明半块消耗什么、当前源区间已用到哪里、下一次是否可续用及首个未证递推。
   不由第二半自动推出无限收敛。
   下阶段继续 Pharos／切 Rethlas／停放机制的建议须有实际新证据，不自动派发。

终场必须：
- 暂停本项目 Goal（若确有创建），保存未完稿和所有在途任务状态；
- 停止本轮所属作者/助手/审核/控制/监控，读回真实退出和在途数；
- 不管理其他项目，不恢复旧 Goal，不开启 watch；
- 数学冻结包与终场回执分两阶段追加到原私有仓库专用归档位置；
- 全部新增路径固定提交后原字节远端回读，保留真实失败；
- 发布失败保留本地成果，不为修复归档自动恢复研究；
- 只有实际观察到退出/成功后才写相应回执。

最终数学状态与审核状态分别填写：
- SECOND_HALF_AND_REENTRY
- HALF_RESPONSE_PAID_REENTRY_OPEN
- NEW_ACTUAL_CARRYING_ESTIMATE
- SCOPED_MECHANISM_OBSTRUCTION
- NO_NEW_CARRYING_ESTIMATE
- EXECUTION_BLOCKED
- USER_PAUSED

若独立审核拒绝，保留候选标签，不将上述候选成果写成已证。
最终摘要开头直接说：相对哪一个 e_in、是否第二减半、新接受事实、真实证据等级、第一未证箭头、一般 CB 状态及实际停机状态。

本轮唯一值得追求的主线是：这个具体真实 +Q 运动能否在原冻结实例上支付有用幅度响应、完整费用和新端点资格。不要用另一批小步、阈值扫描或条件恒等式替代它。

