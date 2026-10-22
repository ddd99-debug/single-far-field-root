**已知 collar 内的共同保核流｜sub55｜ADVICE_ONLY｜2026-10-21**

结论：候选公式保核正确；承载完整 Green 循环的全维实际 germ 域允许去掉 C151 的源面切向约束及其逆角因子。它是 C151 投影逆去掉切面限制后的环境版本；C149 已给等价有效图面的无角保核运输。公式并不等于平移，却尚无比 C149 更长的完整历史；**停止把这个具体消费者当作 N 推进，目前不建议派 worker。** 以下推演未经新 gate。固定 PROBLEM/GUIDANCE/UNIQUENESS_ONLY，不涉及 C158 或完整 Xi 内盘。

令 \(a=v-Y(t)\)，点积为复双线性，\(|a|^2=a\cdot\bar a\) 为 Hermitian 平方范数。把 \(\mathbb C^3\) 视为 \(\mathbb R^6\)，有
\[
 V=P_{\bar a}Y',\quad P_{\bar a}=\bar a a^T/|a|^2,
 \qquad \dot H=2a\cdot(V-Y')=0,
 \qquad |V|=|a\cdot Y'|/|a|\le |Y'|.
\]
这是约束 \(a\cdot V=a\cdot Y'\) 的唯一最小范数解；平移多出的 \(Y'-V\) 在该约束的核内。对实时间的 ODE，向量的复系数没有问题，场在 \(a\ne0\) 处实光滑。初始 \(|H|\ge\gamma>0\) 保证 \(|a|\ge\sqrt\gamma\)，中心根逐条保持 \(R_t=R_0\)，两根不交换，根号与相位 \(\sigma\) 不混同。

源 collar 必须理解为携带实际 \((U_+,U_-)\) 的匹配图册；将同一个投影向量场提升到每一 germ 页。初始匹配的边由 ODE 唯一性继续匹配，投影重合而标签不同的页仍分开。必须整条 homotopy 留在这些已知页内，不能用所得目标场反过来支付源。负相位保持实际 sharp，两相位及其恢复的实／虚场全部保留。

**切向条件的准确来源是 C151 Statement 4／Proof §8：**在那里要求源留在固定解析等值面，故增加 \(n\cdot V=0\)，并出现 \(d_n^{-1}\) 与 \(\tau_n^{-1}\)。本流一般不满足它，不能继承“仍在该等值面”的结论。C149 的完整循环同调与 Green 论证没有这个要求；在全维源域内可以改变承载面。[S1–S3]

实际形式必须用
\[
 \eta_\sigma=\Phi_\sigma\iota_{\nabla U_\sigma}\mathrm{vol}
 -U_\sigma\iota_{\nabla_v\Phi_\sigma}\mathrm{vol}.
\]
它在根提升域上是闭合的全纯二形式，因而也是闭合的实微分形式；Stokes 的实 \(C^1\) 拉回不要求流全纯。要评价移动后位置的实际 \(U,\nabla U\)，拉回完整面积二向量；不能只搬原法向密度，也不能宣称 \(U\circ F_t\) 仍满足旧坐标的 Helmholtz 方程。[S3]

保核不等于沿 \(t\) 的周期数值恒定。须冻结源循环，以 \(2M\rho+\rho^2<\gamma/2\) 取目标球，再细分路径，使整段扫面在固定目标重叠上无核零点。根以近一分支延续，闭形式才给完整 germ 匹配。整个循环满足 \(\partial B_{st}=\Xi_t-\Xi_s\)；逐面边带只在映射、页、根、定向相同处相消。保留原 \(I_\sigma(Z_{out})=p_\sigma\)、\(I_\sigma(\Xi)=-U_\sigma^G\not\equiv0\) 校准，不把 Xi 填零；原两壁比较三链若也搬动，须另核其整个像留在已付域。[S1]

质量有额外账。秩一投影的微分给 \(\|D_vV\|_{\mathbb R}\le |Y'|/|a|\)。记沿实际全支撑
\[
 S(t)=\sup|V|,\quad r(t)=\inf|v-Y(t)|,\quad
 E(T)=\int_0^T |Y'|/r(t)\,dt.
\]
实 Jacobian 满足 \(J_mF_T\le e^{mE(T)}\)（面取 \(m=2\)，已有三链取 \(m=3\)），故
\[
 \mathbf M(\Xi_T)\le e^{2E(T)}\mathbf M(\Xi_0),\qquad
 \mathbf M(B_{0T})\le\mathbf M(\Xi_0)\int_0^T S(t)e^{2E(t)}dt.
\]
均按页、重数计完整实质量。Green 加权界还乘已知紧源域上的 \(\|U_\sigma\|_{C^1}\) 和核界，不能声称加权质量不变。这里没有承载面角分母；\(r\) 也不必随 \(H\to0\) 消失。但逐次固定 \(r\ge\delta_j\) 不能代替全程 \(\sum E_j\) 与源余量的控制。

仅用 \(S\le|Y'|\)，源移动量仍由目标弧长支付，和 C149 的短平移相同。平移还具有 \(J_m=1\)，其确切位移只取决于 \(Y(t)-Y(0)\)；本流的瞬时最小速度不保证累计位移优于这个净位移。已付两壁/source 估计与 \(\nabla P(Y)\cdot Y'=0\) 尚未给全部实际源的 \(a\cdot Y'\) 小量界。

更直接的瓶颈检查来自真实有限软帽。轴上 \(v=A+h\nu+i\theta t\)，置 \(d=b-h>0\)、\(s=b-\theta>0\)、\(\epsilon_h=\theta-h=d-s\)，并令 \(u=x'(b)\)。对横向叶坐标 \(b_N=v_\nu+i v_t\)，直接代入得到
\[
 \dot b_N^{\rm flow}
 =\frac{(d+s)(du-s)}{d^2+s^2}
 =(u-1)+\frac{\epsilon_h(d+su)}{d^2+s^2},
 \qquad \dot b_N^{\rm tr}=u-1.
\]
帽参数趋小时两者同趋 \(u-1\)，且原件给 \(1-\Re u>0\)。环境流主要省掉沿叶位移，没有消除耗用旧横向半径的主项。[S3] 此极限只作预算诊断，不替换固定帽、不删除非轴面，也不是否定所有可能的有限改进。

一个准确的额外几何条件是：在**事先已知**、半径 \(\rho_A\) 的完整带标签源套管内，对所有源及所考察目标段独立证明
\[
 |(v-Y)\cdot Y'|\le\beta(t)|v-Y|,\qquad
 \int\beta(t)dt<\rho_A,
\]
并给全程有限的 \(E\) 与场范数。几何含义是相对源方向与 \(Y'\) 近乎双线性正交；要算严格增益，目标段还须超过平移的已证阈值。这才以较小投影预算保持整条轨迹在原套管；各源余量不同时须逐个使用原图册余量。一般 CB 及当前原两壁／旧叶条件尚未支付这种完整源族的独立约束，未来 collar 更未支付。没有先取得此类具体物理不等式，就不为“再证局部 flow”重开消费者。

---

**真实来源与本次定向回读（不计正文）**

仅使用本项目固定镜像 `materials/rethlas-history-20261021/repository.git`。记 `B(n,t)=research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_n/activations/t/publication/archives/`，以下文件相对此目录；原审范围沿用 [SOURCE_CYCLE_REPRESENTATION_INTERFACE.md](SOURCE_CYCLE_REPRESENTATION_INTERFACE.md) 的完整来源卡，不把新推演登记为事实。

- **S1｜C149**：commit `b8524b5590efde171e0146d1332db866cdf2d07b`，`n=149,t=20261019T054305Z`，`candidate_003/files/math/review_002/STATEMENT.md` 全文，`PROOF.md` 第1–420行定向回读，特别 E8–E10、两壁三链、共同目标球及 working 5B 的 (29)–(32)。原接受仅 A–D；本次未重审内嵌祖先或接受 payload。
- **S2｜C151**：commit `7de56cf2d0482149f1139a88f9949354986068aa`，`n=151,t=20261020T080540Z`，`candidate_001/files/math/review_001/STATEMENT.md` 全文；`PROOF.md` 本次重点回读 §§1、3、6–9，§8 第280–342行包含额外切向约束、cutoff、局部源余量与扫面匹配，§9 保留原 Xi 与短区间。原审不含未来源族或更长完整 Xi 历史。
- **S3｜C150**：commit `173d99f711afff7e0bc70d22aaeec05fb57dbcbf`，`n=150,t=20261019T102211Z`，`candidate_007/files/math/review_007/PROOF.md` 第2743–2976行回读：全 Green 形式、两相位校准、原源图册 gauge (24)、有限软帽及完整实质量；另核第2778–2802行的 `1-Re x'(b)>0`。本次新增流与 Jacobian／横向速度公式是上述资料上的直接审查推演，不冒称该原文已有。
- 约束核对：`PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`；OPERATOR 仅当前授权／偏好。此前阅读与审查绑定沿用上一接口，不整库重证。

唯一写入为本文件；无 actor、fact_submit、数学计算、私有记忆读取、共享状态修改或外部发布。
