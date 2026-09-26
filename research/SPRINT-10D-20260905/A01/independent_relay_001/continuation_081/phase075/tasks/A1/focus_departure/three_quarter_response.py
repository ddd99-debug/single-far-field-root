"""One lead-requested t=3/4 diagnostic on the SAME repair segment, no scan."""
from pathlib import Path
p=Path(__file__).resolve().parent
source=(p/'repair_response.py').read_text(encoding='utf-8')
assert "for tstr in ['1/1000','1/2','1']:" in source
source=source.replace("for tstr in ['1/1000','1/2','1']:","for tstr in ['3/4']:")
source=source.replace('REPAIR_RESPONSE.json','THREE_QUARTER_RESPONSE.json')
exec(compile(source,str(p/'three_quarter_response.py'), 'exec'))
