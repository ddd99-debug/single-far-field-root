# U1：实际解析人工曲线与原覆盖的接口审读

2026-10-22（香港时间），sub2。执行 [指定 bounded successor](../../tasks/helper_actual_contour_cover_interface_20261022.md)。本文新增公式、适用性判断及进展评估均为 **ADVICE / 未验证**，不是 native fact，也不是新的 predecessor。没有启动 actor、安排计算、发起 gate 或修改 main 记录。

**结论先行。** 人工解析曲线上的完整 Green 表示是合法工具；这一观察已在 [前序单坐标审读](one_coordinate_actual_source_end_audit.md) 给出，本轮不重新记功。本轮把接口细化为：在共同外侧乘积域，完整两行和整壁对数周期可与原表示精确匹配，因而可以始终在原 $S,R,\pi$ 上使用人工曲线。跨人工曲线也不是绝对禁止：局部解析 Cauchy 数据允许带修正的继续。但直接取人工曲线的内侧积分，通常已经换了分支；双层的局部项、完整弧项和 deck 周期都不能删除。任一固定外包曲线均不能把原 $\Gamma$ 上的 Mixed 到达留在它的外侧域内。现有文献没有把这些局部运输提升为原壁处的一致控制，也没有给完整两行的非零相对主项。因此本轮没有原端区排除、原半矩或零 Mixed 结论；**建议新工人探针数为 0**。

**1. 固定的原对象与历史边界。**

已通过本 home 的 pinned `fact_get` 完整读取 `62d3bf00a06845a8` 与 `45afb76ace565c1e` 的接受陈述。以下 $D,\Gamma,G,G^*,q,a_0,S,R,\pi:\Delta\to S,\mu$ 全取 native62 一次选定的对象。特别是：

- native62 的入口适用于任意假想不同等数据原障碍对，给 $A\subset\Gamma_\ell\cap G_j$ 的真实解析零弧和 $x_0\in A$；不退回只讨论严格嵌套。
- $q=\partial_{\nu_D}U$，$U=p+s$，$p=e^{\lambda z+\eta w}$，
  $\lambda=(ik/2)e^{-i\alpha},\eta=(ik/2)e^{i\alpha}$。原完整源行记为 $Q_\Gamma^+,Q_\Gamma^-$，在同一 $S$ 上为
  \[
  Q_\Gamma^+=p,\qquad Q_\Gamma^-=p^{-1},\qquad
  e^R=(z-a_0)(w-\bar a_0).
  \tag{1}
  \]
- native45 已支付原圆周的两个坐标对数奇异测度为零；native62 已支付原有限到达、实际单侧源迹、到达整数及源面边缘支配，并给两个 Mixed 面正质量。二者均没有给端点半阶矩。
- 原测度是 $\mu=\beta_*(d\theta/(2\pi))$，不是下面任何人工曲线或局部图的调和测度。

[历史覆盖表](planar_positive_history_coverage.md) 的 R002、R005、R008、R013 按其原审查范围保留。R002 的整内侧分裂和非零 Hardy 入射类是高可信正面基线；同数据差的总入射系数为零。R008 的有限基底 $|R|\le C_B$ 不给单坐标无穷处的统一层界；R013 的有限物理等场纤维不等于 $S$ 的有限层投影。R005 C010 是已记录的 AUTHOR 全周期失败计算，不因相邻已审 R005 正项而升级。

**2. 四种内外侧不能混同。**

取实解析嵌入 Jordan 曲线 $C\subset G$，其有界内域记为 $\Omega_C$，并要求
\[
\overline D\subset\Omega_C,\qquad E_C=\mathbb C\setminus\overline{\Omega_C},
\qquad C^*=\{\bar a:a\in C\}.
\]
法向 $\nu_C$ 从 $\Omega_C$ 指向 $E_C$。人工曲线两侧的一个实邻域都在**原流体 $G$** 内，故实际 $s,U$ 在这个邻域实解析；原壁 $\Gamma$ 的材料侧没有相同保证。原壁只为 $C^\infty$，没有从这里得到 $q\circ\gamma$ 的全壁解析性。

对给定紧集 $K\Subset G$ 和足够小的原零弧 $A_0\ni x_0$，可把 $C$ 放在原壁的薄外 collar 中，使 $K\cup A_0\subset E_C$：先取正距离的光滑平行曲线，再作足够小的实解析周期参数近似，保持嵌入、包围关系和正距离。这只是几何选择，未增加原障碍的解析性。若另有固定 $K^*\Subset G^*$，同时避开 反射紧集 $\{\bar w:w\in K^*\}$ 也可。

