**C2：有限正短颈、两相全 Cauchy 匹配与原载荷｜sub56｜2026-10-22 香港时间**

execution_backend: PHAROS. **ADVICE_ONLY；本卡的新推导不是已接受 fact，也不是原题反例。** 执行 [当前任务](../../tasks/launch-20261021/helper_c_positive_neck_matching.md)，接续 [完整连接筛查](C_CONNECTED_ANALYTIC_COMPLETION_SCREEN.md) 和原生 GM56e806f5d9eb8659。没有新 actor、Goal、gate、计算、共享控制修改或外发。

**给 main 的决策。** 题给的单一实横模双指数机制，在局部成立，但不能直接装入“左右两个闭壳模块、只有一条连接颈”的最终双零壁壳：该颈必须零净相位流，而同一横模的两独立实相恰有非零 Wronskian。应停止把这个单模 seed 当作待接合对象；这不排除全谱颈。

本次只推荐一个替代模板继续筛查：**完整解析双叶体上的超短环形颈，长度 \(\ell=\tau\varepsilon^2/L_*\)，完整横谱中至少两通道抵消净流；端数据由真实开口模块和原 \(p\) 联合决定。** 下文给出一个所有尺度有限正值的明确几何族、零净流两相模型、全模端口算子、一个真正可调的内材料腰径，以及含实际外场负载的完整匹配系统。

建议是 **GO：将此模板作为下一次有界接口检验；NO-GO：目前不能派成“R019 已支付前件的完整正颈引理”，更不能作为原反例进入 gate。** 最先缺的可检验量已经具体到式 (12)：真实开口模块给出的两列 Cauchy 数据，对短颈全部模态阻抗的残差，加上式 (9) 的整个外壁原源残差。没有得到它们小于实际形状逆和保间隙半径的估计。仅补局部两相解、旧 port 关系或颈的 Dirichlet 解算子都不能支付这一点。

**1．单模机制的准确首障碍：分离截面上的零净流。**

设最终壳 \(\Omega=D_+\setminus\overline{D_-}\) 被颈中截面 \(S_s\) 分成左右两块，每块除该口以外的边界均为真正的 Dirichlet 零壁。对同一复场写 \(U=u+iv\)，取
\[
 J=\operatorname{Im}(\overline U\nabla U)=u\nabla v-v\nabla u .
\]
实系数 Helmholtz 方程给 \(\operatorname{div}J=0\)。在左块积分，真实壁上 \(U=0\)，故
\[
 \int_{S_s}J\cdot n=0.                                      \tag{1}
\]
这一步是**最终单桥构形**的约束；若另有旁路颈，单口流量可以非零，而节点全部口的和才为零。若当前外壁仅近似为零，式 (1) 也有实际外壁残差项，不能提前删掉。

在直颈 \(N=(0,\ell)\times\varepsilon\mathcal A\)、\(\mathcal A=\{1<|y|<2\}\) 中，令 \(\phi\) 为一个实 Dirichlet 横模，\(\|\phi\|_{L^2(\mathcal A)}=1\)，\(\kappa=\sqrt{\lambda/\varepsilon^2-k^2}>0\)。若
\[
 U=(C e^{\kappa s}+D e^{-\kappa s})\phi(y),
\]
则截面流与
\[
 2\kappa\,\operatorname{Im}(\overline D C)
\]
成同一正比例。特别地，\(C=A\in\mathbb R,\ D=iB\)、\(AB\ne0\) 时为 \(-2\kappa AB\)，不是零。式 (1) 迫使 \(C,D\) 同相或反相，于是这个**恰为单实横模**的颈场在一个开集内有固定复相位。实系数唯一延拓把固定相位传遍连通的完整 \(G_-\)，与原 \(p+s\)、\(s=O(r^{-1})\) 在无穷远不相容。

因此，双向消逝本身没有局部相位禁令，但这里的单桥全局条件否定该单模装配。没有推出“消逝颈迫使恒相”，也没有由某模占优推出严格恒相或一般不可能。

**2．替代 seed：两个径向通道精确抵消流，而两实列仍独立。**

