# Pharos 一般 CB 源桥提示词包

**接续六项限定结果的 CHECKPOINT，继续以一般连通边界唯一性证明为目标。**

数学输入固定为 [c8e79d4e46d93c814fbce8b37550f164173d2707](https://github.com/ddd99-debug/single-far-field-root/commit/c8e79d4e46d93c814fbce8b37550f164173d2707)。一般 N/X/CB/SC 仍未解决。本包提供本次审读、具体数学靶标、一个候选局部谱引理及实际 Pharos 执行规程。

## 文件与阅读次序

| 文件 | 用途 |
|---|---|
| [REVIEW.md](REVIEW.md) | 六结果的实质增量、已封闭方法、验收/两审/813 回读的证据边界 |
| [TASK.md](TASK.md) | 直接交给本地 Pharos 的完整执行提示词 |
| [MATHEMATICAL_TARGETS.md](MATHEMATICAL_TARGETS.md) | N 的两壁角正则性强候选；X 的完整入射通道与原壁源接口；GO 门槛 |
| [PERIODIC_DRIFT_CANDIDATE.md](PERIODIC_DRIFT_CANDIDATE.md) | 有完整推导的可选非零漂移周期谱引理；仍待 Pharos 核验及实际几何应用 |
| [SOURCE_MAP.json](SOURCE_MAP.json) | 112 份本次固定来源的路径、Git blob、SHA-256、读取归属与按需导入导航 |
| [AUDIT.json](AUDIT.json) | 六次真实接受/回读/日志绑定、两审绑定与归档继承的独立机械核验 |
| [CHECKSUMS.sha256](CHECKSUMS.sha256) | 本包另外七个文件的精确字节校验 |

## 怎样直接使用

将下面的话交给本地 Pharos 的操作者会话。分享时，优先把仓库路径替换为本包所在**固定 commit 的 TASK.md 完整链接**，不依赖可移动分支。

~~~text
请从 ddd99-debug/single-far-field-root 仓库读取并执行
prompts/PHAROS_CB_SOURCE_BRIDGE_20261011/TASK.md，
使用承载本提示词包的固定提交；先读同目录 REVIEW.md、
MATHEMATICAL_TARGETS.md、SOURCE_MAP.json。
数学输入固定为 c8e79d4e46d93c814fbce8b37550f164173d2707。

本条是启动一个有限阶段的执行指令。
只推进一般 CB 唯一性，先完成 90 分钟实际源桥立题关卡；
未形成成熟桥或环境受阻时按 TASK 分别报告并停止。
沿用当前 Pharos 安装与模型配置，复用或新建一个合规项目，
只运行一个项目 main 和一个研究 Goal。
完成新目录/独立分支归档、远端回读及实际暂停/停机，
不续开下一阶段。
~~~

这段执行指令**不默认选择可选谱引理**。如希望单独核验该局部补充，可在执行消息中明确指定 PERIODIC_DRIFT_CANDIDATE.md；其结论仍限于该文件的范围，不能改称一般 X 或 CB 证明。

仅阅读、审查或上传本包，不启动或恢复任何本地任务。此次交付未执行本地 Pharos。

## 这次提示词的关键变化

N 不再重复“抽象正性推出 no-atom”或“有限余维严格正性仍保留指定 plane 的 Runge 逼近”。新靶标是：两张完整零壁能否给出此前没有的核抵消或角正则性；只有找到新机制才投入证明。

X 不再要求一个已被局部真解否定的普适单相位引理。它必须保留固定单位平面波的全部入射通道以及整个材料上的原壁源条件，寻找新的非局部关系。

默认至多 12 小时，90 分钟关卡、9 小时作者截止、12 小时硬截止都用真实时钟落实，允许提前结束。没有最低运行时间或 fact 数量。最多两位作者、四个活动模型 actor、一个在途 fact_submit；新审阅包事前分离接受状态与数学内容。

硬截止、取消和受阻停止不依赖 FINAL_READY、证明通过、两审或 PDF。Goal、actor、服务、归档各自实际回读。C064、旧分叉/index、canonical、control/**、PR91 与其他 Goal 保持原状态。

## 证据层次

本次详细审读支持六个旧限定事实继续使用，并提出后续研究设计。112 份当前来源的 Git blob 核对，不等于重新证明所有历史；AUDIT 的 83 文件执行核查，也没有冒称亲自重新下载了全部 813 份。

候选谱引理有独立推导检查，尚无本次 Pharos fact_id。文本 verifier、独立重建、形式化、人类专家终审和一般目标闭合分别记录。所有源桥估计均明确标为未证，允许否定过强中间命题而保持 UNIQUENESS_ONLY。

