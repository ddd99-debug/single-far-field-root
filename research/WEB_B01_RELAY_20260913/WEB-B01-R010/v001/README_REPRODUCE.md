# R010 的证明、结构自检与归档边界

完整数学证明是 RESULT.md。verify_noncontact.py 仅核对有限的精确结构恒等式，不证明一般紧性、边界解析性或一个数值步长。

标准库重放（全新输出目录）：

    python verify_noncontact.py --out /tmp/r010-structural-new

只下载本目录时，上式不读取旧文件，也不执行任何旧代码。它产生同样的47组结构检查及两个允许交叉/重合的反检验；旧输入哈希检查栏为空。

在完整累积归档层级中核对本次原始输出：

    python research/WEB_B01_RELAY_20260913/WEB-B01-R010/v001/verify_noncontact.py --out /tmp/r010-full-new --check-local-inputs

这会额外核对INPUT.json列出的6个旧文件的大小及SHA-256，不运行旧求解器。本次run1/structural_checks.json、checks.txt使用了此选项。作者已在另一新目录完整重放，JSON及stdout逐字节相同，记录见REPLAY.json。

本目录CHECKSUMS.sha256绑定实际发布的核心交付文件，排除该清单自身。完整本地累积ZIP还保存旧HANDOFF、旧LATEST、前段完整manifest及逐文件绑定等历史快照；它们由累积根CHECKSUMS覆盖，不被这个核心交付清单冒充为已经全部远端发布。

旧R003–R007依赖链和R009全文尚未完整进入远端；INPUT.json中的哈希不是它们的替代物。R010的主非接触证明不依赖R008的数值逆或R009拓扑定理；与R009的出口应用以及已有局部族的实例化仍需各自原证明。所有材料为AUTHOR_CHECKED_CANDIDATE，无非作者审查或正式数学晋升。
