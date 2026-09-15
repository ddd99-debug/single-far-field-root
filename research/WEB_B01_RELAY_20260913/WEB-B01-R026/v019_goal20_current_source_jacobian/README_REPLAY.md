# 第6轮复算与公开范围

## 重要区别

本轮 GitHub 发布范围为完整 RESULT/HANDOFF、全部新主程序、标量接受区间、源单独变化的完整原始证书及短原始日志。**完整区间多项式数组、384项源近似系数和旧依赖尚未全部上传；远端整包复算未就绪。** 状态为 PARTIAL_EVIDENCE，不以源码或哈希替代这些缺失字节。完整文件均在本轮实际生成的 `WEB_B01_GOAL20_ROUND06_CURRENT_SOURCE_JACOBIAN.zip`，从当前研究回复取得。不要只保存SCALAR_ACCEPTANCE.json。

`SCALAR_ACCEPTANCE.json` 是512位整数区间向外投影到25位十进制的选定接受量，不是整个PDE证书。`python code/verify_scalar_acceptance.py`仅以准确有理数重验其有限门；PASS不代表重新计算源场、全数组或独立审查。

## 完整ZIP的结构

- `data/current_sources.json`、`current_a_source.json`：实际使用的384项有理近似；生成器只产生猜测。
- `dependencies/WEB-B01-R026/`：必要旧程序、原始整数证书、候选、预条件子与伴随数据。只导入助手，不运行旧root/predictor main。
- `run1/`与`run2/`：全部16份最终JSON，包括重新生成的径向中间数组；REPLAY.json列明逐字节比较。
- `logs/`：实际运行日志。前台超时后使用已完成缓存继续；因此不声称所有stdout相同。
- `INPUT.json`和`CHECKSUMS.sha256`：准确输入和最终包内身份。

## 从完整ZIP重放

以下命令在本版本目录执行，使用新的输出目录；接受程序只需Python标准库。建议先逐项核验INPUT.json和CHECKSUMS.sha256。

```sh
python code/certify_source_fields.py --approx data/current_sources.json --out replay/source_fields
python code/certify_source_a.py --approx data/current_a_source.json --out replay/source_a
python code/certify_direct_layer_moments.py --field-cert replay/source_fields/source_fields_certificate.json --out replay/moments
python code/certify_current_source_jacobian.py --approx data/current_sources.json --field-cert replay/source_fields/source_fields_certificate.json --a-approx data/current_a_source.json --a-cert replay/source_a/source_a_certificate.json --moments replay/moments/direct_layer_moment_certificate.json --weight 9.95 --out replay/jac_H
python code/certify_current_source_jacobian.py --approx data/current_sources.json --field-cert replay/source_fields/source_fields_certificate.json --a-approx data/current_a_source.json --a-cert replay/source_a/source_a_certificate.json --moments replay/moments/direct_layer_moment_certificate.json --weight 1 --out replay/jac_real
python code/certify_current_source_border.py --analytic replay/jac_H/current_source_jacobian_certificate.json --real replay/jac_real/current_source_jacobian_certificate.json --out replay/border
python code/certify_source_nonlinearity.py --jac-dir replay/jac_H --moments replay/moments/direct_layer_moment_certificate.json --source-border replay/border/current_source_border_certificate.json --out replay/nonlinear
python code/verify_current_source_algebra.py --out replay/algebra
```

Jacobian程序允许恢复本次同一组输入产生的径向缓存；不允许在更换源系数或权之后沿用缓存。新目录重放最安全。源生成器依赖mpmath/numpy/scipy，仅用于生成可替换近似；不作为验收门，生成器的计时字段也不要求逐字节重现。

完整结果仍是混合线性系统及源单独变化的余项。当前非球几何导数和混合余项未闭合，不接受任何新F=0。
