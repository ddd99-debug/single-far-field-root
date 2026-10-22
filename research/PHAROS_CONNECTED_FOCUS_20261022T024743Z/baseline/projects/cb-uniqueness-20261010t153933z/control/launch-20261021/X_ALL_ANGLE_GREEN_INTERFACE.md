**X 全有理角首共振：原 PDE 的 Green 配对接口**

2026-10-21；原生 sub56 接续；ADVICE_ONLY / UNIQUENESS_ONLY。
固定 PROBLEM、当前 GUIDANCE、单位入射、FF4、两完整原壁及所有真实流体分支。本文新公式均为 advice，未提交 gate。

**结论：尚无新的实际两相消费者。** 两个光滑实际相位在闭暴露交圈收缩管上的原 Green 通量精确为零，普通有限部也为零。可以从同一 PDE 提出一个规范的全角伴随接口，但它配对的是正起源 \(n\) 与**奇异测试起源 \(-n-q\)**，不是另一个正的实际起源。恢复实际后继状态后，所得关系仍为完整的伴随／源补偿等式。下面定位这一差别，不把全角符号推广算作新的排除进展；本次不建议下一 worker 任务。

**已核对的实际输入与旧结果。**

- 原生 fact_get 完整读取 \(97a3c2ad3e87809a\) 的 statement 和 proof。沿用其原壁图、完整算子 (14)、有限递推 (1)–(6)、阶数至多 \(q-1\)、偶 \(q\) 的 twist 主项、奇 \(q\) 的壁／曲率失配主项及全部退化域。实际两相只保证过滤商维数总和为二；一般角不能先假定两相总能化成两个不同起源，也不能假定任一周期核至多一维。
- 定向重读 \(5c672a0e2a039ba2\) proof §§7–8、\(49bf9327e2f93d1d\) 的全周期结论及 proof §5、\(19b5305b7bbd1e8b\) 的完整陈述及 proof §2。最后一项已经用**完整移动壁 Green 留数**证明负参数反射，并保留 \(R_{nm}+p_{nm}=0\) 和两个实际源分支。下文不将这些重计为新结果。
- GM 检索 Green / Wronskian / adjoint / all-angle / formal / Goursat 后，完整取得 45c0976beab8549a，并读其 [B03 原推导](../../stages/20261013T170103Z/authors/B/round03/REFLECTION_GREEN_DERIVATION.md)。它已明确使用负度 Laurent 测试、完整两壁及旧强迫状态。另核 \(c3b12ad171482057\)、\(acf7acdfa8c9fb8b\) 的完整陈述，并检索其证明中的配对内容：其形式分类／Goursat 收敛结论没有提供这里所缺的实际正起源到奇异对偶的识别。此为所查输入的范围判断，不是穷尽性文献声明。
- 已读 [完整几何输入](../../literature/notes/X_global_geometry_input_20261021.md) 及 [own-domain Schur 的结果与陈述](../../workers/stage11a/results/launch-20261021/NONLOCAL_SOURCE_SCHUR/RESULT.md)。闭带拓扑不迫使 twist 零；完整 Schur 已回到 A08 有号补偿。这里不再走这些已审接口。R019/C095 没有此 X 入口，不能称为 X 反例；其完整外响应补偿仍须保留。

**原 Helmholtz 形式的精确拉回。**

取 \(97a3\) 的 \(h=1-\kappa _1x-\kappa _2y>0\)、
\(D=\partial_s-\tau J_{\rm rot}\)。写完整 gauged 算子为
\[
 \mathcal P=\Delta_\perp+D(h^{-2}D)+V,
\]
其中 \(V\) 就是该事实 (14) 的全部实乘法项。对原场 \(u,v\) 设
\(W=\sqrt h\,u,\ Z=\sqrt h\,v\)，定义
\[
 K=h^{-2}(W DZ-Z DW),\qquad
 \mathbf J=\bigl(K,\ W\nabla_\perp Z-Z\nabla_\perp W
                         +(\tau y,-\tau x)K\bigr).
 \tag{1}
\]
则
\[
 \operatorname{div}_{s,x,y}\mathbf J
                 =W\mathcal PZ-Z\mathcal PW.                 \tag{2}
\]
这正是原 \(u\nabla v-v\nabla u\) 的通量密度拉回：
\(h(u g^{ij}\partial_jv-v g^{ij}\partial_ju)
=g^{ij}(W\partial_jZ-Z\partial_jW)\)。
实 gauge 的导数在反对称式中抵消；并非另选了一个形式配对。
\(V\) 在 (2) 中抵消，但在构造每个有限列时始终保留。

