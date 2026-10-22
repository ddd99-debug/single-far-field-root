**U2：无统一解析宽度时，实际匹配对的紧性与完整源缺口**

execution_backend: PHAROS。existing native sub55，同一 U2 份额。
任务：[helper_u_n_smooth_generalization_source_gap.md](../../tasks/launch-20261021/helper_u_n_smooth_generalization_source_gap.md)。
2026-10-21 UTC／2026-10-22 香港。**ADVICE_ONLY；有界任务完成；没有新 fact 或 gate。**

**结论。** 本轮没有证明仅通常光滑接近轴向 oblate 的解析已知墙也有 singleton fiber。找到了紧性替代方案的首个准确缺口：现有已知外体的完整原载荷逆不直接提供未知内体场的统一控制；若该场发散，实际匹配条件允许紧性论证留下一个支撑在参考材料内的非零归一化向量，以及离开焦盘仍存活的完整非辐射源。这里的“允许”只指现有推论没有产生矛盾，**没有构造这样的匹配对，也没有证明它可实现**。

下文给出这个条件分支的完整推导，包括固定薄核心外的质量下界、一个固定测试检测发散内源、材料掩膜究竟能推出什么，以及额外 Mosco 证书成立时的真正陷获模态解释。它比“远场不控制近场”的泛称更具体：所有场均是原单位平面波的实际匹配响应，外部完整 Cauchy 数据也已固定。C043/C137 的已解正面机制没有失效，失去的是它们各自承重的内侧控制前件。

**1．准确量词与已解决入口。**

先固定原 \(k>0,d\in S^2,p(x)=e^{ikd\cdot x}\)，固定任务中的轴向 oblate \(A_0\) 及焦盘 \(K\)。\(|K|=0\)、\(\operatorname{cap}_N(K)>0\)，而 \(G_K=\mathbb R^3\setminus K\) 连通。只使用已经核实的参考 C0–C4／(W) 输入；不重新证明另一椭球实例。

考虑任意一列
\[
 D_j=\Phi_j(A_0),\qquad \Phi_j\longrightarrow\mathrm{id}
 \quad\text{于通常 }C^\infty,
 \qquad B_j\ne D_j,\quad F_{B_j}=F_{D_j},
 \tag{1}
\]
其中 \(\Phi_j\) 可取在一个固定外球之外恒等，\(D_j,B_j\) 均满足全部原 CB 条件。只留下每张 \(\partial D_j\) 都实解析的情形；**不假定**这些解析墙有公共复域，亦不假定任何全纯范数受控。未知 \(B_j\) 无统一几何、拓扑类型、曲率、内外壁间距、响应或源范数前件。

接受事实 f0504a2b98a31670 parts 0、2、4 已给出，对充分大 \(j\)，
\[
 u_{D_j}\to u_0\quad\text{强 }H^1(B_L),\qquad
 |D_j\triangle A_0|\to0,\qquad
 O_{D_j}=\varnothing,\qquad \overline B_j\Subset D_j.
 \tag{2}
\]
这里 \(u_D\) 始终是实际总场的材料零延拓，外球 \(B_L\) 固定且包住所有 \(D_j\)。这些结论没有给 \(B_j\) 的内侧响应界。9777c4cd61c4e2fd conclusion 1 已使每个严格匹配对的整个外墙解析，故有非解析点的旧出口已解决，本轮不重做。

希望取代 F 的几何结论应当具有如下顺序：**先**由固定参考、Z 的独立常数及 O 的跳跃选定一个薄邻域 \(N_{\varepsilon_*}(K)\)，**再**对每条 (1) 的实际匹配序列断言
\[
 \exists J\ \forall j\ge J:\quad
 \overline B_j\subset N_{\varepsilon_*}(K).
 \tag{3}
\]
不能在看到 \(B_j\) 后放大核心，也不能先假定 (3) 才把由它得到的逆界称为 (3) 的证明。本文没有证明 (3)。

**2．当前 F／C 证明中，解析控制恰好承担什么。**

复用本人已经全文读过的 Z/O/F/C 和最终组合；本轮只回读承重接口。F/S37–65 给同一个固定复开域上的实际延拓 \(H_g\)，包含整个实 \(G_K\)，并给全域差界。C/P_INTEGRATION VI520–612 将它用于
\[
 H_g=f_gP_g,\quad H_g^\sharp=f_gQ_g,\qquad
 \|P_g-P_0\|+\|Q_g-Q_0\|
 \le 2d_H/h+M_2\|g\|_S.
 \tag{4}
\]
其中固定正 \(h\) 及 Cauchy 导数界来自公共复域；除法穿过已知墙的临界零点，两条 sharp 方程都保留。固定 proper 投影随后排除 off-core 的共同复超曲面。

