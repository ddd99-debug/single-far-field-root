# R025 来源与使用范围

## 冻结正文

1. `sources/R022_PHASE_RESULT_original.md`：附件相位稿，Git blob `d96b0d05457f8d263313ac04147a765c2238b697`。完整§2给任意固定复紧集的全部球Hankel/Legendre主项和O(1/n)余项及其导数；这些是本稿直接承重的特殊函数估计。其§4的近球Neumann满射不作为本稿新全局满射的前提。
2. `sources/R023_ATTACHED_RESULT_original.md`：附件双壁稿，Git blob `e18054c2a20bdd520f9e77ce227dca5a8f98bdaa`。用于共同参考球消元、完整正常链式式及范围比较；新无近球小性步骤在本稿§2--4证明。不是远端`6c2acd...`的同号另一原件。
3. `sources/R024_PHASE_SCALE_RESULT_original.md`：`v001_phase_scale`完整附件原稿，Git blob `9a096d952374887720d11dbb3ba008b18b3e9781`。已完整读取，仅用以识别尚未完成的有限极限接纳及近球范围。本稿不调用其增广Newton作为新满射前提，也没有把其尺度定理自动推广。

所有来源由INPUT的字节数、SHA-256及Git blob绑定。只做内容核验，没有运行旧代码。原件保留其原日期、数学候选状态与历史发布文字，不据此推断本次发布状态。

## 本次外部核对

- NIST DLMF §10.49，公式10.49.1和10.49.6：球Hankel的精确有限式。
  https://dlmf.nist.gov/10.49
- NIST DLMF §18.12：经典正交多项式生成式，特别Legendre生成函数。
  https://dlmf.nist.gov/18.12
  本次实际读取HTML。没有重新运行旧模式求解器；本稿的全复紧集余项仍引用上面的完整R022证明，不把DLMF的单个公式当作整个新算子证明。
- Paul M. Gauthier and Fatemeh Sharifi, *The Carathéodory Reflection Principle and Osgood–Carathéodory Theorem on Riemann Surfaces*, DOI 10.4153/CMB-2016-051-1。
  https://doi.org/10.4153/CMB-2016-051-1
  本次搜索取得出版社摘要中关于Jordan域共形映射的闭包同胚延拓陈述；直接DOI页打开失败，没有取得全文。这里只引用其明确陈述的经典平面Osgood–Carathéodory结论作为基础定位，不导入未读的Riemann曲面推广。解析正规边界的局部延伸由本稿§2的拉直和Schwarz反射说明。

## 基础定理与新证明的边界

使用Riemann映射、Jordan域边界连续延拓、Schwarz反射、光滑闭实曲面的Dirichlet出射唯一性、Helmholtz唯一延拓和基本Fredholm指数稳定性。均明确作用于本文所列的平面域/三维真实外域。没有使用复旋转外域唯一性，没有假设待证的边界传播逆。

一般Jordan目标的正Fourier同构、全模式指数0与真实PDE去核的组合、非小相位域上的稳定性及具体二次几何均在本稿完整展开。未完成全球文献优先权审计，不作全球新颖性声明。代码只检验列明的精确代数义务，不替代这些分析证明。
