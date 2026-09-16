# 第9轮完整重放

本包不是F=0证书。接受量是同一个完整联合步的真实残差下降及严格非零端点；
完整当前逆、无限重复的收缩和纯平面波终端未认证。不能只保存ACCEPTANCE.json。

## 恢复前件

设V为本版本目录，archive为外层archives/中的第8轮原ZIP。需Python 3.9或更新版本；
所有新接受程序仅用标准库。不要用python -O，程序的严格接受断言必须启用。

```sh
python "$V/code/restore_inputs.py" --archive archives/WEB_B01_GOAL20_ROUND08_JOINT_MATERIAL_STEP.zip --dest restored
python "$V/code/replay.py" --inputs restored/paths.json --out replay
```

恢复器先验证原包SHA、CRC及三层包内清单，再写入新目录。21项直接依赖在每个接受程序
导入旧助手之前核验。旧root、预测器及辅助二阶主程序均不运行；不加载pickle，不访问网络。

## 前台分阶段运行

完整重放默认串行，stdout按阶段保存。受调用时限限制的前台可在同一个新目录分阶段执行：

```sh
export GOAL20_INPUT_PATHS="$PWD/restored/paths.json"
export GOAL20_RUN_DIR="$PWD/replay"
mkdir "$GOAL20_RUN_DIR"
python "$V/code/refine_material.py" --out "$GOAL20_RUN_DIR"
python "$V/code/outer_arrays.py" --out "$GOAL20_RUN_DIR"
python "$V/code/rotated_energy_moments.py" --out "$GOAL20_RUN_DIR"
python "$V/code/endpoint_root.py" --out "$GOAL20_RUN_DIR"
python "$V/code/certify_endpoint.py" --out "$GOAL20_RUN_DIR"
python "$V/code/balanced_joint_action.py" --out "$GOAL20_RUN_DIR"
python "$V/code/certify_acceptance.py" --out "$GOAL20_RUN_DIR"
python "$V/code/verify_new_identities.py" --out "$GOAL20_RUN_DIR"
```

GOAL20_RUN_DIR必须与--out相同，避免从旧run1读取上游而误称新重放。
上游输入变化时不得沿用已有下游输出。正式run2从空目录逐阶段重算全部8个最终JSON。

## 完整输出的意义

material_refined：同一个步的更窄包含区间、全部e1/e2及全尾。
outer_arrays：有限空间场的全部外径向数组，尚非独立的真内问题解。
rotated_energy_moments：192项完整旋转系数因子、核界及无限尾，含真实Dirichlet校正界。
endpoint_candidate_root：有限场的整个投影根与伴随相位，明确标记尚未加真内校正。
true_endpoint_certificate：加上整个E1r1及移动根之后的真实相位范数包围。
whole_step_action_certificate：整个Delta1上的当前导数、正几何作用和完整联合余项。
ACCEPTANCE：完整复杂外迹与固定相位的下降/非零判据，所有整数端点可读。
identity_checks：有理正交/投影/系数身份自检，不替代一般PDE证明。

REPLAY.json列出实际字节比较。outer_arrays的elapsed字段只出现在stdout，属于非确定时间诊断；
不把stdout时间差说成证书差异，也不声称两次是不同审查者。全部其他研究状态见RESULT/HANDOFF。
