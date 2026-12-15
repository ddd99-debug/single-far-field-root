"""Build the reading copy from the exact checked mathematics. Inputs stay unchanged."""
from pathlib import Path
from io import BytesIO
import re,hashlib,json,subprocess,sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib import colors
import reportlab
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
fonts=Path(reportlab.__file__).parent/'fonts'
for nm,src in [('StageSans','Vera.ttf'),('StageBold','VeraBd.ttf'),('StageItalic','VeraIt.ttf')]:
    pdfmetrics.registerFont(TTFont(nm,str(fonts/src)))
from pypdf import PdfReader, PdfWriter
base=Path(__file__).resolve().parent
work=base/'tmp'/'pdfs'
dst=base/'output'/'pdf'
for p in (work,dst): p.mkdir(parents=True,exist_ok=True)
def read(s):
    return (base/s).read_text(encoding='utf8')
sources=[('ref','I A','A reference-only uniqueness theorem','IDENTIFICATION','reference-part.md','reference-theorem.md','reference-review-01'),('nf','I B','Nonflatness in every direction','MERIDIAN GEOMETRY','strip-part-v2.md','nonflatness-v2.md','nonflat-review-02'),('base','II','Scale-independent annular exclusion','AXIAL ANNULUS','axial-annulus.md','axial-annulus.md','annulus-review-01')]
def tx(s):
    _,s=s.split('\n',1)
    s=re.sub(r'^#### (.+)$',r'\\subsmall{\1}',s,flags=re.M)
    s=re.sub(r'^### (.+)$',r'\\subhead{\1}',s,flags=re.M)
    s=re.sub(r'^## (.+)$',r'\\subsmall{\1}',s,flags=re.M)
    s=re.sub(r'\*\*([^*]+)\*\*',r'\\textbf{\1}',s)
    s=re.sub(r'^\* ',r'\\noindent\\textcolor{sea}{\\textbullet}\\enspace ',s,flags=re.M)
    s=re.sub(r'^([12])\. ',r'\\noindent\\textcolor{sea}{\\bfseries \1.}\\enspace ',s,flags=re.M)
    s=re.sub(r'\[([^\]\n]+?)\]\((https?://[^)]+)\)',lambda m:'\\href{'+m[2]+'}{'+m[1]+'}',s)
    s=s.replace('c6c6416a2a35d112d3bf56412c0e37d8910d69b1',r'\texttt{\footnotesize c6c6416a2a35d112d3bf\allowbreak 56412c0e37d8910d69b1}')
    s=s.replace('–','--').replace('“','\\textquotedblleft{}').replace('”','\\textquotedblright{}')
    s=s.replace(r'|g|\le 1/2,\quad |A_n',r'\begin{gathered}|g|\le 1/2,\quad |A_n').replace(r'\text{on the vertical interval},\qquad',r'\text{on the vertical interval},\\').replace(r'\text{on both arms}.   \tag{7}',r'\text{on both arms}.\end{gathered}\tag{7}')
    return s
def windows(c,left,width):
    """Two local comparison windows. Colored regions specify the hypotheses only."""
    ink=colors.HexColor('#142D42')
    sea=colors.HexColor('#006B69')
    grid=colors.HexColor('#A9C0C6')
    ice=colors.HexColor('#EBF6F4')
    warm=colors.HexColor('#AF5530')
    sand=colors.HexColor('#F7E8DC')
    c.saveState()
    y=94
    w=(width-18)/2
    for j in range(2):
        x=left+j*(w+18)
        c.setFillColor(colors.HexColor('#F7F9FB'))
        c.roundRect(x,y,w,119,5,stroke=0,fill=1)
        c.setFillColor(ink)
        c.setFont('StageBold',8.5)
        c.drawString(x+11,y+101,('II    /    AXIAL WINDOW','I B    /    OFF-AXIS STRIP')[j])
        xx=x+22
        yy=y+17
        a=w-42
        mid=xx+(a/2 if j else 0)
        hi=71
        c.setFillColor(ice)
        c.setStrokeColor(grid)
        c.setLineWidth(.55)
        c.rect(xx,yy,a,hi,stroke=1,fill=1)
        band=16
        c.setFillColor(sand)
        c.rect(mid-j*band,yy,(1+j)*band,hi,stroke=0,fill=1)
        c.setStrokeColor(warm)
        c.setDash([2.6,2.4])
        c.line(mid+band,yy,mid+band,yy+hi)
        if j:c.line(mid-band,yy,mid-band,yy+hi)
        c.setDash()
        c.setFillColor(warm)
        path=c.beginPath()
        path.moveTo(mid+3,yy)
        path.curveTo(mid+11,yy+23,mid-3,yy+36,mid+7,yy+hi)
        path.lineTo(mid+12,yy+hi)
        path.curveTo(mid+5,yy+36,mid+15,yy+26,mid+9,yy)
        path.close()
        c.drawPath(path,stroke=0,fill=1)
        c.setFillColor(sea)
        c.setFont('StageItalic',12.5)
        orig=(mid+band+xx+a)/2
        c.drawCentredString(orig,yy+hi/2+2,'E')
        if j:c.drawCentredString((mid-band+xx)/2,yy+hi/2+2,'E')
        c.setFont('StageSans',7.5)
        c.drawCentredString(orig,yy+hi/2-10,'free side')
        if j:c.drawCentredString((mid-band+xx)/2,yy+hi/2-10,'free side')
        c.setFillColor(ink)
        if not j:
            c.setStrokeColor(ink); c.setLineWidth(1); c.line(xx,yy-3,xx,yy+hi+3)
            c.saveState(); c.translate(xx-6,yy+hi/2); c.rotate(90)
            c.drawCentredString(0,0,'axis'); c.restoreState()
        c.setFillColor(warm)
        c.setFont('StageBold',7.5)
        c.drawCentredString(mid+7,yy-10,'K')
    c.restoreState()

