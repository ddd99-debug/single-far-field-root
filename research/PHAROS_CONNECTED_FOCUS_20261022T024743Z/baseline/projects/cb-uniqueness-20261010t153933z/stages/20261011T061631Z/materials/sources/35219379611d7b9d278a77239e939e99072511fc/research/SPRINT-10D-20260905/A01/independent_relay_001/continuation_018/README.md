# C018：真实一阶插入之后，二阶物理尾仍未决定

**原始单平面波完整类别唯一性 / 精确物理反例：UNRESOLVED。一般物理缺口本次尚未关闭。** 本次完成了实际新的推导、反例路径攻击、全尾区间计算和独立验证；不是原题完成，也不以辅助定理数量评价进展。

合同 A_INDEPENDENT_RELAY_V1_20260908，Device A，本机 gpt-6-astra / ultra；有效 backend 身份 UNVERIFIED。固定 k>0、d∈S²、系数一平面波、完整复远场及原始全部 C∞ 障碍类别均保持，详见 ORIGINAL_STATEMENT.md。B 始终暂停。此包只新增于 C018，先前成果冻结保留。

## 实际跨过和没有跨过的箭头

实相位辅助起点的双球障碍不能以所述可微方式插入完整平面波；真实 verifier 已检查该受限阻碍。随后改用复偶极子起点 q0=j1(kr)(omega1+i omega2)，实际证明了完整一阶插入：所有角模、全部极点、实速度、真实出射场均成立。这说明先前实相位阻碍不能直接封死复相位路线。

紧接着的二阶攻击保留了整个内部源再现和完整远场导数关系。新的独立验证接受了：对这个辅助起点及指定仿射入射路径，全部一阶齐次自由度只有一个实径向参数；二阶全问题等价于一个明确完整序列 x_l 的快速衰减。其余角向配对、极点条件以及物理源密度导数都可严格重建。这份等价定理**没有决定 x_l 是否快速衰减，因此尚未得到二阶场**。

针对实际完整一阶解的区间计算给出 x_20>7×10^14，若有二阶运动则无量纲内墙加速度范数>7×10^13。有限的大数可以属于一个光滑函数，不能据此宣称失败。随后还推导并实际测试了保持终点 p 的复偶极子倾斜路径；它可改变两个非快速尾方向。该自由度必须保留，仿射路径的有限加速度界不能提升为所有入射路径的统一阻碍。

下一物理检查已写成无须猜参数的完整条件：独立作者推导用 J_l=x_(l+2)-(w_(l+2)/w_l)x_l 消去允许的倾斜方向；存在修补参数当且仅当 J 快速衰减。完整有符号卷积及 Borel 检查输入已保存。实际 J 的快速或非快速衰减均未证明；低阶系数与高阶尾控制的端点振幅、虚部差及两墙差可能抵消。这就是本次充分探索后仍未跨过的箭头，见 NEXT_PHYSICAL_TEST.md。

即使该二阶问题得到肯定解，真实非线性运动及持续到系数一平面波终点仍需证明；否定解也只排除指定辅助路径，不能覆盖一般障碍。没有把球对、嵌套、局部运动或特定入射路径当成原问题的附加假设。

## 可复核的接受范围

| 材料 | 实际状态 | 不覆盖 |
|---|---|---|
| native_phase_001/scoped_continuation/ | RETHLAS_VERIFIED：明确实相位、同心球范围 | 一般复相位物理对 |
| root_reproduction/first_order_v1/ | 实际 correct；完整一阶存在性，原始 v1 请求和输出保留 | v1 附加极小解包围量不作为二阶输入 |
| root_reproduction/second_order/ | RETHLAS_VERIFIED：修正后的完整 C1/C2 等价及有限必要量 | x 的衰减、二阶存在、非线性路径、原题 |
| independent_author_audits/、TILT_REPAIR、NEXT_PHYSICAL_TEST | 有完整作者推导及失败记录；NOT_FRESH_VERIFIED | 不提升为独立验收结论 |
| physical_degenerate_base/ | 精确辅助入射双球、非零共同散射；作者级 | 不是系数一平面波反例 |
| shape_all_mode_probe/、dipole_full_tail/ 中有限计算 | 明确 diagnostic；拒绝的 v1 舍入反演亦保留 | 不是无限范围或不收敛证书 |

