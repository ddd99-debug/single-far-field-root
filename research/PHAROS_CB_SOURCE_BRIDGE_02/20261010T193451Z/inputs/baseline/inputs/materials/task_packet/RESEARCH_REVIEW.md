# 历史审查与一般 CB 唯一性的下一条证明桥

日期：2026-10-10 UTC  
固定研究仓库：`ddd99-debug/single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03`。  
本文件是研究评估与候选攻略，**不是一般 CB 证明，也不是新的 fact 证书**。

## 1. 我的判断

最有价值的下一步，是对**整个原 CB 类**建立固定单位平面波的源相容性限制。历史已经积累了相当强的拓扑、接触与支撑结论；继续把这些结论换一种语言重述，难以越过目前的缺口。

可以直接采用已有的两分支结构：

- 对任意严格嵌套原 CB 对，排除实际外障碍 Cauchy 数据落入整个壳层 Dirichlet 本征空间的外壁迹。
- 对存在暴露横截闭圈的原 CB 对，排除保留隐藏流体、完整相位与全部壁源后的全局 Cauchy 相容。

第一分支最适合集中推进一个明确的 source-specific 命题；第二分支必须有独立任务，否则即使第一分支成功，也不能得到一般 CB。

以下所有旧结论均指归档中的证明及其原范围。把它们用于新 Pharos 证明时，需要按实际依赖抽取陈述和完整证明验收。对于本文件新整理的接口和候选恒等式，同样需要重新核对后才能作为前件。没有作世界新颖性声明。

## 2. 历史证据及其对当前决策的含义

下表中的短标签在 `SOURCE_MAP.json` 中对应固定路径、字节哈希和阅读范围。下文令
`B = research/SPRINT-10D-20260905/A01/independent_relay_001/`。

| 证据 | 本轮核对到的内容 | 对推进的含义 |
|---|---|---|
| C093–C095 | 有限多分支结构 $D_1=A\cup C,\ D_2=B\cup C,\ A\Subset B$，共同远环面与中央材料正分离；修正版和显式 Leibniz 勘误必须一起定位 | 这不是 CB 对；不能用“接几根细管”视作已完成的拓扑修补 |
| C033、C044 | 暴露接触传播、有限横截闭圈与逐圈恒定有理角；无横截时完整外层原材料分支耗尽 | 对原材料各自连通的 CB 类，已导出“原对严格嵌套或有暴露横截闭圈” |
| C096、C097 | CB/SC 的光滑嵌入拓扑；嵌套共壁刚性及完整 port 系统；C097 纠正该刚性的旧前件归属 | 允许一般柄，不把 CB 缩成球；共壁刚性不能重复登记为新突破 |
| C084、C088 | 完整重组及联合迹缺陷；严格嵌套的全壳本征空间；隐藏流体共振 | 重组不自动产生第三个 CB 对；全材料非共振不删除隐藏缺陷 |
| T030 | 实际差场支撑非空、紧、连通，两张完整原壁均在支撑中，同侧 patch 与实 cutoff 刚性 | 排除了若干局部静默/精确拼接机制，但未给出全局符号或唯一性 |
| T036 | 原两供体、常系数拼接机制的有范围限制的排除 | 不能扩成任意方法或任意 CB 几何排除 |
| T037、T038 | 原四维族一阶精确匹配存在；在原半径绑定下，二阶匹配被严格排除 | 按决策转入一般唯一性；不存在从此固定族到全类的覆盖定理 |

### 2.1 最新不可行性为什么可靠于原范围、又为什么不能外推

T038 原 packet001 绑定了不同半径；该错误已保留并由 packet002 改正。修订将计算绑定回
$$
n_{\rm old}=\lceil A_0/\pi\rceil+1,\qquad
a=\pi n_{\rm old},\qquad b=a+\pi,
$$
及原四个实控制量的保护区域。不能把旧 packet001 的估计直接当成原实例结果。

在原实例中，修订证明用
$$
K=H_2+5H_1+10H_0
$$
将全阶响应与尾项统一控制。在全部精确 $Z_1$ 根上，线性项给出
$$
a^3\operatorname{Re}K_{\mathrm{lin}}<-423/8,
$$
完整非线性误差之和小于 $1$，从而得到
$$
a^3\operatorname{Re}H_2<-415/8<-50.
$$
旧 $Z_1\ne\varnothing$ 保留，而 $Z_2=\varnothing$。

