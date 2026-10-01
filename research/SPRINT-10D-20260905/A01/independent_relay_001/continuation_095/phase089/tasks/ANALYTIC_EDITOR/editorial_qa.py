from pathlib import Path
import re,json,hashlib
base=Path(__file__).resolve().parents[2]
files=[base/'manuscript/sections/central.tex',base/'manuscript/appendices/infinite_inverse.tex',base/'manuscript/appendices/analytic_foundations.tex']
out=[]
for path in files:
    s=path.read_text(encoding='utf-8')
    s=re.sub(r'(?<![A-Za-z\\])qquad\b',r'\\qquad',s)
    s=re.sub(r'(?<![A-Za-z\\])quad\b',r'\\quad',s)
    s=s.replace('Q_{†}',r'Q_{\mathrm{tail}}').replace('Q_{‡}',r'Q_{\mathrm{re}}')
    s=s.replace(r'\mathscr R',r'\mathcal R').replace(r'\mathscr S',r'\mathcal S').replace(r'\mathscr J',r'\mathcal J')
    path.write_text(s,encoding='utf-8',newline='\n')
    stack=[]; errors=[]
    for m in re.finditer(r'\\(begin|end)\{([^}]+)\}',s):
        if m.group(1)=='begin': stack.append((m.group(2),s[:m.start()].count('\n')+1))
        elif not stack or stack[-1][0]!=m.group(2): errors.append(('environment',m.group(0)))
        else:stack.pop()
    labels=re.findall(r'\\label\{([^}]+)\}',s)
    non_ascii=sorted(set(c for c in s if ord(c)>127))
    controls=sorted(set(ord(c) for c in s if ord(c)<32 and c not in '\n\r\t'))
    out.append({'file':str(path.relative_to(base)),'lines':len(s.splitlines()),'bytes':len(s.encode()),'sha256':hashlib.sha256(s.encode()).hexdigest(),'labels':labels,'environment_errors':errors,'unclosed_environments':stack,'non_ascii':non_ascii,'control_characters':controls})
(Path(__file__).parent/'SYNTAX_QA.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
