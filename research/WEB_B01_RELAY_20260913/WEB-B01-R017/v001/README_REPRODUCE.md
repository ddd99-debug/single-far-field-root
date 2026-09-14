# R017 复现范围

本段是完整分析候选；脚本只检查新精确公式，不验证一般PDE前件或某个实际场的两轮廓数值界。

保持包内 research/WEB_B01_RELAY_20260913/ 层级，从其根运行：

```sh
python WEB-B01-R017/v001/verify_phase_growth.py --out /tmp/r017-new-run --check-local-inputs
```

只用Python标准库。输出目录中的phase_growth_checks.json若已存在，脚本拒绝覆盖。输入检查只读取同包R016/v001/RESULT.md并核验SHA256；不执行旧程序。省略--check-local-inputs会省去输入记录，因此raw不会与原包含输入检查的raw逐字节相同。

应比较新raw与本段run1/phase_growth_checks.json，以及stdout与checks.txt。正文承担全复域、所有零点重数及全部宽度的证明；有限有理实例不是截断物理求解。REPLAY.json记录本作者本次在第二目录实际重放的字节比较，不是独立审查。
