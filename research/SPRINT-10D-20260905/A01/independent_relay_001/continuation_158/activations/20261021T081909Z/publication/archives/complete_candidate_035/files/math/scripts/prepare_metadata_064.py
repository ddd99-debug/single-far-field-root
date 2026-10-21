"""Keep checksum paths relative to their containing directory in a new sealer."""
from pathlib import Path
P=Path(__file__).resolve().parent
s=(P/'final_metadata_043.py').read_text(encoding='utf8')
old="    write(O/f'CHECKSUMS_FINAL_{rev}.sha256',sums)\n"
new="    root_sums=''.join(f\"{e['sha256']}  FINAL_PACKET_{rev}/{e['path']}\\n\" for e in entries)\n    root_sums+=sha(packet/'MANIFEST.json')+f'  FINAL_PACKET_{rev}/MANIFEST.json\\n'\n    write(O/f'CHECKSUMS_FINAL_{rev}.sha256',root_sums)\n"
assert old in s;s=s.replace(old,new)
s=s.replace("packet_checksums_sha256=sha(packet/'CHECKSUMS.sha256'),","packet_checksums_sha256=sha(packet/'CHECKSUMS.sha256'),checksum_paths_relative_to='directory containing each checksum file',")
p=P/'final_metadata_065.py';assert not p.exists();compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
print('Prepared metadata sealer065; no packet or numerical output changed.')
