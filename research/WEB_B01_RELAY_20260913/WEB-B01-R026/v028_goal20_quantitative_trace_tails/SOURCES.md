# 精确来源与使用范围

本轮是同一作者的新推导与计算。原研究前件保持 AUTHOR_CHECKED_PARTIAL_RESULT/CANDIDATE；没有独立审查。

## 项目前件

### [S14]
`sources/v027_RESULT_original.md`
SHA256: `3f090e77dc9ac41f45afb76644cfccb73d897df489eb2d0e1eb7324556becd76`

`sources/v027_HANDOFF_original.md`
SHA256: `7dddd0e592911e1ae9297e6a5b16411a1badc682b179b69f94aac8711edb25de`

### [S11]
`sources/v024_RESULT_original.md`
SHA256: `3e0333adfce3951ce250b5f70049b6e4c8badc37611f95670447fd6fb54d96ca`

`inputs/same_phase_certificate_original.json`
SHA256: `ef63309980a9483e1d133d1a72337ec578ba935f3e8775188ebbe872c6e2e1c4`

### [R025]
`sources/R025_JORDAN_RESULT_original.md`
SHA256: `15cb396c3576333b4b9098523961ca0c8d87f1aacf44a0154b5d8a82bb7af28b`

### [R022_PHASE]
`sources/R022_PHASE_RESULT_original.md`
SHA256: `56fbae24dce8e8a11eaf0b7a313469f23e259ea65d57c5e915f9008fd815c044`

[S14]提供当前未闭合的真实高块目标；[S11]提供同一个当前端点的真实域与径向上界，
[R025]提供完整物理迹/Hardy识别；[R022_PHASE]提供全模式规范背景。本轮不把其未定量O符号当作新数值界。

## 外部一手来源（2026-09-16实际读取）

[EXT1] NIST Digital Library of Mathematical Functions, §10.49(i), (iv).
URL: https://dlmf.nist.gov/10.49
使用球Hankel准确有限式、球Bessel j_n²+y_n²正平方和规范。新v_n的全算子高尾界不是该网页定理。

[EXT2] NIST DLMF, §10.53, spherical Bessel power series.
URL: https://dlmf.nist.gov/10.53
使用完整j_n幂级数；本稿偶系数递推从归一化ODE推导，完整奇部不删除。

[EXT3] NIST DLMF, §5.8, Wallis product.
URL: https://dlmf.nist.gov/5.8
用于sqrt(n+1/2) binom(2n,n)/4^n趋于1/sqrt(pi)；有效差界由本稿比值乘积证明。

[EXT4] NIST DLMF, §18.12, classical generating functions.
URL: https://dlmf.nist.gov/18.12
用于Legendre生成函数及正Laurent式；同相位全算子求和与截点是本稿推导/接受。

本轮检索到的其他Toeplitz文献摘要不作为有效余项速率或PDE引用；未核对正文的结论没有使用。
