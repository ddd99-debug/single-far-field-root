# R014 重放与证据范围

完整证明在RESULT.md；本脚本只检查新代数，不证明一般Banach定理或一个数值双零壁。

仅用Python标准库，在新输出目录运行：

    python verify_jet_split.py --out /tmp/r014-new

会生成完整jet_split_checks.json，包含每个输入/输出多项式、重根插值数据、新l1交叉分子及物理测试的准确边界。默认不读取任何旧文件，不执行旧代码。INPUT.json需与脚本同目录。

在完整累积包中运行：

    python research/WEB_B01_RELAY_20260913/WEB-B01-R014/v001/verify_jet_split.py --out /tmp/r014-full-new --check-local-inputs

额外核对INPUT列出的3个旧证明字节；该模式对应本版run1/jet_split_checks.json和checks.txt。新目录已作作者重放，JSON与stdout逐字节一致，见REPLAY.json。不是独立审查。

版本CHECKSUMS.sha256覆盖实际核心文件，不包含自身或本地PREVIOUS_ROOT历史快照；完整累积根CHECKSUMS另覆盖这些快照及发布记录。PREDECESSOR_BINDING记录R013原包及其原318项清单校验，不表示重新验收旧数学。

物理反检验是另外的l0/l3/l1整源，不是原固定虚部1/10加平面波源。有限余项p非零时不能接受为指定源双零壁。所有主结论保留作者候选状态；无新的实际数值零点或全局指标结论。
