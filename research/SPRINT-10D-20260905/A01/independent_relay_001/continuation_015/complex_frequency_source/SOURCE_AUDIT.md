# 来源与实际覆盖

全部新文件位于本目录；原始下载未修改。只取得公开一手来源，没有购买、登录绕过、联系作者或调用新模型任务。

| 来源 | 实际状态 | 本次使用 |
|---|---|---|
| [AIMS DOI 落地页](https://www.aimsciences.org/article/doi/10.3934/ipi.2026004) | HTTP 200，124866 B | 2026 卷24、34–52页、作者、2025-10修订/2025-12上线元数据。 |
| [AIMS HTML 入口](https://www.aimsciences.org/article/noLoginPage?id=692d43a51511553245b321a6&journalPublisherId=ipi&type=HTML) | HTTP 200，但正文为访问限制，22842 B | 记录不能取得最终正文，不把状态码当全文成功。 |
| 落地页公开 citation_pdf_url | HTTP 200，0 B | `aims_export.receipt.json`；没有 PDF，保留空响应原字节。 |
| [作者 arXiv v1 页面](https://arxiv.org/abs/2507.04242v1) | HTTP 200，40178 B | 只有 v1；提交日期 2025-07-06。 |
| [作者 arXiv v1 PDF](https://arxiv.org/pdf/2507.04242v1) | HTTP 200，693461 B，20页 | 完整原 PDF SHA256 `0e3dafee59c546c0b7d70dee7edd5b5573034abb6dd44704908275d1c7515403`。 |
| [作者 arXiv v1 HTML](https://arxiv.org/html/2507.04242v1) | HTTP 200，511515 B | 数学符号交叉读取，原字节保留。 |
| [MTU 机构目录记录](https://digitalcommons.mtu.edu/michigantech-p2/2540/) | web 只读可见；全文链接仍指 DOI | 仅确认期刊书目信息；没有取得独立最终全文。 |

检索时出现 ResearchGate、J-GLOBAL、自动摘要站等结果；它们只曾是检索线索，没有作为证明依据，也没有下载其全文。公开作者旧个人网页检索未找到本篇最终 PDF。AIMS 页面注释内的静态地址未被请求；在明确访问限制后没有用隐藏地址规避入口。

正文阅读覆盖：v1 第1–20页全部文字（含完整 §2 和 §3 证明）已实际读到；第6–7页额外渲染并逐页查看，确认 Theorem 2.6 的量词、点源位置、虚部表述和 `|x|→0` 印刷文字。其余页图形未逐图目视审查，数值实验未复算，本文没有采用其数值结论。首次合并输出发生截断，后分别完整补读第9–14页与第15–20页；没有将截断输出当作完整覆盖。

关键原文定位：§2 开头 p.2：几何/入射/迹空间；(2.4) pp.2–3：出射表示；(2.6)–(2.7) p.3：渐近；Lemma 2.2 pp.4–5；Lemma 2.4 pp.5–6；Theorem 2.5 与三维 remark p.6；Theorem 2.6 与 Remark 2.7 pp.6–7；Lemma 3.1 p.7；近场算子 (3.21) p.8；采样数据方案 (4.44) p.15。

RESULT.md 的球族、边界通量、resolvent 下界、频率导数兼容式及点源位置检验均是本次独立方法分析；它们不是从论文摘录的已验证新定理，也不是 native 审核判词。论文关于旧文 Labreuche 的评价仅有本篇二手归因，旧文未单独审读。

原题接口已只读核对 `continuation_015/inputs/ORIGINAL_PROBLEM.md`（工具 `17f339`）：三维、同一固定实 k>0 和方向 d、系数一平面波；没有非共振、尺寸、连通障碍本身或解析边界限制。本次没有读取别的研究 lane 输出。

详细请求时间、最终 URL、HTTP 头、字节数与 SHA 保存在相应 `*.receipt.json`。`WEB_TOOL_RECEIPT.json` 保留早期 DOI 工具失败及浏览/阅读句柄；`MANIFEST.json` 与 `CHECKSUMS.sha256` 覆盖本目录实际文件。
