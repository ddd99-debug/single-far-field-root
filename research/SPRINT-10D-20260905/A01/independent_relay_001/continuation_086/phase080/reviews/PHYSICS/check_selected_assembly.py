"""Exact local byte provenance check for the frozen C086 assembly."""
from pathlib import Path
import hashlib
import json

base = Path('results/c018_original/C018_NATIVE_LEAD_001/phase_080')
owned = base / 'reviews/PHYSICS'
proof = (base / 'P.md').read_bytes()
statement = (base / 'S.md').read_bytes()
old = Path('staged_continuation/terminal_stage_20260926f/carrying_inputs/C085_PROOF.md').read_bytes()

def digest(b):
    return hashlib.sha256(b).hexdigest()

modules = []
for file in ('tasks/R4/PROOF_V2.md', 'tasks/R1/PROOF.md',
             'tasks/R1/exact_phase_certificate.py', 'tasks/R1/exact_phase_certificate.json'):
    raw = (base / file).read_bytes()
    stripped = raw.strip()
    modules.append(dict(file=file, sha256=digest(raw), bytes=len(raw),
        complete_raw_occurrences=proof.count(raw),
        trimmed_raw_occurrences=proof.count(stripped),
        first_trimmed_position=proof.find(stripped)))

def excerpt(start, end):
    a = old.index(start.encode())
    b = old.index(end.encode(), a)
    raw = old[a:b].strip()
    return dict(start=start, end=end, bytes=len(raw), sha256=digest(raw),
                assembly_occurrences=proof.count(raw), assembly_position=proof.find(raw))

excerpts = [
    excerpt('# Module 0a: exact old original-pair reduction statement',
            '# Module 0b: complete fixed-obstacle and B4 foundations'),
    excerpt('# Exact complete B4 carrying foundations',
            '# Module 1: R1 exact common-wall statement'),
    excerpt('## Lemma 1. Rough bounded defects and their real eigenspaces',
            '## Lemma 2. Common density cannot vanish on an open patch'),
]
report = dict(statement_sha256=digest(statement), statement_bytes=len(statement),
    proof_sha256=digest(proof), proof_bytes=len(proof),
    carrying_sha256=digest(old), modules=modules, exact_carrying_excerpts=excerpts,
    independent_certificate_sha256=digest((owned / 'exact_phase_certificate.json').read_bytes()),
    certificate_matches_independent=(base / 'tasks/R1/exact_phase_certificate.json').read_bytes()
                                      == (owned / 'exact_phase_certificate.json').read_bytes(),
    note='Byte provenance only; mathematical scope is assessed separately in the nonauthor reports.')
text = json.dumps(report, indent=2) + '\n'
(owned / 'SELECTED_ASSEMBLY_BINDING_RAW.json').write_text(text, encoding='utf-8')
print(text)
