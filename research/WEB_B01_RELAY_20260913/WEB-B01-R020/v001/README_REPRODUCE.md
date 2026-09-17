# R020 本批重现与范围

本目录包含完整RESULT、三个原字节承重全文、INPUT、标准库检查程序和全部新raw。可以独立复制本目录；不依赖R018同名远端版本、不依赖其他研究段代码。

在本目录执行：

    python verify_uniform_collar.py --out NEW_DIRECTORY

输出路径必须尚未存在对应raw；程序拒绝覆盖已有结果。输出为NEW_DIRECTORY/uniform_collar_checks.json，stdout另存日志即可。默认核验INPUT绑定的三个本地sources原件，但不执行它们的任何代码。

原run1与checks.txt是实际第一次成功执行输出；REPLAY.json记录作者在另一个目录执行同一脚本后的逐字节比较。不是独立验证者、Rethlas、Horizon、Lean或新的PDE离散化。

新检查覆盖完整径向拉回恒等式、全部递推系数的若干精确实例、径向Helmholtz函数、无穷Taylor尾公式及高频指数诊断。有限实例不替代RESULT中uniform解析估计的证明。raw中的uniform_radius_numeric为null；没有新指定参数双零壁或实际chi预算的数值验收。

本版本来源路径安全：R018_RETREAT_RESULT_original.md只是一份原稿副本，不将它写到远端已占用的R018/v001/。历史NOT_PUBLISHED文字为原记录，当前是否发布只读本批分支更新和固定SHA回读。
