"""Restore and verify every M100 input byte. No execution, imports of input code,
network access, archive extraction, or source overwrites occur here.

Usage: python -B decode_sources.py SOURCE_BYTES.json PROOF.md REPORT_VALUES.json NEW_OUTPUT_DIR
PROOF.md may be the complete submitted proof: only the exactly bound prefix is used.
"""
from pathlib import Path, PurePosixPath
import base64, copy, hashlib, json, sys, zlib

def require(condition,message):
    if not condition:raise ValueError(message)
def digest(raw):return hashlib.sha256(raw).hexdigest()
def parse_json(raw):return json.loads(raw.decode('utf-8-sig'))

def restore(bundle_path,proof_path,report_path,output):
    bundle=parse_json(Path(bundle_path).read_bytes())
    require(bundle['format']=='M100_COMPLETE_LOSSLESS_SOURCE_BYTES_V1','byte format')
    whole=Path(proof_path).read_text(encoding='utf-8-sig')
    proof=whole[:bundle['proof_characters']]
    require(len(proof)==bundle['proof_characters'],'short proof prefix')
    require(digest(proof.encode())==bundle['proof_normalized_utf8_sha256'],'proof prefix SHA')
    output=Path(output).resolve()
    require(not output.exists(),'Output directory must be new; never overwrite source or old restoration')
    raw_reports=parse_json(Path(report_path).read_bytes())
    require(raw_reports['format']=='M100_COMPLETE_JSON_VALUES_V1','early report format')
    direct_values={}
    for row in raw_reports['records']:
        if row['encoding']=='complete_json_value':
            require(row['id'] not in direct_values,'duplicate direct report')
            direct_values[row['id']]=row
    restored={};paths={};receipt=[]
    for item in bundle['files']:
        id=item['id'];require(id not in restored,'duplicate id')
        rel=PurePosixPath(item['restore_path'])
        require(not rel.is_absolute() and all(p not in ('','..','.') and ':' not in p and '\\' not in p for p in rel.parts),'unsafe relative path')
        key=str(rel).casefold();require(key not in paths,'duplicate output path')
        enc=item['encoding']
        if enc=='zlib_base64':
            comp=base64.b64decode(item['payload'],validate=True)
            dz=zlib.decompressobj();raw=dz.decompress(comp)+dz.flush()
            require(dz.eof and not dz.unused_data and not dz.unconsumed_tail,'incomplete or trailing zlib stream')
        elif enc=='identical_bytes':raw=restored[item['base']]
        elif enc=='exact_byte_replacement':
            base=restored[item['base']];old=item['old_utf8'].encode();new=item['new_utf8'].encode()
            require(old and base.count(old)==item['count'],'byte replacement count')
            raw=base.replace(old,new)
        elif enc=='complete_report_exact_json_bytes':
            row=direct_values[item['report_id']]
            require(row['id']==id and row['raw_sha256']==item['sha256'],'report source binding')
            txt=json.dumps(row['value'],ensure_ascii=True,indent=2)+'\n'
            if item['newline']=='CRLF':txt=txt.replace('\n','\r\n')
            else:require(item['newline']=='LF','report newline')
            raw=txt.encode()
        elif enc=='exact_base_byte_edits':
            base=restored[item['base']];cursor=0;pieces=[]
            for edit in item['edits']:
                start,end=edit['start'],edit['end']
                require(isinstance(start,int) and isinstance(end,int) and cursor<=start<=end<=len(base),'byte edit range/order')
                old=base64.b64decode(edit['old_base64'],validate=True)
                new=base64.b64decode(edit['new_base64'],validate=True)
                require(base[start:end]==old,'exact old byte edit')
                pieces.extend((base[cursor:start],new));cursor=end
            pieces.append(base[cursor:]);raw=b''.join(pieces)
        elif enc=='complete_proof_utf8_span':
            start,end=item['start'],item['end']
            require(isinstance(start,int) and isinstance(end,int) and 0<=start<=end<=len(proof),'proof span range')
            text=proof[start:end]
            require('\r' not in text,'noncanonical span newline')
            require(digest(text.encode())==item['normalized_utf8_sha256'],'span SHA')
            nl=item['newline'];style=nl['style']
            if style=='CRLF':text=text.replace('\n','\r\n')
            elif style=='MIXED':
                indices=nl['crlf_newline_indices'];count=text.count('\n')
                require(indices==sorted(set(indices)) and all(isinstance(x,int) and 0<=x<count for x in indices),'newline map')
                take=set(indices);segments=text.split('\n')
                text=''.join(piece+(('\r\n' if i in take else '\n') if i<count else '') for i,piece in enumerate(segments))
            else:require(style=='LF','unknown newline style')
            raw=(b'\xef\xbb\xbf' if item['bom'] else b'')+text.encode()
        else:raise ValueError('unknown byte encoding '+enc)
        require(len(raw)==item['bytes'] and digest(raw)==item['sha256'],'raw byte binding '+id)
        restored[id]=raw;paths[key]=id
        receipt.append({'id':id,'path':str(rel),'bytes':len(raw),'sha256':digest(raw)})
    reports=parse_json(Path(report_path).read_bytes())
    require(reports['format']=='M100_COMPLETE_JSON_VALUES_V1','report format')
    values={};value_receipts=[]
    def leaves(x):
        if isinstance(x,dict):return sum(leaves(v) for v in x.values())
        if isinstance(x,list):return sum(leaves(v) for v in x)
        return 1
    for row in reports['records']:
        id=row['id'];require(id not in values,'duplicate report id')
        if row['encoding']=='complete_json_value':value=row['value']
        elif row['encoding']=='complete_base_value_with_exact_replacements':
            value=copy.deepcopy(values[row['base']])
            for patch in row['replacements']:
                path=patch['path'];require(path,'nonempty replacement path')
                target=value
                for key in path[:-1]:target=target[key]
                require(target[path[-1]]==patch['old'],'JSON exact old value')
                target[path[-1]]=patch['new']
        else:raise ValueError('unknown JSON representation')
        require(row['raw_sha256']==digest(restored[id]),'report raw SHA '+id)
        require(value==parse_json(restored[id]),'complete parsed JSON equality '+id)
        values[id]=value
        value_receipts.append({'id':id,'all_parsed_values_equal':True,'scalar_leaf_values':leaves(value),'raw_sha256':row['raw_sha256']})
    output.mkdir(parents=True)
    for row in receipt:
        dest=(output/row['path']).resolve()
        require(dest.is_relative_to(output),'resolved output escape')
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as stream:stream.write(restored[row['id']])
        require(digest(dest.read_bytes())==row['sha256'],'actual filesystem readback')
    final={'status':'EXACT_BYTE_AND_COMPLETE_JSON_READBACK','restored_files':receipt,'complete_report_values':value_receipts,
      'mathematical_verdict':None,'input_code_executed':False,'network_call':False}
    with (output/'RESTORATION_RECEIPT.json').open('x',encoding='utf-8',newline='\n') as stream:
        json.dump(final,stream,ensure_ascii=False,indent=2);stream.write('\n')
    return final

if __name__=='__main__':
    require(len(sys.argv)==5,'Expected byte bundle, proof, report values and new output directory')
    result=restore(*sys.argv[1:])
    print(json.dumps({'status':result['status'],'files':len(result['restored_files']),
      'reports':len(result['complete_report_values']),
      'scalar_leaf_values':sum(x['scalar_leaf_values'] for x in result['complete_report_values']),
      'mathematical_verdict':None},indent=2))