C/VIII694–783 对整个 \(\overline B\) 取最大 \(\xi\)，把 \(H_g\) 从真正外域沿完整实际流体壳送到一个可达未知壁片；其非零 conormal 点给共同复超曲面，与 (4) 的维数结论冲突，才得到整个 \(B\) 的核心限域。并非先有未知内场界再证明局部化。

C/IX785–854 的 Z 上界与固定高度跳跃矛盾，是**限域之后**的步骤。Z/P219–283 的统一逆反证之所以闭合，是所有离开 \(K\) 的固定测试最终都避开 \(B_j\)，于是归一化极限在整个连通 \(G_K\) 解齐次方程；零外迹及 \(|K|=0\) 最后杀掉极限。换成只知 \(B_j\subset D_j\to A_0\)，固定测试只保证在 \(G_{A_0}\) 可用，最后一步留下正体积 \(A_0\)。

所以此处强解析假设不只是为书写方便，也不只是给已知外响应有界。它先支付**在材料内部、离开 \(K\) 的同一个实际延拓及其商稳定**。通常 \(C^\infty\) 收敛仅已支付 (2)，不包含 (4)；9777 的每对专属复邻域也没有统一宽度或范数。

**3．原振幅恒等式：旧 C043 的方向不能倒置。**

对 (1)–(2) 令
\[
 \Omega_j=D_j\setminus\overline B_j,\quad
 \chi_j=\mathbf1_{\Omega_j},\quad
 w_j=u_{B_j}-u_{D_j}.
\]
严格嵌套与整个 \(G_{D_j}\) 上的 Rellich 识别给
\[
 w_j=\chi_j u_{B_j},\quad
 \nabla w_j=\chi_j\nabla u_{B_j},\quad
 w_j\in H^1_0(\Omega_j),\quad
 \|\nabla w_j\|_2^2=k^2\|w_j\|_2^2,\quad
 |\Omega_j|\ge v_k=\frac{3\pi^2}{16k^3}.
 \tag{5}
\]
这是完整壳与两整壁的原实际场。CB 下壳本身连通；即使写成所有分支的能量和，上式也不删除任何流体。\(w_j\ne0\) 来自实际 \(U_{B_j}\) 的唯一延拓及原平面远部行为。

由于 \(u_{D_j}\) 在 \(D_j\) 内为零，\(w_j\) 在 \(D_j\) 外为零，二者及其弱梯度的交叉项均为零。于是得到精确的量纲账本
\[
 \boxed{\ \|u_{B_j}\|_{H^1(B_L)}^2
 =\|u_{D_j}\|_{H^1(B_L)}^2+(1+k^2)t_j^2,\qquad
 t_j=\|w_j\|_2>0.\ }
 \tag{6}
\]
这是 (5) 的直接消费，不是新统一估计。它精确指出未知的只有实际壳振幅 \(t_j\)；外侧的完整原逆已经控制了第一项。

C043 phase032 先控制的是**内障碍** \(A_n\) 的 \(u_{A_n}\)，且其强 \(H^1\) 极限在固定球上 a.e. 非零；壳场为 \(\mathbf1_{\Omega_n}u_{A_n}\)。它因而同时取得壳振幅上界、原振幅下界、二值 mask 和强梯度。这里受控的是**外障碍** \(D_j\)；(5) 的右侧必须为 \(u_{B_j}\)，不能换成 \(u_{D_j}\)。而 \(u_0=0\) 于正体积 \(A_0\)，正是所有壳可能留存的区域。体积下界 \(v_k\) 没有给 \(t_j\) 的上界；旧原质量下界也不能反向照抄。

**4．若真实内响应发散，具体留下什么。**

