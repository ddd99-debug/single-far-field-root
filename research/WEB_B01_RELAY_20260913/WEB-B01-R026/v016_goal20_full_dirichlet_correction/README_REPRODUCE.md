# 重放完整第3轮证书

Python 3，只有标准库；不需要网络、numpy、scipy或任何本地研究服务。
在本版本目录运行（输出目录必须不存在，避免覆盖冻结证据）：

```sh
python certify_full_trace.py --out replay_new
python verify_enclosure_algebra.py --out algebra_replay_new
```

比较 replay_new/full_dirichlet_correction_certificate.json 与 run1/同名文件；
比较 algebra_replay_new/enclosure_algebra_checks.json 与 algebra_run1/同名文件。
不使用 -O，因为严格接受门以assert核验。
INPUT.json在算术前检查冻结输入字节，程序只接受保存的M256候选。
默认内径向阶数14、外径向阶数4和所有Taylor/角代数余项均进入界；不调用旧预测器或求根main。

raw的lo_integer/hi_integer与binary_scale=512是权威端点，decimal_preview只用于显示。
Chebyshev中点数组与global_l1_error_integer保留全多项式和全误差，非汇总证书。

程序没有数值积分求密度。实际校正是RESULT(5.1)的收敛完整层势级数，raw给收敛因子、
密度总范数、可选J项截断尾和完整外场上界。该区别不能在重放后改写为已做有限Nyström求解。

整个原源内迹零由证明与全算子证书得到；外迹全零仍未认证。这不是双零壁终端验收器。

本轮ZIP内另含上轮原始ZIP。先在新目录解压；不要把旧ZIP中的根入口覆盖当前研究目录。
