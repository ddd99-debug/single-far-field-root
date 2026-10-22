# U2：精确单原子入射与完整光滑修正的源分离调查

2026-10-22（香港时间），sub7；执行
[指定任务](../../tasks/helper_exact_atom_source_separation_20261022.md)。
以下校准只转译已接受陈述；其余公式、机制比较与策略判断均为
**ADVICE / UNVERIFIED**，不是新 fact、native PASS 或原题解答。

**结论：建议新 worker probe 为 0。**
native64 的已给入射确为同一单位原子加非零有限三角多项式密度。
它与原题不仅有相同奇异支撑、相同原子系数，而且在 R002 的规则入射商类中也相同。
完整相对散射算子和完整边界伴随系统都能保留被商掉的修正；
前者的酉性／互易性／时间反演并未给出新排除，后者给出了针对实际源的可核查余量，
但缺少对任意合法比较几何的非零见证。
下面明确写出两类机制的完整泛函及停止处，不把“原子不在匹配核”换名后再派工。

本件与上一份 jump/period 审查的区别：不再搜索周期消失、矩可积或跳跃拼接定理；
直接追踪完整角向入射的规则部分，以及它在反演、光学配对和完整核伴随测试中的贡献。
不审查兄弟 C1/C2/C3 或局部 QCE 证明。

## 1. native64 的精确角向校准

### 1.1 约定与每个有符号模式

沿用 native **d485c004149d13c6** 的约定，角度为 \(\beta\)，
\(\omega(\beta)=(\cos\beta,\sin\beta)\)，配对为复双线性：
\[
 {\cal H}a(x)=\langle a(\beta),e^{ik\omega(\beta)\cdot x}\rangle .
 \tag{1}
\]
函数 \(a(\beta)\) 表示测度 \(a(\beta)d\beta\)，不是
\(a(\beta)d\beta/(2\pi)\)。\(\delta_\alpha\) 的作用就是在 \(\alpha\) 取值，
故 \({\cal H}\delta_\alpha=p\)，其系数严格为一。
若改用归一化角测度，下面的函数密度须乘 \(2\pi\)，原子本身不乘。

