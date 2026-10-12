"""Operational assembly of the main-authored complete checkpoint; no mathematics."""
from pathlib import Path
import re

root=Path(__file__).resolve().parents[3]
stage=root/'stages/20261012T174825Z'
prior=(root/'checkpoints/cb-uniqueness-20261010t153933z_2610122046.md').read_text()
parts=(root/'.checkpoint-drafts/stage07_final_sections.md').read_text()
def section(text,n):
    match=re.search(r'^## '+str(n)+r'\..*?(?=^## [1-9]\.|\Z)',text,re.M|re.S)
    assert match, n
    return match.group(0).rstrip()+'\n\n'

catalogue=section(prior,3)
addition=(root/'.checkpoint-drafts/stage07_final_catalogue_addition.md').read_text()
draft='# Pharos complete checkpoint — Stage07 whole-source audit and fixed-interaction frontier\n\nTimestamp: DRAFT\nTrigger: bounded-stage final macro audit; full accepted-source delta and completed fixed-interaction synthesis before the immutable stop.\n\n'
draft+='## 1. Fixed goal, quoted verbatim\n\n'+(root/'PROBLEM.md').read_text().rstrip()+'\n\n'
draft+=section(parts,2)+catalogue+addition.rstrip()+'\n\n'
draft+='## 4. Entire live route board\n\n'+(root/'ROUTES.md').read_text().rstrip()+'\n\n'
for n in range(5,10):draft+=section(parts,n)
out=root/'.checkpoint-drafts/current.md'
out.write_text(draft)
assert [int(x) for x in re.findall(r'^## ([1-9])\.',draft,re.M)]==list(range(1,10))
assert (root/'PROBLEM.md').read_text().rstrip() in draft
print(str(out), len(draft.encode()), 'bytes; all nine sections; NOT YET PUBLISHED')
