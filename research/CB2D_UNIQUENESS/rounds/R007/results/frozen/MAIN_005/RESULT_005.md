# R007 MAIN005 交付

Terminal verdict: CHECKPOINT.

2026-10-18；原 main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf；problem cb2d/CB2D-R001-20261016；RH_MODE=RETHLAS_ONLY。不重置 2026-10-18T21:21:40.818543Z 截止，不修改旧编号结果。

实际完成了 B003 与 C005 冻结报告的全文合流。两包 91 项字节绑定一致。完整推导在 PERSONAL_DERIVATION_005.md，范围和最终路线判断在 CONFLUENCE_004.md。

最强新增源关系为

    K_src=-i(q_-,bar q_-)/(2bar tau), L=Q K_src,
    delta=jK_src,2-K_src,1,
    N=delta L1/K_src,1, Q=bar tau/tau  (q_-!=0).

这是实际源迹的分解，修正了此前过宽的“没有源分解”解读。保留 Fhat=F-i nu B_wall/2 与实际零历史 F 的区别、nu=n+m 的真实到达比较、完整源弧与相反 total-log 修正。K_src 不是全局两壁转移 K_tr。所有分母条件明确保留。

我又将该关系代入 MAIN004 折叠／三次演化，并推导

    dot Dcal=QJ_c[-delta+(j(Y1)-j(c))K_src,2],
    dot H_m=-kappa H_(m-1)+QH_(m+1)  (m>=1),
    H2=-i f_t/(2bar tau^2)+i f bar tau_t/(2bar tau^3).

这些新作者计算定位实际剩余：物理边界导数尚未成为混合状态邻域内受控的解析泛函，增加有限喷流仍未闭合。反射图代换要求跨到尚未证明的共轭内侧；代入实际速度只返回原方程。局部延拓也不删除原 S 的入口端或原 mu 质量。

C005 的 08a156fb299064096347f1d460adeb5d9668d4f2d19d9b79990753bc83051ade 首报仅支持 exact B003、final MAIN004 的指定局部计算，层级 AUDIT_FINDING_ONLY。其首报在新 main 稿之前冻结，没有修补或全链 M/N2 接受。本稿的新增合成／喷流／说明是 AUTHOR_RESEARCH_NOT_RECHECKED。旧 R005 C 只保留其原同源/S/原 mu 正 mixed 见证范围。

| 义务 | 状态 |
|---|---|
| 角点尾与角点共存 | 保留；未证 corner nullity |
| 正规混合 | 精确局部条件结论和新源迹分解；未排除质量 |
| 非正规混合、坏分母、其他端 | UNRESOLVED |
| M、一般 N2、原 CB2D | UNPROVED |
| X2 | NOT_COVERED |
| RETHLAS_VERIFIED、HORIZON_LEAN_VERIFIED | NOT_COVERED |

**唯一第一开放箭头：** 完整原两壁固定源系统排除同一实际 S、原 mu 的正混合质量见证，并保留全部源和端项。

**一个决定：** 有界冻结这里已经实算并由非主导 C005 挑战的源正规提升／原质量排除机制，交协调者收尾。当前包没有提供可立即付清所列状态域、喷流估计或原始测度连接的不同输入。不是普遍 no-go，不启动下一轮，不发起整题审查。

七项交付为 PERSONAL_DERIVATION_005.md、CONFLUENCE_004.md、RESULT_005.md、READ_LEDGER_005.json、STATE_DELTA_005.json、DEPENDENCY_GRAPH_005.mmd、CHECKSUMS_005.sha256。完整证明及具体失败通过同一 native MCP memory 追加，实际返回保存于 runtime。原壁、不同 q_-/q_+、固定 k,d、单位 p、两相、E/Ec/J/log、实际到达整数、全共振核、隐藏流体与原 S/mu 均未替换。

未新建模型／角色、Goal、服务；未 Git、辅助照明、自由密度匹配、整题 verifier 或 Lean。协调者的 Goal 暂停、进程停止、发布和远端字节回读不由本角色执行，也不宣称已完成。
