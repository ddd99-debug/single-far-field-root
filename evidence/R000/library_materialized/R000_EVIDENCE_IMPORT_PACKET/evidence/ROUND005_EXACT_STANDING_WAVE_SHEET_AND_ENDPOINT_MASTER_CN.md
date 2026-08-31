# ROUND005：精确驻波结点流形、壳层谱分裂与平面波端点障碍

> **输入**：`ROUND004_PRINCIPAL_LADDER_ANGULAR_INFINITY_MASTER_CN.md`  
> **输入 SHA-256**：`2ede6961b5b1fe591bfea9ddb3eb9d1eec918be9e19b97e83cfc057f8587dbc9`  
> **审计日期**：2026-08-16  
> **终极裁决**：C——本轮严格构造了完整热核 Herglotz 入射的局部双障碍物反例族，但没有得到 \(s=1\) 真实平面波反例，也没有证明一般 \(C^\infty\) 单远场唯一性。

---

## 1. EXECUTIVE VERDICT

本轮的战略修正确实成立。对每个充分小的 \(s>0\)，完整球面热核 Herglotz
入射存在一个显式、固定相位实值的 time-reversal completion；其在球壳种子
\((x_*,x_*+2\pi)\) 附近有两张简单、严格嵌套的实解析零面。把两张零面分别
作为声软障碍物边界，得到**同一完整复值散射场**，从而得到同一远场。

本轮可晋升结果为：

1. **`EXACT_STANDING_WAVE_SHEET_PROVED`**；
2. **`LOCAL_HEAT_BRANCH_PROVED`**；
3. **`STANDING_WAVE_ENDPOINT_BLOWUP_PROVED`**；
4. **`STANDING_WAVE_ENDPOINT_COMPACTNESS_REFUTED`**，其精确含义是第 8.4
   节的条件紧性否定；
5. **`SIMPLE_SHELL_CLASSIFICATION_PROVED`**；
6. **`N3_SPECTRAL_SPLITTING_CERTIFIED`**；
7. **`LOCAL_STANDING_SHEET_CLASSIFIED`**，仅指四条 \(n=3\) 共振曲线之外的
   球壳邻域。

题面 Phase 1 有一条必须先修复的相位错误。若
\(a_{\rm in},a_{\rm out}\) 是**未旋转**总场的球谐 incoming/outgoing 系数，
则
\[
e^{i\vartheta}u\in\mathbb R
\quad\Longleftrightarrow\quad
a_{\rm out}=e^{-2i\vartheta}C a_{\rm in},
\tag{1.1}
\]
而不是无相位的 \(a_{\rm out}=Ca_{\rm in}\)。后一个等式只对已旋转系数
\(A_{\rm in/out}=e^{i\vartheta}a_{\rm in/out}\) 成立。该修复不破坏轴对称
显式构造。

八阶计算现只承担一致性检验。320-bit Arb 递推验证了精确内零图至
\(s^8\)，其中
\[
[R_--x]_{sP_1}=\frac3x,
\quad [R_--x]_{s^2P_2}=\frac{6(x^2-1)}{x^3},
\quad [R_--x]_{s^3P_3}
=\frac{18(3x^4-7x^2+6)}{5x^5}.
\tag{1.2}
\]
最后一项等于 \(67.542945104697\ldots\)，正是 ROUND004 固定 gauge 中吸收
五阶纯热残差的首个 \(P_3\) 振幅。

壳层谱方面，驻波本身给出恒等特征支 \(\lambda_{\rm sw}\equiv1\)。原来
\(H_3\) 的七维块一阶分裂为零，二阶按 \(|m|\) 分成四个互异分支：
\[
\lambda_{3,m}(s,\vartheta)
=1+c_\vartheta(\vartheta-x_*)+d_{|m|}s^2
+O((\vartheta-x_*)^2+s|\vartheta-x_*|+s^3),
\tag{1.3}
\]
其中 \(c_\vartheta<0\)，且四个 \(d_j<0\) 严格互异。因而只有四条解析曲线
\(\vartheta=\vartheta_j(s)\) 保留额外壳层共振；其外 \(1\) 为简单特征值，
所以所有局部同远场对都属于显式驻波 sheet。

本轮没有解决四条共振曲线上的 transverse complex branch。额外壳层
特征函数并不自动具有与给定 Herglotz 入射相容的 exterior incoming
coefficient。第一科学未证箭头因此已从 principal-comb 改为一个
**重心化的线性 radiation-lift range 条件**：额外壳层特征函数是否来自
保持指定 incoming 波的 outgoing shape derivative。

```mermaid
flowchart LR
    A[热核 Herglotz 系数] --> B[antiunitary time reversal]
    B --> C[固定相位实驻波 V]
    C --> D[两张简单解析零面]
    D --> E[两个严格嵌套声软障碍物]
    E --> F[完整散射场及远场严格相同]
    F --> G{s 上升到 1}
    G -->|standing sheet| H[多极系数/球面范数爆破]
    D --> I[有界壳层谱]
    I --> J[H3 二阶分成四条曲线]
    J -->|曲线外| K[简单壳层分类完成]
    J -->|曲线上| L[固定 incoming 的横向延拓未证]
```

| 状态 | 本轮裁决 |
|---|---:|
| `EXACT_STANDING_WAVE_SHEET_PROVED` | **YES** |
| `LOCAL_HEAT_BRANCH_PROVED` | **YES** |
| `STANDING_WAVE_ENDPOINT_BLOWUP_PROVED` | **YES** |
| `STANDING_WAVE_ENDPOINT_COMPACTNESS_REFUTED` | **YES，条件量词见 8.4** |
| `SIMPLE_SHELL_CLASSIFICATION_PROVED` | **YES** |
| `N3_SPECTRAL_SPLITTING_CERTIFIED` | **YES** |
| `LOCAL_STANDING_SHEET_CLASSIFIED` | **YES，四条曲线外** |
| `TRANSVERSE_COMPLEX_BRANCH_PROVED/REFUTED` | **NO / NO** |
| `TERMINAL_COUNTEREXAMPLE/UNIQUENESS` | **NO / NO** |

---

## 2. ROUND004 RED-EDGE CORRECTION

### 2.1 六项冻结输入的独立抽查

| ROUND004 输入 | 审计 | 本轮使用方式 |
|---|---:|---|
| \(\deg_{\rm ang}h_{a,b,c}\le a+3b\) | 通过 | 精确 sheet 的第 \(q\) 阶确只含有限模 |
| 固定阶 formal \(Q\) 递推 | 通过 | 仅作精确 Taylor 系数的坐标核验 |
| \(c_{03}^{\rm formal}=0\) | 通过 | 现在由完整驻波 sheet 作全阶解释 |
| \(c_{30}>0,c_{12}>0,\Delta<0\) | 320-bit 重跑通过 | 不再用于证明局部分支存在 |
| \(p_3<0,C_3>0,\Gamma_{3,M}\) two-factorial | 通过 | 仅保留给横向重心化方程 |
| 通道公式的 \(i^{b-a}\) 修复 | 通过 | 第 3.3 节与其一致 |

单梳树增长仍不等于同阶全部 diagrams 合并后的增长；
\(A=\tau=0\) 截面的 \(s^5P_3\ne0\) 也从未排除非零
\(A(s),\tau(s)\)。本轮精确 sheet 直接关闭局部存在性，因此“总多指标阶
4 至 8”不再是第一科学红边。

### 2.2 本轮输入任务的第一条假等式

题面把“固定相位后实值”与未旋转系数关系
\(a_{\rm out}=Ca_{\rm in}\) 混在一起。正确式是 (1.1)。证明见第 3.3 节。
这是本轮任务书中的 first false equation；其余显式轴对称等式在相位修复后成立。

---

## 3. ANTIUNITARY CONVENTION COMPILER