真正的逻辑边界是量词：这些不等式约束原固定族全部 $z\in Z_1$，没有约束任意光滑 CB 壁。缺少的不是再增加一次同族数值试验，而是一般实际同数据对不可能存在的证明桥。

我核对了修订证明、原实例识别、纠错说明及两份重审报告。两份报告支持修订范围内的非形式化全链审查；没有把它们等同于 fresh 服务接受、形式化证明或专家终审。最新档案明示该轮 fresh 未提交、Lean 未做。

## 3. 两分支结构与隐藏流体的边界

### 3.1 为什么无需重新做 CB 重组

假设不同原 CB 对有相同完整远场。C044 已排除原材料无交的情形，包括接触或困住共同空腔的边界情况。若没有暴露横截集合，C044 进一步证明并集由完整原材料外层分支耗尽，其余原分支要么共同，要么严格藏入某外层分支。

CB 中两件原材料各自只有一个连通分支。结合材料相交，若两者不相同，只能在交换标号后使原来一件严格包含在另一件内部。因此有
$$
\overline{D_-}\Subset D_+,
$$
而非对交并后的某个替代几何成立。另一种情况则保留 C033 的有限条暴露横截闭圈。这个推论直接复用 C044/C033，不值得再开一轮包装为新定理。

```mermaid
flowchart TD
    A["假设不同原 CB 对有相同完整远场"] --> B["C044 与 C033：原对的穷尽二择"]
    B --> N["N：严格嵌套"]
    B --> X["X：暴露横截闭圈"]
    N --> N1["实际外壁源与全壳共振空间不相容：待证"]
    X --> X1["完整 Cauchy 传输及隐藏流体不相容：待证"]
    N1 --> C["两支均排除"]
    X1 --> C
    C --> D["一般 CB 唯一性；再由类包含得到 SC"]
```

### 3.2 T030 允许用什么、不允许省略什么

采用完整自身零延拓
$$
W_j=\mathbf1_{G_j}U_j,\qquad V=W_1-W_2,\qquad
(\Delta+k^2)V=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}.
$$
这里 $q_j$ 是两原障碍在同一单位平面波下的完整实际法向源；$W_j$ 是数学延拓，不是材料内部新增物理场。

同远场先给共同无界流体上相等，所以 $V$ 紧支撑。T030 加上 CB 证明支撑连通、两张原壁全在支撑内，并排除共同同材料侧 open patch 上的局部相对源恒零。它也证明无新增体交换子的精确实标量 cutoff 只能在支撑上取常数。

仍需保留的困难：

- 两件材料都可为三球，而共同流体仍为无界分支加隐藏有界分支。材料边界连通不保证可达壁片连通。
- 完整材料非共振不能排除隐藏流体共振；C088 已给出相应缺陷。
- hidden-only 密度不能等于完整实际源，因为它在暴露 open 壁上为零；这不排除同时携带暴露、隐藏和材料源的耦合缺陷。
- T030 的完整 hidden Green 配对关系只是原方程的能量恒等式，未产生新的强制性。
- 跨原壁的零延拓有导数跳跃；一般全局 $H^2$ 假设不成立。交叉壁迹的 $H^{3/2}$ 端点也可能因真实 $q_j$ 形成的 kink 失败。
- 支撑连通不等于内部连通，也不等于存在正厚度连接区；共同反材料侧 patch 的相对源消去不提供共同材料开零区。

这些不是可略去的技术尾项，恰是当前完整 CB 证明需要面对的内容。

## 4. 严格嵌套：精确的源接口

设 $\overline{D_-}\Subset D_+$，$\Omega=D_+\setminus\overline{D_-}$。所有法向 $\nu_\pm$ 都从对应材料指向自身外域。使用**完整复** Dirichlet 本征空间
$$
\mathcal E_\Omega=
\ker(-\Delta_{\Omega,D}-k^2)\subset H^1_0(\Omega;\mathbb C).
$$
等价地，取完整实本征空间再复化；不能遗漏复系数和重数。

令 $\Lambda_+^{out}$ 是 $G_+$ 的出射 Dirichlet-to-Neumann 算子，其法向使用 $\nu_+$，则
$$
q_+[p]=\partial_{\nu_+}p-
\Lambda_+^{out}(p|_{\Gamma_+}),\qquad
\mathcal N_+v=\partial_{\nu_+}v|_{\Gamma_+}.
$$
可在 $H^{-1/2}(\Gamma_+)$ 中比较；本题实际数据与本征函数的相应迹还具有光滑性。

