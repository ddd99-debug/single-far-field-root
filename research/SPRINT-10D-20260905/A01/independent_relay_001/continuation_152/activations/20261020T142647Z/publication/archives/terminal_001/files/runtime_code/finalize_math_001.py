"""Build an immutable-link reading guide after mathematical publication.

This adds a terminal documentation object only. It does not edit mathematical
sources, the author manifest, accepted evidence or Git state.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

A = Path(__file__).resolve().parents[1]
P = A / "publication"
O = A / "native/generation/results/c152"
last = json.loads((P / "LAST_PUBLICATION.json").read_bytes())
assert "math_001" in last["readback_file"]
receipt = json.loads(Path(last["readback_file"]).read_bytes())
assert receipt["remote_all_bytes_equal"] is True
base = "https://github.com/ddd99-debug/single-far-field-root"


def link(label, logical):
    row = last["files"][logical]
    return f'[{label}]({base}/blob/{row["remote_commit"]}/{row["remote_path"]})'


entries = [
    ("完整结果与首个未证箭头", "math/RESULT.md"),
    ("冻结精确陈述（五项）", "math/review_001/STATEMENT.md"),
    ("冻结完整证明（含实际消费的依赖正文）", "math/review_001/PROOF.md"),
    ("逐项依赖绑定", "math/review_001/DEPENDENCY_BINDINGS.json"),
    ("实际原生核验返回", "math/review_001/NATIVE_VERIFICATION.json"),
    ("准确接受范围与请求／返回哈希", "math/review_001/ACCEPTANCE.json"),
    ("接受范围对照", "math/ACCEPTED_SCOPE_MAP.md"),
    ("数学阶段全对象索引", "delivery/OBJECT_INDEX.md"),
    ("真实读取范围", "math/READ_SCOPE.json"),
    ("角色上限偏差原件", "math/review_001/EXECUTION_ROLE_AUDIT/ROLE_CAP_DEVIATION.json"),
]
lines = [
    "# C152 固定归档导读",
    "",
    "**本轮结论：CHECKPOINT。** 五项限定结论获原生 `correct`；任意原固定频率下的全部位似族判定、精确物理反例及一般 CB 唯一性仍未完成。",
    "",
    "本归档采用逐文件增量复用。以下链接直接绑定各文件真实所在的不可变提交；工作稿中的相对链接不替代这些绑定。",
    "",
    f'数学提交：[{last["head"]}]({base}/commit/{last["head"]})。',
    "",
]
lines.extend("- " + link(label, logical) for label, logical in entries)
lines.extend([
    "",
    "实际核验 run：`20261020T150810Z_7f88a519f936`。冻结包的 `correct` 不覆盖之后的时间反演、导数或条件性高频草稿。没有 Lean/Horizon 构建或公理审计。",
    "",
    "执行偏差必须单列：原生核验入口未约束内部子角色，实际观察到至少六个角色并发，超过授权上限三。原件及所有已发现子角色的完成记录保留；数学返回与执行合规性分别报告。",
    "",
    f'数学提交的逐路径原字节回读见[原始回读凭据](../prior_receipts/{last["head"]}_REMOTE_READBACK.json)。终场状态见[独立运行回执](FINAL_OPERATIONAL_RECEIPT.json)。本终场提交自身的回读由外部调用记录，避免自哈希循环。',
    "",
    "所有旧 Goal、旧冻结证明和保护对象保持原状；不自动启动 C153。该导读不是新增数学审查或接受。",
    "",
    "关键 SHA-256：",
    "",
])
for label, logical in [
    ("statement", "math/review_001/STATEMENT.md"),
    ("proof", "math/review_001/PROOF.md"),
    ("native_return", "math/review_001/NATIVE_VERIFICATION.json"),
]:
    lines.append(f'- {label}: `{last["files"][logical]["sha256"]}`')
lines.append("")
target = O / "PUBLICATION_GUIDE.md"
with target.open("x", encoding="utf8", newline="\n") as f:
    f.write("\n".join(lines))
print(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "path": str(target),
                  "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                  "math_commit": last["head"], "new_model_calls": 0}))