root 完整阅读独立验证的陈述、证明和内嵌代码，并实际独立抽取重跑。二阶请求 SHA-256 为 5bd3d6fe3409456585f703c834b4bedbf70d873971e2b6e715fb300b45bd389b；完整证明为 8985ed1b484bdf6686bb817b8be1a0eff2d9188d01b1069ccbb5f8e34926c03d；实际原始响应为 58d7c4f00a330f126b0c7aeb5633c24f00590e906b32f426bcc60977ac1c08dd。返回陈述逐字相符，原文本与 structuredContent 相同，correct、errors=[]、gaps=[]。详见 ROOT_ACCEPTANCE.json。

root 重跑修正版两程序均 exit 0：完整一阶区间输出 SHA-256 91976aaa0a6d21327488226f586e3d867d52f774ce8ba65a414dc849e302a046；非线性区间输出 2036c6fb6507fedcd48d1285c8116832abe6071d92765b6be08cb125dde3b5b6。代码输入哈希和完整输出字节均与 native 相同。旧证书复合舍入缺陷、修订差异及接受边界见 ROOT_PHASE_002_FIRST_ORDER_ACCEPTANCE.md；没有隐藏失败版本或修改 verifier verdict。

## 运行、文献与复现

新原生 lead 先保存初步判断，再读指定 B 内容；文件名早期枚举、后续接力暴露均如实记录。Phase 1 实际 exit 0；同一 UUID 01a09429-b8f7-78d0-977a-047ebcf47f70 的 phase 2 实际于 2026-09-12T07:10:35.462565Z exit 0。退出仅表示该次原生运行结束。原 Goal 未完成。没有启动 B、没有购买或使用重置卡、没有安装升级、没有额外收费 API、没有合并。

使用现存 Python 标准库，未安装数值库。在 root_reproduction/second_order/ 下先运行 nonlinear_sources/certify_tail_core.py，再运行 NONLINEAR_INTERVAL_CERT.py，即可复现两个实际证书。proof 中保留完整源码、级数余项和全尾界。有限诊断各有自己的代码及实际输出；不要把其 precision 或 cutoff 解释为严格证书。

Rethlas 887cc46427636bbdd235160a112f9a30ae81d040、Horizon c8885e05f1d0dff40f727ec45d5238b3c80b6336 与实际远端比较一致；本地已有改动保留，verifier 8092 健康，native Horizon doctor exit 0。Lean 4.34.0-rc2、mathlib 85e3a25e006c35636f0e53b0e9296caca2685bc0 仅检查环境，**没有数学形式化、Lean 定理、公理审计或编译成功声称**。详细环境及输入绑定见 CONTRACT_INPUT_RUNTIME.md。

实际一手文献阅读区分：Stefanov–Uhlmann 的共同包络体积限制；Honda–Nakamura–Sini 的双边界 nowhere-analytic 假设；DLMF 精确公式；Pauls–Frisch 的 Borel 方法与证明说明。没有将受限论文定理当成一般结论。LITERATURE_SCOPE.md 和 native_phase_002/PUBLIC_SOURCE_AUDIT.md 标出版本及阅读范围。

此目录是选择性公开数学证据，不是整个 native 工作区镜像。私人会话日志、原生 memory、下载全文、原始检索封包和配置不公开；它们仍在本机保留。公开 source 拷贝保持原字节，SOURCE_EXPORT_MANIFEST_* 绑定来源，完整原生 checksum 只适用于私有工作区，不冒充此公开导出清单。RESUME.md 给出实际终止状态与下一输入。
