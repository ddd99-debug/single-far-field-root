from pathlib import Path
import difflib,hashlib,json
D=Path(__file__).resolve().parent
rs=[json.loads((D/f'request_snapshots/req{i}/request.json').read_bytes()) for i in [1,2]]
a,b=rs
assert a['statement'].split('Scope:',1)[0]==b['statement'].split('Scope:',1)[0]
assert a['proof'].split('## 7. Terminal reach',1)[0]==b['proof'].split('## 7. Terminal reach',1)[0]
assert a['proof'].split('# Appendix F0:',1)[1]==b['proof'].split('# Appendix F0:',1)[1]
lines=['# Root req2 repair content check','', 'Only the supplementary sphere-uniqueness scope claim was removed. A-D, carrying proof sections 0-6 and every complete appendix are byte-identical. Req1 remains rejected; req2 status requires its actual fresh return.', '']
for key in ['statement','proof']:
    lines+=['## '+key, '', '```diff']
    lines+=list(difflib.unified_diff(a[key].splitlines(),b[key].splitlines(),fromfile='req1/'+key,tofile='req2/'+key,lineterm=''))
    lines+=['```','']
(D/'ROOT_REQ2_REPAIR_CHECK.md').write_text('\n'.join(lines),encoding='utf-8')
print('\n'.join(lines))
