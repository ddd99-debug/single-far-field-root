# 第19轮完整有限复算

## 准确范围

本增量认证第18轮剩余物理减参考差的**外壁部分**在全部 n>=128 高输入及实际高校正上的作用。内壁部分、完整 Schur 和非线性闭合不在本次接受范围。

原点、原源、原 p_O、T、Pnu 和原高空间不变。频率1..20使用合法内側连续系数圈，21..386保持原单位圈；原负Laurent频率和真正出射虚部均保留。

## 运行条件和命令

Python 3.11 或更新版本，仅标准库。所有本次算术输入已在本版本 inputs/ 中保存原字节；所有来源身份在 INPUT_FILES.json。无需网络、NumPy、旧ZIP、旧节点重算或本地研究服务。
从本版本目录选择一个全新的输出目录执行：

```sh
python code/replay.py --out /tmp/goal20b19-outer-bridge-replay
```

也可从仓库根执行：

```sh
python research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_physical_bridge_v001/code/replay.py --out ../goal20b19-outer-bridge-replay
```

两个组件有限终止，前台执行，保存 stdout、stderr、退出码及代码哈希。非空目标拒绝覆盖。程序不安装包、不读凭据、不发布、不启动 watcher 或 RH，不执行任何父研究主程序。

## 实际输出

准确分数是依据，显示小数不是输入：

```text
complete_outer_physical_reference_dual_norm8_upper 0.0065523399753917040857226605627486764...
complete_outer_bridge_on_actual_high_correction_upper 0.000019955629051871666449729770577139...
complete_outer_bridge_on_actual_high_rhs_upper 6.8177865944654064476786573211631...E-14
remaining_inner_physical_reference_budget 0.453514662517401354032498633889...
MAXIMUM_FEE_ROW 163
STRICT_GATES 21 PASS
INNER_BRIDGE_AND_FULL_SCHUR_NOT_CERTIFIED
EXACT_FINITE_CHECKS 788 PASS
```

`unstructured_full_test_allocation_pass=false` 是同一算子界不分频时的粗充分门；它单独保留，不属于21个新方法必需通过门。粗界不是实际反馈的下界。

## 完整数值与复算

`run1/acceptance/outer_physical_bridge_certificate.json` 保存完整匹配迹差、实际/参考乘子、合法小圈、全部无限模态几何和、259行原测试范数与Pnu传播、矩阵/右端费用及剩余预算。
原259×386测试矩形在 `inputs/outer_tests.interval.txt`。它不是汇总或哈希替代。

两个组件在两个新目录各完整执行一次，4个组件退出码为0。两份数值JSON及四份stdout/stderr共六组实际逐字节一致；数值原件完整保存在run1，第二套相同JSON不重复导出，第二套日志在replay2_logs。REPLAY.json记录每组身份。

21项算术门与788项有限回归均为同作者执行，不是独立PDE审查。一般全模态证明见RESULT，父PDE前件继续保持原作者状态。标量复算成功不等于独立重放整条历史PDE证明。

## 导出

根PUBLISH_MANIFEST.json恰好覆盖其余全部非目录成员，均在授权WEB根。网页没有push或发布回读；EXPORT_READY/PUBLISH_PENDING不表示已上传。
