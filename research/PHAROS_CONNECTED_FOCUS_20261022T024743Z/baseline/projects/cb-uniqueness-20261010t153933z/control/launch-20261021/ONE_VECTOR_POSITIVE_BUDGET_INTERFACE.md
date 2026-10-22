2026-10-21 · sub56 接续 · ADVICE_ONLY · execution_backend: PHAROS

**判断：单向量预算有效，但不是 stage11a 剩余源缺陷的独立捷径。** $k=k_0$ 处的预算已成为该 probe 的 PROOF (39)，不是本轮新输入。本卡校正源坐标与合同变换，并指出两处不能成立的投影识别；不重做 probe，不提出新 gate。P 已接受为 `fa824ad0821e182d`，唯一前件为 `2abf707933a28273`；`daf802c55518691c` 的全 $s>1$ 正滤波已接受。stage11a 当前整个 source-leakage 推导仍标为 AUTHOR_UNVERIFIED。以下补充推理仅为审查意见。

**有效的单向量观察。** 沿 stage11a 的完整符号，$Q_k=\Re B_{c,k}$，$W=P(\eta I-Q_{k_0})P$，$D_k=Q_k+W$，$Z_k=T_kW^{1/2}$，$M_k=T_kD_kT_k^*$，$\mathcal B=PX$；不把它们与 P 证明中的同名算子混用。对固定兼容 $\alpha=a\delta_d+b\delta_{-d}+h$，置 $q_k=T_k^*\alpha$、$b_k=W^{1/2}q_k$、$r_k=Q_kq_k=O(t)$，$t=|k-k_0|$，$f_{\tau,k}=(M_k+\tau I)^{-1}T_kD_kq_k$，$L_\tau=\log(1/\tau)/\log\log(1/\tau)$。在 $k_0$，$Wq_0=\eta q_0$，故 $b_0=\sqrt\eta q_0$。以 $K_k(x)=I_{\mathcal B}-Z_k^*(M_k+xI)^{-1}Z_k$，准确有
\[
 K_k(0)=I-W^{1/2}D_k^{-1}W^{1/2},\quad
 K_k(x)=K_k(0)+\mathcal H_k(x),\qquad
 b_0^*\mathcal H_0(\tau)b_0
 =\int_0^\tau\|f_{x,0}\|_2^2dx\le C\tau L_\tau^2.                 \tag{A}
\]
这里常数依赖固定 pair、$\eta$ 和完整 $\alpha$，没有全核一致率；非 tempered 核向量未获得该估计。[stage11a PROOF 44–68、402–483；sub59 63–84]

移动到 $k\ne k_0$ 也只得到单向量预算，可以不用假设 $\mathcal H_k(\tau)\simeq\mathcal H_0(\tau)$。写极分解 $T_kD_k^{1/2}=M_k^{1/2}\mathsf U_k$，$\mathsf U_k$ 酉；令 $v=\mathsf U_kD_k^{1/2}q_k$、$u=\mathsf U_kD_k^{-1/2}W^{1/2}b_k$、$\Theta=\tau(M_k+\tau I)^{-1}$。则
\[
 u-v=-\mathsf U_kD_k^{-1/2}r_k=O(t),\quad
 b_k^*\mathcal H_k(\tau)b_k=\|\Theta^{1/2}u\|^2,
\]
\[
 \|\Theta^{1/2}v\|^2
 =\tau\|f_{\tau,k}\|_2^2+
   \|D_k^{1/2}(T_k^*f_{\tau,k}-q_k)\|_J^2\le C\tau L_\tau^2.
\]
因此 $b_k^*\mathcal H_k(\tau)b_k\le C(\sqrt\tau L_\tau+t)^2$。这只是已接受滤波能量的改写，未估计实际谱投影。[daf802 statement (9)、proof (35)–(38)；stage11a PROOF (36)]

**先校正物理源与 crossing。** 将 P 的 outgoing 总 conormal 映射改记为 $\mathcal O_k$，背景层仍记 $V_k$，背景辐射形记 $\mathcal W_k=\Im V_k$。FF4 给
\[
 c_k={k\over8\pi^2},\qquad
 \mathcal W_k={c_k\over2}(Z_k^{\rm bg})^*Z_k^{\rm bg}
             ={c_k\over2}\mathscr H_k\mathscr H_k^*.            \tag{B}
\]
$T_k^*$ 是 incoming 总 conormal，不是 $\mathcal O_k$。以 $\mathcal N_k=T_k^*T_k$、$A_{+,k}=J^{-1}\Lambda_{+,k}^{\dagger}$，正确变换是
\[
 \mathcal O_k=T_k^*S_{+,k}=\mathcal E_kT_k^*,\quad
 \mathcal E_k=I-i c_k\mathcal N_kA_{+,k},\quad
 \mathcal E_k^{-1}=I+i c_k\mathcal N_kA_{+,k}^*.                \tag{C}
\]
理由是 $U_+^{\rm out}(g)=U_+^{\rm in}(S_{+,k}g)$：两边全壁为零，outgoing 球面系数均为 $2\pi S_{+,k}g/(ik)$，其差是零边值 incoming 解。逆式来自 $F_+=-T A_+T^*$ 及酉性所给 $A_+-A_+^*=-ic_kA_+^*\mathcal N_kA_+$（亦等于 $-ic_kA_+\mathcal N_kA_+^*$），无需实频单层逆。

