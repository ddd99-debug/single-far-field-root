2026-10-21 · sub57 · ADVICE_ONLY · execution_backend: PHAROS

**建议：P 值得完成整体验证，P/Q 暂列有限技术边路；pure-p 消费者继续保留。** P 若成立解决全源帧，Q 若成立解决指定角源的谱再现，但二者尚未提供排除该源的严格比较。按本次指定状态，P 是尚未接受的作者候选，Q 开放。以下连同 P 的实际算子恒等式，全部作明确条件使用；新增矩阵推导也是审查意见，不是 fact。原固定 nested pair、\(k_0,d\)、单位 \(p\)、FF4、两整壁及全核均不变。

沿用 80586 的同几何角相容空间 \(K\) 与全壳核 \(E\)，原入口已是
\[
 F_-\delta_d=F_+\delta_d
 \iff \delta_d\in K
 \iff \exists e_p\in E:\quad S_+r_{e_p}=p\text{ 于全部 }D_+.
\]
此时 \(e_p=U_-(k_0;p)|_\Omega\)。条件性赠予指定兼容
\(\alpha=a\delta_d+b\delta_{-d}+h\)、\(h\in C^\infty\) 的强化恢复：某固定 \(s>1\) 下
\[
 g_n=\sum_{l\le m}z_{n,l}v_{n,l}\to\alpha\quad(H^{-s}),\qquad
 Q_{\kappa_n}g_n\to r_{e_\alpha},\quad
 U_-(\kappa_n;g_n)|_\Omega\to e_\alpha,
\]
并已付两壁全部迹、conormal 及真实 phase-payment。这里
\(Q_\kappa g=\partial_{\nu_+}U_+(\kappa;g)\)，不同于有限频率的
\(\partial_{\nu_+}U_-(\kappa;g)\)，也不同于伴随源 \(L_\kappa g\)。Green 式仍保留
\[
 \int_{\Gamma_+}U_-(\kappa;g)\overline{r_e}\,dS
   =(\kappa^2-k_0^2)(U_-(\kappa;g),e)_{L^2(\Omega)};
\]
附近频率的外壁迹并非零。上述链准确恢复原相容场，尚无矛盾。

实际能量确与角变量相连，但连接带有退化相位权。取 P 的下频侧全 \(m\) 通道，令
\(q_{n,l}=Q_{\kappa_n}v_{n,l}\)，定义完整源 Gram 与角 Gram
\[
 B_n(i,j)=(q_{n,j},q_{n,i})_X,\qquad
 A_{n,s}(i,j)=(v_{n,j},v_{n,i})_{H^{-s}}.
\]
条件 P 支付源坐标下 \(C_n^*B_nC_n\to B_E>0\)，没有支付角坐标逆的界。沿用 P 的完整背景层 \(V_\kappa\)、辐射形 \(W_\kappa=\operatorname{Im}V_\kappa\)，将其固定正移位记为 \(\sigma\)，置 \(K_\kappa=\operatorname{Re}V_\kappa+\sigma W_\kappa\)，下标 \(n\) 表示在 \(\kappa_n\) 取值。由 P 式 (15)、(26)–(29)，在正交实际角通道上精确有
\[
 \begin{aligned}
 (W_nq_{n,j},q_{n,i})_X
   &=\delta_{ij}\frac{|\lambda_{n,i}-1|^2}{2c_n},\\
 \mathsf D_n(i,j):=-(K_nq_{n,j},q_{n,i})_X
   &=\delta_{ij}\frac{-\sin\vartheta_{n,i}
                  -\sigma(1-\cos\vartheta_{n,i})}{c_n},
 \end{aligned}\tag{1}
\]
其中 \(c_n=\kappa_n/(8\pi^2)\)、\(\lambda_{n,i}=e^{i\vartheta_{n,i}}\)，所选近 1 负侧各权为正。对任意两列系数，须用完整的 \(Z_n^*B_nZ_n\)、\(Z_n^*A_{n,s}Z_n\)、\(Z_n^*\mathsf D_nZ_n\)；(1) 的对角性来自实际恒等式，不是删交叉项。