令 \(\widehat a(n)=\langle a,e^{-in\beta}\rangle\)。对每个整数 \(n\)，
\[
 \int_0^{2\pi}e^{ikr\cos(\theta-\beta)}e^{in\beta}d\beta
 =2\pi i^{|n|}J_{|n|}(kr)e^{in\theta}.
 \tag{2}
\]
负阶等式使用 \(J_{-m}=(-1)^mJ_m\)，没有将负模式误配为 \(i^{-m}J_m\)。
因此
\[
 {\cal H}a(r,\theta)=
 \sum_{n\in\mathbb Z}i^{|n|}\widehat a(n)J_{|n|}(kr)e^{in\theta}.
 \tag{3}
\]
这是全空间恒等式，不是在一个可能共振的半径上除以 Bessel 函数。
角向分布表示的单射性也由各 \(J_{|n|}\) 不恒零得到。
常数核对采用 [DLMF 10.9.2](https://dlmf.nist.gov/10.9.E2)；
这是一项表示换算，不是新散射定理。

### 1.2 固定 section 的实际密度

完整读取 native **64f1f0a8e3cfe9d0** 和其唯一 predecessor
**1a8e9272aeee0a0b** 的接受陈述。按它们的固定控制列表写
\[
 q_0(y)+\sum_{\psi\in\Psi}c_{\epsilon,\psi}Q_\psi(y)
 =\sum_{|n|\le L_*}A_n(\epsilon)
       J_{|n|}(|y|)e^{in\arg y}.
 \tag{4}
\]
这里 \(L_*\) 是该固定有限列表的最大实际阶数，可取
\(\max\{N+2,9\}\)；不取决于后来的角截断。
控制 \(n=3\) 实际使用阶 6、9，不能把它误写为一个新的阶 3 入射。
所有控制均无零阶模式，所以
\[
 A_0(\epsilon)=-i e^{i\chi}H_0^{(1)}(a).
 \tag{5}
\]
native64 的 \(y=kO^Tx\)、\(Oe_1=d=\omega(\alpha)\) 给
\[
 h(x)=\epsilon^{-1}\sum_{|n|\le L_*}A_n(\epsilon)
       J_{|n|}(k|x|)e^{in(\arg x-\alpha)}.
\]
故其**精确**角向入射为
\[
 \boxed{\quad a_\epsilon=\delta_\alpha+
                  \tau_\epsilon(\beta)d\beta,\qquad
 \tau_\epsilon(\beta)=\frac1{2\pi\epsilon}
       \sum_{|n|\le L_*}i^{-|n|}A_n(\epsilon)e^{in(\beta-\alpha)}.\quad}
 \tag{6}
\]
即 \({\cal H}a_\epsilon=p+h=f\)。缩放 \(y=kO^Tx\) 不改变角测度，
所以 (6) 没有额外的 \(k\)、\(k^{-1}\) 或 \(\sqrt k\)。
相应散射远场才按接受陈述乘 \(\epsilon^{-1}k^{-1/2}\) 并旋转观测角。

为方便核对，归一化 seed 的函数密度本身为
\[
 \tau_{q_0}(\beta)=\frac{e^{i\chi}}{2\pi}
       [-iH_0^{(1)}(a)+\zeta H_3^{(1)}(a)\cos3\beta].
 \tag{7}
\]
每项 \(CJ_m(r)\cos m\theta\) 或 \(CJ_m(r)\sin m\theta\)
对应密度 \(Ci^{-m}\cos m\beta/(2\pi)\) 或
\(Ci^{-m}\sin m\beta/(2\pi)\)。
(7) 加接受列表中的全部 \(c_{\epsilon,\psi}\tau_{Q_\psi}\)，
旋转 \(\beta-\alpha\) 后再除以 \(\epsilon\)，就是 (6)。
没有删掉 section 返回的任何控制。

由 native64 已接受的原点值，
\[
 \int_0^{2\pi}\tau_\epsilon(\beta)d\beta
 =h(0)=-\frac{i e^{i\chi}H_0^{(1)}(a)}{\epsilon}\ne0.
 \tag{8}
\]
因此这是非零规则修正，而且
\(\|\tau_\epsilon\|_{L^2(d\beta)}
 \ge |H_0^{(1)}(a)|/(\epsilon\sqrt{2\pi})\)。
不能将该例说成单位原子附近任意小的 \(L^2\) 修正。

每个有限 \(J_m=(H_m^{(1)}+H_m^{(2)})/2\)，
故 \(h\) 的非零零阶系数已经给非零 incoming Hankel 系数。
对于光滑角密度 \(a\)，常用自由 incoming/outgoing 识别为
\[
 {\cal H}a(r\omega(\theta))
 =r^{-1/2}\sqrt{2\pi/k}
 \{e^{ikr-i\pi/4}a(\theta)
      +e^{-ikr+i\pi/4}a(\theta+\pi)\}+O(r^{-3/2}).
 \tag{9}
\]
于是 (6) 所说的 incoming label 是已作自由反向识别的 \(a\)；
物理径向 incoming profile 有 \(\theta+\pi\) 和 \(e^{i\pi/4}\)。
有限修正可直接由 Hankel 展开核对，
见 [DLMF 10.17.5–6](https://dlmf.nist.gov/10.17)。
不将 (9) 的点态余项宣称适用于 delta；后文的分布作用由光滑散射核定义。

### 1.3 校准实际排除了什么

native64 接受的是：合法严格嵌套完整解析 Jordan 双壁，
同一个 \(f=p+h\) 的真实全外域出射响应相同。
没有使用其未接受的 optional optical/period 附加稿。
本次表示换算显示：

| 只保留的源信息 | 原题 \(\delta_\alpha\) 与 (6) 的比较 |
|---|---|
| 奇异支撑、波前集、主原子系数 | 相同；唯一原子位置 \(\alpha\)，系数 1。 |
| 模 \(C^\infty\) 或模实解析角密度的类 | 相同；差是有限三角多项式。 |
| 所有充分高阶的角 Fourier 系数 | 完全相同：\(\widehat a_\epsilon(n)=e^{-in\alpha}\) 当 \(|n|>L_*\)。 |
| 完整角分布、低阶源矩、完整 incoming 场 | 不同；仅 (8) 已检测到区别。 |
| 原 \(p\) 之外的余场是否纯出射 | 原题要求是；native64 给出的 \(h+s\) 不是。 |

尤其单纯提高“足够高角阶”的精度不能恢复被删的有限低阶修正。
**但 native64 没有断言同一对几何对纯 \(p\) 的另一个正问题必不匹配。**
由 \(\Delta F(\delta_\alpha+\tau_\epsilon)=0\)、\(\tau_\epsilon\ne0\)，
不能自行推出 \(\Delta F\delta_\alpha\ne0\)；
也没有给该例完整分布核或 \(L^2\) 核的维数。

d485 的不同作用必须保留：其有限多原子真实输入给严格凸嵌套零壁；
相邻 J0 零点时完整 \(H^{-s}\) 匹配核恰为该多原子的一维复张成，
而 \(L^2\) 核为零，\(s>1/2\)。
这已经否定普适分布核正则化；不把它的精确核结论搬到 native64。

R002 M011 的规则类 \({\cal H}_{\rm reg}\) 由周期整角密度、
阶乘衰减 Fourier 系数定义，有限三角多项式当然属于其中。
其完整实际源分裂／中心及相容日志不变类按原 E02H 审查保留。
对 (6) 作同样的有限正负模式分裂只增添规则波，故原子的非零商类未变。
这不抹去 R002 的正面结论；它说明“商类非零”本身不能排除 native64。
仍须合法地产生一个**未相消**的整体系数关系，而不是假定内外分支相同。

## 2. 首个能区分两输入的精确约束：选择器尚不是排除器

取 \(e=Jd\)，定义两个角乘子
\[
 m_d(\beta)=d\cdot\omega(\beta)-1,\qquad
 m_e(\beta)=e\cdot\omega(\beta).
 \tag{10}
\]
在整个分布空间中，
\[
 m_da=m_ea=0\quad\Longleftrightarrow\quad a=C\delta_\alpha.
 \tag{11}
\]
理由具体：\(m_e\) 的两个简单零点仅允许这两个点上的 delta，
不允许导数 delta；\(m_d\) 在反向点为 \(-2\)，删去那个原子。
单位系数再固定 \(C=1\)。

在仿射类 \(\delta_\alpha+L^2(d\beta)\) 内可定义有限量
\[
 {\cal E}_d(\delta_\alpha+\tau)
 =\|m_d\tau\|_2^2+\|m_e\tau\|_2^2
 =\int|\omega(\beta)-d|^2|\tau(\beta)|^2d\beta.
 \tag{12}
\]
它在原题为零、在 native64 校准中严格为正。
这是一个确切的全角源选择器，不是奇异支撑判据。
权在 \(\alpha\) 消失，故 (12) 也不提供对一般规则修正的统一 \(L^2\) 强制下界。
物理对应为
\[
 (\partial_c-ikc\cdot d){\cal H}a
       =ik{\cal H}(m_ca),\qquad c=d,e .
 \tag{13}
\]
原题的两个导出总场纯出射；改动输入时必须保留右侧整个规则入射。

可是“每个不同双壁的匹配输入都使 (12) 正”在这个仿射类上
仍把所求纯原子排除原样包含在内；没有独立估计就不能作为新 worker probe。
已有 [完整边界消去系统审查](plane_annihilator_boundary_source_audit.md)
甚至已经把 (11) 的物理边界版本识别成准确的
\(\mathbb Cq_D^p\) 源直线，仍未将它与完整环域法向像分开。
本件不重复提交该表示或给它冠以新进展。

## 3. 机制 O：相对酉散射算子，保留整个修正

以下恒等式是本次 ADVICE 范围的完整域／常数整理。
令 \(F_D\) 始终为本项目的极限远场算子，
\(F_Da=\langle a(\beta),F_D^{(2)}(\theta;\omega(\beta),k)\rangle\)。
固定 \(s>1/2\)，它从 \(H^{-s}(\mathbb S^1)\) 光滑化到每个有限阶 Sobolev 空间。
令
\[
 c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}},\qquad
 \gamma_k=e^{i\pi/4}\sqrt{\frac{k}{2\pi}}=2ik\overline{c_k},\qquad
 S_D=I+\gamma_kF_D .
 \tag{14}
\]
若 \(F_{\rm old}=F_D/c_k\)，则
\(S_D=I+iF_{\rm old}/(4\pi)\)。
这与 [Albicker–Griesmaier 2020 正式稿](https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf)
§2 的 \(L^2(d\beta)\) 规范和酉性一致；不是用三维常数换名。
该文的有限余维单调性仍有完整例外空间，未提供指定原子排除。

