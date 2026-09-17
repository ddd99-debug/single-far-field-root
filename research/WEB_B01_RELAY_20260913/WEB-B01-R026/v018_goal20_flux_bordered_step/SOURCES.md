# 准确来源与使用范围

## 用户给定/本会话实际已有来源

- S1：`sources/v017_goal20_paired_complex_correction_RESULT_original.md`，第4轮完整真场复域、真外根、全部残差包围及冻结G逆。原字节哈希在INPUT_FILES.sha256。
- S2：`sources/v016_goal20_full_dirichlet_correction_RESULT_original.md`，当前真内问题、全实管界、平衡层势的完整核和几何估计。
- S3：`sources/v014_goal20_secondary_bifurcation_RESULT_original.md`，原冻结源和完整球面相位矩阵、G无限尾逆及单位归一。定性混合源分支保留作者候选状态，本版不复审其所有祖先证明。
- 对应区间原始输出、候选、完整预条件子及算术助手均原字节复制于inputs/。本版的新近似器没有重新求任何相容根。
- 第4轮原ZIP另随本检查点原字节保留，递归包含前三轮，不虚构缺失历史内容。

## 本轮实际核对的一手标准公式

- E1：NIST DLMF §14.10，特别14.10.3，https://dlmf.nist.gov/14.10 。用于整数Legendre乘法/递推规范；本稿的新通量、伴随和非线性界不是从该网页直接引用的定理。
- E2：NIST DLMF §10.49，10.49.1、10.49.6及模平方小节，https://dlmf.nist.gov/10.49 。用于球Hankel准确有限式及标准规范。所有全尾界按S1--S3已展开式使用并在本次验算中包围。

以上网页于2026-09-15实际读取。本轮未新调用外部PDF的一般非线性定理，也未声称已完成全球优先权检索。
RESULT中第2--7节的新推导、数值门及明确未证边界由本轮承担，不静默替换来源结论。
