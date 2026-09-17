# 第8轮完整复算

这不是F=0证书；最终接受门只接受RESULT明确列出的重建、域和联合余项上界。
需要完整恢复包，不能只保存ACCEPTANCE.json或少量标量。全部旧根/旧二阶/旧预测器main均不运行。

## 恢复准确前件

解压本包至新目录，令V为本版本目录。原round7 ZIP在外层archives/。

```sh
python "$V/code/restore_inputs.py" --archive archives/WEB_B01_GOAL20_ROUND07_MATERIAL_GEOMETRY_JACOBIAN.zip --dest restored
D=restored/round06/WEB_B01_RELAY_20260913/WEB-B01-R026/v019_goal20_current_source_jacobian
O=restored/round07/WEB_B01_RELAY_20260913/WEB-B01-R026/v020_goal20_material_geometry_jacobian
```

恢复器先验证原ZIP SHA、CRC和全部清单，再写入新目录，不覆盖旧版本。
INPUT.json列明当前包和主要文件身份。

## 完整验算，只需Python标准库

使用新空目录replay；生成的中间数组只允许同输入/同权下恢复，不能换文件后沿用。

```sh
python "$V/code/reconstruct_joint_step.py" --r6 "$D" --r7 "$O" --out replay/reconstruction --stage all --approximants "$V/data/linear_approximants_original.json"
python "$V/code/certify_joint_material.py" --r6 "$D" --r7 "$O" --step replay/reconstruction/joint_step_reconstruction.json --fields "$V/data/generated/joint_fields.json" --out replay/joint_material --stage arrays
python "$V/code/certify_joint_material.py" --r6 "$D" --r7 "$O" --step replay/reconstruction/joint_step_reconstruction.json --fields "$V/data/generated/joint_fields.json" --out replay/joint_material --stage evaluate
python "$V/code/certify_joint_outer_root.py" --r6 "$D" --material replay/joint_material/joint_material_certificate.json --out replay/joint_root
python "$V/code/certify_joint_phase_domains.py" --r6 "$D" --material replay/joint_material/joint_material_certificate.json --root replay/joint_root/joint_outer_root_certificate.json --out replay/phase_domains
python "$V/code/verify_joint_identities.py" --r6 "$D" --out replay/joint_algebra.json
python "$V/code/verify_acceptance.py" --run replay --out replay/ACCEPTANCE.json
```

`--stage all`可一次执行材料数组和评价；前台时限环境可用上面两个阶段。
若evaluate因前台时限中断，重新执行同一命令；每个已完成的组成数组绑定step/fields哈希。
必须使用本次恢复的准确父输入，且不得修改缓存；在全新输出目录执行才能完整重算所有数组。
本轮run2确实从新目录生成数组，不以复制run1结果冒充重放。

五条有限解列仍是不可信近似，接受时重新检查完整带状残差、全部头尾耦合和完整函数误差。
`--refine-scalar-rows`是可选的同一步标量相关包围，不是正式材料证书必要条件，另目录保存。

## 可替换近似的生成

以下需要mpmath/numpy/scipy，仅生成猜测。生成舍入不进入证明；上面的标准库验算器重新包围。

```sh
# 不给--approximants时会生成五条点近似，但仍必须通过其后完整残差检查。
python "$V/code/reconstruct_joint_step.py" --r6 "$D" --r7 "$O" --out generated_linear --stage all
python "$V/code/generate_joint_fields.py" --r6 "$D" --step replay/reconstruction/joint_step_reconstruction.json --out generated_fields --stage prepare --start 0 --end 512
python "$V/code/generate_joint_fields.py" --r6 "$D" --step replay/reconstruction/joint_step_reconstruction.json --out generated_fields --stage first
python "$V/code/generate_joint_fields.py" --r6 "$D" --step replay/reconstruction/joint_step_reconstruction.json --out generated_fields --stage second
```

prepare可分0:128、128:256、256:384、384:512，严格同一输入、同一M和精度。
local_matrix_cache.pkl仅可由本机这个生成器创建，不能载入外来pickle；它不作为接受证据，未打入包。
最终两个512项系数、点迭代日志及源/几何有理中心在joint_fields.json中全部保留。
替换新近似后必须重新运行全部接受程序，不能混配旧e1/e2证书。

## 重放状态

REPLAY.json实际比较20个共同最终JSON，全部字节一致；包含完整几何系数、五个径向数组、
七个组成数组和最终材料/外根/域接受记录。近似生成器未二次运行，不宣称其字节重放。
stdout因分阶段超时恢复不宣称全部相同。所有工作为同作者检查；独立审查与本地RH未运行。
