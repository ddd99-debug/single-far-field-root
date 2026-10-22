**完整复源在联合无穷处的相位乘积：历史比较、准确 sheet 与条件性收益**

2026-10-21；sub3 原生接续。Advisory 推导，未提交、未获 native 验收。本件只审原嵌套路线给定的完整源接口，不改变固定 PROBLEM 的一般量词，也不重新构造该接口。

**判断。** 配对 Hankel 相位确有一个比现有绝对增长界更强的**条件性**后果：当真实径向对数处于两种 Hankel 渐近式的共同扇区，且没有被省略的绕层项时，同一原曲面上的共同零点不能以 \(\Psi\) 留在紧环带的方式趋于联合无穷。这里不需要 \(\Psi\) 收敛，不需要角振幅非零。完整推导见下面 (12)–(14)。

一般 sheet 上的乘积却含有两个同向指数项。其准确系数分别是 \(j(j-1)\) 和 \(j(j+1)\)，不能删成两个相反指数的乘积。允许 \(\Psi\) 无界时，即使相位抵消，完整角振幅仍可能增长。本件因此没有得到全原覆盖上的联合逃逸排除、共同奇异质量为零、原 \(\mu\) 半阶矩或唯一性。真正的新消费者必须从实际完整源再支付 sheet／扇区／角变量的定量限制；现有奇异平衡不支付它。

下列“新”仅指相对于本次精确读过的 R002/R004/R008 对象的增量，不作文献首创声明。历史已审结论按原范围作为高可信基线，没有默认重证。

**先读历史后的比较。** 所有历史原件均从本项目供应镜像 materials/rethlas-history-20261021/repository.git 的固定平面树
\[
 \texttt{a3331d9111f12cbdccee1ec8171929016b26866d}
\]
读取。下列 R 编号统一位于 research/CB2D_UNIQUENESS/rounds/，不是三维 preservation 编号。完整路径及实际读段列在末尾。

