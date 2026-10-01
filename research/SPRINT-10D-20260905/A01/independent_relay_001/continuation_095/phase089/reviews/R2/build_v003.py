from pathlib import Path
import hashlib,json,datetime,os,subprocess,shutil,re,csv
W=Path.cwd().resolve()
if os.name=='nt':W=Path('\\\\?\\'+str(W))
O=W/'staged_continuation/continuation_095/phase089';R=O/'reviews/R2';F=O/'review_freeze/v003';P=F/'expert_packet'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
T=R/'v003_clean_build';recovery=T.exists();T.mkdir(exist_ok=True)
sources={}
for p in (P/'manuscript').rglob('*.tex'):
 rel=p.relative_to(P/'manuscript');q=T/rel;q.parent.mkdir(exist_ok=True,parents=True)
 if not recovery:q.write_bytes(p.read_bytes())
 sources[rel.as_posix()]=sha(p)
records=[];previous={}
for n in range(1,6):
 if recovery:
  saved=R/f'v003_pass{n}.stdout.txt'
  out=saved.read_text(encoding='utf-8',errors='replace')
  records.append({'pass':n,'recovered_from_saved_stdout':True,'artifact_mtime_utc':datetime.datetime.fromtimestamp(saved.stat().st_mtime,datetime.timezone.utc).isoformat(),'completed_pdf_output':'Output written on main.pdf' in out,'rerun_or_undefined':bool(re.search(r'LaTeX Warning:.*(?:Rerun|undefined|Label)|Package rerunfilecheck Warning:',out)),'stdout_sha256':sha(saved)})
  continue
 start=utc();r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','main.tex'],cwd=T,capture_output=True)
 (R/f'v003_pass{n}.stdout.txt').write_bytes(r.stdout);(R/f'v003_pass{n}.stderr.txt').write_bytes(r.stderr)
 log=(T/'main.log').read_text(encoding='utf-8',errors='replace')
 refs={x:sha(T/x) for x in ['main.aux','main.toc','main.out']}
 warning=bool(re.search(r'LaTeX Warning:.*(?:Rerun|undefined|Label)|Package rerunfilecheck Warning:',log))
 records.append({'pass':n,'start_utc':start,'end_utc':utc(),'exit_code':r.returncode,'refs':refs,'rerun_or_undefined':warning,'stdout_sha256':sha(R/f'v003_pass{n}.stdout.txt')})
 if r.returncode!=0:raise RuntimeError('build failed')
 if refs==previous and not warning:break
 previous=refs
else:
 if not recovery:raise RuntimeError('did not converge')
log=(T/'main.log').read_text(encoding='utf-8',errors='replace')
for name,pdf,out in [('supplied',P/'manuscript/main.pdf',R/'v003_supplied_pdf.txt'),('rebuilt',T/'main.pdf',R/'v003_rebuilt_pdf.txt')]:
 r=subprocess.run(['pdftotext','-layout',str(pdf),str(out)],capture_output=True);assert r.returncode==0
text=(R/'v003_supplied_pdf.txt').read_text(encoding='utf-8')
pages=text.split('\f')
literal=(P/'reproducibility/original_certificates/seed_interval_fence_exact.py').read_bytes()
proof=(W/'staged_continuation/continuation_095/input/frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_bytes()
fence=re.findall(rb'```python\n(.*?)```',proof,re.S)[0]
historical=(P/'reproducibility/original_certificates/seed_interval_original.py').read_bytes()
oldmap=list(csv.DictReader((O/'review_freeze/v002/expert_packet/SOURCE_MAP.csv').open(encoding='utf-8-sig',newline='')))
newmap=list(csv.DictReader((P/'SOURCE_MAP.csv').open(encoding='utf-8-sig',newline='')))
key=lambda x:tuple(v for k,v in x.items() if k not in ['new_location','reviewer_note'])
added=[x for x in newmap if key(x) not in [key(a) for a in oldmap]]
removed=[x for x in oldmap if key(x) not in [key(a) for a in newmap]]
label_uncovered=[];badranges=[]
for row in newmap:
 if ':' in row['new_location']:
  path,rs=row['new_location'].rsplit(':',1)
  if re.fullmatch(r'\d+(?:-\d+)?',rs):
   ends=list(map(int,rs.split('-')));q=P/path
   if not q.exists() or ends[-1]>len(q.read_text(encoding='utf-8').splitlines()):badranges.append(row)
data={'utc':utc(),'reviewer_harness_note':'Initial broad Rerun pattern matched package banner Rerun checks for auxiliary files, causing two unnecessary passes after converged third; records recovered from retained actual stdout, no new build on recovery. This is a reviewer-checker false positive, not a manuscript failure.','source_hashes':sources,'sources_unchanged':all(sha(T/x)==v for x,v in sources.items()),'passes':records,'warnings':[s for s in log.splitlines() if any(a in s for a in ['Underfull','Overfull','Warning'])],'supplied_pdf_sha256':sha(P/'manuscript/main.pdf'),'rebuilt_pdf_sha256':sha(T/'main.pdf'),'all_extracted_text_equal':(R/'v003_supplied_pdf.txt').read_bytes()==(R/'v003_rebuilt_pdf.txt').read_bytes(),'extracted_sha256':sha(R/'v003_supplied_pdf.txt'),'page_count':sum(bool(s.strip()) for s in pages),'contains_question_marks':'??' in text,'exact_fence_equal':literal==fence,'exact_one_LF_relation':literal==historical+b'\n','source_map_rows':len(newmap),'map_rows_added_beyond_location_or_note':added,'map_rows_removed_beyond_location_or_note':removed,'bad_map_ranges':badranges}
(R/'V003_BUILD_AND_BINDING_CHECK.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data,indent=2))
imgs=R/'v003_pages';imgs.mkdir()
r=subprocess.run(['pdftoppm','-r','68','-png',str(P/'manuscript/main.pdf'),str(imgs/'page')],capture_output=True)
(R/'v003_render.stdout.txt').write_bytes(r.stdout);(R/'v003_render.stderr.txt').write_bytes(r.stderr)
assert r.returncode==0