于是 $A_0$ 的物理点 $(x,\bar x)$ 及其一个复零芽都落在共同 Green 表示域
\[
\mathscr P_C=E_C\times E_C^*\subset G\times G^*.
\tag{2}
\]
反之，选一个很大的圆把整个原零弧包进 $\Omega_C$，再把**直接内侧积分**称为该物理芽，不能完成接口；下表给出准确差别。

记 $\Phi_k=(i/4)H_0^{(1)}(k|x-a|)$，$S_C,D_C$ 分别是以此核和 $\partial_{\nu_a}\Phi_k$ 定义的单、双层势。取实际散射 Cauchy 数据
\[
g=s|_C,\qquad h=\partial_{\nu_C}s|_C,\qquad
Q_C^+=S_Ch-D_Cg.
\tag{3}
\]
Green 表示给出的实对角直接分支如下；内侧指直接积分，不指外侧场的解析继续。

| 表示 | 实外侧 | 实内侧 | 与原物理解的关系 |
|---|---|---|---|
| 原 $Q_\Gamma^+=S_\Gamma q$ | $Q_\Gamma^+=-s$ 于 $G$ | $Q_\Gamma^+=p$ 于 $D$ | $p-Q_\Gamma^+$ 是实际总场的零填充；零填充通常不解析跨原壁。 |
| 人工 $Q_C^+$，用 $g,h$ | $Q_C^+=-s$ 于 $E_C$ | $Q_C^+=0$ 于整个 $\Omega_C$ | 散射场的外侧继续不能被这个内侧零积分替代。 |
| 人工 $\widetilde Q_C^+=S_C\partial_\nu U-D_CU$ | 同样为 $-s$ 于 $E_C$ | 等于 $p$ 于 $\Omega_C$ | 使用总场仍须保留外部入射 $p$。$p-\widetilde Q_C^+$ 在人工内域的零值是表示的填充，不是新物理零壁。 |

第二行来自散射场的出射 Green 表示，第三行再加整平面波的 Green 身份：$S_C\partial_\nu p-D_Cp$ 外侧为零、内侧为 $p$。这些恒等式不要求 $k^2$ 避开某个内 Dirichlet 谱；没有在此求一个可能共振的单层逆。

反射行使用 $\Phi_k^c=-(i/4)H_0^{(2)}$ 以及同一实际 $\bar g,\bar h$。它是原场的共轭行，不是新增出射实验。在独立复坐标处，不能把 $Q_C^-$ 当成 $\overline{Q_C^+}$ 或得到模平方正性。

**3. 共同外侧域内，原周期、原分支和原曲面如何保留。**

对任意核 $F(z,w;a)$ 写完整边界通量
\[
\mathcal B_C[F]=\int_C\{Fh-(\partial_{\nu_a}F)g\}\,ds_a.
\tag{4}
\]
这里所有单层和双层项使用同一实际散射解的 Cauchy 数据；不是可选密度。把原核 $K^+=E-JL/(4\pi)$、$K^-=E^c-JL/(4\pi)$ 放入 (4)，即为 $Q_C^\pm$，第二行把数据共轭。对 $a\in C$，在 $E_C$ 取
\[
l_a^C(z)=\log\frac{z-a}{z-a_0},\qquad l_a^C(\infty)=0,
\quad L=R+l_a^C(z)+(l_a^C)^*(w).
\tag{5}
\]
仍用原 $a_0,R$。源法向微分作用于完整 $K$，包括源对数；不能只微分 $E,J$。

最有用的核对是整周期的保存。以原 $J(t)$ 为核，Green 恒等式在 $\Omega_C\setminus\overline D$ 给
\[
\begin{aligned}
\mathcal B_C[J]
&=\int_\Gamma\{J(q-\partial_\nu p)+p\,\partial_\nu J\}\,ds\\
&=\int_\Gamma Jq\,ds=-H.
\end{aligned}
\tag{6}
\]
最后一个被减去的平面波通量为零，因为 $p,J$ 都在 $D$ 中解齐次 Helmholtz 方程。$J((z-a)(w-\bar a))$ 对场变量整，故 (6) 对全部复 $z,w$ 成立。反射数据给 $-H^\#$。这不是把人工曲线上的单层积分独自认作原 $H$：**双层通量是 (6) 必不可少的一部分。**

