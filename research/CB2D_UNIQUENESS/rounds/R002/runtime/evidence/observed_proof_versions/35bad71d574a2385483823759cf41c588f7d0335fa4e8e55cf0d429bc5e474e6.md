# R002 有界 Horizon 接力：指数相容关系排除真正极点

状态：PREPARED，尚未启动 Horizon、Lean 或模型形式化角色。当前 RH_MODE=RETHLAS_ONLY。本文件请求监督器在真实角色容量允许时，使用已安装的原生 Horizon 做有界 setup/dry-run；本主控不安装、重启或修改共享配置，也不创建 Goal。若没有空槽或原生干跑不可行，保留 NOT_COVERED 即可，不使用替代服务。

## 数学价值与已核对来源

这是 M_GLOBAL_LOG_LIFT_004.md 第4节的核心局部步骤：实际源商 R=4pi V/H 原先仅亚纯；exp R=P 且 P 非零后，必须排除每个真极点，才能获得整条归一化零曲线上的实际对数提升。该步骤连接必要行列式与真正的两相位零场，具有独立的承重作用。

L 的独立 FIRST_REPORT.md F节已完整重建这一论证，首报冻结 SHA256 为 98f6bc5bde69e222353f0a4ad2fa4a9aa8bfae33909a67fac7ddf9a7f410e96c；其审查对象 M004 SHA256 为 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea。这是 scoped AUDIT_FINDING_ONLY，不是整个 CB2D 的 RETHLAS_VERIFIED，也不是双重完整目标终审。

## 精确的最小形式化命题

固定实数 rho>0、整数 m>=1，以及复函数 h,g，它们在开圆盘 B(0,rho) 上全纯。假设 h(0)!=0，g 在该圆盘处处非零。则不可能有

    exp(h(z)/z^m)=g(z) 对所有 0<|z|<rho 成立。

这是一个具体有限阶极点的排除命题。不得把“指数不能有极点”本身作为公理或不透明前件。不得假设目标 CB2D、两壁排除、曲线归一化或 M004 全结论来证明这个局部命题。h 的全纯性和 h(0)!=0 正是一个 m 阶真极点的显式局部定义；g 的全纯非零性正是实际 P 的已知性质。

建议命名 no_true_pole_of_exp_eq_nonvanishing_holomorphic。Lean 签名须由原生干跑按当前 mathlib 的真实 API 确定；此处不伪造已经编译的 Lean 声明。允许使用标准复导数、指数链式法则、连续性、幂和有限阶极点局部表达的基础定理，必须列出实际 imports 和 #print axioms。

## 完整证明蓝图

在穿孔圆盘中，令 f(z)=h(z)/z^m。对 exp f=g 求导并利用 exp f=g!=0，得到 f'=g'/g。由商和幂的导数公式，

    z h'(z)-m h(z)=z^(m+1) g'(z)/g(z).

两侧都有 z=0 的连续延拓：h,g 全纯使其导数连续，g(0)!=0 保证右侧分母在0附近不消失。沿任意非零 z趋于0，左侧趋于 -m h(0)，右侧趋于0。故 m h(0)=0，与 m>=1 和 h(0)!=0 矛盾。此证明不需要 Picard、本性奇点分类或亚纯函数的全局形式化。

## 准确的接口与未形式化部分

若此最小命题 Lean 通过，可在非形式数学中应用于亚纯 R 的任一假定极点：其局部表达 R=h(z)/z^m 满足上述 h(0)!=0，而 g=P∘nu 是全纯非零函数。得到 R 无极点。除非另行完整形式化，否则“亚纯局部表达”“归一化曲线”“实际散射源”“所有零点上的全局拼接”“椭圆焦点限制”仍是非形式证明，不能继承该 Lean 标签。

## 原生执行边界

监督器拥有 Horizon setup/dry-run。建议该依赖最多45分钟，包括编译与公理审计；不得超过本轮 HARD_END 2026-10-16T11:45:52Z，且不得挤占尚活跃的四角色容量。任何模型角色仍须真实 gpt-6-astra / ultra，明确保存配置和实际返回。当前 M、X1、X2、N2b 四槽均占用，本请求不授权另起第五角色；等待真实释放后再由监督器决定原生启动。

已知安装证据由监督器持有：Horizon v0.1.5、commit c8885e05f1d0dff40f727ec45d5238b3c80b6336；Lean 4.34.0-rc2、mathlib 85e3a25e006c35636f0e53b0e9296caca2685bc0。不得称“最新版”。本主控未读取外部安装目录或配置。

交付应包括实际 setup/dry-run 输出、精确命题签名、源码、构建日志、#print axioms、源码哈希和明确的成功/失败/未完成状态。禁止 sorry、admit、隐藏公理、语义替换和收费后备。即使此命题达到 HORIZON_LEAN_VERIFIED，原始 CB2D 仍为 UNRESOLVED，整个问题的 verify_proof_service 仍 NOT_COVERED。

## 最终执行状态追加（保留原 PREPARED 请求）

监督器已完成已安装原生 Horizon init、task add、dry-run，实际输出复制在 runtime/HORIZON_DRY_RUN_RECEIPTS.json。没有模型形式化、Lean 构建、公理检查或并行子会话。主控在完整分支研究停止时决定保留 dry-run / NOT_STARTED，不为填充时间启动小型引理任务。没有 HORIZON_LEAN_VERIFIED；本文件仍仅为精确最小命题交接。
