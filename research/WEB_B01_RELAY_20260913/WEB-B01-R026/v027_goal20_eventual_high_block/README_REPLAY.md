# 第14轮恢复与接受范围

## 直接重放本轮

本轮新接受程序仅需Python标准库。所有直接输入和完整来源已在本版本内；不必重新运行前13轮的PDE生成器。

```bash
python code/certify_tail_limit.py --out /tmp/goal20_r14_replay/limit
python code/verify_operator_identities.py --out /tmp/goal20_r14_replay/identities
```

输出目录必须不存在，避免覆盖历史输出。相对本版本根目录运行上述命令即可。
`certify_tail_limit.py`先验证`INPUT_FILES.json`中每项SHA256，才导入原整数区间助手。
不执行原助手的求根/main；不安装或调用本地RH、其他研究控制器或独立代理。

## 文件含义

`run1/limit/tail_limit_certificate.json`保存实际符号的各因子区间、全部22个比较、级数截断误差及真实状态。
这些门认证移位主符号Toeplitz尾限的逆界；并未估计完整紧余项`C_N`或选出实际截点。
`RESULT.md`证明完整真实高块的最终可逆性，明确区分存在的截点与可执行的已验截点。
`run1/identities/operator_identity_checks.json`是111项有限支撑/有理系数回归，不替代完整算子证明。
父同相位证书包含完整径向模态上界和真实场校正界，本轮只消费这些原始端点，不冒称重跑父PDE证书。

## 完整前件

本轮ZIP还原字节携带`WEB_B01_GOAL20_ROUND13_EXACT_PHASE_LIFT.zip`，递归包含必要旧链。
本地第13轮exact_phase_lift与远端第13轮oblique_head_reduction不同；后者只作并发来源记录，
不作为本轮新计算的未供应依赖。没有使用远端未归档的大aliasing数组。

`PARENT_ARCHIVE_VERIFICATION.json`记录本轮实际核验过的第11/12/13轮ZIP CRC与清单。
本轮完整包另有`ARCHIVE_CHECKSUMS.sha256`，该清单自身不自引用。

## 非接受结论

没有得到N=128的真实高块逆、完整Schur或原题双零壁；没有执行新的物理Newton更新。
数学重放、自审、发布和独立审查是不同状态。`INDEPENDENT_AUDIT=NOT_RUN`。
