2026-10-21 · sub59 原生接续 · ADVICE_ONLY · execution_backend: PHAROS

以下新推理均为 advice，只有 worker/native gate 可使之成为前件。固定原完整 pair、$k_0,d$、unit $p$、FF4、全部共振及 badspace。r2b 的两球正则化估计尚不作为事实；不重复它或 stage11n11 的全壳源帧任务。近频率只作同一 pair 的算子测试，不增加测量或近频同数据假设。

$E$ 为原完整壳 $\Omega=D_+\setminus\overline{D_-}$ 的全 Dirichlet 共振核，$m=\dim E$。以下固定非零 $\alpha=a\delta_d+b\delta_{-d}+h$，$h\in C^\infty(\mathbb S^2)$，并满足 $R_{k_0}\alpha=\alpha$。

**判断：整体投影提供了真正可用的范数控制，但尚未证明指定端点恢复。** 它允许把最终估计中的逐列 $\varepsilon_j^{-1/2}$ 损失换成一个整体源泄漏问题；退化尺度仍藏在完整矩阵中，不能称损失已自动消失。$L^2$ 正交性也不给 $H^{-s}$ 收缩性。

沿指定接口记
\[
 \mathcal Q_k=\Re B_{c,k},\quad D_k=\mathcal Q_k+W\ge\eta I/2,\quad
 M_k=T_kD_kT_k^*,\quad Z_k=T_kW^{1/2},\quad A_k=M_k-Z_kZ_k^*.
\]
其中 $P=1_{(-\infty,\eta)}(\mathcal Q_{k_0})$、$W=P(\eta I-\mathcal Q_{k_0})P$，$0<\eta<1$。所有有限矩阵作用于原 badspace $PX$，不删 $W$。取足够小的固定 $0<\delta<\pi/2$，使 $R_{k_0}$ 在弧 $-\delta<\arg\lambda<0$ 无谱，定义
\[
 \Pi_k=1_{\{e^{i\theta}:-\delta<\theta<0\}}(R_k).
 \tag{1}
\]
这使用 $R_k$ 的整块谱投影。旧负谱在 $k_0$ 有限，可留在弧外；趋 $R=-1$ 的分支也在弧外。范数连续性使弧内通道确实趋 $1$。目前仅有 $\operatorname{rank}\Pi_k\le\operatorname{rank}W$，可能为零，不能写成 $m$。单用 $1_{(-a,0)}(A_k)$ 会混入趋 $-1$ 的分支。

