# C018：完整一阶候选的 root 验收边界

RETHLAS_VERIFIED（仅本节精确辅助定理）；原始问题 UNRESOLVED。

实际独立 verifier 返回 correct，critical_errors=[]，gaps=[]。root 完整阅读提交的陈述、完整证明与内嵌区间代码，实际从 REQUEST.json 提取代码并在独立目录重跑（工具回执 71b66a，exit 0）。重跑输出与提交声称的输出逐字节相同，SHA-256 为 f8980385485ea88745e405a3a64d45f0b11da287f665d93f29afba6dee34fa9e。返回陈述与请求陈述完全相同，raw response 的文本及 structuredContent 相同；完整绑定保存在 ROOT_ACCEPTANCE.json。

被接受的结论是：以 j1 的前两个正根构成的两个球为辅助障碍，以 q0=j1(kr)(omega1+i omega2) 为辅助整入射，可以构造真实光滑实法向速度及 Helmholtz 第一变化 W，使 W-(exp(ikx·d)-q0) 出射，并在两个完整球面（含法向导数为零的极点）满足 W=-v partial_n q0。证明保留完整平面波、所有角模和无限尾，没有以有限投影替代入射。

这是线性化的完整物理切向问题，尚不是任何非零参数处的实际运动障碍族。基点入射 q0 不是原始系数一平面波。验收没有证明二阶可解、非线性延拓、到达平面波终点或任何原始一般唯一性结论。一般原题物理缺口本次尚未关闭。后续齐次空间分类、二阶约化及路径 tilt 不在这份 verifier 的接受范围内。

没有调用 Lean 编译这一数学命题；没有 HORIZON_LEAN_VERIFIED 声称。所有角色要求本机 gpt-6-astra / ultra，有效 backend 身份未独立验证。原 Goal 保持 active；此局部验收不是 Goal 完成。

后续更正（2026-09-12 07:02 UTC）：native 在用于二阶定量计算的证书中发现 v1 的复合舍入表达式不足以保证极小解包围修正量的外向舍入，已改为逐步区间运算。root 实际比较 v1/v2 源码，差异只在 den、xcore、xtail、core_error 四个可选解包围量及末尾换行；先前一阶存在性所用的逆矩阵、全尾收缩界及 block_delta 均未改变。v1 原请求、原响应和重跑输出保留；不把它的附加解包围数值提升为已验证二阶输入。root 已实际重跑嵌在二阶完整请求中的 v2 代码及非线性代码（29ea55，两者 exit 0），v2 完整输出 SHA-256 为 91976aaa0a6d21327488226f586e3d867d52f774ce8ba65a414dc849e302a046。新的二阶候选须依据自己的实际独立响应接受，不能借用本一阶 verdict。