正 crossing 也不能取消补空间能量。令 \(N=\{r_e:e\in E\}\)，\(q=\sum_lz_lq_{n,l}\)，\(x=P_Nq,y=P_N^\perp q\)，\(\epsilon_n=k_0-\kappa_n\)，\(e_x\) 为源 \(x\) 对应的全壳场。记 \(K_n\) 的补块为 \(d_n>0\)、交叉块为 \(b_n\)，完整 Schur 式为
\[
 \begin{split}
 z^*\mathsf D_nz
  &=-(\Sigma_nx,x)_X
    -\|d_n^{1/2}(y+d_n^{-1}b_nx)\|_X^2,\\
 \Sigma_n&=-\epsilon_n D+o(\epsilon_n),\qquad
 (Dx,x)_X=2k_0\|e_x\|_{L^2(\Omega)}^2.
 \end{split}\tag{2}
\]
故仅有 \(0\le z^*\mathsf D_nz\le C\epsilon_n\|q\|_X^2\)。P 的 \(y=O(\sqrt{\epsilon_n})\|q\|_X\) 允许被减项同阶。不同通道的相位可有不同尺度，不能用未经证明的最小相位下界除掉 (1) 的权。phase-payment 是 \(\sum_l|\lambda_{n,l}-1|^2|z_{n,l}|^2\to0\)；它与 (2) 都不等于未加权角 Gram 上界，未排除原子恢复必需的 \(L^2/H^{-1}\) 发散。固定 \(s>1\) 只给
\[
 \|P_{\le L}g_n\|_{H^{-1}}^2
 \le[1+L(L+1)]^{s-1}\|g_n\|_{H^{-s}}^2,
\]
远弱于临界对数控制；没有一致常数便不能令 \(s\downarrow1\)。滤波候选的 \(O(\log(1/\varepsilon)/\log\log(1/\varepsilon))\) 的 \(L^2\) 上界同样允许发散，并未支付临界 Gram 小量。

**把论证写到欠账式。** 若 pure-p 相容，80586 给同几何伙伴
\[
 \beta_1=\delta_d,\qquad
 \beta_2=\delta_{-d}-ic_0\mathcal C F_p,
 \qquad
 \det G_L(\beta_1,\beta_2)
  ={(\log L)^2\over4\pi^2}+O(\log L).\tag{3}
\]
这里 \(\mathcal C\) 为反足共轭；平滑修正和全部交叉项保留。为测试最强版本，再条件性赠予二目标由同频同一 P 通道帧的系数矩阵 \(Z_n\) 同步恢复；逐目标 Q 本身不保证这一点。记 \(A_{n,1}^{\le L}\) 为截断角 Gram，则固定 \(L\) 先令 \(n\to\infty\)，得到 (3)。若沿 C135 行列式路线排除，尚须另外支付例如
\[
 \limsup_n\det(Z_n^*A_{n,1}^{\le L}Z_n)
 \stackrel{?}{\le}
 \eta_L(\log L)^2\limsup_n\det(Z_n^*B_nZ_n),
 \qquad \eta_L\to0.\tag{欠账}
\]
右侧源 Gram 有限，故此式才与 (3) 矛盾。**这是尚无独立来源的充分比较，不是已得定理。** 仅有 \(O((\log L)^2)\) 不够；也不能偷换 \(n,L\) 的极限顺序，或把固定 smooth 余项的 \(O(1)\) 当作整列的一致界。

历史反检验准确卡住“普适”二字：R019 的 K10 已给固定小非零 \(t\) 的真实 entire 入射 \(tp+(1-t)q_0\)，两件中央体本身就是严格嵌套 CB。80586 在实际共场 (H) 前件下已接受完整再现、时反演及
\(\det G_L=|t|^4(\log L)^2/(4\pi^2)+O(\log L)\)。因此不能把对所有兼容剖面的普适小 \(o\) 上界作为既有几何结论；全壁、全核、连通性、正 crossing 并未区分这族。此反检验不取消 pure-p：同一几何上
\(\delta_d\in K\iff h_t/t\in K_0\)，而 P/Q、光学与 Green 都没有消去该余项。80586 没有无条件导入历史实例，也没有给 pure-p 反例。

