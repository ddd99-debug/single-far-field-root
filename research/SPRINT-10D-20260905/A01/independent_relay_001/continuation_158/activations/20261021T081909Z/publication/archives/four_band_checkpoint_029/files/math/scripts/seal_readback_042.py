"""Read back every final payload byte and reconstruct its binding closure."""
from pathlib import Path
import json,hashlib,sys
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158'
def load(p):return json.loads(p.read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main(rev):
    packet=O/f'FINAL_PACKET_{rev}';payload=packet/'payload'
    assert not (packet/'PACKET_READBACK_042.json').exists()
    records=load(packet/'PAYLOAD_BINDINGS.json')
    assert len({r['path'] for r in records})==len(records)
    for r in records:
        p=payload/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256']
        assert p.read_bytes()==(ROOT/r['path']).read_bytes(),r['path']
    C=payload/'results/c158/certificate_013'
    for key in range(11,17):
        d=load(C/f'PHYSICAL_CERTIFICATE_018_{key}.json')
        for name,digest in d['binding'].items():assert sha(payload/name)==digest,name
    for name,digest in load(C/'NODE_INPUT_AUDIT_021.json')['binding'].items():
        assert sha(payload/name)==digest,name
    ledger=load(packet/'COVERAGE_LEDGER.json')
    assert ledger['author_all_leaf_certificates_complete'] and len(ledger['leaves'])==1122
    assert ledger['counts']['C158_AUTHOR_CERTIFICATE_UNION']==541
    for cert in ledger['certificates']:
        assert sha(payload/'results/c158'/cert['path'])==cert['sha256']
    for leaf in ledger['leaves']:
        for name,digest in leaf.get('dependency_bindings',{}).items():assert sha(payload/name)==digest,name
    rec=dict(status='AUTHOR_RAW_BYTE_READBACK_AND_BINDING_CLOSURE',revision=rev,
        payload_file_count=len(records),payload_bytes=sum(r['bytes'] for r in records),
        six_physical_bindings_complete=True,node_bindings_complete=True,closed_leaves=1122,
        original_new_responsibilities_paid=541,unpaid=0,independent_acceptance=False,
        payload_manifest_sha256=sha(packet/'PAYLOAD_BINDINGS.json'),
        statement_sha256=sha(packet/'STATEMENT.md'),proof_sha256=sha(packet/'PROOF.md'),
        script_sha256=sha(O/'scripts/seal_readback_042.py'))
    (packet/'PACKET_READBACK_042.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
    print(json.dumps(rec),flush=True)
if __name__=='__main__':main(sys.argv[1])
