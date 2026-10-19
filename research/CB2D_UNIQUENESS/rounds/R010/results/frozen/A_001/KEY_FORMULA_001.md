# A 第一阶段关键式（一页）

RH_MODE=RETHLAS_ONLY；同一 problem/activation；作者稿，未独立验收。完整推导见 PERSONAL_DERIVATION_001.md。

**实际对象与符号。** (V\subset Q_j=G_j\setminus\overline E) 保留全部隐藏流体。自身非暴露边：(n_V=-\nu_j,g_V=-q_j)；另一壁暴露边：(n_V=\nu_l,g_V=q_l)。隐藏另一壁不添零迹。在暴露顶点，原两场所有单侧 jets 相同，不能据此物理穿壁。

**已算完的相位攻击。** 设暴露角 (\alpha=a\pi/b)，对齐后的两实际相位首阶 (m<n)。则 (b\mid m,n)，(L=n-m\ge2)。沿两暴露射线的原壁参数，

\[
\Theta_1(t)=\Theta_0(1+2i\beta t^L+O(t^{L+1})),\quad
\Theta_2(t)=\Theta_0(1+2i(-1)^{(n-m)a/b}\beta t^L+O(t^{L+1})).
\]

胞腔顶点至少接成 (C^1)，不必接成 (C^L)。全图只给
\(\sum_{V\subset Q_j}\deg\Theta_V=\deg\Theta_*-\deg\Theta_j\)，余量严格为零。

**新增高阶条件（S 级作者候选，限定直角类）。** 在暴露直角取真实原壁图
\(\Gamma_1=(t,at^2+bt^3+et^4+ft^5+\cdots)\)、
\(\Gamma_2=(ct^2+d_3t^3+gt^4+ht^5+\cdots,t)\)。单相任意偶数首阶 (r) 的两次共振条件为

\[
d_3=b,\quad C=\frac{k^2(b-2ac)}{(r+1)(r+3)},\qquad
C=f+h-2(ec+ag)-3b(a^2+c^2)+2ac(a^2+c^2).
\]

对同一原材料的两个不同首阶 (m,n) 同时使用，(k>0) 给

\[
\boxed{d_3=b=2ac,\qquad f+h=2(ec+ag)+4ac(a^2+c^2).}
\]

所以：**具有一个暴露直角且违反任一框内条件的完整原配置，不能是原同数据对。** 任意偶数阶已手推；精确有理脚本核对 (2,4,6) 及通用系数恒等式。未覆盖其他有理角，也未排除满足条件的直角图；未作整体 X2 推广。

**不同原源攻击及确切失败。** (D_e=e\cdot\nabla-ik(e\cdot d)) 消去原 (p)。对实际 (q)，令 (J_q=\Im(\bar q\partial_\tau q))，则

\[
T_D=\int_{\Gamma_D}\operatorname{sym}(\nu\otimes\tau)J_q
=\frac{k^2}{8\pi}\int_{S^1}(\theta\otimes\theta-d\otimes d)|F|^2,
\quad d^TT_Dd<0.
\]

但完整胞腔 (T_V=0\)，逐边相加 (T_*-T_{D_j}=0\)。负量由三张完整壁共同承担；这是旧严格源费用的新边界表达，不能另计 I。

**交付层级与下一输入。** T=0；S 作者候选 1、独立接受 0；I=0；另有 D 工具/失败诊断。M/N2/X2/原题均未解决。下一阶段尚未使用的真实信息：每条完整原壁的逐点全源方程及其源变量相关性，以及剩余有理角的更高共振兼容；不能以当前两个消去恒等式替代它们。

CHECKPOINT
