# R002 主控范围裁定

终局 CHECKPOINT。此裁定不修改 canonical/control，不代表完整原题验证。

主控已完整阅读各承重证明及 L、L2 的完整独立报告。以下是允许保留的范围。

| 冻结对象 | 实际范围报告 | 裁定 |
| --- | --- | --- |
| M004，SHA256 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea | lanes/L/FIRST_REPORT.md，SHA256 98f6bc5bde69e222353f0a4ad2fa4a9aa8bfae33909a67fac7ddf9a7f410e96c | 支持规范实际两相对数提升；AUDIT_FINDING_ONLY。一般源边界端未排除。 |
| M005，SHA256 ef2c9d004dbfc2c79cf6b03dcce7fe2b817eb8a96a1cf9ec9dfbd0dcfd2bb96f | lanes/L/ELLIPSE_REPORT.md | 支持“两个焦点均在内材料闭包”精确范围；不排除所有嵌套椭圆。该报告在独立 M004 首报之后单独冻结。 |
| Hardy split，SHA256 2c1ae9bf56d93253f48d44aa23352c8823aeac695448fbdae15043008412d6f5；M011，SHA256 a3da0a1871925ba18258d82f0f021c180235483ab5e531e75ccf94bbe90b5be4 | reviews/source_scope/FIRST_REPORT.md，SHA256 d671562851002de66d40b8e8e200e0585cc43da28d25458d8302f1ea4e6dfe9a | 支持实际完整源分解、中心及支选择不变性、精确系数和抵消规则；AUDIT_FINDING_ONLY。L2 未读 L、N2b 或其他报告。当前 Hardy 源文件与冻结文件实测同哈希。 |

L2 独立重建只需闭材料并集连通的外绕数论证，无需使用历史 BO 占位或更强填充 Jordan 断言。源类在平移下封闭的细节由其完整证明补足。共轭只作两平面半波的代数操作，不能把共轭散射场重新称为出射的反向入射实验。

M008 与 N2b 的对角角点结论属于作者交叉推导。M010 的有理推广、M012 的全类规范分支存在、M013/M014 的隐藏交叉势屏障和 X1 的真实非线性系统均保留完整作者证明；未获得新非作者范围审计，不继承上述报告。

X2 的实际圆盘 gauge 诊断由主控完整检查公式、区间代码和无限尾，并复运行得到字节相同输出。supervisor 还独立进行了非模型执行复现（SUP015、runtime/SUPERVISOR_GAUGE_REPRODUCTION_RECEIPT.json）。这两次执行不是两个新非作者证明重建，不是 Lean，不是原题反例，不计作整题验证。

M013 原始 harmonic-lifting 稠密点简写不能单独承重，必须使用 M014 的逐点 Perron 替换。经典 cross Theorem 4 的原始证明未取得，所以本轮只保留直接势不等式和显示的候选次水平域诊断，不声明已核验其最大全纯包络。

没有完整 N2/X2 候选，因此两个新非作者完整分支首报门 NOT_COVERED；原题 verify_proof_service NOT_COVERED。没有 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED。审查通过的是所列精确范围，不是开放箭头。

唯一第一开放箭头：完整固定单位平面波源/单元条件推出所有余下严格嵌套双壁与整个可实现非嵌套切换系统不可能。它仍为 UNRESOLVED。

