# R012 复核入口

RESULT.md包含全部新分析证明。check_germ_countertest.py只使用Python标准库，对第8节明确的球面实际内障碍物解作精确有理Laurent代数检查。

只取本目录时：

    python check_germ_countertest.py --out /tmp/r012-new

在完整累积目录中核对原输出所用3份旧文件字节：

    python check_germ_countertest.py --out /tmp/r012-with-hashes --check-local-inputs

输出目录必须为空。第二条命令与本次checks.txt及run1/countertest.json对应。旧文件只读哈希，不导入、不执行。REPLAY.json记录作者在另一目录重放后的字节比较；这不是独立审查。

符号变量pi保留为形式Laurent变量；sin(pi/2)=1、sin(3pi/2)=-1以及对应cos=0为确切值，不进行浮点求根。程序验证的是所有r>0上的径向ODE恒等式和精确边界值，不是数值网格。

主定理的隔离常数、Hölder指数、统一外壁数量没有数值化。输出的null不是遗漏文件，也不得填写成已通过的指定非零双零壁证书。

版本CHECKSUMS.sha256只覆盖此版本的核心证明/代码/输入/raw/说明及固定HANDOFF，不含清单自身。累积根CHECKSUMS覆盖旧交接快照及完整历史文件。远端缺失的旧依赖不能被INPUT哈希替代。