缩放 \(k=1\)，固定轴 \(d=e_3\)，令
\[
T_n=\frac{n(n+1)}2,
\qquad c_n(s)=(2n+1)i^ns^{T_n},
\tag{3.1}
\]
\[
v_s(r,\mu)=\sum_{n\ge0}c_n(s)j_n(r)P_n(\mu),
\qquad \mu=\omega\cdot d.
\tag{3.2}
\]
由加法定理和 Funk--Hecke，(3.2) 正是密度
\[
g_s(\theta,d)=\frac1{4\pi}\sum_{n\ge0}(2n+1)s^{T_n}
P_n(\theta\cdot d)
\tag{3.3}
\]
的 Herglotz 波；这里 \(4\pi\) 与 \(i^n\) 均已包含在 \(3.1\)。

### 3.1 逐模 time-reversal 恒等式

令 \(z_n=e^{i\vartheta}c_n=a_n+ib_n\)，并定义
\[
V_{s,\vartheta}(r,\mu)
=\sum_{n\ge0}\{a_nj_n(r)+b_ny_n(r)\}P_n(\mu).
\tag{3.4}
\]
所有系数及 \(j_n,y_n,P_n\) 在实变量上均为实数，故 \(V\) 实值且
\((\Delta+1)V=0\)（在 \(r>0\)）。又 \(h_n^{(1)}=j_n+iy_n\)，所以逐模
\[
\begin{aligned}
e^{-i\vartheta}(a_nj_n+b_ny_n)
&=c_nj_n-i e^{-i\vartheta}b_nh_n^{(1)}.
\end{aligned}
\tag{3.5}
\]
因此
\[
\boxed{
u_{s,\vartheta}:=e^{-i\vartheta}V_{s,\vartheta}
=v_s+u^s_{s,\vartheta},
\quad
u^s_{s,\vartheta}
=-i e^{-i\vartheta}\sum_{n\ge0}
\Im(e^{i\vartheta}c_n)h_n^{(1)}P_n.}
\tag{3.6}
\]
第 4 节证明级数为经典 outgoing 场，因此 (3.6) 不是形式恒等式。

### 3.2 \(s=0\) 的相位与符号

\(c_0=1\)，而 \(j_0(r)=\sin r/r,\ y_0(r)=-\cos r/r\)。故
\[
V_{0,\vartheta}(r)
=\cos\vartheta\,j_0(r)+\sin\vartheta\,y_0(r)
=\frac{\sin(r-\vartheta)}r.
\tag{3.7}
\]
这同时固定了题面可能出现的 \(d\leftrightarrow-d\) 歧义：在方向振幅中，
Herglotz incoming 项取 \(g(-\omega)\)；在 \(h_n^{(2)}\) 的球谐系数中，
该 antipodal 因子已经包含在 \((-1)^n\) 内，(3.1) 无须再换 \(d\)。

### 3.3 完整球谐 antiunitary

取标准正规化球谐，
\(\overline{Y_n^m}=(-1)^mY_n^{-m}\)，定义
\[
(Ca)_{n,m}=(-1)^m\overline{a_{n,-m}}.
\tag{3.8}
\]
\(C\) 是共轭线性等距 involution。若
\[
u=\sum_{n,m}\big(a^{\rm in}_{n,m}h_n^{(2)}
+a^{\rm out}_{n,m}h_n^{(1)}\big)Y_n^m,
\tag{3.9}
\]
则在实 \(r\) 上
\(\overline{h_n^{(2)}}=h_n^{(1)}\)，逐系数比较给
\[
u\in\mathbb R
\iff a^{\rm out}=Ca^{\rm in}.
\tag{3.10}
\]
把 (3.10) 用于 \(e^{i\vartheta}u\) 即得 (1.1)。轴对称时 \(m=0\)，
总 incoming 系数为 \(c_n/2\)，总 outgoing 系数为
\[
\frac{c_n}{2}-ie^{-i\vartheta}\Im(e^{i\vartheta}c_n)
=\frac12e^{-2i\vartheta}\overline{c_n},
\tag{3.11}
\]
与 \(1.1\) 完全一致。

本文采用第一槽线性内积；\(C\) 的定义不依赖该选择，而在写
\(\langle Ca,Cb\rangle\) 时必须相应共轭次序。

---

## 4. ULTRAANALYTIC CONVERGENCE THEOREM

### 4.1 系数空间与多极尾界

对 \(r_0>0\)，定义
\[
\mathcal U_{r_0}:=\left\{a:
\sum_{n,m}(1+n)^N|a_{n,m}|(2n-1)!!r_0^{-n-1}<\infty
\ \forall N\ge0\right\}.
\tag{4.1}
\]

**定理 4.1。** 若 \(a\in\mathcal U_{r_0}\)，则
\(\sum_{n,m}a_{n,m}h_n^{(1)}(r)Y_n^m(\omega)\) 在 \(r\ge r_0\) 连同任意
径向、角向导数绝对且在整个 \(r\ge r_0\) 上一致收敛，定义实解析 Helmholtz 解和经典
Sommerfeld outgoing 场。

**证明。** 球 Hankel 的终止有限式给
\[
h_n^{(1)}(r)=(-i)^{n+1}\frac{e^{ir}}r
\sum_{q=0}^n\frac{i^q(n+q)!}{q!(n-q)!(2r)^q}.
\tag{4.2}
\]
对固定 \(r_0>0\)，逐项径向微分并把有限个 \(n<2r_0+2p\) 吸收到常数，得
\[
\sup_{r\ge r_0}(1+r)|\partial_r^p h_n^{(1)}(r)|
\le C_{p,r_0}(1+n)^{2p+2}(2n-1)!!r_0^{-n-1}.
\tag{4.3}
\]
球谐椭圆估计给
\[
\|\nabla_{\mathbb S^2}^qY_n^m\|_{L^\infty}
\le C_q(1+n)^{q+1}.
\tag{4.4}
\]
用 \(4.1\) 中任意大的 \(N\) 支付 \(4.3\)--\(4.4\) 的多项式，Weierstrass
判别法给全部导数的一致收敛。每个部分和满足 Helmholtz 方程；局部
\(C^2\) 收敛允许逐项取方程。由 \(4.2\)，部分和及其尾均满足一致的
Sommerfeld 估计，再令截断趋于无穷即得经典 radiation condition。解析性
可由局部椭圆解析正则性，或由全部导数的 Cauchy majorant 得到。证毕。

### 4.2 热核属于所有 \(\mathcal U_{r_0}\)

轴对称 time-reversal 系数仅差正规化球谐的多项式因子，且
\(|\Im(e^{i\vartheta}i^n)|\le1\)。令 \(\sigma=|\log s|>0\)，则
\[
\begin{aligned}
\log\big[s^{T_n}(2n-1)!!r_0^{-n}\big]
&\le-\frac{\sigma}{2}n^2+n\log n+C_{r_0}n.
\end{aligned}
\tag{4.5}
\]
右端为负二次主项，故对每个固定 \(s<1,r_0>0\) 和所有 \(N\)，\(4.1\)
收敛。这证明 \(3.6\) 在任意 \(r\ge r_0>0\) 上为经典场。

### 4.3 参数解析性

令 \(\mathscr A_{r_0}\) 以 (4.3)--(4.4) 的全部半范数赋拓扑。对任意
\(s_0<1\)，在 \(|s|\le s_0\) 上 \(4.5\) 的负二次常数一致；对参数逐次
微分只产生 \(T_n^q\) 和三角函数的多项式因子。因此 \(3.4\) 可逐项微分，
\[
(s,\vartheta)\longmapsto V_{s,\vartheta}\in\mathscr A_{r_0}
\tag{4.6}
\]
为实解析映射。这里“实解析”有明确复化：把
\(\cos\vartheta,\sin\vartheta,s^{T_n}\) 作为全纯函数；并没有把
\(\Re z_n\) 错当成复全纯运算。

