# SAME_BODY_TOROIDAL_SEED — whole independent read

execution_backend: PHAROS  
Reader: sub63  
Date: 2026-10-22 UTC  
Status: **ADVICE_ONLY**  
Whole-object opinion: **WHOLE_OBJECT_NO_SUBSTANTIVE_GAP_IDENTIFIED**

我已完整读完本次指定的新对象。在 S 的实际量词下——每个精度先选一个有限设计，再取该设计下所有充分小的严格正 h——没有发现使整个同体环面种子命题失效的实质证明缺口。这是一次独立阅读意见，不是 native 验证、事实登记、分节接受或原题反例。原作者对象仍为 AUTHOR_UNVERIFIED。

本意见同时覆盖完整观察范数近似、同一实际 D_h 的 conormal 零点、所有有限正参数和几何尺度。不能把它缩写成“近似 + 710 的零点”：P §9 使用的是本对象的实际总场和同一 Schur 根。也不能把这次无缺口意见解释为已支付整张零壁闭合；具体尚缺的尺度比较列在下文，属于作者明确未声称的下游结论。

**原生绑定及完整阅读范围**

任务：
tasks/focus-review-1200-20261022/HELPER_SAME_BODY_SEED_WHOLE_READ.md，全文已读。
固定 PROBLEM 已读；GUIDANCE 当前顶部及 Do not cite / superseded 已读（本轮实际显示 1–170 行）。未改问题、策略或时钟锚。

新鲜调用 gm_get(a57548fcb044f7fd) 得到：
author=stage11r2b；kind=proof_attempt；
timestamp_utc=2026-10-22T05:56:33.961571+00:00；
status=unverified；fact_id=null。
完整 evidence 为 81,009 字符。其内容与作者 NATIVE_GM_EVIDENCE.md 逐字符相同；该文件 SHA256 为
7580940e04f43e866b16b24c04a8f234ff82eee3d1bdd70a086e4bbe16b34570。
五个 BEGIN/END 块各去掉 END 标记前唯一的框架分隔 LF 后，与相应文件的完整字符串逐一相等；未对正文做 trim、空白归一化或部分匹配。

本轮持久回读：
subagents/sub63/SAME_BODY_NATIVE_READBACK.json；
subagents/sub63/SAME_BODY_NATIVE_EVIDENCE.md；
subagents/sub63/SAME_BODY_READ_BINDING.json。
阅读者 evidence 副本与上述完整作者 evidence 的 cmp 成功，哈希相同。
JSON 回读 SHA256 为
91271afb86d7fbc0dae410304cf4cf230d2758c2fd50560fd2ba7b125c1e2825。

包目录：
workers/stage11r2b/results/launch-20261022/C_SAME_BODY_TOROIDAL_SEED/。

| 文件 | 个人实际阅读范围 | SHA256 |
|---|---|---|
| S.md | 1–168，全文 | 9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a |
| P.md | 1–220、221–440、441–660、661–880、881–1096，连续全文 | dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838 |
| RESULT.md | 1–71，全文 | d0694818cec988b6b56037af7c8ea71fa32a7e88097b6ef2d6eea3247248c099 |
| SOURCE_READINGS.md | 1–164，全文 | 9102e0a9685f3a19a64d5af1c1706465d295da119e805cb85a4682ee51d34437 |
| SELF_AUDIT.md | 1–89，全文 | 8222149764bac3b6564a6bc6943db5b8dc71df05434fdefb5064b91f2b8144d2 |
| worker_report/stage11r2b/20261022T055648Z.md | 1–158，全文 | a367ef6f803809159ba25cfaa2cf1cea48ab53f58b4c23a73e2947f63ccf6b7d |

最初直接显示整条 GM 时发生输出截断，未把它算作全文阅读。随后以上连续有界显示覆盖了全部 S/P 和三个附件、自然报告；完整 GM/文件相等性另行核对。意见以这些真实全文读取为基础。

**整包承重检查记录（不是分节接受）**

1. **实际目标、全部延拓域和预先固定的范数。**
   P 10–124 使用实际 32/k–8/k 实心环面 B，取其真实解析内领中的完整 inward-offset torus C。G_C 相对 G_B 增加的只有该薄层，故无需延拓到深部腔体。薄层切片 Poincare 不等式 (1.1) 保留全部切向能量的非负性，给出所需的完整非共振性。K 距 Γ_C 至少 3δ/4；(1.2)–(1.4) 用分离的基本解与固定完整外域 solver/DtN 构造单值复延拓及源切向导数界。K、η 在 m/h 之前固定，完整 FF4 部分也在同一个 Y 范数中。这里没有把随 h 缩小的局部邻域冒充独立观察范数，也没有用解析性推算数值 ε_B。

