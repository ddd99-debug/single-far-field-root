"""Enumerate uploaded historical text blobs/aliases and extract unadjudicated claim units."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,re,functools
A=Path(__file__).resolve().parents[1];R=A.parent;G=R/'continuation_097/native/generation'
scope=json.loads((A/'CORPUS_SCOPE.json').read_bytes());B=Path(scope['mirror_path'])
OUT=A/'corpus_index';OUT.mkdir();ST=G/'inputs/c107/corpus_text';ST.mkdir(parents=True)
def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args):return subprocess.run(['git','-c','core.longpaths=true','--git-dir='+str(B),*args],capture_output=True,check=True).stdout
parents={}
for l in git('rev-list','--parents','--all').decode().splitlines():
    x=l.split();parents[x[0]]=x[1:]
@functools.lru_cache(None)
def ancestors(c):
    a=set()
    for p in parents.get(c,[]):a.add(p);a.update(ancestors(p))
    return frozenset(a)
pre='277867aac075f0a6a9f4a4e3110963e00f26f08a';pre_set=set(ancestors(pre))|{pre}
c106='af9b4e6381283b0eaf5cdd72ce7c33c668d5a909';main_set=set(ancestors(c106))|{c106}
save(OUT/'COMMIT_PARENTS.json',parents)
# -m enumerates merge changes against each parent, and --root includes root trees.
raw=git('log','--all','--root','-m','--no-renames','--format=COMMIT:%H','--raw','-z','--full-index','--abbrev=40')
(OUT/'HISTORY_RAW.z').write_bytes(raw)
objects={};commit=None;parts=raw.split(b'\0');i=0
while i<len(parts):
    token=parts[i].strip(b'\r\n')
    if token.startswith(b'COMMIT:'):commit=token[7:].decode().strip()
    elif token.startswith(b':'):
        meta=token.decode().split()
        if len(meta)>=5 and i+1<len(parts):
            path=parts[i+1].decode('utf-8');i+=1;old,new,status=meta[2],meta[3],meta[4]
            if new!='0'*40:
                obj=objects.setdefault(new,{})
                obj.setdefault(path,set()).add(commit)
    i+=1
save(OUT/'OBJECT_CENSUS.json',{'observed_utc':now(),'all_reachable_changed_objects':len(objects),'history_complete_for_readable_commits':True})
private=re.compile(r'(^|/)(runtime|\.runtime|private|live_memory|live-memory|memory|transcripts?)(/|$)|native_events|rollout-|stderr\.private|\.private\.|thread_dump|private_transcript|event_stream',re.I)
infra=re.compile(r'(^|/)(\.git|\.github|node_modules|\.agents|\.codex|skills|scripts)(/|$)',re.I)
mathplace=re.compile(r'(^|/)(research|rounds?|G|MATH|proofs?|results|auxiliary|web|archive|audits?|lanes?|blind|rethlas|experiments?)(/|$)',re.I)
suffs={'.md','.tex','.txt','.json','.jsonl'}
excluded=[];candidates={}
for oid,aliases in objects.items():
    accepted=[]
    for path,cs in aliases.items():
        reason=None
        if Path(path).suffix.lower() not in suffs:reason='NON_TEXT_OR_CODE_ASSET_INDEX_ONLY'
        elif private.search(path):reason='PRIVATE_OPERATION_OR_MEMORY_NOT_PROOF_EVIDENCE'
        elif infra.search(path):reason='INFRASTRUCTURE_CODE_NOT_MATHEMATICAL_BODY'
        elif not mathplace.search(path) and not re.search(r'PROOF|THEOREM|STATEMENT|CONJECTURE|lemma|数学',path,re.I):reason='NON_MATH_LOCATION_METADATA_ONLY'
        if reason:excluded.append({'oid':oid,'path':path,'reason':reason});continue
        accepted.append({'path':path,'introduced_commits':sorted(cs)})
    if accepted:candidates[oid]=accepted
save(OUT/'EXCLUDED_PATH_CLASSES.json',excluded)
save(OUT/'ALIAS_CENSUS.json',candidates)
# Read each accepted blob exactly once, never private operation or live-memory blobs.
p=subprocess.Popen(['git','--git-dir='+str(B),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
units=(A/'CLAIM_INDEX.jsonl').open('x',encoding='utf-8');blobfile=(OUT/'BLOB_INDEX.jsonl').open('x',encoding='utf-8')
hits=(OUT/'C106_PRIOR_HITS.jsonl').open('x',encoding='utf-8')
headpat=re.compile(r'^(#{1,6})\s+(.+)|\\(?:sub)*section\*?\{(.+)\}')
claimpat=re.compile(r'theorem|proposition|lemma|statement|proof|conclusion|assumption|scope|result|rejection|correct|定理|命题|引理|陈述|证明|结论|假设|贡献|拒绝|范围',re.I)
terms={
 'gaussian':r'gauss|高斯',
 'radial_web':r'radial.{0,20}(?:web|bulge|sheet|graph)|径向.{0,12}(?:网|薄|鼓|图)|R_?1.{0,10}b\+H',
 'conical_sheet':r'conical|cone[- ]?(?:sheet|cap|sector)|锥(?:形|面|域)|锥屏',
 'spherical_cap':r'spherical cap|angular.{0,16}(?:Dirichlet|spectrum)|球冠|角.{0,8}(?:谱|本征)',
 'coincident_rim':r'coincident.{0,15}(?:rim|end)|same.{0,15}(?:radius|rim)|共同.{0,10}(?:外沿|边缘)',
 'exposed_ray':r'exposed ray|ray.{0,22}(?:analytic|infinity|continu)|射线|暴露.{0,8}(?:直线|边|壁)',
 'mosco_screen':r'Mosco|screen.{0,18}trace|双侧.{0,8}(?:迹|零)|屏.{0,8}迹|zero.extension',
 'thin_shell':r'thin[- ]shell|薄壳|Poincar[eé]|lambda.?1|λ.?1',
 'tube_radius':r'tube[- ]radius|tree.{0,15}tube|thin.{0,15}(?:tube|rod)|树.{0,6}管|细(?:管|杆)|连接.{0,6}管',
 'finite_angular_support':r'finite.{0,30}(?:angular|harmonic|mode)|有限.{0,12}(?:角模|角谱|球谐|模态)',
 'zero_chamber':r'zero[- ](?:chamber|wall)|零(?:腔|壁)|nodal.{0,12}(?:domain|chamber)',
 'offwall_rate':r'off[- ]wall|separated.{0,10}target|R.{0,10}(?:-1/2|−1/2)|离壁',
 'normalization':r'amplitude.{0,12}(?:normal|scal)|scalar.{0,12}(?:normal|scal)|振幅.{0,8}(?:归一|缩放)|重标定'}
rx={k:re.compile(v,re.I) for k,v in terms.items()}
nunits=0;ntext=0;nhit=0;totalbytes=0;bad=[];digest_aliases={}
for idx,(oid,aliases) in enumerate(sorted(candidates.items())):
    p.stdin.write((oid+'\n').encode());p.stdin.flush()
    header=p.stdout.readline().decode().split()
    if len(header)!=3 or header[1]!='blob':bad.append({'oid':oid,'header':header});continue
    size=int(header[2]);body=p.stdout.read(size);assert p.stdout.read(1)==b'\n'
    try:text=body.decode('utf-8-sig')
    except UnicodeDecodeError:bad.append({'oid':oid,'reason':'NOT_UTF8_TEXT'});continue
    if '\x00'in text:bad.append({'oid':oid,'reason':'BINARY_CONTENT'});continue
    digest=sha(body);digest_aliases.setdefault(digest,[]).append(oid)
    (ST/(oid+'.txt')).write_bytes(body)
    allcs=set(c for a in aliases for c in a['introduced_commits'])
    earliest=sorted(c for c in allcs if not any(d!=c and d in ancestors(c) for d in allcs))
    line=text.splitlines();ntext+=1;totalbytes+=size
    row={'blob_oid':oid,'sha256':digest,'bytes':size,'line_count':len(line),'aliases':aliases,'minimal_locatable_commits':earliest,'earliest_order':'ORDERED'if len(earliest)==1 else'UNORDERED','pre_C106_reachable':bool(allcs&pre_set),'C106_ancestor_reachable':bool(allcs&main_set),'staged_path':'inputs/c107/corpus_text/'+oid+'.txt','evidence_level':'EXPLICIT_TEXT_UNADJUDICATED','full_proof_read_by_model':False}
    blobfile.write(json.dumps(row,ensure_ascii=False)+'\n')
    heads=[(n,m[2]or m[3]) for n,s in enumerate(line,1) if (m:=headpat.match(s))]
    intervals=[]
    if not heads:intervals=[(1,len(line),aliases[0]['path'])]
    else:
        if heads[0][0]>1:intervals.append((1,heads[0][0]-1,'preamble'))
        intervals += [(lo,heads[j+1][0]-1 if j+1<len(heads) else len(line),title) for j,(lo,title) in enumerate(heads)]
    for lo,hi,title in intervals:
        unit='\n'.join(line[lo-1:hi]);isclaim=bool(claimpat.search(title)) or not heads
        if not unit.strip():continue
        status='FAILED_OR_REJECTED_ATTEMPT'if re.search(r'reject|failed|wrong|拒绝|失败',title,re.I) else 'UNADJUDICATED_EXTRACTED_UNIT'
        u={'id':oid+':'+str(lo)+'-'+str(hi),'blob_oid':oid,'sha256':digest,'path':aliases[0]['path'],'commit':earliest[0] if len(earliest)==1 else None,'minimal_locatable_commits':earliest,'order':row['earliest_order'],'line_start':lo,'line_end':hi,'heading':title,'unit_text_sha256':sha(unit.encode()),'claim_candidate':isclaim,'evidence_level':status,'dimension':'3 (text detected)'if re.search(r'R.?3|three[- ]dimensional|三维',unit)else'UNKNOWN','boundary_condition':'Dirichlet/sound-soft (text detected)'if re.search(r'Dirichlet|sound.soft|声软',unit,re.I)else'UNKNOWN','incident':'plane (text detected; exact coefficient/quantifiers UNADJUDICATED)'if re.search(r'plane wave|平面波|exp\(ik',unit,re.I)else'UNKNOWN','topology':'UNADJUDICATED','geometry':'UNADJUDICATED','parameters_quantifiers':'UNADJUDICATED','output_norm':'UNADJUDICATED','uniformity':'UNADJUDICATED','conclusion':'UNADJUDICATED','open_hypotheses':'UNADJUDICATED','pre_C106_reachable':row['pre_C106_reachable'],'full_proof_audit':False}
        units.write(json.dumps(u,ensure_ascii=False)+'\n');nunits+=1
    for category,rr in rx.items():
        found=[(i,s)for i,s in enumerate(line,1)if rr.search(s)]
        if found:
            h={'category':category,'blob_oid':oid,'sha256':digest,'pre_C106_reachable':row['pre_C106_reachable'],'paths':[a['path']for a in aliases],'minimal_locatable_commits':earliest,'matches':[{'line':i,'text':s[:900]}for i,s in found]}
            hits.write(json.dumps(h,ensure_ascii=False)+'\n');nhit+=1
    if idx%2000==0:print(json.dumps({'progress':'TEXT_OBJECTS_INDEXED','processed':idx,'total':len(candidates),'units':nunits}),flush=True)
p.stdin.close();p.wait();units.close();blobfile.close();hits.close()
save(OUT/'SHA256_ALIAS_GROUPS.json',{k:v for k,v in digest_aliases.items()if len(v)>1})
save(OUT/'CONTENT_READ_GAPS.json',bad)
summary={'observed_utc':now(),'reachable_commits':len(parents),'all_changed_objects':len(objects),'candidate_blob_oids':len(candidates),'unique_utf8_mathematical_location_blobs':ntext,'raw_text_bytes':totalbytes,'extracted_units':nunits,'keyword_hit_records':nhit,'excluded_path_entries':len(excluded),'content_read_gaps':bad,'raw_private_or_memory_used_as_proof':False,'all_object_text_search_complete':True,'all_proofs_line_audited':False,'claim_semantic_fields':'Extraction candidates only; full hypotheses manually filled for adjudicated claims. Unknown is not a novel verdict.','full_paths_in_blob_index':True,'minimal_commits_via_ancestor_order':True}
save(A/'CORPUS_COVERAGE.json',summary)
scope['text_index_coverage']=summary;scope['branch_classification']={'basis':'Remote ref names plus actual mathematical-path text index; infra named branches may contain math ancestors and are NOT excluded by name.'}
save(A/'CORPUS_SCOPE.json',scope)
for name in ['CORPUS_SCOPE.json','CORPUS_COVERAGE.json','CLAIM_INDEX.jsonl']:
    (G/'inputs/c107'/name).write_bytes((A/name).read_bytes())
for name in ['BLOB_INDEX.jsonl','C106_PRIOR_HITS.jsonl','COMMIT_PARENTS.json','REMOTE_REFS.json']:
    path=OUT/name if(OUT/name).exists()else A/'runtime/corpus_inventory'/name
    (G/'inputs/c107'/name).write_bytes(path.read_bytes())
print(json.dumps(summary,ensure_ascii=False),flush=True)

