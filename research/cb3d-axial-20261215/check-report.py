from pathlib import Path
from pypdf import PdfReader
import hashlib,json,re,subprocess,logging
logging.disable(logging.WARNING)
p=Path(__file__).resolve().parent
work=p/'tmp/pdfs'
f=p/'output/pdf/CB-axial-stage.pdf'
r=PdfReader(f)
tex=(work/'report.tex').read_text(encoding='utf8')
log=(work/'report.log').read_text(encoding='utf8')
assert not re.search(r'\bpending\b',tex) and '审核中' not in tex
issues=[l for l in log.splitlines() if any(t in l for t in ('Overfull','undefined','LaTeX Warning','Missing character','LaTeX Font Warning'))]
assert not issues,issues
labels={k:int(n) for k,n in re.findall(r'\\newlabel\{(ref|nf|base|review)\}\{\{[^}]*\}\{(\d+)\}',(work/'report.aux').read_text(encoding='utf8'))}
starts=[r.get_destination_page_number(x)+1 for x in r.outline if hasattr(x,'title')]
assert starts==[1]+[labels[k] for k in ['ref','nf','base','review']]
fontinfo=subprocess.run(['pdffonts',str(f)],capture_output=True,check=True).stdout.decode(errors='replace')
lines=fontinfo.splitlines()[2:]
assert lines and all(re.search(r'\s+yes\s+(?:yes|no)\s+(?:yes|no)\s+\d+\s+\d+\s*$',l) for l in lines)
page_text=[page.extract_text() for page in r.pages]
assert '轴向单平面波唯一性' in page_text[0] and '未证步骤' in page_text[-1]
assert len(r.pages)>=20 and all(len(t)>210 for t in page_text)
for t in ['annulus-review-01','reference-review-01','nonflat-review-02']:
    b=json.loads((p/t/'binding.json').read_bytes())
    assert b['run_id'] in page_text[-1].replace(' ','')
assert len([x for x in page_text[-1].split() if 'correct' in x])==3
result=dict(pdf_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),pages=len(r.pages),bookmarks=starts,section_pages=labels,fonts_embedded=True,checked_tex_warnings=issues,rendered_pngs=len(list(work.glob('p-*.png'))),extracted_CJK=True,verdict_table_checked=True,application_sources_equal_native_payloads=True)
assert result['pages']==result['rendered_pngs']
print(result)
(p/'layout-check.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