**投影与逐通道 resolvent 的准确关系。** 以下暂省 $k$，令
\[
 \mathscr R_x=(M+xI)^{-1},\qquad K(x)=I-Z^*\mathscr R_xZ.
\]
对弧内每个不同的负特征值 $-\varepsilon_i$，选 $B_i$ 的列为其实际源 $Z^*v$ 的一个基；它们在 $\ker K(\varepsilon_i)$，但须另保留上述 $R$ 的弧筛选。设
\[
 Y_i=\mathscr R_{\varepsilon_i}ZB_i,\quad Y=[Y_i],\quad
 G=Y^*Y=\bigoplus_i B_i^*K'(\varepsilon_i)B_i>0.
\]
于是精确地
\[
 \Pi=YG^{-1}Y^*,\qquad g=\Pi f=YG^{-1}\ell,\quad \ell=Y^*f.
 \tag{2}
\]
不同 $i$ 的 $L^2$ 交叉块为零来自自伴正交性；负阶 Gram
$H_s=Y^*(I-\Delta_{\mathbb S^2})^{-s}Y$ **不**随之分块：
\[
 \|g\|_{-s}^2=\ell^*G^{-1}H_sG^{-1}\ell.
\]
这保留全部跨通道消去，不能改成各列范数之和。矩阵 resolvent 的原始机制可参照 Liaw–Treil 的 Lemmas 3.1–3.3；它们不提供本问题的端点角估计。[原文 v3](https://arxiv.org/abs/1806.08856v3)

令 $F_\tau=\mathscr R_\tau M,\ f=F_\tau\alpha$。按作用次序，$g=\Pi F_\tau\alpha$ 是**滤波后投影**；真正先投影后滤波的 $F_\tau\Pi\alpha$ 一般离开通道空间，因为
\[
 [\Pi,F_\tau]=\tau\mathscr R_\tau[\Pi,ZZ^*]\mathscr R_\tau.
 \tag{3}
\]
也不能把逐通道滤波换成一个公共参数：
$\mathscr R_\tau ZB_i=Y_i+(\varepsilon_i-\tau)\mathscr R_\tau Y_i$。
不同特征值尺度必须保留。

更具体地，置 $q_{\alpha,k}=T_k^*\alpha,\ b_\alpha=W^{1/2}q_{\alpha,k}$，
$r_k=\mathcal Q_kq_{\alpha,k}$。兼容性给 $r_{k_0}=0$，局部参数可微性给 $r_k=O(|k-k_0|)$。完整输入满足
\[
 f=\mathscr R_\tau Zb_\alpha+\mathscr R_\tau T r_k,
\quad
 \ell_i=\frac{B_i^*K(\tau)b_\alpha}{\tau-\varepsilon_i}
       +B_i^*Z^*\mathscr R_{\varepsilon_i}\mathscr R_\tau T r_k.
 \tag{4}
\]
第一项在 $\tau=\varepsilon_i$ 取导数极限，无真极点。第二项不能因 $r_k=O(|k-k_0|)$ 就删去；其放大及与第一项的抵消都在式中。令 $\Psi=T_k^*Y$，投影后的准确源误差是
$T_k^*f-\Psi G^{-1}\ell$；其中 $\Psi^*\Psi$ 的所有交叉块也须保留。

**退化发生在哪里。** 正补全与 $T_k$ 的稠密像给有界有限列算子 $U_k=M_k^{-1/2}Z_k$，并有
\[
 \begin{split}
 K_k(0)&=I-W^{1/2}D_k^{-1}W^{1/2},\\
 K_k(x)&=K_k(0)+\mathcal H_k(x),\qquad
 \mathcal H_k(x)=U_k^*x(M_k+xI)^{-1}U_k\downarrow0.
 \end{split} \tag{5}
\]
这里 $x\downarrow0$；有限维并不给 $\mathcal H_k(x)$ 的幂次速率。若 $P_0$ 投影到 $\ker K_{k_0}(0)$，真正约化仍是
\[
 P_0K_kP_0-P_0K_kP_0^\perp(P_0^\perp K_kP_0^\perp)^{-1}P_0^\perp K_kP_0;
 \tag{6}
\]
补块逆限于 $P_0^\perp PX$；不是只保留核块。其后仍须区分近 $1$ 与近 $-1$。即使 r2b 的估计成立，对 $b_0=W^{1/2}T_{k_0}^*\alpha$ 也只先得到
\[
 b_0^*\mathcal H_{k_0}(\tau)b_0
 =\int_0^\tau\|f_{x,k_0}\|_2^2\,dx
 =O(\tau L_\tau^2),\quad
 L_\tau=\frac{\log(1/\tau)}{\log\log(1/\tau)}.
 \tag{7}
\]
这不控制整个共振核的矩阵。全 $E$ 中没有 tempered 整体延拓的 germ 方向仍可通过非对角块、式 (6) 和 $G^{-1}$ 进入；有限源系数收敛不能支付这些项。

若需要决定负侧，新增物理检查应来自**同一全壳 Green 恒等式**。对可表示的兼容源，形式微分的候选 crossing form 是
\[
 (\dot{\mathcal Q}_{k_0}q,q')_J
 \stackrel{?}=2k_0\int_\Omega e_q\overline{e_{q'}}\,dx.
 \tag{8}
\]
其来源是 $(\Delta+k_0^2)\dot U_-=-2k_0e_q$，内壁微分迹为零，外壁配对给右端；转回 $q=T^*\alpha$ 必须用完整 $S_+^*$ 修正。应由原壳源 worker 核实全核对应、符号及非 tempered 方向的延伸，不能预设，也不能把 $\ker\Re B_c$ 全当壳共振核。即使该式在真共振核上为正，只确定从 $k<k_0$ 的负侧 crossing，不支付式 (5)–(7) 的速率。

**唯一建议的新 worker 估计：整体源泄漏。** 条件使用 r2b 将来实际 gate 的 (3)–(4)。对每个指定兼容 $\alpha=a\delta_d+b\delta_{-d}+h$，证明存在固定 $\beta,\gamma,C>0$ 及同侧 $k_n\ne k_0\to k_0$，使 $t_n=|k_n-k_0|,\ \tau_n=t_n^\beta$，并且对式 (1) 的整个投影有
\[
 \boxed{\rho_n:=\|T_{k_n}^*(I-\Pi_{k_n})f_{\tau_n,k_n}\|_J
       =\|T_{k_n}^*f_{\tau_n,k_n}-\Psi_nG_n^{-1}\ell_n\|_J
       \le C t_n^\gamma.} \tag{9}
\]
这是待证的新前件，不是由 sourceframe 或相位计数得到的结论；不要求各 $\varepsilon_i$ 同阶，也不预设 $\operatorname{rank}\Pi=m$。

它确实足够：正交性给 $\|g_n\|_2,\|(I-\Pi_{k_n})f_n\|_2\le CL_{\tau_n}$。用小球界控制后者前 $N$ 次球谐、用 $L^2$ 控制尾部，可得每个固定 $s>1$
\[
 \|g_n-\alpha\|_{-s}\le C_sL_{\tau_n}^{1-s}
  +C e^{N\log(N+1)+CN}\rho_n+C_sN^{-s}L_{\tau_n}.
 \tag{10}
\]
球心不在原点时保留相位乘子即可。取 $N=\lfloor\xi L_{\tau_n}\rfloor$、$0<\xi<\gamma/\beta$，三项皆趋零；没有逐向量 $\varepsilon_i^{-1/2}$。仅有 $\rho_n\to0$ 时，式 (10) 还不能给出这样一个固定 $s$；仅有归一化夹角趋零也不够支付增长的 $\|f_n\|_2$。

因此新机会是式 (9)，当前未控项也精确是式 (9)。若 n11 另行核验通道数至多 $m$，才接回原 Q 的通道上限。允许 $L^2/H^{-1}$ 发散；R019/80586 的全部 smooth 余项和时间反演修正始终进入同一个 $f$。没有端点光滑性、原子秩一、纯 $\delta_d$ 排除或 CB 唯一性结论，亦不用 bac853 裁决本谱问题。

**实际阅读范围（另计篇幅）**

- 全文：指定 `control/launch-20261021/RELATIVE_SPECTRAL_FILTER_INTERFACE.md`；`PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`；两个 launch/history `START_HERE.md`。`OPERATOR.md` 读取当前授权、偏好及返回中的历史段落，历史长段返回截断，未声称全文读或执行旧阶段指令。
- 全文：`workers/stage11n/results/launch-20261021/RELATIVE_SPECTRAL_ENDPOINT/{SOURCE_SCOPE,STATEMENT,PROOF,RESULT}.md`。LP14/ACH19 仅沿该 SOURCE_SCOPE 的实际阅读和适用范围登记；本轮未重读它们原文，也未把 phase-count 或未指定物理场收敛当角端点恢复。未读 n11 的未完成证明或 r2b 私有工作。
- 原生 `fact_get(with_proof=true)`：取回 `2abf707933a28273` 的完整载荷，实际读完整陈述及证明 §§1–8；§9 和来源附录本轮未全文阅读。完整读取 `80586ba8c9e84cbe` 的陈述与证明。显式项目参数首次调用报错，省略参数后由已固定项目连接成功；没有改变配置。公开 `R019_CERTIFICATE_SCOPE_AFTER_GATE.md` 全文只作范围核对，未重审 R019 的完整证书。
- 共享 `gm_search` 查负谱投影／Birman–Schwinger／角 Sobolev，只使用返回的既有范围提示；未把 GM 当事实，未写 GM。Matlas 的定向 resolvent／投影查询没有返回可直接使用的目标定理，随后检索原始论文。
- **新增原文**：Constanze Liaw–Sergei Treil, *Matrix Measures and Finite Rank Perturbations of Self-adjoint Operators*, [arXiv:1806.08856v3](https://arxiv.org/abs/1806.08856v3)，2019-05-23；出版 [J. Spectr. Theory 10 (2020), 1173–1210](https://ems.press/journals/jst/articles/17202)，DOI `10.4171/JST/324`。读 §§1–2、§3 的 Lemmas 3.1–3.3 及完整证明；只定位 Theorem 3.4，不调用其边界值结论，也未读后续谱平均／互奇异性证明。所用 bounded finite-rank 情形对应其 $A=M,B=Z,\Gamma=-I$；非循环补空间上扰动为零，因 $M\ge0$ 不贡献负谱。原文严格保留矩阵乘法顺序；这里的投影／导数 Gram 公式由本文有限列恒等式直接展开，未冒称其论文已给实际 $k\to k_0$ 的恢复估计。保存 `literature/papers/1806.08856v3.{pdf,txt}`，只提取一次。arXiv 页面确认 v3；定向勘误查询未定位另项，不作穷尽声明。
- Davis–Kahan 只定位出版页／摘要；AMS PDF 获取失败，另一个旧链接实际返回无关 IEEE 浮点稿，未将其计作谱论文阅读或援引 theorem。2010.15102、1405.4910 等只作检索线索，未导入定理。
- 本次只写本报告并保存上述公共原文；未启动 actor、提交事实、运行数学计算、读取私有记忆、修改 Goal／分工／控制记录或向外发布。