### 3.1 相对算子及互易性留下的完整行

两障碍的
\[
 R=S_1^*S_2,\qquad R-I=\gamma_kS_1^*(F_2-F_1)
 \tag{15}
\]
在 \(L^2\) 上酉，并以恒等加光滑核的形式作用于 \(H^{-s}\)。
匹配给 \(Ra=a\)；取模规则函数后这个等式对**每一对障碍、每个输入**
都已自动成立，因为 \(R-I\) 光滑化。
在特征值 1 处没有非零谱参数可以除，不能推出 \(a\in L^2\)。

写 \(\Delta K(\theta,\beta)=F_2(\theta,\beta)-F_1(\theta,\beta)\)。
对 \(a=\delta_\alpha+\tau\) 的实际等式是
\[
 \Delta K(\theta,\alpha)+
       \int\Delta K(\theta,\beta)\tau(\beta)d\beta=0 .
 \tag{16}
\]
声软互易性 \(\Delta K(\theta,\beta)=\Delta K(\beta+\pi,\theta+\pi)\)
将它变为加权完整行
\[
 \Delta K(\alpha+\pi,\eta)+
       \int\tau(\beta)\Delta K(\beta+\pi,\eta)d\beta=0 .
 \tag{17}
\]
这里 \(\eta=\theta+\pi\)，全部角度按模 \(2\pi\) 解释。
只有 \(\tau=0\) 时第二项才不见；
即便如此，得到的是相应行，不是额外纯反向入射列。
没有从已知单列假设全算子相等。
这些全算子是各自正问题定义的理论对象，不是假设新增了可用测量。

