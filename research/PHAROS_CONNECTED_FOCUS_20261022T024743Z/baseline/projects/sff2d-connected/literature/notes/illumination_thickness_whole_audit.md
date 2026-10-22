**C2：原单位平面波照射与正厚度继承稿的完整独立审读**

日期：2026-10-22，Asia/Hong_Kong。审读者：既有 sub5，接续任务指定的 C2 份额。

**结论：NO IDENTIFIED CARRYING GAP — ADVICE ONLY。**

完整阅读并独立核对下述 501 行指定继承稿后，本次没有识别出其所声明的“同一有限倾斜树的原平面照射、固定 R 的完整正厚度转移、两个真实控制的严格裕量”单元中的承重错误或未付证明缺口。这个结论只是一份整体审读建议，不是 native acceptance。GM 5ddc 的新结论仍为 unverified；唯一已接受前提仍是 7408e92180c4a7e1。完整原题仍未解决。

本意见不是对旧 420 行 bdfd 稿的追认，不把 native7408 的返回结论扩大到平面波，也不把局部两控制材料当作完整 M 控制族或一对等完整远场障碍。

**版本、读取范围与绑定**

- 完整读完 `tasks/helper_illumination_thickness_whole_audit_20261022.md`，32 行，SHA256 `c99398b60f4c1495dc1bc0422811d70a8323c038333af615d13143fd835cc3cf`。
- 完整读完 `tasks/max3_tilted_connected_output_20261022.md`，51 行，SHA256 `d5da66588fde1f37e0a02bea62ea2ceb26de6348ab522357fc2c5bb7fe190c94`。其旧在途名单不覆盖新审读任务给出的 max2 唯一 U3 gate。
- 完整读完 `worker_report/max3/20261022T000648Z.md`，126 行、12,590 字节，SHA256 `9807c145485f9ae298fc58ed0cbbeed30bcfa903f88d5edf2bb29709d6fec316`。本轮承接的是该报告后的自然交接，不启动或恢复 max3。
- 完整逐段读取 `workers/max3/drafts/C2_connected_primitive/illumination_and_thickness_after_native_return.md` 的 1–501 行，包括 §§1–11、全部状态边界和反检验段。501 行、67,638 字节，SHA256 `a12adcac19246b9e578f832e621b9da5c625af5233bf892a7dcbe13f5f0aad98`。
- 经 `gm_get(5ddc680c768afd63)` 读取的条目是 max3 于 `2026-10-22T00:06:38.089294+00:00` 写入的 proof_attempt，`status=unverified`、`fact_id=null`。解析 evidence 后，其完整 `proof` 与当前文件字符串**逐字相等**，包括终端换行；两者均为 67,638 字符。其 predecessors 仅含 7408，supersedes_author 为 bdfd618a02c76e12。metadata 的行数、字节数及 SHA 与实际文件一致。
- 交付前于 `2026-10-22 00:22:52 UTC`（香港 08:22:52）再次取得 GM 与当前文件：二者仍逐字相等，也与进入审读时的 proof 完全相等，文件 SHA 未变；条目仍为 unverified、fact_id=null。没有把审读期间的另一个版本混入此结论。
- `fact_get(7408e92180c4a7e1, with_proof=true)` 取得完整已接受 statement 和 50,090 字符 proof。完整阅读 statement；按实际接口读取 proof 的材料导数段、修复后的同阶 resolvent/晚余项域链、参数 Duhamel 段和完整源圆表示段。没有重新证明或重新审判该已接受定理。
- 解析 GM88521ab039245415 的修复稿后，native7408 的 statement、proof 分别与其对应字段在仅去除末尾换行后相等。GM49e5da310030156d 的 evidence 为 `verdict: correct`，链接 `source_id=88521ab039245415`、`fact_id=7408e92180c4a7e1`。这与任务指定的已接受 successor 一致。
- 已读 GM177dc9fc2d72c58b 的拒绝提示，以及 88521 evidence 保留的完整首次拒绝错误项；没有把首次拒绝误报为 7408 当前状态。已读 GM32a1e6d6f0e8fa78 的整个半直线 cutoff 反检验。
- 已读固定 PROBLEM、当前 GUIDANCE、OPERATOR 的当前覆盖/报告偏好，以及 PROBLEM 指定的 half-original-counterexamples 三份当前材料。遵守原 k/d、系数一、二维和完整复远场范围。旧历史阶段运维不在本次审读权限内。