以下是条件性作者推导：**假设** (1) 有子列的未知响应无界。由 (2)、(6) 可再取 \(t_j\to\infty\)，定义
\[
 v_j=w_j/t_j,\qquad \|v_j\|_2=1,\quad
 \|\nabla v_j\|_2^2=k^2.
 \tag{7}
\]
在同一个外球零延拓后，Rellich 紧性给
\[
 v_j\rightharpoonup v\text{ 于 }H^1,\qquad
 v_j\to v\text{ 于 }L^2,\qquad
 \|v\|_2=1,\quad \|\nabla v\|_2^2\le k^2.
 \tag{8}
\]
每个紧含于 \(\mathbb R^3\setminus\overline A_0\) 的集合最终避开 \(D_j\)，故 \(v=0\) 在其上。光滑 \(A_0\) 的零延拓／迹刻画给
\[
 v\in H^1_0(A_0),\qquad v\ne0.
 \tag{9}
\]
实际归一化总场也满足
\[
 u_{B_j}/t_j=v_j+u_{D_j}/t_j
 \rightharpoonup v\text{ 于 }H^1(B_L),
 \quad\to v\text{ 于 }L^2(B_L).
 \tag{10}
\]
在每个固定外部流体紧集上，这些场及所有固定阶导数趋零：这里利用的是精确匹配及已知侧稳定性，远强于只知远场小。

还能在任何未知体或子列之前固定一个足够薄的 \(N_\varepsilon(K)\)，使所有 (7) 的质量至少四分之三在核心外。确实，固定三维 Sobolev 常数 \(C_S\) 使
\[
 \|v_j\|_6^2\le C_S\|\nabla v_j\|_2^2=C_Sk^2.
\]
选 \(\varepsilon>0\) 满足 \(C_Sk^2|N_\varepsilon(K)|^{2/3}<1/4\)，则
\[
 \int_{\mathbb R^3\setminus N_\varepsilon(K)}|v_j|^2>3/4.
 \tag{11}
\]
这只是归一化质量定位，不是原响应上预算，也不证明 \(B_j\) 的限域。它说明潜在发散不能被解释为只在零体积焦盘上留下不可见的 \(L^2\) 质量。

**保留完整源。** 记 \(\mathscr L=\Delta+k^2\)，法向仍由材料指向流体，则
\[
 T_{B_j}=\mathscr L u_{B_j}
 =(\partial_{\nu_{B_j}}U_{B_j})\,dS_{\partial B_j},
 \quad T_{D_j}=\mathscr L u_{D_j},\quad
 T_{B_j}-T_{D_j}=\mathscr Lw_j.
 \tag{12}
\]
共同支撑在固定球内；固定 cutoff 与 (2) 给
\(T_{D_j}\to T_0\) 强 \(H^{-1}(\mathbb R^3)\)。由 (8)–(10)，
\[
 \frac{T_{B_j}}{t_j}\rightharpoonup
 S:=\mathscr Lv\quad\text{弱 }H^{-1}(\mathbb R^3),\qquad
 \operatorname{supp}S\subset\overline A_0.
 \tag{13}
\]
这里不冒称强梯度或强源收敛。\(S\ne0\)：否则紧支撑 \(v\) 是全空间齐次 Helmholtz 解，由唯一延拓为零，与 \(\|v\|_2=1\) 矛盾。

而且 \(S\) **不能只支撑于 \(K\)**。若能，\(v\) 在连通 \(G_K\) 解齐次方程，且在远部为零，仍由唯一延拓和 \(|K|=0\) 得矛盾。因此存在一个固定
\[
 \phi\in C_c^\infty(\mathbb R^3\setminus K),\quad c>0,
 \qquad
 |\langle T_{B_j},\phi\rangle|\ge c\,t_j
 \quad\text{沿该子列最终成立}.
 \tag{14}
\]
这是 C043 的源存活逻辑在当前反向、归一化情形的准确消费：存活的是未知内源，已知外源除以 \(t_j\) 后消失。测试 \(\phi\) 在子列后选定，离 \(K\) 正距离；不能倒称事先统一的分离泛函。

同时，对每个 entire Helmholtz 测试 \(q\)，用支撑附近为一的固定 cutoff 定义配对，紧支撑分布分部积分给
\[
 \langle S,q\rangle
 =\langle\mathscr Lv,q\rangle
 =\langle v,\mathscr Lq\rangle=0.
 \tag{15}
\]
因此 (13)–(15) 的源既非零，又对全部这种矩不可见。它产生的场为紧支撑 \(v\)，外部完全为零；不能对一个内部带源场使用齐次全空间 Rellich 来删掉它。所有测试只是数学测试，没有增加物理照射或测量。

