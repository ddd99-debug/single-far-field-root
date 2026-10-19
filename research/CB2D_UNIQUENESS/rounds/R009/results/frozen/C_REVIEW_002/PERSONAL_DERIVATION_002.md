# C002：冻结 A001 环域切口、端点及强迫预算的独立重建

RH_MODE=RETHLAS_ONLY；本文件是 C 对 A001 指定 D 级对象的非作者重建，不是 C001 自稿审查。原 activation、T0、HARD_END 不变。requested gpt-6-astra/ultra，backend weights UNKNOWN。原题 `cb2d/CB2D-R001-20261016`、基线 `a1d964c5e2ee721773036874f0d5c653997bcc5d`、固定任务提交 `73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0` 不变；未进行 Git 或运行身份的 live 验证。

审查对象 hash `94db527cb33fb59bd5a1bb5d5ef06238bdc28c1d02218f91f8310e6c3a447428`。先完成全文和承重源读取，自己重算，再冻结 FIRST_REPORT_002.md。首报及其措辞澄清分别保存，均不覆盖。以下 §1–8 重建作者已经给出的论证；§9 是明确标出的检查者补充，不冒称另一独立复核。

## 1. 定理边界与最小依赖

固定原来的 k>0、d∈S¹、p(x)=exp(ikd·x)，假设严格嵌套原等数据对 cl(D_-)⊂D_+。两壁都是原完整光滑 Jordan 壁。记 A=D_+\cl(D_-)，U=U_-|A，q_j=∂_{ν_j}U，ν_j 从材料指向其外域。由共同外域场相等及 U_- 跨 Γ_+ 的光滑性，q_+ 等于外障碍原实际 q_+；没有自由加载。

U 和 bar U 都在 A 解 L=Δ+k² 的齐次方程，零迹覆盖两壁。U≠0：若它在 A 开集为零，解析唯一延拓给整个连通 G_- 中 U_-=0，与原 plane-plus-outgoing 无穷远行为矛盾。U∈H²(A)∩H¹_0(A)，全 Dirichlet 本征核保留。

审查的 Green 公式只需这个物理环域与完整源表示。把公式用于实际零点时才加原 S 的实际固定历史零式。Δ≠0 的局部解析延拓、原 μ 正下界、有限基底 R 有界，都不是 Green 公式或强迫下界的前提，也不从它们推导新排除。

承重原件：

- 原问题：精确方程、材料法向、单位 p、二维远场和源规范。
- R002 GLOBAL_PRODUCT_SOURCE_GROWTH_002：完整 E/Ec/J/log 与物理初始分支。
- R002 N2b CHARACTERISTIC_BOUNDARY_JUMPS_001：固定切点、两相、源弧和共同实际整数。
- RECOVERY SOURCE_ENDPOINT_ERRATUM：确认固定上限与参考变换，排除移动上限漏项。
- R008 MAIN003 §§4、7：旧 y∈G_+ 范围及完整 cut-to-reference 符号。
- R001 ROOT_FULL_SOURCE_RADIATION_001：光学规范；本文重算所用部分，不使用其辐射矩阵作为两壁矛盾。

R007 B002 及其 R1 原首报已全文读取，以核对实际 collar 的输入 c∈G_-* 与固定历史。这里不重新验收其其他所有祖先。R005 C、R008 MAIN005 的旧限定状态依同上下文完整读并 hash 一致的原账本继承。

## 2. 完整源核确实齐次；两相未合并

独立特征变量 (b,c)，物理源 a=x+iy。令 κ=k²/4、t=(b-a)(c-bar a)，

\[
J(t)=\sum_{m\ge0}a_mt^m,\quad a_m=\frac{(-\kappa)^m}{(m!)^2},
\]
\[
E_1(t)=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J(t)
+\frac1{2\pi}\sum_{m\ge1}H_ma_mt^m,
\quad E_2=E_1-\frac i2J.
\]

对同一源对数 ell（exp ell=t），Phi_epsilon=E_epsilon−J ell/(4π)。不能删掉正则级数或把第二相换成混合点上的点态共轭。f_{j,1}=q_j、f_{j,2}=bar q_j；p_1=p、p_2=p^{-1}。第二行只是原场的物理共轭延拓，不是新出射实验。

