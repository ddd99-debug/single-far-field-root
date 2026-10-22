from pathlib import Path

parts = ['.checkpoint-drafts/header_1555.tmp', 'PROBLEM.md', '.checkpoint-drafts/body.tmp', 'ROUTES.md', '.checkpoint-drafts/footer_1555.tmp']
text = '\n'.join(Path(p).read_text() for p in parts)
assert 'Timestamp: DRAFT' in text
assert all('## '+str(i)+'.' in text for i in range(1,10))
assert Path('PROBLEM.md').read_text() in text
Path('.checkpoint-drafts/current.md').write_text(text)
