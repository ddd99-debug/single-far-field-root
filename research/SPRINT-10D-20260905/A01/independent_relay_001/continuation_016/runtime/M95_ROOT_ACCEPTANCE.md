# M95：完整限定陈述与证明的 root 接受记录

状态：**RETHLAS_VERIFIED（下列限定范围）**。原始 Goal **ACTIVE / UNRESOLVED**。

原生 fresh run `20260910T124101Z_41af890810ad`，实际传输
2026-09-10T12:41:01.233392Z 至 13:00:23.651355Z；outer 95563 在
工具记录 825bdf 返回 exit 0、correct、0 critical errors、0 gaps。
配置 gpt-6-astra / ultra；有效 backend 身份 UNVERIFIED。
请求 SHA256 `3b1d299c8b42ec150e5ec9b94229400fbb55b140b744d7b8bf001d668589e737`，
响应 `fc3bcbbd75f59e4d60b82ff0f2811fe713443b3e83280959e6d84ff5c5f54670`。

接受的是完整送验的十项陈述及其当前、历史数学依赖：四个 factorial-source 配对无限逆；包含每块两个最低次数的重构；真实无限一阶场与二阶源；I2 上完整二阶实光滑高度与共同 Helmholtz 近似场；明确改变至 I3 后的完整三阶高度；四阶实际源的 factorial 性、由移动球壳流量得出的次数一相容性、全部四个非中心配对块；以及四阶光滑外部 trace jet 与 QTAIL4 的精确充要条件。M13 与其输入由本次完整证明内部建立，没有作为未证假设导入。

root 已顺序核对完整作者证明（先前预审记录）、fresh 的全部 37 项顺序审读、独立几何审读全文、独立证书审读全文与两条外部引用核查。工具 414473、d846be、648d5b 为本次完整读取证据；d846be 中被输出上限截断的证书开头由 648d5b 补齐。重复结构化记录不替代这些完整推导。

整数区间证书的作者、先前 root 实跑、fresh 实跑四组文件逐字节相等。实际独立比较 e1dbdb exit 0，四组结果与原始 SHA 全一致，见 [M95_ROOT_COMPARISON.json](M95_ROOT_COMPARISON.json)（SHA256 `e1959c5f555af5c2d7795bf51db15a16bf0a5be589c73cbbdcb50b2fcdd24cf6`）。有限逆界分别小于 13、4.184、1.750、1.173。无限尾项界及两向有限块耦合由完整解析证明承担，不能仅从实跑成功推断。

没有接受以下结论：实际 QTAIL 或 QTAIL4 为真或为假；仅 rapid 的四阶迹向内延拓；高阶可积性；精确非线性零边界族；到达系数一同一平面波的物理端点；原始完整障碍物类唯一性或精确同远场反例。I2、I3 保持两个不同的明示入射路径，O(epsilon^3) 与 O(epsilon^4) 边界余项不等于零。

首次请求 `20260910T123851Z_41af890810ad` 被实际输入长度上限拒绝，发生在数学 turn 前。第二次仅等价重排十个 JSON 附录的空白/转义；完整陈述、证明与代码均保留。独立逐类型逐序比较见 [m95_representation_check/SCOPE.md](m95_representation_check/SCOPE.md)。首次失败未删除，未计为数学反例或 verifier reject。

作者 helper 的“保存初判先于所选旧参考”门槛实际为 FALSE，已明确更正；原始 48 行 manifest 只有 46 个最终全文件匹配，另外两行是日志旧前缀与运行状态旧版本。两项均保留为出处限制，不伪报流程全部通过。没有 C016 Lean 编译或公理审计，本记录不作形式化声明。