文中以下行号均指上述 SHA 的 501 行继承稿。已读取的 accepted proof 只用于核对准确使用接口；它不是本次要产出的新证明。

**本单元的精确范围**

在固定 k>0、固定 q≥16、同一倾斜有限双臂树和一个有界两实参数矩形上，候选新结论是

    ||s_T[p] - g_R||_{C^1(Q_R;Y)} ≤ C R^{-1/2},
    g_R = -((1+m)/2)(P_1+P_2),   p=exp(ik d·x),

以及先固定一个有限 R 后，指定 Gaussian 参考域经同一个精确 affine F_tau 运输得到的实际正厚度声软障碍满足

    ||s_{C_h}[p]-s_T[p]||_{C^1(Q;Y)} → 0,
    ||s_{C_h}-s_T||_{W_a → C^1(Q;Y)} → 0.

后一个式子覆盖整个 compatible outgoing W_a 单位球；源圆表示中所需的有限源坐标/源法向导数及与任一第一控制导数的混合也保留。这里是两个分别的一阶控制导数，不声称二阶或混合二阶控制正则性。有限阶空间/源导数可以预先指定；不要求对所有阶同时一致。

native7408 已支付的是同一零厚度树的完整 outgoing-circle 返回、小量阶 R^{-1/2}、实际散射 Green 核及其有限源/目标导数，以及支持弱力的完整 inverse 和两材料一阶导数。它不支付上述新平面照射、正厚度或最终选取。q 在 R 前固定，h 在一个最终有限 R 后选取，没有 q→∞、h/R 联合速率或移动尖点 Eulerian H^1 的附加断言。

**完整承重问题清单：本次识别数为零**

下面逐项说明排查结果。每项判断均是 ADVICE；没有把“尚未 native 审核”伪装成数学缺口，也没有把篇幅上的简略自动当作已完成。

1. **固定原入射与固定强迫：通过此次接口审读。** 对应 98–124、244–260 行。

   Z0=Z(0) 与 X=(x-Z0)/R 固定于控制；χ 的整个梯度支撑位于两种材料地图均等于恒等、密度 Jacobian 也等于一的外环。因此 f_K=[-Δ,χ](p(Z0)e^{iKd·Y}) 的两个控制导数严格为零，而不是仅为 O(R^{-1})。p(Z0) 只依赖 R，模一；|f_K| 的 L2 界为 O(K)。在有限树上 s_T[p]+χp 的完整零迹、出射条件和方程给出 (23)；自由情形 R_0 f_K=χp_K 同时固定正负号与系数一。此处没有移动原点的缺项，也没有加入新的物理入射自由度。

2. **环源的完整波组装、晚返回和控制导数：未发现新增域错误。** 对应 112–200 行。

   原生逆的允许支持半径可按固定倍数扩大，覆盖环源。辅助地图固定所有锥模型，变分 P'_j 只在离锥的光滑紧集上作用；同阶 D_s 控制和两阶损失的使用与修复后的原生接口一致。BW 的统一有限增益是在先固定 J、N 后选择有限平滑时间，不是一个时间上的无限平滑。

   (14b) 中插入 B_j 后，u 或 t-u 至少一段超过所需平滑时间；在其两侧的紧支撑 cutoff 使 BW 的局部增益可用。为 B_j 和各时间导数预留阶数后，另段只需有限时间能量界。这样才得到 E'_N 的 O(R^{-1})；稿件没有仅凭参数一致有界推断可微。

   逐项核过 (14c) 的 commutator 符号和 cutoff 嵌套。二维 V 的返回尾被保留；q 的源在时间和空间上紧支撑，远期自由 sine 核的时间导数可积。用于早时正则性的是合并后的 V 的晚平滑强迫，而不是把其自由分解的每一项都误当平滑。紧集输出上的时积分分部因而给出所需有限 D_(J+2) 增益和 K^{-N}。

   完整物理余项仍是 W_N=-R_D E_N f_K。对其两项导数，(14g) 明列 D_0→D_(J+2)→D_(J+2)→D_J→D_J 和 D_0→D_J→D_J；两个 R_D 只保同阶，全部额外平滑来自 E_N/E'_N。O(K) 的源大小及两个 inverse 的多项式成本均已进入 (14h)。故本审没有找到一个因遗漏而仍未估计的 -R_D E_N f_K 或 R_D P'_j R_D E_N f_K / -R_D E'_N f_K。

   177dc 所指出的“完整 R_D 任意增阶”是历史真错误，尤其 delta 的对数奇性不能变成 H^1；501 行稿没有再次使用它。这里不重开已被原生修复的域争议。

