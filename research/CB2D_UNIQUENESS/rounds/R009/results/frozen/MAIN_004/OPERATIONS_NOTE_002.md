# MAIN002 执行界限与真实错误

记录日期2026-10-19；不虚构各次工具事件时间。当前唯一workspace为R009 native generation；只写results/R009_MAIN新002文件。未操作Goal/Git/服务/权限，未启动模型或子agent，未重试native拒绝或通过其他通道写memory。请求gpt-6-astra/ultra来自当前授权，后端权重身份UNKNOWN。

先前001的memory_init/search实际拒绝仍为原件。本阶段按用户指令不重试，因此没有新的native返回，也没有native memory成功记录。没有整题blueprint，未调用验证器。

本阶段真实局部编写/显示错误（不是自动审批拒绝）：

1. A正文与AGENTS合并显示截断；A遗漏的完整核/双切口段以实际行46–146补读。其它尾段未凭摘要补造。
2. 初次PERSONAL002 apply_patch格式少了补丁行前缀，真实返回：
   apply_patch verification failed: invalid hunk at line 202, '&I_-^{\rm cut}(P)\overline{I_-^{\rm cut}(Q)}' is not a valid hunk header.
   该调用没有写出文件；随后从同一完整正文逐行添加补丁前缀，正常写入。
3. 一次PowerShell结构化读取把foreach语句直接接管道，真实返回：
   ParserError: An empty pipe element is not allowed.
   修正为先收集数组再输出；只影响读取元数据，无数学文件写入。
4. 初次生成build_packet_002的JS raw模板含PowerShell的美元大括号表达式，被JS当变量插值；真实返回：
   ReferenceError: r is not defined
   该调用未写出脚本。改用PowerShell字符串拼接后保存脚本，无权限策略改变。
5. A读取账本一次大输出被截断且JSON序列化深度不足；仅标元数据选读，后来结构化列出各条path/hash/read-mode。不声称读账本就已读其全部来源。

没有数学数值证书；所有数学为正文解析推导。build_packet_002仅做hash、身份、版本不变检查和新元数据写入，不验证定理。按MANIFEST_001核对全部14个旧阶段文件保持原字节；原manifest及CHECKSUMS也另记hash。三个冻结包共52个文件逐项核对，无跨cwd读取。

