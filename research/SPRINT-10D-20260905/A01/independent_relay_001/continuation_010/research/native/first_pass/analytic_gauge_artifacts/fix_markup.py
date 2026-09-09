"""Normalize prose math delimiters; preserve the pre-edit proof beside this script."""
from pathlib import Path
import re

p = Path("results/relay001/continuation_010/analytic_gauge.md")
text = p.read_text(encoding="utf-8")
text = text.replace(r"\over\Delta_l}quad(l\ne1)", r"\over\Delta_l}\quad(l\ne1)")

def wrap_prose(line):
    line = line.replace(r"\(", "(").replace(r"\)", ")")
    def walk(s):
        out = []
        i = 0
        while i < len(s):
            if s[i] != "(":
                out.append(s[i])
                i += 1
                continue
            depth = 1
            j = i + 1
            while j < len(s) and depth:
                if s[j] == "(":
                    depth += 1
                elif s[j] == ")":
                    depth -= 1
                j += 1
            if depth:
                raise ValueError(f"Unmatched prose parenthesis: {line}")
            inner = s[i+1:j-1]
            ref = bool(re.fullmatch(r"D\d+|\d+\.\d+", inner))
            narrative = inner.startswith(("the ", "with ", "where ", "not "))
            math = not ref and not narrative and (
                any(c in inner for c in "\\_^=<>")
                or bool(re.fullmatch(r"[A-Za-z]+(?:[,+/!-][A-Za-z0-9]+)*", inner))
            )
            out.append((r"\(" + inner + r"\)") if math else ("(" + walk(inner) + ")"))
            i = j
        return "".join(out)
    return walk(line)

display = False
fence = False
lines = []
for line in text.splitlines():
    if line.startswith(chr(96)*3):
        fence = not fence
    if line.strip() == r"\[":
        display = True
    elif line.strip() == r"\]":
        display = False
        lines.append(line)
        continue
    if not display and not fence and not line.startswith("#"):
        line = wrap_prose(line)
    lines.append(line)
fixed = "\n".join(lines) + "\n"
assert fixed.count(r"\(") == fixed.count(r"\)")
assert fixed.count(r"\[") == fixed.count(r"\]")
assert "}quad" not in fixed
p.write_text(fixed, encoding="utf-8")
print(f"Normalized {fixed.count(chr(92)+'(')} inline math spans; mathematical content unchanged.")