2. **原 plane、三个实际 profile、完整 Gram 和 optical 条件。**
   P 128–192 中 f1=Re g、f2=Im g 的独立性来自实际薄层两壁零边值及原平面波在无穷远的相位；没有自由指定照射。f3=cosφ 的 ±1 旋转型与前两列的零型不同。互易和共轭 Green 恒等式先给实 Gram，再由全远场唯一性和迹独立性给正定性；第三列未删掉。g_* 是这个固定对象的正数，并非参数一致谱隙。普通远场与 FF4 的 4π 因子、(2.2) 的 -d 方向、(2.3) 的符号相容。原单位 plane 始终保持不变。

3. **有限实际几何、所有通道、完整三矩补空间。**
   P 196–323 的 quadrature 同时逼近完整场与远场。有限行微扰避开 ±e3 后才选保护帽，故 r_m>0 是该有限设计的正数，允许随设计变小。三维材料余域中的有限互不相交通路、实际长度 ℓ_p、正半径及 h²/100 圆角全部保留。圆滑 min 的局部梯度判据与连接壁计数给 genus m；材料、自身流体、B 内完整流体的连通性分别说明。六个控制支持避开嘴口和两帽，不破坏这些条件。
   P 327–460 分离的恰是完整 l=1 三维核；l=0 的负非零特征值没有被误删。补空间同时含全部其他腔、管、外域模态。其统一逆是在固定有限设计下的完整 ambient H¹ 空间中证明，随后才对六个控制作复参数 Neumann 延拓。六个局部二次型的正 Gram 支付 Sym_3 满秩；(4.5) 调的是实际开口外辐射 Z，而不是另一个封闭腔的根。

4. **实际 source/load、完整辐射与背景。**
   P 467–526 的 w_j 体源 (5.1) 及 v_h 的相反体源保留并在实际 U_D 中精确抵消。b_h 是同一原 p 的完整 Wronskian，不是独立端口载荷。双线性 Schur 对称性与共轭能量各在其适用处使用；Z=Re Z−ikG_h 中所有 Gram 交叉项保留。背景 (5.4) 经完整孔口迹和 Poisson 核转成 Y 估计；没有只控制三个系数便宣布控制了物理总场。

5. **接收端共轭、曲管相对传输、全高模尾。**
   P 530–627 的 receiver 包含所有外嘴口、外端 stub 和整个 C 外域。(6.1) 明确是 B_rec(v,bar w)，(6.2) 是它在复解上的实能量；旧 n35 的双线性能量漏共轭没有在这里重现。切口延拓、点容量去除及紧扰动论证用于完整 receiver，而非独立终端阻抗。加权试验的各通道出口权重一致，接口通量消去；正的阈值亏损只吸收固定曲率量，未引入 exp(ε/h) 损失。
   P 629–712 写出真实曲管度量和势、全横向补空间 corrector，消去 r^-1 残差。带权完整场的 L² 界与测试函数余项配对，恢复 r² 后为 O(h³)；Wronskian 系数除数 κ_r r²≈h，给 (6.8) 的 O(h²)，未把一个未经控制的绝对误差除以 t_h。端点 Wronskian 消去反射项及其余模态；其余模态本身在 (6.9) 通过完整 two-end block 和 λ2−μ² 隙控制，仍保留出口反射。实际长度、r_p 和 exp(μβ_p) 的关系见 (6.10)。

6. **完整入口/出口 cell 与同一个调谐根。**
   P 716–807 的 E 范数包含完整 disk 谱和 half-space 能量；入口、出口的反射/高模均在 cell 方程中。正性、有限能量唯一性、吹胀极限和圆角 fringe 控制支付 η_cell 及 (7.3)。物理面积恢复为 r_p²/k²，与入口值的 q0/k 合起来得到 −q0η_cell/k³；ℓ_p³ 权重未丢失。Y_j(ξ_p)=0 的分量使用绝对归一化误差，不除以零。
   P 809–832 在复 |u|≤ch² 球上先给 Ct_h 的完整迹界，再用 Cauchy 得 Ct_h/h² 的导数界。实际根 u_h=O(h³) 因而只改变 O(ht_h) 的迹。这把孔口质量结论带到用于真实响应的同一根；不是独立几何上的两个极限拼接。

7. **联动 quadrature、被动修正和完整误差。**
   P 836–943 由同一个 H^m 定义 b^m、G^m，并一起收敛。(8.2) 只改变目标系数 c^m=ρ_m(1,i,0)，不改变原入射幅度。完整实对称插值用 rank-two 的 Re/Im c 和精确 optical 标量相容条件，非 rank-one 充分性假设。第三坐标和整个矩阵逆保留。
   孔口测度只要求弱集中加总变差界；(8.5)–(8.6) 没有声称平滑密度在总变差范数中收敛到原子。固定分离 Poisson 核遂控制完整复领及所有远场方向。实际 α_h 满足同根归一化方程，(8.7)–(8.9) 给 Q_m+E_m(h)，同时保留背景。W 只在整张 ∂B 上为零，没有被宣称在整个领中为零。

