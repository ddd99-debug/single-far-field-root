from pathlib import Path
import hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
old=(p/'RESULT.md').read_bytes()
(p/'RESULT0.md').write_bytes(old)
s=old.decode().replace('the normalized compact limit has boundary sources and is not an entire outgoing field','the compactness argument does not remove the boundary sources of the actual restrictions or establish a source-free limit equation')
(p/'RESULT.md').write_bytes(s.encode())
(p/'WORDING.md').write_bytes(b'''# Final wording precision

RESULT0.md preserves the pre-final report. RESULT.md now says that compactness does not remove the actual restrictions' boundary sources or establish a source-free limit equation. The precise verified theorem does not classify the distributional source of the limit. S1/P, S2b/P2b, every request and both responses are unchanged. This is report wording precision, not a verifier rejection or proof repair.
''')
files=sorted(x for x in p.iterdir() if x.is_file() and x.name!='CHECKSUMS.sha256')
(p/'CHECKSUMS.sha256').write_bytes(''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.name+'\n' for x in files).encode())
print('Final report wording clarified; '+str(len(files))+' files hashed; exact submissions unchanged.')
