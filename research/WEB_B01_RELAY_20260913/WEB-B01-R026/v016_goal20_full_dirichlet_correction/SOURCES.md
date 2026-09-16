# 来源与适用范围

## 当前原字节

INPUT.json逐项给出字节数、SHA256和Git blob。
- sources/R026_v015_RESULT_original.md：候选定义、源与当前内外缺陷关系；本轮未把它的点检查当全壁上界。
- sources/R026_v015_HANDOFF_original.md：实际第2轮断点及未验收范围。
- candidates/candidate_M256.json：唯一使用的冻结系数；不是已验证的双零记录。
- inputs/v014_complete_certificate_original.json：严格a,b,alpha,beta常数区间。
- inputs/v014_interval_helpers_original.py：只导入整数区间和球函数辅助函数，未执行旧求根器。
- inputs/v015_M256_point_certificate_original.json：只作新全角球在mu=1的包含反检验。

第2轮完整ZIP按原字节随本轮增量保留，含前轮的完整证明/生成代码/原输出。未重造旧证据。

## EXT1：标准层势前件

Matteo Dalla Riva, Paolo Luzzini, Paolo Musolino,
“Multi-parameter analysis of the obstacle scattering problem”, arXiv:2110.05393v2.
https://arxiv.org/abs/2110.05393
https://arxiv.org/pdf/2110.05393

本轮实际核对§2定义及Theorems 2.1–2.2的层势PDE、出射性和跳跃；其S=-exp(ik|x|)/(4pi|x|)，
本稿G=-S，所以外侧双层迹为+I/2+K_G。文中外域取负侧记号，未将内外侧混淆。
本稿没有使用它Theorem2.3的不同组合系数来声称数值逆界；当前实lambda的可逆性由RESULT§2–3单独证明。
原文解析文本完整覆盖这些公式。web PDF截图和文件下载在本轮失败，未使用OCR或声称看到未渲染图像。
其文本公式足以核对这里所用符号。没有复制整篇论文进研究包。

## 新证明的责任范围

法向弦比、全积分压缩常数、Chebyshev球验算、密度尾和实际外相位根的数值界均由本版给出，
不归因于外部论文。标准层势正则性用于迹与PDE识别，未用它隐去任何数值常数。
本轮未核查全局新颖性；没有独立子代理或非作者审查。