P 的 $V_k\mathcal O_k=\mathscr H_k$、$\Delta_k=Z_k^{\rm bg}\mathcal O_k$、$Z_k^{\rm bg}=S_{-,k}\mathscr H_k^*$，配合 $C_k^*=S_{-,k}^*\Delta_k$，给出完整合同关系
\[
 C_k=\mathcal O_k^*V_k\mathcal O_k,\qquad
 B_{c,k}=\mathcal E_k^*V_k\mathcal E_k,\qquad
 Q_k=\mathcal E_k^*(\Re V_k)\mathcal E_k.                       \tag{D}
\]
最后一步用 $T_k$ 单射、$T_k^*$ 稠密像消去外因子。因而不能写 $Q_k=V_k$ 或 $T_k^*\alpha=r_{e_\alpha}$。在真实壳子空间上，$a=\mathcal E_0q\in N:=\ker V_0$，$e_a=\mathcal L_0a|_\Omega$，$b=W^{1/2}q=\sqrt\eta q$，准确的导数合同是
\[
 (\dot K_0(0)b,b')_J=(\dot Q_0q,q')_J
       =2k_0(e_a,e_{a'})_{L^2(\Omega)}.                        \tag{E}
\]
导数中的 $\dot{\mathcal E}$ 项因 $V_0a=V_0^*a=0$ 消失。P 支付的是此全壳核，以及 $\Re V_k+\sigma\mathcal W_k$ 的完整正补块 Schur crossing；它没有证明 $\ker Q_0=\mathcal E_0^{-1}N$。若实际有 $R_0v=-v$，则 $Q_0T_0^*v=0$，此类方向仍须保留。故不能把 (E) 升为整个 $\ker K_0(0)$ 上的正定 crossing。[P proof (8)–(22)；daf802 (5)；2abf proof (10)–(11)；stage11a PROOF (37)、(40)]

**预算到哪个投影为止。** 令 $P_0$ 投影到完整 $\ker K_0(0)$，$P_1=I-P_0$。真正约化始终为
\[
 \Sigma_{k,\tau}=P_0K_k(\tau)P_0-
 P_0K_k(\tau)P_1[P_1K_k(\tau)P_1]^{-1}P_1K_k(\tau)P_0.        \tag{F}
\]
补块可能含旧负方向，不能改成零或擅称正定。即使赠予其后的正确坐标中 $\Sigma=-t\mathfrak D+H_{\rm eff}$、$\mathfrak D>0$、$H_{\rm eff}\ge0$，且已经把 (A) 转为对应的单向量预算，能够直接推出的只是
\[
 \|1_{[0,\infty)}(\mathfrak D^{-1/2}\Sigma\mathfrak D^{-1/2})
                 \mathfrak D^{1/2}x\|^2
 \le {x^*H_{\rm eff}x\over t}.                                \tag{G}
\]
这是归一化合同坐标中的**质量平方**，不是原源误差；有余项 $E$ 时还须付 $O(\|E\|/t)$，只有 $o(t)$ crossing 余项并不自动给幂率。$\tau=t^\beta$、$1<\beta<2$ 确实使形式上的 $\sqrt{\tau/t}L_\tau$ 与实际兼容余项 $t/\sqrt\tau$ 同时趋零。它没有完成下一映射。

该映射不能来自 Birman–Schwinger 的惯性恒等式。$\begin{pmatrix}M+\tau I&Z\\Z^*&I\end{pmatrix}$ 的两次 Schur 消元只给
\[
 n_-(K_k(\tau))=\dim1_{(-\infty,-\tau)}(A_k),
\]
不把 $K_k(\tau)$ 的负谱子空间识别为实际近 $1$ 的 $\operatorname{ran}\mathbf B$，更不给它的正交投影。右边还包含旧负方向和可能的近 $-1$ 分支，并有 $\varepsilon>\tau$ 阈值。stage11a 用完整 $R$ 筛选，另把远弧（含 $R=-1$）估为 $C(t+\sqrt\tau L_\tau)$；这部分不能省略。[stage11a STATEMENT 85–96、123–131；PROOF 70–140、213–237、439–465]

**最小未付映射正是现有完整矩阵。** 在实际 $R$ 负近一弧中，对每个不同根 $\varepsilon_i$ 保留全部列 $\mathbf B_i=Z^*v_i$，并令
\[
 Y_i=(M+\varepsilon_iI)^{-1}Z\mathbf B_i,\quad
 G=Y^*Y=\bigoplus_i\mathbf B_i^*K'(\varepsilon_i)\mathbf B_i,
\]
\[
 \mathscr L_\tau=Y^*(M+\tau I)^{-1}Z,\quad
 \mathscr S_\tau=Y^*(M+\tau I)^{-1}Y,\quad
 \mathsf E=\bigoplus_i\varepsilon_i I.
\]
精确缺陷是 $d=b_k-\mathbf BG^{-1}\ell$，$\ell=Y^*f$；stage11a 已估计 $\|d-\widehat d\|\le Ct/\sqrt\tau$，并得到
\[
 \widehat d=(I-\mathbf BG^{-1}\mathscr L_\tau)b_k,\qquad
 \rho\le C(\|\widehat d\|+t+\sqrt\tau L_\tau+t/\sqrt\tau),       \tag{H}
\]
以及准确恒等式
\[
 \mathscr L_\tau\mathbf B=G+\mathscr S_\tau(\mathsf E-\tau I).
\]
因此第二个错误识别是 $\mathbf BG^{-1}\mathscr L_\tau=P_{\operatorname{ran}\mathbf B}$。即使赠予 $b_k=\mathbf B a_B$，仍有
\[
 \widehat d=-\mathbf BG^{-1}\mathscr S_\tau(\mathsf E-\tau I)a_B.
                                                                    \tag{I}
\]
有未张成部分时还须加 $(I-\mathbf BG^{-1}\mathscr L_\tau)b_\perp$。$G$ 的分块来自实际 $A$ 的自伴正交性；$\mathscr S_\tau$、$\mathbf B^*\mathbf B$ 及角／源 Gram 的交叉块未消失。(G) 不控制 (I) 的不同根、导数 Gram 归一化或 $b_\perp$ 的放大。把这种控制另外作为比较假设，便重新要求 (H) 中已有的 $\|\widehat d\|=O(t^\gamma)$，并未绕过它。[stage11a STATEMENT 133–230；PROOF 280–400、512–519]

**下游与停止点。** 本轮没有改善 stage11a 的首未证估计；(C)–(E) 澄清物理源坐标，单向量正预算仍停在有限矩阵的表示层。P 提供选出的 $m$ 个完整源通道及源误差，不提供有界角系数或全近一 rank 上界。即使将来 (H) 成功，也只恢复指定兼容源。R019 的 K10 是实际 $t\delta_d+$smooth 相容正基线；80586 在其实际共场假设下保留同几何时间反演及完整 smooth 余项，并给 $\delta_d\in K\iff h/t\in K_0$。上述预算没有识别或消去这个 pure-$p$ 专属余项，因此不产生 pure-$p$ 消费者，亦无 N/X/CB 唯一性结论。非线性体源架构仍无独立消费者。本有界调查在此停止，不把抽象矩阵可能性解释为固定 CB 对的物理实现。

**实际阅读与可复核范围。** 以下均在本项目；MCP 省略显式 project 后成功回读，未改配置。初次带 project 的 fact_get 报错，不当作事实缺失。未重审既有外部论文或 R019 全部构造／原审查。

- `PROBLEM.md` 1–63；当前 `expert_guidance/GUIDANCE.md` 1–56；`OPERATOR.md` 1–45（第一次长返回截断，不称全文）。
- `control/launch-20261021/SPECTRAL_DOWNSTREAM_CONSUMER_AUDIT.md` 1–103 全文（原文件署 sub57，保留归属）；`NEGATIVE_SPECTRAL_PROJECTION_INTERFACE.md` 1–120 全文；本角色旧 `RELATIVE_SPECTRAL_FILTER_INTERFACE.md` 1–95。旧文中的 pending 状态按本卡首段更新，不回改原件。
- `workers/stage11a/results/launch-20261021/SPECTRAL_SOURCE_LEAKAGE/STATEMENT.md` 1–237 全文；同目录 `PROOF.md` 1–142、204–526。未读其私有记忆，未改或发送任务。
- `fact_get`：P 的完整 statement、唯一 predecessor；proof 文本行 251–312、325–521。另对照 `fact_graph/facts/fa824ad0821e182d.md` 1–32、300–375、449–548；上述 proof 区间对应该文件 376–437、450–646。未用旧作者 proof 替代接受版本。
- `fact_get`：daf802 完整 statement，proof 150–228（对应 `fact_graph/facts/daf802c55518691c.md` 320–398）；另读该文件 674–726 的完整极小化能量步骤。没有重证全 $s>1$ 滤波。
- `fact_get`：2abf 完整 statement，proof 25–112（对应 `fact_graph/facts/2abf707933a28273.md` 209–296）；80586 完整 statement（对应 `fact_graph/facts/80586ba8c9e84cbe.md` 11–174）。其假设 (H) 不被删去。
- `materials/history-preservation-20261021/by-id/R019.md` 1459–1515、1550–1587：定向核对实际 K10 与局部 auxiliary-incidence 范围，不把它说成 pure-$p$ 反例。

唯一写入为本卡；无新 actor、数学计算、worker statement、fact_submit、GM／任务／Goal 修改或外部发布。