### 4.1 等价关系及其拼接方向

有旧接口
$$
F_{D_-}=F_{D_+}
\iff
q_+[p]\in\mathcal N_+(\mathcal E_\Omega).
\tag{4.1}
$$

必要性：Rellich 与自身外域唯一延续给 $G_+$ 上两实际场相等。取 $v=U_{D_-}|_\Omega$，它在内壁为零，也在外壁为零，且外法向与 $q_+[p]$ 相同。

充分性：给定上述 $v$，在 $\Omega$ 内用 $v$，在 $G_+$ 内用实际 $U_{D_+}$。两侧 Dirichlet 都为零，同一个 $\nu_+$ 的 Neumann 迹相同。$H^1$ 弱拼接中的界面项因两区域的边界方向相反而抵消，得到 $G_-$ 中的齐次 Helmholtz 解；在无穷远仍是同一个 $p$ 加出射场，在整个 $\Gamma_-$ 上为零。外域边值问题唯一性识别它为 $U_{D_-}$。

光滑分离壁保证壳本征函数的边界正则性；拼接后可在真实 $G_-$ 内用椭圆正则性升级。这个论证不假定 $W_j$ 或 $V$ 在全 $\mathbb R^3$ 中为 $H^2$。

精确 CB 条件下 $\Omega$ 也连通：每个壳内点在连通 $G_-$ 中有到无穷远的路径，其首次离开 $D_+$ 之前留在壳内；严格间隙使整个 $\Gamma_+$ 的内侧 collar 避开 $D_-$，而 $\Gamma_+$ 连通使此 collar 连通。证明等价关系不需靠删去“麻烦分量”成立。

$\mathcal E_\Omega$ 有限维，所以其外壁迹空间闭；这并不证明实际 $q_+[p]$ 不在其中。“距离为正”与非归属性之间的等价也不是新的正下界。

### 4.2 保留相位的完整源条件

取出射基本解
$$
\Phi_k(x)=\frac{e^{ik|x|}}{4\pi|x|},\qquad
(\Delta+k^2)\Phi_k=-\delta,
$$
并定义完整外壁单层势
$$
\mathcal S_+q(x)=\int_{\Gamma_+}\Phi_k(x-y)q(y)\,dS_y.
$$
实际源满足
$$
\mathcal S_+q_+[p]=p\quad\text{在整个 }D_+\text{ 中}.
\tag{4.2}
$$
由 $W_+-p=-\mathcal S_+q_+[p]$ 可核对正负号。反过来，若完整密度 $q\in H^{-1/2}(\Gamma_+)$ 满足 (4.2)，则单层势连续性、法向跳跃
$$
\partial_{\nu_+}^{ext}\mathcal S_+q-
\partial_{\nu_+}^{int}\mathcal S_+q=-q
$$
与出射外域唯一性识别 $q=q_+[p]$。

因此必须一直保留的复线性条件是
$$
\mathcal S_+\mathcal N_+v=p
\quad\text{在整个 }D_+.
\tag{4.3}
$$
在内共振处，只有边界上的 first-kind 方程不足以替代整个内部的 (4.3)。它明确保留单位入射系数和相位，是下节通量矩不可取代的条件。

主攻任务是为 (4.1) 或 (4.3) 找到一个新的普适分离机制。它不是由写下这两式自动完成的。

## 5. 一个具体候选：全阶 Green 通量与负前向原子

**本节包含待 Pharos 逐式复核的研究接口；没有提出已成立的普适原子排除定理。** 推导通量恒等式只是准备；真正的新桥是 第 5.4 节，尚未证明。

### 5.1 从有限符号测试到完整多项式泛函

对一个闭面 $\Gamma$，以有界侧外法向定义 Hermitian Green 通量
$$
\mathcal B_\Gamma(f,g)=\frac1{2i}
\int_\Gamma\left(\overline f\,\partial_\nu g
-g\,\partial_\nu\overline f\right)\,dS.
$$
取
$$
X_j=-\frac{i}{k}\partial_j,\qquad
\ell_v(P)=\mathcal B_{\Gamma_+}(v,P(X)v),
$$
其中 $v\in\mathcal E_\Omega$，在外壁从壳侧取所有有限阶迹。

