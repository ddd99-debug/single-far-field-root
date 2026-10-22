# R007：实际审查范围

所有下列确认均为 `AUDIT_FINDING_ONLY`，指向各自冻结正文。它们不是 Rethlas 整题验收、Lean 形式化或 M/N2 全链重建。首报在作者后续合流前保存，后续新增证明不继承旧首报。

| 被查对象 | 实际非作者报告 | 准确范围 |
|---|---|---|
| recovery/SOURCE_ENDPOINT_ERRATUM，1cfbcd4637adf5033ba79fcc17c1debda24e165d3f6d5672341a13760c323c43 | C_001 / ERRATUM_FIRST_REPORT | 固定切点、完整源下端点及整圈项的符号、两相和固定图重叠；正规单侧领圈上的导数公式。没有源排除 |
| R007 A001，7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5 | R1_CONTACT_001 / FIRST_REPORT | 限定的实际局部接触与两相运输，不含全局混合质量 |
| R007 A002 早期版 d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc | R1_REFERENCE_002 / FIRST_REPORT_002 | 只指向早期版本；不能覆盖最终增加 |
| R007 A002 最终版 113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21 | C_REFERENCE_003 / SOURCE_THEOREM_FIRST_REPORT_003 | 完整源参考运输及坐标整延拓，含商式分母、全零块和单侧域限制 |
| R007 B002，8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb | R1_B_CONTINUATION_003 / FIRST_REPORT_003 | Δ≠0 正规领圈的完整历史 ODE 与局部解析继续；无原 μ 排除 |
| R007 A004，1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633 | C_SINGULAR_004 / FIRST_REPORT_004 | 好扇区二/三重冻结型、限定原 μ 覆盖、有限局部对应及指定开弧继续；不把可测集变为弧 |
| R007 MAIN004，707a755834287d7b28b44f31a20f40581faa19319d5b7a2315df7847343fe75c；B003，e1b800c05e1d31de7f75836e4a1180452966b66c48de6b7e520c7259fa7f96e0 | C_SOURCE_CLASS_005 / FIRST_REPORT_005，08a156fb299064096347f1d460adeb5d9668d4f2d19d9b79990753bc83051ade | 完整源 fold/cubic 公式、实际迹 N 因子分解、反射与源 jet 的精确消去及其域缺口；局部 cap 只保质量。未新增全局源估计 |

早期 A002 正文及其增量稍后才完整送达 MAIN004；MAIN003 当时报告的缺读保持不变。B003 使用的是 MAIN004 的 27973 字节工作快照；其原件、hash 和到 33084 字节最终版的差异保存在 `input/working_snapshots/MAIN004_FOR_B003/`。C005 随后独立读最终两稿，不把这项新检查倒写为 B 当时已经读过最终稿。

C 的两份去留意见是独立于首报的 `NONLEADING_ROUTE_CHALLENGE_004/005`。C004 后又实际开展 B003 的不同源类攻击，并取得 C005 检查，不能把 C004 的建议当作本轮自动停止信号。原 main 的最终个人合成另列在证明清单中；若其中出现新证明，该新证明仍是作者研究，不继承 C005。

C 自写的 anchored-K 路线说明、报告内的解释性扩充，以及任何 reviewer-authored 修补，没有获得该审查者自身的独立验收。R005 C 继续沿用历史准确范围，本轮没有两份新的完整 C/M/N2 主链重建。

没有成熟完整 M/N2 或 CB2D blueprint：完整分支重建数为零，整题验证提交数为零。不以若干局部首报拼接冒称完整分支验收。
