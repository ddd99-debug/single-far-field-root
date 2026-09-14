# R022 来源与准确使用范围

日期：2026-09-14。作者读取，不是独立审查。

## 固定项目输入

- 输出分支开始及提交准备时均实际读得2687559312ad98be5ee56457a68b8eebda935714；同SHA的LATEST确认仍指R020。新R022路径在该SHA的查询返回404。R021是本会话已读完整附件，尚未据此声称远端已发布。
- R020完整原文作为sources/R020_RESULT_original.md保留并绑定原字节，仅用于定位“特定场域不等于任意载荷逆”的前段结论；本稿的协变无极点证明不要求重跑其程序。
- 当前附件R021/v001/RESULT.md已全文读取。其近球/共焦参考响应及尚未完成的非共焦接口用于方法比较；本稿不使用其整个共焦谱证明作为新定理前提，不重算其检查。
- 历史来源：research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_038/native_phase_024/A.md，ref=4bb6c4d5158b7ab438e3005011f223e639820ead，Git blob=906c8fade76bb4a7934f6a63fffb38a39c1a23ff。实际读取并复用§1的纯几何与旧(c)边界、§2完整轴正则jet计算、§3–4体力/normal trace步骤、§6完整正宽度系数等价。§5的临界传播在本稿用新的直接Volterra证明展开，不将未读取的附录概述当作承重黑箱。
- 上述C038完整原文可在固定历史SHA原路径读取；本包没有声称另存其完整字节副本。它仍保持原项目候选状态。

## 本批核对的一手标准来源

D. Koyama, Error estimates of the DtN finite element method for the exterior Helmholtz problem, J. Computational and Applied Mathematics 200 (2007), 21–31.
https://doi.org/10.1016/j.cam.2005.12.004

检索返回出版社HTML正文。核对Theorem 1的固定实k、光滑真实外域、紧支撑L2强迫和唯一outgoing H2_loc解，§2精确球面DtN变分等价，以及式(29)的固定域H2先验估计。支持到达内壁的L2载荷按有界域变分问题和同一估计的密度极限处理。不使用有限元误差定理，不运行FEM，不称重新核验其全部参考文献。

NIST DLMF §10.49，尤其10.49.17–18。
https://dlmf.nist.gov/10.49
完整球Hankel模平方正逆幂和用于Re(T_k)<0。它是标准全次数身份，不是本稿新结果。

NIST DLMF §18.9。
https://dlmf.nist.gov/18.9
只核对普通Legendre递推背景。正文没有从有限特殊函数采样得出匹配逆。

## 新证明与未使用工具

解析Fredholm的局部有限Schur补、水平实平移协变排除内部奇点、端带Schur行列式反射，以及完整Volterra的紧性/物理零核论证在RESULT直接展开。未使用未读的复谱/共振定理；没有把复旋转C_zeta假定为H1上的有界相似变换。

本批未分析PDF；无PDF截图内容作前提。未使用独立代理、RH、Rethlas、Horizon、Lean或旧solver，无全球优先权声明。
