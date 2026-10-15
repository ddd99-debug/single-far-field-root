# C137 author checkpoint

Terminal verdict: CHECKPOINT.

首轮不可变 packet001 已收到实际独立原生 verdict=wrong（run 20261015T034829Z_009ff7db7299）。特殊球壳族遗漏 confocal 参数归一化，确属定义错误。现已作定向修复，完整局部修订候选冻结为 packet002，等待第二次实际独立返回；不继承首轮“未发现其他缺口”为任何子定理的接受。一般 N/CB 仍未解决。

| 层级 | 作者完成内容 | 证据边界 |
|---|---|---|
| 完整源估计 | 固定参考全核分解；完整的几何/法向/面积误差和参考方程误差；epsilon_src(F)<=C_src delta | 完整作者候选，待独立核验 |
| 原 p 物理排除 | 全 outgoing DtN、非齐次原平面波载荷、有限固定 M_ext、Neumann 响应界；delta<=delta_* 时乘积<=1/2 | 完整作者候选；不借假想同数据求响应界 |
| 实际非共焦多重共振 | 同心参考全核恰为三维；立方对称内壁、真实几何谱缩放、固定截断 F_t；0<|t|<=t_* 时实际重数>=3且乘积<=1/4 | 同一实际几何的完整作者候选；无简单谱假设 |
| 一般 N/CB | 不推广到任意原几何，不沿未经证明的同数据路径传递阈值 | OPEN |

关键已付公式是

    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0R_0(A_0-A_F)u),
    d_A<=128delta, ||JDF^-1DF^-T-I||<=26delta, |J-1|<=5delta,
    A_*(F)=M_ext L_p/(1-M_ext(26+5k^2)delta),
    delta_*=min(delta_geom,1/(256C_ell),1/(2M_ext C_ext),
                1/(4 max(1,C_src) M_ext max(1,L_p)))>0,
    t_*=min(rho/4,1/(4L_1),delta_*/(2C_F))>0.

校准参考现在明确选择 c=0、alpha_1=alpha_2=alpha_3=0、s_-=rho^2、s_+=4rho^2；一般 confocal 陈述不改参数范围。mu 为单位壳 l=1 的首径向特征值，pi^2+1/2<=mu<=pi^2+2；rho=sqrt(mu)/k；E_0 恰为三维，归一化后的 K_0=Delta_S2、P_0(z)=(z+2)^3、Q_0=partial_v^6(K_0+2)^3、gamma=-720k^6。Psi、M0/M1、epsilon_src、C_src、delta_*、t_* 全部使用该同一归一化。固定补谱隙仍为 g0>=1/(2rho^2)。实际变形核保留全部模式，只断言其重数至少三。全部高尾、原单位 p、隐藏流体及同一 e 的两面法向均在修订证明内，整个新包待核验。

M_ext 是在固定参考外域、全 DtN 和明确 H1/反对偶范数下定义并证明有限的逆范数，未数值评估。其余源核、迹、谱与 C4 常数均有定义和有限性来源。这是严格正的符号阈值，不是数值证书，也不声称具有某个已算出的实用数值大小。

唯一首个一般未证箭头：对不在本已支付邻域内的任意原始 admissible 严格嵌套对，排除其完整壳核中满足 S_+partial_nu+e=p 于整个 D_+ 的 e。独立核验是另一个证据门，不把待返回当作通过。

四个原推导检查点、旧 packet001、review_001 全部字节、原 REVIEW_READY.json 与冻结记录均保留；十份修复前工作文件另存 snapshots/pre_repair_002/。REPAIR_002.md 给出旧错误推断、A=k^(-2) 反检验和全部受影响公式。旧检查点中未限定参数的 K/P 识别由该报告明确修正，不追溯改写。C136 packet001 与 §§8A–8D 的证据身份分开；定向历史比较在 DEPENDENCIES.md。原任务全文逐字保存在 ORIGINAL_TASK.md。

作者未调用 verifier8092、Git、Goal、Horizon/Lean、子作者或审查模型。原生 memory_init 和 theorem search 的实际拒绝已记录，未重试或绕过。没有数学数值/符号计算证书；SHA-256 是工件绑定而非数学证明。

交接：外层读取 REVIEW_READY_002.json，核对三个不可变 packet002 的 path/bytes/sha256 后，由唯一单写者提交完整修订对象给既有原生 verifier，最多一个在途。3600 秒是本轮验证排程预留；已安装服务的有效 timeout 未独立暴露，作者未改变它。原 REVIEW_READY.json 的旧字段按 REPAIR_002.md 的说明理解，旧字节不改。作者侧检查不等于独立接受。发布、远端回读及第二次真实返回绑定由外层负责。
