# C015 R1/R2 私有修复候选

仅供 root 完整审读。原 c015_finalize_prepare 与 c015_finalize_review 全部字节保留；没有公共写入、Git 写操作、native/数学运行或 finalizer 执行。这里的检查结果不是 native 接受、最终 publication PASS 或数学结论。

## 文件与实际改动

- `validate_continuation.py` 是原生成稿的有限修补。`PATCH.diff` 为完整差异，`original_validate_continuation.py` 留原字节，`candidate_checks.txt` 是替换块。
- `finalize_c015.py` 与原生成稿逐字节相同，SHA `7d10366b0f7da7d4b96a2e89af6833d1c2228757b0ab2289acde3386c57fdee3`；放在这里会从同目录导入修后 LogicalBytes。没有运行其 --check 或 --write。
- `AUDITED_SUBMITTER.txt` 是完整真实 submit_c015_complete.py 的原字节，SHA `095f8db42466dc0a7fe8ffc9245b6d8f1f2eca156652c74f9e15d5e76e9a62e3`。只是源码证据，不执行、不重新提交。
- `test_candidate_bindings.py` 只读已提交的 M87/M88 稳定科学输入，调用候选输入纯检查。`CHECKS.stdout.txt`、`CHECKS.stderr.txt` 是首次实际完整 stdout/stderr；14 项检查完成，exit 0，stderr 为 0 B。

其余原 validator 函数保持原代码；只替换候选检查、新增其小助手，并在 dry-run 必需项加入新映射。原 6989/6983+6、C013/C014/C015 descriptors、物理 checksum、Git index/HEAD、UTF-8/JSON/size、九角色完整 native 检查均未放宽。最终器的 byte identity 和 AST 差异范围另见 FINAL_SCOPE.json。

## 新必需候选映射

root 在真实候选集合明确后，创建 public `continuation_015/runtime/CANDIDATE_SPECS.json`：

```json
{
  "format": "c015-candidate-specs-v1",
  "records": [
    {
      "candidate": "<actual candidate id>",
      "spec_relative_to_relay": "continuation_015/runtime/<actual spec>.json",
      "spec_sha256": "<actual complete spec SHA256>"
    }
  ]
}
```

这是字段示意，不是可用记录或未来结论。此私有包没有创建公开映射或完整 verifier registry。每个 spec 必须包含与实际 submitter 相同的 candidate、statement_source、statement_source_sha256、author_source、author_source_sha256、append_complete_files（可为空/省略）和非空 fresh_scope。附录行使用 path、sha256，精确按列表顺序拼接。

映射 candidate 集合、COMPLETE_VERIFIER_BINDINGS 的 id 集合、所选 Git 树 verification/ 下实际 packet 集合必须 1:1，无重复。保留本轮 M87 必须存在的原门槛；没有只准一个或两个候选的上限。新增实际候选使用同一份完整重建规则，不靠 M87 结果代替。M87 的 ASSEMBLY_BINDING 九份完整源和组合 statement/proof SHA 检查保留。

每个 registry 记录的 request、submitted_statement、submitted_proof 三角色必须精确指向同 id 下规范 `request.json`、`statement.md`、`proof.md`，并与那些文件的完整 SHA/bytes 相等。随后这些同一字节才用于科学源和确定性拼接检查。原 check_complete_verifiers 仍另行要求真实九角色、response/transport 与 root 完整阅读接受；本修复不生成任何 accepted/verdict 或时间戳。

## 文本与原始字节的明确约定

1. 作者 statement/proof 和每个附录按实际 `Path.read_text(encoding='utf-8-sig')` 的 universal-newline 规则读入：移除开头 UTF-8 BOM，CRLF/CR 变 LF。原作者文件 SHA 仍校验原始字节，绝不把这种读取语义称为原字节相同。
2. 依真实 submitter 逐字拼接完整附录标题、python/text fence、附录全文、顺序、分隔符和末尾 fresh_scope。JSON 中的 fresh_scope 字符串按原值追加。解析后的 request 两个字符串必须与完整重建逐字符相等，不使用 strip 或子串判断。
3. 当前经过审读的提交器在 Windows 使用 `write_text(..., encoding='utf-8')`。因此 statement.md/proof.md 必须精确等于该字符串逐个 LF 写成 CRLF 后的 UTF-8，无 BOM、无额外换行。它们的原始 SHA/bytes 单独绑定；报告同时给文本 UTF-8 SHA 和物理提交文件 SHA。

M87 与 M88 四份实际提交文件均精确符合上述 Windows 写出规则。未来若使用不同平台或不同 producer，应先显式审查新约定；不要偷偷把 LF 文件当成已有 Windows 原件。完整 registry 的 text_normalization 也须如实填写，现有 Windows 提交通常是 `lf`。

## 实际测试与限制

首次执行 tool `470db5` 的子进程实际 exit 0。14 项包括：现有 M87/M88 完整输入通过；R1 同 packet 重定向、错误 SHA/bytes 拒绝；R2 同步删除 fresh_scope、改附录标题/分隔符/顺序拒绝；原物理文本改成 LF 拒绝；缺失/重复映射、缺失 registry id、额外 packet 拒绝；第三个 tiny 候选的 BOM/CRLF/CR 源读取和 python/text 附录通过。

R2 攻击更新了受影响输入角色的 SHA/bytes，因此是重建规则拒绝，非陈旧哈希碰巧拦住。夹具 registry 仅含 id 和三个输入角色，故意没有 accepted、verdict、transport 或其余 native 字段，不能拿去当真实完整 registry。夹具只在内存中使用。没有读取 M88 的运行态、response、transport 或日志。

root 可只运行输入检查并把 stdout 留在自己新的私有收据位置：

```powershell
& 'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe' -B '.\test_candidate_bindings.py'
```

该脚本自身只输出 stdout，不写文件。不要覆盖本包已封存收据。最终 root 需另完成真实候选映射、九角色证据与数学接受，再按原流程审查/复制修后 validator，进行实际 finalizer、index/HEAD 与未修改的 PR policy 检查。此包没有代为执行这些步骤。
