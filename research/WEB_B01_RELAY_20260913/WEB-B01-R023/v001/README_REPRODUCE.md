# R023 复现说明

在Python 3标准库环境中，在此目录运行：

```sh
python verify_bilateral_transfer.py --out /tmp/R023-new-run
```

输出目录可不存在，但其中不得已有bilateral_transfer_checks.json。脚本先核验INPUT绑定的两份旧完整正文；不执行旧脚本。它输出全部有理矩阵、Taylor系数、非交换参考变更及离零输运项、形式符号多项式和精确指数预算。

`run1/bilateral_transfer_checks.json`和`checks.txt`是本次真实输出。`REPLAY.json`记录作者第二目录字节复验，包括初次重放在Python启动前的shell输出目录错误。该错误不改变run1，后续成功重放使用同一份源码。

这些有限代数检查不验证R022全算子估计，不数值证明真实符号非退化，不构造新双零壁。一般匹配域、全载荷满射、实际场识别及Fredholm证明以RESULT正文为准，状态仍为AUTHOR_CHECKED_CANDIDATE。
