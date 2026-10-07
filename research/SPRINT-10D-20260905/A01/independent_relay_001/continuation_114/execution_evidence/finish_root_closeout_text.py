"""Finish only the uncreated issue text after an exact pre-existing-title guard."""
from pathlib import Path
from datetime import datetime,timezone
import ast,hashlib,json
A=Path(__file__).resolve().parents[1];H=A/'runtime/publication'
src=A/'runtime/build_root_closeout.py'
tree=ast.parse(src.read_text(encoding='utf-8'))
node=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='comment' for t in n.targets))
comment=ast.literal_eval(node.value)
snap=json.loads((H/'SNAPSHOT.json').read_bytes())
assert (H/'PR_TITLE.txt').read_text(encoding='utf-8').strip()==snap['pr']['title']
manifest=json.loads((H/'ROOT_FINAL_MANIFEST.json').read_bytes())
assert manifest['baseline']=='530ad1819a9bc56dcca462e87eecbfc4a9a47748'
assert all((A/n).is_file() for n in manifest['root_documents'])
dest=H/'ISSUE_COMMENT_TEMPLATE.md';assert not dest.exists()
dest.write_text(comment,encoding='utf-8',newline='\n')
rec={
 'schema':'c114-root-closeout-text-guard-repair-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),
 'first_builder_exit':1,
 'first_builder_failure':'Refused overwriting pre-existing PR_TITLE.txt',
 'pre_existing_title_exactly_matches_original_snapshot':True,
 'partial_success':'All root documents, final manifest and compact PR pointer had been created before the guard',
 'repair':'Read the exact remaining literal via Python AST; create only the missing issue template',
 'root_document_or_frozen_evidence_rewritten':False,
 'mathematical_effect':'NONE; publication-text file-existence guard, not mathematical rejection',
 'comment_template_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
out=A/'runtime/ROOT_CLOSEOUT_REPAIR_RECEIPT.json';assert not out.exists()
out.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(rec,ensure_ascii=False))