8. **同一实际 q 的 C¹ 零点、保护面积和正参数 ledger。**
   P 947–1013 使用与近似结论相同的 D_h、α_h、u_h。归一化实际总场 (9.1) 在固定保护帽上满足齐次 Helmholtz 和固定球壁零迹；因此局部 Dirichlet 正则性可以把 H¹ 控制提升到 conormal 的 C¹ 控制。这里不是由 H¹ 收敛无条件推法导收敛，也没有把 lift 的非零体源带入实际总场。
   材料向腔体的法向是 −ω，故 a_m=−q0ρ_m sqrt(3/(4π))>0。极限恰为 a_m(s1+i s2)，而不是一个未定位的横截零点。小 C¹ 误差给出帽内 contraction 零点、全 chart 单射性、真实导数奇异值下界和环带幅值下界；角导数估计与 winding=1 相容，两帽的曲面取向相反。此处明确支付零点存在，不只支付“若有零则横截”。
   P 1015–1075 把局部曲率界与非局部有限片分离、junction 图表合用，才断言完整 tubular radius ≥c_mh²/k；不是单靠曲率推 reach。先定 m，再取所有几何、Schur、传输、残差及零点条件的共同严格正 h 区间，量词与 S1–S4 一致。没有使用 h=0 的非法端点。

**具体未支付的桥梁及对整包用途的影响**

P 1077–1096、S 150–155、RESULT 42–57 和自然报告 86–99 的限制是实质性的，不能省略：

- e_mass,m(h) 只有趋零，尚无相对 h² 的速率；固定 m 时 Q_m 也不会由缩小 h 自动消失。
- 改善 quadrature 时，r_m、通道分离、β 盒、六控制逆和各阈值都可改变。当前 bound 没有给出同一有限实际设计上的 residual/safe-step 证书。
- 完整 Schur 尺度是 t_h²=h^6 exp(−2μ/h)。有界补逆不等于改变实际物体时有界的完整响应逆。
- 本目标只延拓到 G_C，未支付穿过深部材料/腔体的目标延拓，也未提供校正目标范数、非线性控制价格或真实响应余项预算。
- h=0 封闭腔体，完整边界不连通且腔体与外流体隔开；它不能充当合法 CB 对的精确端点。

这些是从种子到闭合的具体缺项，不是本 S 声称已经证明的命题中的反例。因此我没有据“没有速率”判整个有限正参数种子错误，也没有据上界推实际残差的正下界或认定所有修补不可能。对整个对象的可用性边界是：它仍只能作为待 native 验证的同体种子候选，不能作为已完成第二整壁/迭代/原题等全复远场反例的证据。本轮未开展 n41 的实际 source-response/remainder-cost 证明工作。

**额外来源的个人读取边界**

- 原生 fact_get(edce6d1507222d53)：statement 1–135，含完整 part 1（45–61）；另取 with_proof，实际读 proof 1–145，含完整 analytic-input §0（8–108）。这核对完整外 Dirichlet、壁正则性、Green/FF4/法向约定。不声称重读其 1501 行证明的其余部分或力矩/双壁结论。
- 原生 fact_get(c9b870abbc056ca4)：statement 1–80、146–200；fact_get(536348d713ad1b11)：statement 1–94 全文；fact_get(c20a00c4648e849b)：statement 742–821，含完整 FINAL_UNCONDITIONAL_THEOREM 752–821。只核指定 known-body 为球/椭球的 genus-zero 图形类。由此只说明本 genus-one 观察体不在这三项精确类内，不说明所有可能唯一性定理均不适用。native 检索到的接受对象不因其冻结 AUTHOR 文字而降级。
- Ma–Qian–Wu–Zhang 的本地提取原文 literature/papers/Ma_Qian_Wu_Zhang_2211.06836v2.txt，实际读 480–580，含 Definitions 4.4–4.5 和 Theorem 4.6；另打开 [arXiv 版本记录](https://arxiv.org/abs/2211.06836) 和 [v2 PDF](https://arxiv.org/pdf/2211.06836v2) 核对来源。调用的是 analytic Dirichlet 边界延拓陈述，不是该文的 hypersurface 对称性结论。
- Morrey, Multiple Integrals in the Calculus of Variations, §6.6：实际查看 workers/stage11r2b/downloads/morrey_boundary-136.png、-137.png、-138.png，印刷页 260–265 全部。核对 (6.6.24)–(6.6.40) 的边界局部估计、切向 factorial 控制和法向恢复；此前 §6.3 及整书未重读。[原书扫描来源](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf)。此输入只有定性正领宽，不含本对象数值半径或全材料解析延拓。
- n35、n36、710 的来源信用按作者 SOURCE_READINGS 所述保留；本轮没有把其全文阅读信用继承为自己的。新对象的承重传输、环面迁移和同体零点论证均按本 P 全文检查，未用“旧包读过/710 已有零点”代付。C093–C095、C127 及原审 Rethlas 正面机制保留原精确范围，本轮没有重读/重证整库，也没有否定其原审信用。

以上是一项整包意见。未作 fact_submit/gate、作者修补、新证明、数学计算、新 actor、后继任务、外部消息或上传，未读工人私有记忆，未操作 root strategy、模型、账户、Goal 或 2D。main 的 06:15:31 UTC 原宏审锚保持不变；本帮助任务自然返回。
