# R025 可复现检查

Python 3.10或更高；只使用标准库。在本版本目录运行：

```sh
python verify_jordan_transfer.py --out /absolute/path/to/new_output
```

程序拒绝覆盖已有`jordan_transfer_checks.json`。INPUT绑定的三份原件必须保留在`sources/`；仅验证其原字节，不执行旧程序。检查包括完整二次相位反解、整盘严格阈值的有理预算、全角嵌套和非共焦焦点、正常单位、Fourier面积恒等式及有限低核反检验。

`run1/jordan_transfer_checks.json`和`checks.txt`为本批原始输出。`REPLAY.json`记录另一目录拷贝代码/输入/来源后的同程序重放及实际字节比对。它是作者重放，不是另一个研究者的独立证明审查。

一般PDE、Fredholm、满射及复域结论由RESULT完整分析承担。该程序不计算物理逆范数，不认证原源F=0，不运行本地RH。
