# 重放

使用Python 3.10或更新版本及标准库：

    python verify_resonant_radiation_gluing.py --out NEW_DIRECTORY

脚本先核对INPUT中五份完整来源字节，不执行它们。输出完整紧凑JSON和四行stdout；不会覆盖已有同名raw。
将新JSON与run1/resonant_radiation_gluing_checks.json逐字节比较，将stdout与checks.txt比较。
这些精确代数/球出射检查不是一般PDE或实际新零点认证。证明、前件及未完成项均在RESULT.md。