3. **原平面源到中心的几何分类：未发现漏掉的主路径。** 对应 67–110、202–240 行。

   横向原入射的两个入射端口可见；一臂的普通反射由 n_i·omega_j=eta/(2q)>0 离开另一条支撑线。不能把这一事实误用来删除端点波，稿件没有这样做。端点波对另一臂的反射另用 (9) 检查，并保留其有限端点衍射。

   检查了原入射→首锥、锥间反复、末锥→中心三类角度，而不是只借用 native7408 的中心→中心角隙。首端点接向别的锥时 (19) 的最大和小于 π；内节点的 α/3α 与 π 分离；外节点不能被原平面直接到达。锥间 side/chord 的 sheet copies 没有未列的几何中间作用。

   在最后一段，直接两个 tip→中心是仅有的 K^{-1/2} 过渡，已分出。E2 经 line1 反射到中心的额外路径确实保留，(20) 给出 a_ref<α；E1 经 line2 的相反路径没有合法臂内反射点。(9) 排除进一步普通反射。内节点最后方向和 single-node 的 (21) 另有固定 q 的严格间隔；外节点没有相应最后腿。小角隙允许依赖 q；没有在 q 增长时偷用同一常数。

   对一个预先固定的有限时间，正锥间距、逃逸及有限 unfoldings 给出有限路径分割。所有任意更晚的返回在第 2 项的完整逆余项内，并未被“有限路径数”截断。原平面相关的零锥项给直接 p 一次，两个主过渡及其邻近普通反射另外处理，其余路径均为固定间隔的严格衍射项。

4. **严格衍射的全源积分与控制一致性：通过此次量级检查。** 对应 204–218、260–281 行。

   FW 的实际单次半波点核是 S^0；有限严格复合的保守 S^0 界由 §6 的相位复合支持，不以波迹阶数替代点核阶数，也不依赖 FW(4.9) 前与其振幅公式不一致的印刷指数。由 sine 变为 resolvent 的一次逆频率给出 K^{-1}。这个核乘 size-K 的 f_K 仅为 O(1)，不能直接声称趋零。

   稿件随后保留实际 Y 积分：Y=V-u d+v e、u 离零，横向 Hessian 为 1/u，驻相流形沿 u 延伸。一维横向驻相给 K^{-1/2}，有界 u 区间不再丢掉该增益。非驻部分用源协向量的非驻相处理。物理控制与目标导数的相位成本是 K/R=k；源强迫自身的控制导数仍为零。首顶点移动所引起的 Morse 坐标变化也计入原积分的振幅导数。

   在潜在几何过渡附近，源协向量筛选作用于完整联合相位后才消元；两主过渡根本不放进严格 S^0 系数。这避免“一个趋零 cutoff 乘一个无界衍射系数”的错误。此次未识别到被该步骤隐藏的端点或控制项。