### 3.2 时间反演是含修正的反线性 involution

定义 \((Ca)(\beta)=\overline{a(\beta+\pi)}\)，以分布方式延拓。
完整物理共轭的 incoming label 为
\[
 {\cal T}_Da=CS_Da
       =Ca+\overline{\gamma_k}\,CF_Da.
 \tag{18}
\]
例如对纯原子，
\[
 {\cal T}_D\delta_\alpha
 =\delta_{\alpha+\pi}+\chi_D,\qquad
 \chi_D(\beta)=\overline{\gamma_k}
       \overline{F_D^{(2)}(-\omega(\beta);d,k)} .
 \tag{19}
\]
用旧远场写，\(\chi_D=-i\,\overline{F_{\rm old}(-\,\cdot;d)}/(4\pi)\)，
与 R017 的完整反演式一致。非空障碍对纯 \(p\) 的远场不恒零，
所以 (19) 的修正不为零。

互易性给 \(CS_DC=S_D^*\)，故
\({\cal T}_D^2=I\)。这些光滑核身份可以延拓至 \(H^{-s}\)，
没有给 delta 一个虚构的有限 \(L^2\) 范数。
若 \({\cal K}=\ker_{H^{-s}}(F_2-F_1)\)，则在 \({\cal K}\) 上
\({\cal T}_1a={\cal T}_2a=:b\)，且
\[
 S_1b=S_2b=Ca,\qquad b\in{\cal K},\qquad {\cal T}b=a .
 \tag{20}
\]
因此反复反演或交替使用两障碍，只给同一对向量及其线性组合；
不能制造无限多独立纯原子而与有限核矛盾。

对一般 \(a=\delta_\alpha+\tau\)，完整返回为
\[
 b=\delta_{\alpha+\pi}+\eta,\qquad
 \eta=C\tau+\overline{\gamma_k}CF_D(\delta_\alpha+\tau),
\]
\[
 \eta+\gamma_kF_D\delta_{\alpha+\pi}
        +\gamma_kF_D\eta=C\tau .
 \tag{21}
\]
特别是纯原子时右端零，\(\eta=\chi_D\)；
删除 \(\eta\) 或 \(F_D\eta\) 都不合法。
取 \(a+{\cal T}a\) 虽产生实总场，仍保留这些规则 incoming 项，
不能将其当作两个纯反向平面的无散射驻波。
无实际几何反向对称时，R017 的四实维屏障也不能在此自动使用。

### 3.3 光学式是精确的，但两障碍间仍相消

在光滑 \(a\) 上先展开酉性并消掉 \(\|a\|_2^2\)，得到
\[
 2\Re\{\gamma_k\langle\bar a,F_Da\rangle\}
          +|\gamma_k|^2\|F_Da\|_2^2=0 .
 \tag{22}
\]
剩下的每项均连续于 \(H^{-s}\)：\(F_Da\) 是光滑函数，
可以与 \(\bar a\) 配对。因此可将 (22) 延拓到本任务输入，
而不是直接写无穷的 \(\|\delta_\alpha\|_2^2\)。
对 \(a=\delta_\alpha+\tau\)，等价式为
\[
 \Im\left\{\frac{(F_Da)(\alpha)+
                    \int(F_Da)(\beta)\overline{\tau(\beta)}d\beta}{c_k}\right\}
       =k\|F_Da\|_2^2 .
 \tag{23}
\]
校准只使用 native64 的接受陈述；(22)–(23) 是此处从标准酉性
另作的 ADVICE 推导，未冒充其 optional optical 内容已获接受。

当两响应对同一 \(a\) 相等，(23) 的两边在两个障碍处逐项相同。
它保留了精确源，却不给新的严格差。
只保留前向取值而删掉 \(\int(F_Da)\bar\tau\)，正是错误地把改动输入
换回纯原子；保留该项则尚无排除机制。
有限余维修正也一样：把近似 delta 投影出坏空间，会留下一个光滑修正，
除非独立证明全部坏方向在 \(\alpha\) 的取值为零。

**O 的停止处：**完整散射矩阵记住全部输入；它的奇异商不记，
而完整酉／互易／反演恒等式自身没有几何源分离余量。
必须新增关于实际双壁及完整共振空间的约束，不能再提普适核正则化。