球 Bessel/Hankel 的定义、终止有限式和大阶公式可与
[NIST DLMF §§10.47, 10.49, 10.51, 10.57](https://dlmf.nist.gov/10.49)
核对。

---

## 5. EXACT STANDING-WAVE NODAL SHEET

令 \(x=x_*\in(0,1)\) 为 ROUND004 已认证的 \(Q_3(x)=0\) 唯一根，
\(y=x+2\pi\)。由 (3.7)，
\[
V_{0,x}(x)=V_{0,x}(y)=0,
\qquad \partial_rV_{0,x}(x)=\frac1x,
\quad \partial_rV_{0,x}(y)=\frac1y.
\tag{5.1}
\]

**定理 5.1（两张精确结点图）。** 存在
\(s_0,\delta>0\)，使对实 \(|s|<s_0,\ |\vartheta-x|<\delta\)，存在唯一
实解析函数
\[
R_\pm(s,\vartheta,\omega),
\qquad R_-(0,\vartheta)=\vartheta,
\quad R_+(0,\vartheta)=\vartheta+2\pi,
\tag{5.2}
\]
满足
\[
V_{s,\vartheta}(R_\pm(s,\vartheta,\omega),\omega)=0.
\tag{5.3}
\]
缩小 \(s_0,\delta\) 后，
\[
0<R_-<R_+,
\qquad \inf_\omega(R_+-R_-)\ge\pi,
\tag{5.4}
\]
且两曲面是无自交的实解析轴对称星形球面，外部连通。

**证明。** 第 4.3 节给出参数到解析函数空间的实解析映射；\(5.1\) 给出
一致非零的径向导数。参数化解析隐函数定理分别在两个互不相交的闭管状
邻域中给唯一图 (5.2)--(5.3)。在较小邻域中
\(\|R_--\vartheta\|_{C^1}+\|R_+-(\vartheta+2\pi)\|_{C^1}<\pi/2\)，
从而得到 (5.4)、正半径、嵌入性和星形性。星形球面的外部径向连通。
中间存在其他零面既不改变两张指定图的唯一性，也不影响后续障碍物定义。
证毕。

定义
\[
D_\pm(s,\vartheta)=\{r\omega:0\le r<R_\pm(s,\vartheta,\omega)\}.
\tag{5.5}
\]
则 \(D_-\Subset D_+\)，且二者均为有界实解析声软障碍物。

---

## 6. EXACT FAR-FIELD EQUALITY

由 (3.6)、定理 4.1 和 (5.3)，同一个 \(u_{s,\vartheta}\) 满足
\[
(\Delta+1)u=0,
\quad u=v_s+u^s,
\quad u|_{\partial D_-}=u|_{\partial D_+}=0,
\quad u^s\text{ outgoing}.
\tag{6.1}
\]
分别在 \(X_{D_-}\) 和 \(X_{D_+}\) 应用声软直接散射唯一性，得到
\[
u_{D_-}=u_{s,\vartheta}=u_{D_+}
\quad\text{在各自外域内},
\tag{6.2}
\]
且散射部分在公共外域甚至由同一条多极级数给出。因此
\[
\boxed{
u_{D_-}^{\infty}(\widehat x;g_s)
=u_{D_+}^{\infty}(\widehat x;g_s)
\quad\forall\widehat x\in\mathbb S^2.}
\tag{6.3}
\]
这证明 `EXACT_STANDING_WAVE_SHEET_PROVED` 与
`LOCAL_HEAT_BRANCH_PROVED`。它是完整复值 Herglotz 单入射反例，不是
\(g=\delta_d\) 的真实平面波反例。

散射唯一性、Herglotz 波及 far-field 归一化的标准背景可参见
[Colton--Kress, *Inverse Acoustic and Electromagnetic Scattering Theory*,
4th ed.](https://link.springer.com/book/10.1007/978-3-030-30351-8)。本轮构造与
Salo--Shahgholian 的 penetrable non-scattering 自由边界问题相关但不同：
后者研究介质的 non-scattering incident waves，而这里是两个 sound-soft
零面共享同一非零散射场；参见
[Free boundary methods and non-scattering phenomena](https://arxiv.org/abs/2106.15154)。

---

## 7. FORMAL-GAUGE MATCH THROUGH ORDER 8

本节只验证精确 sheet 的 Taylor jet；第 5--6 节已经独立证明实际分支存在。
固定 \(\vartheta=x\)，写
\[
R_-(s,x,\mu)-x=\sum_{q=1}^8s^qr_q(\mu)+O(s^9),
\qquad r_q=\sum_{n=0}^q r_{q,n}P_n(\mu).
\tag{7.1}
\]
代入 \(V_{s,x}(x+\sum s^qr_q,\mu)=0\)。因
\(\partial_rV_{0,x}(x)=1/x\)，第 \(q\) 阶递推是
\[
r_q=-x\,[s^q]V_{s,x}
\left(x+\sum_{j<q}s^jr_j,\mu\right).
\tag{7.2}
\]
每阶只含有限个 Legendre--Gaunt 乘积；至 \(q=8\) 的直接热模只有
\(n=1,2,3\)，其首次阶分别为 \(1,3,6\)。

### 7.1 首三项的解析核验

在任意零点半径 \(a=x+2\ell\pi\)，令
\(F_1(r)=3[-\sin x\,j_1(r)+\cos x\,y_1(r)]\)。则
\[
F_1(a)=-\frac3{a^2},
\qquad F_1'(a)=\frac{3(2-a^2)}{a^3}.
\tag{7.3}
\]
隐函数链式公式给
\[
r_1=\frac3xP_1,
\qquad
r_2=\frac{3(x^2-1)}{x^3}P_0
+\frac{6(x^2-1)}{x^3}P_2.
\tag{7.4}
\]
第三阶 \(P_3\) 系数为
\[
\boxed{r_{3,3}=
\frac{18(3x^4-7x^2+6)}{5x^5}
=67.5429451046977758066\ldots .}
\tag{7.5}
\]
所以
\([h_1]_{P_1}=3/x\) 与
\([h_2]_{P_2}=6(x^2-1)/x^3\) 精确重现 ROUND004。

### 7.2 八阶 320-bit ball 表

以下为 Arb 中点；每个列出的区间都不含零，最大半径小于
\(4\times10^{-65}\)。未列模由精确角动量/有理多项式递推为零。

| \(q\) | 非零 \(r_{q,n}\)（格式 \(n:\mathrm{coefficient}\)） |
|---:|---|
| 1 | (1:4.256498257764308) |
| 2 | (0:-4.312200410654669; 2:-8.624400821309339) |
| 3 | (1:101.3144176570467; 2:-21.28249128882154; 3:67.54294510469778) |
| 4 | (0:-416.5868565680287; 1:120.1845899694271; 2:-1190.248161622939; 3:180.2768849541407; 4:-476.0992646491757) |
| 5 | (0:-683.3766787592508; 1:12699.26216907666; 2:-2684.694095125628; 3:13169.60521237579; 4:-1757.254316809502; 5:3762.744346393083) |
| 6 | (0:-64273.99313610142; 1:30939.26172062835; 2:-213797.5419417405; 3:41871.45941973595; 4:-140326.0285834799; 5:17188.47873368241; 6:-31048.83135386069) |
| 7 | (0:-186850.0783311516; 1:2380416.874905637; 2:-698573.1478058397; 3:3029621.477152629; 4:-574717.0778361938; 5:1469068.817096432; 6:-169863.7075737742; 7:264741.5328483332) |
| 8 | (0:-13040028.62230702; 1:8599017.781422938; 2:-47418285.89929826; 3:12439667.39402657; 4:-39447823.60085480; 5:7333598.500719403; 6:-15217669.56502734; 7:1686863.487648895; 8:-2310225.247424374) |

按题面坐标定义
\[
\tau_{\rm sw}(s)=[R_-(s,x)-x]_{P_0},
\qquad
A_{\rm sw}(s)=[R_-(s,x)-x]_{P_3},
\tag{7.6}
\]
故
\[
\tau_{\rm sw}(s)=-4.312200410654669\,s^2+O(s^4),
\qquad
A_{\rm sw}(s)=67.54294510469778\,s^3+O(s^4).
\tag{7.7}
\]

### 7.3 \(c_{03}=0\) 与五阶残差的解释

\(c_{03}^{\rm formal}=0\) 是**约化 \(P_3\) 兼容残差**的三阶系数为零，
不表示精确零图的核坐标 \(A_{\rm sw}\) 必须为零。因为
\(DJ[P_3]=0\)，\(7.5\) 的 \(s^3P_3\) 可以出现而不改变三阶兼容条件。

ROUND004 的 \(A=\tau=0\) 截面在五阶出现非零 \(P_3\) 残差；精确 sheet
则同时带有 \(7.7\) 的 \(A_{\rm sw},\tau_{\rm sw}\) 及其高阶 \(Q\) 分量。
把这些项代回完整而非截断的 Schur jet 后，五阶残差恒等消失。更精确地，
对任意邻近共同基准半径 \(\rho\)，standing identity 在三阶写成
\[
r_{03}(\rho)+\ell_3(\rho)A_3(\rho)=0.
\tag{7.8}
\]
在 \(\rho=x\) 有 \(r_{03}=\ell_3=0\)；微分 (7.8) 得
\[
r_{03}'(x)+\ell_3'(x)A_3(x)=0,
\tag{7.9}
\]
所以代入 \(\tau_2s^2\) 后，所有 \(\tau_2s^5P_3\) diagrams（包括
\(c_\tau\tau A\)）成组消去。余下固定-\(x\) 恒等式为
\[
[s^5P_3]J|_{A=\tau=0}+c_{12}A_3^{\rm sw}=0.
\tag{7.10}
\]
ROUND004 的两个 Arb balls 的商为
\[
-\frac{-0.9920962470301344247\ldots}
{0.01468837708353246981\ldots}
=67.54294510469777581\ldots,
\tag{7.11}
\]
与 \(7.5\) 严格相容。第 15 节代码还直接检验原始结点等式至八阶。

---

## 8. PLANE-WAVE ENDPOINT BLOW-UP

### 8.1 至少一个无穷同余类不消失

散射多极系数为
\[
b_n(s,\vartheta)=-ie^{-i\vartheta}(2n+1)s^{T_n}
\Im(e^{i\vartheta}i^n).
\tag{8.1}
\]
四个余类上的绝对值循环为
\(|\sin\vartheta|,|\cos\vartheta|,|\sin\vartheta|,|\cos\vartheta|\)。
因此至少两个无穷余类满足
\[
|\Im(e^{i\vartheta}i^n)|\ge2^{-1/2}.
\tag{8.2}
\]
该结论对变化的 \(\vartheta\) 也可按相邻两类作一致下界。

### 8.2 多极系数证明

利用
\(\|P_n\|_{L^2(\mathbb S^2)}^2=4\pi/(2n+1)\)，正交性给
\[
\|u^s_{s,\vartheta}(R,\cdot)\|_2^2
=4\pi\sum_{n\ge0}(2n+1)s^{2T_n}
|\Im(e^{i\vartheta}i^n)|^2|h_n^{(1)}(R)|^2.
\tag{8.3}
\]
对固定 \(R>0\)，
\[
|h_n^{(1)}(R)|\sim(2n-1)!!R^{-n-1}.
\tag{8.4}
\]
\(8.2\)--\(8.4\) 和单调收敛/Fatou 给
\[
\boxed{
\lim_{s\uparrow1}
\|u^s_{s,\vartheta}(R,\cdot)\|_{L^2(\mathbb S^2)}=\infty.}
\tag{8.5}
\]
下界可在 \(\vartheta\) 上一致取得。\(s=1\) 时球谐系数沿无穷子列按双阶乘
增长，而球面分布的球谐系数至多多项式增长，所以该 outgoing 级数连
\(\mathcal D'(\mathbb S^2)\) 意义也不存在。

### 8.3 无穷远振荡证明

假设存在某有界障碍物外的经典 outgoing \(w\)，使
\(e^{i\vartheta}(e^{id\cdot x}+w(x))\) 在一个无界外域实值。沿
\(x=td,\ t\to\infty\)，经典 radiation asymptotic 给
\(w(td)=O(t^{-1})\)，故
\[
0=\Im\{e^{i\vartheta}(e^{it}+w(td))\}
=\sin(t+\vartheta)+O(t^{-1}),
\tag{8.6}
\]
这不可能对所有充分大的 \(t\) 成立。该证明与多极展开独立，并直接排除
真实平面波的固定相位实 completion。

### 8.4 条件紧性否定

设 \(s_j\uparrow1\)，且某条 standing sheet continuation 的
\(D_\pm(s_j,\vartheta_j)\) 满足：

1. 包含于同一球并有统一 \(C^{2,\alpha}\) 图界；
2. 外部几何属于一个紧的 admissible 类；
3. \(\operatorname{dist}(\partial D_-,\partial D_+)\ge c_0>0\)。

取子列使障碍物与 \(\vartheta_j\) 收敛。由于
\(v_{s_j}\to e^{id\cdot x}\) 于 \(C^\infty_{\rm loc}\)，外部 Dirichlet
散射解对该紧 \(C^{2,\alpha}\) 类连续；否则归一化反证、局部紧性和外部
唯一性会产生非零齐次 outgoing 极限。故在包围所有障碍物的固定球面上
\(u^s_j\) 应一致有界并收敛到真实平面波的散射场，这与 \(8.5\) 矛盾。

因此 continuation 若试图到达 \(s=1\)，至少发生以下之一：曲面碰撞、
\(C^{2,\alpha}\) 紧性丧失、直径逃逸、解析条带塌缩、场范数爆破或分支提前
终止。这证明两个 endpoint 标签；它**不**排除非驻波 transverse branch
用另一种奇异机制到达 \(s=1\)。

这里用到的“在统一 admissible 类中，直接散射解随形状与边界数据连续”可由
层势拉回固定边界后证明；更强的实解析依赖可参见
[Dalla Riva--Luzzini--Musolino, *Multi-parameter analysis of the obstacle scattering problem*, Inverse Problems 38 (2022)](https://doi.org/10.1088/1361-6420/ac5eea)。

---

## 9. SIMPLE SHELL CLASSIFICATION

设 \(D_-\Subset D_+\)，
\(\Omega=D_+\setminus\overline{D_-}\)，同一入射的共同总场记为 \(u\)，并假设
\[
\dim_{\mathbb C}\ker(-\Delta_\Omega^D-1)=1.
\tag{9.1}
\]
\(u|_\Omega\ne0\)，否则 UCP 会迫使总场在整个外域为零。由于 Dirichlet
Laplacian 为实算子，\(\overline u\) 也在 (9.1) 的核中，故
\(\overline u=\gamma u,\ |\gamma|=1\)。取
\(e^{2i\vartheta}=\gamma\)，则
\[
V=e^{i\vartheta}u\in\mathbb R\quad\text{于 }\Omega.
\tag{9.2}
\]
\(\Im V\) 在连通 \(X_{D_-}\) 中解实 Helmholtz 方程并在开集 \(\Omega\)
为零；UCP 给
\[
V\in\mathbb R\quad\text{于整个 }X_{D_-}.
\tag{9.3}
\]

给定 Herglotz 入射固定了总场的 incoming coefficients。由 (1.1)，
outgoing coefficients 唯一为 antiunitary completion；对热核入射，这正是
第 3 节的 \(V_{s,\vartheta}\)。若两边界位于两张简单参考零面的小管状邻域，
解析 nodal IFT 的唯一性迫使
\[
\partial D_-=\{r=R_-(s,\vartheta,\omega)\},
\quad
\partial D_+=\{r=R_+(s,\vartheta,\omega)\}.
\tag{9.4}
\]

故简单壳层局部同远场对全部属于 standing-wave sheet。特别地，任何真正
非驻波局部分支必须满足壳层特征值重数至少二。这是
`SIMPLE_SHELL_CLASSIFICATION_PROVED`；量词是严格嵌套、固定入射和简单
壳层谱，不是一般容量外包络的逆命题。

---

## 10. \(n=3\) SPECTRAL SPLITTING

### 10.1 解析谱框架与一阶消失

把 \(\Omega^{\rm sw}_{s,\vartheta}\) 解析拉回固定球壳。Dirichlet 二次型构成
compact-resolvent 的实解析自伴族；有限维 Riesz 投影由 Kato 理论给出。
一般二参数解析 Hermitian 族的多重特征值并不自动具有联合解析标号；这里
轴对称性把空间分解为固定 \(m\) 块：\(m\ne0\) 的相关固定块在种子处为
rank one，而 \(m=0\) 块有显式的恒等驻波支 \(\lambda\equiv1\)，其 Riesz
束内正交补仍是解析 rank-one 束。因此本文所用的四个 \(|m|\) 分支确可联合
解析标号。参考
[Kato, *Perturbation Theory for Linear Operators*, Ch. VII](https://link.springer.com/book/10.1007/978-3-642-66282-9)
以及包含二阶多重特征值有限维约化的
[Suzuki--Tsuchiya](https://arxiv.org/abs/2309.00273)。

在 \((s,\vartheta)=(0,x)\)，特征空间是 \(H_0\oplus H_3\)。由第 7 节，
两边界的一阶速度为
\[
\eta_-(\mu)=\frac3xP_1(\mu),
\qquad \eta_+(\mu)=\frac3yP_1(\mu).
\tag{10.1}
\]
壳层外法向在外边界为 \(+e_r\)，在内边界为 \(-e_r\)。Hadamard 矩阵为
\[
M_{ij}=\int_{r=x}\eta_-\,\partial_r\phi_i\,\partial_r\phi_j\,dS
-\int_{r=y}\eta_+\,\partial_r\phi_i\,\partial_r\phi_j\,dS.
\tag{10.2}
\]
\(P_1\) 为奇函数；\(H_3H_3\) 与 \(H_0H_0\) 为偶，且
\(P_1H_0\) 不能耦合到 \(H_3\)。因此整个 \(8\times8\) 矩阵 (10.2) 为零。

### 10.2 二阶边界递推

取
\[
f(r)=y_3(x)j_3(r)-j_3(x)y_3(r),
\quad f(x)=f(y)=0,
\tag{10.3}
\]
以及正规化球谐 \(Y_3^m\)。记
\[
\alpha_{2m}=\sqrt{\frac{9-m^2}{35}},
\qquad
\alpha_{4m}=\sqrt{\frac{16-m^2}{63}},
\tag{10.4}
\]
其中 \(|m|=3\) 时 \(\alpha_{2m}=0\)。这是
\(\mu Y_3^m=\alpha_{2m}Y_2^m+\alpha_{4m}Y_4^m\)。

令 \(q_l=A_lj_l+B_ly_l\) 为唯一满足
\[
q_l(x)=-\frac3x f'(x)\alpha_{lm},
\qquad
q_l(y)=-\frac3y f'(y)\alpha_{lm},
\quad l=2,4,
\tag{10.5}
\]
的径向函数；\(D_2,D_4\ne0\) 保证唯一性。置
\[
\sigma_m=\alpha_{2m}^2+\alpha_{4m}^2,
\qquad \gamma_m=\frac{3\sigma_m-1}{2}.
\tag{10.6}
\]
第 7.1 节给边界二阶图系数
\[
B_{a,0}=\frac{3(a^2-1)}{a^3},
\qquad B_{a,2}=\frac{6(a^2-1)}{a^3},
\quad a=x,y.
\tag{10.7}
\]
若波数写为 \(\kappa=1+\kappa_{2,m}s^2+O(s^3)\)，则二阶 \(Y_3^m\)
边界右端为
\[
g_{a,m}=-(B_{a,0}+B_{a,2}\gamma_m)f'(a)
-\frac12\left(\frac3a\right)^2\sigma_mf''(a)
-\frac3a\{\alpha_{2m}q_2'(a)+\alpha_{4m}q_4'(a)\}.
\tag{10.8}
\]
令
\[
\mathcal A_3(\kappa)=
\begin{pmatrix}j_3(\kappa x)&y_3(\kappa x)\\
j_3(\kappa y)&y_3(\kappa y)
\end{pmatrix},\quad
c_0=(y_3(x),-j_3(x))^T,\quad
\ell=(j_3(y),-j_3(x))^T.
\tag{10.9}
\]
二阶边界方程是
\[
\mathcal A_3(1)c_2+\kappa_{2,m}\mathcal A_3'(1)c_0
=(g_{x,m},g_{y,m})^T.
\tag{10.10}
\]
因此没有额外负号：
\[
\boxed{
\kappa_{2,m}=
\frac{\ell^T(g_{x,m},g_{y,m})}
{\ell^T\mathcal A_3'(1)c_0},
\qquad d_{|m|}=2\kappa_{2,m}.}
\tag{10.11}
\]
以 Green 恒等式计算得到同一符号。把 \(n=0\) 精确驻波支代入相同递推，
二阶结果为含零的 \(1.4\times10^{-76}\) 球，构成独立校验。

### 10.3 严格 Arb 证书与四条共振曲线

320-bit balls 给
\[
\boxed{
\begin{array}{c|c}
|m|&d_{|m|}\\ \hline
0&-0.1823588773774648270691680120\ \pm8\cdot10^{-74}\\
1&-0.1667514999531200439701915788\ \pm6\cdot10^{-74}\\
2&-0.1199293676800856946732622792\ \pm4\cdot10^{-74}\\
3&-0.04189248055836177917838011309\ \pm3\cdot10^{-74}
\end{array}}
\tag{10.12}
\]
并且共同半径参数的横截系数为
\[
c_\vartheta=-0.2860604142840870441845813051
\ \pm8\cdot10^{-77}<0.
\tag{10.13}
\]
四个区间严格负且互不相交。轴对称性保持 \(m\) 并使 \(\pm m\) 成对；
\(m=0\) 块中的 \(H_0\) 驻波支恒为 \(1\)，且到二阶不与 \(H_3\) 耦合。
解析 IFT 给四条且仅四条局部曲线
\[
\vartheta_{|m|}(s)=x+q_{|m|}s^2+O(s^3),
\qquad q_{|m|}=-\frac{d_{|m|}}{c_\vartheta},
\tag{10.14}
\]
其中
\[
(q_0,q_1,q_2,q_3)
\in(-0.637484,-0.637483)\times(-0.582925,-0.582923)
\times(-0.419246,-0.419243)\times(-0.146447,-0.146445).
\tag{10.15}
\]
缩小邻域后，除这些曲线外没有其他参考谱支到达 \(1\)，故
\(1\) 为简单 Dirichlet 特征值；在 \(m=0\) 曲线上总重数为 2，在
\(|m|=1,2,3\) 曲线上因 \(\pm m\) 为总重数 3。结合第 9 节，得到
`N3_SPECTRAL_SPLITTING_CERTIFIED` 与带上述例外集的
`LOCAL_STANDING_SHEET_CLASSIFIED`。

---

## 11. TRANSVERSE COMPLEX BRANCH DECISION

### 11.1 始终良定义的结点残差

固定热核入射 \(g_s\)、相位 \(\vartheta\)，并把内障碍物写成径向图 \(h\)。
令 \(u_{h,s}\) 为其直接散射总场，写
\[
e^{i\vartheta}u_{h,s}
=A_\vartheta(h,s)+iB_\vartheta(h,s),
\qquad A_\vartheta,B_\vartheta\in\mathbb R.
\tag{11.1}
\]
在 standing sheet 邻域，普通 \(C^{m,\alpha}\) 或解析条带空间中的结点
IFT 给唯一外实零图 \(r=\Psi_\vartheta(h,s,\omega)\)。定义拉回固定球面的
实际残差
\[
\mathscr J_\vartheta(h,s)(\omega)
:=B_\vartheta\bigl(h,s;\Psi_\vartheta(h,s,\omega),\omega\bigr).
\tag{11.2}
\]
在严格嵌套邻域中有精确等价
\[
\mathscr J_\vartheta(h,s)=0
\iff
\text{两张图是同一入射 }g_s\text{ 的双声软面}
\iff F_{D_-}g_s=F_{D_+}g_s.
\tag{11.3}
\]
显式驻波内图 \(h_{\rm sw}(s,\vartheta)\) 满足
\[
\mathscr J_\vartheta\bigl(h_{\rm sw}(s,\vartheta),s\bigr)\equiv0.
\tag{11.4}
\]
这是全非线性恒等式。全非线性 flux Ward 恒等式又说明常数方程不是独立
方程：若删除固定常数模后的残差为零，则剩余常数由正通量权重强制为零。

### 11.2 壳层特征函数到 shape-kernel 的线性辐射提升门

以下使用实特征空间
\[
E_1^{\mathbb R}(\Omega):=
\ker(-\Delta_\Omega^D-1)\cap H_0^1(\Omega;\mathbb R).
\]
令
\[
L_{s,\vartheta}
:=D_h\mathscr J_\vartheta\bigl(h_{\rm sw}(s,\vartheta),s\bigr).
\tag{11.5}
\]
对内边界实法向速度 \(\eta\)，令 \(\dot u_\eta\) 为直接散射场的 Eulerian
shape derivative：
\[
\begin{cases}
(\Delta+1)\dot u_\eta=0&\text{于 }X_{D_-^{\rm sw}},\\
\dot u_\eta=-\eta\,\partial_{\nu_-}u_{\rm sw}&\text{于 }S_-^{\rm sw},\\
\dot u_\eta\text{ outgoing}.&
\end{cases}
\tag{11.6}
\]
定义始终良定义的线性提升
\[
\mathfrak T_{s,\vartheta}\eta
:=\left.\Im\bigl(e^{i\vartheta}\dot u_\eta\bigr)
\right|_{\Omega^{\rm sw}_{s,\vartheta}}.
\tag{11.7}
\]
由于 \(e^{i\vartheta}u_{\rm sw}=V_{s,\vartheta}\) 实值，(11.6) 的相位旋转
Dirichlet 数据为实数；故 \(\mathfrak T_{s,\vartheta}\eta\) 在内边界为零。
外实零图的 material correction 也是实数，所以
\[
\gamma_+\mathfrak T_{s,\vartheta}\eta=L_{s,\vartheta}\eta.
\tag{11.8}
\]
这里 \(\gamma_+\) 与右端都按同一个外图参数化拉回固定球面；没有省略
移动曲面的 material trace 项。
因此
\[
\eta\in\ker L_{s,\vartheta}
\iff
\mathfrak T_{s,\vartheta}\eta
\in E_1^{\mathbb R}\bigl(\Omega^{\rm sw}_{s,\vartheta}\bigr).
\tag{11.9}
\]
而且 (11.9) 给出的映射
\[
\mathfrak T_{s,\vartheta}:
\ker L_{s,\vartheta}
\hookrightarrow E_1^{\mathbb R}\bigl(\Omega^{\rm sw}_{s,\vartheta}\bigr)
\tag{11.10}
\]
是单射：若其像为零，则
\(\Im(e^{i\vartheta}\dot u_\eta)\) 由 UCP 在整个外域为零；一个实值
outgoing Helmholtz 场只能为零，继而 (11.6) 与
\(\partial_{\nu_-}V_{s,\vartheta}\ne0\) 给 \(\eta=0\)。

standing sheet 的相位切向量
\(\eta_{\rm sw}=\partial_\vartheta h_{\rm sw}\) 满足
\[
\mathfrak T_{s,\vartheta}\eta_{\rm sw}=-V_{s,\vartheta}.
\tag{11.11}
\]
故在第 \(|m|\) 条谱曲线上只得到自然单射
\[
\overline{\mathfrak T}_{s,m}:
\frac{\ker L_{s,\vartheta_{|m|}(s)}}
{\operatorname{span}\{\eta_{\rm sw}\}}
\hookrightarrow
\frac{E_1^{\mathbb R}(\Omega^{\rm sw}_{s,\vartheta_{|m|}(s)})}
{\operatorname{span}\{V_{s,\vartheta_{|m|}(s)}\}}.
\tag{11.12}
\]
第 10 节只计算了 (11.12) 的右端维数：\(|m|=0\) 时为 1，
\(|m|=1,2,3\) 时为 2。它没有证明 (11.12) 满射，甚至没有证明左端非零。
这正是“壳层多重谱不自动产生 prescribed-incoming transverse mode”的精确
算子版本。

### 11.3 只有线性提升和 \(Q\)-消元均闭合后才有 \(\Phi_{\rm tr}\)

若首先证明 (11.12) 命中额外壳层特征空间，取其 shape-kernel 原像空间为
\(K_{s,m}\)。其中
\[
\dim_{\mathbb R}K_{s,0}=1,
\qquad
\dim_{\mathbb R}K_{s,m}=2\quad(m=1,2,3).
\tag{11.13}
\]
再令 \(Q_{s,m}\) 删除 standing tangent、\(K_{s,m}\) 及 codomain 的常数模。
只有在某个闭合 moving-radiation 图范数中实际求得
\[
Q_{s,m}\mathscr J_\vartheta
\bigl(h_{\rm sw}+b+q,s\bigr)=0,
\qquad q=q_{s,\vartheta,m}(b),\quad b\in K_{s,m},
\tag{11.14}
\]
才可进行有限维约化。令 \(\{\psi_{s,m}^{(j)}\}\) 为横向壳层特征空间的实
正规化基，并用外 Neumann 迹定义 Green 配对
\[
\Pi_{s,m}^{\rm tr}f
:=\left(
\int_{S_+^{\rm sw}}f\,\partial_{\nu_+}\psi_{s,m}^{(j)}\,dS
\right)_j.
\tag{11.15}
\]
定义
\[
\Phi_m(s,\vartheta,b)
:=\Pi_{s,m}^{\rm tr}\mathscr J_\vartheta
\bigl(h_{\rm sw}+b+q_{s,\vartheta,m}(b),s\bigr).
\tag{11.16}
\]
\(\Pi_{s,m}^{\rm tr}\) 是有界壳层 Green solvability pairing，不是把
nonclosed exterior range 正交补成 Fredholm 余核。由 (11.4)，若 (11.16)
合法且实解析，则
\[
\Phi_0=b\Lambda_0(s,\vartheta,b)\qquad(m=0),
\tag{11.17}
\]
而对 \(m=1,2,3\)，若解图保持 \(O(2)\)-等变性，则
\[
\Phi_m=b\Lambda_m(s,\vartheta,|b|^2),
\qquad b\in K_{s,m}\simeq\mathbb R^2.
\tag{11.18}
\]
本轮没有建立 (11.12) 的满射性，也没有建立 (11.14)，故
`TRANSVERSE_COMPLEX_BRANCH_PROVED` 与
`TRANSVERSE_COMPLEX_BRANCH_REFUTED` 均不得晋升。四条谱曲线外的局部
standing-sheet 分类仍由简单壳层定理成立；其邻域量词固定在每个非共振
sheet 点，不能对 \(s\downarrow0\) 统一。

---

## 12. FIRST FALSE OR UNPROVED ARROW

本轮任务书中的第一条假等式，是把未旋转总场的系数写成
\[
a_{\rm out}=Ca_{\rm in}
\]
同时只假设 \(e^{i\vartheta}u\) 为实值。正确关系是
\[
\boxed{a_{\rm out}=e^{-2i\vartheta}Ca_{\rm in}.}
\tag{12.1}
\]
无相位公式只适用于已经旋转的 incoming/outgoing 系数。

修复 (12.1) 后，当前第一科学未证箭头在线性阶已经出现。固定
\(m\in\{0,1,2,3\}\)、充分小但非零的 \(s\)，并取
\(\vartheta=\vartheta_{|m|}(s)\)。令
\[
E^{\rm tr}_{s,m}
:=E_1^{\mathbb R}\bigl(\Omega^{\rm sw}_{s,\vartheta_{|m|}(s)}\bigr)
\ominus\operatorname{span}\{V_{s,\vartheta_{|m|}(s)}\}.
\tag{12.2}
\]
待证或待反证的精确算子箭头是
\[
\boxed{
E^{\rm tr}_{s,m}
\subseteq
\operatorname{Ran}\mathfrak T_{s,\vartheta_{|m|}(s)}\ ?}
\tag{12.3}
\]
等价地，(11.12) 是否为同构。式 (12.3) 要求额外壳层特征函数确实是某个
outgoing shape derivative 的虚部，从而保持给定热核 incoming coefficient；
它比“壳层存在额外特征函数”严格得多。在球种子 \(s=0\) 时该提升由显式
\(\mathcal H_3\) 部分波成立，但 fixed moving-range 在二阶已失败，不能据
解析连续性把满射性偷渡到 \(s\ne0\)。

只有若 (12.3) 成立，下一箭头才是为其原像 \(K_{s,m}\) 构造函数空间束，使
\[
Q_{s,m}\mathscr J_\vartheta
\bigl(h_{\rm sw}+b+q,s\bigr)=0
\quad\Longrightarrow?\quad
q=q_{s,\vartheta,m}(b)
\tag{12.4}
\]
具有实际受限解图及闭合二次余项。有限维谱曲线、形式 Taylor jet、有限截断
或单纯的 Kato projection 都不能证明 (12.3) 或 (12.4)。

---

## 13. NEXT UNIQUE RED EDGE

下一轮唯一红边应先于 nonlinear principal-comb，定义为：

> **RECENTERED LINEAR RADIATION-LIFT GATE。** 固定第一条轴对称共振曲线
> \(\vartheta=\vartheta_0(s)\) 及充分小但固定的 \(s>0\)。对其正规化额外壳层
> 特征函数 \(\psi_{s,0}\in E^{\rm tr}_{s,0}\)，严格完成二择一：
>
> 1. 构造实形状速度 \(\eta_{s,0}\)，使
>    \(\mathfrak T_{s,\vartheta_0(s)}\eta_{s,0}=\psi_{s,0}\)，并给出在一个
>    坐标不变 moving-radiation 图范数中的定量界；
> 2. 以严格机制证明
>    \(\psi_{s,0}\notin\operatorname{Ran}\mathfrak T_{s,\vartheta_0(s)}\)，
>    例如系数渐近、no-decaying-tail 定理或角动量无穷远连接条件。

由于该 range 可能不闭，第二项**不**预设存在连续分离泛函。若实际机制是
\(\psi_{s,0}\in\overline{\operatorname{Ran}\mathfrak T}\setminus
\operatorname{Ran}\mathfrak T\)，则应明确报告 `closure defect`；只有另证
\(\psi_{s,0}\notin\overline{\operatorname{Ran}\mathfrak T}\)，或先在声明的
图范数中证明 range 闭，才可要求 Hahn--Banach 型连续 separator。

这里优先取 \(m=0\)，因为 transverse 空间是一维，且 ROUND004 的 \(P_3\)
low--high 计算可在减去 exact standing sheet 后重心化。所用算子必须是由
直接散射 shape derivative 定义的 (11.7)，并逐式审计
\[
\dot u_\eta|_{S_-^{\rm sw}}
=-\eta\,\partial_{\nu_-}u_{\rm sw},
\qquad
\gamma_+\Im(e^{i\vartheta}\dot u_\eta)
=L_{s,\vartheta}\eta,
\tag{13.1}
\]
以及 incoming coefficient 的一阶变化严格为零。不能以有限维壳层 Riesz
投影替代 (13.1)，也不能在证明良定义前引入
\(\mathcal I_{s,m}:N_1(\Omega)\to\mathcal D'(\mathbb S^2)\)。任意
eigen-Neumann trace 是否有全局无奇点 continuation 与 distributional incoming
amplitude 正是待证内容之一。

若二择一的第一项成立，再进入第二门 RECENTERED NONLINEAR Q-GATE：证明
(12.4) 的受限右逆与二次余项闭合。只有该第二门失败并精确定位
two-factorial 低--高传递后，才重新调用 recentered principal-comb 或固定
\(s\) angular-infinity connection。原始热 forcing 的 rooted-tree 系数不得
继续使用。

---

## 14. 法向、共轭、INCOMING/OUTGOING、GAUNT、TAYLOR、GAUGE、谱投影与函数空间审计

| 项目 | 本文固定约定/量词 | 防止的错误 |
|---|---|---|
| 波数 | 局部缩放 \(k=1\)；一般 \(k\) 由 \(r\mapsto kr\) 恢复 | 不把 \(k\) 当分岔参数 |
| Herglotz | \(g_s=(4\pi)^{-1}\sum(2n+1)s^{T_n}P_n\) | \(4\pi,i^n\) 不丢失 |
| Hankel | \(h^{(1)}\) outgoing，\(h^{(2)}\) incoming | radiation 符号不反转 |
| antipodal | 方向振幅 incoming 含 \(g(-\omega)\)；球谐系数已有 \((-1)^n\) | 不重复 \(d\leftrightarrow-d\) |
| antiunitary | 未旋转系数满足 \(a_{out}=e^{-2i\vartheta}Ca_{in}\) | 修复 Phase 1 首错 |
| 实值域 | \(V\) 在 \(r>0\) 解析；\(y_n\) 的原点奇性位于内障碍物内 | 不声称整空间 entire |
| 零面 | 只取 \(x,y=x+2\pi\) 附近的两张简单图 | 中间其他结点面无害 |
| 外域 | 星形障碍物外部连通 | 直接散射唯一性合法 |
| 内积 | 第一槽线性 | \(C\)、伴随与共轭次序固定 |
| 壳层法向 | 外边界 \(+e_r\)，内边界 \(-e_r\) | Hadamard 式 (10.2) 符号 |
| 二阶谱 | \(\lambda=1+d_ms^2+\cdots\)，无 Taylor \(1/2\) | (10.11) 不多一个负号或 2 |
| Gaunt | 形状表用 \(P_n(1)=1\)；谱分裂用正规化 \(Y_n^m\) | \(5/16\) 与正规化系数不混用 |
| gauge | \(\tau_{sw},A_{sw}\) 取内图 \(P_0,P_3\)；外图另由 nodal IFT 决定 | 不把 common-radius 与 material pullback 混同 |
| 形式/实际 | 八阶表只核验；实际分支来自解析 IFT | 不把截断当存在性 |
| 谱投影 | 有界壳层 compact-resolvent Riesz 投影 | 不把 exterior nonclosed range 偷换进来 |
| 横向第一门 | \(\mathfrak T:\ker L\hookrightarrow E_1^{\mathbb R}\) 已证；满射性未证 | 不由谱增维直接推出 shape-kernel |
| endpoint | standing sheet 的条件否紧性 | 不推广到所有 transverse branch |
| 终极量词 | 仅热核 Herglotz、球壳局部 | 不冒充真实平面波或一般 \(C^\infty\) 唯一性 |

---

## 15. 可复现 SYMBOLIC / ARB 认证入口

以下两段程序彼此独立。第一段以 exact SymPy 代数递推内结点图至
\(s^8\)，并可把全部非零系数代入 320-bit Arb 根球；第二段用 320-bit
Arb 外包围认证 \(n=3\) 壳层谱分裂。推荐环境为 Python 3.10+、
SymPy 1.14.0、python-flint 0.9.0：

```bash
python -m pip install "sympy==1.14.0" "python-flint==0.9.0"
BALL=1 python round005_standing_graph.py
python round005_n3_splitting_arb.py
```

### 15.1 精确驻波内零图至八阶

保存为 `round005_standing_graph.py`：

```python
#!/usr/bin/env python3
import os
import sympy as s

x, mu = s.symbols('x mu', positive=True, real=True)
Q = 8

def radial_coeffs(n, a0, a1, K):
    a = [s.factor(a0), s.factor(a1)]
    N = n*(n+1)
    for q in range(K-1):
        am1 = a[q-1] if q >= 1 else 0
        am2 = a[q-2] if q >= 2 else 0
        num = (2*x*(q+1)**2*a[q+1]
               + (q*(q+1)+x*x-N)*a[q] + 2*x*am1 + am2)
        a.append(s.factor(-num/(x*x*(q+2)*(q+1))))
    return a[:K+1]

initial = {
    0: (0, 1/x),
    1: (-3/x**2, -3*(x**2-2)/x**3),
    2: (15/x**2, 5*(x**2-9)/x**3),
    3: (-21*(2*x**2-5)/x**4,
        -7*(x**4-27*x**2+60)/x**5),
}
rad = {n: radial_coeffs(n, *initial[n], Q) for n in range(4)}
T = {n: n*(n+1)//2 for n in range(4)}
P = {n: s.legendre(n, mu) for n in range(4)}

def conv(a, b, order):
    c = [0]*(order+1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b[:order+1-i]):
            if bj != 0:
                c[i+j] += ai*bj
    return [s.expand(z) for z in c]

def powers(delta, order):
    out = [[0]*(order+1) for _ in range(order+1)]
    out[0][0] = 1
    for k in range(1, order+1):
        out[k] = conv(out[k-1], delta, order)
    return out

delta = [0]*(Q+1)
all_coeffs = {}
for q in range(1, Q+1):
    pw = powers(delta, Q)
    residual = 0
    for k in range(2, Q+1):
        residual += rad[0][k]*pw[k][q]
    for n in range(1, 4):
        if T[n] > q:
            continue
        for k in range(Q+1):
            residual += rad[n][k]*P[n]*pw[k][q-T[n]]
    delta[q] = s.factor(-x*s.expand(residual))
    reconstructed = 0
    print('ORDER', q)
    for nout in range(0, 3*q+1):
        cc = s.factor(s.integrate(delta[q]*s.legendre(nout, mu),
                                  (mu, -1, 1))*s.Rational(2*nout+1, 2))
        if cc != 0:
            print('  P_%d:' % nout, cc)
            all_coeffs[q, nout] = cc
            reconstructed += cc*s.legendre(nout, mu)
    assert s.simplify(s.expand(reconstructed-delta[q])) == 0

if os.environ.get('BALL'):
    from flint import arb, ctx
    ctx.prec = 320
    xc = arb('0.70480470525923024382448575489349400083641892772653922920871756827950408377311036249')
    radb = arb('1e-78')
    xb = arb(xc, radb)
    L = 2*arb.pi()
    def q3(z):
        return (2*z**4+4*L*z**3+(15+2*L**2)*z**2
                +15*L*z+75-5*L**2)
    assert q3(xc-radb) < 0 < q3(xc+radb)
    def ev(z):
        if z == x:
            return xb
        if z.is_Integer:
            return arb(int(z))
        if z.is_Rational:
            return arb(int(z.p))/int(z.q)
        if z.is_Add:
            ans = arb(0)
            for a in z.args:
                ans += ev(a)
            return ans
        if z.is_Mul:
            ans = arb(1)
            for a in z.args:
                ans *= ev(a)
            return ans
        if z.is_Pow:
            return ev(z.base)**int(z.exp)
        raise TypeError(z)
    print('BALL COEFFICIENTS')
    for key, value in sorted(all_coeffs.items()):
        print(*key, ev(value))
```

程序逐阶执行 exact reconstruction assertion；带 `BALL=1` 时还验证
\(Q_3\) 根球两端异号，并输出第 7.2 节所有 320-bit 系数球。开头的精确输出为

```text
ORDER 1
  P_1: 3/x
ORDER 2
  P_0: 3*(x - 1)*(x + 1)/x**3
  P_2: 6*(x - 1)*(x + 1)/x**3
ORDER 3
  P_3: 18*(3*x**4 - 7*x**2 + 6)/(5*x**5)
```

### 15.2 \(n=3\) 二阶谱分裂

保存为 `round005_n3_splitting_arb.py`：

```python
#!/usr/bin/env python3
from flint import arb, ctx

ctx.prec = 320
pi = arb.pi()
L0 = 2*pi
xc = arb('0.70480470525923024382448575489349400083641892772653922920871756827950408377311036249')
rad = arb('1e-78')
x = arb(xc, rad)
y = x + L0

def q3(z):
    return (2*z**4 + 4*L0*z**3 + (15+2*L0**2)*z**2
            + 15*L0*z + 75 - 5*L0**2)
def q3prime(z):
    return 8*z**3 + 12*L0*z**2 + 2*(15+2*L0**2)*z + 15*L0
assert q3(xc-rad) < 0 < q3(xc+rad)
assert q3prime(x) > 0

def jl(z, nmax=6):
    ans = [z.sin()/z, z.sin()/z**2-z.cos()/z]
    for n in range(1, nmax):
        ans.append((2*n+1)*ans[n]/z-ans[n-1])
    return ans
def yl(z, nmax=6):
    ans = [-z.cos()/z, -z.cos()/z**2-z.sin()/z]
    for n in range(1, nmax):
        ans.append((2*n+1)*ans[n]/z-ans[n-1])
    return ans
def derivative(values, z, n):
    return -values[1] if n == 0 else values[n-1]-(n+1)*values[n]/z

jx, jy, yx, yy = jl(x), jl(y), yl(x), yl(y)
Fx = derivative(jx, x, 3)*yx[3]-derivative(yx, x, 3)*jx[3]
Fy = derivative(jy, y, 3)*yx[3]-derivative(yy, y, 3)*jx[3]
norm = (y**3*Fy**2-x**3*Fx**2)/2
c_theta = (x**2*Fx**2-y**2*Fy**2)/norm
assert norm > 0 and c_theta < 0
a_x, a_y = 3/x, 3/y

def channel(ell, F_x=Fx, F_y=Fy, radial_norm=norm):
    det = jx[ell]*yy[ell]-yx[ell]*jy[ell]
    assert not det.contains(0)
    Ex_x = (derivative(jx, x, ell)*yy[ell]
            - derivative(yx, x, ell)*jy[ell])/det
    Ey_x = (jx[ell]*derivative(yx, x, ell)
            - yx[ell]*derivative(jx, x, ell))/det
    Ex_y = (derivative(jy, y, ell)*yy[ell]
            - derivative(yy, y, ell)*jy[ell])/det
    Ey_y = (jx[ell]*derivative(yy, y, ell)
            - yx[ell]*derivative(jy, y, ell))/det
    H_x = a_x*F_x*Ex_x+a_y*F_y*Ey_x
    H_y = a_x*F_x*Ex_y+a_y*F_y*Ey_y
    K_x, K_y = 9*(x*x-2)/x**3, 9*(y*y-2)/y**3
    G_x, G_y = a_x*H_x-K_x*F_x, a_y*H_y-K_y*F_y
    return (y*y*F_y*G_y-x*x*F_x*G_x)/radial_norm

d2, d4 = channel(2), channel(4)
assert d2 < 0 and d4 < 0
print('x =', x)
print('c_theta =', c_theta)
print('channel d2 =', d2)
print('channel d4 =', d4)
q_values = []
for m in range(4):
    c2sq = arb(9-m*m)/35 if m <= 2 else arb(0)
    c4sq = arb(16-m*m)/63
    d_m = c2sq*d2+c4sq*d4
    q_m = -d_m/c_theta
    assert d_m < 0 and q_m < 0
    q_values.append(q_m)
    print('|m| =', m, 'd_m =', d_m, 'q_m =', q_m)
assert q_values[0] < q_values[1] < q_values[2] < q_values[3]

# 独立法向/Taylor 符号检查：n=0 的精确 standing branch。
F0x, F0y = 1/x, 1/y
norm0 = (y**3*F0y**2-x**3*F0x**2)/2
d0_check = channel(1, F0x, F0y, norm0)/3
assert d0_check.contains(0)
print('n=0 exact-branch d check =', d0_check)
```

关键输出为

```text
c_theta = [-0.2860604142840870441845813051 +/- 7.73e-77]
|m| = 0  q_m = [-0.6374837910860463941856420305 +/- 7.73e-75]
|m| = 1  q_m = [-0.5829240664789042392287920696 +/- 6.03e-75]
|m| = 2  q_m = [-0.4192448926574777743582421869 +/- 6.84e-75]
|m| = 3  q_m = [-0.1464462696217669995739923824 +/- 3.24e-75]
n=0 exact-branch d check = [+/- 1.38e-76]
```

根球两端异号且 \(Q_3'>0\)，所以球内根唯一；所有 \(d_m,q_m\) 球均不含零，
且四个 \(q_m\) 球严格有序。最后的含零球只作独立符号校验；\(n=0\)
精确为零来自显式驻波 eigenbranch，而不是“数值接近零”。

### 15.3 认证边界与最终状态

代码认证精确 sheet 的有限 Taylor jet 与有界壳层的首个非零谱分裂阶；
它们不认证 (12.3) 的线性 radiation lift，也不认证 (12.4) 的 transverse
Cauchy/radiation \(Q\) 方程；它们不证明
\(s=1\) 平面波反例，也不证明一般单远场唯一性。本轮最终状态仍为 C，
不得晋升 `TERMINAL_COUNTEREXAMPLE` 或 `TERMINAL_UNIQUENESS`。
