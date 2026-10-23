R49 全包独立意见 — ADVICE_ONLY

审读者：sub81。日期：2026-10-23。对象：stage11r2b R49，AUTHOR 5fb96e13946b0efa，以及完整自然报告 20261023T120150Z / GM 37a179f7b91049ff。

**在所声明的原生前件范围内，本次独立全包审读未发现实质证明错误。** R49 的主要新增内容是：用一个额外的、事先选择的实源行偏置，在原径向构造中资格化一个实际有限设计、正 h 的成员，使其真实外壁光学矩 M 严格非零；随后在同一成员上排除两种光学泛函的全部非零实线性组合，并证明通过标量通量条件的实际平移 profile 仍不能完成全域继续。它没有解决一般普通双壁余核，也没有资格化已有 ac6 first-H 的冻结成员。本意见不是 fact、native verdict 或 gate release。

本次从头阅读了完整 S、P1–P9、RESULT、源/参数/费用/量词账、SELF_AUDIT 和完整自然报告；不是继承 sub74 对 R48 的审读信用。原生重新获取的作者 evidence 与完整 WHOLE_EVIDENCE 逐字相同；六个承重 fact 的完整原生对象经规范化 JSON 比较均与作者冻结源一致。正文和自然报告的全部字节绑定及精确阅读范围列于 [阅读与哈希账](R49_WHOLE_READ_HASH_LEDGER.md)。所有原稿均保持原样。

| 全包结论 | 本次评估 | 准确边界 |
|---|---|---|
| S1–S7：实际光学恒等式、完整源公式及固定成员符号证书 | 推导、法向、共轭、FF4 常数相容 | 证书须在该固定成员的同一 h 上实际满足；包内未评价任意旧冻结数据 |
| S8–S9：新初始成员上 M<0，且任意指定初始精度可达 | P3–P5 的相容选参及物理实现链闭合，未发现遗漏一阶项 | 允许在冻结前选 epsilon、有限行/路由和 h；不提供跨设计统一费用 |
| S10：c=Pi/M 的实标量修正及价格 | 符号、上下界和解析 profile 范数正确 | 只支付一个通量标量及该速度的有限延拓费用 |
| S11：两种光学泛函的实跨度被排除 | 两个实际平移测试足够；没有借用增广控制的分类 | 不分类全部普通双壁 annihilator |
| S11a：同一标量 profile 的全 G_D 继续失败 | P8 在 native16b7 的已付静止深度及本成员实际 access 上成立 | 不覆盖一般外壁 profile；不推出 master-X 正距离或价格下界 |
| S12–S14：完整普通伴随及共振兼容条件 | incoming 跳跃/转置、全部核与 master 连续性均保留 | 只是准确条件；没有求出一般伴随或证明不存在 |

实际资格化的是以下成员，而非一个抽象自由源。外体 B 固定为大半径 32/k、管半径 8/k、轴向 d 的原环面；C 保持原 be009 内移 collar。内体由位于 x0=(32/k)e1 的一个 z1/k 球形腔、全部有限实源行对应的管道、完整口和圆滑边界构成。保留完整三维 k² 腔核和六个实调谐控制。新增的正径向 sentinel 行位于 y_*，其直通道与半径 4/k 的流体球 K_* 被控制支撑避开。偏置、离散化、路由、Gram/load/A 和所有阈值均在选定正 h 之前固定；实际 U_D、q_D 和两极零点图都在同一个六方程根上取得。这里的存在性资格不识别旧 R47 的任意未列明参数，也不与 ac6 冻结几何建立同体等式。

最承重的新步骤是 P3 的二阶被动修正。令 w0=(partial_d-ik)U_B；它的入射部分严格抵消，完整外壁迹为 q_B f0，其中 f0=N·d 是实函数。原 collar 上的继续给出 h0=w0|Gamma_C。对原实列作

\[
H_\epsilon=H_0+\epsilon(P_C\operatorname{Re}h_0,
                                  P_C\operatorname{Im}h_0,0),
\qquad c_0=(1,i,0)^t .
\]

于是 V+H_epsilon c0=W+epsilon w0。薄壳外通量的一阶项是 epsilon Im integral f0|q_B|²，严格等于零；二阶项是 gamma epsilon² a²，其中 a=||F0||_2>0。以同一完整列形成的原 load 和 Gram 因此满足

\[
\operatorname{Im}(c_0^*b_\epsilon)+kE_\epsilon
   =k\epsilon^2\,a^2/(16\pi^2),\qquad
\rho_\epsilon=1-\epsilon^2\,\frac{a^2/(16\pi^2)}{E_\epsilon}.
\]

