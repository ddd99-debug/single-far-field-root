from pathlib import Path
import json
A=Path(__file__).resolve().parents[1]
s=(A/'runtime/read_protected_goals_012.py').read_text(encoding='utf8')
ids=[json.loads((A/'runtime'/r/'THREAD_START.json').read_text(encoding='utf8'))['thread_id']for r in ['reader_A','reader_B','reader_A_staged_002','reader_B_staged_002']]
start=s.index('ids=');end=s.index('\nexe=',start)
s=s[:start]+'ids='+repr(ids)+s[end:]
s=s.replace('PROTECTED_GOALS_READONLY.json','OWNED_GOALS_READONLY.json')
s=s.replace("'goal_status':'UNKNOWN','returned_goal_id':None", "'goal_status':('NO_GOAL' if 'result' in v and g is None else 'UNKNOWN'),'returned_goal_id':None")
(A/'runtime/read_owned_goals_018.py').write_text(s,encoding='utf8')
(A/'runtime/OWNED_GOAL_PREPARATION_ERROR.txt').write_text('The initial PowerShell nested-quote Python -c preparation command failed before execution with ParserError: Unexpected token ). No model, Goal read or Goal mutation occurred. Replaced by this saved script; no permission or policy change.\n',encoding='utf8')