为什么 $X_j$ 对此通量可作形式自伴操作：把 $\Gamma_+$ 向壳内移到平行闭面 $\Sigma$，使它具有完全位于真实壳流体内的双侧 collar。固定有限阶的导数仍满足 Helmholtz，Green 公式把通量移到 $\Sigma$。对 $\Sigma$ 作足够小平移，其扫过区域仍在 collar 内，Green 流无散，使闭面通量不变。因此
$$
\mathcal B_\Sigma(\partial_j f,g)+
\mathcal B_\Sigma(f,\partial_j g)=0.
$$
第一槽共轭线性将其变为
$$
\mathcal B_\Sigma(X_jf,g)=\mathcal B_\Sigma(f,X_jg).
$$
再将通量转回原外壁，得到对任意有限复多项式 $P,Q$
$$
\mathcal B_{\Gamma_+}(P(X)v,Q(X)v)
=\ell_v(\overline P Q),
\tag{5.1}
$$
$$
\ell_v((|\omega|^2-1)P)=0,\qquad \ell_v(1)=0.
\tag{5.2}
$$
$\overline P$ 指系数取共轭，球面变量 $\omega$ 为实。这里不需要解析壁或非共振，但也**没有**给出随阶数增长的统一估计。

### 5.2 固定单位平面波的精确谱型

如果 $v$ 的完整外壁 Cauchy 数据确实与 $U_{D_+}[p]$ 匹配，则弱拼接及正则性使每个固定有限阶 jet 匹配，可在真正外域把同一个通量移到无穷远。

统一 FF4，令 $c_k=k/(16\pi^2)$。对多项式 $P,Q$，散射—散射项为
$$
c_k\int_{\mathbb S^2}\overline{P(\omega)}Q(\omega)|F(\omega)|^2\,d\omega.
$$
入射—入射项为零。符号可由完整 Green 配对核查：
$$
\int_{S_R}\bigl(\overline p\,\partial_r[Q(X)s]
-Q(X)s\,\partial_r\overline p\bigr)\,dS=-Q(d)F(d).
$$
因此 $\mathcal B(p,s)=iF(d)/2$、$\mathcal B(s,p)=-i\overline{F(d)}/2$；带入任意复 $P,Q$ 后，两项交叉通量合计为
$$
-\operatorname{Im}F(d)\,\overline{P(d)}Q(d).
$$
取 $P=Q=1$ 并利用完整外壁零 Dirichlet，得 FF4 光学定理
$$
\operatorname{Im}F(d)=c_k\|F\|_2^2.
\tag{5.3}
$$
因此实际匹配时必有
$$
\boxed{\ell_v(f)=c_k\int_{\mathbb S^2}
[f(\omega)-f(d)]|F(\omega)|^2\,d\omega}
\tag{5.4}
$$
对所有球面多项式 $f$ 成立。

换言之，在**实际匹配情形**，泛函由有符号测度
$$
\boxed{\mu_F=c_k|F(\omega)|^2\,d\omega
-c_k\|F\|_2^2\delta_d}
\tag{5.5}
$$
表示。$F\ne0$：否则 Rellich 给 $s=0$，迫使处处非零的 $p$ 在完整障碍壁上为零。故前向点 $d$ 的原子严格为负；其余部分是非负解析密度。

常见 plane-annihilator 测试只是它的一部分：
$$
R(d)=0
\Longrightarrow
\ell_v(|R|^2)=c_k\int |R|^2|F|^2\ge0.
$$
完整公式还保留混合矩和前向归一化。它比逐个有限阶不等式记录更多，但仍未保留完整散射相位。

### 5.3 明确可计算的高阶检测序列

取
$$
P_N(\omega)=\left(\frac{1+d\cdot\omega}{2}\right)^N.
$$
在球面上 $0\le P_N\le1$，且逐点趋于 $\mathbf1_{\{d\}}$。实际匹配由支配收敛必满足
$$
\lim_{N\to\infty}\ell_v(P_N)
=-c_k\|F\|_2^2<0,
\tag{5.6}
$$
以及
$$
|\ell_v(P)|\le2c_k\|F\|_2^2
\|P\|_{C(\mathbb S^2)}.
\tag{5.7}
$$

