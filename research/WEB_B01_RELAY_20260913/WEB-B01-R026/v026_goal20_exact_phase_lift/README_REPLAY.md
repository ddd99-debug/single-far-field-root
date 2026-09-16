# 第13轮完整复算

本目录提供当前端点的连续输入坐标证书及整个头—尾提升。它不是完整 PDE Jacobian 或 F=0 证书。
恢复本轮接受量不需要重新运行前12轮求解器：全部直接输入位于 inputs/，逐项身份在 INPUT_FILES.json。
原第12轮完整 ZIP 另在本恢复包 archives/ 中原字节保留，供检查整条物理前件。

## 运行

在解压后的本版本目录内，使用标准 Python 3（无需第三方库）：

```bash
python code/replay_all.py --out /一个不存在的新输出目录
```

也可分阶段运行，每个 --out 指向尚不存在的目录：

```bash
python code/certify_phase_lift.py --out /tmp/round13_new/lift
python code/certify_structured_transfer.py --lift /tmp/round13_new/lift --out /tmp/round13_new/structured
python code/verify_identities.py --out /tmp/round13_new/algebra
```

不要将 --out 指向包内已有的 run1 或 run2 子目录覆盖旧输出。

`certify_phase_lift.py`：用固定圆上的 Laurent 系数直接计算所有128×128连续输入系数，
保留12阶计算之后的二项式/对数完整尾、512项几何区间以后的全部输入尾及端点到生成中心之差。
输出5份JSON：全部 Laurent 幂、中心与真实端点矩阵及参考基变换、所有比较条目、全图列界和主证书。

`certify_structured_transfer.py`：用向外三角逆识别旧输入矩阵的右坐标因子，并验证原131维候选
在该坐标通道上的预条件误差。它核对原矩阵、逆、右端与步的SHA，保留原数组证书的作用域。
输出2份JSON，包括全部参考逆与坐标误差矩阵。没有把原6.769e14逆范数称为真实PDE逆。

`verify_identities.py`：136组有限代数检查，包括80组有符号整数卷积、24组包含常数行的反演检查
（各28个正行）及32组Schur剪切/源坐标恒等式。一般结论的证明在RESULT，不由有限测试外推。

## 范数与完整尾

临界输入使用 |u0|²+sum_(n>=1)n|un|² 的 H^(1/2) 能量范数，并使用原同一个相位水平K。
这不是第10轮已排除的强重建/弱输出拼接。新图Z_N的所有高频均由Wiener代数及完整无穷和控制，
不是只计算(163,127)见证项。该见证项仅证明图确实非零。

原R025目标识别用于给出已存在的J；新的能量论证将其逆界量化为sqrt2。
完整物理尾、当前D_HH逆、Schur反馈和非线性收敛仍未认证。

## 实际重放与发布

run1/run2的8份JSON、3份stdout逐字节一致，见REPLAY.json。它是同作者复算，不是独立审查。
一次45秒前台多阶段命令在第一阶段完成之后中断了第二阶段；第二阶段当时没有最终JSON，
随后单独重算。所有当前接受输出均完整产生并在第二目录再次复算，不接受中断状态。

当前GitHub工具目录只有读/搜索动作，本轮没有实际写请求或提交。publication/记录真实只读HEAD，
本地版本或包内LATEST不能被解释成已经更新远端。原源码、输入及此前版本不覆盖。