取同一 \(\mathcal A\) 上两个不同的实径向 Dirichlet 横模 \(\phi_1,\phi_2\)，正交归一，特征值 \(\lambda_1,\lambda_2\)。这里第二个选取的径向模不必是完整二维横谱按大小排列的第二项。令
\[
 \xi=s/\varepsilon,\quad
 \mu_j=\sqrt{\lambda_j-(k\varepsilon)^2},\quad
 a=b=\sqrt{\mu_1/\mu_2},
\]
并在以零为中心的短区间定义
\[
 \begin{aligned}
 u&=\phi_1\cosh(\mu_1\xi)+a\phi_2\sinh(\mu_2\xi),\\
 v&=\phi_1\sinh(\mu_1\xi)+b\phi_2\cosh(\mu_2\xi).
 \end{aligned}                                             \tag{2}
\]
两者解实际 \(k\) 的直颈方程，在两条侧壁都为零。在 \(\xi=0\)，两实迹为 \(\phi_1,b\phi_2\)，显然独立。完整截面 Wronskian 为
\[
 \int_{\mathcal A}(u\,\partial_\xi v-v\,\partial_\xi u)
 =\mu_1-ab\mu_2=0.                                       \tag{3}
\]
每个端点的值及带符号的 \(\varepsilon\partial_n\) 均由 (2) 给定，不能再独立指定。这个例子直接说明零净流不消灭两相；其两通道分别有相反非零流。

式 (2) 是替代局部模型，**并未声称实际原 \(p\) 模块提供这两列**。后面的系统保留全部横谱，不把其他模设为零。也不要求最终场恰等于 (2)：其用途是给出通过式 (1) 的具体起点，并暴露需要真实模块实现的两列数据。

**3．一个全局解析、有限正值的几何模板。**

用 R019 精确基壳的半径 \(0<a_0<b_0\) 作模块尺寸，已按原固定 \(k\) 换回物理单位；此处不改变 \(k,d\)。沿 \(d\) 取坐标 \(z=d\cdot x,\ r^2=|x|^2-z^2\)。先固定
\[
 L_*=\min\{a_0,b_0-a_0,k^{-1}\},\qquad
 \varepsilon_0=10^{-3}L_*,\qquad
 \ell=\tau\varepsilon_0^2/L_*,\quad 1\le\tau\le2,\qquad
 c=b_0+2\ell .
\]
这是一个具体有限正族；下面的 \(\varepsilon\) 均可取这个 \(\varepsilon_0\)。若定量审查失败，不能把 \(\varepsilon\to0\) 的极限当完成。

设 \(\delta=\varepsilon^4/L_*^2\)，取一个有限整数 \(M\)，使对该紧 \(\tau\) 区间都有
\[
 (1+a_0/(2c))^{2M}>16,\qquad
 \chi(z)=\frac{\varepsilon^2}{4}(z/c)^{2M}.
\]
取 \(R_-=a_0,R_+=b_0,w_-=\varepsilon,w_+=2\varepsilon\)，定义
\[
 \begin{split}
 H_\pm(z)=\delta\log\big[
 &e^{(R_\pm^2-(z+c)^2)/\delta}
 +e^{(R_\pm^2-(z-c)^2)/\delta}\\
 &+e^{(w_\pm^2-\chi(z))/\delta}\big],\qquad
 D_\pm^0=\{(r,z):r^2<H_\pm(z)\}.                         \tag{4}
 \end{split}
\]
等价地，每个边界由三个对应的指数
\(e^{(R_\pm^2-(z\pm c)^2-r^2)/\delta}\)、
\(e^{(w_\pm^2-\chi(z)-r^2)/\delta}\)
之和等于一给出。这是整个空间上的实解析、甚至 entire 复化的定义函数；没有解析紧支撑 bump，也没有在某个开片上原样保留旧完整球壁。