取整个壳本征空间的一组实基并复化。每个有限 $N$ 对应一个 Hermitian 矩阵 $M_N$，使
$$
\ell_v(P_N)=c^*M_Nc.
$$
于是有一个非常具体的下一问题：**在完整物理相容条件下，对所有可能的复系数向量（保留其物理相容条件）控制整列 $M_N$，能否排除 (5.6)？** 有限维系数空间并不使无限阶检测自动变成有限问题。

### 5.4 首个未证箭头与允许的真正进展

尚未证明：

> 由两张完整连通零边界围成的任意合法壳，其整个本征空间中，不可能存在同时满足完整源条件 (4.3) 与前向负原子谱型 (5.4) 的场。

上述句子仍贴近目标本身。要产生增量，必须证明一条可独立检验、此前未知的限制，例如对全阶矩的统一控制、对真实物理系数的非平凡排除、或另一种完整复线性源范围分离。仅换成“no-atom”措辞不能算进展。

一个**更强、但完全未证且可能不成立**的中间猜测，是对只满足某些矩条件的任意壳本征场排除同样负原子。不得将这个强猜测写进假设或交给 verifier 作为已知事实；若它太强，应回到保留相位的 (4.3)。

必须主动审查以下风险：

1. $C^\infty$ 只保证每个有限阶量存在，不保证 $\ell_v$ 对球面 sup 范数有界，不保证它是有限阶分布，更不保证有限测度表示。
2. 只对 $R(d)=0$ 的平方项有正性，不能直接插入物理测度公式。增长、表示和点支撑分布项仍需处理。
3. 这些通量恒等式本身没有用到边界连通性。排除证明必须指出第二张完整零壁、单个完整内外壁和真实源条件在哪一行发挥作用。
4. 即使外壁解析且其实际场可作内侧局部 Cauchy 延拓，该延拓也已带有这个负前向原子。外壁正则性本身不能排除它；第二张完整零壁才是需要支付的新信息。
5. 通量矩丢失相位。一个非物理壳本征场可能满足相同强度层谱型，却不满足 (4.3)。这最多否定 moment-only 方法，不能否定一般 CB。
6. 不允许以验证几个 $N$、一个对称子空间或一组近根来替代所有阶、所有重数和任意几何。

### 5.5 旧多分支结果为什么没有直接否定这个具体攻点

C093 的中央壳为 $B\setminus\overline A$，但较大原障碍的完整边界是
$$
\partial(B\cup C)=\partial B\cup\partial C.
$$
从中央 $\partial B$ 的通量移到无穷远，必须保留共同远环面 $\partial C$ 的通量和源；不能直接把中央壳的 $\ell_v$ 等同于纯单平面波的 (5.5)。

因此旧多分支对象并不直接给出 第 5.4 节 的反例。它准确指出“完整外壁、外面没有被漏掉的共同材料”在这条策略中的必要位置。若把该项删掉，同样的误用会让错误证明覆盖旧多分支情况。

## 6. 横截分支应如何推进

从 C033 已有的有限闭圈、固定有理角和有限边界阶出发，寻找真正新增的完整复 Cauchy 相容性。较有意义的切口是：局部零 sheet 的数据沿闭圈传输后，能否同时与两原壁其余部分、所有隐藏流体和无穷远的固定平面波相容。

这是研究问题，不是现成的反射定理。对一般曲面，不可未经证明镜像延拓；对 $C^\infty$ 壁，不可把解析 Cauchy 定理无条件套用；对闭圈，不可先假定高阶传输由有限阶 monodromy 决定。即使某局部形式被排除，也要说明是否覆盖全部法向消失阶数及所有有理角。

有价值的局部成果可以是：一个此前未覆盖的 X 子类被严格排除，或一个必要的完整数据关系得到证明且不只是 Green 恒等式。它必须保留一般 X 的 OPEN 状态。人工填充 pocket、取交并或丢掉边缘源来套严格嵌套定理，不构成合法桥。

## 7. 文献使用的量词检查

本次核对了少量原始来源，目的是避免误用，不是穷尽世界文献：

