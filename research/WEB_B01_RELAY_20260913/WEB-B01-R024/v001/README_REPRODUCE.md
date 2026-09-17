# 重放 R024

需要Python 3.10或更新版本，仅标准库。保留本v001的完整目录及sources两个原文件。

```sh
python verify_phase_admissible.py --out fresh_output
```

输出目录已有同名raw时拒绝覆盖。命令校验INPUT内两份旧正文的字节/双哈希，但不执行旧代码；随后产生完整几何有理证书和新公式检查。`fresh_output/phase_admissible_checks.json`应与`run1/phase_admissible_checks.json`字节相同，stdout与`checks.txt`相同。

run2与checks_run2保存作者第二目录重放，REPLAY逐项绑定。程序只认证RESULT §8的全域不等式常数与相位/metric/能量符号实例，不验证一般无穷维证明，不计算实际逆范数、Delta或新双零壁。

CHECKSUMS.sha256仅覆盖本不可变版本中的其余文件；发布后的提交SHA另由外层PUBLICATION_READBACK记录。原来源编号保留，但其唯一来源路径区分远端其他同号版本。
