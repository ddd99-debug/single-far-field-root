# C141 固定前件、编制阅读范围与新旧证据

## 1. C140

仓库 ddd99-debug/single-far-field-root。
完整稿固定提交 c7189317c2cfe897a3077d80c41489dd2d02114f，前缀

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/

- PROOF.md：Git blob 63b61419cf50294e8452f50db88319f1751b18ed；43,322字节；SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0。
- DEPENDENCIES.md：Git blob a76c3ce422f570079d9b9a5520edf61d4c8e2555。

实际验收在 fd8d23eb97c6070b1a60b23fe233238d9f388389，同activation下 publication/archives/final_001/files/math/：
- ACCEPTANCE.json：Git blob e19e2e847059f5158fa26875035bc75242db5dfd。
- review_001/ACTUAL_RESPONSE.json：Git blob f1757e8eabf0fe1e84c5e2eaf14633c847b1ba7c。
- NEXT_DECISION.md：Git blob 157e32235ac1a93f9d8ac4bf05fa42fb45ea63b3；只提非轴向未来问题，未开始证明。

最终回执 c4833fd514b5d40435431caa0e02a44278c9c39e；对应 receipt_final_001/files/delivery/OBJECT_INDEX.md 提供全部对象固定commit/path/hash。正文复用candidate提交，不根据final目录名猜副本。

完整证明：
https://github.com/ddd99-debug/single-far-field-root/blob/c7189317c2cfe897a3077d80c41489dd2d02114f/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md

C140已接受：m=0全模态的单值延拓及完整尾、紧切口非零端代价的曲线刚性、轴向原参考对任意CB竞争者的唯一性。没有非轴向全m定理。其抽象Lemma 5.2可用于满足准确假设的其他一复基变量解析曲线，但那些假设须由新场证明。

## 2. 旧C048/C139/C136

C140 DEPENDENCIES中的C048 S/P及C139 PROOF/DEPENDENCIES有精确来源绑定，按实际使用提取并给验证者全正文。
C048固定于6a5d2a2dc566e78aaf92dfedae0cbd329ba58848，目录
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/。
P.md的完整全角谱/两壁能量/有限径向延拓可复用；S.md(A)的照射轴向范围不能直接扩大。本轮若用其证明取得任意d版本，应明确重建相关步骤。

C139固定同一6a5d2a2dc566e78aaf92dfedae0cbd329ba58848，目录
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/。
可用：局部解析分支、实际法向正规点稠密、全壁到材料结论。其球场公式不为非轴向椭球提供估计。

可选C136完整共焦任意入射证明，固定57502bb80d840f137bd51ef540066b5e5cbd50a4，目录
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_136/activations/20261014T200122Z/publication/archives/candidate_001/files/math/。
STATEMENT_PACKET_001.md、PROOF_PACKET_001.md、DEPENDENCIES_PACKET_001.md；实际返回按其final导航恢复。不因本清单再次列出便称本轮已独立重审。

## 3. 原始公开公式

NIST DLMF：
- https://dlmf.nist.gov/30.13 ：完整长椭球分离变量与m²项；特征值约定不同，先核对位移。
- https://dlmf.nist.gov/30.11 ：30.11.3的全m径向Bessel级数及(1-z^-2)^(m/2)，其j=2,3,4表示明确要求|z|>1；30.11.4规范系数非零；30.11.6是变量远处渐近，不等于全(n,m)统一估计。

本轮网页编制实际检索、打开并核对了这些公式条目；没有由标准资料推断已经有任意竞争者唯一性。采用其原始定理时需取得准确陈述/证明及所有参数条件；不能只引用摘要或未检查的渐近，也不为导入公式改物理规范。

## 4. 阅读与贡献边界

本次网页侧逐段读取了C140完整数学证明§§1–7（末尾重复旧任务文字不重新执行）、完整依赖、真实响应、接受绑定、NEXT_DECISION、对象导航和仓库AGENTS。没有重跑本地模型、计算或重新认证每份历史源。读到的校验记录不是自己完成全档逐字节复核；只对本次发布的任务文件另做身份检查。

MATH_NOTE新部分是完整复角Q、两族各向同性直线、全局sharp后同线限制、条件性真实壁超曲面切片链，以及保留有界非轴向相位差的推导。全部为NEW_CANDIDATE_NOT_REVIEWED；特别是H和全m传播尚待实做。已证C140结论与这些新草图分别记账。

不作全球新颖性声明。已有球、共焦、轴向结论不能当成本轮新覆盖；反过来也不能从相似标题判断全方向/任意竞争者定理已经存在。