- [Kress 的 inverse obstacle scattering 教程](https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf)：其中关于多入射与尺寸受限单入射的讨论可辅助核对经典基线；不能用较早教程断言截至今天的完整研究状态。
- [Liimatainen–Lin–Ola，arXiv:2610.12206v1，2026-10-08](https://arxiv.org/html/2610.12206v1)：Theorem 1.2 和 Remark 1.4 的入射边界数据可以依赖于待比较的两组配置；问题在二维有界域。它不提供本题预固定三维单位平面波结论。这里只核对量词与对象，没有重审该文完整证明。
- [Ikehata，arXiv:1912.05139](https://arxiv.org/abs/1912.05139)：正 supersolution 路线提供带附加条件的单测量唯一性方向；摘要不足以支持一般 CB。实际引用其定理时必须获取指定版本全文与完整假设。

任何新论文若用 “single measurement” 命名，先写出量词顺序：是预先固定的这个 $p$，还是对每对障碍另选 $f$；是单个波数，还是区间；是完整固定物理响应，还是额外可控边界数据。不得只凭标题作涵盖判断。

## 8. Pharos 适配中的关键决策

官方参考版本为 [aa0b72e4](https://github.com/frenzymath/Pharos/commit/aa0b72e4a7211311a3156ef7d993cd3be9f57445)。[发布说明](https://frenzymath.com/news/pharos-preview/)介绍 main、workers、helpers、stateless verifier 和 fact graph；本包还核对相应角色契约、CLI 与事实写入源码。

| 决策 | 原因与执行结果 |
|---|---|
| 将 UNIQUENESS_ONLY 写入持久指导、ROUTES 和每个 TASK | worker 完成任务后仍可能继续主问题；仅一次聊天中的偏好不足以约束后续轮次 |
| ops 先固定 PROBLEM、sources，再启动项目 main | main/worker 有项目范围；不能假定它们可扫描旧项目或自动继承旧 Goal |
| 两条互补数学路线，加按需非作者审查 | N/X 都需覆盖，且源谱与横截全局相容使用不同机制 |
| 实际 fact_submit + fact_get 回读，递归检查前件 | 接受响应可能写入失败；事实图写入不替代前件适用性与完整性检查 |
| 区分文本验收、非作者审查、形式化、专家终审和 canonical | Pharos verifier 是文本模型审查；fact ID 不是形式化证书 |
| 显式阶段截止、单个在途提交与实际停止回读 | Pharos 没有本包所设的原生全局预算门；worker stop 和 Goal paused 都不足以证明 main 与外部任务已停止 |

这些是对实际工作流的适配及本项目规程，不宣称 Pharos 内置 Git 分支隔离、两审 quorum、Lean 流水线或 `pharos goal/main stop` 命令。

## 9. 本轮阅读边界与建议验收

本轮做了定向承重阅读，并行分工后由主协调器核对关键结论与接口：

- 完整阅读最新 T038 修订证明、纠错与原实例文件、两份重审、决策与 handoff；对旧错误版本作范围比较。
- 完整阅读 C044 的陈述/证明及 C033 完整前件，C096 拓扑与 port 证明，T030 完整证明和关键 priors/hidden/kink 文件。
- C093–C095 读取结果、审查账本、专家导读、显式勘误和修正版 Modules II–V；没有重做约 188 kB 的 Module I 全部分析逆与区间证书。
- 对 C120 使用声明与相关通量接口的定向阅读，没有独立重验全部椭球/特殊壳证明；对 T036 按其明确族范围阅读。
- Pharos 阅读官方操作文档、三角色契约、相关 skills 和实际 CLI/提交/事实图/启停源码；用户本地安装仍需现场核对。

没有穷尽所有 133 轮的每个文件，没有重跑历史数值证书，没有调用用户本地 fresh/Lean，没有新一般 CB 证明。`SOURCE_MAP.json` 区分“远端字节已回读”“全文/定向阅读”和“只是定位链接”，不能从哈希匹配推断数学正确。

下一轮应以新消除的数学困难衡量成功。最好结果是两分支闭合的一般 CB 证明；有范围准确、完整可复用的新引理也有价值。若只是复现本文件接口、得到条件恒等式或发现候选路线太强，应清楚记为 CHECKPOINT，并给出唯一最先未证箭头。

## 10. 关键固定来源

以下均固定在同一研究 commit，完整清单与字节哈希见 `SOURCE_MAP.json`：

- [T038 修订证明](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/PROOF.md)
- [T038 转向说明](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/UNIQUENESS_HANDOFF.md)
- [C044 陈述](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/S.md) · [C044 完整推导](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/N.md)
- [C096 证明](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/PROOF.md)
- [T030 完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md)
- [C088 完整迹系统](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C088_R2_PROOF.md)
- [隐藏流体共振缺陷](https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/priors/C088_HIDDEN_DEFECT.md)
