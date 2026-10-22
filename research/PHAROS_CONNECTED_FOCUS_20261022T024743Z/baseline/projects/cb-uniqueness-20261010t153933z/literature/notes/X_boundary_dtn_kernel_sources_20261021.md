# 原完整外域 DtN 边界核：供 stage11n22 使用的精确来源链

2026-10-21 UTC；sub56；execution_backend: PHAROS；**SOURCE_SUPPORT / ADVICE_ONLY**。
执行 `tasks/launch-20261021/helper_x_boundary_dtn_kernel_sources.md`。
本卡只提供核输入的原始来源与应用接口；完整形状秩证明归 stage11n22。

**可用结论：找到三项互补的一手来源，能组成所需 K1 的明确推导链。不是找到了一条原文逐字覆盖 K1 的单独定理。** 推荐从真实外域的组合场恒等式出发，得到
\[
\Lambda_D=2H_k+R_0,\qquad R_0\in\Psi^0_{\rm cl}(\Gamma),
\tag{A}
\]
再用明确的 Fourier 核估计控制 \(R_0\)，并从 \(H_k\) 的原始物理面积核读取常数。这避免把“主符号为 \(-|\xi|\)”直接写成完整核定理，也不需要内部单层可逆。下述来源应用仍须由 n22 纳入其完整证明并接受审查；本卡没有产生 fact。

没有在所选来源中读到同范围的“出射 DtN 逐项虚部核光滑且每点对角严格正”的现成定理。其辐射配对、delta 数据落实和 Poisson 非零步骤仍由 n22 使用原 `edce6d1507222d53` 第1项及 C054 完成；本卡不重复该证明。

## 1. 三项承重来源与实际阅读位置

