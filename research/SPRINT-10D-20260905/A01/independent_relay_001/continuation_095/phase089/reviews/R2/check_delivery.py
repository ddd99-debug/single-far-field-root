from pathlib import Path
import sys, subprocess, hashlib, json, datetime, shutil, re, csv, difflib, os

W = Path.cwd().resolve()
if os.name == 'nt' and not str(W).startswith('\\\\?\\'):
    W = Path('\\\\?\\'+str(W))
O = W/'staged_continuation/continuation_095/phase089'
F = O/'review_freeze/v002'
R = O/'reviews/R2'
P = F/'expert_packet'
utc = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def write_json(name, data):
    (R/name).write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n',encoding='utf-8')
def run(name, args, cwd=R):
    start=utc()
    r=subprocess.run(args,cwd=cwd,capture_output=True)
    (R/(name+'.stdout.txt')).write_bytes(r.stdout)
    (R/(name+'.stderr.txt')).write_bytes(r.stderr)
    return {'name':name,'command':list(map(str,args)),'start_utc':start,'end_utc':utc(),'exit_code':r.returncode,'stdout_sha256':sha(R/(name+'.stdout.txt')),'stderr_sha256':sha(R/(name+'.stderr.txt'))}

mode=sys.argv[1]
if mode=='replay':
    target=R/'replay'
    shutil.copytree(P/'reproducibility',target,dirs_exist_ok=True)
    rec=run('replay',[sys.executable,str(target/'run_reproduction.py')],target)
    equality={n:{'same_bytes':(target/'reproduction_001'/n).read_bytes()==(P/'reproducibility/reproduction_001'/n).read_bytes(),'sha256':sha(target/'reproduction_001'/n)} for n in ['CERT.json','radial_replay.json','seed_interval.py.stdout.txt','radial_replay.py.stdout.txt','seed_interval.py.stderr.txt','radial_replay.py.stderr.txt']}
    rec['comparisons']=equality
    proof=(W/'staged_continuation/continuation_095/input/frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_text(encoding='utf-8')
    original=(P/'reproducibility/original_certificates/seed_interval_original.py').read_text(encoding='utf-8')
    rec['original_seed_equals_first_fenced_python']=re.findall(r'```python\n(.*?)```',proof,re.S)[0]==original
    rec['diff_exact']= (target/'PORTABLE_HARNESS.diff').read_bytes()==(P/'reproducibility/PORTABLE_HARNESS.diff').read_bytes()
    rec['python_version']=sys.version
    write_json('REPLAY_CHECK.json',rec)
    print(json.dumps(rec,indent=2))
elif mode=='build':
    target=R/'clean_build'
    target.mkdir()
    src={}
    for p in (P/'manuscript').rglob('*.tex'):
        rel=p.relative_to(P/'manuscript')
        dest=target/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(p,dest)
        src[rel.as_posix()]=sha(p)
    records=[run('pdflatex_version',['pdflatex','--version'])]
    for j in (1,2): records.append(run('build_pass_'+str(j),['pdflatex','-interaction=nonstopmode','-halt-on-error','main.tex'],target))
    for key,args in [('pdfinfo',['pdfinfo',str(P/'manuscript/main.pdf')]),('pdffonts',['pdffonts',str(P/'manuscript/main.pdf')]),('extract_supplied',['pdftotext','-layout',str(P/'manuscript/main.pdf'),str(R/'supplied_pdf.txt')]),('extract_rebuilt',['pdftotext','-layout',str(target/'main.pdf'),str(R/'rebuilt_pdf.txt')])]: records.append(run(key,args))
    log=(target/'main.log').read_text(encoding='utf-8',errors='replace')
    text=(R/'supplied_pdf.txt').read_text(encoding='utf-8')
    result={'utc':utc(),'sources':src,'source_unchanged':all(sha(target/k)==v for k,v in src.items()),'records':records,'warnings':re.findall(r'^.*(?:Underfull|Overfull|Warning).*$ ',log,re.M),'warning_lines':[s for s in log.splitlines() if any(q in s for q in ['Underfull','Overfull','Warning'])],'supplied_pdf_sha256':sha(P/'manuscript/main.pdf'),'rebuilt_pdf_sha256':sha(target/'main.pdf'),'extracted_text_equal':(R/'supplied_pdf.txt').read_bytes()==(R/'rebuilt_pdf.txt').read_bytes(),'extracted_text_sha256':sha(R/'supplied_pdf.txt'),'pdf_page_text_lengths':[len(s) for s in text.split('\f') if s.strip()],'double_question_mark': '??' in text}
    write_json('BUILD_CHECK.json',result)
    print(json.dumps(result,indent=2))
elif mode=='inspect':
    target=R/'clean_build'
    # The third pass was separately executed after the clean two-pass warning.
    run('extract_rebuilt_converged',['pdftotext','-layout',str(target/'main.pdf'),str(R/'rebuilt_pdf_converged.txt')])
    log=(target/'main.log').read_text(encoding='utf-8',errors='replace')
    proof=(W/'staged_continuation/continuation_095/input/frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_text(encoding='utf-8')
    block=re.findall(r'```python\n(.*?)```',proof,re.S)[0]
    original=(P/'reproducibility/original_certificates/seed_interval_original.py').read_text(encoding='utf-8')
    delta=''.join(difflib.unified_diff(block.splitlines(True),original.splitlines(True)))
    (R/'EMBEDDED_SOURCE_DIFF.txt').write_text(delta,encoding='utf-8')
    result={'utc':utc(),'converged_pdf_sha256':sha(target/'main.pdf'),'converged_log_sha256':sha(target/'main.log'),'warning_lines':[s for s in log.splitlines() if any(q in s for q in ['Underfull','Overfull','Warning'])],'extracted_text_equals_supplied':(R/'supplied_pdf.txt').read_bytes()==(R/'rebuilt_pdf_converged.txt').read_bytes(),'converged_extracted_sha256':sha(R/'rebuilt_pdf_converged.txt'),'embedded_seed_length':len(block),'portable_original_seed_length':len(original),'embedded_source_delta':delta}
    write_json('CONVERGED_BUILD_AND_SOURCE_CHECK.json',result)
    print(json.dumps(result,indent=2))
    images=R/'pages'
    images.mkdir(exist_ok=True)
    rec=run('render_all_pages',['pdftoppm','-r','68','-png',str(P/'manuscript/main.pdf'),str(images/'page')])
    from PIL import Image,ImageOps,ImageDraw
    pages=sorted(images.glob('page-*.png'))
    sheets=[]
    for start in range(0,len(pages),4):
        selected=pages[start:start+4]
        opened=[Image.open(p).convert('RGB') for p in selected]
        width,height=opened[0].size
        canvas=Image.new('RGB',(2*(width+10),2*(height+35)),(210,210,210))
        draw=ImageDraw.Draw(canvas)
        for j,img in enumerate(opened):
            x=(j%2)*(width+10);y=(j//2)*(height+35)
            canvas.paste(img,(x,y+25));draw.text((x+5,y+5),'PDF page '+str(start+j+1),fill=(0,0,0))
        name='sheet_%02d.png'%(start//4+1)
        canvas.save(images/name)
        sheets.append({'file':name,'pages':list(range(start+1,start+len(selected)+1)),'sha256':sha(images/name)})
    write_json('RENDER_RECEIPT.json',{'utc':utc(),'execution':rec,'page_count':len(pages),'sheets':sheets})
elif mode=='maps':
    maps=list(csv.DictReader((P/'SOURCE_MAP.csv').open(encoding='utf-8-sig',newline='')))
    changes=list(csv.DictReader((P/'CHANGE_CLASSIFICATION.csv').open(encoding='utf-8-sig',newline='')))
    label_locations={}
    for p in (P/'manuscript').rglob('*.tex'):
        for n,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
            for label in re.findall(r'\\label\{([^}]+)\}',line): label_locations[label]=(p.relative_to(P).as_posix(),n)
    ids={r['new_id'] for r in maps}
    missing=sorted(set(label_locations)-ids)
    uncovered=[]
    for label,(path,line) in label_locations.items():
        covered=False
        for row in maps:
            loc=row['new_location']
            if ':' in loc:
                rp,rs=loc.rsplit(':',1)
                if rp==path and re.fullmatch(r'\d+(?:-\d+)?',rs):
                    ends=list(map(int,rs.split('-')))
                    if ends[0]<=line<=ends[-1]:covered=True
        if not covered:uncovered.append(label)
    bad=[]
    for row in maps:
        loc=row['new_location']
        if ':' in loc:
            path,ran=loc.rsplit(':',1)
            if re.fullmatch(r'\d+-\d+',ran):
                a,b=map(int,ran.split('-'))
                p=P/path
                if not p.exists() or b>len(p.read_text(encoding='utf-8').splitlines()) or a<1:bad.append(row)
    scans=[]
    for p in P.rglob('*'):
        if p.is_file() and p.suffix.lower() in ['.tex','.md','.csv','.json','.py','.txt','.diff']:
            for n,line in enumerate(p.read_text(encoding='utf-8-sig',errors='replace').splitlines(),1):
                if re.search(r'\b[A-Z]:[\\/]|/Users/|/home/|(?:sk-|ghp_)[A-Za-z0-9]{12,}|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY',line):scans.append({'path':p.relative_to(P).as_posix(),'line':n,'text':line})
    certpath=W/'staged_continuation/continuation_095/input/c094_audit/reviews/A_MATRIX/INDEPENDENT_CERTIFICATE.json'
    ic=json.loads(certpath.read_text(encoding='utf-8'))
    # Inspect each interval/preconditioner value as parsed data, not a claim of visual numeral-by-numeral reading.
    from decimal import Decimal
    matrices=[x['R_exact_decimal'] for x in ic['preconditioners']]
    candidates=[x['candidate_exact_decimal'] for x in ic['endpoints']]
    numparse=[Decimal(s) for m in matrices+candidates for row in m for s in row]
    result={'utc':utc(),'source_map_rows':len(maps),'classification_rows':len(changes),'tex_labels':len(label_locations),'labels_without_exact_own_row_but_may_be_covered_by_parent':missing,'labels_without_any_covering_source_range':uncovered,'bad_new_ranges':bad,'classification_counts':{k:sum(x['classification']==k for x in changes) for k in ['E0','E1','M1']},'portable_sensitive_path_matches':scans,'c094_independent_certificate':{'sha256':sha(certpath),'parsed_exact_decimal_entries':len(numparse),'matrix_dimensions':[[len(m),len(m[0])] for m in matrices],'candidate_dimensions':[[len(m),len(m[0])] for m in candidates],'contractions':[x['contraction_upper'] for x in ic['preconditioners']],'determinants':{x['u']:x['determinant'] for x in ic['endpoints']},'source_hash_matches':ic['source_sha256']==sha(certpath.parent/'independent_matrix_certificate.py')}}
    write_json('MAP_AND_PORTABILITY_CHECK.json',result)
    print(json.dumps(result,indent=2))