5. **完整主过渡、半直线归一化及一次直接平面：通过此次审读。** 对应 283–355 行。

   检查 (27) 的两个指数分别给 p 与 P_j：在每条臂的正交坐标中入射分量为 (c,-eta)，反射为 (c,eta)，包括第二臂坐标的反向定向。抛物坐标将 Helmholtz 方程化为 F''-2iaF'=0；两面 φ=0、2π 的两个项相消，尖点 O(sqrt r) 的能量有限。Fresnel 尾的相位为出射 e^{ikr}。零边界、有限尖点能量且只有出射径向波的齐次差由 sine/Hankel 分离排除；这里没有补入一个未归一化的自由端点波。

   (29) 的 a_+ = sqrt(k)w/sqrt(r+v) 给出 eta·lambda/sqrt(2) 的极限，F 取值恰为 (1+m)/2。两个控制和固定阶目标导数的余项仍为 O(R^{-1/2})。领先幅的导数是 -2ik eta 乘整个领先幅，加入臂的 1/2 没有被冻结或删去。

   主入射端口 Y=V_j-u d 上，U_H=p_K+e^{iK|Y-V_j|}b，后项协向量接近 -d，前项为 d。使用的是合法的紧支撑全总场 χ_H U_H，其整个无限半直线迹为零；不是已被 32a1 反检验否定的 s_H+χp。源 microlocalizer 保留原 plane commutator 的系数一，消去相反出射协向量的尾。远环上已经反射后的射线朝外；到所选中心的反射点唯一并位于所选 tip 附近，向前的入射腿回到该源端口。因而没有额外的 incoming amplitude 从未列的 canonical forcing 分量进入同一主分量。

   选定的入射管、4π 尖点邻域和出射管与另一臂/顶点有正 scaled clearance。它们的完整局部 sine 问题相同，路径 microlocalization 识别全核 modulo smooth，而不只比对主符号。FHH 的联合相位保留过渡；不能把仅对不同锥角的“差为纯衍射”命题冒充“差为光滑”，稿件并未如此调用：本处两个 tip 模型的锥角和局部算子真正相同。

   odd isometry (u,-u)/sqrt(2) 产生 K_double(X,Y)-K_double(X,sigma Y)，没有额外 2 或 1/2。FHH Corollary3.4/Remark3.5 的 half-wave 与 sine 因子二另行保留，两种因子不能混同。中心的两主分量各为 -P_j F(a_+) 加小尾；直接 p 只由零作用路径计入一次。未识别出一个在 (31) 外遗漏的 actual-primary-minus-canonical-incoming 项。

6. **整个 Y、所有正负模和 native 返回消费者：范围一致。** 对应 30–38、357–379 行。

   (32) 用径向正积分处理有限低模，避免除以可能为零的单点 Bessel 值；高模的阶乘归一化与 b 的余量同时给 X_(2L) 和完整复球的绝对求和。两种符号的复系数保持独立。误差和其两个控制导数都在固定实球上解同一 Helmholtz 方程，所以实球估计可升级到所声明的 Y。

   native7408 的 kernel、source-normal 导数、C1 及 norm convention 与本稿一致。源圆法向是圆盘向外，(34) 的符号与 exterior Green 表示一致。S_a 上的点是表示核参数，不能单独冒充 W_a 元素；稿件清楚保留此区别。源圆远离远端 forcing 支撑，使整个 compatible W_a 单位球在每个固定有限 R 的 forcing 紧集上相对紧于所需 C^r。没有把 arbitrary independent Cauchy pair 或 regular incoming/plane 塞入 W_a。

7. **实际正厚度几何和同一固定空间：未发现缺口。** 对应 381–435 行。

   Gaussian 参考域的每个 ray summand 严格对数凹；在总和等于 1/4 时，两项都低于各自在零处的值，因此各径向导数严格负。由初值大于阈值及远处趋零，每条径向射线恰有一次横截边界。这支付解析嵌入 Jordan 边界、单侧性、非空有界连通内部和连通完整外域，而不是只证明 level set 光滑。指数距离上界和 C/h 梯度界给外管与含端点/节点的内管。域族确由同一 affine F_tau 运输；没有移动臂后重算 Gaussian 的第二种族。

   对小 h，Ψ_tau 在整个参考厚域上等于 F_tau，于是 V_h 与 V_0 真在同一 H^1(B) 中。V_h⊂V_0，且每个离树的光滑函数最终属于 V_h，支付 Mosco 的弱极限和强逼近两部分；不需要 h 单调。完整 circular DtN 保留所有 n，Wronskian 支付 Im lambda_n>0；其与 -|n|/H 的差紧。全形式为 coercive 加 compact。齐次解的 outer trace 由虚部消去，配合法向匹配、出射唯一性和连通外域给 injectivity/Fredholm invertibility。

   CHMB Lemma2.5 在此仅作抽象 Hilbert 子空间结论；没有使用 flat-screen 的具体散射定理。对 h_m→0、tau_m→tau_* 的矛盾证明补上了参数统一性，且所有常数可依赖最终有限 R。