这不是“误差很小所以被动性近似成立”的论证。它解释了为何物理实切向源偏置在一阶存活，归一化只改二阶。取 epsilon a<=b/16 后，rho>=224/225，FF4 修正误差不超过 epsilon a/15。所用薄壳的非共振由实际 delta 的一维 Dirichlet 能量界证明；没有把这一性质传给大的钻孔壳 Omega。

P4 将偏置还原为有限实行：原 cells 的积分行加 epsilon 倍实 h0 行、任意小的分离扰动，以及正 sentinel 行。物理面积没有消失。全部列通过同一 Poisson kernel 的源导数界在固定 N 范数中近似；epsilon 先定，zeta 后定，路由及其长度再定，beta_p 随实际行和长度确定。小行可能产生很大的有限 |beta_p|，但随后同一个 h 同时满足所有半径正性和误差阈值；未声称这一步有统一尺度。

完整 G_m>=g_*/2 的保持、原 b_m、rho_m 与实对称 A_m 的插值使用同一套列。P4.8 的兼容条件正是 Im(c_m^*b_m)+k c_m^*G_m c_m=0；它保证整个 3×3 实对称插值存在。c_m,3=0 是理想目标向量的选择，不是删除第三方程；实际 t_h alpha_h 的第三分量允许非零。

P5 对 native428 的 I1–I6 给了实际常参数族，而非把“径向”当成输入证明。完整腔核、六控制 Gram、控制避开 K_* 与径向通道、有限路由的正间距及正规端、literal 距离管与圆滑函数、sealed kernel、完整 Gram/load/A 和 nesting 都逐项有来源。t_h=h³ exp(-mu/h) 的全物理方程保留 lifts 与 background 的相反体源；Z alpha_h=b_h 才使其抵消并恢复原单位平面波的齐次总场。这一点不能由自由列组合替代。

我特别核对了实际同根误差的三项：

\[
E_N(h)=C_{\rm bg}K_{0,\rm src}h^3
       +e_H(h)\|c_m\|
       +(\|H_m\|+e_H(h))e_c(h).
\]

第一项来自完整 background，第二项来自所有 aperture 的质量误差与有界 TV/源点变化，第三项来自完整 Gram 和 load 对实际三系数的影响。不是把光滑口密度宣称为 TV 收敛到原子。将 native Y_plus 和 be009 复 collar 合成最大范数 N，有各自分离的同一 Poisson kernel 界支撑；主观察 X 没有改变。两极 C1 conormal 的升级使用固定保护 collar 上的齐次 PDE 和 Dirichlet 正则性，并非仅由 H1 收敛推断法向收敛。

有限离散被动误差和实际转移误差各小于 epsilon a/16，加上 epsilon a/15，总和为 23 epsilon a/120<epsilon a/4。N 中的 eta 精度另由 P4.4 支付。选 h 时同时交所有 root、几何、Gram、完整场和 C1 图阈值；每个误差在此固定有限设计下趋零。这足够证明所声称的初始存在性，不是原目标要求的冻结状态更新阈值或不变类闭合。

P1–P2 的符号和完整源审查给出

\[
\lambda_D=i(q_B+(\Lambda^+-\Lambda^-)T),\qquad
\ell_D(T)=-\Pi,\quad \ell_B(T)=\Pi,\quad
M=-\beta\operatorname{Re}\!\int F_0\overline{F_T}.
\]

Lambda^- 始终是 incoming exterior map；其与 Lambda^+ 的伴随关系来自完整双线性 reciprocity。真实外形导用 q_B，而不是 r_D。F0=ik(omega·d-1)F_B，a>0 由原体的非零散射及 Rellich 得到。把两个实际 FF4 源公式代入 S5 得到 S6 的 q_B(x)conjugate(q_D(y)) 和 J(y-x) 核；没有漏 4pi 或反转共轭。于是 F_T 接近 +epsilon F0 确实给 M<0，而 Pi>0。

固定成员的严格证书 |M_m|>beta a E_N(h) 也正确，但其 E_N 必须是该同体、同根、同 h 的完整上界。包中实际口质量模量是定性趋零量，未给数值评估；证书的写出不等于任意已冻结成员通过。M=0 仅是一个矩为零，不能推出 delta_B 恒零。将初始偏置取负可单独资格化相反的 M 符号；没有给连接两成员的同设计连续路径，也没有因此构造 delta_B 恒零的成员。

P6 的两个测试是真实原场平移响应：

| 实际测试场 | ell_D | ell_B |
|---|---:|---:|
| w_D0=(partial_d-ik)U_D | 0 | -M |
| w0=(partial_d-ik)U_B | M | 0 |

