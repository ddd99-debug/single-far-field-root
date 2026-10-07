from pathlib import Path
import hashlib
p=Path("results/20260909T102555Z_4b1d77a9e8a6/arithmetic_rerun/check_exact_algebra.py")
s=p.read_text(encoding="utf-8")
target="0f6717f4ab16d22cc8526d62fa53069f7f57aa69e22acc540a61cf95e93e5f47"
for newline in ["\n","\r\n"]:
    for bom in [b"",b"\xef\xbb\xbf"]:
        for trailing in range(4):
            b=bom+(s.rstrip("\r\n")+newline*trailing).replace("\n",newline).encode("utf-8") if newline=="\n" else bom+(s.rstrip("\r\n").replace("\n","\r\n")+"\r\n"*trailing).encode("utf-8")
            h=hashlib.sha256(b).hexdigest()
            if h==target:
                print(repr({"newline":newline,"bom":bool(bom),"trailing_newlines":trailing,"sha256":h}))

