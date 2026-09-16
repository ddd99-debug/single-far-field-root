# 第10轮可重放说明

## 本版内容

RESULT.md包含全部新证明、准确空间、当前物理端点的实例化和未证边界。
`code/certify_uniform_geometry.py`从原始整数端点及完整数组计算本轮接受量；
`code/verify_identities.py`只检验有限有理恒等式，不承担一般紧性证明或PDE审查。

本版直接输入已包含在inputs/，不需要联网或提取登录凭据。代码只导入原区间算术/球函数函数，
不会运行旧相容根、旧两壁预测器、旧二阶主程序、GitHub写入或本地RH。
输入身份以INPUT_FILES.json的相对路径、SHA256为准；source_path只是原提取位置记录。

## 在新空输出目录重算

在本版本目录执行：

```sh
python code/certify_uniform_geometry.py --out replay_new/certificate
python code/verify_identities.py --out replay_new/identity_checks.json
```

第一程序拒绝覆盖已存在的输出目录；第二程序拒绝覆盖已有文件。
输出 `uniform_geometry_certificate.json` 应与 `run1/certificate/uniform_geometry_certificate.json` 相同，
代数输出应与 `run1/identity_checks.json` 相同。只使用Python标准库。
原助手保持512位共同二进制分母，显示小数不是权威端点。

## 明确的复算边界

本轮实际重算了新算子球、全部192项模式主控和完整尾、源/根邻域、输入尾界，
没有重新运行第9轮完整下降算法。那些前件的原始证书、代码和其依赖在随包的第9轮ZIP中，
可按其README恢复。其作者候选状态保持，不由本次哈希核验变为独立审查通过。

本版不生成新的物理零点、当前匹配形状逆、65536条数值矩阵列或一次已收缩的Newton迭代。
紧性结论来自RESULT的全算子范数极限与单位模式序列证明，有限代数检查不替代它。

## 发布状态

本轮完整本地包可重放；NOT_PUBLISHED表示没有更新GitHub分支。
第6轮远端PARTIAL_EVIDENCE保持其实际含义。原始大包只被原字节携带，不声称已全链上传。
