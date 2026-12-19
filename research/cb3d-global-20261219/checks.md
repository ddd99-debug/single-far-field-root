# 离线复算及回执边界

解压后进入主目录，使用保留断言的 Python 3 标准库。

```text
python -X utf8 verify-package.py
python -X utf8 network-check.py
```

[复算脚本](network-check.py) 用有理数分别计算节点势、通量收支、二次型与每张面两侧的半层代价。依次检查仅外端、单边、串联、含自邻接的并联、正负需求五个代数样例。[输出](network-output.txt) 中的代价应为 $0,1/2,5/6,5/31,7/31$。没有通过网格近似推断真实流体的零面或连通性，也没有把模型数值当成原题反例。

[归档校验](verify-package.py) 核对清单、题面、指令、工作记录首行、实际审稿文本、响应与原生回执、校验散列和回执合并。压缩包本身不列入包内的散列清单。每一份独审稿先独立保存响应，再按运行标识合并至 [父记录](native/global/events.jsonl)。原稿目录保留本轮工作稿，审稿输入对应各 review 目录。服务运行日志仅存本地，发布其 SHA-256。原生 Rethlas 的审稿服务使用本地版本 887cc464，生成端 e7e48a6d 与本次核对的上游一致。[运行环境](scope.json) 记载差异。未运行 Horizon、Lean 或 mathlib。

[来源表](sources.tsv) 指向基线提交的 65 份历史文件，包含地图、索引、原稿、绑定和指定行所在档案。若另有基线 Git 对象库，可按每行 commit 和 path 取 blob 原始字节复核 SHA-256。旧库不复制进本轮离线包。历史使用范围见 [依赖记录](history.md)。Dirichlet 外域球面截断所用的特殊函数标准公式可见 [DLMF 10.19](https://dlmf.nist.gov/10.19)、[10.47](https://dlmf.nist.gov/10.47) 和 [10.51](https://dlmf.nist.gov/10.51)。

上述程序只核对代数及材料完整性。原生独审的对象是给出条件、公式和证明的单独命题，不能由脚本通过推出数学命题成立。