## 4. 机制 H：完整边界源像与真正的伴随测试

这一机制与 O 的区别是：把精确 incoming 信息与**特定完整比较域的全部核**
相接，而不只使用散射算子的普适代数。
以下固定一个合法严格嵌套对 \(\overline D\subset\Omega\)，
\(A=\Omega\setminus\overline D\)、\(\Gamma=\partial D\)、\(\Sigma=\partial\Omega\)。
法向 \(\nu_D,\nu_\Omega\) 均由材料朝流体，
故 \(n_A=-\nu_D\) 于内壁、\(n_A=\nu_\Omega\) 于外壁。
非嵌套情况不能先用这一个光滑环域代替。

### 4.1 全核与完整源算子

保留任意重数的全部复核
\[
 K_A=\ker(-\Delta_A^{\rm Dir}-k^2)
       \subset H^2(A)\cap H^1_0(A),\qquad
 Y_A=T_\Gamma K_A,\quad T_\Gamma w=\partial_{\nu_D}w|_\Gamma .
 \tag{24}
\]
\(Y_A\) 是 \(C^\infty(\Gamma)\) 中的有限维闭空间；
不任取实际两相位或一个二重子块代替它。
单障碍的完整实际源是
\[
 Q_Da=q_D^a=
       \partial_{\nu_D}{\cal H}a
        -\Lambda_D^+({\cal H}a|_\Gamma).
 \tag{25}
\]
\(\Lambda_D^+:H^{1/2}(\Gamma)\to H^{-1/2}(\Gamma)\)
为真实全外域出射 DtN，采用 \(\nu_D\)。
其存在不要求材料内部或环域非共振；实际输入给光滑源。
历史完整拼接接口在内壁写为
\[
 F_Da=F_\Omega a
       \quad\Longleftrightarrow\quad Q_Da\in Y_A .
 \tag{26}
\]
当 \(a=\delta_\alpha\) 时，这是 R002／R016／R017 的原完整源像接口，
按其原审查范围复用。一般 \(a\) 的写法属于此处的 ADVICE 延拓：
正向取实际场在 \(A\) 的限制；反向用相同内壁 Cauchy 迹唯一继续，
再用外壁的出射 Dirichlet 唯一性。没有扩大旧历史 PASS 的输入范围。
需要排除的是 \(Q_D\delta_\alpha\in Y_A\)，不是
“任意规则源都不在 \(Y_A\)”。

### 4.2 可检查的全角伴随行

取光滑复测试 \(\rho\)，要求它消掉**全部** \(Y_A\)：
\[
 \int_\Gamma \rho\,T_\Gamma w\,ds=0
        \qquad(w\in K_A).
 \tag{27}
\]
此处用双线性配对。若改用 Hilbert 伴随须同时共轭对偶代表元，
不能只给某一项添共轭。定义完整角函数
\[
 M_\rho(\beta)=
       \int_\Gamma\rho(x)q_D(x;\omega(\beta),k)\,ds_x,\qquad
 r_\rho(a)=\langle a,M_\rho\rangle .
 \tag{28}
\]
\(M_\rho\) 光滑且实解析于角变量，(28) 对 \(H^{-s}\) 有意义。
两种输入的差准确为
\[
 \boxed{\quad
 r_\rho(\delta_\alpha)=M_\rho(\alpha),\qquad
 r_\rho(\delta_\alpha+\tau)
       =M_\rho(\alpha)+\int M_\rho(\beta)\tau(\beta)d\beta .
 \quad}
 \tag{29}
\]
这是能保留有限光滑修正的具体泛函，不只是在写 \(\ker\Delta F\)。
已知一个几何上的 \(\rho\) 满足 (27) 且 \(M_\rho(\alpha)\ne0\)，
便有该几何的原源排除证书。
native64 的匹配输入则使其完整 (29) 为零；
规则修正项可以支付原方向项，或两者分别为零，不能预判是哪一种。

### 4.3 该行确实有完整伴随 PDE 和普通迹范数

固定当前几何，不使用会穿零的内 Dirichlet 逆。
(27) 是下列问题的完整 Fredholm 相容条件：
\[
 (\Delta+k^2)W_\rho=0\ {\rm in}\ A,\quad
 W_\rho|_\Gamma=\rho,\quad W_\rho|_\Sigma=0,\quad
 W_\rho\perp_{L^2(A)}K_A.
 \tag{30}
\]
在 \(H^2(A)\) 中存在唯一的这种解；最后一项固定全部核自由度。
记真实完整外壁迹 \(t_a=U_D^a|_\Sigma\)。
在全环域上作 Green 配对，内壁项用 \(n_A=-\nu_D\)，得到
\[
 r_\rho(a)
 =-\int_\Sigma t_a\,\partial_{\nu_\Omega}W_\rho\,ds,\qquad
 |r_\rho(a)|\le
    \|\partial_{\nu_\Omega}W_\rho\|_{L^2(ds)}
    \|t_a\|_{L^2(ds)} .
 \tag{31}
\]
符号来自
\(0=\int_{\partial A}(U_D^a\partial_{n_A}W_\rho
                       -W_\rho\partial_{n_A}U_D^a)\)。
