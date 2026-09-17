# R016 复现

只需Python标准库；不启动RH、PDE求解器、网络任务或旧solver。

```bash
python research/WEB_B01_RELAY_20260913/WEB-B01-R016/v001/verify_symbol_obstruction.py --out /tmp/r016-new
```

输出目录必须未有同名raw。此普通命令只执行新精确代数，不读旧证明。

完整输入哈希模式：

```bash
python research/WEB_B01_RELAY_20260913/WEB-B01-R016/v001/verify_symbol_obstruction.py --out /tmp/r016-bound --check-local-inputs
```

保持研究根层级；后者需要已在同分支保全的R015/exported_v001_20260914/RESULT.md及其run1/analytic_scale_checks.json。它只核对旧字节，不运行旧脚本。本次run1保存的是启用该模式的raw。普通模式因不含旧哈希记录，不能声称与run1全文件字节一致。

新程序检查32个含内轴临界零的有限喷射实例、参考实际法向公式的多项式恒等式、反射组合以及取圈指标变化的模型算术。所有一般PDE/亚纯延拓结论由完整RESULT证明，不能由这些结构检查推断。

CHECKSUMS.sha256覆盖本版本其余全部核心文件；REPLAY只是作者另一目录重放，不是非作者审查。本批ZIP不是旧R003–R007远端归档完成的证明。