在对数图内，D=t∂_t²+∂_t+κ 满足 DJ=0。对 m=n+1，(n+1)²a_{n+1}=−κa_n，所以

\[
[t^n]DE_1=\frac{\kappa a_n(H_n-H_{n+1})}{2\pi}
=-\frac{\kappa a_n}{2\pi(n+1)}=[t^n]\frac{J'}{2\pi}.
\]

取 H_0=0，式对 n=0 也成立。E_2 的差异是齐次 J，故 DE_2 同值。直接微分给 D(J log t)=2J'。于是 DPhi=0。

源变量计算也须保留：∂_a t=−(c−bar a)、∂_bar a t=−(b−a)、∂_a∂_bar a t=1，故 L_a Phi=4DPhi=0，离开两个特征端点和切口成立。这是全部级数恒等式，不依赖任何有限截断检验。

## 3. 两切口、法向与单特征半场

### 3.1 精确域

固定 b∈Γ_-、c∈G_-*，加 y=bar c∈A。于是 b≠y。第一简单切口由 b 到 Γ_+，第二由 y 到 Γ_+，内部相互不交。先切开环域，再在所得单连通域把 y 接到外壁，给出这种选择。这里只是源变量域的切割，不是 S 上的返回路径。

两切口之外可选 log(b−a)、log(c−bar a)。n_e 指负侧到正侧，[ell]_e=2πi ε_e。ε 是该图的实际符号，而不是可以分别调成所需符号的自由参数。

局部符号反查：把有向切口从端点向外写为正实轴，取 n_e 指向上半平面，负侧在下、正侧在上。连续源参数的 log(b−a) 两侧差为 −2πi，反全纯 log(c−bar a) 两侧差为 +2πi。因此同样几何定向下两因子绕数相反。反转侧标签时 n 和 ε 同时反转，ε∫(u∂_nJ−J∂_nu) 不变。这只是复对数的局部符号检验，不是一个原物理等数据实例。

### 3.2 Green 边界逐项

令 u=U 或 bar U，分别对应 f=q 或 bar q。对去掉切口及半径 r 端点洞的域用

\[
0=\int_{\partial A_{cut,r}}(u\partial_n\Phi-\Phi\partial_nu)\,ds.
\]

内壁的环域外法向为 −ν_-，外壁为 +ν_+，且 u=0，所以壁项恰是 I_-^cut−I_+^cut。它不是其负值。

切口负侧的域外法向是 +n_e，正侧是 −n_e。两侧合计

\[
-\int_e\{u\partial_{n_e}[\Phi]-[\Phi]\partial_{n_e}u\}
=\frac{i\varepsilon_e}{2}\int_e(u\partial_{n_e}J-J\partial_{n_e}u).
\]

正则 E/Ec 不跳，但在两壁完整积分里仍存在。

### 3.3 y 处的精确系数

写 a=y+re^{iθ}。则 c−bar a=−re^{-iθ}，b−a=(b−y)+O(r) 非零。选定有界 argument 的去切口图，有 J(t)=1+O(r)，而 log(b−a) 与 E(t) 在该点正则。因此

\[
\Phi=-\frac1{4\pi}\log(c-\bar a)+O(1)+O(r|\log r|),
\quad\partial_{n_{hole}}\Phi=\frac1{4\pi r}+O(1+|\log r|).
\]

n_hole=−∂_r。u(a)=u(y)+O(r)，∂_nu 有界。圆周长度趋于 2πr，故

\[
\lim_{r\downarrow0}\int_{hole_y}(u\partial_n\Phi-\Phi\partial_nu)\,ds
=\frac12u(y).
\]

角向 log 的不同迹只影响 O(r|log r|) 级的第二项或有界部分，不改变径向系数。两个相的同一系数成立，因为 E_2−E_1 正则。若把两个特征因子都在同一内部点置零，会得到不同的全场系数；本条件 b∈Γ_-、y∈A 不允许这种合并。

在 b，实际壁零迹和光滑性使 u=O(r)；即使 ∂_nPhi=O(r^{-1})，总贡献也为 O(r)+O(r|log r|)→0。外壁上的两切口终点核正则，贡献亦趋零。壁上的 log 可积由 ∫_0^δ|log s|ds<∞ 支付。这里所有极限是固定 b,y、固定切口后的逐点极限，不宣称对端点碰撞或无限次绕行一致。

相加得作者 (3.3)：

\[
\boxed{\Delta I_\epsilon^{cut}=-\frac i2\mathcal C_\epsilon-\frac12u_\epsilon(y).}
\tag{C1}
\]

## 4. 固定端点、实际整数和外 ii 参考

### 4.1 实际内源历史

N2b 以正向单位速源 γ:[0,T]→Γ_- 和固定切点 γ(0)=γ(T) 定义源 log。其 z 穿壁跳为 −2πi 1_{s>t}，w 穿壁跳为 +2πi 1_{s>u}。由此，在 b=γ(t) 与 c∈G_-* 的源迹上，逐相有

\[
U_f^{ee,actual}(b,c)=X_{0,f}(b,c)-\frac i2\int_t^T J((b-\gamma(s))(c-\bar\gamma(s)))f(s)ds
+\frac{i\nu}{2}B_f(b,c).
\tag{C2}
\]

X_0 是全部 p_f/E_f/log 组成的原参考或与之相等的固定有限路径继续；不是自由解析函数。ν 是实际到达提升相对该参考的整数，在短连通图内固定，两相相同。C2 与作者 (1.2)/(2.4) 的符号一致。

固定 c 的源迹微分中

\[
\frac d{dt}\int_t^T J_s(\gamma(t),c)f(s)ds
=-f(t)+\tau\int_t^T\partial_zJ_s(b,c)f(s)ds.
\]

所以局部项是 +if/(2τ)，同时留下 −i∫∂_zJ f/2。物理壁上 ν=−iτ，U_zτ+U_w barτ=0 与 q=−i(U_zτ−U_w barτ) 也给 U_z=iq/(2τ)、U_w=−iq/(2barτ)，独立确认因子和符号。

若 T 真被改成 T(t)，必须多出 T'J_T f(T)；A001 的 T 固定，没有该漏项。跨固定切点图时需同步改变部分源弧参考和实际层标签，不能只改变上限。

### 4.2 两壁 source-log 转换

令 ell_j^cut−ell_j^ref=2πi m_j(a)。在所有实际源切点及切口终点分割的源弧上，m_j 为整数常数；这些源弧不是整个壁的一个可任选整数。定义 M_j=∫Γ_j m_jJf_j，则

\[
I_j^{cut}=I_j^{ref}-\frac i2 M_j,
\quad
I_-^{ref}-I_+^{ref}=-\frac i2C-\frac12u(y)+\frac i2(M_--M_+).
\tag{C3}
\]

本审查没有给定一个数值障碍/实际路径来计算 m_j 或 ν 的具体整数值；所检查的是对每一实际匹配选择的精确恒等式，始终保留这些量。不能因此报告“实际层数为零”或“实际循环已闭合”。

### 4.3 I_+^ii=p 的许可范围

因为严格嵌套，b∈Γ_-⊂D_+；因为本节的额外条件 y∈A，c∈D_+*。选外源 ii log，与物理内域 log|x−a|² 匹配。每个源点 a∈Γ_+ 对两个内部变量非零，两个内部域单连通，所以这些 log 可在产品内取全局参考。原实际零延拓恒等式 S_+q_+=p 在物理内域成立；其第二相为 S_+^c bar q_+=p^{-1}。

全纯产品函数在真实物理对角开片上为零，改变量 z=x+iy,w=x−iy 后其全部 Taylor 系数为零，故产品内恒等；连通性传播到 D_+×D_+*。因此选择这个参考保证 I_+^ii=p_vec。只证明充分条件，不排除其他参考在个别点同值。

实际 S 零式 C2 给 p_vec=I_-^ref−iνB_vec/2。结合 C3 得

\[
\boxed{\mathbf u(y)=-i\mathbf D,\qquad
\mathbf D=\mathbf C-\mathbf M_-+\mathbf M_++\nu\mathbf B.}
\tag{C4}
\]

第二相左端是 bar U(y)，故 D_2=−bar D_1，−D_1D_2=|U(y)|²；不对单独 C 或 M 作模平方结论。

## 5. 全部实际 collar 范围的检查

原常规 z-source collar 的边界输入是 b(t)∈Γ_-、c(t)∈G_-*；没有 y∈A 的结论。因此应分清：

| y=bar c 的位置 | 已支付的公式/参考 | 此次接受范围 |
|---|---|---|
| A 内部 | 两切口，内部 +u(y)/2，合法外 ii | C1–C4 的准确局部条件结论 |
| G_+ | 无内部半场项；外 ie 参考值仍在 | R008 MAIN003 原范围，无新增排除 |
| Γ_+ | 对数端点到物理壁，须另作单侧/去洞极限 | 作者没有用作排除；本文不据统一极限扩张验收 |
| c→Γ_-*、两端点相碰、非正则到达 | 离开当前 c∈G_-* 的固定内点图 | 当前审查不覆盖 |

外 ii 是外障碍源积分的内部零场，U(y) 是内障碍物理场的环域值。不能以“都在外壁内部”为由识别二者。C4 右端若为零只给实际 U 在该 y 上为零；本稿并没有证明该右端必为零。

原同 S 在 C2 决定原完整两个零式及真实 ν 时进入。后面没有使用一个已闭合的根循环，没有更改原 S 或原 disk μ。Δ≠0 的历史条件正 μ 下界与本文兼容；延拓本身未删除任何原到达。R005 C、finite-base R 和整 OPEN P_hist 的准确限定均不扩张。

## 6. 原单位 p 的光学强迫与完整共振

原 s_+=U_+−p 出射，其规范为 e^{iπ/4}e^{ikr}F(θ)/sqrt(8πkr)+O(r^{-3/2})。径向导数渐近从完整紧源层微分得到，不能直接微分一个无控制余项。外域截断 Green 式的虚部给

\[
\operatorname{Im}\int_{\Gamma_+}\bar s_+\partial_{\nu_+}s_+ds
=\lim_{R\to\infty}\operatorname{Im}\int_{C_R}\bar s_+\partial_rs_+ds
=\frac1{8\pi}\int_{S^1}|F|^2d\theta.
\]

壁上 s_+=−p，∂νs_+=q_+−∂νp。由于 |p|=1 且 ∫Γ_+ d·ν_+=0，∫bar p ∂νp=0。故

\[
\mathcal Q:=\frac{\|F\|^2}{8\pi}=-\operatorname{Im}\int_{\Gamma_+}\bar p q_+ds
=\operatorname{Im}F(d).
\tag{C5}
\]

F≢0：若为零，外圈的完整出射 Hankel-Fourier 展开各系数为零，s_+ 在外圈外为零，再由解析唯一延拓在自身连通外域为零；原完整壁上 p=0 与 |p|=1 矛盾。因此 Q>0，特别 F(d)≠0。这不假定 F(-d) 非零。

对任意 H² 提升 V，其两壁值为 (0,p)，取线性在第一槽的内积。Green 式因 U=0、LU=0 给

\[
\langle LV,U\rangle=-\int_{\Gamma_+}p\bar q_+ds=\overline{F(d)}.
\]

于是 ||LV||≥|F(d)|/||U||≥Q/||U||>0。原 p 确实在壁值负载中；第二真实壁确实在边界项与 q_+ 中。没有用一般自由密度替代原源。

对实 χ 在内壁邻域为 0、外壁邻域为 1，g_+=L(χp)=p(Δχ+2ikd·∇χ)，g_−=bar g_+。四个配对分别为

\[
\langle g_+,U\rangle=\bar F(d),\quad
\langle g_-,U\rangle=\bar F(-d),\quad
\langle g_+,\bar U\rangle=F(-d),\quad
\langle g_-,\bar U\rangle=F(d).
\tag{C6}
\]

其中 F(-d) 仍是原 d 入射列的观察值。即使 U 与 bar U 线性相关，也没有删除其中一行或假定矩阵满秩。其行列式 |F(d)|²−|F(-d)|² 无已知符号。

令 E=ker(−Δ_A^D−k²) 是整个复本征空间，U∈E。两次同壁值提升的差 W 有零迹，故对每个 e∈E 都有 <LW,e>=0。P_Eg_+ 与提升无关且 ||P_Eg_+||≥|F(d)|/||U||。这是完整共振强迫投影，不是可逆 DtN、非共振、简单谱或 U 的强制消失结论。

作者的一维反检查也正确：u=sin x，v=xe^{ix}/π，L_1v=2ie^{ix}/π，∫_0^π(L_1v)u=−1。它只检验“提升受阻⇒本征场不存在”的错误推理，不能作为二维原物理散射对，亦不能用来检验掉 C5 的额外源条件。

## 7. 完整缺陷预算：独立推导与实际代入

对分片 H² 的 V，在去洞切割域上设 f=LV。边界偏差 R_b=∫Γ_+r_+bar q_+−∫Γ_-r_-bar q_-，r_+=V|Γ_+−p，r_−=V|Γ_-。定义

\[
\mathcal J(V)=\sum_e\int_e\{\bar U[\partial_{n_e}V]-[V]\partial_{n_e}\bar U\}ds,
\]
\[
\mathcal E(V)=\lim_{r\downarrow0}\sum\int_{hole}(\bar U\partial_nV-V\partial_n\bar U)ds.
\]

这里不在 J 中重复乘 ε；ε 已在 [V] 里。对各片 Green 式求和，壁为 bar F(d)−R_b，切口为 −J(V)，去洞为 +E(V)，故

\[
\int_A f\bar U=\overline{F(d)}-R_b-\mathcal J+\mathcal E,
\quad\boxed{\overline{F(d)}=\int_A f\bar U+R_b+\mathcal J-\mathcal E.}
\tag{C7}
\]

对数核不能直接声称全域 H²；对该核用去洞式和已算端点极限即可。因 f=0 于每个开片，其体积分为零，没有用遗漏的 delta 去替换边界端点。

现在按作者实际已经执行的候选 V(a)=Phi_2((b−a)(c−bar a),ell^cut) 逐项核算：

\[
\begin{aligned}
\int f\bar U&=0,\\
R_b&=I_{+,2}^{cut}-I_{-,2}^{cut}-\int_{\Gamma_+}p\bar q_+
=-\Delta I_2+\overline{F(d)},\\
\mathcal J&=-\frac i2\mathcal C_2,\\
\mathcal E&=\frac12\bar U(y).
\end{aligned}
\tag{C8}
\]

C1 给 −ΔI_2−iC_2/2−bar U(y)/2=0。C7 因此完全化为 bar F(d)=bar F(d)。这是所有项的准确抵消，绝非仅主符号抵消；E/Ec 没有被删去，而是为核的齐次性与壁积分所必需。

若改用参考源积分，ΔI_cut=ΔI_ref−i(M_-−M_+)/2，额外 M 项按 C3 回补，结果相同。若 V 真有 (0,p) 的迹，则 R_b=0，但当前 Phi 并不具有那些迹。若采用 χp，则 R_b=J=E=0，完整非零预算由体强迫独自提供。不存在把这两个 V 的有利性质拼在一起的已证步骤。

物理源层的简单检查也一致：在 A 中 S_-q_-=p−U，S_+q_+=p；两者在两壁都有迹 p，U 两壁均为零。任何常数线性组合仍给两壁相同 p 系数，不能给 (0,p)。空间变系数会产生实际体强迫。

## 8. 失败式、状态与可执行的下一步

在作者陈述范围内未发现不支持行。唯一目标开放箭头是原固定源及同 S 全局历史迫出真正不相容。它没有被以下两条准确式子支付：

\[
\mathbf u(y)=-i\mathbf D,\qquad
R_b+\mathcal J-\mathcal E=\overline{F(d)}\quad(V=\Phi_2).
\]

第一式不迫 D=0；第二式明示非零光学投影由边界、切口、端点补足。原 collar 目前没有给任何一个补足项应为零的证明。只要仍是这个 Phi 候选，重复导数或改 chart 都只是同一恒等式。

| 目标 | 本次检查结果 |
|---|---|
| D：限定切口/半场/强迫预算 | 准确范围内无不支持行；首报已冻结 |
| I：减少原物理排除的实际义务 | 未取得；仅明确义务与补偿项 |
| S：排除一类实际原 μ 领圈 | 未取得，排除类数为 0 |
| T / 完整 M、一般 N2 | 未证明，无完整分支 |
| X2 | 严格环域工作不覆盖；隐藏流体两实际场保持不同 |
| 原 CB2D | 未证明，无完整 blueprint |
| C001 自稿 | D 级作者状态不变，未在本次独立验收 |

下一可执行计算是给一个具体新运输 V(a) 及其原 source-path/整数来源，然后用 C7 分别计算四类缺陷；必须证明新的约束而非仅换写这些项。若尚无这样的 V，就不能把强迫下界当实际源排除。保持原 k,d、单位 p、所有 q、两相、完整壁、全部核、原 S/μ 和所有退化块。

## 9. 检查者补充：参考变换协变性（未再独立审查）

此节是 C 为检验误用 ii 和整数归零而新增的显式推导，不倒记成 A001 原文；不升级 I/S/T，也没有新的物理入射。

在 y∈A 时，允许外源参考不是 ii。令 U_+^ref=p_vec−I_+^ref，仍保留内源实际零式和 C3。直接相减得

\[
\boxed{\mathbf u(y)=-2\mathbf U_+^{ref}-i(\mathbf C-\mathbf M_-+\mathbf M_++\nu\mathbf B).}
\tag{C9}
\]

选择匹配 ii 才由原内域恒等式保证 U_+^ref=0，恢复 C4。若外源 log 整体增加 2πiℓ_+，则 I_+^ref 减 iℓ_+B/2，U_+^ref 增 iℓ_+B/2，M_+ 减 ℓ_+B；C9 的总右端不变。因而“任意换外参考仍把其值设零”会漏掉精确的两倍外参考项。

若内源参考 log 整体增加 2πiℓ_-，保持实际场要求 ν_new=ν_old−ℓ_-，同时 M_-new=M_-old−ℓ_-B；D 不变。若改变的是部分源弧的切点，则不是这种单一整圈变换，必须按 RECOVERY (E8)–(E10) 同步改变完整 X_0 和弧积分，不能只改 ν。

同一个实际完整 B 在两壁相等，还可不借 far-field 角积分直接检查：J((b−a)(c−bar a)) 是整个物理源平面的齐次 Helmholtz 函数。对它与 u 在未切割的 A 上用 Green，壁零迹给 ∫Γ_-Jf_-−∫Γ_+Jf_+=0。这个补充只重证已有完整两壁源关系，不计新进度。

## 10. 可复现性和操作限制

READ_LEDGER_002.json 区分本次全文新读、同上下文 hash 一致复用、索引选读、未读取。CHECKSUMS_002.sha256 绑定此次新文件；FIRST_REPORT_FREEZE_002.json 单独锁定首报。核对旧 CHECKSUMS.sha256 可确认所有 001 字节未变。

重算顺序：核全部级数恒等式 → 两壁法向 → 两切口跳跃 → y 的半场 → 固定端点参考 → 每个实际源弧整数 → ii 的合法域 → 原归一化光学常数 → 两相矩阵 → 去洞缺陷预算 → 完整核代入。任何后续新增证明必须另存并说明是否独立复核。

没有引用新的外部论文定理，没有计算实验支撑定理，没有启动模型/子 agent/验证服务，没有操作 Goal/Git/权限/共享配置。没有重试或绕过被拒 memory_init/search，也未补旧 R008 追加。正常本地新文件不等于 native memory 保存；本子回合仅通过原获准 memory_append 接口尝试追加新的审查记录，实际成功或拒绝回执另存 AUDIT_NATIVE_RETURN_002.json，不由文件落盘推定成功。

Terminal verdict: **CHECKPOINT**.
