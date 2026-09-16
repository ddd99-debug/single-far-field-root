# 第11轮完整复算

本目录是新证明、完整直接输入、验算代码和raw；不只包含汇总证书。解压新ZIP后进入 `WEB_B01_RELAY_20260913/WEB-B01-R026/v024_goal20_same_phase_fredholm`。Python 3标准库足够；不需网络、凭据、mpmath、numpy或旧求解器。

```sh
python code/certify_same_phase.py --out replay_certificate
python code/verify_identities.py --out replay_identities
```

输出目录必须不存在。第一条先核验 `INPUT_FILES.json` 的所有原字节，再导入原区间助手，使用512位整数端点向外舍入；不执行助手的main或旧计算。输出 `same_phase_certificate.json` 保存完整1024项有限表示径向界、真正无限校正的界、轮廓身份及全部符号间隙。第二条输出有限有理恒等式，不替代一般PDE证明。

对比新输出与 `run1/`、`run2/`；`REPLAY.json` 记录本次实际两次执行的字节比较。`development/` 不是接受入口。

整个实际端点仍按旧完整步和层势级数定义，区间中点不是新的物理解。原件有意只读；旧证明和原始完整数组在随包 `archives/WEB_B01_GOAL20_ROUND10_UNIFORM_GEOMETRY_CHECKPOINT.zip` 中保留原字节。需要重审前件时逐层恢复其原包；这与重放本轮的新接受量不同。

39项严格区间门支持的是实际主符号及所需数据界；Fredholm推导、指数计数和有限余项保留在RESULT。程序不证明完整逆存在、非线性收缩或F=0，不是独立审查。