| 原对象 | 已付结论与原审查范围 | 本次相位乘积与它的区别 |
|---|---|---|
| R002/I，GLOBAL_PRODUCT_SOURCE_GROWTH_002，尤其 G.1–G.5 | 在 \(G\times G^*\) 上保留完整 \(q,\bar q\)、规范源对数、两相及真实对数覆盖。固定 sheet、一个坐标在源分离紧集时，源为平方根指数增长，两条单位平面给双向 \(\lvert\Re(\lambda z+\eta w)\rvert\lesssim\sqrt{|z|}+\log|z|\)。它已指出：实际曲线可能止于离物理的源面；必要增长限制本身不是矛盾。规范提升 M004 的原 L 审查及根裁决限定采用；本件不把 I 每个研究性推论单列为 native fact。 | 再写同一个双相绝对增长比较没有新增收益。本件利用两个坐标同时大时各源点共享同一个径向主相位，保留 \(E^{-1/2}\) 系数；源面上的旧单坐标情形不满足这一统一小角偏移条件。 |
| R002/X2 完整 Hardy split；M011 | 对每个实际内侧分支，\(A_q^{in}=P_+^o+H_q^o,\ B_q^{in}=P_-^o-H_q^o\)，\(H_q^o\in\mathcal H\)。\(\mathcal H\) 的角密度为周期整函数，Fourier 系数满足 \(CB^{|m|}/|m|!\)。半零模及全部有符号模态保留；\(P_\pm\) 的对应半轴入射系数有固定非零模，不属于该类。中心／相容支变换只改 \(\mathcal H\) 项；\(\sum t_jP_+^{o_j}\in\mathcal H\iff\sum t_j=0\)，负半同样。L2/source_scope 对两份完整冻结对象逐份重建，根裁决限定采用。 | 两内侧分支相减会准确消掉入射类，外侧差则在其另行证明的延拓上正规；缺的是合法且留下非零类系数的内外连接。本件不把内侧整个延拓换成外侧分支，也不增加反向入射实验。直接使用同一 S 上既有的两条完整零方程。 |
| R004/M001_v2 有符号模态常数 | 在固定原点，\(K=T_0-\sum_{m\ne0}\operatorname{sign}(m)|F_{{old},m}|^2\)，\(T_0(0,0)=0\)，见下式 (1)。R1、R2 各自重建 M001_v2 与 M002_v2 两份完整主链；不是分半审查。 | 不能把有符号常数改成正光学范数；它不给下文角振幅乘积的下界或符号。 |
| R004/M002_v2 仿射线排除 | 实际整个源变换 \(H,H^\#\) 没有共同仿射复直线。证明分别处理特征线、非单位斜率、虚平移及物理直线，最后一类实质使用原单位平面非零迹、Jordan 几何及出射唯一性。两份原审查完整覆盖。 | 不排除弯曲共同分量；不证明下文一个复角变量上的振幅处处非零，也不证明原 S 的无穷端有固定方向。这里不用仿射排除替代角零点控制。 |
| R008 有限基底链 | A004＋MAIN003 §2＋LATE_INPUT 后由 R1 完整限定重建：对每个有限 \(B\)，原 S 上 \(\max(|z|,|w|)\le B\Rightarrow |R|\le C_B\)。原 good-arrival 的相应有界基底加权损失趋零。早期 A001 的错误全无穷支撑理由已由 A002 撤回；后来的正确有限基底链是新理由，不是恢复旧理由。 | 这是已付基线。它不控制 \(C_B\) 随 \(B\) 的增长，也不排除联合无穷、原测度的加权尾或普通 Mixed 质量。 |
| R008/MAIN003 §§3–4、7 的完整无穷尝试 | 固定源弧上 \(p=S_++inH/2,\ p^{-1}=S_-+inH^\#/2\)，两相用同一个实际整数。式 (3.7) 已经相乘两条式子；式 (3.5) 保留 \(\log(1+|n|)\)。离等模带可能只得 \(n\) 的指数**下**要求，不能得尾部所需上界。完整环域切割又保留 cut Cauchy 泛函、两壁弧整数、全壁 \(J\) 项及非恒定 cutoff 的体强迫，只重得平方根指数界。原 R1 有限基底报告明确不把这些无穷攻击登记为新的独立验收。 | “第一次使用 \(pp^{-1}=1\)”不是本件的新意。可能的增量仅是同一径向相位上的扇区 Hankel 展开与准确余项。若把本件最后又压回无约束的 \(e^{C|E|}(1+|R|)\)，或删掉 \(j\)／角零点以声称尾界，就重复了该旧失败。 |

R004 的准确归一化为
\[
\begin{split}
 T_0(z,w)&={1\over4\pi^2}\iint F_{\rm old}(t)\overline{F_{\rm old}(s)}
 i\cot{t-s\over2}\\
 &\qquad\cdot
 \left(e^{(\lambda_t-\lambda_s)z+(\eta_t-\eta_s)w}-1\right)\,dt\,ds,\\
 \lambda_t&={ik\over2}e^{-it},\qquad \eta_t={ik\over2}e^{it}.
\end{split}\tag{1}
\]
对角奇性可去，和式绝对收敛但有符号。本项目 \(F^{(2)}\) 与其关系为
\[
 c_k={e^{i\pi/4}\over\sqrt{8\pi k}},\qquad
 F_{\rm old}(\theta)=-\int_\Gamma e^{-ik\theta\cdot a}q(a)\,ds_a,
 \qquad F^{(2)}=c_kF_{\rm old}.
\]
所以不能把 (1) 的 \(F_{\rm old}\) 直接换成本项目 \(F^{(2)}\) 而保留常数。

**当前已接受输入。** GM5917951e76273aa1（MCP 实际条目 id 为 5917951e76273aa1）明确是 main 的 UNPROVED 假设。原生事实 e4c1af8963ee1d40 支付原盘上
\(\sigma_z^s=\sigma_w^s\)，含连续奇异部分与原子；没有支付共同质量为零。
0e9e4b0317bb0e20 给出完整源接口下的增长、局部指数控制以及原测度的带 joint-exit 余项估计；其半阶矩结论仍分别要求余项衰减、加权熵和或额外 interior joint-growth 前件。本件不承担 max2 的那些消费者。

[common_factor_downstream_audit](common_factor_downstream_audit.md) 写作时仍把平衡当条件；本件只按已接受 e4c1af8963ee1d40 更新这个前件，不提升它的其余 advisory 结论。尤其 \(\Psi^{\pm1}\) 在原盘提升上成为 Smirnov 可逆元不等于有界、\(H^1\)、有奇异端迹或可积。共同尺度 \(E\) 仍有共同奇异分母。

**完整核及 sheet 的固定。** 为避免和径向 \(E=e^{R/2}\) 混名，把 accepted statement 中的整个核 \(E(t)\) 在本文记成 \(\mathcal E_+(t)\)，而 \(\mathcal E_-=\mathcal E_+-iJ/2\)。始终用同一原 S、原 \(R\)、完整 \(\Gamma\) 和实际 \(q\)：
\[
\begin{gathered}
 \delta_a=a-a_0,\quad E=e^{R/2},\quad \Psi=(z-a_0)/E,\\
 z=a_0+E\Psi,\qquad w=\bar a_0+E/\Psi,\\
 L_a=R+\ell_a(z)+\ell_a^*(w),\qquad
 t_a=(z-a)(w-\bar a)=e^{L_a},\\
 \mathcal K_\pm(a;s)=\mathcal E_\pm(t_a)-{J(t_a)\over4\pi}L_a,\\
 p=\int_\Gamma\mathcal K_+q\,ds,\qquad
 p^{-1}=\int_\Gamma\mathcal K_-\bar q\,ds .
\end{gathered}\tag{2}
\]
这里
\[
 p=p_0e^{ikE h_d(\Psi)},\quad
 p_0=e^{ikd\cdot a_0},\quad |p_0|=1,\quad
 h_d(v)={e^{-i\alpha}v+e^{i\alpha}/v\over2}.
\tag{3}
\]
左端乘积严格等于一；任何随 \(E\) 改变的入射归一化都不合法。

令 \(r_a=e^{L_a/2}\)，其对数**定义为** \(L_a/2\)，不是在每点重新取主值。准确的特殊函数读法是
\[
 \mathcal K_+={i\over4}H_0^{(1)}(kr_a),\qquad
 \mathcal K_-=-{i\over4}H_0^{(2)}(kr_a)
 \quad\text{于 }\log(kr_a)=\log k+L_a/2.
\tag{4}
\]
这由整个核的 \(Y_0\) 级数直接对应得出；第二条是同一实际场的解析共轭，不是另一个出射实验。[DLMF 10.8.2](https://dlmf.nist.gov/10.8#E2)、[10.4.3–4](https://dlmf.nist.gov/10.4#E3) 给出所用级数及连接式。

为准确处理任意大绕层，在一个点附近选 \(\epsilon\in\{1,-1\}\)，使
\[
 u=\epsilon E,\quad v=\epsilon\Psi,\quad
 |\arg u|\le\pi/2,\qquad
 R/2=\Log u+\pi i j,\quad j\in\mathbb Z .
\tag{5}
\]
因此 \(z=a_0+uv,\ w=\bar a_0+u/v\) 仍是原坐标；\((-1)^j=\epsilon\)。这是参考扇区坐标，不换 S、R 或覆盖。相邻图改变 \((u,v,j)\) 的方式由 (5) 唯一匹配；\(j\) 不能独立挑选。若坚持 \(u=E\)，\(j\) 只能为偶数；这正是 \(E\) 本身已记录一半总对数绕行的表现。

当两个坐标都大时，所有源点上
\[
\begin{split}
 \ell_a(z)&=\log\left(1-{\delta_a\over uv}\right),\\
 \ell_a^*(w)&=\log\left(1-{\bar\delta_a v\over u}\right),\\
 \widehat r_a&=u\exp[(\ell_a+\ell_a^*)/2],\qquad
 L_a/2=\log\widehat r_a+\pi i j.
\end{split}\tag{6}
\]
前两对数为趋零的 Taylor 支，与既有规范源对数相同；后一 \(\log\widehat r_a=\Log u+(\ell_a+\ell_a^*)/2\) 在参考图中。由准确整数阶继续式，
\[
\begin{split}
 H_0^{(1)}(e^{\pi ij}\widehat r)
    &=(1-j)H_0^{(1)}(\widehat r)-jH_0^{(2)}(\widehat r),\\
 H_0^{(2)}(e^{\pi ij}\widehat r)
    &=jH_0^{(1)}(\widehat r)+(1+j)H_0^{(2)}(\widehat r).
\end{split}\tag{7}
\]
自变量的 \(k\) 可共同插入。继续按对数路径理解，不能只按复数 \(e^{\pi ij}\) 的数值理解。[DLMF 10.11.6–8](https://dlmf.nist.gov/10.11#E6)。等价地，(2) 在 \(L_a\mapsto L_a+2\pi ij\) 下两核均增加 \(-ijJ/2\)。这项完整 \(J\) monodromy 已全部包含在 (7)，不是误差。

**扇区与可检查的误差。** 本件只使用固定阶 \(\nu=0\)、固定 \(k>0\) 的大自变量展开。\(H^{(1)}\) 的适用辐角区间为 \([-\pi+\delta,2\pi-\delta]\)，\(H^{(2)}\) 为 \([-2\pi+\delta,\pi-\delta]\)；平方根随所列辐角。两者共同区间是 \([-\pi+\delta,\pi-\delta]\)。取一项后，指数前括号的误差在闭子扇区上为 \(O_\delta(|kr|^{-1})\)。依据是 [DLMF 10.17.5–7](https://dlmf.nist.gov/10.17#E5) 及 [10.17.13–15 的复误差界](https://dlmf.nist.gov/10.17#E13)，包括 10.17.14 已更正的变差因子。本文不取频率趋无穷，也不作边界层或指数改进展开。

具体记
\[
 B(v)=|v|+|v|^{-1},\qquad
 b_a(v)={\delta_a/v+\bar\delta_a v\over2}.
\]
固定源紧性给 \(|b_a|\le C B(v)\)。在 \(B(v)/|u|\) 足够小时，(6) 的逐源 Taylor 式为
\[
 \widehat r_a
 =u-b_a(v)+{|\delta_a|^2-b_a(v)^2\over2u}
       +O\!\left({B(v)^3\over |u|^2}\right).
\tag{8}
\]
特别地 \(v\) 在固定紧环带时，误差 \(O(|u|^{-2})\) 一致于全壁源点，不要求 \(v\) 收敛。一般联合无穷只给 \(B(v)/|u|\to0\)；要把相位校正 \(\exp(O(B^2/|u|))\) 展成 \(1+o(1)\)，还须 \(B(v)^2/|u|\to0\)。不能只由根号的相对误差小推断其指数误差小。

用参考扇区内的完整 Hankel 积分定义
\[
\begin{split}
 {\cal P}_f&={i\over4}\int_\Gamma H_0^{(1)}(k\widehat r_a)f(a)\,ds_a
       =c_k u^{-1/2}e^{iku}\,{\cal B}_f^+(u,v),\\
 {\cal M}_f&=-{i\over4}\int_\Gamma H_0^{(2)}(k\widehat r_a)f(a)\,ds_a
       =\bar c_k u^{-1/2}e^{-iku}\,{\cal B}_f^-(u,v).
\end{split}\tag{9}
\]
\({\cal B}\) 在这里是由等式**准确**定义的完整振幅，不是首项截断；\(u^{-1/2}\) 用参考 \(\Log u\)。设
\[
 {\cal A}_f^+(v)=\int_\Gamma e^{-ikb_a(v)}f(a)\,ds_a,\qquad
 {\cal A}_f^-(v)=\int_\Gamma e^{ikb_a(v)}f(a)\,ds_a.
\tag{10}
\]
由 (8) 和上述复误差界，
\[
 {\cal B}_f^\pm={\cal A}_f^\pm+O_{\mathscr K}(|u|^{-1})
 \quad(v\in\mathscr K\Subset\mathbb C^*).
\tag{11a}
\]
这是**加性**振幅误差；若 \({\cal A}=0\)，仍合法，但不能除以 \({\cal A}\)。对可变 \(v\)，若 \(B^2/|u|\le1\)，同一逐核估计给
\[
 |{\cal B}_f^\pm-{\cal A}_f^\pm|
 \le C e^{CB}{B^2\over|u|}.
\tag{11b}
\]
更弱但更广的界
\[
 |{\cal B}_f^\pm|\le Ce^{CB}
\tag{11c}
\]
只需 \(B/|u|\) 足够小且 \(|u|\) 足够大：用
\(|\widehat r_a-u|\le CB,\ |\widehat r_a|\asymp|u|\) 即可，不需要展开相位校正。常数可取同时适用于 \(f=q,\bar q\)。本件没有选择一个局部 source patch 替代全壁。

**一个准确、可独立核验的条件引理。** 假设 (2) 的完整源接口成立。给定紧环带 \(\mathscr K\Subset\mathbb C^*\) 与 \(\delta>0\)，存在 \(M=M(\Gamma,q,k,a_0,\mathscr K,\delta)\)，使原 S 上不可能同时有
\[
 |E|>M,\qquad \Psi\in\mathscr K,\qquad
 \left|\Im{R\over2}\right|\le\pi-\delta .
\tag{12}
\]
最后一项是**真实未取模的对数**限制。不能把它改成
\(|\arg E|\le\pi-\delta\) 而忘记整数。

推导很短但包含重要的域条件。此时直接使用共同扇区图取 \(u=E,v=\Psi,j=0\)，暂不用 (5) 为覆盖一般 sheet 所选的右半平面图；以一个略小固定扇区余量覆盖所有源点的 \(r_a\)。由 (2)、(9) 得
\[
 1=pp^{-1}
 ={1\over8\pi k E}{\cal B}_q^+(E,\Psi)
                         {\cal B}_{\bar q}^-(E,\Psi),
\qquad
 E={1\over8\pi k}{\cal B}_q^+{\cal B}_{\bar q}^-.
\tag{13}
\]
在紧环带上 (11a) 使右侧一致有界。两条源相位的指数已准确抵消；角振幅零点只使上界更小，不是本条引理的例外。它是一条同一 S 上的点集排除，不需要端点存在、\(\Psi\) 的极限或另造概率测度。

在同一真实扇区，若允许 \(B=B(\Psi)\) 增长而保持 \(B/|E|\to0\)，由 (11c) 仍有必要条件
\[
 |E|\le C e^{CB},\qquad
 B(\Psi)\ge c\log|E|-C .
\tag{14}
\]
所以在这一扇区，\(B(\Psi)=o(\log|E|)\) 的联合逃逸也被排除。该结论弱于“所有联合逃逸排除”，强于把两个核各自估成 \(e^{k|E|}\) 后得到的结果。它尤其没有把 \(\Psi\) 预设为紧环带。

**一般 sheet 的完整乘积，及其残留可行机制。** (7)、(9) 给出两条准确式
\[
\begin{split}
 p&=u^{-1/2}\left[
 (1-j)c_ke^{iku}{\cal B}_q^+
 +j\bar c_ke^{-iku}{\cal B}_q^-\right],\\
 p^{-1}&=u^{-1/2}\left[
 -jc_ke^{iku}{\cal B}_{\bar q}^+
 +(1+j)\bar c_ke^{-iku}{\cal B}_{\bar q}^-\right].
\end{split}\tag{15}
\]
这些式子与 (3) 一起使用；没有把 \(p\) 当一个可调未知常数。相乘为
\[
\begin{split}
 u={}&j(j-1)c_k^2e^{2iku}{\cal B}_q^+{\cal B}_{\bar q}^+\\
 &+(1-j^2)|c_k|^2{\cal B}_q^+{\cal B}_{\bar q}^-\\
 &-j^2|c_k|^2{\cal B}_q^-{\cal B}_{\bar q}^+\\
 &+j(j+1)\bar c_k^2e^{-2iku}{\cal B}_q^-{\cal B}_{\bar q}^- .
\end{split}\tag{16}
\]
这是保留完整 \({\cal B}\) 的**准确式**。它没有新的独立代数信息；新增的是 (11) 赋予它的尺度与误差。先把 \({\cal B}\) 换成 \({\cal A}\) 再称 (16) 准确，会丢掉余项。

对紧环带，立即得到一个不除任何源量的必要条件
\[
 |u|\le C_{\mathscr K}(1+|j|)^2 e^{2k|\Im u|}.
\tag{17}
\]
因此若 \((1+|j|)^2e^{2k|\Im u|}=o(|u|)\)，这样的原共同零序列不可能存在。可变角变量时，准确对应为
\[
 \log|u|\le C+2\log(1+|j|)+2k|\Im u|+CB(v).
\tag{18}
\]
这里 \(j\) 可以随实际点任意变化；误差控制不要求先把它有界，因为整数继续是准确的。

这也说明一般反证为什么没有闭合。即使 \(j\) 固定且 \(v\) 留在紧环带，指数增长仍能抵消 \(u^{-1}\)。例如在严格附加条件
\[
 \Im u\to+\infty,\quad
 j\notin\{0,-1\}\text{ 固定},\quad
 |{\cal A}_q^-(v){\cal A}_{\bar q}^-(v)|\ge c>0
\]
下，(11a)、(16) 的必要渐近为
\[
 u=j(j+1)\bar c_k^2e^{-2iku}
       {\cal A}_q^-(v){\cal A}_{\bar q}^-(v)(1+o(1)),
\qquad
 \Im u={\log|u|\over2k}+O(1).
\tag{19}
\]
两条完整式还要求
\[
 p^2={j\over j+1}
       {{\cal A}_q^-(v)\over{\cal A}_{\bar q}^-(v)}+o(1),
 \qquad p=p_0e^{iku h_d(v)}.
\tag{20}
\]
下半平面的对应式用 \(j\notin\{0,1\}\)、
\({\cal A}_q^+{\cal A}_{\bar q}^+\)、\(j(j-1)c_k^2e^{2iku}\)，
并有 \(\Im u=-(\log|u|)/(2k)+O(1)\)、
\(p^2=((j-1)/j)({\cal A}_q^+/{\cal A}_{\bar q}^+)+o(1)\)。

(19)–(20) **不是实际源端存在的构造**，只是原方程未被这些条件本身排除的必要平衡形式。两个入射指数和完整 \(q/\bar q\) 仍要同时匹配。反之，在参考上半平面 \(j=0,-1\) 时，(16) 没有增长的负指数项，紧环带上的无穷零点被排除；下半平面 \(j=0,1\) 类似。这些特殊整数与 (12) 的扇区覆盖相容。

两个指数的大小在 \(\Im u=0\) 两侧交换。参考变量选在右半平面使 \(\widehat r_a\) 始终远离 Hankel 展开的扇区边界；原 sheet 的改变由 (7) 记录。不能把某条实际路径称为“最终在好扇区”，也不能跨越继续边界而继续使用无附加项的单指数公式。若坚持原 \(E\) 图并逼近共同扇区边界，需要更换参考图并保留变化后的整数，而不是假定统一相对误差。

**完整角振幅及其零点。** (10) 的四个函数不是四个可自由指定的系数。准确关系为
\[
 {\cal A}_q^-(v)={\cal A}_q^+(-v),\qquad
 {\cal A}_{\bar q}^-(v)
   =\overline{{\cal A}_q^+(1/\bar v)},\qquad
 {\cal A}_{\bar q}^+(v)
   =\overline{{\cal A}_q^-(1/\bar v)}.
\tag{21}
\]
在 \(v=e^{i\theta}\) 上，
\[
 {\cal A}_q^+(e^{i\theta})
   =-e^{ik\theta_{\rm vec}\cdot a_0}
           F^{(2)}(\theta_{\rm vec})/c_k .
\tag{22}
\]
故这些是实际完整远场的复角延拓，不是局部源的代用品。实际散射非零只给它们不恒零，不给无零。它们在 \(\mathbb C^*\) 全纯，在每个紧环带只有有限零点；零点可以被实际 \(v(s)\) 接近任意快，且在趋于零／无穷的复角方向没有统一下界。

离所有有关零点一个固定距离，(11a) 可升级为相对式，所以 (19) 合法。在零点附近只能保留完整 \({\cal B}\) 或逐阶加性展开；首项消失可能改动对数带的系数，不能被一概删去。在 \(|v|=1\) 上
\({\cal A}_q^+{\cal A}_{\bar q}^-=|{\cal A}_q^+|^2\)，但复角处不是绝对平方。同向的两乘积也不是这一个平方。R004 的有符号常数及仿射排除都没有填上这一步。

**接受的共同奇异平衡究竟允许怎样的 \(\Psi\)。** 原盘上写
\[
 \sigma_z=h_zm+\sigma,\quad \sigma_w=h_wm+\sigma,\quad
 \log(\Psi\circ\pi)=(L_z-L_w)/2 .
\]
最后一个对数用已固定盘上分支；原 S 上的 \(\Psi\) 单值不意味着它的对数下降。精确模关系是
\[
 \log|\Psi\circ\pi|={P(h_z-h_w)\over2},\qquad
 \log|E\circ\pi|=\log\rho+P\sigma+{P(h_z+h_w)\over2}.
\tag{23}
\]
它不给 \(P(h_z-h_w)\) 的点态有界性，特别不能从“无奇异项”推出它在 \(\sigma\)-奇异端有有限迹。Smirnov 的 \(m\)-几乎处处有限边界性质不是在奇异测度上的同一个结论。

甚至若再使用 e4c1af8963ee1d40 所列的正 Poisson 比值输入，能读出的安全加强也只是：在 \(\sigma\)-几乎处处的固定非切向锥，
\[
 P(h_zm),P(h_wm)=o(P\sigma),\quad P\sigma\to\infty,
\qquad
 \log|\Psi|=o(\log|E|).
\tag{24}
\]
因而 \(B(\Psi)=|E|^{o(1)}\)，仍不等于 \(B=O(1)\) 或
\(B=o(\log|E|)\)。式 (24) 在本件是利用已列正比值定理的 advisory 推论，不冒充 e4 原 statement 新增加的结论，也不涉及复杂 Cauchy 变换之比。

这一点有两个不同影响。它足以使 (8) 的指数相位误差
\(B^2/|E|\) 在这些锥内趋零；但 (11b) 的角积分损失仍为
\(e^{CB}\)，并不保证它比 \(|E|\) 小。条件 (14) 所需的角变量控制因此没有自动得到。式 (24) 更没有约束 \(\Im R\) 的取模值、真实整数 \(j\)，或保证原覆盖中的路径反复进入 (12)/(17) 可排除的集合。有限原端点、等奇异质量与 R008 有限基底界，分别涉及不同的量，不能拼成这个缺失蕴含。

**可交给后续 worker 的精确内容与停止线。** 若 main 有具体消费者，可将 (12)–(18) 作为一个整体条件性 lemma 来做正式核验：从 accepted 的 (S) 接口出发，证明带真实整数的完整 Hankel 振幅展开、准确乘积式、紧环带扇区排除，以及可变角变量的 \(e^{CB}\) 损失。应一次保留两相、所有 \({\cal B}\) 和扇区转换，不拆成“已知核渐近”“已知乘积等于一”等装饰性小事实。它不需要重做 R002/R004/R008 已审链，也不需要假设共同奇异质量为零。

但**这一 lemma 单独并没有把现有原尾部问题降低到已付消费者**。进一步有用的源输入必须是例如：原完整源迫使所有需处理的联合无穷路径进入 (18) 右侧为 \(o(\log|E|)\) 的区域；或者在剩余整数／复角零点机制上，(15) 与固定 (3) 存在可证明的不相容关系。这里没有这种定理。把“共同对数主阶相同”改写为“\(\Psi\) 有界”，把 (16) 删除同向项，或把实际角零点改成泛型非零，都会把未付箭头写进假设。

所以本轮建议是保留这一**有限、确切的条件性源限制**及其全部损失，而不把它宣布为已找到全局 M 新桥。若实际 sheet／角变量消费者没有进展，仅重复乘积恒等式会回到 R008 §3 的失败。此处不接手 max2 的原覆盖 exit/return 和熵估计，不接手 sub1 的 mixed 局部继续或 max 的 W；W7 独立保留。去重查询看到 max2 曾在 GM60e539a69032a32b、GMcab8b7691f2aff9a 表示自发筛查同一猜想，均为 open direction/plan；本件按本次明确分工完成 sectorial audit，未改派或联系其他 actor。

C093–C095 的完整补偿源教训在这里落实为全壁 \(q,\bar q\)、完整 \({\cal B}\)、所有绕层项和固定入射系数。本文没有导入其三维反例，也没有构造新的物理源或物理障碍。Jordan 连通性已在规范 \(\ell_a\) 的共同绕数中使用；仅凭本次局部大自变量展开，还没有从完整连通壁提取新的全局不相容性。

**准确阅读账本。** 只读本项目及所供应镜像；没有访问其他项目／运行档案，没有 worker-local memory 读取。下面区分全文、选段和只作索引核对。被截断的返回不算全文；本件用于结论的关键缺段已按所列范围补读。

| 来源 | 本轮实际读段、版本和用途 |
|---|---|
| PROBLEM.md；expert_guidance/GUIDANCE.md；OPERATOR.md | 前两份全文；OPERATOR 读取了文件输出，现行报告偏好与 2026-10-21 授权适用，旧阶段操作不适用。没有改目标。 |
| literature/notes/planar_positive_history_coverage.md | 覆盖表、E02H/E04/E08 的精确路径、原审查范围及读账本；作为定位索引，不当原证明。 |
| GM5917951e76273aa1 | gm_get 去掉显示前缀 GM 后取回全文，明确 UNPROVED；显式 project 名的首次调用报错，未把报错当没有条目。 |
| e4c1af8963ee1d40 | fact_get 完整 statement；返回的 proof 字段是 P/JP 外部定理与读取范围说明，已全文读。本件不声称重新读取一个未显示的完整 verifier 证明。 |
| 0e9e4b0317bb0e20 | 完整 statement；proof 的完整源核及增长 §1、局部 harmonic-majorant／原退出／熵／额外 (G) 的范围。工具载荷已读，用于区分无条件与条件结论；没有重证。 |
| common_factor_downstream_audit.md | 全文 205 行；更新平衡前件的时间状态，保留共同尺度、下降、原矩和相关性缺口。 |
| R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | 全文 §§1–6，G.1–G.5、固定 sheet、源面止步及允许渐近方向。 |
| R002/results/lanes/X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md | 全文 §§1–8；exact split、两轴阶乘类、原单位半轴、内外分支区别。覆盖索引绑定 SHA256 2c1ae9bf56d93253f48d44aa23352c8823aeac695448fbdae15043008412d6f5。 |
| R002/results/math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md | 全文，初次合并输出末段截断后以 52–89 行补读；中心／支变换及 iff 抵消。覆盖索引绑定 SHA256 a3da0a1871925ba18258d82f0f021c180235483ab5e531e75ccf94bbe90b5be4。 |
| R002/results/reviews/source_scope/FIRST_REPORT.md | 初次返回的 §§1–5 与末部；300–399 行另行完整读，覆盖 §§9–13 的条件、共轭注意、完整对象裁决和第一未付箭头。没有声称重读被初次工具截去的 §§6–8 全部正文。 |
| R002/results/reviews/ROOT_ADJUDICATION.md | 全文；确认 M004、两份 Hardy 对象与其他作者稿的原等级。 |
| R002/results/math/M_LAYER_CONTINUATION_AND_INCOMING_001.md | 全文，作者级；核对外侧延续与原内侧积分不同、固定 incoming atom。未导入其中未审一般 regularity 猜想。 |
| R004/results/math/M_ACTUAL_MODAL_OFFSET_001_v2.md | 全文，尤其固定 far-exterior deck 上正常收敛、带符号半转常数、末尾未付范围。覆盖索引绑定 SHA256 4bb70ee55deab79e8f23997a95b041a39539c7d79bc62f0c7ddb3987c0841d09。 |
| R004/results/math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md | 全文 §§1–7；四类直线及真实源应用，不外推弯曲分量。覆盖索引绑定 SHA256 19487082ce1f2364af64c017d9eb024483bade5b527fa5a9a8f15c5e8b465b27。 |
| R004/results/reviews/source_affine/R1/FIRST_REPORT.md；同目录 R2/FIRST_REPORT.md | 分别 1–105、1–100 行；精确 accepted scopes、两位各审完整两稿、依赖边界。不是本件重读两份完整长重建。 |
| R004/results/reviews/ROOT_ADJUDICATION.md | 全文；冻结对象／两审查实际范围／禁止的外推。 |
| R008/PROOF_INVENTORY.md；R008/REVIEW_SCOPE.md | 两份全文；首先校正文件在 R008 根而非 results/ 下的定位；历史 AUTHOR 与 AUDIT_FINDING_ONLY 分开。 |
| R008/results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md | 全文 §§0–7；尤其 §2 有限基底、§3.1 的实际两相乘积 (3.7)、§3.2 尾债、§4 与 §7 完整 annular-cut/source-reference 匹配。SHA256 按已读索引与审查绑定为 48fd80fc1579eb8d9bc6e144b213954cf36d9c231667a763196eb48046bb454a。 |
| R008/results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/FIRST_REPORT_002.md | 全文；合并返回头部短截断后另补 1–43 行。原审查已读全有限基底链，明确不提升 MAIN003 §§3–4、7 的无穷尝试。 |
| R008/results/frozen/A_RESUME_003/A001_GLOBAL_DEFECT_AND_SOURCE_INFINITY.md | 全文；只用于识别旧失败，不能使用撤回的 §§6–7。 |
| 同目录 A002_GLOBAL_DEFECT_CORRECTION.md | 完整读撤回说明、§§2–3 与后部结论；工具截断的 §4 中段不计全文重读。不依赖其被截段的证明。后续已审有限基底链另行保留。 |
| 同目录 A003_PHASE_LOCKING_CHECK.md | 全文；它是有限角点假设族的端点相位约束，不是联合无穷振幅定理。 |
| R008/results/frozen/MAIN_002/PERSONAL_DERIVATION_002_v2.md | 只读标题及 infinity/phase/return 相关命中行定位；未读整稿、未把其中更多作者结论当已付，不接手该任务。 |
| DLMF，公开在线版本页面标示 1.2.8，2026-09-15；访问 2026-10-21 UTC | 10.8.2、10.4.3–4、10.11.6–8（另见 9 的显示公式，未以它承重）；10.17(i) 5–7 及 (iv) 13–15、2014 误差项勘误。直接读数学正文、辐角与误差条件。未声称读其引用的 Olver/Watson 书本原页，未调用指数改进公式。 |
| remote_source_magnification_appendix_audit.md | 全文 94 行；保留“Appendix A.2 未取得，仅 p.536 preview”。DGS 指向该节的实际位置是印刷 p.497。没有重新访问受限原文，没有从不可访问推断其数学内容或否定定理。 |
| MCP 去重搜索 | fact_search 返回两项指定 accepted facts 及无关 W/角入射结果；gm_search 返回 main 猜想、max2 open plans 及旧 R002 增长记录。无新的验收、无本任务 fact 提交；无关事实未作推导前提。 |

报告中 (8)–(24) 的本次推导均是 advisory，不能作为 native predecessor。没有数学计算、数值探针、新 actor、事实提交、物理反例构造、外部消息或向外发布；本地文档读取和本文件写入不改变该边界。
