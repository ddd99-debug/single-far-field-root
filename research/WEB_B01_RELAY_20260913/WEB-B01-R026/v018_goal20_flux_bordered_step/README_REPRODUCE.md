# 重放本轮完整证书

先在新目录解压本包，勿覆盖已有仓库的旧版本。进入 `WEB_B01_RELAY_20260913/WEB-B01-R026/v018_goal20_flux_bordered_step/`。

主要接受门只需Python标准库，输入文件哈希自动核验。输出目录必须不存在：

```sh
python certify_flux_border.py replay_new > replay_new_stdout.txt
python verify_flux_algebra.py algebra_new > algebra_new_stdout.txt
cmp replay_new/flux_border_certificate.json run1/flux_border_certificate.json
cmp replay_new_stdout.txt run1_stdout.txt
cmp algebra_new/flux_algebra_checks.json algebra_run1/flux_algebra_checks.json
```

任何缺文件、哈希不符、区间不等式未通过或输出目录已存在都会报错；不得将失败运行记为通过。
`INPUT_FILES.sha256`锁定inputs/data/sources；最终CHECKSUMS还锁定本版本代码、正文及输出。
代码不访问GitHub或本地RH，不调用旧求根/预测main，不依赖浏览器会话。

可选地生成另一组不可信近似（需要mpmath/numpy/scipy），然后必须另建版本并用完整验算接受：

```sh
OPENBLAS_NUM_THREADS=1 python generate_border_approximants.py new_approximants.json
```

不要覆盖 `data/border_approximants.json`。本次已有便携生成器重放，数值JSON与已用数据完全相同。
`raw/exploration/generator_used_original.py`和原stdout保留实际早期生成过程；其中旧绝对路径不是用户重放入口。

原初较粗但完整的误差传播日志/JSON保存于 `raw/exploration`，用途仅为说明结构化误差修复；最终证明只引用run1/run2。
本程序认证完整冻结模型、当前真场右端包围和更新可接纳性，不认证当前非球DF逆或更新后的F=0。
所有级数构造的有限截断与无穷尾在RESULT说明；没有把未实际计算的层势积分迭代声称已执行。