令 \(r=(x^2+y^2)^{1/2}\)，\(\Theta(s,r)\) 为两张**实际曲壁**
之间属于 \(E\) 的角区间。对任意两个实际实相位，完整场在两侧壁均为零。
整圈没有端盖，轴上光滑，所以对每个充分小的 \(\varepsilon>0\)，
\[
 \mathcal F_\varepsilon
 =\int_0^L\!\int_{\Theta(s,\varepsilon)}
       \varepsilon(W\partial_rZ-Z\partial_rW)\,d\theta\,ds=0.
 \tag{3}
\]
twist 项在径向法向上正交，故 (3) 没漏掉度量项。
若两相的起源为 \(n,m>0\)，径向积分为 \(O(\varepsilon^{n+m})\)；
因此未加奇异权重的 Hadamard 有限部为零，且这里比极限更强：整个通量恒零。
这些积分使用实际整场；阶数估计没有将原源替换为首项多项式。

逐 \(s\) 的精确关系是
\[
 C_\varepsilon(s)=
   \int_{\{r<\varepsilon,\ \theta\in\Theta(s,r)\}}K\,dx\,dy,\qquad
 C_\varepsilon'(s)+
   \varepsilon\int_{\Theta(s,\varepsilon)}
             (W\partial_rZ-Z\partial_rW)\,d\theta=0.          \tag{4}
\]
移动角端点的项正是壁面通量，在真实零迹下消失。
\(C_\varepsilon=O(\varepsilon^{n+m+2})\)。
人为除以某个消失幂所取的高阶系数仍须保留 (4) 的径向项，
不能把端盖系数单独宣布为守恒量。闭圈只使完整导数的周期积分为零。

**一个规范伴随候选，以及它真正配对的对象。**

记 \(\epsilon=(-1)^p,\ \sigma=\cos(n\alpha),\ N=n+q,\ \mu=-N\)，
\(L_n=L_{n,p,q}\)。按 \(97a3\) 的完整递推构造孤立列
\(\Phi_n[a]\)，并加上度 \(N\) 的 PDE 特解与第一壁修正，
仅将该度新增自由谐波设为零以固定代表。于是第一壁残差到该度为零，
第二壁首残差为 \(-r^N L_na\)。
这只是 \(L_n\) 的列定义，没有将实际场的该自由系数设为零。

在穿孔管上从 \(b(s)r^\mu\sin(\mu\theta)\) 同样构造
\(\Phi_\mu[b]\)，到度 \(\mu+q=-n\)，把所得第二壁残差记为
\(-r^{-n}L_\mu^{\rm Laur}b\)。
这里必须用负幂的有限 Taylor 壁代入，不能照抄正次数的求和上限。
中间 \(q-1\) 个正弦分母均非零；特解的 Laurent 单项式逆也不遇指数 \(-1\)。
所需只是有限阶构造，不是假定 Laurent 级数收敛、材料内 PDE 或新的实际入射。

按 (1) 的方向，第二壁通量的 \(r^{-1}\) 系数恰为
\[
 \sigma\{\epsilon N\,b L_na+n\,a L_\mu^{\rm Laur}b\}.         \tag{5}
\]
第一壁在该阶无项。两列 PDE 已解到各自最后度减二；
首个未解体项相乘后不产生 \(r\,dr\) 的对数项。
径向 Laurent 通量两端的常数项相消，整圈端盖相消。
因此对任意光滑周期 \(a,b\)，(5) 的周期积分为零，给出候选恒等式
\[
 \boxed{\quad
 L_{-n-q}^{\rm Laur}
       =-\epsilon\,\frac{n+q}{n}\,L_n^*,\qquad
 L_n^*b=\sum_{j=0}^{q-1}(-\partial_s)^j(l_{n,j}b).
 \quad}                                                     \tag{6}
\]
此归一化使用 \(97a3\) 的原始 \(R_{n+q}\)，不是正交情形的另一 raw-row 规范。
推导不除以 \(\tau\)、\(A_q\) 或任何低阶系数，故没有删去其退化域。

