from pathlib import Path
p=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/1808.01425.pdf')
try:
    from pypdf import PdfReader
    r=PdfReader(p)
    p.with_suffix('.txt').write_text('\n'.join(x.extract_text() or '' for x in r.pages),encoding='utf-8')
    print('pypdf extraction complete:',len(r.pages),'pages')
except Exception as e:
    print(repr(e))
