# 来源、新颖性与实际覆盖

本包是独立解析推导，没有 numerical certificate、native/verifier 调用或数学最终接受。局部唯一结论已经存在于文献，不能当成本轮新颖性成果。完整证明中的法向管常数、非嵌套零延拓细节及两个抽象映射反测试是本次写出的论证文本，不宣称优先权。

## 完整读取的一手来源

Plamen Stefanov、Gunther Uhlmann，*Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*。出版元数据为 Proceedings of the American Mathematical Society 132 (2004), 1351–1354，DOI [10.1090/S0002-9939-03-07363-5](https://doi.org/10.1090/S0002-9939-03-07363-5)。本次实际完整读的是作者主页提供的三页 preprint，而非声称获得四页出版社终版。

- [作者 Purdue PDF](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)：完整三页、所有正文与证明和参考文献已读。原请求的 stefanov 路径实际重定向到 stefanop 路径。
- 私有原 PDF：`sources_private/stefanov_uhlmann_author.pdf`，87790 B，SHA `8d027c83aada9bc51b6819af120183555514df6285ddc206be6aaf6fa1c55f89`。该原文留私有，不纳入本包原创文本的公开许可或全文导出。
- [作者所在研究机构的出版记录](https://researchportal.hkust.edu.hk/en/publications/local-uniqueness-for-the-fixed-energy-fixed-angle-inverse-problem/)核对期刊年卷页和 DOI；该元数据不替代原证明阅读。

准确相关范围：原文处理 C2 紧障碍、连通补集、固定频率与固定入射方向的完整远场。其 Theorem 1 使用共同上下包围障碍之间的体积小性；随后明确给出任意固定障碍附近的单值法向图局部唯一。Proposition 1 把可能被困的公共外部区域纳入差异域，避免把个体外部连通误当公共外部连通。引言也明确指出导数注入不能直接推出所需隐函数结论。本包不复制该体积证明，而独立给出沿法线的一维谱估计及 H1 零延拓论证。

作者 preprint 的散射场展开和内外集合记号存在可辨识的书写不一致；本包始终采用 U=p+s，公共外部为明确的开集，差异域为 D2\closure(D1)，没有依赖这些记号的字面错误。论文引用的 Colton–Kress/GT 书中相关页本次未另读，因此没有把其差异域 H1_0 论证当未展开黑箱；本包 Section 3 单独证明所需近似。

## 只作定位或有限范围阅读

- [Sincich–Sini 2008 期刊页](https://www.aimsciences.org/article/doi/10.3934/ipi.2008.2.301)用于核对后续局部稳定性文献及 Stefanov–Uhlmann 书目信息。本次没有完整读该稳定性论文，不采用其定量稳定性或改进体积常数作为本稿定理。
- c011 `hidden_overlap/uniform_physical_collar/STATEMENT.md` 完整 13 行，1513 B，SHA `6c9289add177e2bb25a90b46d3d8cc86d9381acb092961393dfea0b65ffd6a07`；其 PROOF 27457 B，SHA `77e8257f2e09a07bfbce780d12aeac1f230b77147c2c7163fc15a192962607d2`，本次完整核对原创 deduction 前 40 行并查看了附带 M61 开头。第一次组合输出被截断，故不把它算作本轮重新完整审读整个 M61 附件。
- c011 的常数是一个给定 pair 的所有 hidden components 与 visible exterior 间的分离距离，不是同一参考障碍整个族的统一法向图半径。本包不使用 c011 或 M61 为证明前提。当前图邻域内无 hidden common exterior 由 Section 2 直接证明。

## 真实检索失败与未覆盖

AMS 的文章页在 web 工具返回不可安全打开，随后其 PDF 返回 HTTP 403；没有将失败页当证明来源，也没有声称读到出版社终版。作者主页 PDF 正常下载并校验。搜索页、研究社交站转载和博士论文仅用于定位，没有被当成核心定理的数学依据。

未检索穷尽所有局部唯一性文献，未确认本稿具体管半径常数的新颖性。未验证任何正在运行的 native 输出，未检查新作者的 complex-k 物理桥，未改历史材料。原问题的任意几何竞争者仍超出本局部谱隙论证；没有借源文中的局部结论声称完整 Schiffer 型单测量问题已解决。