没有丢掉内源，也没有用正的 unweighted DtN。
法向迹在 \(H^{1/2}\)，所以这是普通 \(L^2(ds)\) 有界功能子。
固定域估计依赖完整核补空间的谱隙及几何常数；
在移动几何中须改用已经审查的完整近零簇投影、全部载荷及正确换图，
不能倒置趋零特征值。

(28)–(31) 是
[实际迹伴随 sensor 审查](actual_trace_source_sensor_transport_audit.md)
所保留接口的任意 \(k\)／完整真核写法，不领取一次新的局部进展。
其新稿在特定近圆非根邻域确实有具体非零源余量和普通 tracefloor；
这比仅说“非根的邻域无根”有内容。
但那个严格余量不随有限 atlas 自动运输，且普通迹下界
不能通过平滑的 Dirichlet-to-far-field 传播反推同量级远场下界。

### 4.4 原源矩与光学矩各自保留什么

对完整 \(\Gamma\)，\(\Phi_k=iH_0^{(1)}/4\)、
\((\Delta+k^2)\Phi_k=-\delta\)。实际内层身份为
\[
 \int_\Gamma\Phi_k(y-x)\,q_D^a(x)\,ds_x
          ={\cal H}a(y),\qquad y\in D .
 \tag{32}
\]
因此任意有限内点极
\(v=\sum_\ell b_\ell\Phi_k(\cdot-y_\ell)\)，\(y_\ell\in D\)，满足
\[
 \int_\Gamma vq_D^a\,ds
 =\langle a,P_v\rangle,\qquad
 P_v(\beta)=\sum_\ell b_\ell e^{ik\omega(\beta)\cdot y_\ell}.
 \tag{33}
\]
对 native64 的 \(y=0\)，(33) 正是已接受的
\(1+h(0)\)，并非 1。它是本轮最简单的实际源区别，
但这个未经全核消去的点极并不是 (27) 的普适分离见证。

若在内球对**所有** \(y\) 保留 (32)，其解析延拓确实锁定完整入射；
若只取有限行，则没有任意几何上的全角重建结论。
原 ALL 矩 sensor 的用法是：完整核有限维允许选一个可逆 minor，
所有未选行与全部谱载荷仍须保留。
选行可以让残差可检查，却不自动保证某行非零。

另一种是 Hermitian 全源配对。
令 \(v\) 为 \(G_D\) 中任意光滑出射 Helmholtz 测试场，
整壁值 \(b=v|_\Gamma\)，项目规范远场 \(H_v\)。
历史完整光学 Green 式按入射叠加后为
\[
 \int_\Gamma b\,\overline{q_D^a}\,ds
 =\frac{\langle\bar a,H_v\rangle}{c_k}
           -2ik\int_{\mathbb S^1}H_v\overline{F_Da}\,d\theta .
 \tag{34}
\]
对原题第一项为 \(H_v(d)/c_k\)；
对 (6) 还须保留 \(\int H_v\bar\tau_\epsilon/c_k\)。
同一几何换输入时，第二项中的实际 \(F_Da\) 也同步改变，
不能只改一个 source moment 而冻结其响应。
(34) 是已有原平面公式的线性使用，不是 native64 的新接受附录。

R012 的单色 P1 正面成果正是在其有限完整 Lipschitz 单元、X0
和材料交集内球前件下，构造有限点极同时消去该色**全核**并保持单位源矩。
它没有同时消掉另一色，后者完整配对仍为 1。
两色闭合支撑、隐蔽流体、核投影及接口／体强迫补偿仍在；
不能将两个单色测试当作同一个测试。
本件没有重提这个已完成的 probe。

### 4.5 真正未付的 H 接口

若 \(K_A=0\)，(26) 本已排除非零原入射的匹配；困难是任意完整共振核。
对每个固定 \(A\)，存在满足 (27) 且 \(M_\rho(\alpha)\ne0\) 的 \(\rho\)，
当且仅当 \(Q_D\delta_\alpha\notin Y_A\)。
故单纯宣布“找一个 Hahn–Banach 分离子”，
或定义投影距离／最小奇异值再要求它为正，仍是原嵌套问题的等价改写。