| 来源、固定版本 | 原文中实际使用的内容 | 本次本人阅读范围 |
|---|---|---|
| S. N. Chandler-Wilde, I. G. Graham, S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305，DOI [10.1017/S0962492912000037](https://doi.org/10.1017/S0962492912000037)。复用项目已有 [Bath peer-reviewed PDF](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)，不是重新下载的替代版。 | 完整外域问题 (2.12)、Theorem 2.10；边界算子 (2.32)–(2.36)；组合场 (2.68)–(2.74)；Theorem 2.27、Corollary 2.28；Theorem 2.31/(2.85)。 | 印刷 pp.105–106、112–115、124–129 的相应段；2.27 对 \(A'_{k,\eta}\) 的完整 injectivity/Fredholm 证明及 2.31 前的推导已读。p.129 已另渲染并目视核对 primes、乘法次序及单层逆的频率限制。未冒称阅读整篇。 |
| Gerd Grubb, *Distributions and Operators* 作者书稿，2008-08-12 生成的 `dist7n.pdf`, `dist10n.pdf`, `dist11n.pdf`；[作者版本入口](https://web.math.ku.dk/~grubb/distribution.htm)。 | Ch.7 §7.2、Lemma 7.9、Theorem 7.10：光滑余核／proper support；Ch.10 Example 10.1、(10.41)–(10.44)、Theorems 10.24(7), 10.25, 10.28：经典 transmission 参数构造、单层型 Poisson 算子、取迹与完整组合演算。 | Ch.7 所述段及证明；Ch.10 pp.252–253、262–264、281–284、288–289 的所述陈述／证明已读。Ch.11 定向读 `.txt` L1–110、650–735、930–1265，涉及 pp.305–307、315–317、320–326 的相关段；不是这些页的连续全文。已读 (11.48)、Remark 11.13、Theorem 11.17 的范围与 (11.68) 的平滑修正论证。编号不冒充另一版印刷书。 |
| Michael Taylor, *Short Course on Pseudodifferential Operators*，[作者 PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf)。原课程为 2008，所存 PDF TeX 日期 **2022-06-20**，不是以 URL 中的 2022/05 当正文版本。 | Ch.I (1.8)–(1.9) 的 \((2\pi)^{-n}\) 核约定；(1.15)–(1.17) 的 \(S^m_{1,0}\)、经典类及降阶余项；**(1.23)–(1.24)** 的点态核估计；§4 参数逆与 §8 局部坐标。 | pp.5–8 的所述定义、核估计及其上下文；pp.8–9 组合公式，pp.14–15 参数逆，pp.24–25 流形局部化。p.7 目视核对。注意作者将 (1.23) 的完整证明指向 *PDE II*, Ch.7 §2；本次未取得并阅读该书的这份证明，不能记成已读。此处使用的是已经完整读到的明确估计陈述。 |

这些来源均未在当前 GUIDANCE 的禁引项中。引用的是其中的数学定理、公式和演算，不采用无关的高频近似、离散化或特殊几何结论。

## 2. 真实完整外域这一环：不排除共振

以下采用 CWGLS 的记号，但 \(D_k\) 表示双层边界算子，不是障碍。该文 p.105 明确把法向指向材料外的流体域，与本任务 \(\nu\) 相同；三维基本解是 \(e^{ik|x-y|}/(4\pi|x-y|)\)，边界积分采用物理面积。

取固定实 \(\eta\ne0\)。Theorem 2.31 与 (2.69) 给出
\[
\Lambda_D=(A'_{k,\eta})^{-1}B_{k,\eta},\quad
A'_{k,\eta}=\tfrac12 I+D'_k-i\eta S_k,\quad
B_{k,\eta}=H_k+i\eta(\tfrac12 I-D_k).
\tag{B}
\]
Theorem 2.27 对每个 \(k>0\)、\(\operatorname{Re}\eta\ne0\) 给出所需组合算子的可逆性。它通过内部阻抗问题及外域唯一性处理全部内部 Dirichlet 本征频率，而不是假定不存在这些频率。适用几何至少包括本任务全部光滑完整 CB 障碍，无凸、解析、无柄、非捕获假设。

原文 p.129 随后另列 \(S_k^{-1}(-\tfrac12I+D_k)\)，**那条**公式附有 \(S_k\) 可逆限制；本链采用 (B)，不使用该逆。原文远场归一化不需要用于 (B) 或 K1，因此不会把其远场常数移入项目 FF4 配对。

## 3. 经典符号、局部化及全球出射修正的明确接口

这是对所读演算的应用说明，不伪装成 Grubb 已原样写出本项目 \(\Lambda_D\) 的定理。

用 \(\Psi^m_{\rm cl}\subset\Psi^m_{1,0}\)。在任一壁坐标中，完整符号有齐次渐近展开，减去首项后落入 \(S^{m-1}_{1,0}\)，并允许一个 \(C^\infty\) 核。不是只有一个抽象 principal symbol 等价类而没有余项控制。

1. 局部 Helmholtz 逆取 \(-\Delta-k^2\) 的高频参数逆；其首项为 \((|\xi'|_g^2+\xi_n^2)^{-1}\)，低阶项保留 \(k^2\) 及曲率。Grubb Example 10.1 的 transmission 条件适用于椭圆微分算子的经典参数逆。Theorem 10.25 将 \(Q(f\otimes\delta_{\Gamma})\) 化为 Poisson 算子；Theorem 10.24(7) 与 10.28 允许取边界迹、法向导数及完整组合。由此得到
   \[
   S_k,D_k,D'_k\in\Psi^{-1}_{\rm cl}(\Gamma),\qquad
   H_k\in\Psi^1_{\rm cl}(\Gamma).
   \tag{C}
   \]
   平坦法向模型给出 \(\sigma_{-1}(S_k)=1/(2|\xi|_g)\)、\(\sigma_1(H_k)=-|\xi|_g/2\)；结合 (B) 即为 \(\sigma_1(\Lambda_D)=-|\xi|_g\)。这些符号的核结论另由第4节落实。
   双层直接值降至 \(-1\) 阶需要保留半跳跃项：平坦主模型的边界迹为 \(\tfrac12 I\)，从完整迹减去它后零阶主符号消失。不能把整个双层迹都称作 \(-1\) 阶。等价的几何核检查是 \(\nu_y\cdot(x-y)=O(|x-y|^2)\)。这些是 n22 应写出的具体代入，非引用中隐去的假设。
2. 高频参数逆与真实出射基本解在壁附近的差是光滑核：两者相同的椭圆 delta 奇性相消，剩余满足光滑强迫的局部椭圆方程。低频截断只改变光滑项。分别在坐标、离对角处插入 cutoff，Grubb Lemma 7.9/Theorem 7.10 保证相离支撑部分为光滑核；Ch.10 (10.41)–(10.44) 保留坐标变换和边界处的光滑余项。这里使用的是自由空间基本解的局部参数构造，不把有共振的有界 Dirichlet 逆当成外域逆。
3. 由 (C)，\(A'_{k,\eta}=\tfrac12I+\Psi^{-1}_{\rm cl}\) 为紧壁上的零阶椭圆算子。用经典参数逆，再用 (B) 中真实可逆性和椭圆正则性，得到
   \[
   (A'_{k,\eta})^{-1}=2I+\Psi^{-1}_{\rm cl}.
   \tag{D}
   \]
   参数逆与精确逆之差为光滑算子；其依据是参数逆余项光滑、精确逆将光滑数据连续地映到光滑解。Taylor Ch.I §4 给出参数逆及正则性论证；Grubb (11.68) 展示了同类“精确算子作用于光滑余项”的用法。这里不借用 Grubb (11.48) 的有界域非共振假设。
4. 将 (D) 代入 **完整** (B)，组合演算给出 (A)。所有实际出射响应都仍在精确逆中。全球出射选择不会改动 \(H_k\) 的首阶局部奇性；相对局部的完整参数逆，其额外修正是光滑的，而 (A) 中尚保留的曲率、\(k\) 及组合低阶项统一属于 \(\Psi^0\)。不能据此把 \(\Lambda_D-\Lambda_{D,0}\) 整体声称为 smoothing；改变频率本来可以改变低阶符号。

若 n22 改用 Grubb Theorem 11.17 直接引用 DtN 结论，必须说明那里的 (11.48) 与紧流形设置；单引用该定理并不覆盖这里全部实频出射外域。本卡推荐 (B)–(D) 正是为避开这项不合范围的替换。

## 4. 从符号余项到实际核、正号与面积

Taylor Ch.I (1.23)–(1.24) 的准确可用部分为：\(a\in S^m_{1,\delta}\)，若 \(m+|\beta|+|\gamma|>-n\)，其离对角核满足
\[
|\partial_x^\beta\partial_y^\gamma K_a(x,y)|
\le C_{\beta\gamma}|x-y|^{-n-m-|\beta|-|\gamma|}.
\tag{E}
\]
这里用 **壁维数 \(n=2\)、\(m=0\)、\(\beta=\gamma=0\)**，条件严格成立。所以 (A) 中的 \(R_0\) 核为 \(O(|z|^{-2})\)，常数对所有方向统一。这个明确核估计是从符号结论到 K1 所需的额外一环。

首项常数可直接由 CWGLS (2.35)–(2.36) 的核读出，不另依赖一个未核 Fourier 变换常数。离开对角，\(H_k\) 的物理面积核就是
\[
h_k(x,y)=\partial_{\nu_x}\partial_{\nu_y}
                 \frac{e^{ik|x-y|}}{4\pi|x-y|}.
\tag{F}
\]
在 \(x=y_0\)、\(y=y_0+Ez+\varphi(z)\nu_0\) 的正交切平面图中，\(\varphi(0)=d\varphi(0)=0\)。拉普拉斯首项的双法向导数为
\[
\frac1{4\pi}\left[
\frac{\nu_x\cdot\nu_y}{|x-y|^3}
-\frac{3(\nu_x\cdot(x-y))(\nu_y\cdot(x-y))}{|x-y|^5}
\right].
\tag{G}
\]
因此其首项为 **正** \((4\pi)^{-1}|z|^{-3}\)；两法向投影均为 \(O(|z|^2)\)。\(\Phi_k-\Phi_0=ik/(4\pi)+O(|x-y|)\) 的双法向导数贡献至多 \(O(|z|^{-1})\)。这只是 (F) 的系数与适用范围核对，不是另做完整秩证明。

结合 (A)、(E)、(F)，供 n22 落实的结论是
\[
K_{\Lambda_D}(y_0,y(z))=\frac1{2\pi}|z|^{-3}+O(|z|^{-2}),
\quad
\operatorname{Re}K_{\Lambda_D}(y_0,y(z))
=\frac1{2\pi}|z|^{-3}+o(|z|^{-3}),
\tag{H}
\]
均为离对角函数且对方向统一。固定几何和固定 \(k\) 即可；不宣称对任意障碍族或 \(k\to\infty\) 有统一常数。

面积必须核对：若 \(dS=J(z)\,dz\)，则 Fourier 坐标核等于物理面积核乘 \(J(z)\)。\(J(0)=1\)，切平面图中 \(J(z)=1+O(|z|^2)\)；一般只在原点正交的光滑坐标也有 \(J(z)=1+O(|z|)\)，足以保持 (H)。曲率、坐标 Jacobian、低阶同次项及可能的低阶 logarithmic 核项都包含在上述余项内，没有令它们为零。含 delta 或其导数的对角分布也没有被消掉；(H) 仅在穿孔壁片上使用。

## 5. 虚部来源的准确边界

CWGLS §2.7/(2.84) 确认其外域 DtN 的 quasi-self-adjointness，即相对于不共轭配对的转置互易；它不是 Hermitian self-adjointness。该来源及上面的经典主符号结果没有单独给出本任务的 \(C^\infty\) 虚部核与每点严格正对角定理。

因此本次不把 \(\operatorname{Im}\sigma_1=0\) 误用为 \(\operatorname{Im}_{\rm entry}K\in C^\infty\)：前者至多直接消去一阶项。n22 仍应完成原生光滑数据辐射配对到光滑核的落实、转置与伴随的识别、FF4 因子及 C054 每个壁点的 Poisson 场非零。没有新增物理入射或测量。核算子是证明中的数学对象，原实际场仍用固定系数一的同一 \(p\)。

## 6. 本地来源、访问限制与可复核字节

所有路径相对于项目根；每份新 PDF 已单次提取同名 `.txt`。主链只用上述三个作品。

| 本地 PDF | 原始 URL / SHA256 |
|---|---|
| `literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf` | 上述 Bath URL；`bacd7d051e87345c6a5f84da0956976417b857fbe82fa388f0bc2766a56e3d32` |
| `literature/papers/Grubb_Distributions_Operators_ch7_author_2008.pdf` | [dist7n.pdf](https://web.math.ku.dk/~grubb/dist7n.pdf)；`f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8` |
| `literature/papers/Grubb_Distributions_Operators_ch10_author_2008.pdf` | [dist10n.pdf](https://web.math.ku.dk/~grubb/dist10n.pdf)；`2ef47c7e11e18125a5feefe5e2574282b6fd1f64bd5a7a0e93d60343cabcfbb9` |
| `literature/papers/Grubb_Distributions_Operators_ch11_author_2008.pdf` | [dist11n.pdf](https://web.math.ku.dk/~grubb/dist11n.pdf)；`012fd16b9c5a274ed1bd262f70b528d5b48adbe1987ff6b57bd89d2847f2ae34` |
| `literature/papers/Taylor_Short_Course_Pseudodifferential_Operators_20220620.pdf` | 上述作者 URL；`2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475` |

目视核对图片：`CWGLS_2012_DtN_p129.png`、`Taylor_Short_Course_kernel_p7.png`。

检索审计：先查本地来源与共享 GM；语义 theorem search 没有返回承重命中，再窄查公共原文。Grubb 的旧 `dist7.pdf` 经网页工具访问失败，但较新的作者 `dist7n.pdf` 已直接成功取得。Taylor *PDE II* 的 SUSTech 候选 URL 返回 404，因此没有把其核估计证明算作实读。曾下载 Epstein 2006-11-29 Fields 讲义，检查目录及相关定位，保存在 `Epstein_Pseudodifferential_Boundary_Problems_20061129.pdf/.txt`，**未作本链承重来源或声称全文阅读**。Kettunen–Lassas–Ola 的机构库候选只查看相关网页片段，直接下载 SSL 失败，未用作依据。Lakshtanov 0810.3268 只打开版本页，未取其全文，未引用其定理。没有将搜索未命中解释为文献不存在。

任务／PROBLEM／当前 GUIDANCE 已读；原 task packet 的 RESEARCH_REVIEW 与 SOURCE_MAP 仅定向读取开头，非整包审计。未重读主会话已读的两源横截卡，未重做 C054 或任何原历史证明。无 actor、Goal、worker/gate、数学计算、私有 memory、根记录编辑、模型账户改变或对外发布。新增仅为本来源卡、原始来源文件及文档提取／渲染。一般 CB、原完整物理对象、FF4、六角色预算和 human-closed 方向均保持。
