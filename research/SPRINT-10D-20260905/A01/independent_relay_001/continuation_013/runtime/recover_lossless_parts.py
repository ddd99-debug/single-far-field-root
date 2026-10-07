"""Recover explicit C013 UTF-8 byte-part descriptors into a NEW separate tree.

Standard library only. No private originals, Git, network or math programs.
The output directory represents the source relay root for restored paths.
"""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,os,sys

FORMAT='c013-lossless-byte-parts-v1'
MAX_PART_BYTES=524288
def digest(raw):return hashlib.sha256(raw).hexdigest()
def canonical(name):
 if not isinstance(name,str) or not name or '\\' in name or ':' in name or name.startswith('/'):
  raise ValueError('Expected a canonical relative path')
 if any(x in ('','.','..') or x.endswith((' ','.')) or any(ord(c)<32 for c in x) for x in name.split('/')) or PurePosixPath(name).as_posix()!=name:
  raise ValueError('Invalid relative path: '+name)
 for component in name.split('/'):
  if component.split('.')[0].upper() in {'CON','PRN','AUX','NUL',*[f'COM{i}' for i in range(1,10)],*[f'LPT{i}' for i in range(1,10)]}:
   raise ValueError('Reserved device path: '+name)
 return name
def inside(base,name):
 base=Path(base).resolve();p=(base/canonical(name)).resolve()
 if not p.is_relative_to(base):raise ValueError('Path escapes its root: '+name)
 return p
def public_source(base,name):
 """Resolve public inputs without following a link into private .runtime."""
 root=Path(base).resolve();p=inside(root,name)
 if any(x.casefold()=='.runtime' for x in p.relative_to(root).parts):
  raise ValueError('Resolved source points into private .runtime')
 return p
def sha(value):
 if not isinstance(value,str) or len(value)!=64 or any(x not in '0123456789abcdef' for x in value):
  raise ValueError('Invalid lowercase SHA256')
 return value
def strict_json(raw):
 def pairs(items):
  out={}
  for k,v in items:
   if k in out:raise ValueError('Duplicate JSON key: '+k)
   out[k]=v
  return out
 def constant(value):raise ValueError('Nonfinite JSON constant: '+value)
 return json.loads(raw.decode('utf-8'),object_pairs_hook=pairs,parse_constant=constant)
def descriptor_check(obj):
 if not isinstance(obj,dict) or set(obj)!={'format','logical_sha256','logical_bytes','parts'} or obj['format']!=FORMAT:
  raise ValueError('Invalid lossless descriptor schema')
 sha(obj['logical_sha256'])
 if type(obj['logical_bytes']) is not int or obj['logical_bytes']<=0 or not isinstance(obj['parts'],list) or not obj['parts']:
  raise ValueError('Invalid logical size or parts')
 offset=0;seen=set()
 for index,part in enumerate(obj['parts'],1):
  if not isinstance(part,dict) or set(part)!={'path','sha256','bytes','start_byte','end_byte_exclusive'}:
   raise ValueError('Invalid part schema')
  canonical(part['path']);sha(part['sha256'])
  expected=f"continuation_013/runtime/lossless_parts/{obj['logical_sha256']}/part-{index:04d}.txt"
  if part['path']!=expected:raise ValueError('Part is outside the fixed public namespace or consecutive order')
  if part['path'].casefold() in seen:raise ValueError('Repeated path inside one descriptor')
  seen.add(part['path'].casefold())
  if any(type(part[k]) is not int for k in ('bytes','start_byte','end_byte_exclusive')):
   raise ValueError('Part ranges must be integers')
  if not 0<part['bytes']<=MAX_PART_BYTES or part['start_byte']!=offset or part['end_byte_exclusive']!=offset+part['bytes']:
   raise ValueError('Noncontiguous or invalid part range')
  offset=part['end_byte_exclusive']
 if offset!=obj['logical_bytes']:raise ValueError('Parts do not cover exactly the logical file')
 return obj
def verified_parts(obj,read_part):
 """Yield verified raw slices, then verify the full ordered concatenation hash."""
 descriptor_check(obj);whole=hashlib.sha256();total=0
 for part in obj['parts']:
  raw=read_part(part['path'])
  if len(raw)!=part['bytes'] or digest(raw)!=part['sha256']:raise ValueError('Part byte/hash mismatch: '+part['path'])
  raw.decode('utf-8','strict')
  if b'\0' in raw:raise ValueError('Part contains NUL, not ordinary text')
  whole.update(raw);total+=len(raw);yield raw
 if total!=obj['logical_bytes'] or whole.hexdigest()!=obj['logical_sha256']:
  raise ValueError('Complete logical-file SHA/size mismatch')
