from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
s=(p/'w2.py').read_text(encoding='utf-8').replace('.read_text()','.read_text(encoding="utf-8")')
s=s.replace("'S2.md'","'S2b.md'").replace("'P2.md'","'P2b.md'").replace("'req2.json'","'req2b.json'")
(p/'w2b.py').write_bytes(s.encode())
s=(p/'w3.py').read_text(encoding='utf-8').replace('.read_text()','.read_text(encoding="utf-8")').replace("'P2.md'","'P2b.md'")
(p/'w3b.py').write_bytes(s.encode())
(p/'ENCODING_FAIL.json').write_bytes(json.dumps({'failure':'w3.py exited1: UnicodeDecodeError under default GBK while reading UTF-8 P2.md. Inspection identified w2.py had also used default read_text on UTF-8 P.md. P2/req2 were never submitted and remain unchanged as failed drafts.','repair':'w2b/w3b explicitly read UTF-8 and write bytes. P2b/req2b are corrected unsubmitted drafts; S3/P3/req3 are the forthcoming complete submitted extension. req1 source/request/response unchanged.','source_failure':'encoding only; no mathematical rejection','prior_shell_failure':'Attempted inline dl2 materializer exited1 with SyntaxError caused by shell quote escaping; no file written. dl2.py subsequently materialized with apply_patch.'},indent=2).encode())
