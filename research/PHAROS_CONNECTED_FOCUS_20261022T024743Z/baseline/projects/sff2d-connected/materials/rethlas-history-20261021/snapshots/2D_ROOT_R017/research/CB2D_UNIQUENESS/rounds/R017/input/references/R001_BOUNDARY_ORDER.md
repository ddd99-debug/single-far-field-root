# 原壁有限阶：完整二维桥接与阅读迁移表

## 1. 精确来源与阅读范围

| 来源 | 固定身份 | 本次实际阅读 | 迁移分类与真实使用 |
|---|---|---|---|
| C081粗糙比较域/相位 | ref `e35ad2fd99903c48b7f130e77b4e97f9ae209e5e`; `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/SUBMITTED_PROOF_REQ1.md` | 完整Part C，行4435–4650；statement的Part C | D1：距离截断、phase lift与谱核逐步不依维数；把3D球渐近换为2D Hankel，cube计数换N²。明确REUSE。未读/未用前部物理优化计算。 |
| C084填充分块 | 同ref；`.../continuation_084/phase078/SUBMITTED_PROOF_REQ1.md` | 完整module II，行178–315 | D0：filled K与真实开覆盖粘合；D1：Jordan单材料使分离块操作基本退化，不能直接认领新的Jordan重组。 |
| T030 | ref `f24a8c3ba546d59fd463e491d702b34c654845f9`; `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md` | 全文 | §§3–4 D1使用切向禁入/共同开壁传播；其support连通和scalar localization只读背景，当前主链不使用。 |
| T030完整C033依赖 | 同T030 ref/path目录下 `dependencies/C033_COMPLETE.md` | 全文，159行/20691字节；SHA256 `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c` | 通用n维harmonic频率lemma D0；Helmholtz lift从n=4改n=3，exposed curve从1维改0维，标D1。实际承重BO和可达相交分类。 |
| C088 hidden defect | ref `e35ad2fd99903c48b7f130e77b4e97f9ae209e5e`; `.../continuation_088/phase082/tasks/R2/HIDDEN_DEFECT.md` | 开头§§1–3及§4大部，输出曾截断；**不记全文读** | D3方法警戒：完整障碍非共振不消除隐藏流体谱核。三维构型未迁移、未用于本稿证明。 |

这里`...`仅为表格中的共享前缀缩写：`research/SPRINT-10D-20260905/A01/independent_relay_001`；原始完整路径可由上行明确恢复。所有源在`data/cb2d/CB2D-R001-20261016.refs/sources`对应编号目录内。SOURCE_REQUESTS_C.md所列C033请求已由主控取得并供本作者全文读取；不再是缺失依赖。

## 2. 原题平面壁有限阶的完整陈述

设h为连通平面开域中的非零实Helmholtz解，近一点其定义域为某C∞图的一侧，h光滑到该图且在图上为零。则该点存在某有限阶非零导数。其最低非零齐次Taylor项P_m是非零调和多项式，且在原壁切线上为零。无解析壁、正法向、统一消失阶或简单谱假设。

下面重述并核对C033通用维数证明，再取二维Helmholtz对应的三维调和lift。历史正确标签不用于证明。

## 3. 通用n维调和有限阶证明

把壁点置0，图写为`x_n=f(x')`，流体侧`O={x_n>f(x')}`，`f(0)=Df(0)=0`，`||D²f||≤M`。设v在该侧调和、光滑到图、图上零，且不在任何内开集恒零。所有小球均留在原图chart中。对中心y、半径s和`w=s²−|x−y|²`定义

`H_y(s)=∫_{O∩B_s(y)}v²w`,

`I_y(s)=∫_{O∩B_s(y)}|∇v|²w²`,

`J_y(s)=∫_{O∩B_s(y)}((x−y)·∇v)²w`。

H>0。图上零值和球上零权重使分部积分合法。由`div(v∇v w²)`得

`I_y=4∫v((x−y)·∇v)w`。

再由`div((x−y)v²w)`及对s求导得

`H_y'=(n+2)H_y/s+I_y/(2s)`。