def restore_entries(entries,read_part,output_directory,source_root):
 """Core used by CLI and private byte-only checks; never overwrite any file."""
 out=Path(output_directory).resolve();base=Path(source_root).resolve()
 private=(base/'.runtime').resolve()
 if out==base or (out.is_relative_to(base) and not (out!=private and out.is_relative_to(private))):
  raise ValueError('Source-internal output is allowed only in a NEW .runtime subdirectory')
 if out.exists():raise FileExistsError('Output root must not exist: '+str(out))
 if not out.parent.is_dir():raise ValueError('Output parent must already exist')
 seen=set();targets=[]
 for logical,obj in entries:
  canonical(logical);key=logical.casefold()
  if key in seen:raise ValueError('Case-colliding logical paths')
  seen.add(key);target=inside(out,logical)
  if os.name=='nt' and len(str(target))>=260:raise ValueError('Choose a shorter independent output root for Windows paths')
  restored=strict_json(b''.join(verified_parts(obj,read_part)))
  if isinstance(restored,dict) and restored.get('format')==FORMAT:
   raise ValueError('A reconstructed logical JSON cannot itself be a lossless descriptor')
  targets.append((logical,obj,target))
 for key in seen:
  if any(parent.as_posix().casefold() in seen for parent in PurePosixPath(key).parents if parent.as_posix()!='.'):
   raise ValueError('One logical file is the parent of another')
 if not targets:raise ValueError('No descriptors were selected')
 out.mkdir()  # Create-exclusive root; no removal or rollback of earlier output.
 results=[]
 for logical,obj,target in targets:
  target.parent.mkdir(parents=True,exist_ok=True)
  with target.open('xb') as stream:
   for raw in verified_parts(obj,read_part):stream.write(raw)
  raw=target.read_bytes()
  if len(raw)!=obj['logical_bytes'] or digest(raw)!=obj['logical_sha256']:
   raise ValueError('Restored file verification failed')
  results.append({'logical_path':logical,'bytes':len(raw),'sha256':digest(raw)})
 return results
def discover(relay,selected):
 root=Path(relay).resolve()
 if not root.is_dir():raise ValueError('Source relay is not a directory')
 for name in selected:
  canonical(name)
  if not name.startswith('continuation_013/') or not name.endswith('.json') or any(x.casefold()=='.runtime' for x in PurePosixPath(name).parts):
   raise ValueError('Select only public continuation_013/*.json descriptors')
 candidates=[inside(root,n) for n in selected] if selected else sorted((root/'continuation_013').rglob('*.json'))
 entries=[]
 for p in candidates:
  if not p.resolve().is_relative_to(root):raise ValueError('Descriptor escapes source relay')
  public_source(root,p.relative_to(root).as_posix())
  if any(x.casefold()=='.runtime' for x in p.relative_to(root).parts):
   if selected:raise ValueError('Private .runtime descriptors are excluded')
   continue
  raw=p.read_bytes()
  if not selected and ('"'+FORMAT+'"').encode() not in raw:continue
  obj=strict_json(raw)
  if not selected and (not isinstance(obj,dict) or obj.get('format')!=FORMAT):continue
  descriptor_check(obj)
  entries.append((p.relative_to(root).as_posix(),obj))
 return entries
def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--source-relay',required=True)
 ap.add_argument('--output-directory',required=True)
 ap.add_argument('--descriptor',action='append',default=[],help='Optional relay-relative descriptor; repeat to select. Default: every C013 descriptor.')
 args=ap.parse_args();relay=Path(args.source_relay).resolve()
 entries=discover(relay,args.descriptor)
 result=restore_entries(entries,lambda n:public_source(relay,n).read_bytes(),args.output_directory,relay)
 print(json.dumps({'restored_files':result,'source_files_modified':False,'output_directory':str(Path(args.output_directory).resolve()),
  'scope':'Byte restoration only. Descriptors are explicit replacement representations, not the original JSON bytes.'},indent=2))
if __name__=='__main__':
 if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
 main()
