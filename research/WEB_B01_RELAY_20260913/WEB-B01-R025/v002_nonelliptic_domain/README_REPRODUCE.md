# R025/v002 检查复现

在本版本目录执行：

```sh
python verify_nonelliptic_domain.py --out /absolute/path/to/new_directory
```

Python 3.10或更高，仅标准库；拒绝覆盖已有raw。保留INPUT绑定的sources/R025_v001_RESULT_original.md。

run1/nonelliptic_domain_checks.json及checks.txt为本次真实原始输出。REPLAY记录另一目录同作者同程序的字节重放，不是独立证明审核。全载荷算子定理由同批v001完整证明承载；本程序只核验本版具体几何及反检验的精确代数。不会运行旧脚本、RH或数值PDE。