8. **全单位球、源导数和两个材料导数的转移：通过此次算子级检查。** 对应 436–458 行。

   同一物理 cutoff lift 将 p 和每个 W_a 入射写成 (40) 的完整强迫。cutoff 避开 S_a 和中心，故源没有定义域越界，观察处 pullback/lift 都是恒等/零。源圆的分离给 load 及两第一参数导数的共同相对紧性；compact loads 加 Mosco 强收敛和统一 inverse 正是将逐入射收敛提升为整个 W_a 单位球算子范数收敛的步骤。

   固定空间上的 (41) 保留 L'_j 与 -a'_j v_h 两项。解族的紧性使极限导数 loads 紧，值的算子范数收敛又使后一个 load 的差在 Hcal* 趋零，因此两个 derivative equations 都可用同一逆收敛论证。观察处的材料导数就是实际物理导数，未假定尖点 Eulerian H^1。V_h⊂V_0 允许 (42) 的 Galerkin 估计；最终 (32) 给 Y 中所有模。表示圆上的源核直接在远 forcing 支撑处理，内部源族及其预选有限阶源/法向/混合第一控制导数也有同样紧性。不存在只逐场收敛却声称全单位球收敛的跳步。

9. **严格秩/返回裕量和同一有限构形：计算与量词一致。** 对应 460–481 行。

   Re m>0 给 |m_tilde|>1/2。Q_R 上两列长度 beta|m_tilde|，夹角在 pi/2±pi/6，Gram 最小特征值界给 gamma_*=beta/(2sqrt(2))。真实两列 Jacobian 的误差由 C1 值界控制，所留的 gamma_*/(8sqrt(2)) 两份误差足以保持大于 gamma_*/2；这是实际 s_C[p] 的 Jacobian，不只是模型 g_R 的秩。

   先选一个有限 R 支付新 illumination 与 native return，再选一个正 h 同时支付两个 transfer errors。该 R,h 先于每个 N；(45) 才在同一物理构形上使用。两控制存在性不提供可数值认证的显式 R,h，本稿也没有声称已经实例化。其量词并不要求有 h 对 R 的统一速度。

10. **历史错误与实际反检验边界：保留。** 对应 483–501 行及所读 GM。

    旧长臂 trace 大、交叉端点 residual 不小，不等于实际中心输出或原定理反例。新稿以完整源逆而非裸 trace norm 控制来证明所需输出；原 residual h+e_R 并未被认作 W_a 或删去。32a1 的无限半直线错误 identity 仍明确被拒绝。native7408 的已接受状态与尚未接受的 illumination/thickness 分开。旧 exact-tip/node/transfer 的 AUTHOR 身份没有被借关联升级。

**原始文献读取和适用性绑定**

本轮使用现存 `workers/max3/downloads/` 的指定文本，没有重新下载、重新抽取或广搜。四个指定 arXiv 版本页面已在本轮打开核对；版本首页与保存文本一致。以下是实际读取范围，不声称阅读全文未读部分。

