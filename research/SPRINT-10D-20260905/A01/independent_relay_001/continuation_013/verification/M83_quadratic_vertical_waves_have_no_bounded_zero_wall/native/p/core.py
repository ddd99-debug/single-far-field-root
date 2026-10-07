"""Lossless export primitives. No native discovery, execution, or public writes.
The caller must supply reviewed source classification and explicit manifest
bases from actual finalizers; none is inferred from the M78 layout.
"""
from pathlib import Path, PurePosixPath
import hashlib,json,re

RAW_KEYS=frozenset({'raw_result','raw_response','raw_search_response','tool_output'})
SHA256=re.compile(r'[0-9a-f]{64}')

def digest(raw):return hashlib.sha256(raw).hexdigest()
def encoded(value):return (json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode('utf-8')

def canonical(name):
    if not isinstance(name,str) or not name or ':' in name or '\\' in name:
        raise ValueError('Not a canonical relative path: '+repr(name))
    if name.startswith('/') or any(p in ('','.','..') for p in name.split('/')):
        raise ValueError('Unsafe relative path: '+name)
    if PurePosixPath(name).as_posix()!=name:raise ValueError(name)
    return name

def safe(base,name):
    p=(Path(base)/canonical(name)).resolve()
    if not p.is_relative_to(Path(base).resolve()):raise ValueError('Path outside reviewed base: '+name)
    return p

def relative(base,path):return Path(path).resolve().relative_to(Path(base).resolve()).as_posix()

def strict_json(raw):
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError('Duplicate JSON key: '+k)
            d[k]=v
        return d
    return json.loads(raw.decode('utf-8-sig'),object_pairs_hook=unique)

def has_raw_payload(value):
    if isinstance(value,dict):return any(k in RAW_KEYS or has_raw_payload(v) for k,v in value.items())
    if isinstance(value,list):return any(has_raw_payload(v) for v in value)
    return False

def shortened(destination,desired):
    canonical(desired)
    if len(str(Path(destination)/desired))<248:return desired
    p=PurePosixPath(desired)
    head='s/'+digest(desired.encode('utf-8'))[:16]
    available=259-len(str(Path(destination)))-1-len(head)-len(p.suffix)
    if available<0:raise ValueError('Base path leaves no safe hashed filename space')
    stem=('_'+p.stem[:min(20,available-1)]) if available>=2 else ''
    name=head+stem+p.suffix
    if len(str(Path(destination)/name))>=260:raise ValueError('Base path itself is too long')
    return name

def whole_record(relay,source,destination,desired,*,allow_cp936_derivative=False):
    """Return an actual whole source copy or explicitly reversible derivative.
    JSON/JSONL selection must first be screened by the caller for raw payloads.
    """
    source=Path(source);raw=source.read_bytes();original=desired
    if source.suffix=='.log':desired+='.txt'
    target=shortened(destination,desired)
    row={'source_relative':relative(relay,source),'export_relative':target,
         'original_relative_path':original,'source_sha256':digest(raw),
         'path_shortened':target!=desired}
    try:
        raw.decode('utf-8-sig');out=raw
        row.update(export_sha256=digest(out),bytes=len(out),byte_exact=True)
    except UnicodeDecodeError:
        if not allow_cp936_derivative:raise
        decoded=raw.decode('cp936','strict');out=decoded.encode('utf-8','strict')
        restored=out.decode('utf-8','strict').encode('cp936','strict')
        if restored!=raw:raise ValueError('Not an exact reversible cp936 derivative')
        row.update(export_sha256=digest(out),bytes=len(out),byte_exact=False,
                   transform='cp936_to_utf8_lossless',rename_only=False,source_bytes=len(raw))
    return row,out

def excerpt_record(relay,source,raw,destination,desired,start,end,**extra):
    if type(start) is not int or type(end) is not int or not 0<=start<=end<=len(raw):
        raise ValueError('Invalid byte extent')
    out=raw[start:end];out.decode('utf-8-sig');target=shortened(destination,desired)
    row={'source_relative':relative(relay,source),'export_relative':target,
         'original_relative_path':desired,'source_file_sha256':digest(raw),
         'source_file_bytes':len(raw),'source_start_byte':start,'source_end_byte_exclusive':end,
         'export_sha256':digest(out),'bytes':len(out),'byte_exact_contiguous_excerpt':True,
         'path_shortened':target!=desired}
    overlap=set(extra)&set(row)
    if overlap:raise ValueError('Do not override excerpt integrity fields: '+str(overlap))
    row.update(extra)
    return row,out

def jsonl_records(raw):
    """Parse every actual line with exact source offsets, never reserialize."""
    offset=0;rows=[]
    for number,line in enumerate(raw.splitlines(keepends=True),1):
        record=None if not line.strip() else strict_json(line)
        rows.append({'number':number,'start':offset,'end':offset+len(line),
                     'blank':record is None,'has_raw_payload':has_raw_payload(record),
                     'record':record,'line_sha256':digest(line)})
        offset+=len(line)
    if offset!=len(raw):raise ValueError('JSONL extent mismatch')
    return rows

def select_jsonl(relay,source,destination,desired,*,always_excerpt=False):
    """All-safe file -> whole copy; mixed file -> full safe-line byte excerpts.
    A raw-result record, including any authored fields in that same record,
    stays private. No field filtering/redaction creates a fictional original.
    """
    raw=Path(source).read_bytes();lines=jsonl_records(raw)
    private=[x['number'] for x in lines if x['has_raw_payload']]
    safe_numbers=[x['number'] for x in lines if not x['blank'] and not x['has_raw_payload']]
    if not private and not always_excerpt:
        row,value=whole_record(relay,source,destination,desired)
        return {'files':[row],'excerpts':[],'payload':{row['export_relative']:value},
                'source_whole_private':False,'safe_record_lines':safe_numbers,'private_record_lines':[],
                'every_jsonl_line_parsed':True,'source_file_sha256':digest(raw),'source_file_bytes':len(raw)}
    excerpts=[];payload={}
    for x in lines:
        if x['blank'] or x['has_raw_payload']:continue
        name=desired+'.line_'+str(x['number']).zfill(4)+'.jsonl'
        row,value=excerpt_record(relay,source,raw,destination,name,x['start'],x['end'],
            source_first_line=x['number'],source_last_line=x['number'],complete_jsonl_record=True)
        if row['export_relative'] in payload:raise ValueError('Excerpt path collision')
        excerpts.append(row);payload[row['export_relative']]=value
    return {'files':[],'excerpts':excerpts,'payload':payload,'source_whole_private':True,
            'safe_record_lines':safe_numbers,'private_record_lines':private,
            'blank_lines':[x['number'] for x in lines if x['blank']],
            'every_jsonl_line_parsed':True,'source_file_sha256':digest(raw),'source_file_bytes':len(raw)}

def verify_manifest(relay,manifest,base,*,allow_comments=False):
    """The caller supplies the actual reviewed writer's base; never guess one."""
    manifest=Path(manifest);base=Path(base);data=manifest.read_bytes()
    rows=[];seen=set()
    for number,line in enumerate(data.decode('utf-8-sig').splitlines(),1):
        if allow_comments and (not line or line.startswith('#')):continue
        if len(line)<67 or line[64:66]!='  ' or not SHA256.fullmatch(line[:64]):
            raise ValueError('Noncanonical checksum row '+str(number)+' in '+str(manifest))
        wanted,name=line[:64],canonical(line[66:]);p=safe(base,name)
        folded=name.casefold()
        if folded in seen:raise ValueError('Duplicate/colliding manifest path: '+name)
        seen.add(folded)
        if p==manifest.resolve():raise ValueError('Self-referential manifest')
        raw=p.read_bytes();actual=digest(raw)
        if wanted!=actual:raise ValueError('Manifest mismatch: '+str(p))
        rows.append({'path':name,'source_relative':relative(relay,p),'expected':wanted,
                     'actual':actual,'bytes':len(raw),'match':True})
    if not rows:raise ValueError('Empty manifest')
    return {'manifest_relative':relative(relay,manifest),'base_relative_to_relay':relative(relay,base),
            'native_manifest_sha256':digest(data),'rows':rows,'count':len(rows),'all_match':True}

def check_manifest_graph(manifests):
    names={m['manifest_relative'] for m in manifests}
    if len(names)!=len(manifests):raise ValueError('Duplicate manifest specifications')
    graph={m['manifest_relative']:[r['source_relative'] for r in m['rows'] if r['source_relative'] in names] for m in manifests}
    active=set();done=set()
    def visit(name):
        if name in active:raise ValueError('Checksum cycle at '+name)
        if name in done:return
        active.add(name)
        for child in graph[name]:visit(child)
        active.remove(name);done.add(name)
    for name in graph:visit(name)
    return {'all_declared_manifest_edges':graph,'acyclic':True}

def materialize(relay,files,excerpts):
    payload={};seen=set()
    for row in files:
        target=canonical(row['export_relative']);raw=safe(relay,row['source_relative']).read_bytes()
        if digest(raw)!=row['source_sha256']:raise ValueError('Source drift: '+row['source_relative'])
        if row['byte_exact'] is True:out=raw
        else:
            if row.get('transform')!='cp936_to_utf8_lossless' or row.get('rename_only') is not False:
                raise ValueError('Unsupported derivative')
            if len(raw)!=row['source_bytes']:raise ValueError('Source byte count')
            out=raw.decode('cp936','strict').encode('utf-8','strict')
            if out.decode('utf-8').encode('cp936')!=raw:raise ValueError('Nonreversible derivative')
        if digest(out)!=row['export_sha256'] or len(out)!=row['bytes']:raise ValueError('Export mismatch')
        if target.casefold() in seen:raise ValueError('Export collision: '+target)
        seen.add(target.casefold());payload[target]=out
    for row in excerpts:
        target=canonical(row['export_relative']);raw=safe(relay,row['source_relative']).read_bytes()
        if digest(raw)!=row['source_file_sha256'] or len(raw)!=row['source_file_bytes']:
            raise ValueError('Whole original excerpt source drift')
        start,end=row['source_start_byte'],row['source_end_byte_exclusive']
        if type(start) is not int or type(end) is not int or not 0<=start<=end<=len(raw):raise ValueError('Excerpt extent')
        out=raw[start:end]
        if row.get('byte_exact_contiguous_excerpt') is not True or digest(out)!=row['export_sha256'] or len(out)!=row['bytes']:
            raise ValueError('Excerpt mismatch')
        if target.casefold() in seen:raise ValueError('Export/excerpt collision: '+target)
        seen.add(target.casefold());payload[target]=out
    return payload

def checksum_bytes(payload):
    if 'EXPORT_CHECKSUMS.sha256' in payload:raise ValueError('Export manifest must exclude itself')
    return ''.join(digest(raw)+'  '+canonical(name)+'\n' for name,raw in sorted(payload.items())).encode('utf-8')

def require_terminal_authorization(here):
    p=Path(here)/'ROOT_TERMINAL_AUTHORIZATION.json'
    if not p.is_file():
        raise RuntimeError('PENDING: root terminal notification and reviewed final mapping are required; no native reads or public writes permitted.')
    ack=strict_json(p.read_bytes())
    if ack.get('root_explicitly_reported_terminal') is not True:raise ValueError('No explicit terminal authorization')
    return ack
