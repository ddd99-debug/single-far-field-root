from pathlib import Path
import json, hashlib, shutil, urllib.request, datetime
R=Path(__file__).resolve().parent.parent
C=R/'continuation_016'
stamp=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
initial=R/'.runtime/generation/memory/relay001/continuation_016/immediate_conclusions.jsonl'
b=initial.read_bytes()
assert b'PRE_OLD_PROOF_PRELIMINARY_JUDGMENT' in b
out=C/'inputs/NATIVE_PRE_COMPARISON_JUDGMENT.jsonl'
assert not out.exists()
out.write_bytes(b)
refs=R/'.runtime/generation/data/relay001/continuation_016.refs'
items=[]
for folder,names in [('spatial_boundary',['STATEMENT.md','PROOF.md','SOURCES.md']),('data_radius',['STATEMENT.md','PROOF.md']),('local_fiber',['STATEMENT.md','PROOF.md'])]:
    for name in names:
        source=R/'continuation_015'/folder/name
        dest=refs/(folder+'_'+name)
        assert not dest.exists()
        payload=source.read_bytes(); dest.write_bytes(payload)
        items.append({'source':str(source.relative_to(R)),'destination':dest.name,'bytes':len(payload),'sha256':sha(payload)})
(refs/'REFERENCE_SCOPE.md').write_text('These are selected COMPLETE statements/proofs requested after your saved independent preliminary judgment. No old PASS is a premise. The current original target is unchanged. Read the full relevant proof, independently attack or reuse it, and choose your own next substantive mechanism. Source notes are provenance, not mathematical hypotheses.\n',encoding='utf-8')
(C/'inputs/STAGED_REFERENCE_BINDING.json').write_text(json.dumps({'at_utc':stamp(),'initial_sha256':sha(b),'initial_saved_before_staging':True,'references':items},indent=2)+'\n',encoding='utf-8')
print('STAGED',len(items),'complete requested files')
srcdir=R/'.runtime/c016_sources'; srcdir.mkdir(exist_ok=True)
receipts=[]
for key,url in [('kenig_zhao','https://arxiv.org/pdf/2102.07281'),('cao_diao_liu_zou_3d','https://arxiv.org/pdf/1909.10174')]:
    receipt={'key':key,'url':url,'started_at_utc':stamp()}
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-source-reader/1.0'}),timeout=45) as response:
            data=response.read();receipt['status']=response.status
        assert data.startswith(b'%PDF')
        (srcdir/(key+'.pdf')).write_bytes(data)
        receipt.update(bytes=len(data),sha256=sha(data))
        import fitz
        doc=fitz.open(stream=data,filetype='pdf')
        txt='\n'.join('PAGE '+str(i+1)+'\n'+p.get_text() for i,p in enumerate(doc))
        (srcdir/(key+'.txt')).write_text(txt,encoding='utf-8')
        receipt.update(pages=len(doc),text_sha256=sha(txt.encode()))
    except Exception as e:receipt['error']=repr(e)
    receipt['finished_at_utc']=stamp();receipts.append(receipt)
    print(json.dumps(receipt))
(srcdir/'DOWNLOAD_RECEIPTS.json').write_text(json.dumps(receipts,indent=2)+'\n',encoding='utf-8')