本轮没有产生一个由独立几何／全源估计可选出的这种 \(\rho\)，
也没有给出覆盖所有合法几何的非零量。
非嵌套分支还必须在 R001 的真实完整两色比较单元中处理各全核；
不能把未知的隐藏场认作共同外场，或把外包络当作原光滑障碍。
因此这里的具体伴随接口比奇异商保留更多信息，
但它没有成为一个更小且已有机制支撑的定量任务。

## 5. 两种机制的保留／遗失清单与历史正面机制

| 机制 | 真正保留的内容 | 不能从现有内容推出的箭头 |
|---|---|---|
| \(R-I\) 的符号／奇异商 | 原子位置、主系数、角高阶尾 | 看不见 (6) 的有限规则修正；其模光滑固定点条件甚至自动成立。 |
| 完整 \(R,S,C\) 与 (21)–(23) | 全角核、完整规则 correction、实际输出、反向共轭与光学交叉项 | 普适代数没有排掉其含修正固定点，也没有在 \(\tau=0\) 时产生新严格差。 |
| 源选择器 (10)–(13) | 精确检测零规则入射；导出场是否仍有 incoming 项 | 识别原源不是证明原源不能匹配；两壁导出场的非零迹仍支付辐射。 |
| 全核伴随 (27)–(34) | 特定几何、任意完整重数、actual source、原方向取值与每个规则配对 | 需要非循环的非零见证；可解性、范数上界及图表连续性都不创造该见证。 |
| 仅保留有限行／局部正余量 | 已知特定几何的有效排除证书 | 未选 ALL 行、全部谱载荷、变换后的真实相位及跨图零点不能删；局部排除不覆盖孤立替代物。 |

必须保留的历史正面内容不是“所有方法都无效”：

- **R002** 已消除真实源 Hardy 类的中心／相容日志歧义；
  缺的是能保留一个未相消源类的合法全局关系。有限三角修正直接检验这道边界。
- **R012** 已构造归一的单色全核点极，给了有用的完整控制／代价公式；
  合并两色时不是矩“不够多”，而是关闭支撑后原非成员证明的开放通道消失。
- **R013** 已给实际同远场纤维有限及包含极小成员；
  两个孤立成员仍可能，不能在它们之间虚构等数据路径。
- **R016／R017** 的完整法向像、限定完整二重核控制、character／winding 排除
  仍按其原审查范围有效。平移或导出场在旧零墙上有非零迹与移动源，
  不属于固定 Dirichlet 核；入射高阶尾相同也不修复这点。
- **C093–C095** 的一般局部解析输入逆、同一原平面下的有限真实远材料照射、
  共同反馈及全模态联合闭合，是高可信的正面方法基线。
  它说明固定全局入射不禁止可调局部有效照射。
  但其三维有限分离材料、公共远源、非严格全支撑嵌套不能输入为二维单 Jordan 事实。
  native1a8e 与 native64 则分别在二维支付了这里实际使用的局部 section
  与改动输入全壁端点。

**共同失败的准确表述。**
不能说每一份 U 公式都丢掉了原源：完整 sensor 和完整光学身份明确保留了它。
反复失效的是从这些身份到排除的那一步：
要么将规则修正／另一源／全部核投影商掉，
要么保留了这些项却把尚未证明的非零性、符号或全局运输当作免费结论。
真正不能丢的是同一几何上的
\[
 \bigl(\delta_\alpha\ \text{的精确规则部分为零},\
       Q_D\delta_\alpha,\
       F_D\delta_\alpha,\
       \text{完整比较核及所有墙}\bigr)
\]
之间的联合关系。
奇异尾、本征重数、局部相位、矩有限性和散射代数分别投影了这组关系；
它们单独看不见一个规则项如何通过真实前向解补偿某个实际源泛函。

这也解释了为何继续上一轮 C008/C010/C011 的周期消去不会自动改进本轮：
删掉或正规化一个已有源周期，没有恢复 (29)、(34) 中被删掉的精确规则配对。
本报告没有以角向语言重命名那个周期／符号义务。

## 6. 零新 probe；O/H/P/I 的具体再访条件

本轮未找到一个同时具有独立输入、较小难度和通往原题出口的新定量界面。
因此 **0 个 worker probe**，不申请 actor 或 gate，不建议数学计算。
特别不派“证明 (12) 在匹配核上严格正”、
“证明每个完整核都有非零 \(M_\rho(\alpha)\)”或
“遍历全部图表寻找永不消失的源余量”这种重述任务。