这也提供一个准确的**未付接口**：若能从实际匹配条件独立证明，对每个固定离开 \(K\) 的测试 \(\phi\)，原振幅 \(\langle T_{B_j},\phi\rangle\) 沿所有 (1) 有界，则 (14) 会排除内响应发散。这是局部分布控制，不要求完整 \(H^{-1}\) 范数先有界。但本文**没有得到该控制**，没有用待证上确界定义一个常数；即使将来得到，它也只先支付能量上界，不能自动替代 (3)。

**5．完整材料掩膜与陷获模态：不能从弱极限补写的三行。**

从 (7) 可同时抽取 \(\chi_j\rightharpoonup^*\rho\)，\(0\le\rho\le1\)。由强 \(L^2\) 和 \(v_j=\chi_jv_j\) 得
\[
 v=\rho v,\qquad |v|^2=\rho|v|^2.
 \tag{16}
\]
这两式在当前方向表达的是同一限制：\(\rho=1\) 于 \(\{v\ne0\}\)。在 \(\{v=0\}\) 上它们没有强迫二值性。因 \(\mathbf1_{D_j}\to\mathbf1_{A_0}\) 强 \(L^1\)，未知材料 mask 的弱极限是 \(\mathbf1_{A_0}-\rho\)；未取得它的强 \(L^1\)、容量或形状极限。

这与 C043 原有的 \(w=\rho u\)、\(|w|^2=\rho|u|^2\)、且**独立已知** \(u\ne0\) a.e. 不同。把后一个 \(u\) 替成当前的未知 \(v\)，不会创造第二个独立振幅身份。

同样，没有证明
\[
 \|\nabla v\|_2^2=k^2,\qquad
 v_j\to v\text{ 强 }H^1,\qquad
 \mathscr Lv=0\text{ 于整个 }A_0.
 \tag{17}
\]
最后一式会错误地删除 (13) 的完整未知源。若取梯度能量测度弱极限，其总质量为 \(k^2\)，而它可能比 \(|\nabla v|^2dx\) 多一个非负缺陷；本文不声称这种缺陷在实际匹配序列一定出现。C043 是用已知内场的强梯度与 mask 身份支付无缺陷，而非仅凭固定频率自动得到。

对流体域也只能作准确陈述：若一个固定开集 \(Q\) 的每个紧子集最终都避开 \(\overline B_j\)，则 (10) 的极限在 \(Q\) 解齐次 Helmholtz。若这种固定流体区的一个完整连通分量通到真正外部，唯一延拓使 \(v\) 在该分量为零。**不能假定其所有分量都通外部。** 每个 \(G_{B_j}\) 连通与每个壳连通，并不提供通道宽度的统一下界，也不保证退化后的流体域没有被封闭的有界腔。

为使“陷获模态”不变成无证的标签，可另作如下条件识别。取固定空间
\[
 H=H^1(B_L),\quad V_j=\{z\in H:z=0\ {\rm a.e.\ on}\ B_j\},
\]
以及完整 outgoing 形式
\[
 a(z,\psi)=\int_{B_L}(\nabla z\cdot\nabla\bar\psi-k^2z\bar\psi)
 -\langle T_k\gamma z,\gamma\psi\rangle.
\]
实际场满足
\[
 a(u_{B_j},\psi)=\ell_p(\psi)
 =\langle(\partial_r-T_k)p,\gamma\psi\rangle,\quad\psi\in V_j.
 \tag{18}
\]
**若再有**两个方向都成立的 Mosco 收敛 \(V_j\to V_*\)，则 (10) 的弱极限属于 \(V_*\)，强恢复测试在 (18) 除以 \(t_j\) 后给
\[
 a(v,\psi)=0\quad(\psi\in V_*),\qquad v\ne0,\quad\gamma v=0.
 \tag{19}
\]
这才是极限 outgoing 变分算子的非零陷获核；coercive 加 compact 的论证也可在此条件下恢复强梯度。若 \(V_*\) 有一个被隔离流体腔的 \(H^1_0\) 直和分量，\(k^2\) 恰为该腔 Dirichlet 特征值就是具体的核机制。

本文没有断言任意 \(V_j\) 必有这种 Mosco 子列，也没有认定实际 \(B_j\) 形成特定腔。**无需这项额外识别，(8)–(16) 的源／mask 障碍已经成立。** 这避免把任意弱极限直接称作某个光滑极限障碍的本征函数。

