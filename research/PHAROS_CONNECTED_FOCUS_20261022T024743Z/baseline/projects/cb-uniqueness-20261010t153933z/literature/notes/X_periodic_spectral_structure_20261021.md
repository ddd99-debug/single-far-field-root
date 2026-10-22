**X存活闭圈：周期谱／有限隙机制的精确接口**

2026-10-21，原生 sub58；ADVICE_ONLY／UNIQUENESS_ONLY。固定 PROBLEM、GUIDANCE、给定 $k,d$、系数一平面波及 FF4。下述变换与迁移判断是新 advice，不是 fact 前件。

结论：现有完整递推尚未给出周期标量积分之外的有限隙限制。非零 twist 确实允许把一个受迫二阶 bulk 子行全局化为 Hill 形式；欠缺的是把真实后继载荷合法消去，以及独立的全谱或交换性恒等式。本次在此停止转移，不推荐新 worker 探针。

四个指定原生事实恢复的实际算子是
\[
\mathcal L_j z=c_jh_j(z/h_j)',\qquad
c_j=\frac{j(j+2)}{j+1}\tau,\quad
h_j=\sqrt{\frac{|\tau(0)|}{|\tau|}}e^{-(j+1)\psi},\quad
\psi'=\delta/\tau,\quad\psi(L)=0.
\]
它是**一阶**共振输运。每个正偶数 $j$ 的齐次周期核只有一维，标量 monodromy 为一。$h_j$ 对所有 $j$ 周期，是显式积分因子产生的性质，不是某个固定二阶算子的全谱结论。两维实际实相位经常数消元给不同起源 $n<m$，并未给同一参数的两个独立齐次解。

