"""Split only explicit corpus metadata into exact textual shards under existing 1MB author policy."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];D=A/'corpus_archive';D.mkdir()
def sha(b):return hashlib.sha256(b).hexdigest()
sources=[('CLAIM_INDEX.jsonl',A/'CLAIM_INDEX.jsonl'),('BLOB_INDEX.jsonl',A/'corpus_index/BLOB_INDEX.jsonl'),('C106_PRIOR_HITS.jsonl',A/'corpus_index/C106_PRIOR_HITS.jsonl')]
manifest=[];limit=950000
for label,source in sources:
    folder=D/(label+'.parts');folder.mkdir()
    records=[];chunk=bytearray();startline=1;endline=0;offset=0;allsha=hashlib.sha256()
    def finish():
        global offset,chunk,startline
        if not chunk:return
        raw=bytes(chunk);dest=folder/('part_%04d.jsonl.txt'%len(records));dest.write_bytes(raw)
        records.append({'path':dest.relative_to(A).as_posix(),'bytes':len(raw),'sha256':sha(raw),'byte_offset':offset,'line_start':startline,'line_end':endline})
        offset+=len(raw);startline=endline+1;chunk.clear()
    with source.open('rb')as f:
        for n,line in enumerate(f,1):
            assert len(line)<=limit,'A single metadata line exceeds unchanged policy; explicit handling needed.'
            line.decode('utf-8');json.loads(line)
            if len(chunk)+len(line)>limit:finish()
            endline=n;chunk.extend(line);allsha.update(line)
        finish()
    assert offset==source.stat().st_size
    rebuilt=b''.join((A/r['path']).read_bytes()for r in records)
    assert sha(rebuilt)==allsha.hexdigest()
    manifest.append({'source_file':label,'local_original':str(source),'bytes':offset,'sha256':allsha.hexdigest(),'lines':endline,'shards':records,'reconstruction':'Concatenate shard bytes in this listed order without newline conversion.'})
out={'schema':'c107-exact-textual-index-shards-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'sources':manifest,'max_shard_bytes':limit,'reason':'Unchanged author branch policy forbids >1MB files and binary archives. No policy/config exception requested or made. Exact textual shards reproduce the complete local JSONL indices.','metadata_only':True,'model_private_transcript_or_live_memory':False}
(D/'INDEX_RECONSTRUCTION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(D/'REPRODUCE.md').write_text('# Exact C107 uploaded-corpus index reconstruction\n\nThe complete local CLAIM_INDEX.jsonl is a machine extraction of unadjudicated units, not a corpus-wide correctness or novelty verdict. Read the scoped manual C106_NOVELTY_MATRIX and proof-read coverage separately.\n\nThe unchanged author policy limits every file to 1,000,000 bytes and forbids binary payloads. Each shard is UTF-8 JSON-lines under a .txt alias and preserves source bytes. INDEX_RECONSTRUCTION.json records exact order, offsets, line intervals, length and SHA256. Concatenate each listed source’s shards as bytes, with no separator or newline conversion, and check the resulting bytes/SHA256. The original full indices remain locally available. No source proof or private transcript is silently compressed, changed or omitted from a claimed proof: this bundle contains only explicit corpus metadata and keyword anchors, while source bodies already reside at the bound uploaded commits/OIDs. Code/certificate assets and inaccessible objects remain declared coverage gaps.\n',encoding='utf-8')
print(json.dumps({'metadata_sources':len(manifest),'textual_shards':sum(len(s['shards'])for s in manifest),'raw_metadata_bytes':sum(s['bytes']for s in manifest),'unchanged_policy_respected':True}))

