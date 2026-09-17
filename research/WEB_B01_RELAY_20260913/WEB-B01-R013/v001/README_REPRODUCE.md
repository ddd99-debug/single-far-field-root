# R013 复现范围

完整一般数学在RESULT.md；check_elimination.py是标准库精确代数检查，不是实际PDE离散求解器或新数值零点证书。

只取本目录即可执行：

    python check_elimination.py --out /tmp/r013-new-checks

它核对原基点相位下界的五变量多项式恒等式、三个完整离零三角消元实例、平坦参数的九阶递推实例、复用球面场的精确归一化平方积分，以及平方残差丢失有向度数的反检验。一般无穷阶平坦性和解析继续来自正文证明，不从有限实例外推。

完整层级下核验原始run1输出：

    python research/WEB_B01_RELAY_20260913/WEB-B01-R013/v001/check_elimination.py --out /tmp/r013-full-checks --check-inputs

此选项额外核对INPUT.json的4个旧文件大小和SHA-256，不导入旧代码、不执行旧solver。无该选项时raw内输入哈希栏为空，数学代数项相同。本次run1及checks.txt含该选项；REPLAY记录新目录的字节比较。

原始R012测试场采用不同的l0/l1测试源，非原l0/l3+plane分支；本次没有重算旧球Bessel方程。所有新常数只有存在性，程序没有数值认证OS在未知分支成立、解析参数域、有限解析切片或新双零壁。

版本CHECKSUMS覆盖核心文件并排除自身；累积根CHECKSUMS另外覆盖历史文件和发布记录。发布状态需以实际commit及回读为准，不由程序的代数成功推断。
