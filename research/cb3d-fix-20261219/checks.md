# 复算与证据范围

运行 Python 3 的 [body-check.py](body-check.py)，对照 [输出](body-output.txt)。不依赖浮点库。递推在有理复数上使用球 Hankel 系数，32 阶后的整个角区间尾项小于 $10^{-14}$。对平方模做 dyadic Bernstein 检验，用 17 个末端区间，最大深度 7。半径 8 的**球**满足 $\inf |q|>3/200$，且 $\Im(q(+d)\overline{q(-d)})<-1/10$。证明中的短写 $q(\pm d)$ 是指球面相应极点。计算未对真实非球、有限阵列的具体孔宽、调谐根、整面残差或正下界给出机器数值认证，这些是存在型分析。

离线解压后在根目录运行 [verify-package.py](verify-package.py)。脚本仅用标准库。它检查清单覆盖、历史原件摘录、题面和任务首句、所有本轮请求、蓝图、回显、服务原生回执、哈希和原生记忆之间的对应。每份审核的 binding.json 另记保留在本机的服务日志哈希。服务内部日志不在包内。原始收发和 verification.json 均逐字节保留。历史元数据含本机路径的旁支不重复打包，可按 sources.tsv 回到冻结提交。脚本只检查数据和证据对应，不作数学判定。

复核状态以 [status.json](status.json) 中的 current_manuscripts、superseded 和 reviews 为准。作者草稿可能含已撤回的论证或不同符号。目录 authors 中的 deep.md 与 heat.md 原来使用不同的归一化表述，整合稿已经对齐。lips.md 的初稿支撑条件须按修订稿读取。仓库地图中标作 historical 的原生中间记录一律不覆盖最终稿的精确前件。
