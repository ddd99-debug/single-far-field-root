# R026/v017 重放入口

仅需 Python 3 标准库。所有相对路径相对于本版本目录；输入身份由 INPUT.json 在运行前核验。
复制或解压到新目录，不覆盖既有仓库的旧版本。

```sh
python certify_paired_complex.py --out replay_new > replay_new_stdout.txt
python verify_algebra.py --out algebra_new > algebra_new_stdout.txt
cmp run1/paired_complex_certificate.json replay_new/paired_complex_certificate.json
cmp checks.txt replay_new_stdout.txt
cmp algebra_run1/algebra_checks.json algebra_new/algebra_checks.json
```

输出目录必须尚不存在，程序拒绝覆盖旧raw。`decimal_preview`与stdout中的浮点数只供浏览；
JSON中的整数端点及binary_scale=512才是权威区间。所有安全显示上界与非零系数区间都在程序中严格比较。

程序不重新求根、不运行旧预测器、旧二阶或RH；不进行密度积分迭代或无限高行矩阵迭代。
它认证这些完整收敛定义的域、核范数、误差、严格非零性以及预校正范数；不会输出新的物理零。
原第3轮校正场与真实外根的数学定义在RESULT中，不是仅凭一个汇总JSON替代。
