from pathlib import Path
import json,hashlib
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
s=(p/'S.md').read_text(encoding='utf-8')
g=(p/'G.md').read_text(encoding='utf-8')
req={'statement':s,'proof':g}
(p/'req1.json').write_text(json.dumps(req,ensure_ascii=False,indent=2),encoding='utf-8')
(p/'proof1.md').write_text(g,encoding='utf-8')
print(json.dumps(req,ensure_ascii=True))