def build():
    body=read('report-start.tex')
    verdict=[]
    for key,number,short,subtitle,file,full,review in sources:
        s=read(file)
        orig=read(full)
        assert orig.startswith(s)
        if key!='base':
            assert orig.endswith(read('axial-annulus.md').replace('# A scale','### A scale',1).replace('## Statement','### Statement of the annulus theorem').replace('## Proof','### Proof of the annulus theorem'))
        req=json.loads(read(review+'/request.json'))
        assert req['proof']==orig
        sha=hashlib.sha256(orig.encode('utf8')).hexdigest()
        title=s.splitlines()[0].lstrip('# ')
        body+='\n\\chapterstart{'+key+'}{'+number+' / '+short+'}{'+number+r'\quad / \quad '+subtitle+'}{'+title+'}\n'+tx(s)+'\n'
        if (base/review/'binding.json').exists():
            evidence=json.loads(read(review+'/binding.json'))
            assert evidence['proof_sha256']==sha
            result=evidence['verdict']
            if result!='correct' or evidence['gaps'] or evidence['critical_errors']:raise ValueError(review)
            code=evidence['run_id'].replace('_',r'\_')
            status=r'\textcolor{sea}{\textbf{correct}}\quad 0 项缺口，0 项关键错误'
        else:
            if '--final' in sys.argv:raise ValueError('Waiting '+review)
            code='pending'
            status=r'\textbf{审核中}'
        verdict.append(r'\textsf{\bfseries '+number+r'}\quad{\small\texttt{'+code+r'}}\hfill '+status+r'\par')
    body+=read('report-end.tex').replace(r'\verdicts','\n'.join(verdict))
    tex=work/'report.tex'
    tex.write_text(body,encoding='utf8')
    for i in range(2):
        q=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','report.tex'],cwd=work,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if q.returncode:
            print(q.stdout.decode('utf8','replace')[-1680:])
            raise SystemExit(1)
    log=(work/'report.log').read_text(encoding='utf8',errors='replace')
    print('\n'.join(l for l in log.splitlines() if any(k in l for k in ['Overfull','LaTeX Warning','Missing character','undefined','Font Warning'])))
    labels={k:int(n) for k,n in re.findall(r'\\newlabel\{(ref|nf|base|review)\}\{\{[^}]*\}\{(\d+)\}',(work/'report.aux').read_text(encoding='utf8'))}
    print('sections',labels)
    notes={'ref':'I A     /     REFERENCE GEOMETRY','nf':'I B     /     MERIDIAN GEOMETRY','base':'II     /     AXIAL ANNULUS','review':'III     /     AUDIT AND SCOPE'}
    raw=PdfReader(str(work/'report.pdf'))
    writer=PdfWriter(clone_from=raw)
    for number,page in enumerate(writer.pages,1):
        width,height=float(page.mediabox.width),float(page.mediabox.height)
        buf=BytesIO()
        top=Canvas(buf,pagesize=(width,height),pageCompression=1,initialFontName="StageSans")
        edge=24*72/25.4
        top.setStrokeColor(colors.HexColor('#B2C9CE'))
        top.setLineWidth(.65)
        top.setFillColor(colors.HexColor('#36566B'))
        if number==1: windows(top,edge,width-2*edge)
        if number>1:
            key=max((k for k in labels if labels[k]<=number),key=lambda k:labels[k])
            top.setFont('StageBold',8.35)
            top.drawString(edge,height-40,notes[key])
            top.setFont('StageSans',7.9)
            top.drawRightString(width-edge,height-40,'CB     /     SINGLE FAR FIELD')
            top.line(edge,height-48,width-edge,height-48)
        top.line(edge,47,width-edge,47)
        top.setFont('StageSans',8.35)
        top.drawString(edge,32,'3D   /   AXIAL PLANE WAVE        +        INDEPENDENT RESEARCH STAGE')
        top.setFont('StageBold',8.8)
        top.drawRightString(width-edge,32,'%02d    /    %02d'%(number,len(writer.pages)))
        top.showPage()
        top.save()
        buf.seek(0)
        page.merge_page(PdfReader(buf).pages[0])
    if hasattr(writer,'compress_identical_objects'):writer.compress_identical_objects(remove_unreferenced=False)
    out=dst/'CB-axial-stage.pdf'
    with out.open('wb') as f:writer.write(f)
    print('pages',len(PdfReader(out).pages),out.stat().st_size)
    subprocess.run(['pdftoppm','-r','76','-png',str(out),str(work/'p')],check=True)
    from PIL import Image
    pages=sorted(work.glob('p-*.png'))
    for start in range(0,len(writer.pages),12):
        contact=Image.new('RGB',(4*232,3*324),'#dbe4e8')
        for j,path in enumerate(pages[start:min(start+12,len(writer.pages))]):
            with Image.open(path) as im:
                im.thumbnail((224,316))
                contact.paste(im,(j%4*232+4,j//4*324+4))
        contact.save(work/('sheet'+str(1+start//12)+'.png'))
if __name__=='__main__':build()
