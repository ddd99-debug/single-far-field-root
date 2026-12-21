# 可追踪的输入、计算和复现

## 冻结基线

本轮从 [354610ecaf8ee792af4fcc517a0e072402396cfd](https://github.com/ddd99-debug/single-far-field-root/tree/354610ecaf8ee792af4fcc517a0e072402396cfd) 起步。[题面](problem.md) 与该提交的 HM/problem.md 逐字节相同。[中文任务](prompt.txt) 与本轮提交的任务文件逐字节相同。旧任务仅作背景，没有启动旧 Goal。

* [基线定位表](baseline.tsv) 给出 90 个来源别名、固定版本链接和内容指纹，涉及 66 个 Git 路径。[回查表](source-checks.tsv) 同时给文件全体和实际取用字节的 SHA-256。物理行摘录按整行带换行计，不能把它的哈希与整份 JSONL 的哈希混淆。证据入口的定位不等于每个旧定理都重新独审。
* [HM 物理缺口](../cb3d-hm-20261220/physical-gap.md) 第 5 节和 [HM 审核](../cb3d-hm-20261220/audit.md) 是实投影及出射端反查的起点。核对了 [双室](../cb3d-hm-20261220/review-rooms/manuscript.md)、[同体](../cb3d-hm-20261220/review-same-02/manuscript.md)、[W5](../cb3d-hm-20261220/review-w5/manuscript.md) 的原稿、回执和绑定。在冻结 Git 树上另对照这三个 binding.json 所列的各 9 个文件，27 个散列一致，三份请求中的命题和证明分别与正式文件一致，且均出现在对应的实际审核提示里。这一步只复核来源。没有拿到可任意套用的真实孔口数据。
* [HT 单点端点](../cb3d-ht-20261220/author/spectrum-endpoint.md)、[G1](../cb3d-ht-20261220/author/spectrum-germ.md)、[单侧射线](../cb3d-ht-20261220/author/pressure-ray.md)、[局部旋转](../cb3d-ht-20261220/author/one-patch.md) 仍按作者稿读取。尤其不能把 [tilt](../cb3d-ht-20261220/review-tilt/manuscript.md) 的判定移给其他文档。[本轮单点证明](review-critical/manuscript.md) 直接包含所用估计。
* [FIX 的量词顺序](../cb3d-fix-20261219/quantifiers.md) 用来核对固定体、固定盒和随阶数换几何。[本轮反查](physical-gap.md)分别说明了这些量词的作用。
* [其他背景文件](background.tsv) 记录三份历史对照摘取和阅读文献时的本地文件散列。历史涡旋和 Hessian 对照没有作为本轮定理前件。失败下载和检索服务的 HTTP 错误均无数学证明作用。原有的第三方全文没有复制到此包。

## 用到的背景文献

1. S. N. Chandler-Wilde 与 D. P. Hewett，[Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens](https://arxiv.org/abs/1407.6863)。平屏单层算子的 Fourier 表示和强制性可对照该文的定理 3.1、1.7。本轮[屏与薄极限作者稿](author/mt-spectrum-20261221/sp-screen.md)给出所需估计，相关送审稿另写明缩放和相互作用条件。
2. A. Kirsch，[The domain derivative and two applications in inverse scattering theory](https://doi.org/10.1088/0266-5611/9/1/005)。整壁形导的 Dirichlet 数据可对照定理 2.1。[本轮形导](review-sparse-02/manuscript.md) (D1) 从实际物理域拉回，并使用从材料指向流体的法向。
3. M. S. Baouendi 与 L. P. Rothschild，[Harmonic functions satisfying weighted sign conditions on the boundary](https://www.numdam.org/item/AIF_1993__43_5_1311_0/)。[曲壁符号引理](author/mt-20261221/signed.md)只以半空间调和函数结果为比较，另行证明了带自身假设的曲壁版本。
4. [单点回执](review-critical/verification.json)列出审读时核对的边界正则性和 Rellich 资料。[球谐展开](https://dlmf.nist.gov/10.60)仅在对应版本所用的变量和收敛域中引用。更多原文链接保存在各次公开返回记录。

## 如何在离线包中复验

解压后在根目录使用 Python 3.11 或更高版本执行

~~~text
python -I -B -X utf8 verify-package.py
~~~

该命令只读、仅用标准库。核对文件全集、SHA-256、原生输入和回执，区分未投、传输失败与真实判断。校验清单不自含且不含 ZIP 本身，ZIP 另由冷回读逐个对象核验。外部旧稿链接在离线状态下需另有冻结版本。

另可按 [十个程序的复算说明](replay/README.md) 复演。它们包括有理数、区间、符号递推和一个预期失败。浮点原图重演见 [cost-probe](author/mt-cost-20261221/cost-probe.md)，原始数组见 [cost-run.jsonl](author/mt-cost-20261221/cost-run.jsonl)。原图的 $D=1/4$ 只在这一组诊断中使用。谱的 [Ritz 输出](author/mt-spectrum-20261221/sp-ritz-output.txt) 不包含所需完整下界。数值残差、矩阵条件数或有限阶符号符合均不能证明同远场。

[原生输入映射](native-inputs.tsv) 将每个原生问题的 data 文件和 blueprint 映射到包内逐字节相同的 statement 和 manuscript。后者含证明正文。原始请求、返回、错误、复审、输入提示和文件绑定各在对应分区。运行过程的私有日志只保留绑定内的哈希。[原生文件表](native-files.tsv) 包含创建的问题、事件、失败路线、证明步骤和审核报告。部分早期记录描述的是当时的工作假设，按版本和时间查阅。作者工作站的组稿程序保留作溯源，离线校验不执行这些程序或发起新的服务调用。

[离线校验器](verify-package.py)核对 [作者文件表](author-files.tsv)、原生文件表与原生输入映射的覆盖和散列。对有正式裁决的每份 return.json，还要求相应子账本有同一条返回记录，并与父账本的全部回执逐条配对。JSONL 总记录数包含作者侧的数值试算，原生记录数只计 native 目录。校验器验证包内一致性，不能独立认证私有日志、外部旧稿或数学结论。若需确认文件来源，应另对照 GitHub 冻结提交中的相应对象。

另见 [PC2 与 PA4 的纯有理数核算](parabola-check/README.md)。程序按原方程逐次反解齐次项，分别使用 36 组和 96 组样本。PA4 的第一条零系数条件已预先施加，因而这组复算只核后面的多项式。证明中的归纳、不等式和全部频率的论证仍需直接审读。

少量早期合稿包含指向原作者文件名的相对链接。为了保留原稿及原始提示的字节，[21 个定位页](review-links.tsv)放在相应分区，标明所指文件及其 SHA-256，离线校验器逐一核查这些定位页。它们不属于原生审核输入或输出。审核绑定里的文件与这些导航页面互不替代。
