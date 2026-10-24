from pathlib import Path
import json
A=Path(__file__).resolve().parents[1]
s=(A/'reading/root_read_005.py').read_text(encoding='utf8')
s=s.replace("x=Q[sys.argv[1]];b=(R/x['representative']).read_bytes();", "x=Q[sys.argv[1]];p=next((A/'native'/r/'input/public_corpus'/(x['sha256']+x['ext'])for r in ['reader_A','reader_B']if(A/'native'/r/'input/public_corpus'/(x['sha256']+x['ext'])).exists()),R/x['representative']);b=p.read_bytes();")
(A/'reading/root_read_local_011.py').write_text(s,encoding='utf8')

