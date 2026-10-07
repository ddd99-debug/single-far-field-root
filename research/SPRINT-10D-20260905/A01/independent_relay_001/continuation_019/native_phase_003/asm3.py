"""Assemble the fresh complete smooth physical bridge and exact residual range test."""
from pathlib import Path
import hashlib,json
p=Path('\\\\?\\'+str(Path(__file__).resolve().parent))
statement='\n\n'.join((p/n).read_text(encoding='utf-8') for n in ['S2.md','S3.md','S4.md'])
proof='\n\n'.join((p/n).read_text(encoding='utf-8') for n in ['P2.md','P3.md','P4.md','FLAT.md'])
(p/'proof3.md').write_text(proof,encoding='utf-8')
(p/'req3.json').write_text(json.dumps({'statement':statement,'proof':proof},ensure_ascii=False),encoding='utf-8')
print(json.dumps({'statement_characters':len(statement),'proof_characters':len(proof),'proof_sha256':hashlib.sha256(proof.encode()).hexdigest()}))