下面是该模板的几何检查，仍按 helper advice 记录。对 \(|z|\le c\)，\(H_->0\)，截面均为圆盘；对 \(z>c\)，三项中的指数内函数均严格递减，故 \(H_\pm\) 严格递减到负值，各有一个简单零点。负端对称。边界在 \(r>0\) 由径向导数正则，在两极由 \(H_\pm'\ne0\) 正则。因此每体是一个光滑解析双叶三球，材料、完整边界和自身外域均连通。又因 \(b_0^2-a_0^2>3\varepsilon^2\)，逐项比较指数给
\[
 H_+(z)-H_-(z)\ge3\varepsilon^2 .
\]
故 \(\overline{D_-^0}\Subset D_+^0\)，两完整壁没有共同点；其实际欧氏最小间隙 \(g_\varepsilon>0\)。不把纵轴剖面中这个平方半径差直接称作欧氏间隙 \(3\varepsilon^2\)。

两旧外球的最近点为 \(z=\pm2\ell\)。取人工口
\(S_L=\{z=-\ell/2\}\cap\Omega^0,\ S_R=\{z=\ell/2\}\cap\Omega^0\)，中间是真正长度 \(\ell\) 的环形颈。此处球项被指数抑制，管项的 \(\chi\) 变化也是明确的小量。因此其侧壁接近 \(r=\varepsilon,2\varepsilon\)，但不是在开段上精确圆柱。用显式径向映射拉回直环形颈，保留其全部变系数修正；有限阶小量可从 (4) 估计，完整解析算子范数的小量尚须支付。

颈外的两节点不是旧闭球壳。内材料细指从内球一直穿到口上，外球在口处开帽并解析过渡。式 (4) 同时给了这些实际附件和所有全局尾部变化，不能只估中央圆柱而漏掉细指、开帽或过渡。特别是过渡的轴向尺度及可用复邻域可能比 \(\varepsilon\) 小得多。

这是一对**合法试探几何**，不是一对零壁。接下来的实解析整壁变形 \(\eta_\pm\) 须限制在它的正间隙、正 reach 和正复图宽度内，再通过整个原场方程寻找零壁。这里只取三球模板是构造选择，没有将原 CB 量词缩成三球。

**4．全横谱端口算子，以及为什么选择这个短颈尺度。**

先在直模型上计算。对 \(-\Delta_y\) 的**完整** Dirichlet 正交基 \((\phi_j,\lambda_j)_{j\ge1}\)，包括全部方位模及重数，记
\(\kappa_j=\sqrt{\lambda_j/\varepsilon^2-k^2}\)、\(\mu_j=\varepsilon\kappa_j\)。取 \(\varepsilon\) 足够小使全谱消逝；本模板的 \(k\varepsilon\le10^{-3}\) 远在此范围，亦可直接加条件 \(k^2\varepsilon^2<\lambda_1\)。每个模上，端值到颈的外向 conormal 的精确矩阵是
\[
 T_j=
 \kappa_j
 \begin{pmatrix}
 \coth(\kappa_j\ell)&-\operatorname{csch}(\kappa_j\ell)\\
 -\operatorname{csch}(\kappa_j\ell)&\coth(\kappa_j\ell)
 \end{pmatrix}.                                         \tag{5}
\]
这保留两端的值与导数，不是只保留透射系数。其对称／反对称特征值为
\[
 t_j^{\rm s}=\kappa_j\tanh(\kappa_j\ell/2),\qquad
 t_j^{\rm a}=\kappa_j\coth(\kappa_j\ell/2).                \tag{6}
\]
对固定的低模，\(\ell=\tau\varepsilon^2/L_*\) 给
\[
 t_j^{\rm s}=\frac{\tau\lambda_j}{2L_*}+O_j(\varepsilon^2),
 \qquad
 t_j^{\rm a}=\frac{2L_*}{\tau\varepsilon^2}
              +\frac{\tau\lambda_j}{6L_*}+O_j(\varepsilon^2).
                                                               \tag{7}
\]
式 (7) 只对固定低模作渐近说明；高模始终用 (5)–(6)，没有把它们替成 (7)。具体剩余项的量纲常数依固定 \(k,L_*,\tau\)。

因此本尺度的意义是：低模相同端值只需有限的对称阻抗，而不同端值受到 \(O(\varepsilon^{-2})\) 惩罚；若端值确实来自同一平滑场、差为 \(O(\ell)\)，这个反对称负载可保持有限。它**不证明**实际模块端值已接近，更不证明其开帽响应有界。相比固定长度颈，这个尺度不需要在固定低模上倒置指数小透射。

全谱仍有指数小的非对角项。解整个匹配系统应使用 \(T+\operatorname{diag}\Lambda_i\) 和真实核坐标，而不是逐模倒置 \(\operatorname{csch}(\kappa_j\ell)\) 去指定另一端 Cauchy 数据。对角高模量级为 \(\kappa_j\)；这说明正确的椭圆端口组织方式，不是已经证明了带节点、角边和自由边界的统一逆。

精确几何 (4) 的颈算子记为 \(T_{\varepsilon,\tau}^{\rm geom}\)，必须从真实拉回系数定义。不能因为实侧壁很近就无证据地把它在所需解析尺度上替成 (5)。颈作为带全部端口零迹的有界子域位于宽 \(\ell\) 的 slab；当 \(k\ell<\pi\)，一维 Poincaré 检验保证这个颈的全 Dirichlet 核为零。**节点和整个壳的共振核没有因此消失。**

**5．完整匹配系统：原 \(p\) 在整外壁进入，而不是成为自由端负载。**

把实际变形后的壳切成左节点 \(\Omega_L\)、颈 \(N\)、右节点 \(\Omega_R\)。各节点的真实壁含全部内壁、外壁、细指和过渡；端口之外均施加零值。对 \(i=L,R\)，用 C096 的原能量迹定义
\[
 V_i=\{w\in H^1(\Omega_i):\gamma_{W_i}w=0\},\qquad
 X_i=\gamma_{S_i}V_i=H_{00}^{1/2}(S_i).
\]
这是 quotient trace，包含边缘权；不是把任意整平面迹乘口的指标函数。复空间均保留其两实列。令 \(\mathcal H_i\subset H_0^1(\Omega_i)\) 为全部 Dirichlet \(k^2\) 核，\(N_i\) 为其端口 conormal 映射，则真实关系为
\[
 \begin{split}
 X_i^{\rm adm}&=\{f_i\in X_i:\langle N_i h,f_i\rangle=0\quad
                                  \forall h\in\mathcal H_i\},\\
 \mathcal C_i&=\{(f_i,\Lambda_i^{\rm reg}f_i+N_i a_i):
                 f_i\in X_i^{\rm adm},\ a_i\in\mathcal H_i\}.
 \end{split}
\]
取节点法向朝向颈，颈法向朝向节点；端值相同、conormal 相反。因此整个齐次壳的端口方程为
\[
 \begin{split}
 f&=(f_L,f_R)\in X_L^{\rm adm}\oplus X_R^{\rm adm},\\
 \mathcal P_\eta(f,a)
 &:=
 \operatorname{diag}(\Lambda_L^{\rm reg},\Lambda_R^{\rm reg})f
 +(N_La_L,N_Ra_R)+T_{\varepsilon,\tau}^{\rm geom}f=0 .
 \end{split}                                                \tag{8}
\]
在相同边缘迹空间粘合得到整个壳的解 \(e=e_\eta(f,a)\in H_0^1(\Omega)\)。这里完整核项及端口相容条件都是系统的一部分，不能用“选非共振半径”删掉。

现在在**整个 \(G_{D_+}\)** 上解声软外场
\[
 U_+[p]=p+s_{D_+}[p],\qquad
 q_+[p]=\partial_{\nu_+}U_+[p]|_{\Gamma_+}.
\]
\(\nu_+\) 从材料指向外部。定义壳解的完整外壁导数
\(\mathcal B_\eta(f,a)=\partial_{\nu_+}e|_{\Gamma_+}\)，含节点外壁、颈外壁和全部过渡。原源匹配恰为
\[
 \boxed{\quad
 \mathcal P_\eta(f,a)=0,\qquad
 \mathcal B_\eta(f,a)=q_+[p]\quad\hbox{于整个 }\Gamma_+ .
 \quad}                                                    \tag{9}
\]
第二式是完整复函数等式；不是有限模矩，也不是零净流。它就是本文的两相实际源接口。

若用有限个 entire Helmholtz 场 \(Q_\alpha\) 增广迭代，唯一合法修改是
\[
 \mathcal B_\eta(f,a)-q_+[p]
                  -\sum_\alpha c_\alpha q_+[Q_\alpha]=0,
 \qquad c_\alpha\in\mathbb R,                              \tag{10}
\]
最终同时解 \(c=0\)。不能把 \(q_+[p]\) 或两个口的入射列当作自由控制。n23 的完整网络若给出外响应，它必须与这里的实际 \(q_+[p]\) 识别；本卡不重造其供体网络。

式 (8)–(9) 的源匹配链是具体的：在外壁以零值和相同 \(\nu_+\) 导数把 \(e\) 与 \(U_+[p]\) 粘合，得到整个 \(G_{D_-}\) 上的 Helmholtz 解；内壁零值、外部同一单位 \(p\) 加出射项都保留。完整外域唯一性把它识别为 \(U_-[p]\)，于是两个原散射场有完全相同 FF4。反向则由实际同数据对限制得到 (8)–(9)。此处是架构级重建，若被用作新证明仍由 worker 完整陈述、支付边缘 gluing 并接受；不借 helper 文字新增 fact。

整个壳的实 \(k^2\) 本征空间在成功点至少二维，否则 \(e\) 固定复相位，仍产生第 1 段的原平面矛盾。不能仅使一条谱支到达 \(k^2\)，便宣称两相已实现。固定 \(k^2\) 的双重谱块、所有其他同时共振模及式 (9) 的原源像约束都要保留。

随几何改变时，\(\Lambda_i^{\rm reg}\) 的“去掉当时的核”不是可直接微分的固定空间参数化。实际迭代应使用完整变分场变量，或预先截取包含全部临近谱支的有限谱簇、只反演其补空间，把该谱簇的整个矩阵和相容式保留。这是为原共振选择坐标，不是删共振。

为使**离开端口匹配零点时**的整源残差也有无歧义定义，可直接采用以下全壳变分算子作为迭代对象，而把 (8)–(9) 用作其端口分解。令
\[
 \mathcal V_\eta=\{\psi\in H^1(\Omega_\eta):
                       \gamma_{\Gamma_-}\psi=0\},\qquad
 e\in H_0^1(\Omega_\eta;\mathbb C),
\]
\[
 \begin{split}
 \langle\mathscr F(\eta,e,c),\psi\rangle
  ={}&\int_{\Omega_\eta}
          (\nabla e\cdot\nabla\overline\psi-k^2e\overline\psi)\\
     &-\left\langle q_+[p]+\sum_\alpha c_\alpha q_+[Q_\alpha],
                        \gamma_{\Gamma_+}\psi\right\rangle .
 \end{split}                                                \tag{10a}
\]
目标为 \(\mathcal V_\eta^*\)，视为实空间，两个实列全部保留。用几何 collar 微分同胚拉回固定 \(\mathcal V_0,H_0^1(\Omega_0)\)，连同面积／conormal 的真实变换，就是固定域的完整匹配算子。取零边界测试函数得到壳内 PDE；允许任意外壁迹的测试函数给整个原源 conormal 等式。因此 \(\mathscr F=0,c=0\) 正是 (9)，没有自由口负载。它不反演任何内部 Dirichlet 核。

这也避免一个端口技术陷阱：对不满足 (8) 的任意弱口数据，不应无定义地把各片 conormal 零延拓成整外壁 \(H^{-1/2}\) 函数。只有匹配后的全壳解，或已经证明全部角边兼容的强 collar 变量，才能直接使用该整壁写法。式 (10a) 在迭代前后均有明确能量域；更强解析范数的右逆仍是要证明的部分。

**6．一个独立真实几何变量及它实际控制什么。**

固定外体及其余参数，仅把 (4) 内管项的 \(w_-\) 改为
\[
 w_-(t)=(1+t)\varepsilon,\qquad |t|<1/10 .
\]
这是改变内材料腰径的实几何变量，不改变 \(k,d,p\)。设 \(\omega_T\) 为内管指数项除以式 (4) 内三个指数之和。在参考内壁上，其实际法向速度为
\[
 h_t=
 \frac{2(1+t)\varepsilon^2\omega_T}
      {\sqrt{4r^2+(\partial_zH_-)^2}}.                    \tag{11}
\]
极点处用非零的 \(H_-'\) 解释，故这是全壁解析速度；在中央颈 \(h_t\) 约为 \(\varepsilon\)。它的全局解析尾部保留，不是只动一个补丁。

在直横截面上，增大内半径缩小环域，实际 Dirichlet 横特征值的形状导数为正边界平方积分；对重特征值保留整个 Hadamard 矩阵。故它改变横向阈值、两个端口阻抗和模间关系，而不是赋予一个任意复相位。更关键的是，在原物理内场残差
\(\mathcal R(\eta)=U_{D_-(\eta)}[p]|_{\Gamma_+(\eta)}\)
中，该列为
\[
 D_t\mathcal R=-E_-(q_-h_t),
\]
其中 \(q_-=\partial_{\nu_-}U_{D_-}[p]\)，\(E_-\) 是整个内体的真实出射 Dirichlet 传播到外壁。此列是否对缺少的相位方向独立，必须计算这个实际列；不能用横特征值单调性替代。

长度参数 \(\tau\) 也是独立真实几何量；在直模型、暂固定端坐标时，它对式 (6) 的导数分别为
\[
 \frac{\mu_j^2}{2L_*}\operatorname{sech}^2
        \frac{\mu_j\tau\varepsilon}{2L_*},\qquad
 -\frac{\mu_j^2}{2L_*}\operatorname{csch}^2
        \frac{\mu_j\tau\varepsilon}{2L_*}.
\]
但在 (4) 中它同时移动节点，故全系统还含 \(D_\tau\Lambda_i\)、\(D_\tau\mathcal B\) 和 \(D_\tau q_+[p]\)。近接尺度中的这段位置变化只有 \(O(\varepsilon^2/L_*)\)，没有产生任意独立的两端相位旋钮。

若要用更多真实形状变量调整所需双重谱块，在一个实际重本征点的矩阵是
\[
 H_{ab}(h_-,h_+)=
 \int_{\Gamma_-}h_-q_aq_b-
 \int_{\Gamma_+}h_+r_ar_b
\]
（\(e_a,e_b\) 为实归一壳模，\(q_a,r_a\) 是其真实壁导数）。符号直接由壁值导数 \(e_a'=-V_n\partial_n e_a\) 和 Green 第二恒等式得到：壳的内壁法向与材料法向相反，故内项正、外项负；横截面的平方积分公式是同一计算。没有调用外部谱泛型定理。是否覆盖所需实对称矩阵必须按这些列证明；不能以“增加三参数”代替秩检查。谱块可调也没有自动支付原源等式 (9)。

**7．需要真实模块交出的首张量化表。**

给定一个候选几何和同一原源产生的两列端数据，记 \(f_{L,j},f_{R,j}\) 为值，\(g_{L,j},g_{R,j}\) 为节点外向导数。令上下标 \({\rm s,a}\) 为归一化的和／差。在直模型上，必须同时小的端口残差是
\[
 \boxed{
 R_j^{\rm s}=g_j^{\rm s}+t_j^{\rm s}f_j^{\rm s},\qquad
 R_j^{\rm a}=g_j^{\rm a}+t_j^{\rm a}f_j^{\rm a}
 \quad(j\ge1;\ \operatorname{Re},\operatorname{Im}\hbox{均保留}).
 }                                                       \tag{12}
\]
实际几何再加 \(T^{\rm geom}-T\) 的完整项。式 (12) 不只是端值小或穿透小；尤其 \(f^{\rm a}\) 的大小须相对于 \(\ell\) 检验。若数据只来自辅助 module 场，还须同时记完整源误差
\[
 R_{\rm src}=\mathcal B_\eta(f,a)-q_+[p]
                         -\sum c_\alpha q_+[Q_\alpha] .
\]
初始误差 \(\mathsf e_\varepsilon\) 应取式 (10a) 的完整真实误差，并在合法的端口／collar 分解中同时核对端口相容、(12) 和这个整个外壁函数；不能把任意不兼容的三组数据另作自由输入，也不能用远场误差代替。

弱匹配的整个算子和域由 (10a) 指定，端口分解采用 \(X_i,X_i^*\) 及其边缘条件。解析修正须另选择两完整壁和端口 collar 的兼容复图空间，具有固定正宽度 \(\sigma_0(\varepsilon)\)，并在参数紧集上统一。不能把任意解析口函数直接认作指数衰减的 Dirichlet 横模系数：口边缘的高阶兼容条件也在真实域内。一个可靠做法是在兼容的真实 Helmholtz collar 场空间取迹，而不是另指定任意双端解析 Cauchy 数据。

令 \(\mathcal J_\varepsilon\) 是完整增广匹配系统在这种固定坐标中的实线性化，域含全壁实速度、完整端口／谱簇变量和所有控制。所需右逆 \(\mathcal K_\varepsilon\) 要反演整个实际余项；若存在有限余核，必须明确全部坐标及对应真实几何列，不允许先投影删去。设：

- \(\rho_\varepsilon>0\)：由实际 \(g_\varepsilon\)、两壁 reach、口边缘图和解析安全域共同给出的形状允许半径；
- \(m_{\rm deg}>0\)：若准备接回 n23 联合根，其整个参数边界上、所有辅助控制的已证明避零余量；
- \(B_\varepsilon^{\rm geom},B_\varepsilon^{\rm ctrl}\)：\(\mathcal K_\varepsilon\) 到形状及控制坐标的实际范数，\(B_\varepsilon\) 为完整范数；
- \(M_\varepsilon\)：同一坐标和同一全源下的二阶余项常数。

无失导 Banach 版本至少要有
\[
 B_\varepsilon^{\rm geom}\|\mathsf e_\varepsilon\|
       <\rho_\varepsilon/4,\qquad
 B_\varepsilon^{\rm ctrl}\|\mathsf e_\varepsilon\|
       <m_{\rm deg}/4,\qquad
 M_\varepsilon B_\varepsilon^2\|\mathsf e_\varepsilon\|<1/4 .
                                                               \tag{13}
\]
这比只记“小残差”多了**实际原源行、双端刚性行、控制余量和保正间隙的同一尺度**。若有解析宽度损失，式 (13) 只作账本；必须证明相应可求和迭代，终端宽度严格正。所有有限几何参数、谱簇、余量及空间都要先于投影 \(N\) 固定。

即使增广 section 和 (13) 成立，仍需在真实几何参数上对全部控制 \(c\) 建立非零联合度数、参数边界避零及完整紧尾。R019 的两控制绕数不自动包含新谱块／端口阻碍；不能先宣称新控制全有物理消元参数。

**8．短颈与真正零轴附件：哪一步仍不能借旧结果。**

短颈的好处是 (7) 这个明确阻抗平衡，不是“薄管容量小所以好”。它也付出具体代价：式 (4) 的两个外模块近接，内细指穿过原壳；R019 Module II 的闭壳与固定复入射域并未覆盖这些带口节点，Module III/IV 的远距小反馈也未覆盖这种近接局部配置。甚至只看原孤立模块场，在普通正则零壁附近
\(U=t(q(y_0)+O(|y-y_0|+|t|))\)，缩小口上的主项只有一个复相位。式 (2) 的两独立横向端值不是由此自动提供的；导数、边界层及次相位大小需要实算。短颈不自动补足它们。

另一候选是把长细指放在已有真正复零轴上，期待残差下降。旧 R019 安全 section 在整内外壁上有不消失的实相组合，故法向 \(q\) 本身处处非零。以真实法向坐标写 \(U=tA(t,y)\)，\(A(0,y)=q(y)\ne0\)，在小 collar 内共同零集只有原壁。因此，一条位于流体的共同零轴不能从这种旧正则壁发出。若要让零轴接入材料，必须先产生法向退化点或更换模块；现成 section 没有供应这个端点。

即使另给一条流体内零轴，普通固定尺度解析 germ 的横向 \(m\) 阶项为 \(O(\varepsilon^m)\)，并不自动具有消逝颈要求的 \(O(\varepsilon^{-1})\) 轴向对数导数。需要重新比较两端完整 Cauchy 列，不能用“中心线上为零”替代 (12)。这拒绝的是**沿旧正则模块零轴免费接管**的方案，不是所有退化零轴构造。

因此本次选择超短、多通道模板作为唯一后续候选；不另开长零轴路线。其准入条件是 n23 或另一真实原源构造确实给出可用的近接开口模块族。若 n23 当前只有互相远离的模块，不能沿用同一小量声明短颈已经接入；长距离附件属于另一未支付的实际几何问题。

**9．可直接交 main 的有界 worker 问题。**

在式 (4) 固定一个正 \(\varepsilon\) 和紧 \((\tau,t)\) 参数域，使用 n23 的**真实**单位 \(p\) 输入／响应（若未能提供，则先明确这一步失败），对两开口节点建立保全谱簇的响应，给出 (12) 与整个 \(R_{\rm src}\)。检验腰径列 (11)、长度列及已有合法 module 几何列是否使完整两相线性化具有所需右逆；随后尝试 (13) 和全部控制的边界余量。

交付应是“有相容真实输入的完整正颈估计”，或第一条失败的具体模态／源行／秩／不等式。不要将“任意独立端 Cauchy 数据皆可接合”设为目标，该命题连 (1)、(5) 都不满足。不要只证明颈 Dirichlet 解存在或只保留两个低模。没有此实际输入前，本卡建议 **不把一般正颈存在当已准备好进入完整证明的 worker 引理**。

历史已支付部分保持不变：R019 的闭模块局部增广 section、有限真实照射与联合消控制；C096 的完整能量迹、全部核、相反 conormal 与物理 gluing；9777 的整个外壁解析性约束。这里的新内容是：单桥单模流障碍、具体零净流两相替代、全局解析短颈族、精确全谱阻抗尺度，以及把原源与两端 Cauchy 残差放入同一个可检验系统。没有解决全颈逆、实际输入小量或原题反例，不据此关闭一般 C-N 或 C-X。

**来源与本次实际读取范围。**

- 本次任务全文、上一完整连接卡全文、GM56e806f5d9eb8659 全条、stage11n 当前 TASK 全文。GM 最初带 project 参数读取失败；在本会话已绑定项目的无 project 调用实际成功。没有把失败返回计作读取。
- PROBLEM、OPERATOR 已读取；当前 GUIDANCE 顶部 1–42 行和当前 3C+3U 分工、half-original-counterexamples 的 USER_REQUEST/POLICY/HANDOFF 已读。ROUTES 只定向恢复当前分工和 N/X 边界；最新 2041 checkpoint 本次只读 1–85 行，不冒称全文。
- C_CONNECTED_ANALYTIC_COMPLETION_SCREEN、C093_C095_POSITIVE_REUSE 两卡全文；C096_C097_TOPOLOGY_PORTS_INTERFACE 全卡，末尾 115–138 行另补读。前次本人 R019 全文及原审查阅读仍按旧卡保留，未重复计算为本次全文。
- R019 本次重新直接读 **1239–1346、1594–1659、1914–2028**：实际实投影/全壁速度/通量，Module II 全部，Module IV 的完整 section 假设、原反馈、联合 degree 及原单位 \(p\) 识别。保留其最终历史版本／原审信用，不用嵌入章节的旧 AUTHOR 标头覆盖最终状态。修订范数据已读完整旧卡沿用，本次未重读 J 全节。
- C096 原 P 的准确端口范围依据本次完整 source card（其原 P204–276 与原审读取有明确账本）；本次没有另冒称重新全文读 C096 原 P／原审。
- native 9777c4cd61c4e2fd 的完整陈述本次实际 fact_get 获得；没有重读 proof。e069 与 c9 的范围沿用上一卡已读取的原生陈述，没有重新取得 proof 或扩展其范围。
- task_packet 的 RESEARCH_REVIEW 本次定向 1–100、SOURCE_MAP 340–425 仅作版本定位；R019_CERTIFICATE_SCOPE_AFTER_GATE 卡本次全文只读，未移用其计算或新 gate。R019 固定 SHA256 沿用来源绑定 cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff，未重跑历史程序。
- 没有新增外部定理依赖；(1)–(7) 和几何模型为本次纸面架构检验，不是数学计算输出。本次未另查文献，没有读 worker-local memory、修改 fact/GM/ROUTES/指导、派工或开启验证。唯一新研究文件为本卡。

**交付状态：这次 C2 有界任务完成。** 有一个具体有限正几何和完整原源接口；无已验证正颈引理、无原题反例。main 可据 (12)–(13) 决定是否用既有份额做上述有界真实输入检验。
