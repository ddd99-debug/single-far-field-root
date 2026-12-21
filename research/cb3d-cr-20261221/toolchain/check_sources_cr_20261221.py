"""Compare frozen aliases to the commit. JSONL selections use one LF terminator."""
from collect_cr_20261221 import *
def check():
 src=list(csv.DictReader((O/'sources.tsv').open(encoding='utf8'),delimiter='\t'))
 paths=list(dict.fromkeys(z['git_path'] for z in src))
 a=io.BytesIO(git('cat-file','--batch',data=''.join(BASE+':'+k+'\n' for k in paths).encode()))
 blobs={}
 for path in paths:
  header=a.readline().split()
  assert header[1]==b'blob',header
  blobs[path]=a.read(int(header[2]));assert a.read(1)==b'\n'
 records=[]
 for row in src:
  full=blobs[row['git_path']]
  b=full.splitlines()[int(row['line'])-1]+b'\n' if row['line'] else full
  assert b==(R/row['alias']).read_bytes(),row['alias']
  assert sha(b)==row['sha256'] and len(b)==int(row['bytes'])
  records.append((row['alias'],row['git_path'],row['line'],sha(full),sha(b)))
 tab(P/'source-checks.tsv',['alias','base_path','line','whole_file_sha256','used_bytes_sha256'],records)
 print('Verified',len(records),'selections in',len(paths),'files',BASE)
if __name__=='__main__':check()
