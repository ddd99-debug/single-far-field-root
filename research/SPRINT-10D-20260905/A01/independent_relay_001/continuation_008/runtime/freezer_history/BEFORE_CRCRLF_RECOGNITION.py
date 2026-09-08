from pathlib import Path
import hashlib,json,re
relay=Path(__file__).resolve().parent.parent
c=relay/'continuation_008'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
baseline=json.loads((c/'runtime/PUBLISHED_BASELINE.json').read_text(encoding='utf-8'))
names={x['path'] for x in baseline['files']}
current=[]
for p in c.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(c)
 if '__pycache__' in rel.parts or p.suffix in ['.pyc','.log']:continue # ignored raw runtime copies have separate exact exports
 assert '.runtime' not in rel.parts
 assert '__pycache__' not in rel.parts and p.suffix!='.pyc',str(rel)
 assert p.suffix.lower() not in ['.pdf','.png','.jpg','.log'],('Review unexpected public format',str(rel))
 p.read_bytes().decode('utf-8-sig') # fail closed before checksumming current public text
 current.append(p)
 names.add(p.relative_to(relay).as_posix())
names.update(['CHECKSUMS.sha256','continuation_008/CHECKSUMS.sha256'])
# Preserve exact author/native whitespace with file-specific observed rules.
rules=[]
for p in sorted(current):
 if p.name=='CHECKSUMS.sha256':continue
 s=p.read_bytes();flags=[]
 if re.search(br'\r?\n[ \t]*\r?\n\Z',s):flags.append('-blank-at-eof')
 if any(re.search(br'[ \t]+$',line) for line in s.splitlines()):flags.append('-blank-at-eol')
 if any(re.match(br'^[ \t]* \t',line) for line in s.splitlines()):flags.append('-space-before-tab')
 if flags:rules.append(p.relative_to(relay).as_posix()+' whitespace=cr-at-eol,'+','.join(flags))
old=(c/'baseline_controller/.gitattributes').read_text(encoding='utf-8')
(relay/'.gitattributes').write_text(old+'\n# Preserve exact continuation 008 source bytes; file-specific observed whitespace.\n'+'\n'.join(rules)+'\n',encoding='utf-8')
for root in [c,relay]:
 target=root/'CHECKSUMS.sha256'
 selected=sorted(relay/n for n in names if (relay/n).is_relative_to(root) and relay/n!=target)
 assert all(p.is_file() for p in selected),'Expected public file missing'
 target.write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in selected),encoding='utf-8')
print(json.dumps({'intended_relay_files':len(names),'intended_c008_files':sum(n.startswith('continuation_008/') for n in names),'file_specific_whitespace_rules':len(rules),'warning':'Intended inventory only. Publication requires independent actual index and committed-tree validation.'}))