精确匹配也没有在 (19) 中留下一个会强迫 \(v=0\) 的非零载荷：\(\ell_p/t_j\to0\)，而 \(\ell_p\) 对零外迹陷获向量本来就为零。原入射系数始终为一；归一化只用于反证分析，并没有修改实际实验。小但非零的通道耦合除以更小的共振失谐／辐射宽度，仍可能使实际系数很大。禁止这种情况需要真实的载荷耦合估计，不能用极限正交替代。

**6．C137 的完整原载荷为何不自动排除该分支。**

原 packet002 Lemma 2 的 \(M_{\rm ext}\) 是固定**内参考体**自身外域上的完整反对偶逆；每个固定光滑、外域连通的体都可有有限逆，但原文没有关于全部未知体的统一界。Lemma 6 的量化界为
\[
 \|U_-^F[p]\circ F\|_{L^2(\Omega_0)}
 \le \frac{M_{\rm ext}L_p}{1-M_{\rm ext}C_{\rm ext}\delta},
 \quad C_{\rm ext}=26+5k^2,
 \tag{20}
\]
其中同一个全局小 \(F\) 把**两壁及完整内侧流体**从固定参考拉回，且在外球 collar 恒等。\(L_p\) 确为原 \(p\) 的全部 \((\partial_r-\Lambda^{out})p\)，不是一个辅助照射。

在 (1) 中 \(\Phi_j\) 仅表示已知外体 \(D_j\)。它没有把任意 \(B_j\) 的完整流体拉回 C137 的固定内参考空间，故不能把 \(\|\Phi_j-\mathrm{id}\|\) 填入 (20) 以控制 \(U_{B_j}\)。对 \(D_j\) 使用完整原逆完全合法，但所得正是 (6) 中已受控的第一项。

完整源再现本身仍必须保留。令
\(r_j=\partial_{\nu_{D_j}}U_{B_j}|_{\partial D_j}=q_{D_j}[p]\)，
则对每个实际匹配对
\[
 \mathcal S_{D_j}r_j=p\quad\hbox{于整个 }D_j.
 \tag{21}
\]
这不是只在边界成立的 first-kind 方程。可是对 \(e_j=w_j/t_j\)，同一式变为
\[
 \mathcal S_{D_j}\partial_{\nu_{D_j}}e_j=p/t_j.
 \tag{22}
\]
所以巨大壳场的归一化外源可以趋零，内源则按 (13)–(15) 存活。知道 (21) 没有给全壳系数反向界。

C137 的另一正面输入是对**整个实际核**的
\(|\ell_0(g_e^F)|\le\varepsilon_{\rm src}(F)\|e\circ F\|_2\)。
原定理用 (20) 才把它乘成严格小于一的矛盾；孤立地代入 \(g_e=p\) 只给 \(1\le\varepsilon_{\rm src}\|e\circ F\|_2\)，方向是振幅下界。既不能丢掉未知响应，也不能用已知外响应代替它。所有简并核、非辐射部分、两项源误差和有符号内外 conormal 都继续保留。

**7．即使假设上界，仍未得到核心局部化。**

若沿某条 (1) 的 \(t_j\) 有界，则可抽取 \(w_j\rightharpoonup w\) 于 \(H^1_0(B_L)\)、强 \(L^2\)，有
\[
 u_{B_j}\rightharpoonup u=u_0+w,\qquad
 w\in H^1_0(A_0),\qquad u=U_0\text{ 于 }G_{A_0}.
 \tag{23}
\]
没有证明 \(w\ne0\)：旧原质量下界不适用于材料内为零的 \(u_0\)。也没有证明 \(u\) 在整个 \(G_K\) 解齐次方程；它的完整源可能留在 \(\overline A_0\setminus K\)。因此不能把 \(u\) 识别为 O 的参考延拓，再套焦盘两面跳跃。

若另有完整流体域恢复或源支撑收缩，某些识别当然可能成立；那正是需要的新输入。弱 \(L^\infty\) mask、体积收敛乃至若干固定外部紧集的光滑收敛，均没有控制移动壁上消失的细突起、容量约束或闭合通道。本文不声称它们在精确匹配序列实际发生，只是不从现有紧性推出它们不存在。

同理，f0504 的 \(O_{D_j}=\varnothing\) 已处理每个有限 \(j\) 的真实已知侧隐藏共同流体；它没有把 \(D_j\) **材料内部**可能在极限中被封闭的 \(B_j\)-流体腔排除。将这两个“隐藏”对象混同会错误关闭 (19)。