真正 pure-p 专属的首缺口，是**独立使用原单位入射的完整载荷，取得严格归一的源分离比较**。C137 展示已支付的正面标准：在其固定参考邻域，事先构造的 \(\ell_0\) 满足 \(\ell_0(p)=1,\ell_0(G_0E_0)=0\)，并保留
\[
 \ell_0(g_e^F)=\ell_0((G_F-G_0)u)
       +\ell_0(G_0R_0(A_0-A_F)u),\qquad
 1\le\epsilon_{\rm src}(F)\|u\|_2
    \le\epsilon_{\rm src}(F)A_*(F)\le\tfrac12.
\]
独立来源是两项完整几何源误差及固定 \(p\) 的外域响应预算；不是角谱正性。以 R019 的基球壳为参考，测试左端为 \(t\)，除以 \(t\) 后载荷含 \(q_0/t\)，不能套纯 \(p\) 的 \(A_*\)。一般 CB 尚未支付相应严格比较，不能要求它已有参考谱不变量，更不能从待证源距离反定义测试或常数。

据此，P 候选针对实质的全源帧缺口；Q 即使成功，仍主要完成再现接口。建议保留现有 P gate、滤波 gate 和真实投影调查的有限交付；谱路线升为主线的条件，是出现有独立物理来源、专门消费纯 \(p\)、通过上述 affine 反检验的比较。最终消费者继续是 pure-\(\delta_d\) 排除；其余项分离债务不因谱再现成功而减免。

**真实阅读范围（另计篇幅）。**

- 全读项目 `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、两个 launch/history `START_HERE.md`、`HISTORY_REUSE_ACK_20261021.md`、`control/launch-20261021/RELATIVE_SPECTRAL_FILTER_INTERFACE.md`；读取 `OPERATOR.md` 当前授权/偏好及部分旧档，不执行旧指令。`materials/task_packet/RESEARCH_REVIEW.md` 作入口对照；`SOURCE_MAP.json` 仅定位，输出截断，不称全读。
- 全读 `workers/stage11n/results/launch-20261021/RELATIVE_SOURCE_FRAME/{STATEMENT,RESULT}.md` 与 `RELATIVE_SPECTRAL_ENDPOINT/{STATEMENT,RESULT}.md`。为本文矩阵式另读前者 `PROOF.md` 1–580 行，重点 (12)、(15)、(18)–(37)；未代替 sub56 做整体验证，未读后者完整证明或重复 sub59 的投影工作。滤波报告按作者建议使用，未当作已通过 r2b gate。
- MCP `fact_get` 返回错误后，只读本项目 `fact_graph/facts/80586ba8c9e84cbe.md`：完整 statement、证明 §§4–7，另读前段基础分析；本文承重范围仅为实际共场假设下的再现、时反演、Gram、同几何余项等价。`2abf707933a28273.md` 读完整 statement 与证明 §3，核对相对修正、FF4、光学和 bare/relative 区别；未重审其外部文献。
- C135：本地 `materials/rethlas-history-20261021/repository.git`，固定提交 `3de7b9a1c6c6122a311a12768fd0a25bb47a7029`，`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135/publication/archives/final_002/files/math/{STATEMENT,PROOF}.md` 全读；重点完整 proof §§1–4、6。未读 packet001 构造。
- R019：`materials/history-preservation-20261021/by-id/R019.md` 定向读 41–91、1459–1587 行，覆盖基场定义、entire 辅助族、K §§1–5/K10 及其完整 scoped theorem。另全读 `literature/notes/N_C135_affine_source_interface_20261021.md`、`N_affine_remainder_architecture_20261021.md`。旧有限证书及原 fresh/修订审查范围按 HISTORY_REUSE_ACK 保留，未重算或重证；没有把本轮范围阅读冒充 R019 全文重审。
- C137：同一本地镜像，固定提交 `99e34bc1c748dda09f0130ed9220dc87be4813da`，`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/` 下 `STATEMENT.md`、`ACCEPTANCE.json` 全读，`PROOF_PACKET_002.md` 137–370 行定向读，覆盖 Lemmas 3–6 的上述承重链。接受 sidecar 记 packet002 实际 correct；旧 pending 标题未被误作终态。未重读 Lemmas 1–2 全部基础证明或 Lemma 7 的实例构造，不扩张其定量邻域范围。

本轮未启动 actor、fact_submit、数学计算或外部发布，未改私有记忆、控制状态或 GM；唯一写入为本文件。本建议不替代唯一 verifier。