| 原文 | 本轮实际承重读取 | 本次允许的作用 |
| --- | --- | --- |
| [BW1209.4883v2](https://arxiv.org/abs/1209.4883v2) | txt 1–24、130–225、475–1281；Theorem2，Propositions4–6/Proposition5 完整论证，Assumptions1–3，Lemmas3–5及完整迭代，§5，§6直到(7)–(13)及 free-tail 证明 | 有限增益 smoothing、两 Euclidean ends、真实时域 correction；新环源/参数范围由本稿给出，不把其 theorem 当作 plane 照射结论 |
| [FW1411.6913v3](https://arxiv.org/abs/1411.6913v3) | txt 1–24、1390–1645、2224–2350；Theorem3.5、§4 的 path definition/符号公式、Lemma6.1 及完整§6 composition proof | 严格衍射全点核 S^0 及有限复合，非 wave-trace 主定理；v3 的历史修订不抹去 |
| [FHH1505.01043v1](https://arxiv.org/abs/1505.01043v1) | txt 1–24、245–310、1235–1731；4π 全核与 Proposition2.8 的推导，Theorems0.3/3.1，Proposition3.3 完整证明，Corollary3.4/Remark3.5 和§3.2 | 完整 geometric/diffractive transition 与 half-wave 因子二；同角同局部算子的匹配才可 modulo smooth，不由不同锥角的比较偷推 |
| [CHMB1909.05547v2](https://arxiv.org/abs/1909.05547v2) | txt 1–24、205–466；§§2.1–2.3 定义，Lemma2.5 全证明及 Remark2.6 | 仅抽象 Mosco/compactly perturbed coercive inverse 与 quasi-optimality；具体弯树几何、DtN、参数及 compact-load arguments 在候选稿内核对 |

保存文件 SHA256（各列分别为 PDF 与 txt）：

- BW：`8ea27c1a94569de34f6f08c24e28cea8360307bfc89367114b1ddae72a16ca3b`；`b5daa13dd4dcfb4acd583bdcf5f6d834e8ee06b21d29ee3d1850aef5427f965a`。
- FW：`b2b64ca9c8832599bf665a917bbb651bc9e7ad7a4279697f6e70baef0a9503d7`；`99e15778733f836ecbb5fc8a39e6563717c5fc2c3bd1c2a057c8e5a4e063ef7a`。
- FHH：`3b9cbba57586751ed2f8da7628d275d508f3766c026573e207115e00b76b5423`；`bb84e3e6982ded04480166eed3092255c402bbeba340dfe2fedb508d6310afa7`。
- CHMB：`89abb50351e35c34ab343b6b4b8e0e3111d0d43defce8f7bcc0d377743d7466b`；`a99b0c583d901c1b185fb06ea24a49469325ca763d577c106f9188485c17bc2b`。

**实际剩余消费者与交接建议（ADVICE）**

本次没有列出一个仍未支付的局部物理项；因此不把报告包装成新的 author repair 或分割审读轮。若 main 以后安排 native 审核，审读对象应是此完整 SHA 的新 illumination/thickness/strict-margin 单元，以 7408 为唯一前提。当前无新 fact_id，不能把本意见替代那一步。

即使这一完整局部单元将来被接受，仍须另行完成：原 planar SECTION 所需 M=2N+4 的真实独立控制、全中央端口、完整实际源自洽与反馈、远材料接到中央障碍时穿越保留零回路的问题、全部转弯/盖帽/背面/整外壁条件，以及最终两个不同合法障碍在同一系数一 p 下的完整复远场严格相等。R013 的 common-germ 问题不被本两控制秩计算消除。固定半波节距也不是 O(h) 盖帽上的小法向图。

C093–C095 的正面机制在此保留为“真实同一 plane、一个有限材料构形、投影前的严格裕量与完整返回”设计；本报告没有引入三维公式为二维事实，也没有重复 C1 的 short-panel/two-legs 或 C3 的 collapsing-cluster 全 M 工作。

本次只写本审读报告，并在本 helper 的 `reading_inputs/` 保存了一份已取回的 native proof 供接口阅读。未改作者稿、main 记录、事实图或共享 GM；未读 worker-local memory；未启动任何 actor、未提交/申请验证 gate、未作数学计算、外部发布/消息、模型/账号/Goal 变更。max2 的 sole U3 gate 保持任务规定的归属。本有界审读至此自然结束。