**8．原源基准逐项检查，而非拿一般出射场代替原匹配对。**

| 基准 | 可以据此排除的无根据论证 | 不能据此宣布的结论 |
| --- | --- | --- |
| 本轮 (7)–(22) | 只从精确外场相等、单位原载荷、全 outgoing 虚部正性就删除归一化内部源；或直接把连通有限域的唯一性传给退化极限。 | 没有证明这种匹配退化确实存在；全边界 Cauchy 匹配可能仍提供尚未利用的约束。 |
| C050 正面机制及 n25 已完成作者重建 P429–535 | “单位平面波不能激发大内场”或“一个平面波只给一个实相位”。实际载荷是 \(b_j(e)=4\pi f_j(-e)\)，完整 Gram 仍在；其实际两相系数可发散。 | n25 自己排除了其所选整外墙；它不是原同数据对，也不是当前任意 oblate 近邻定理的反例。 |
| n27 当前完整作者稿 S96–198、RESULT | 该稿给 \(f_h=t_hh^\infty+o(t_h)\)、\(Z=t_h^2(A-ikG+o(1))\)、\(b_h=t_hB_{\rm load}+o(t_h)\)，因而非零加载方向有 \(\alpha_h\asymp t_h^{-1}\)，而完整固定外 collar 修正有界。它是具体的全源／大内系数压力测试。 | 本人本轮未审其 P§10A；这些仍是 AUTHOR_UNVERIFIED，不提升为事实。其整第二零墙仍未得到，不能称精确匹配反例；也不从一般源诊断证明匹配专属估计为假。 |
| C093–C095/R019 原完整有限分离材料结论 | 忽略共同远材料后，声称同一原平面或完整源自洽本身禁止两零墙；仅靠矩、总通量或有限控制数排除。 | \(A\cup C,B\cup C\) 的材料／完整边界不连通，且共同 \(C\) 使两完整体不是当前严格嵌套对。不能把中央壳改当原平面实验；必须保留全部共同材料响应。 |

第三行只消费作者公开陈述的诊断意义；没有为新指数相对误差证明背书。第四行沿用既有完整原读／修订审查卡的历史准确范围，本轮未重读 R019。这里没有声称历史库失败；相反，正面全源成功要求新的 CB 排除估计真正使用完整几何与匹配约束。

**9．给 main 的具体判断。**

现有机制可以把“未知内能量会不会失控”压到 (13)–(16) 这个明确对象：一个位于参考材料内、在焦盘外有非零检测、全部 exterior Helmholtz 矩为零的归一化完整源；有额外 Mosco 证书时，它成为 (19) 的陷获核。完整原数据并未被删去，正是 (21)–(22) 显示它在归一化后如何退化。

本轮没有获得新的独立上预算或 off-core 源控制，故不建议把“所有匹配内体无陷获核”或 (3) 改名为已经支付的 lemma。若下一次 worker probe 要推进，应选一个有**额外原匹配机制**支持的 off-core 源测试／流体恢复估计，而非再证明 C043 的 mask 代数、C137 的固定单体逆、非解析墙出口或另一特殊几何。即使只先排除 (14)，也须说明新增信息为何来自完整匹配，而不会同时否定上述真实原平面共振机制。

本轮无新的文献检索：所需 coercive＋compact／Mosco 判据已在亲读 C043 原 P55–80 内有完整证明；缺少的是它对任意 \(B_j\) 的物理前件，而非另一条同名抽象紧性引理。没有以此断言不存在可转移的外部方法。

**10．个人原始阅读账本与状态边界。**

以下区别本轮直接读取、本人既有完整阅读复用、他人卡或作者公开范围；工具输出截断的部分不取得全文信用。

