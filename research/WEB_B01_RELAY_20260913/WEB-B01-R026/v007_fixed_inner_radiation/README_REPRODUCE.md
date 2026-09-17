# 复现本版的实际检查

使用 Python 3.10 或更新版本；仅标准库。

```sh
python verify_fixed_inner_radiation.py --out new_check_directory
```

程序不覆盖已有 raw。将新目录的 `fixed_inner_radiation_checks.json` 与 `run1/fixed_inner_radiation_checks.json` 逐字节比较，并将标准输出与 `checks.txt` 比较。REPLAY.json 记录本批两个实际输出目录的同作者重放。

INPUT.json 绑定四份来源全文；这些旧文件只作内容哈希检查，不执行旧脚本。新 raw 是完整结构检查输出，不是实际 PDE 解、实际相位接触阶或物理零点证书。一般结论必须核对 RESULT.md。

CHECKSUMS.sha256 对本版本除自身外的所有核心文件计算 SHA-256。当前发布状态见版本目录外 `publication_v007/PUBLICATION_STATUS.json`，不能用本地根 LATEST 推断远端已更新。