更精确地，令 \(\mathcal K_n(a,b;s)\) 是
\[
 r\int_{\Theta(s,r)}
 h^{-2}\{\Phi_n[a]D\Phi_\mu[b]-\Phi_\mu[b]D\Phi_n[a]\}\,d\theta
\]
的 \(r^{-1}\) 系数，**包括移动端点的有限展开**。
它是环形端盖积分的 \(\log(R/\varepsilon)\) 系数。
局部式 (2)、(5) 给
\[
 \mathfrak B_n=-\frac{\mathcal K_n}{\sigma\epsilon N},
 \qquad
 \partial_s\mathfrak B_n=bL_na-aL_n^*b.                      \tag{7}
\]
这就是 PDE 诱导的 Lagrange concomitant，阶至多 \(q-2\)。
非平凡对象出现在**奇异对偶的对数留数**；不能把它说成 (3)
中两个实际光滑相位的非零有限部。它与既有 Green 反射属于同一机制，
没有新增两个正起源之间的守恒定理。

**实际输入缺口与止步位置。**

若另一实际相位起源为 \(m>0\)，其首振幅满足 \(L_mb=0\)，
不因此满足 \(L_n^*b=0\)。后续系数则满足完整
\(L_na+G_n=0\)，\(G_n\) 包含全部旧状态。
若另行取得带源对偶 \(L_n^*b+H_n=0\)，(7) 只给
\[
 \partial_s\mathfrak B_n=aH_n-bG_n,\qquad
 \int_0^L(aH_n-bG_n)\,ds=0.                                \tag{8}
\]
没有理由单独删除任一源。

强行把正起源 \(m\) 的**整场** \(Z\) 乘 \(r^{-2m}\) 也不能免费制造对偶。
由于 \(Dr=0\)，有精确交换子
\[
 \mathcal P(r^{-2m}Z)
 =r^{-2m}\mathcal PZ+
      4m r^{-2m-2}(mZ-r\partial_rZ).                         \tag{9}
\]
首齐次项抵消，全部后继状态仍在右边。这明确定位了把负测试起源
误认作另一实际相位时丢失的源；它不是一个可忽略的余项。

本配对直接使用的几何正量是缩管后的 \(h>0\) 及正体积元。
它们不使反对称 Green 配对正定，也不建立 \(L_n^*\) 与某个正起源
\(L_m\) 的正周期加权识别。候选 (6) 本身不包含这种识别。
旧正交子类在 nowhere-zero twist 和已支付的零周期条件下已有正周期
\(h_j,w\)，并非本次新权，也不能据此推广全角结论。
所需的新积分因子、固定符号或对偶消源条件还需支付完整原几何前件；
现有输入没有证明这些新前件自动成立。twist 零、奇角主项失配零和低阶退化
全部保留；即使另得自伴性，也不能据此推出核维数至多一。

局部积分只在已验证属于 \(E\) 的管扇区内进行，未断言隐藏共同流体上两场相等。
若把测试延伸为全域／原源比较，必须恢复所有原壁、隐藏分支与截断交换子；
已读 Schur 结果说明不能直接从辐射正性删除这些有号补偿。
R019/C095 的外响应提醒与此一致，但不反驳 X 专属的新估计。

因此，本次交付是**规范配对和实际消费者之间的范围定位**。
没有新的排除、正性、实际两相秩限制或源预算；不续开有限起源／具体角样本，
不建议为 (6) 单独登记事实。只有今后它承担明确下游证明时，才需将
完整 Laurent 构造、移动壁留数及实际带源接口一并交 worker/gate。
本次无 actor、fact_submit、数学计算、私有记忆或共享控制操作；
仅写本报告。一般 X／CB 仍开放。