| 对象 | 本轮个人实际读取 | 精确用途／未声称部分 |
| --- | --- | --- |
| 任务与原目标 | 本轮任务全文、项目 PROBLEM 全文；OPERATOR 当前授权与偏好、GUIDANCE 当前 3C+3U／N 优先及指定历史范围。 | 只执行该有界 U2 任务；没有接管 main 调度或应用旧期限。 |
| C043 phase032 固定原件 | 在本项目只读 repository.git，commit 5afeef3da02a27edf671e3b35f90083fd504ec03；continuation_043/phase032/native_phase_032/S.md 全1–30，P.md 连续1–83、84–190，故该完整原 P 本轮直接读齐。 | P55–82 的实际内侧空间／逆，P84–128 的质量、mask、梯度，P132–155 的全源与消费边界；没有重做其计算或几何例子。 |
| C043 原审核 | 同 commit，phase032/verification/req1/results/20260917T144309Z_bab5151a406b/ 下 verification.json、RESULT.md 全文。 | actual correct、errors/gaps 空；仅接受原条件 A–C。未读其23项逐条 statement_checks 或外部论文，不借原 reviewer 的论文阅读信用。 |
| C137 packet002 固定原件 | commit 99e34bc1c748dda09f0130ed9220dc87be4813da；continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/ 下 S1–111，P71–155、306–366，review_002/ACTUAL_RESPONSE.json 全文。 | 全 outgoing 逆、原载荷、真实完整源链、两项源误差的原 statement 范围。实际原审 run20261015T040241Z_62bfffa4d9dc 为完整修订包 correct/0/0；不把 packet001 的旧 wrong 或冻结 pending 标头当当前结论。未重读其余 P／特殊族。 |
| 原件共同路径 | 上两项 continuation 路径均以 research/SPRINT-10D-20260905/A01/independent_relay_001/ 为前缀。 | 固定 commit/path 身份；无写镜像、重放或重新提交。 |
| 本项目接受事实 | 成功直接 fact_get f0504a2b98a31670，另单独完整显示其 integrated theorem parts0–6；直接读取 9777c4cd61c4e2fd statement 的承重 conclusion1。 | 只消费准确接受 statement；未声称本轮重读两完整 proof。最初显式 project 参数查询报错，随后省略参数的 pinned-project getter 成功；不由错误推断事实缺失。 |
| Z/O/F/C 旧全文信用 | 本人之前完整阅读及最终字节绑定见 N_ZERO_VOLUME_AND_OBLATE_JUMP_WHOLE_REVIEW、N_OBLATE_FORWARD_WHOLE_INDEPENDENT_REVIEW、N_OBLATE_CONSUMER_WHOLE_INDEPENDENT_REVIEW、N_OBLATE_FULL_FIBER_WHOLE_INDEPENDENT_REVIEW 四卡。 | 此次不重复 whole review，不推定 a28 gate 的结果，也不认证后续版本。最终原 S/P 记录哈希为662ab3ec6ea855de3cca05291fbc7740dc4cd36989e88edab8056e53f9ac39f4／2a2b36b889502ccec70d1fbd481aba4c27348eb5a1d859223ce7444cf79e353a；这里引用旧卡身份，不冒称本轮重测。 |
| 本轮 Z/F/C 定向回读 | Z/P219–323；F/S1–110；C/P_INTEGRATION520–612、694–854；其余仅标题定位。 | 直接定位固定测试域、原载荷、商稳定、整个未知体限域、两面真实流体身份的实际角色。 |
| 完整源固定入口 | materials/task_packet/RESEARCH_REVIEW108–174；SOURCE_MAP1–50 的来源／状态政策。 | 原全核、Cauchy 与全内部单层再现；不称本轮读齐375／1147行。 |
| C 作者压力测试 | n25 C_RESONANT_POCKET_ORIGINAL_SOURCE 的完整 S、RESULT 与 P429–535；n27 C_TUNED_UNEQUAL_PORT_ORIGINAL_FIELD 的完整 RESULT、S96–198。 | n25 仅相关重建段亲读；n27 新全 P及其高风险§10A未读。本轮不提供 C 稿独立审核，不报告新接受。 |
| 其他复用卡 | C093_C095_POSITIVE_REUSE1–48；此前本人的 N_POSITIVE_CAPACITY_CORE_REUSE_SCREEN1–130；C_TUNED_PORT_WHOLE_ZERO_WALL_SCREEN1–200、C_NORMALIZED_PORT_TRANSFER_ARCHITECTURE、C_FINITE_OUTGOING_DOUBLE_WALL_SEED_SCREEN1–130 仅作来源与范围比较。 | 不借其他 reader 的原件信用，不把其他卡的新模型／特殊几何结论用作本文前提。少量合并输出截断的长卡只作路径定位，未列为全文新读。 |

唯一交付为本文件。没有 fact_submit、gate、worker／actor 创建、数学计算、私有记忆读取、root 路线／GM／事实图／Goal／模型／账户变更、其他项目或 C158 阅读、外部发布。完整 oblate whole gate 由 main／既有作者处理，其状态不影响本卡的条件性源缺口分析。
