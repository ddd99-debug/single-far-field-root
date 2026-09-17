# GOAL20 第一批：原字节恢复入口（非研究轮次）

本包只处理现有档案。原题仍未解，所有作者候选、NOT_RUN、NOT_PUBLISHED 历史字样按原字节保留。
不执行研究、验算器、模型、RH、Lean，不修改原始数学状态。

## 此次实际状态

网页固定读取 HEAD 为 `9e2563fa15fcc696e85992094e3d2f6cbd177269`。
重建远端三棵 Git tree 的对象身份与连接器一致；1140个原版本文件中23个同路径同blob，1117个缺失，零冲突。
40份顶层 RESULT/HANDOFF 中只有3份匹配。此包生成时核心和全量均未在远端补齐，没有新push。

20个原ZIP的外层SHA256、CRC、原全包清单及路径安全在本次实际重查。
当前逐项重数为1291个原清单条目；旧发布审计记1277，保留旧记录不改写。逐轮新数见 ORIGINAL_ARCHIVE_AUDIT.json。
非ZIP成员1291个：1140个按原版本路径发布，151个根/归档元数据成员存入逐轮不可变快照。
所有原ZIP仍保持字节，最终原包SHA256为
`7af43d578bcd7229701a7fc71239801b405968f1af1bc78d6820c2d486cceae7`。
本包携带该最终ZIP；其中完整嵌套链可恢复另外19个原ZIP，不是重生成旧ZIP。

此前审计描述的受保护补传程序未在当前可访问材料中找到。
`recover_goal20.py` 是本次新提供的纯文件传输替代入口，不冒称为失联旧程序的原字节。
它沿用同一仓库、分支、输出根和原清单，不新建数学工作流。

## 一条传输命令

需要现有 Python 3.9+、Git，以及**已经授权且 origin 正确的本地仓库**。本程序不安装工具或设置认证。
把本恢复ZIP解压到该仓库根目录，使下面文件实际存在，再在该仓库根目录运行：

```sh
python GOAL20_RECOVERY_20260916_v002/recover_goal20.py --repo . --publish
```

程序只读取包内固定原最终ZIP。无需手工复制研究正文，也无需额外找矩阵。
先提交20轮原证明/交接/依赖元数据，再提交所列接力输入，最后补全所有原非ZIP数据和根快照。
每阶段从**空Git对象库重新向GitHub fetch固定提交**，读回全部已存在清单blob的原字节，分别验证Git SHA1、SHA256和大小。
随后才写入真实READINESS；记录中的OUTPUT_HEAD是已验证的数据提交，该记录自身位于后续日志提交，避免自指SHA。
同一输出分支的后续commit自动进入原PR94；程序不调用合并/PR状态修改，不声称旧PR正文自动变成新状态。
原根LATEST/HANDOFF不覆盖；接力入口放在授权WEB根的 `RECOVERY_GOAL20_20260916_v002/READINESS.json`。

## 保护边界

- 仅允许 `research/WEB_B01_RELAY_20260913/`；保持原版本文件原路径原blob。
- 使用临时Git index及原始blob写入，不checkout、不修改现有工作目录或用户index、不运行清洗过滤器。
- 已有同路径同字节跳过；已有不同字节即停止并保存CONFLICTS，不覆盖。原同号异稿单独保留。
- 从当时真实最新HEAD取父commit。推送前再核对HEAD；并发前进时停止，不强推、不自动改写别人提交。
- 不读取/导出Cookie、token或私钥；只让用户现有Git自行使用已授权认证。不改变认证方式。
- 如有实际Git hook，程序停止而不是绕过或擅自运行可能关联RH的钩子。服务器拒绝不重试绕过。
- 不修改main/control、PR91、规则、CI或任何旧文件。新增记录只是归档状态，不是数学证书。
- 每次网络失败、权限拒绝或内容冲突均停止。`_transfer_work/PUBLISHED_READBACK.json`只记录已经真实成功并回读的阶段。

## 状态的定义

`FULL_20_ROUND_ARCHIVE_COMPLETE`指完整1291个**非ZIP原内容**已可从固定Git提交读回：
原版本1140文件＋逐轮快照151文件。原ZIP备份从包中保全到本地 `_transfer_work/original_archives/`，不作为大Git blob上传。
`PROOF_TEXTS_COMPLETE`对应原20轮各一份顶层RESULT和HANDOFF，共40份。
`NEXT_CAMPAIGN_REQUIRED_INPUTS_COMPLETE`对应 SELECTIONS.json 的明确文件集合，包括第9/17/18/19/20轮全部文件、其他轮主证明、代码、直接输入、run1证据；不是数学正确性或新复算已执行的声明。

ACTIVE_ROUND20_VARIANT为原 `v033_goal20_final_continuous_checkpoint`，与v014-v033原计算链保持一致。
远端 `v033_goal20_continuous_tail_closeout`、第13/16轮异稿保留，不混合常数，见VARIANT_MAP.json。
原可终止复算命令及依赖位置原样见REPLAY_INDEX.json与各README_REPLAY；本恢复不执行它们。

## 只核对已发布内容

相同目录下执行以下模式只从干净对象库读回，不上传、不运行研究：

```sh
python GOAL20_RECOVERY_20260916_v002/recover_goal20.py --repo . --verify-only
```

不要把本地测试成功、代码存在、已创建Git blob或待执行的push当成发布成功。
本次操作不增加GOAL20/GOAL20B轮数；核心尚缺时不开始新数学研究。