总源对数增加 $2\pi i m$ 时，两行准确变化为
\[
\Delta Q_C^+=-\frac{im}{2}\mathcal B_C[J]=\frac{im}{2}H,
\qquad \Delta Q_C^-=\frac{im}{2}H^\#.
\tag{7}
\]
相应 $p-Q_C^+$ 的变化为 $-imH/2$。与原源完全一致，未制造零周期。$m$ 必须由原继续路径给出；本式不宣称任何 ambient 对数换层都保持原公共零分量。

把 (3) 按原 $R$ 的系数分解得到 $V_C,H_C$ 及反射伴随。在物理外侧对角上，两种表示都是原 $U$；由 (6) 和全纯唯一性，
\[
H_C=H,\quad H_C^\#=H^\#\quad\hbox{于 }\mathbb C^2,
\qquad V_C=V,\quad V_C^\#=V^\#\quad\hbox{于 }\mathscr P_C.
\tag{8}
\]
因此人工表示的行列式在 (2) 内就是原行列式。应把它**拉回已有 $S$ 的 $\mathfrak n^{-1}(\mathscr P_C)$**，并继续使用已有 $R,\pi$。不需要给这个局部区域另取正规化或普适覆盖。(8) 也使原路径离开后又回到 (2) 时仍可用原 $R$ 匹配；不能在回返点重置为主支。

以上是标准 Green 机制在本项目记号中的作者级接口核对，尚未新增 native 验收。它支付的是“可以如何不换对象地使用表示”，不是新非零系数或新测度估计。

**4. 人工碰撞的完整跳跃：局部项、弧项与整周期。**

先固定实物理法向约定，令 $[f]=f^e-f^i$。标准单、双层迹关系为
\[
[S_Ch]=0,\quad [\partial_\nu S_Ch]=-h,\quad
[D_Cg]=g,\quad [\partial_\nu D_Cg]=0.
\tag{9}
\]
所以 $[Q_C^+]=-g,[\partial_\nu Q_C^+]=-h$。这里的实际 $s$ 在 $C$ 两侧本来解析；跳的是**直接源积分的内、外支**。若把直接内支零值误认成外支继续，马上丢掉实际 Cauchy 数据。

原 Mixed 接口需要的则是只移动一个特征坐标的跳跃，不能只引用 (9)。取 $C$ 的逆时针周期单位弧长参数 $a=\gamma(t)$，周期 $L_C$，切向 $\tau=\gamma'$，法向 $\nu=-i\tau$，选一个源切口 $t=0$。沿用 R002 N2b 的相容源日志，令 $b=\gamma(t)$，并定义
\[
\mathcal A_t^C(z,w)=\int_t^{L_C}
\{J((z-\gamma(s))(w-\overline{\gamma(s)}))h(s)
-\partial_{\nu_s}J((z-\gamma(s))(w-\overline{\gamma(s)}))g(s)\}\,ds.
\tag{10}
\]
对相容局部标签，完整核的作者级核对给
\[
\begin{aligned}
Q_C^{e\rho}(b,w)-Q_C^{i\rho}(b,w)
  &=-\tfrac12g(t)+\tfrac i2\mathcal A_t^C(b,w),\\
Q_C^{\sigma e}(z,\bar b)-Q_C^{\sigma i}(z,\bar b)
  &=-\tfrac12g(t)-\tfrac i2\mathcal A_t^C(z,\bar b).
\end{aligned}
\tag{11}
\]
反射行逐项用 $\bar g,\bar h$。采用总场数据也有同式，但 $g,h$ 必须一并换为 $U,\partial_\nu U$。没有把反射行变成同点正定配对。

为使 (11) 可核对，列出两个承重点，而不把它作为待提交的新定理：

1. 原日志满足 $\ell_z^e-\ell_z^i=-2\pi i\mathbf1_{s>t}$，而 $w$ 日志符号相反。代入完整 $-JL/(4\pi)$ 给 (10) 的整弧通量。
2. 双层另有 Cauchy 奇性。$Q_C$ 的 $z$ 奇部为
   \[
   -\frac1{4\pi}\int_C\frac{\nu_a g(a)}{z-a}\,ds_a
   =-\frac{i}{4\pi}\int_C\frac{g(a)}{a-z}\,da.
   \]
   用外侧减内侧的 Cauchy 跳跃得到 $-g(t)/2$；$w$ 奇部也给 $-g(t)/2$。在实对角同时过两割时，两个弧项消去、两个局部项相加为 $-g(t)$，与 (9) 相符。原单层情形 $g=0,h=q$ 则准确退回 N2b，而不是多出一个可用的局部源项。

