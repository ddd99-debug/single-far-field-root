# 准确来源与读取范围

## 项目原件（保持作者候选/计算检查状态）

- [R025] `sources/R025_JORDAN_RESULT_original.md`：原 `research/WEB_B01_RELAY_20260913/WEB-B01-R025/v001_jordan_index/RESULT.md`，Git blob `23346ddd8b1addb84dd835f9ceec8b86dc797ed3`。本次使用§1–4的几何目标、正Fourier识别、完整主振幅/紧余项与物理逆，以及§5–6的依赖和径向公式。远端固定读取SHA为1362f50855041b9506a5b96a18ef6ee3ddfebb15；承重段另分段回读。
- [R022_PHASE] `sources/R022_PHASE_RESULT_original.md`：R025所用的相位版全次数Hankel/Legendre余项原稿，保留其完整字节；不与其他R022同号主题混合。
- [v023] `sources/v023_RESULT_original.md`、`sources/v023_HANDOFF_original.md`：第10轮完整原件，用于端点、当前场、已排除的强—弱配对和后续断点。
- [v014] `sources/v014_RESULT_original.md` 以及 `inputs/constants_original.json`：固定辅助常数的准确规范和原证书，不重新求根。
- 第8–9轮当前材料步、相位几何、源/场近似和完整端点误差按 `INPUT_FILES.json` 的16项SHA256原字节绑定；其全部原证明/程序/raw可从随包第10轮ZIP递归恢复。新程序逐项验证直接输入，但不声称重新运行了所有旧程序。

## 本次查询的一手公开资料

- [EXT1] NIST Digital Library of Mathematical Functions, §10.49，尤其式10.49.1、10.49.6、10.49.17–18。URL: https://dlmf.nist.gov/10.49 。用于准确球Hankel有限式及全正平方和；新的系数比/径向误差在RESULT中推导。
- [EXT2] J. Dölz, H. Harbrecht, M. Multerer, “Solving acoustic scattering problems by the isogeometric boundary element method,” Engineering with Computers 40 (2024), 3651–3661. DOI:10.1007/s00366-024-02013-y；URL: https://link.springer.com/article/10.1007/s00366-024-02013-y 。本次读取HTML中的层势定义、W=-partial_n D符号和Maue弱式。RESULT的点态弱奇核公式另行完整推导，不把文章的弱形式无证升级为点态表达。没有使用其数值算例或其他未核对定理。

本轮没有阅读/分析公开PDF文件；没有调用OCR、独立子智能体、RH或其他本地研究控制器。引用不是独立审查的声明。