因此 u ell_D+v ell_B 若同时消灭完整两个普通实 lane，就有 vM=uM=0。M 非零排除其非零实跨度；没有使用 A36 额外 balanced imaginary profile 强迫的常数锁定。标量 c=Pi/M<0 的上下界 9epsilon/40 与 25epsilon/24、解析 Fourier 范数 |c|exp(rho_a)2^m，以及 |c|<=25e/(18a) 都与 beta=2gamma 一致。完整外法向速度有有限 Cj 延拓成本，但这里只得到足够小路径参数下的合法速度实现；没有证明单位步修正、净残差下降或内壁价格。

P8 的全域继续反检验是独立的实质结论。我从原生 fact16b7 重新读取了完整声明和 P4–P5；此处只把其已接受的静止 W3 on all G_(3/k) 当作承重深度，随后核对 R49 自己对标量情形的论证。对 H_c=U_B-cw0，W_c=W3-c(partial_d-ik)W3 定义在这个已付域。假如 H_c 能继续到全 G_D，则局部微分算子 J=x1 partial_x2-x2 partial_x1 与 Helmholtz 对易；JH 在外域为零，所以在连通 G_D 上为零。这不要求 G_D 能旋转，也没有平均钻孔域。

K_* 中每个相关纬圈弧连通且包含其 meridian 点，因此 H 的值构成整个 C_(4/k) 上的轴对称齐次 core。实际正宽径向通道使外域 germ 与 K_* 在 3/k<r<4/k 内相接；不能用“G_D 连通”代替这个交域 access。该完整环形 overlap 连通，所以 core 与 W_c 粘为全空间齐次场 Z。Z-p entire outgoing，完整辐射恒等式及 Rellich 迫使 Z=p。但外赤道 y=(40/k)e1 上 f0=0、p(y)=1，而 Z(y)=-c q_B(y)f0(y)=0，矛盾。无需除 q_B，亦无需假设此点 q_B 非零。论证对每个实 c 成立，当然包括同体的 c=Pi/M。

**一处非实质措辞修正建议：** S.md 第163行将无任意全域齐次继续与 S11a 的 Hs 边界像外结论称为 “Equivalently”。在一般逻辑上，P8 实际证明的是前者蕴含后者；反向等价要把继续的完整 Gamma 迹及 up-to-wall 正则性列明。native16b7 P5 已明确保留这个限制。建议改为 “In particular”，或给继续补上相同 Hs 迹条件。P8 先独立证明更强的无继续，再从假定像表示构造被禁止的继续，因此这一用词不使任一所声称结论的证明失效；无需借此扩大成物理 gap。原稿未作修改。

P7 的一般伴随条件也保持准确。incoming layer 的 out-minus-in 跳跃为 -lambda，完整 G_D incoming Dirichlet 修正给零内迹；双线性 Green 与其共轭配对的外 Wronskian 为零，从而得到正确转置。普通实控制恰给两个不除 q 的条件 Re(q_D conjugate(a_lambda))=0、Re(q_B conjugate(lambda))=0。master-X 分离还需要 S13 的实际观察范数界和非零目标配对；墙上连续密度不会自动取得这个界。在 q_D 的零点，点态相位关系更不能代替修正所需的光滑实商。

这里确有三个不同的谱问题。薄原 collar 的 coercivity 只用于原实 profile 的相位独立；全外域 outgoing/incoming 可解性来自完整辐射逆，允许材料内部或 Omega 共振；有界 Omega 的 Dirichlet 问题则须保留全部核兼容及核加入后的两壁 conormal。实际流体中的 Q=B_(pi/k)(x0) 提供了直接检查：sin(kr)/(kr) 的零迹及常法向导数 -k/pi 迫使任何合法迹均值为零，所以常数1不能被齐次求解。Q 共振不推出整个 Omega 共振，作者没有作这个推断。它也不是把常数1设置成真实外壁控制。

对当前完整双壁目标，R49 精确推进了“旧光学 obstruction 是否自动存活”这一接口，并在同一实际成员上展示“通量通过而继续失败”。它尚未提供如下任何一项：旧 ac6/frozen R47 的新矩证书；一般实外 profile 的全 G_D 单值继续及完整 -q_D f_D 实迹；一般普通 master separator 的存在或不存在；实际 nonlinear correction、跨新状态统一价格/再入、可求和完整几何运动，或原题精确不同 CB 对。尤其，S11a 的非像性不是非闭像的闭包排除，不能直接转成 X 中的连续分离泛函或正误差地板。

后续关于一般非恒定相位/余核的问题由 R50 负责；本次没有重复研究或启动后继。若 main 使用 R49，应保留“新的初始实际成员 + 两光学跨度排除 + 该标量 profile 的全继续失败”的整包边界。除了上面的措辞精化，本次未发现需要改动主要证明链的实质缺口。作者状态仍为 unverified，是否进入任何正式审核由既有主流程另行决定。
