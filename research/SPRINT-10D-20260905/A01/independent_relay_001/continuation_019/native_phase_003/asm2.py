"""Assemble the exact complete second-jet and all-order physical proof request."""
from pathlib import Path
import hashlib, json
p=Path('\\\\?\\'+str(Path(__file__).resolve().parent))
statement=(p/'S2.md').read_text(encoding='utf-8')+'\n\n'+(p/'S3.md').read_text(encoding='utf-8')
proof=(p/'P2.md').read_text(encoding='utf-8')+'\n\n'+(p/'P3.md').read_text(encoding='utf-8')
(p/'proof2.md').write_text(proof,encoding='utf-8')
(p/'req2.json').write_text(json.dumps({'statement':statement,'proof':proof},ensure_ascii=False),encoding='utf-8')
print(json.dumps({'statement_characters':len(statement),'proof_characters':len(proof),'proof_sha256':hashlib.sha256(proof.encode()).hexdigest()}))