二阶式出现在何处可以精确核对。按 5c672 证明 (2.3)、(3.2)，令 $b_n^\perp$ 为 $W_{n+2}$ 中 $r_\perp^2H_n$ 的**完整系数**，则
\[
-A''-V_0A=-n^2\tau^2A+4(n+1)b_n^\perp,
\qquad V_0=k^2+(x^2+y^2)/4. \tag{1}
\]
这是权为 $\tau^2$、主系数为一的受迫 Sturm–Liouville 子行。当前紧闭圈上 $\inf|\tau|>0$，故
\[
t(s)=\int_0^s|\tau|\,ds,\quad T_\tau=\int_0^L|\tau|\,ds,
\quad\eta_n=\sqrt{|\tau|}A
\]
给全局光滑变换并保持周期边界；无需假定 $T_\tau$ 为整倍 $2\pi$。直接代入 (1) 得
\[
(\mathscr H+n^2)\eta_n=
\frac{4(n+1)b_n^\perp}{|\tau|^{3/2}},\qquad
\mathscr H=-\partial_t^2+Q_L,
\]
\[
Q_L(t(s))=-\frac{V_0}{\tau^2}
+\frac{\tau''}{2\tau^3}-\frac{3(\tau')^2}{4\tau^4}. \tag{2}
\]
势与 $n$ 无关，但右端不能删：原递推正用 $b_n^\perp$ 承接该 PDE 行，没有给 $b_n^\perp=0$。因此 $-n^2,-m^2$ 尚非已知本征值。自伴配对仍保留右端，不能借本征函数正交性推出矛盾。把一阶输运平方也只得到势依赖 $j$ 的算子，不能改称同一 Hill 谱。

另须区分积分权：$\rho_r=w^r/\tau$ 仅有固定符号；乘 $\operatorname{sgn}\tau$ 后为正，不会使实际被积源成为正量。twist 零点处上述坐标不再是微分同胚，积分因子及 (2) 可能奇异。B11 的零弧、simple-C 端点及有迫混合流必须保留其原域，不能沿用此变换；其前沿卡仍是未接受候选。

非同起源后的 Floquet 条件也没有变成齐次谱条件。完整行
\[
\mathcal L_j z+\mathcal F_j[\text{全部旧态}]=0
\]
的周期相容性恰为
\[
\int_0^L\frac{\mathcal F_j}{c_jh_j}\,ds=0. \tag{3}
\]
在 $j=m$ 处，晚起源相位的较低截面为零，首系数满足齐次式；早起源相位的同阶系数仍被其全部旧态强迫。两者不能合计为二维齐次核。一般系统 $Y'=A_\lambda Y+f_\lambda$、$\Phi_\lambda(0)=I$、$M_\lambda=\Phi_\lambda(L)$ 的准确返回条件是
\[
(I-M_\lambda)Y(0)=M_\lambda\int_0^L\Phi_\lambda^{-1}f_\lambda\,ds.
\]
即使 $M_\lambda=I$，仍须支付右侧载荷。49bf 的完整原函数及常数传播、ca96／19b 的更早状态正进入这些积分；将它们置零会丢失已验证对象。

当前 $P\equiv0$ 分支保留
\[
G(j)=C_0+\frac{C_9}{(j+1)(j+7)}
+\frac{C_1}{(j+3)(j+5)},\qquad G(n)=G(m)=0.
\]
故 $C_0=C_9=C_1=0$ 与非零离散分支 $1<-C_1/C_9\le49/33$ 都存活；上端仅对应 $(n,m)=(2,4)$。原完整源关系 $R_{nm}+p_{nm}=0$ 不拆成分别为零。这里 $G$ 是有限行周期残差，不是 Hill 判别式或对角 Green 函数；$P=0$ 消去全参数第二周期，三系数全零再消去第三周期，仍未支付无限后继。既有 $P\not\equiv0$ 排除无需重证。

原始结果的承重条件如下；文献编号对应下方真读记录。

| 机制 | 必须先取得的数学输入 | 当前接口 |
|---|---|---|
| [Borg（1）](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5658-11511_2006_Article_BF02421600.pdf) | 实 $L^2$ 周期势的全部有限谱隙闭合，涉及周期及反周期谱 | 两个参数点即便有 $M=I$，也不足；本题甚至未给两个 Hill 双本征值 |
| 有限隙 Floquet [2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6528-11511_2006_Article_BF02547336.pdf)、[3](https://homepage.mi-ras.ru/~snovikov/43.pdf) | 同一实光滑周期算子只有有限个非退化带边，即高处全部相关周期／反周期本征值双重。[2] Th.4.1 的前件为连续非恒定周期势，且除有限个复参数外均有两个独立 Floquet 解 | 仅有某个无限子列双重也不等于此前件；两实际起源更不支付它 |
| 交换 ODE [4](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p01-p.pdf) | 在特征零微分域上，第二算子已经与第一算子交换；随后才得常系数代数关系 | 没有独立于 $\mathbb C[\mathscr H]$ 的实际有限阶交换算子；残差的有理参数式不是算子恒等式 |
| 平稳 KdV／Lax [2](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6528-11511_2006_Article_BF02547336.pdf)、[3](https://homepage.mi-ras.ru/~snovikov/43.pdf) | 势满足某个有限阶平稳层级，即独立奇阶 $B$ 满足 $[B,\mathscr H]=0$ | 一般等谱 Lax 演化自身也不意味着有限隙；当前连这条几何恒等式都未取得 |

[2] 的证明先用余有限退化消去无限个可移动 Dirichlet 谱点，才得到有限次多项式；[4] 则先用交换性得到有限模，再推代数关系，均不能倒用。[2] 中“inhomogeneous KdV”是带常数的层级组合，不能容纳任意旧态强迫。其另一个 Picard 入口要求椭圆势及**每个复谱参数**的亚纯基本解；本题光滑实闭圈也未提供它。

首个欠账式在 (2)：若想把实际起源读成该 Hill 谱，须证明完整右端消失，或给出保留其全部作用的真正齐次谱约化。目前二者皆未支付。即使另行取得这种约化，有限隙仍需新的终止恒等式。例如在本文 $-\partial_t^2+Q_L$ 号约定下，应存在有限次首一 $F(t,\lambda)$ 满足
\[
F_{ttt}-4(Q_L-\lambda)F_t-2(Q_L)_tF=0
\quad\text{对所有 }\lambda, \tag{4}
\]
而非若干积分为零。最低非平凡层要求 $(Q_L)_{ttt}-6Q_L(Q_L)_t+c(Q_L)_t=0$，其中 $c$ 为常数；现有递推未推出该式或任何有限阶替代。formal／Gevrey 塔不支付这种有限终止。

这与题定历史正面标准一致：C136 先付实际 $E$ 不变，C142 先付全谱／源预算；两维相位空间尚未证对候选微分算子不变。C093—C095继续约束普适不可能猜想，但没有本 X 横截入口，不能拿来肯定或否定此分支。停止的是本次未找到入口的谱机制转移，不是一般 X；未重开物理构造、重叠粘合或下一有限阶。

**原文版本、页码与实际阅读范围**

| 编号 | 原始来源及实际阅读 |
|---|---|
| [1] | G. Borg, *Eine Umkehrung der Sturm-Liouvilleschen Eigenwertaufgabe*, **Acta Math. 78 (1946), 1–96**, DOI 10.1007/BF02421600。[期刊扫描原文](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5658-11511_2006_Article_BF02421600.pdf)：实读 §22，印刷页88–94；页90为奇数谱隙全闭条件，页91–93为完备性证明，页94得全部谱隙闭合的常势结论。未重审前章完备性引理。 |
| [2] | F. Gesztesy–R. Weikard, *Picard potentials and Hill's equation on a torus*, **Acta Math. 176 (1996), 73–107**, DOI 10.1007/BF02547336。[期刊原文](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6528-11511_2006_Article_BF02547336.pdf)：实读页73–75入口，§2页78–81含(2.1)–(2.17)、Prop.2.1及证明，页82的Floquet定义，§4 Th.4.1及证明页89–94，尤以页92–93有限谱点→多项式的步骤为承重。§5仅依引言核对Picard前件，未通读其证明。原文用 $+\partial_x^2+q$，正文(4)已按本文负号约定改写。 |
| [3] | S. P. Novikov, *The periodic problem for the Korteweg–de Vries equation*, **Funct. Anal. Appl. 8 (1974), 236–246**，俄文原刊8(3),54–66，DOI 10.1007/BF01075697。实际读取[作者网页英文重排本](https://homepage.mi-ras.ru/~snovikov/43.pdf)，共13页、网页文件未标重排日期；所报页码是该PDF页码，**不是期刊页码**。实读引言页1–2、§1页3–4、§2页6–9的有限带前件、Th.2.1及证明（式(6)–(16)），并核读页10的一带例式；未读末尾多带构造。 |
| [4] | S. A. Amitsur, *Commutative linear differential operators*, **Pacific J. Math. 8(1) (1958), 1–10**, DOI 10.2140/pjm.1958.8.1。[期刊原文](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p01-p.pdf)：实读印刷页1–4，特征零微分域前件、Th.1的有限自由模／交换性证明及Cor.2代数关系。没有把微分域定理直接套到有零因子的任意全局 $C^\infty$ 函数环。 |

本次先做原生 theorem search；返回偏题结果，随后用公开数学 web 查询。Burchnall–Chaundy原稿、Lax 1975与McKean–van Moerbeke 1975只定位到书目信息或不可读入口，不冒称读过其证明；交换性与有限隙结论采用上列真正读到的原始论文。PDF截图接口失败，阅读依据为可提取正文；[2]页78–80另以流式PDF文本提取核对，未落盘其他文件。

项目真读：native fact_get(with_proof=true) 成功返回四项的完整载荷，四份statement均读；必要proof实读范围为：5c672a0e2a039ba2 §§1–3、7–8；49bf9327e2f93d1d §§2、5；ca96da6a801f83a9 §§4、6–7；19b5305b7bbd1e8b §§1、5–6及Appendix B §§4–5。未重审19b的大型代数证书。载荷内保留的旧AUTHOR_UNVERIFIED标题不覆盖其当前原生fact身份。全文读 [B11前沿卡](../../control/launch-20261021/X_SIMPLE_C_NEXT_INPUT.md)，未复算或重审B11整件；其未接受状态不变。PROBLEM、GUIDANCE与指定RESEARCH_REVIEW已恢复；C136／C142／C093—C095只采用本任务指定的历史标准及前沿卡范围，不声称本次重读原证明。

唯一写入为本文。未启动actor、fact_submit、数学计算、私有记忆访问、GM／共享控制修改或外部发布。