Rellich向量`|∇v|²(x−y)−2((x−y)·∇v)∇v`的散度为`(n−2)|∇v|²`。乘w²积分并整理得

`sI_y'=(n+2)I_y+8J_y+B_y`,

`B_y=∫_{∂O∩B_s(y)}((x−y)·ν)|∇v|²w²`，

其中ν为O的外法向。图上∇v=(∂νv)ν，故未加权Rellich边界通量是`−((x−y)·ν)|∇v|²`，移项后B号为正。球边权重零。可先取横截正则半径，公式几乎处处成立并以绝对连续性积分。

若`(x−y)·ν≥0`，Cauchy–Schwarz给`I²≤16HJ`，于是N=I/H满足

`N'=B/(sH)+8J/(sH)−N²/(2s)≥0`。

因此logH对logs凸，对0<s_1<s_2<s_3有

`log(H(s_2)/H(s_1)) ≤ [log(s_2/s_1)/log(s_3/s_2)] log(H(s_3)/H(s_2))`。

选A>M+1，a=Ar²，y=ae_n。对原图上|x|≤r，

`(x−y)·ν=[x'·Df(x')−f(x')+a]/sqrt(1+|Df|²)≥0`，

因为`|x'·Df−f|≤M|x'|²/2`。小r下y∈O，且B_{r−a}(y)⊂B_r(0)，故符号对s≤r−a成立。

置`G(r)=∫_{O∩B_r(0)}v²(r²−|x|²)`。两个相距a的中心有逐点正部权比较

`(s²−|x−y|²)_+ ≤ ((s+a)²−|x|²)_+`，

及交换中心的式子；其证明是`|x|²−|x−y|²≤2as+a²`。取

`s_1=r/4−a`, `s_2=r/2+a`, `s_3=r−a`，

则`H_y(s_1)≤G(r/4)`, `H_y(s_2)≥G(r/2)`, `H_y(s_3)≤G(r)`。代入上式得

`log(G(r/2)/G(r/4))≤L(Ar) log(G(r)/G(r/2))`，

`L(ε)=log[(1/2+ε)/(1/4−ε)]/log[(1−ε)/(1/2+ε)]`。

L在0附近光滑且L(0)=1，故小ε≥0时`0<L(ε)≤1+Cε`。令r_j=2^{-j}r_0、F_j=log(G(r_j)/G(r_{j+1}))≥0，则

`F_j≤F_0∏_{h<j}(1+CAr_h)≤F_0 exp(2CAr_0)=C_*`。

故`G(r_j)≥G(r_0)exp(−jC_*)`，再以单调性插值得`G(r)≥c r^β`，c>0、β有限。若v在0无限阶消失，光滑Taylor余项给任意N的`|v(x)|≤C_N|x|^N`，从而`G(r)≤C'_N r^{2N+n+2}`，矛盾。

## 4. 二维Helmholtz桥接

对平面h(x_1,x_2)，取`v(x_1,x_2,t)=e^{kt}h(x_1,x_2)`。由于(Δ_x+k²)h=0，v在三维调和。原一维壁图乘t区间成为三维图，其Hessian界仍成立，且原Dirichlet零迹保留。若h在壁点无限阶消失，则v在对应t=0点无限阶消失，违反§3的n=3结论。因此BO成立。

最后取任一光滑跨壁延拓仅命名jets。真实侧PDE及其导数在壁上取极限，最低非零齐次项满足ΔP_m=0；代入壁图的零值及二阶图偏离给P_m在切线上为零。延拓不被当成固体内物理场或跨壁Helmholtz解。

## 5. 使用限制、缺口与复现

有限阶并不保证原壁本身实解析，也不保证q处处非零。切向禁入和有限可达图分别在EXPOSED_GEOMETRY_DRAFT.md中逐步证明。严格嵌套与有理横截角仍可存在于必要条件层面。

本模块的证明链已自含闭合；它不闭合原题。后续第一研究缺口仍是原固定源排除完整双壁场。复现只需对上述两条加权散度恒等式和中心权比较逐项微分/积分；无数值程序。