| 路线 | 会改变本次判断的具体新输入 |
|---|---|
| **O** | 从实际完整双壁推导出的新比较式，明确显示全部共振例外空间的回拉核及其在 \(d\) 的真实取值，并给独立的定量控制使原子项无法由这些项补偿。仅有酉性、有限维性或定义一个未知的正最小值不够。任何该式须代入 (6) 后保留其非零规则项，并与 d485 的精确奇异核相容。 |
| **H** | 一个由已知几何／前向源估计构造的完整核 annihilator \(\rho\)，带可核验的 \(M_\rho(\alpha)\ne0\) 和 (31) 的全对偶控制；其适用类须由另一个已付归约覆盖所有潜在原题对，或明确先越过一个当前非等价的技术障碍。另一可用输入是新完整余项估计，能把已有具体 sensor 的非零余量带过一个实际此前未控的几何事件。单一已知非根的小邻域不再重做。 |
| **P** | 从单个完整 Jordan 壁的实际源得到新的全域约束，能在所有内部零、零墙集中和完整两色单元保留后仍限制流函数壁常数／周期／涡旋；且须列出 (13) 对规则 incoming 修正产生的完整项。局部相位法或无穷远次数零不满足此条件；本轮不再搜索周期定理。 |
| **I** | 一个明确的全局原源映射或合法后继操作，能够从第二个孤立成员迫使已被 R013 禁止的结构；若用度数／覆盖论，须先给 properness、无逃逸／无合法性丧失和足以排除多根的局部及全局计数。局部 shape 单射、有限 atlas 或非零存在度均不替付这些输入。 |

这些是再访的证据门槛，不是四个新派工。
不宣告 O/H/P/I 整条路线死亡，不修改主 route board，也不因本调查完成而操作持续 Goal。

按进展技能的标准，本轮对一般唯一性为 **lack of progress**：
没有降低完整原源排除的核心难度，没有新可用定理或较小 worker 接口。
有用的策略内容是 native64 的更强源类校准，以及明确两种完整方法保留了什么；
表示换算和已知身份整理不单独算一次定理推进。

## 7. 实际读取／出处与交付边界

- 完整读本次 task、固定 PROBLEM、当前 GUIDANCE 和当前 half-original 三份材料、
  launch 授权；OPERATOR 的本次命令及语言／账号条款已读，长历史不是本任务依据。
  helper home 无独立 PROBLEM，按任务读所属项目根。
- ROUTES 及最新 2226 checkpoint 仅定向读取当前 source/路线条目和 O/H/P/I 的机制、
  失败与再访条件；最初大段输出截断，不声称完整读 2068 行 checkpoint。
  本件不是 main 的全项目审计或 worker 分配。
- pinned fact_get 取回 **d485、64f1、1a8e** 三个完整接受陈述。
  显式 project 参数报错；省略参数的本 home pinned 调用成功。
  未重读三份长证明，未将未接受附录作为输入。
  fact/GM 搜索仅用于去重和定位，未将搜索未命中解释成全库不存在结论。
- 完整读 operator_methods_single_column.md（198 行）、
  phase_current_architecture_audit.md（70 行）、
  plane_annihilator_boundary_source_audit.md、
  shape_transfer_range_feasibility.md、
  actual_trace_source_sensor_transport_audit.md（481 行，分段补读）、
  c093_c095_positive_interfaces.md。
  这些是既有建议／历史范围报告，不因本次读取变成事实。
- history_r017_interfaces.md、planar_positive_history_coverage.md
  按上述 L3/L8、R002/R012/R016/R017 条目及原审查绑定复用；
  组合输出截断不声称再次全文重审历史。
  另直接全文读供应 Git 固定树
  a3331d9111f12cbdccee1ec8171929016b26866d 中
  research/CB2D_UNIQUENESS/rounds/R002/results/math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md。
  这是校准规则类定义，不是重证 R002 完整 source split。
- 上轮已完成 exact_source_jump_period_consumer_audit.md 仅定向重读 1–150 行，
  用于保留 C008/C010/C011／R012 的范围和避免重复；没有重开其主要文献搜索。
- 新公共读取仅是精确角源换算所需的
  [DLMF 10.9.2](https://dlmf.nist.gov/10.9.E2)、
  [10.17.5–6](https://dlmf.nist.gov/10.17)，
  以及既有 [AG 2020 正式稿](https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf)
  §2 的规范／酉性和 (3.4) Herglotz 定义；本地文本对应 135–210、350–380 行。
  未再做 broad single-measurement survey。
  本次没有发现需新增 primary 定理来支撑的较小接口，
  所以没有用邻近文献名代替缺口。
  原 EP 固定向量需 \(L^2\)、频率谱流不能代替固定 \(k\)、
  GH v2 勘误和 AG 的有限维例外等范围警示继续保留。
- 只新增本报告。没有 fact_submit、数学计算、actor/gate、
  main／author／共享 store／私有 worker memory 编辑、
  模型／账号／Goal 改动或外部消息／发布。
  本 bounded U2 调查自然结束；原题及兄弟任务继续由原 main 协调。
