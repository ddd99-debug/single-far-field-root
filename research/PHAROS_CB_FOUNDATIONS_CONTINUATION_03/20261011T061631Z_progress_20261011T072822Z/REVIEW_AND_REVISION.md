# 实际审查与修订绑定

MAIN_02 的技术审查为 native sub13，已先看作者论证；不是新的非作者独立重建，不算终审。完整审查随快照原样上传。

审查时 MAIN_02 SHA-256 为 34c5b64614221ac2df2a6f20a541ce0da8c57882f6ee6b525d22b1f89c54564e（审查原文记录）。07:28 冻结版为 7c6166b3f0231defcf307652970a43cc6f14c781a9738273e88f3430f55e86c0。

审查指出并已在冻结正文修正：
- 反检验中的 f0 明确取单个光滑 Fourier 模，而非任意 L2 单位向量。
- 轴向 a 取单位向量；圈范数使用 dtheta/(2pi)。
- 使用 I+P_S K 可逆时，保留 0 notin S。
原审查与修订后正文是实际保留的材料；本包没有伪造一个审查前版本或逐字 diff。

MAIN_01/02、N round5/round6 初稿和 X RESTRICTION_TEST 在 07:28 均不是 native 接受事实。X round7 完整作者候选后来在 round8 经作者检查和文字澄清后原生验收；后续提交版本、逐字 diff、实际回执、完整 verifier 日志及读回正文位于 post_snapshot_acceptance/9186596065d1c965。该子目录为 07:49 后补证，明确晚于本冻结快照，不改写原 FACT_GRAPH_READBACK。