微分 (11) 时还必须微分弧的移动下端点。例如固定 $w$，
\[
\partial_z(Q_C^{e\rho}-Q_C^{i\rho})(b,w)
=-\frac{g'(t)}{2\tau(t)}
-\frac{i}{2\tau(t)}\left[h(t)-\frac{k^2}{4}\nu(t)(w-\bar b)g(t)\right]
+\frac i2\int_t^{L_C}\partial_z\{Jh-(\partial_\nu J)g\}\,ds.
\tag{12}
\]
这里 $J'(0)=-k^2/4$。完整双层端点含 $g$ 与 $w$ 的项；只保留 $h(t)$ 或原 $q(b)$ 会改变方程。

绕源切口一周，(10) 的下端点从 $0$ 到 $L_C$，在同一返回基点其增量为
\[
\mathcal A_{L_C}^C-\mathcal A_0^C=-\mathcal B_C[J]=H.
\tag{13}
\]
单独的 mixed 支随之补上 (7) 的周期，不能把弧项和 mixed 支分别设为周期。物理 Jordan 回路的两个坐标绕数为 $(+1,-1)$，不能等同于同时同向的径向换层。

这正是 R005 C010 已暴露的机制：其 $f=U^{ie}$ 和原弧项各有非零增量；完整积分中移动端点的 $-q$ 及两增量补偿后，只回到同一零图的切向身份，没有把非零物理周期变成零。人工重表示没有移除这项相关性。

由于 $C,g,h$ 解析，(11) 的局部修正可沿 $z$ 在 $C$ 的一个复 collar 延拓；对另一特征坐标，$J$ 弧项是整的。因此**局部穿越人工割本身有合法机制**。但所得继续是“内侧直接积分加上完整修正”，不是内侧直接积分；继续到更远复源点仍需检查修正所用数据的域、全部回路和奇点。

**5. 原有限端、原 Mixed 面以及路径运输的确切边界。**

| 原对象／路径区间 | 人工表示可以做什么 | 不能顺带得到什么 |
|---|---|---|
| $z\in K\Subset G, \lvert w\rvert \to\infty$ | 选薄 $C$ 使 $K\subset E_C$，大 $w\in E_C^*$；用 (8) 在原 $S$ 上研究解析 Cauchy 数据的完整变换。 | 未知的复源奇点、可达鞍点、完整两行非零相对主项。 |
| 原零弧 $A_0$ 与其小复芽 | 选 $C$ 把 $A_0$ 留在外侧，起始分支按原 $R(x_0)=\log\lvert x_0-a_0\rvert ^2$ 匹配。 | 不能用包住 $A_0$ 的大圆内侧零填充替代该芽。 |
| $z\to b\in\Gamma$，$w\to c\in G^*$ 或 $\lvert w\rvert \to\infty$ | 在固定 $C$ 上可跟踪到人工割，局部按 (11) 修正；也可在各个较小紧外域重新选择更薄的 $C$。 | 任一固定 $C\subset G$ 因 $\overline D\Subset\Omega_C$ 而有 $b\in\Omega_C$。从共同外侧开始的连续 $z$ 路径必先穿 $C$，最终尾部不在 (2) 中。尚未获得一直贴到 $\Gamma$ 的固定正宽解析数据域。 |
| Corner 端 | 两个人工特征割及 (11) 的两个修正都可记录。 | 人工内侧对角的零积分不是原 off-diagonal corner 的消去；不能跳过原 $R$ 和整周期。 |
| 从 $\lvert Z\rvert =B$ 出去又回返的原路径 | 在每次回到共同域时依 (8) 仍用原 $R$。 | 没有改变原联合出口事件 $E_B(T)$，也没有估计回返后大 $\lvert W_b\rvert $ 的原权重。 |

因此准确的“不可越过的一步”不是宣称任何人工割都不可穿，而是下列等号无依据：
\[
\text{原外支沿指定路径的继续}
\overset{\text{错误省略修正}}=\text{人工内侧直接积分}.
\tag{14}
\]
保留 (11) 可以修补局部 (14)，却没有自动给修正的全局相对估计。让 $C\downarrow\Gamma$ 则另欠随曲线变化的解析宽度、范数与全阶导数常数；对一般 $C^\infty$ 原壁不能假定这些常数一致。若用一个局部小圆包住真实流体点，其内部表示也合法，但它只给局部图；不能拿这个小圆的新覆盖或新调和测度完成原 $\mu$ 的问题。

**6. 定向一手文献：实际得到的输入及缺失假设。**

以下先列原件本身的范围，再说明本项目的应用判断。后者是本报告 ADVICE。未把搜索摘要当成定理；新下载的原件均保存 PDF 和一次提取的文本。

| 一手来源／准确版本 | 已读的结果与机制 | 在本接口上的用途及第一项缺失 |
|---|---|---|
| Assier–Shanin, *Analytical continuation of two-dimensional wave fields*, [arXiv:2008.10673v1](https://arxiv.org/abs/2008.10673v1)，2020-08-24；期刊 DOI [10.1098/rspa.2020.0681](https://doi.org/10.1098/rspa.2020.0681)。 | Appendix B, Thm B.1：两个全纯 Helmholtz 解的 Green 1-form 闭合；在共同解析域中同伦变形不改积分。§4 以移动源奇点避开积分曲线继续；Appendix C 记录两个特征点绕行的相反 Hankel 旋转。其核 $G=-\Phi_k$，须转换符号。 | 正面机制是保留全 Green 形式和路径历史。其全局 §§4–5 另设有限 sheets、有限实分歧点的 Sommerfeld surface，并给定该面上的完整场；这不是本项目的正规化 $S$。Thm 5.5 的有限基不能由人工曲线解析性导入。v1 的 Thm 4.1 证明自称草图，4.2 省略证明，本轮不把它们当作原 $S$ 的现成全局运输定理。 |
| Epstein–Greengard–Hoskins–Jiang–Rachh, *Coordinate complexification for the Helmholtz equation with Dirichlet boundary conditions in a perturbed half-space*, [arXiv:2409.06988v2](https://arxiv.org/abs/2409.06988v2)，2025-01-06。 | §4 Defs 1–5、Thm 1 与 §6 Prop 2 的证明：保留紧的非平坦部分为实曲线，在两条平坦无穷尾上规定解析域和 $e^{\beta\lvert \Im x\rvert }(1+\lvert x\rvert )^\alpha$ 范数，$0<\alpha<1/2,0<\beta\le k$。相容单调复曲线及数据衰减使 Cauchy 变形合法。 | 它展示了如何**先支付密度延拓和变形域**。并未把整条一般 $C^\infty$ 壁变成解析壁；本题也没有该半空间尾几何和对应带权解析数据。其上界、完整展开本身不保证非零首系数。只用 v2 的明确二维范围，不引用其三维延伸。 |
| Sjöstrand, *Singularités analytiques microlocales*, Astérisque 95 (1982)，[原刊全文](https://www.numdam.org/item/AST_1982__95__R3_0.pdf)，Thm 2.8、Remark 2.10，印刷 pp.16–18。 | 全纯相位唯一非退化临界点，实积分片上的 $\Re\phi\ge0$ 与边界正间隔、固定复邻域中的有界全纯振幅，给最优截断的驻相展开和指数小余项；证明用合法轮廓变形、复 Morse 坐标和 Gaussian 展开。Remark 2.10 是参数版本，**不是另一个 theorem**。 | 这是可产生相对渐近的工具，前提是主系数非零且全部其他贡献已受控。人工曲线只给振幅在某小管中的解析性；没有给所需鞍点、到鞍点的合法变形或完整行首系数非零。不能把解析微局部上界当作实际解的下界。 |
| Nemes, *An extension of Laplace's method*, [arXiv:1802.03962v2](https://arxiv.org/abs/1802.03962v2)，2018-06-28，Conditions 1.1、Thm 1.1。 | 解析相位与振幅、真实端点的收敛展开、指定扇区、尾段正实部间隔给端点展开；$r=0$ 是经典 Laplace 型范围。首系数由端点数据决定，不保证不为零。 | 若以后找到真正可达的奇点端点，可据此核验。闭合人工曲线的任意切口不是端点；两侧项仍需配对。源解析性并不会使人工切口成为非零贡献。 |
| Nemes, *On the large-argument asymptotics of the Hankel and Bessel functions*, [arXiv:1606.07961v2](https://arxiv.org/abs/1606.07961v2)，2017-03-02，Thm 1.5、Appendix A、Prop B.1。 | 指定参数扇区和阶数下的 Hankel 展开余项；$H_0'=-H_1$ 支付双层及场导数的核估计。 | 沿合法复源路径可作为核输入。但逐核相对误差积分后通常只剩绝对界，不能除以可能相消的完整 $Q_C^\pm$。前轮已经核实的此项限制仍在。 |

为核对 (9)–(11) 的 Cauchy 符号，另读既存 Young [2301.12287v1](https://arxiv.org/abs/2301.12287v1) Thm 1.4.3 及 Appendix A。它是作者讲解稿，不作为新的解析微局部原始结果；解析密度的内外延拓相差密度，并非相同分支。本文的 $-g/2$ 系数由上面的核奇部直接核对，未从三维法向公式移植。

在复源变形中更准确的对象是
\[
\omega_K=K(\partial_{a_1}s\,da_2-\partial_{a_2}s\,da_1)
-s(\partial_{a_1}K\,da_2-\partial_{a_2}K\,da_1),\qquad d\omega_K=0.
\tag{15}
\]
它在实 $C$ 上就是 (4)。只有在**实际 $s$ 与核同时全纯的域**中，才能以同伦/同调把积分搬走。若曲线相差一个绕奇点的非零周期，差为该闭链上 $\int\omega_K$，不能直接置零。这也避免把复路径上的 $ds$、法向或共轭当成实变量时的原样符号。

对实解析参数 $a(t)$，复化时配对的是 $a(\zeta)$ 与 $a^*(\zeta)=\overline{a(\bar\zeta)}$，不是反全纯的 $\overline{a(\zeta)}$。实际 $g,h$ 在一个固定窄管内有全纯延拓及相应 Cauchy 导数界。把真实曲线移到另一条真实曲线、重新取同一物理解的数据，与把固定参数积分移向未知远复奇点，是两种不同操作；后者不能仅凭前者的 Green 不变性完成。

**7. 相对两行渐近需要什么，何处仍未支付。**

在真正可运输的 $z\in K\Subset E_C, w=\bar a_0+T^2$ 扇区，核的首相位可写成
\[
\phi_\pm(t,z)=\pm ik\sqrt{z-a(t)},\qquad
\partial_t\phi_\pm=\mp\frac{ik\,a'(t)}{2\sqrt{z-a(t)}}.
\tag{16}
\]
在实 $C$ 上它不为零，缩小复参数管后仍不为零。**已知的解析管内没有现成鞍点。** 实部最大点不是复相位驻点；闭曲线切口也不是真端点。双层改变振幅及大参数的幂次，且与单层数据相关，不能只取其中看起来最大的一个系数。

使用上表工具得到完整两行的带导数相对渐近，至少须实际核对以下条件：

1. 源相位、两套实际 Cauchy 数据和核在整个变形链中的共同复域；所有源/核奇点、路径绕数及 Hankel 连接系数已记录。
2. 可达的临界点或真正奇点端点；必要的非退化性与统一的其余路径实部间隔。未知边界奇点、参数投影的复退化或 Stokes 跳变不能略去。
3. 完整单层加双层、全部同指数周期贡献相加后的实际首系数 $c_+,c_-$ 非零；若首系数消去，须控制实际下一项，不能把核振幅非零当作完整行非零。
4. 在略大的场变量复域上的一致余项，以保留 $z,w$ 导数；对原到达整数 $n$ 的统一性，或其补集在**原** $\mu$ 下的可和控制。
5. 要覆盖原 Mixed，需要上述域和常数在 $C\downarrow\Gamma$ 或精确跨割修正中的适当一致性。这一条没有被固定 $C$ 的解析性支付。

本轮没有从实际场得到第 2–5 项。即使解析非驻相/最优截断改善绝对指数上界，它也不产生完整行的相对下界。一个具体的警示就在本题自己的数据中：(3) 的 Cauchy 数据并非全零，但直接内侧全 Green 积分恒为零；这只是分支与 Cauchy 约束的精确相消，**不是原 $S$ 上的反例**。

真正可用的端区消费者仍是前序单坐标审读给出的两行 Jacobian。记 $P=Q_\Gamma^+=Q_C^+$、$M=Q_\Gamma^-=Q_C^-$，在共同根 $P=p,M=p^{-1}$ 上写
\[
a_j=\partial_jP/P,\quad b_j=\partial_jM/M,\quad
F=PM-1,\quad G_0=P-p.
\]
则
\[
\frac{\det\partial(F,G_0)/\partial(z,w)}{P}
=-\eta(a_z+b_z)+\lambda(a_w+b_w)+b_za_w-b_wa_z.
\tag{17}
\]
例如若完整两行真有带导数的
\[
P=T^{-m_+}c_+(z)e^{T\psi_+(z)}(1+O(T^{-1})),\quad
M=T^{-m_-}c_-(z)e^{T\psi_-(z)}(1+O(T^{-1})),
\tag{18}
\]
且 $c_\pm\ne0$、$\psi_+'+\psi_-'\ne0$，则 (17) 的主项为
$-\eta T(\psi_+'+\psi_-')$，给原 $S$ 的对应区域排除。两个非零系数本身还不够：相反主相位可使这个导数和消去。人工解析表示没有提供 (18)，也没有提供这个非退化条件。

另一个合法消费者是直接控制原尾壳。令 $T_j=2^j$，
\[
C_j=\{(b,c,r)\in\mathrm{Mixed}_z:T_j\le |c|<2T_j\}.
\]
若完整源分析给包含其源坐标投影的 Borel 上包络 $B_j\subset\Gamma$，并证明
\[
\sum_j\sqrt{T_j}\,\omega_G^{x_0}(B_j)<\infty,
\tag{19}
\]
则 native62 的 $\mu(C_j)\le\omega_G^{x_0}(B_j)$ 支付相应原半矩；反射面同理。这里始终是原 $G,\Gamma,x_0$。没有以 $\omega_{E_C}$、人工源点的弧长或新盘角测度替代它们。本轮也未得到 (19) 或原 $E_B(T)$ 的可积估计。

**8. 第一未付箭头、进展评估及交接。**

本次接口图应写为
\[
\begin{gathered}
\text{同一实际场在固定人工解析曲线上的完整 Cauchy 数据}\\
\Downarrow\quad\text{Green 变形、周期匹配和正确局部跳跃}\\
\text{原 }S,R\text{ 的共同外侧片上的合法解析源表示}\\
\not\Downarrow\quad\boxed{\text{可达全局复源奇点/鞍点及不相消的完整两行相对估计}}\\
\text{原端区排除或原 }\mu\text{ 可积尾估计}.
\end{gathered}
\]
原源壁处还欠跨割/逼壁的一致性，不能把这一支义务隐藏在固定紧集结果中。即使后来支付原半矩，R005 C010 的完整源不相容仍是另一项义务。

按 `assessing-genuine-mathematical-progress` 的历史比较和降难标准，本轮可评 **modest but real progress（接口理解，ADVICE 等级）**：明确了保持原 $H,H^\#,V,V^\#$ 的完整通量、人工双层的半跳项、原 Mixed 必跨人工割的位置，并找到可核查的原始复变形／解析驻相输入。没有把“人工曲线可用”重复算成发现，也没有把剩余困难降成一个已知定理可立即覆盖的技术引理。相对原半矩和源不相容目标，**本轮无新的已验证推进**。

本轮提出 **0 个新工人探针**。单独验证 (6)–(12) 会完善表示记账，但本次没有一个由它们产生、真正改变旧缺口的原端区或原测度消费者。把“找非零系数”“证明全局复源继续”原样派下去仍是重述缺口。可再访的触发信息应是：明确的实际源复奇点/可达变形结构，或者带原域和原权重的全局估计。此结论不宣告 M 路线不可行，不接管 C1/C2/C3 构造，也不替 main 作新的分配决定。

C093–C095 的正面教训继续有效：局部解析输入可被完整实际远源和反馈补偿。本文没有删除人工曲线双层、远弧或整周期来制造局部非零，也没有把三维构造导入二维。

**9. 实际阅读与来源账本。**

全部项目路径以 `/home/ddd/src/Pharos/runtime/projects/sff2d-connected` 为根；本 helper home 无独立 PROBLEM/OPERATOR，按明确任务读取本项目根文件。

| 来源 | 本轮读取范围与证据地位 |
|---|---|
| 指定任务、根 PROBLEM、GUIDANCE | 全文；OPERATOR 当前授权、语言及账号边界，长历史输出有截断，不作为本轮数学依据。未修改这些文件。 |
| `one_coordinate_actual_source_end_audit.md` | 全文，尤其实际源类/解析延拓、两行 Jacobian 和最后来源账本。人工曲线观察与 (17) 的机制都标为已有，未重复记功。 |
| `source_curve_end_geometry_audit.md` | 全文。保留外在有限阶不推出原 $S$ 有限端/有限层、真实回返事件不能简化为永久 tract 的限制。 |
| `full_closed_source_cancellation_audit.md` | 全文分段读取。未重读其中 666 行 worker 候选或 worker 私有 memory；采用已完成审读的范围，不新称再次全链审核。 |
| native62、native45 | pinned `fact_get(...,with_proof=false)` 的**完整接受陈述**。初次带 `project` 参数调用报错；省略参数后成功。未把工具错误当作事实缺失，未发起新验证；本轮不声称重读完整证明。 |
| ROUTES | 当前 21:35UTC U1 successor 条目及 M 主条目；其他路由未作本轮审计。 |
| `planar_positive_history_coverage.md` | R002/R005/R008/R013 对应条目及固定树/原审查绑定；没有整库重证。 |
| R002 原源表示 | 固定树 `a3331d9111f12cbdccee1ec8171929016b26866d`，同项目 `materials/rethlas-history-20261021/repository.git`：`research/CB2D_UNIQUENESS/rounds/R002/results/lanes/X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md`、`math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md`、`lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md` 全文。 |
| R002 原独立审查 | 同树 `R002/results/reviews/source_scope/FIRST_REPORT.md` 的对象绑定、源符号、分裂/类及最终范围结论；§7 中段输出有截断，不称全文重读。保留其关于较强 envelope 前件非必要的限定。 |
| R005 原周期失败 | 同树 `R005/results/lanes/C/FULL_JUMP_CYCLE_PERIOD_010.md` 全文；状态原为 AUTHOR_RESEARCH，本文未升级。其余已审 R005 正项由历史覆盖及 native62 接续，不重读所有祖先。 |
| C093–C095 | `c093_c095_positive_interfaces.md` 第 1–80 行及其已有范围说明；沿用完整原审查基线，没有重读三维大证明或作二维迁移证明。 |
| Assier–Shanin v1 | `literature/papers/2008.10673v1.pdf/.txt`；§2 全假设，§4 的表示、Thms 4.1–4.2 与证明范围，§5.1 的 double-eight 消去段、Thm 5.5 陈述和证明，Appendix B 的 B.1 与闭形式证明、Appendix C 绕行计算。未读全篇其余衍射应用。arXiv 页面只列 v1；PMC 正文入口遇到访问校验，改读原 arXiv PDF。 |
| Epstein 等 v2 | `literature/papers/2409.06988v2.pdf/.txt`；§§2.1–5 的二维表示/完整假设，§6.2 的核域、Prop 2 完整证明及相关紧性段，Thms 1–3 证明相关段；未重建所有辐射唯一性引文，不读三维推广或数值章节。版本页列 v2 为最新 arXiv；另见期刊题名 *Complex Scaling…*，未据未读终刊改写 theorem 编号。 |
| Sjöstrand 1982 | `literature/papers/sjostrand-1982-analytic-microlocal.pdf/.txt`；Thm 2.8 完整陈述和 contour/Morse 证明，Remarks 2.9–2.10。Gaussian 先前定理沿原文使用，未声称重建整本解析微局部理论。 |
| 两篇 Nemes | 既存 `1606.07961v2.txt` 的 Thm 1.5、Appendix A、B.1 范围；`1802.03962v2.txt` 的 Conditions 1.1、Thm 1.1 及 remarks。本轮未重复下载或提取，完整核余项适用性沿前轮独立审读保留。 |
| Young 讲解稿 | 既存 `2301.12287v1.txt` 的定义、Thm 1.4.3 的主要证明段及 A.0.1 完整证明；只作 Cauchy 符号/域对照，不计为新原始研究成果。 |
| GM 与检索 | pinned GM 查已有人工曲线、原返回和方法失败条目，仅读相关摘要。`search_arxiv_theorems` 的特征源单值化查询返回无关命中，随后公共 web 查 Helmholtz Green/complexification、Assier–Shanin、Sjöstrand stationary phase。没有把无关命中等同于不存在文献。 |
| 未采用的入口 | Bempp 页面只作 Green 记号入口；其展示为三维，不据此支付二维结论。Kress Sapporo 文本开头也是三维，因此没有移植其公式。其它搜索结果未展开者不算已读原件。 |
| 版本／勘误检索 | 对新用 Assier–Shanin、Epstein 等与 Sjöstrand 2.8 作定向查询，未定位相关勘误；不声称穷尽或保证不存在。公开检索仅含公共数学术语，未上传项目材料。 |

新下载 PDF 的 SHA-256：

```text
be31efafd41a3d528484dfdc52937442cf5e32964ca96fae1ba55ea1266a48d8  2008.10673v1.pdf
62aa09c763c21841ab1581c06528eecd10439019e897e3acb51c7d5b974b4851  2409.06988v2.pdf
695da9901dea18d51a58940c2df6caa87c2e908bcef5890b973c31618649e290  sjostrand-1982-analytic-microlocal.pdf
```

本轮仅阅读、公共文献下载/文本提取/文件完整性核对及写入本报告。没有数学计算、`fact_submit`、GM 写入、worker 派工、额外 actor、Goal/模型/账号变更或外发。自然交接，由 main 决定下一步。
