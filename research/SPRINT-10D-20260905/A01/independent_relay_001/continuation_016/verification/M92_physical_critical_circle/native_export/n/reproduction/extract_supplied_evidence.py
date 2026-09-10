"""Extract explicitly titled accompanying code/data fences, not the mathematical proof."""
from pathlib import Path
import hashlib, json, re
root=Path(__file__).resolve().parent
source=(root.parent/'prompt.md').read_text(encoding='utf-8')
records=[]
for name in ('certify.py','dyadic_interval.py','check_exported_assertions.py','certificate_output.txt','certificate_core_exact.json','certificate_tail_exact.json'):
    match=re.search(r'^# Complete accompanying file: '+re.escape(name)+r'\s*\n\s*```[^\n]*\n(.*?)\n```', source, re.M|re.S)
    assert match, name
    supplied=match.group(1)+'\n'
    target=root/('supplied_'+name)
    target.write_text(supplied, encoding='utf-8', newline='\n')
    record={'file':name,'supplied_extracted_sha256':hashlib.sha256(supplied.encode()).hexdigest()}
    if name.endswith('.py'):
        actual=(root/name).read_text(encoding='utf-8')
        record['equal_ignoring_only_trailing_blank_lines']=actual.rstrip('\n')==supplied.rstrip('\n')
        assert record['equal_ignoring_only_trailing_blank_lines'], name
    records.append(record)
(root/'supplied_extraction.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
print(json.dumps(records,indent=2))
