# 第7轮完整复算入口

## 状态

本轮未发布到GitHub。完整恢复包保留第6轮原ZIP字节，含该轮尚未全部上传的源近似、完整数组和旧依赖。
本轮的结论仅为：一个当前真几何方向的完整导数、同范数必要比值>5983和对应的完整秩一逆。
不等于新的F=0，不等于全部当前几何列或完整非线性逆。不要只保存ACCEPTANCE.json。

## 恢复准确输入

从本次ZIP解压得到版本目录V和archives/里的原round6 ZIP。执行：

```sh
python "$V/code/restore_parent.py" --archive archives/WEB_B01_GOAL20_ROUND06_CURRENT_SOURCE_JACOBIAN.zip --dest restored_round06
D=restored_round06/WEB_B01_RELAY_20260913/WEB-B01-R026/v019_goal20_current_source_jacobian
```

D是下列程序的--input。它不读取聊天记忆、联网资源或未供应的证据。恢复器先核验原ZIP哈希、CRC和164项清单。
使用新的输出目录replay；不要覆盖run1/run2或旧版本。

## 接受程序：只需Python标准库

```sh
python "$V/code/certify_geometry_trace.py" --input "$D" --approx "$V/data/geometry_direction_M512.json" --out replay/trace
python "$V/code/certify_material_layer.py" --input "$D" --approx "$V/data/geometry_direction_M512.json" --trace replay/trace/geometry_trace_certificate.json --out replay/material
python "$V/code/certify_geometry_response.py" --input "$D" --approx "$V/data/geometry_direction_M512.json" --material replay/material/material_layer_certificate.json --weight 9.95 --out replay/response_H --phase assemble
python "$V/code/certify_geometry_response.py" --input "$D" --approx "$V/data/geometry_direction_M512.json" --material replay/material/material_layer_certificate.json --weight 9.95 --out replay/response_H --phase evaluate
python "$V/code/certify_geometry_response.py" --input "$D" --approx "$V/data/geometry_direction_M512.json" --material replay/material/material_layer_certificate.json --weight 1 --out replay/response_real --phase assemble
python "$V/code/certify_geometry_response.py" --input "$D" --approx "$V/data/geometry_direction_M512.json" --material replay/material/material_layer_certificate.json --weight 1 --out replay/response_real --phase evaluate
python "$V/code/certify_geometry_border_action.py" --input "$D" --analytic replay/response_H/geometry_response_certificate.json --real replay/response_real/geometry_response_certificate.json --approx "$V/data/geometry_direction_M512.json" --out replay/action_final
python "$V/code/certify_rank_one_geometry.py" --input "$D" --action replay/action_final/geometry_border_action_certificate.json --dual "$V/data/geometry_dual_67.json" --approx "$V/data/geometry_direction_M512.json" --out replay/rank_one_final
python "$V/code/verify_geometry_algebra.py" --input "$D" --out replay/algebra/geometry_algebra_checks.json
python "$V/code/verify_acceptance.py" --run replay --out replay/ACCEPTANCE.json
```

外场程序分assemble/evaluate只为前台工具时限；同一输入的径向缓存含哈希身份和权值，不能换输入后沿用。
`--phase all`在无前台时限的环境可一次完成。所有复数实/虚部均按系数Schwarz处理。
H=1的几何列误差是全C0误差，不声明由此得到Chebyshev-l1正则性；H=9.95的误差确实是全加权l1球。

## 近似生成器：仅产生可替换数据，不是证书

需要mpmath/numpy/scipy；生成数据仍须通过上面的全部接受门。

```sh
python "$V/code/generate_geometry_direction.py" --input "$D" --M 512 --dps 130 --out generated/geometry_direction_M512.json
python "$V/code/generate_geometry_dual.py" --input "$D" --out generated/geometry_dual_67.json
```

受限前台可把第一个生成器分成四段prepare，row-start/row-end依次为0/128、128/256、256/384、384/512，
然后`--phase solve`。matrix.pkl只允许使用同一程序本地生成的缓存，绝不加载未知pickle。
临时512x512矩阵不在交付包内：它完全由固定输入和代码重建，不承担接受结论。
最终512个出射系数、220个方向系数、全部生成迭代日志和输入哈希在data/与logs/。

## 原始输出、重放和失败记录

最终接受路径是run1/trace、material、response_H、response_real、action_final、rank_one_final、algebra。
run2含另一目录的同输入最终重放。REPLAY.json列出逐字节比较；stdout带计时/分阶段恢复，不声称全部相同。
早期action/、rank_one/等记录不是最终接受入口，见FAILED_ATTEMPTS.md。
原始证明、所有数组和旧完整ZIP共同构成可恢复证据，不以哈希、标量门或作者重放代替独立审查。
