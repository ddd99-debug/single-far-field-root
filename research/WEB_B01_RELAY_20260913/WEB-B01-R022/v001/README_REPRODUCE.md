# R022 复现入口

需要Python 3及SymPy。作者执行环境为Python 3.13.5、SymPy 1.14.0。

在本目录执行：

    python verify_covariant_resolvent.py --out NEW_DIRECTORY

程序拒绝覆盖已有covariant_resolvent_checks.json。INPUT内的本地原文哈希先核验；旧solver不执行。最终原输出为run1/covariant_resolvent_checks.json和checks.txt，REPLAY记录第二个独立目录的作者字节重放。

raw使用紧凑JSON，但所有逐例输出完整保留，可用python -m json.tool读取。它不是只有汇总计数。程序不计算真实PDE逆范数、几何椭圆余量或新的物理点；一般定理由RESULT承担。

C038/A准确固定历史来源在INPUT与SOURCES列出。R021原完整包仍是前一交付，不声称本包已发布其所有历史文件。
