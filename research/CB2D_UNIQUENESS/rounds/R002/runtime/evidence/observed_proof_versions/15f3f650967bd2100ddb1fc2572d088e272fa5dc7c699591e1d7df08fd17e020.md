# R002：量词与文献核对

RH_MODE=RETHLAS_ONLY。以下是原文核读及适用范围审计，不是一般 CB2D 的外部证明。原题始终先固定任意 k>0、d，且入射为系数一的 exp(ik d·x)。数学测试函数不等于新增测量。

## arXiv:2610.12206v1

Liimatainen–Lin–Ola，*A Schiffer-type inverse obstacle problem for the planar Schrödinger equation with a single measurement*。原文：[arXiv HTML](https://arxiv.org/html/2610.12206v1)。PDF 与提取文本已保存在 downloads/M/，真实检索返回见 runtime/M_literature_quantifiers_0.json。

核读 Definition 1.1、Theorem 1.2、Remark 1.4 及承重证明 §§4.2–4.3。其设置是有界 C∞ 区域 Ω；D_j 紧含于 Ω，为具有有限个光滑边界分支的有界开障碍物，Ω\cl(D_j) 连通，而 D_j 本身不必连通；q_j 为相应闭流体域上的实 C^{1,α} 势，0<α<1；0 不是相应 −Δ+q_j 的 Dirichlet 特征值。每一固定配置对存在非零 f∈H^{1/2}(∂Ω)，使该 f 的 Neumann 数据相同蕴含障碍相同。Remark 1.4 明确允许 f 依赖两个配置。

证明对不同障碍构造配置相关 CGO 边值 f_h，利用几何选出正相位差区域，比较多项式 h^{-6} 上界与指数 exp(2c/h) 下界，再选足够小的 h。它不是对任意预选 f 的结论，也没有证明本题固定平面波就是该 f_h。Corollary 1.3 使用完整 DtN，更不等于单份原数据。这里仅把此文作为量词和方法范围诊断；没有把其定理或 CGO 估计导入当前证明。

## arXiv:1009.1262

Savina，*On non-local reflection for elliptic equations of the second order in R² (the Dirichlet condition)*。原文：[arXiv](https://arxiv.org/abs/1009.1262)。本地全文为 lanes/N1/downloads/Savina_1009.1262.pdf 及 .txt；PDF 页首同时保留 arXiv v1 日期和其正文日期，不称其为最新版本。

M 核读提取文本 1–260、382–1159 行；包括 Theorem 3.1 的完整 §4 证明及 §5 的特殊情形。Theorem 1.1 的通常奇反射是 Laplace 方程、非奇异实解析曲线及充分小邻域的结论。Theorem 3.1 的正式设置写为代数曲线，算子 Δ+a∂x+b∂y+c 的系数实解析，解在反射曲线附近满足零 Dirichlet 条件。证明先要求局部 Schwarz 函数及其逆非退化，并要求两条特征线交点位于可单值投影的连通复曲线片内；随后通过保留端点的轮廓变形得到点到路径的积分项。其“in the large”表述仍须沿相应多值函数的合法域解释，不能据此穿越任意光滑内壁。

对 Helmholtz，A=B=0、C=k²/4，故 AB−C=−k²/4≠0。对平面波规约 Δv+2ikd·∇v=0，仍有 AB−C=−k²/4；规约并没有变成 harmonic reflection。N1 的直接 Riemann 公式和逐阶计算保留了非局部反射项，并给出了 Schwarz 分支点处的精确消去例子。

本文 §5.1 从某积分消失推出解及导数沿路径同时消失的简短推断，不作为本轮承重证明使用；非零核并不单独排除特定数据的积分消去。本轮仅使用已独立逐式重建的局部公式与明确的适用域，不导入“所有特殊解均不可消去”的强化读法。解析外壁也不使内壁获得 Schwarz 函数。

## 其他真实检索与使用边界

原生 search_arxiv_theorems 已多次调用，真实返回保存在 runtime/M_*search*.json 和各角色 raw/ 中；大量结果属于多入射、尺寸限制或其他问题，未导入。Ramm 的作者原文 697.pdf 已下载并全文核读，其外层势等式延拓到壳内后与原始内侧积分值相混的具体断点见 math/M_LAYER_CONTINUATION_AND_INCOMING_001.md；这项审计不证明原题为假。

X1 核读 Dong–Jeon–Vita arXiv:2311.06846v2 的 Theorem 1.6 和完整 §4.3：其完整球形邻域、无临界零点、完整零集包含及可逆 hodograph 条件，在当前交接点未满足。它不填补遗漏材料扇区。

所有外部结果均未替换原题的固定 k,d、单位幅度、两相、完整壁、全部共振核或出射条件。全文下载作为本地核读证据；对外发布由主管依出版边界处理，不自动上传第三方全文。

## R002 交叉域文献的最后范围

Jarnicki--Pflug, Cross theorem, arXiv:math/0102136v1，原始 PDF 与全文提取在 references/cross/。M 完整读取八页，包括全部六步主定理证明；其中经典无奇点 Theorem 4 引用 Nguyen Thanh Van--Zeriahi 1991，未给出该定理的完整证明。有限主源检索没有取得 1991 正文。因此没有导入该 cross 延拓/最大全纯包络定理。M013/M014 只直接证明显示的相对次调和势在隐藏分支满足 h1+h2>1，作为全域延拓路线的精确诊断。此缺失本身不被写成原题为假的证据。
